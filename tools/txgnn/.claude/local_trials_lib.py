#!/usr/bin/env python3
"""在地臨床試驗表的共用程式（母 repo，2026-12-25 建；由 sync_site_tools.py 同步到各站 tools/txgnn/.claude/）。

為什麼要有這支（用戶 2026-12-25 決定）：
  30 站藥物頁近似重複（英文 10 站公開頁彼此重疊 28–60%，重疊藥物裡 84% 的 predicted_indications 逐位元組相同），
  而 2026-12-25 的 30 站來源量測（母 repo .claude/LOCAL_SOURCES_20261225.md）確認 In、Th、Ph、Hk、Za、AR、CO、Uk、
  Sg、Kr、Br、My、Au、Jp、Tw、SA、DE 沒有可程式取得的在地仿單全文庫。對這些站，**唯一 30 站都可用的在地鍵**是
  ClinicalTrials.gov 的國別篩選：`AREA[LocationCountry]<國> AND AREA[StudyType]INTERVENTIONAL`。
  回傳的 facility 是在地機構名（例「Siriraj Hospital」「Thammasat University Hospital」），30 站絕不相同
  ——「本國試驗機構」是這張表的關鍵欄。

跟既有「預測適應症的試驗」表的差別（兩張都留，回答不同問題）：
  既有那張問「本藥 × 本頁預測適應症有沒有試驗」（資料取自證據包，不分國別）；
  這張問「本藥在本國有沒有登記試驗」（資料直接查 CTG，只收本國有試驗機構的）。

30 站共用，各站差異只放在薄殼傳進來的 Cfg：國別代碼、語言字樣、紀錄 id 前綴、插入位置。
欄位一律照登錄原文，**試驗標題與機構名不翻譯**。

資料與可重算：
  - 查詢結果的索引寫進各站 docs/_data/local_trials_index.json（每頁：查詢字串、NCT 清單、查詢日），進 git。
    gate 不連網：依索引驗「有合格試驗卻沒有表」「表跟索引不一致」；索引本身由 build 時重新查 CTG 產生。
  - 紀錄走既有的 action: section（id `<站碼>-lt-<日期>-<藥>-1`），由各站 scripts/apply_drug_reviews.py 套用。
  - 沒有試驗的頁不加區塊、也不列待查（「本國沒有試驗」是正常狀態），但索引會記成空清單，gate 據此確認。
"""
import datetime as dt
import json
import re
import sys
import time
import urllib.parse
import urllib.request

API = "https://clinicaltrials.gov/api/v2/studies"
FIELDS = ",".join([
    "protocolSection.identificationModule",
    "protocolSection.statusModule",
    "protocolSection.designModule",
    "protocolSection.contactsLocationsModule",
    "protocolSection.armsInterventionsModule",
])
SLEEP = 1.5          # CTG API 沒有公開配額，照 1 req/1.5s 節流（2026-12-25 全量 145 頁實測未遇 429）
PAGE_SIZE = 50
MAX_FETCH = 200      # 每個藥最多取回的試驗數（超過只影響「總數」的上限，表只列 MAX_ROWS）
MAX_ROWS = 12
MAX_FACILITIES = 3
TITLE_CAP = 150
ID_OK = re.compile(r"^NCT\d{8}$")
PHASE_NUM = re.compile(r"PHASE(\d)", re.I)


class Cfg:
    """各站設定（薄殼建立；只有這些欄位是站別差異）。"""

    def __init__(self, root, code, country, heading, before, text, prefix=None, max_rows=MAX_ROWS,
                 aliases=None):
        self.root = root
        self.code = code                 # 站碼，例 "th"
        self.country = country           # CTG LocationCountry 的值，例 "Thailand"
        self.heading = heading           # 區塊標題（本站語言）
        self.before = before             # 插入位置：一串 regex，取頁面上第一個命中的
        self.text = text                 # 本站語言字樣（見各站薄殼的 TEXT）
        self.prefix = prefix or f"{code}-lt"
        self.max_rows = max_rows
        # 2026-12-25：頁名與 title 是本站語言、又沒有 front matter monitor_inn 的頁（例 CO「Brinzolamida」、AR「Sumatriptán」），
        # 用這張表指定查 CTG 用的英文 INN；{頁名: 英文 INN}。有 monitor_inn 的頁不受影響，空表時行為與原本相同。
        self.aliases = aliases or {}

    @property
    def index_path(self):
        return self.root / "docs" / "_data" / "local_trials_index.json"

    @property
    def reviews_path(self):
        return self.root / "docs" / "_data" / "drug_reviews.json"


# ---------------------------------------------------------------- 頁面

def public_pages(root):
    """公開藥物頁（排除 noindex 與轉址頁）。自成一支，不依賴各站的 build_mechanism_reviews。"""
    for p in sorted((root / "docs" / "_drugs").glob("*.md")):
        t = p.read_text(encoding="utf-8")
        fm = t.split("---", 2)[1] if t.startswith("---") else ""
        if re.search(r"^layout:\s*id_redirect|^noindex:\s*true", fm, re.M) or 'http-equiv="refresh"' in t[:3000]:
            continue
        yield p, t, fm


def front(fm, key):
    m = re.search(rf"^{key}:\s*(.+?)\s*$", fm, re.M)
    if not m:
        return ""
    return m.group(1).strip().strip('"').strip("'")


def md_safe(t):
    return str(t).replace("|", "\\|").replace("\n", " ").strip()


def drug_key(name):
    """藥名主體（去鹽類等後綴的第一個字），用來確認試驗紀錄真的提到本藥。"""
    s = re.sub(r"[^a-z0-9 ]+", " ", str(name).lower())
    toks = [x for x in s.split() if x]
    return toks[0] if toks else ""


# ---------------------------------------------------------------- 取資料

def _get(params, tries=4):
    url = API + "?" + urllib.parse.urlencode(params)
    last = None
    for i in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=60) as r:
                return json.loads(r.read().decode("utf-8"))
        except Exception as e:                                   # 429／5xx／逾時：退避重試
            last = e
            time.sleep(SLEEP * (2 ** i))
    raise RuntimeError(f"ClinicalTrials.gov 查詢失敗：{url}（{last}）")


def query_string(cfg, drug):
    return (f'AREA[LocationCountry]{cfg.country} AND AREA[StudyType]INTERVENTIONAL '
            f'AND AREA[InterventionName]"{drug}"')


def fetch(cfg, drug, sleep=SLEEP):
    """回傳本國的介入性試驗（CTG 原始 study dict 清單）。查不到回空清單；查詢失敗丟例外（不靜默當成沒有試驗）。"""
    q, out, token = query_string(cfg, drug), [], None
    while True:
        p = {"filter.advanced": q, "fields": FIELDS, "pageSize": PAGE_SIZE}
        if token:
            p["pageToken"] = token
        d = _get(p)
        out += d.get("studies") or []
        token = d.get("nextPageToken")
        time.sleep(sleep)
        if not token or len(out) >= MAX_FETCH:
            break
    return out


# ---------------------------------------------------------------- 整理

def phase_text(phases):
    """登錄原文的期別（PHASE2、["PHASE1","PHASE2"]、EARLY_PHASE1、NA）統一成可讀寫法。"""
    raw = phases if isinstance(phases, list) else [phases or ""]
    r = " ".join(str(x) for x in raw).upper()
    if not r.strip() or "NA" == r.strip():
        return "N/A"
    early = "EARLY_PHASE1" in r
    nums = list(dict.fromkeys(m.group(1) for m in PHASE_NUM.finditer(r)))
    if not nums:
        return "Early Phase 1" if early else "N/A"
    return ("Early " if early else "") + "Phase " + "/".join(nums)


def _phase_rank(t):
    nums = [int(x) for x in re.findall(r"\d", t)]
    return (10 - max(nums)) if nums else 9


def _mentions(key, study):
    if not key:
        return True
    p = study.get("protocolSection", {})
    hay = [p.get("identificationModule", {}).get("briefTitle", ""),
           p.get("identificationModule", {}).get("officialTitle", "")]
    for iv in p.get("armsInterventionsModule", {}).get("interventions", []) or []:
        hay.append(iv.get("name", ""))
        hay += iv.get("otherNames") or []
    return bool(re.search(re.escape(key), " ".join(hay), re.I))


def rows_for(cfg, studies, drug):
    """CTG study → 表格列用的 dict。只收：NCT 編號正常、本藥確實是介入、而且**至少一個試驗機構在本國**。"""
    key, out = drug_key(drug), []
    for s in studies:
        p = s.get("protocolSection", {})
        nct = p.get("identificationModule", {}).get("nctId", "")
        if not ID_OK.match(nct or "") or not _mentions(key, s):
            continue
        locs = [l for l in (p.get("contactsLocationsModule", {}).get("locations") or [])
                if (l.get("country") or "") == cfg.country]
        if not locs:
            continue        # gate 的第一條：沒有本國機構的試驗不得上表（否則就退化成跟別站一樣的全球試驗表）
        fac, seen = [], set()
        for l in locs:
            n = re.sub(r"\s+", " ", (l.get("facility") or l.get("city") or "")).strip()
            if n and n.lower() not in seen:
                seen.add(n.lower())
                fac.append(n)
        st = p.get("statusModule", {})
        out.append({
            "id": nct,
            "title": re.sub(r"\s+", " ", p.get("identificationModule", {}).get("briefTitle", "")).strip(),
            "phase": phase_text(p.get("designModule", {}).get("phases")),
            "status": (st.get("overallStatus") or "").replace("_", " ").title(),
            "enrollment": (p.get("designModule", {}).get("enrollmentInfo") or {}).get("count"),
            "start": (st.get("startDateStruct") or {}).get("date") or "",
            "completion": (st.get("completionDateStruct") or {}).get("date") or "",
            "facilities": fac,
            "n_facilities": len(fac),
            "country": cfg.country,
        })
    out.sort(key=lambda r: (_phase_rank(r["phase"]), -(r["enrollment"] or 0), r["start"] < "", r["id"]))
    return out


# ---------------------------------------------------------------- 產生區塊

def _cell(x):
    s = md_safe("" if x is None else x)
    return s or "–"


def _fac_cell(cfg, r):
    fac = r["facilities"][:MAX_FACILITIES]
    s = cfg.text["fac_sep"].join(md_safe(x) for x in fac)
    extra = r["n_facilities"] - len(fac)
    if extra > 0:
        s += cfg.text["fac_more"].format(n=extra)
    return s or "–"


def _title_cell(r):
    t = r["title"]
    return md_safe(t if len(t) <= TITLE_CAP else t[:TITLE_CAP].rstrip() + "…")


def build_block(cfg, name, rows, accessed, total):
    T = cfg.text
    lead = T["lead"].format(drug=name, country=T["country"], n=len(rows))
    head = "| " + " | ".join(T["cols"]) + " |"
    sep = "|" + "------|" * len(T["cols"])
    body = []
    for r in rows:
        span = " – ".join(x for x in (r["start"], r["completion"]) if x) or "–"
        body.append("| [{}](https://clinicaltrials.gov/study/{}) | {} | {} | {} | {} | {} | {} |".format(
            r["id"], r["id"], _title_cell(r), _cell(r["phase"]), _cell(r["status"]),
            _cell(r["enrollment"]), _fac_cell(cfg, r), _cell(span)))
    tail = T["tail"].format(country=T["country"], total=total, shown=len(rows), accessed=accessed)
    return f"{cfg.heading}\n\n{lead}\n\n" + "\n".join([head, sep] + body) + f"\n\n{tail}\n"


def regen(cfg, rec):
    s = rec["sources"][0]
    return build_block(cfg, s["drug_name"], s["trials"], s["accessed"], s["total"])


def make_record(cfg, stem, fname, name, drug, rows, total, before, date):
    T = cfg.text
    return {
        "id": f"{cfg.prefix}-{date.replace('-', '')}-{stem}-1",
        "drug": stem, "file": fname, "action": "section", "before": before,
        "markdown": build_block(cfg, name, rows, date, total),
        "summary": T["summary"].format(country=T["country"], n=len(rows)),
        "finding": T["finding"],
        "note": T["note"],
        "sources": [{"title": "ClinicalTrials.gov", "url": "https://clinicaltrials.gov/",
                     "drug_name": name, "query_drug": drug, "country": cfg.country,
                     "query": query_string(cfg, drug), "accessed": date,
                     "total": total, "trials": rows}],
        "checked": date,
        "method": f"scripts/build_local_trials.py（.claude/local_trials_lib.py，2026-12-25 建）",
    }


# ---------------------------------------------------------------- 索引與 gate

def load_json(p, default):
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else default


def _indent_of(p, default=1):
    try:
        line = p.read_text(encoding="utf-8").split("\n", 2)[1]
    except Exception:
        return default
    n = len(line) - len(line.lstrip(" "))
    return n or default


def dump_json(p, data):
    raw = p.read_text(encoding="utf-8") if p.exists() else ""
    p.write_text(json.dumps(data, ensure_ascii=False, indent=_indent_of(p)) + ("\n" if not raw or raw.endswith("\n") else ""),
                 encoding="utf-8")


def records(cfg):
    d = load_json(cfg.reviews_path, {"records": []})
    return d["records"] if isinstance(d, dict) else d


def live_records(cfg):
    return [r for r in records(cfg)
            if r.get("action") == "section" and r.get("id", "").startswith(cfg.prefix + "-")
            and r.get("status") not in ("withdrawn", "superseded", "resolved_by_regeneration", "resolved_by_program")]


def gate_errors(cfg):
    """程式擋，不連網：
    1) 每一列都要有本國機構、country 欄＝本站國別（擋退化成全球試驗表）
    2) 表格內容＝依紀錄重算
    3) 索引說有合格試驗卻沒有表／表跟索引的 NCT 清單不一致
    4) 同頁兩個同名標題
    沒有索引檔時只做 1、2、4（照各站吃資料的檢查的慣例）。"""
    errs, recs = [], live_records(cfg)
    stale, wrong_country, bad_rows = [], [], []
    for r in recs:
        s = (r.get("sources") or [{}])[0]
        for t in s.get("trials") or []:
            if t.get("country") != cfg.country:
                wrong_country.append(f"{r['id']}／{t.get('id')}（country={t.get('country')}）")
            elif not (t.get("facilities") or []):
                bad_rows.append(f"{r['id']}／{t.get('id')}")
        try:
            if r["markdown"].strip() != regen(cfg, r).strip():
                stale.append(r["id"])
        except Exception:
            stale.append(r["id"])
    if wrong_country:
        errs.append(f"在地試驗表有不屬於本站國別（{cfg.country}）的試驗 {len(wrong_country)} 筆："
                    f"{'、'.join(wrong_country[:8])}（重跑 scripts/build_local_trials.py）")
    if bad_rows:
        errs.append(f"在地試驗表有沒有本國試驗機構的列 {len(bad_rows)} 筆：{'、'.join(bad_rows[:8])}")
    if stale:
        errs.append(f"在地試驗表跟紀錄的來源對不起來（手改過或程式改版）{len(stale)} 筆："
                    f"{'、'.join(stale[:8])}（重跑 scripts/build_local_trials.py）")
    dup = [p.name for p, t, _fm in public_pages(cfg.root) if t.count("\n" + cfg.heading + "\n") > 1]
    if dup:
        errs.append(f"同一頁有兩個「{cfg.heading}」標題 {len(dup)} 頁：{'、'.join(dup[:8])}")
    idx = load_json(cfg.index_path, None)
    if not idx:
        return errs
    have = {r["file"]: r for r in recs}
    missing, changed, extra = [], [], []
    for p, _t, _fm in public_pages(cfg.root):
        ids = (idx.get("pages") or {}).get(p.stem, {}).get("trials")
        if ids is None:
            continue                       # 索引還沒收這一頁（新頁），由 --check-online／重跑 build 補
        rec = have.get(p.name)
        want = ids[:cfg.max_rows]
        if not want:
            if rec:
                extra.append(p.name)
            continue
        if not rec:
            missing.append(p.name)
        elif [t["id"] for t in rec["sources"][0]["trials"]] != want:
            changed.append(p.name)
    if missing:
        errs.append(f"本國有登記試驗、卻沒有在地試驗表 {len(missing)} 頁：{'、'.join(missing[:8])}"
                    "（跑 python3 scripts/build_local_trials.py 再跑 scripts/apply_drug_reviews.py）")
    if changed:
        errs.append(f"在地試驗表跟索引（docs/_data/local_trials_index.json）不一致 {len(changed)} 頁："
                    f"{'、'.join(changed[:8])}（重跑 scripts/build_local_trials.py）")
    if extra:
        errs.append(f"索引顯示本國沒有登記試驗、頁面卻有在地試驗表 {len(extra)} 頁：{'、'.join(extra[:8])}")
    return errs


FLUSH_EVERY = 20     # 每查幾頁就把索引與紀錄寫檔一次（中斷後 --resume 不會把已查到的結果丟掉）


def flush(cfg, idx, added):
    """把索引與這批新紀錄寫檔（可重複呼叫）。回傳已寫出的紀錄檔名集合。"""
    dump_json(cfg.index_path, idx)
    if added:
        d = load_json(cfg.reviews_path, {"records": []})
        (d["records"] if isinstance(d, dict) else d).extend(added)
        dump_json(cfg.reviews_path, d)
    return {r["file"] for r in added}


def run(cfg, argv=None):
    """薄殼的 main：建索引、寫紀錄、--check（不連網）、--check-online（重查 CTG 比對索引）。"""
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--check-online", action="store_true", help="重查 CTG，確認索引（含「沒有試驗」的頁）仍然成立")
    ap.add_argument("--refresh", action="store_true", help="不連網：依現有紀錄裡的試驗重算表格文字（改字樣或欄位寫法後用）")
    ap.add_argument("--resume", action="store_true",
                    help="中斷後續跑：索引已經查過、而且不需要新紀錄的頁不重查（藥物頁多的站用）")
    ap.add_argument("--sleep", type=float, default=SLEEP)
    ap.add_argument("--date", default=dt.date.today().isoformat())
    ap.add_argument("drugs", nargs="*")
    a = ap.parse_args(argv)

    if a.check:
        errs = gate_errors(cfg)
        for e in errs:
            print("  -", e)
        print(f"在地試驗表守門：{'✗ ' + str(len(errs)) + ' 項' if errs else '✓'}")
        return 1 if errs else 0

    if a.refresh:
        d = load_json(cfg.reviews_path, {"records": []})
        recs = d["records"] if isinstance(d, dict) else d
        n = 0
        for r in recs:
            if (r.get("action") == "section" and r.get("id", "").startswith(cfg.prefix + "-")
                    and r.get("status") not in ("withdrawn", "superseded", "resolved_by_regeneration", "resolved_by_program")):
                md = regen(cfg, r)
                if md.strip() != r["markdown"].strip():
                    r["markdown"] = md
                    n += 1
        print(f"依現有紀錄重算表格文字：{n} 筆")
        if not a.dry_run:
            dump_json(cfg.reviews_path, d)
        return 0

    pages = [(p, t, fm) for p, t, fm in public_pages(cfg.root) if not a.drugs or p.stem in a.drugs]
    idx = load_json(cfg.index_path, {"meta": {}, "pages": {}})
    have = {r["file"] for r in live_records(cfg)}
    added, with_trials, without, rows_total, mismatch = [], 0, 0, 0, []
    done = 0
    for p, text, fm in pages:
        if a.resume and not a.check_online:
            ids = (idx.get("pages") or {}).get(p.stem, {}).get("trials")
            # 已查過、而且不必再寫紀錄（本國沒有試驗，或紀錄已經寫好）就不重查
            if ids is not None and (not ids or p.name in have):
                if ids:
                    with_trials += 1
                    rows_total += len(ids[:cfg.max_rows])
                else:
                    without += 1
                continue
        name = front(fm, "title") or p.stem.replace("_", " ")
        drug = front(fm, "monitor_inn") or cfg.aliases.get(p.stem) or name
        rows = rows_for(cfg, fetch(cfg, drug, a.sleep), drug)
        ids = [r["id"] for r in rows]
        if a.check_online:
            old = (idx.get("pages") or {}).get(p.stem, {}).get("trials")
            if old is not None and old != ids:
                mismatch.append(f"{p.stem}（索引 {len(old)} 筆 → CTG 現在 {len(ids)} 筆）")
            continue
        idx.setdefault("pages", {})[p.stem] = {"drug": drug, "trials": ids, "checked": a.date}
        done += 1
        if not a.dry_run and done % FLUSH_EVERY == 0:
            have |= flush(cfg, idx, added)
            added = []
        if not rows:
            without += 1
            continue
        with_trials += 1
        shown = rows[:cfg.max_rows]
        rows_total += len(shown)
        if p.name in have:
            continue
        before = next((b for b in cfg.before if re.search(b, text, re.M)), None)
        if not before:
            print(f"  ✗ {p.name}：找不到插入位置", file=sys.stderr)
            continue
        added.append(make_record(cfg, p.stem, p.name, name, drug, shown, len(rows), before, a.date))

    if a.check_online:
        for m in mismatch:
            print("  -", m)
        print(f"線上複查 {len(pages)} 頁：{'✗ ' + str(len(mismatch)) + ' 頁跟索引不同' if mismatch else '✓ 全部跟索引相同'}")
        return 1 if mismatch else 0

    print(f"公開頁 {len(pages)}；有在地試驗的頁 {with_trials}（表格共 {rows_total} 列）；本國沒有試驗的頁 {without}；新區塊 {len(added)}")
    if a.dry_run:
        return 0
    idx["meta"] = {"country": cfg.country, "query": query_string(cfg, "<drug>"),
                   "source": "ClinicalTrials.gov API v2", "built": a.date,
                   "note": "每頁依 front matter monitor_inn 查 CTG 國別篩選；trials＝本國有試驗機構的 NCT 清單（空＝本國沒有登記試驗）"}
    flush(cfg, idx, added)
    return 0
