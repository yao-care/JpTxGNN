#!/usr/bin/env python3
"""程式產生的在地事實表（母 repo，2026-12-25 建；由 sync_site_tools.py 同步到各站 tools/txgnn/.claude/）。

為什麼要有這支（用戶 2026-12-25 決定）：
  沒有在地仿單全文庫的那批站（見母 repo .claude/LOCAL_SOURCES_20261225.md）差異化只能靠兩樣，這是第二樣：
  把頁面上 AI 寫的在地敘述換成**程式產生、可重算、不會過期**的在地事實表。
  **不需要任何新來源**：資料全部來自該站已有的許可證快照 snapshots/<碼>_licenses.json.gz。
  各國主管機關的欄位本來就不一樣（泰國有 ประเภทยาตามกฎหมาย 法定藥品分類、持證商是泰國公司名），所以這張表
  30 站不會相同；而且每一格都是數出來的，每週排程重算就跟著更新。

快照怎麼多出這些資料：各站 scripts/build_license_snapshot.py 產生快照時呼叫本支的 local_block()，
  把每個藥的分布（只數現行有效的許可證）寫進 drugs[<頁>]["local"]。這樣 gate 與建表都不需要 data/。
  只放快照真的有的欄位，不推測。

紀錄走既有的 action: section（id `<站碼>-lf-<日期>-<藥>-1`），由各站 scripts/apply_drug_reviews.py 套用。
"""
import datetime as dt
import gzip
import json
import re
import sys
from collections import Counter

TOP_KEEP = 25          # 快照每個欄位最多存前幾名（其餘併成 _other，避免快照爆大）


class Cfg:
    """各站設定（薄殼建立）。fields：[(欄位名, 本站語言的分類標題, 表上最多列幾項)]，只列快照真的有的欄位。"""

    def __init__(self, root, code, heading, before, text, fields, source=None, prefix=None):
        self.root = root
        self.code = code
        self.heading = heading
        self.before = before
        self.text = text
        self.fields = fields
        self.source = source              # 只數這個 source 的紀錄（None＝全收）
        self.prefix = prefix or f"{code}-lf"

    @property
    def snapshot_path(self):
        return self.root / "snapshots" / f"{self.code}_licenses.json.gz"

    @property
    def reviews_path(self):
        return self.root / "docs" / "_data" / "drug_reviews.json"


# ---------------------------------------------------------------- 由證據包算出快照要存的分布

def is_valid_default(r):
    """預設的「現行有效」判定：license_status 寫 valid（Th 試點站的證據包就是這樣寫）。"""
    return (r.get("license_status") or "") == "valid"


def dedupe(records, source=None, valid=None):
    """同一張許可證只算一次（有任一列有效就算有效），規則同各站 sync_license_tables 的表。"""
    ok = valid or is_valid_default
    by = {}
    for r in records or []:
        if source and r.get("source") != source:
            continue
        lid = str(r.get("license_id") or "").strip()
        if not lid:
            continue
        if lid not in by or (ok(r) and not ok(by[lid])):
            by[lid] = r
    return list(by.values())


def local_block(records, fields, source=None, valid=None):
    """證據包紀錄 → 快照的 local 區塊。分布只數現行有效的許可證。

    valid：各站判定「現行有效」的函式（薄殼傳進來）。不給時用 is_valid_default（license_status=valid）。
    2026-12-25：各站證據包的寫法不同——Hk／SA／In／Jp／Za 沒有 license_status 就是有效、只有 cancelled 才算註銷
    （跟各站 sync_license_tables 的 is_cancelled 同一條規則），所以要讓薄殼指定；不給時行為與原本完全相同。
    """
    ok = valid or is_valid_default
    recs = dedupe(records, source, valid)
    st = Counter((r.get("license_status") or "unknown") for r in recs)
    out = {"total": len(recs), "valid": sum(1 for r in recs if ok(r)), "cancelled": st.get("cancelled", 0),
           "not_marketed": st.get("not_marketed", 0), "unknown": st.get("unknown", 0), "dist": {}}
    valid = [r for r in recs if ok(r)]
    for f in fields:
        key = f[0] if isinstance(f, (tuple, list)) else f
        c = Counter(re.sub(r"\s+", " ", str(r.get(key) or "").strip()) for r in valid)
        c.pop("", None)
        items = c.most_common()
        keep = items[:TOP_KEEP]
        d = {"n": len(items), "items": [[k, v] for k, v in keep]}
        rest = sum(v for _k, v in items[TOP_KEEP:])
        if rest:
            d["other"] = rest
        out["dist"][key] = d
    return out


# ---------------------------------------------------------------- 快照

def snapshot(cfg):
    p = cfg.snapshot_path
    if not p.exists():
        return {}
    with gzip.open(p, "rt", encoding="utf-8") as fh:
        return json.load(fh)


# ---------------------------------------------------------------- 產生區塊

def md_safe(t):
    return str(t).replace("|", "\\|").replace("\n", " ").strip()


def rows_of(cfg, local):
    """(分類標題, 項目, 張數) 的列；只列快照真的有的欄位，沒有資料的分類整個不列。"""
    rows = []
    for f in cfg.fields:
        key, label, top = (list(f) + [6])[:3] if isinstance(f, (tuple, list)) else (f, f, 6)
        d = (local.get("dist") or {}).get(key)
        if not d or not d.get("items"):
            continue
        items = d["items"][:top]
        for k, v in items:
            rows.append((label, cfg.text["names"].get(k, k), v))
        rest = sum(v for _k, v in d["items"][top:]) + d.get("other", 0)
        if rest:
            rows.append((label, cfg.text["other"].format(n=d["n"] - len(items)), rest))
    return rows


def build_block(cfg, name, local, accessed):
    T = cfg.text
    lead = T["lead"].format(drug=name, country=T["country"], total=f'{local["total"]:,}',
                            valid=f'{local["valid"]:,}', cancelled=f'{local["cancelled"]:,}')
    head = "| " + " | ".join(T["cols"]) + " |"
    sep = "|" + "------|" * len(T["cols"])
    body = [f"| {md_safe(a)} | {md_safe(b)} | {c:,} |" for a, b, c in rows_of(cfg, local)]
    tail = T["tail"].format(country=T["country"], valid=f'{local["valid"]:,}', accessed=accessed)
    return f"{cfg.heading}\n\n{lead}\n\n" + "\n".join([head, sep] + body) + f"\n\n{tail}\n"


def regen(cfg, rec):
    s = rec["sources"][0]
    return build_block(cfg, s["drug_name"], s["local"], s["accessed"])


def make_record(cfg, stem, fname, name, local, before, date):
    T = cfg.text
    return {
        "id": f"{cfg.prefix}-{date.replace('-', '')}-{stem}-1",
        "drug": stem, "file": fname, "action": "section", "before": before,
        "markdown": build_block(cfg, name, local, date),
        "summary": T["summary"].format(country=T["country"], valid=f'{local["valid"]:,}'),
        "finding": T["finding"],
        "note": T["note"],
        "sources": [dict(T["source"], drug_name=name, accessed=date, local=local,
                         via=f"snapshots/{cfg.code}_licenses.json.gz（drugs[<頁>].local，由 scripts/build_license_snapshot.py 依證據包數出來）")],
        "checked": date,
        "method": "scripts/build_local_facts_table.py（.claude/local_facts_table_lib.py，2026-12-25 建）",
    }


# ---------------------------------------------------------------- 索引／gate 共用

def public_pages(root):
    for p in sorted((root / "docs" / "_drugs").glob("*.md")):
        t = p.read_text(encoding="utf-8")
        fm = t.split("---", 2)[1] if t.startswith("---") else ""
        if re.search(r"^layout:\s*id_redirect|^noindex:\s*true", fm, re.M) or 'http-equiv="refresh"' in t[:3000]:
            continue
        yield p, t, fm


def front(fm, key):
    m = re.search(rf"^{key}:\s*(.+?)\s*$", fm, re.M)
    return m.group(1).strip().strip('"').strip("'") if m else ""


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


def is_live(cfg, r):
    return (r.get("action") == "section" and r.get("id", "").startswith(cfg.prefix + "-")
            and r.get("status") not in ("withdrawn", "superseded", "resolved_by_regeneration", "resolved_by_program"))


def live_records(cfg):
    return [r for r in records(cfg) if is_live(cfg, r)]


def gate_errors(cfg):
    """程式擋，不連網：
    1) 表格內容＝依紀錄重算
    2) 表格的 local 區塊＝依快照重算（快照一變、表沒重跑就擋）
    3) 快照有可列的分布、公開頁卻沒有表
    4) 同頁兩個同名標題
    沒有快照時只做 1、4。"""
    errs, recs = [], live_records(cfg)
    stale = []
    for r in recs:
        try:
            if r["markdown"].strip() != regen(cfg, r).strip():
                stale.append(r["id"])
        except Exception:
            stale.append(r["id"])
    if stale:
        errs.append(f"在地事實表跟紀錄的來源對不起來（手改過或程式改版）{len(stale)} 筆："
                    f"{'、'.join(stale[:8])}（重跑 scripts/build_local_facts_table.py）")
    dup = [p.name for p, t, _fm in public_pages(cfg.root) if t.count("\n" + cfg.heading + "\n") > 1]
    if dup:
        errs.append(f"同一頁有兩個「{cfg.heading}」標題 {len(dup)} 頁：{'、'.join(dup[:8])}")
    snap = (snapshot(cfg).get("drugs") or {})
    if not snap:
        return errs
    have = {r["file"]: r for r in recs}
    changed, missing = [], []
    for p, _t, _fm in public_pages(cfg.root):
        local = (snap.get(p.stem) or {}).get("local")
        rec = have.get(p.name)
        if not local or not rows_of(cfg, local):
            if rec:
                changed.append(f"{p.name}（快照已經沒有可列的在地事實，區塊要撤掉）")
            continue
        if not rec:
            missing.append(p.name)
        elif rec["sources"][0].get("local") != local:
            changed.append(p.name)
    if missing:
        errs.append(f"快照有在地事實、公開藥物頁卻沒有在地事實表 {len(missing)} 頁：{'、'.join(missing[:8])}"
                    "（跑 python3 scripts/build_local_facts_table.py 再跑 scripts/apply_drug_reviews.py）")
    if changed:
        errs.append(f"在地事實表跟許可證快照不一致 {len(changed)} 頁：{'、'.join(changed[:8])}"
                    "（重跑 scripts/build_local_facts_table.py）")
    return errs


def run(cfg, argv=None):
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--refresh", action="store_true", help="已有紀錄的頁也依現行快照重寫（快照更新後用）")
    ap.add_argument("--date", default=dt.date.today().isoformat())
    ap.add_argument("drugs", nargs="*")
    a = ap.parse_args(argv)

    if a.check:
        errs = gate_errors(cfg)
        for e in errs:
            print("  -", e)
        print(f"在地事實表守門：{'✗ ' + str(len(errs)) + ' 項' if errs else '✓'}")
        return 1 if errs else 0

    snap = (snapshot(cfg).get("drugs") or {})
    if not snap:
        sys.exit(f"找不到 {cfg.snapshot_path}（跑 scripts/build_license_snapshot.py）")
    if not any("local" in v for v in snap.values()):
        sys.exit("快照裡沒有 local 區塊：先用 --ws 重建快照（scripts/build_license_snapshot.py）")
    # 2026-12-25 修：--refresh 以前改的是另一份載入的紀錄，最後存檔時又重讀一次檔案，更新會整批丟掉
    # （Th 試點時 refresh 剛好 0 筆沒發現；每週排程 build_license_snapshot → --refresh 等於沒作用，
    # 只會讓 gate 擋「在地事實表跟許可證快照不一致」）。改成從頭到尾用同一份 d。
    d = load_json(cfg.reviews_path, {"records": []})
    recs = d["records"] if isinstance(d, dict) else d
    by_file = {r["file"]: r for r in recs if is_live(cfg, r)}
    pages = [(p, t, fm) for p, t, fm in public_pages(cfg.root) if not a.drugs or p.stem in a.drugs]
    added, updated, skipped = [], 0, 0
    for p, text, fm in pages:
        local = (snap.get(p.stem) or {}).get("local")
        if not local or not rows_of(cfg, local):
            skipped += 1
            continue
        name = front(fm, "title") or p.stem.replace("_", " ")
        old = by_file.get(p.name)
        if old is not None:
            # --refresh：快照的 local 變了、或字樣／欄位寫法改過（markdown 不等於依現行設定重算）就重寫這筆
            if a.refresh:
                new = make_record(cfg, p.stem, p.name, name, local, old["before"], a.date)
                if (old["sources"][0].get("local") != local
                        or old["markdown"].strip() != new["markdown"].strip()):
                    old.update({k: new[k] for k in ("markdown", "summary", "sources", "checked")})
                    updated += 1
            continue
        before = next((b for b in cfg.before if re.search(b, text, re.M)), None)
        if not before:
            print(f"  ✗ {p.name}：找不到插入位置", file=sys.stderr)
            continue
        added.append(make_record(cfg, p.stem, p.name, name, local, before, a.date))
    print(f"公開頁 {len(pages)}；新區塊 {len(added)}；依快照更新 {updated}；沒有可列的在地事實 {skipped}")
    if a.dry_run:
        return 0
    recs.extend(added)
    dump_json(cfg.reviews_path, d)
    return 0
