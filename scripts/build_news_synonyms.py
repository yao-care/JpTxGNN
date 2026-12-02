#!/usr/bin/env python3
"""新聞比對用的預測適應症在地同義詞（2026-12-02 起）。

新聞是用在地語言關鍵字比對的，但預測適應症多半是英文罕見病名，2026-12-02 量測 Tw 833 個預測適應症只有 18 個有中文同義詞
（data/news/synonyms.json，人工維護），其餘的新聞永遠對不到。這支補上，結果寫在 data/news/synonyms_auto.json，
不動人工維護的 synonyms.json：

1. 頁面上已有的中文病名：search-index.json 的預測名寫成「中文 (english)」的，取括號前的中文（來源 page）。
2. claude CLI 依固定規則產生：台灣新聞與衛教文章實際會用、而且專指這個病的說法；罕見病沒有通行說法就不給（來源 llm）。

每個詞都要過 term_problems()（程式檢查，不判斷語意）：要有中文字、2～15 字、不是通用大類詞（癌症、腫瘤、疾病…，
那些由 news_links.GENERIC_RULES 管）、不是別的預測病名已經在用的詞（同一個詞指到兩個病就兩邊都不收，避免誤連）、
不是人工 synonyms.json 已給別的病的詞。沒過的不收。

news_links.py 讀這份建關鍵字；check_seo_docs.py 對整份再跑 term_problems()。

用法：
  python3 scripts/build_news_synonyms.py              # 補還沒處理過的預測適應症（頁面中文名＋claude CLI）
  python3 scripts/build_news_synonyms.py --no-llm     # 只收頁面中文名
  python3 scripts/build_news_synonyms.py --check      # 只檢查現有檔案
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import news_links  # noqa: E402
import news_lang  # noqa: E402

SITE = news_links.SITE

AUTO_FILE = ROOT / "data" / "news" / "synonyms_auto.json"
SYN_FILE = news_links.SYN_FILE
INDEX_FILE = news_links.INDEX_FILE

LANG_NAME = SITE.lang_name
SCRIPT = SITE.script
# 通用大類與太泛的詞：比對範圍太大，交給 GENERIC_RULES 或不收（中文另列；各語言另加人工同義詞表裡通用大類鍵的詞）
STOP_ZH = {"癌症", "癌", "腫瘤", "惡性腫瘤", "良性腫瘤", "疾病", "病症", "感染", "感染症", "發炎", "炎症", "症候群", "綜合症",
        "病毒", "細菌", "疼痛", "心臟病", "心臟疾病", "心血管疾病", "遺傳病", "罕見疾病", "罕病", "皮膚病", "精神疾病",
        "腎臟病", "肝病", "肺病", "眼疾", "過敏", "中毒", "貧血", "缺乏症", "癌細胞"}
BATCH = 40
STOP_COMMON = {"cancer", "tumor", "tumour", "disease", "illness", "infection", "inflammation", "syndrome", "pain",
               "virus", "bacteria", "allergy", "poisoning", "anemia", "anaemia", "heart disease", "heart problems"}
# 同語言各站共用的 claude CLI 回答快取（只在本機批次時用，環境變數 NEWS_SYN_CACHE 指向目錄；不進 repo）
CACHE_DIR = os.environ.get("NEWS_SYN_CACHE")


_STOP: set[str] | None = None


def stop_words() -> set[str]:
    global _STOP
    if _STOP is not None:
        return _STOP
    if SITE.lang == "zh":
        _STOP = set(STOP_ZH)
        return _STOP
    out = set(STOP_COMMON)
    for k, ws in _load(SYN_FILE, {}).get("indication_synonyms", {}).items():
        key = news_links.GENERIC_ALIAS.get(news_links.canon(k.lstrip("_")), news_links.canon(k.lstrip("_")))
        if key == "generic_cancer" or key in ("heart_disease", "cardiovascular"):
            out.update(w.strip().lower() for w in ws if isinstance(w, str))
    _STOP = out
    return out


def _load(p: Path, default):
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else default


def norm(term: str) -> str:
    """中文詞拿掉空白（「慢性 B 型肝炎」→「慢性B型肝炎」，新聞多半不空格；比對是子字串）。"""
    t = (term or "").strip()
    if SITE.no_space and SITE.lang in ("zh", "ja") and SCRIPT.search(t):
        return re.sub(r"\s+", "", t)
    return re.sub(r"\s+", " ", t)


def predicted_names() -> dict[str, set[str]]:
    """預測英文名（小寫）→ 頁面上的中文名集合。"""
    out: dict[str, set[str]] = {}
    for d in _load(INDEX_FILE, {}).get("drugs", []):
        for i in d.get("indications", []):
            full = i.get("name", "")
            en = news_links.canon(news_links.pred_en(full))
            zh = set()
            head = re.split(r"[(（]", full, maxsplit=1)[0].strip()
            if "(" in full and SCRIPT.search(head) and news_links.canon(head) != en and SITE.local_key != "local":
                zh.add(norm(head))
            out.setdefault(en, set()).update(zh)
    return out


def manual_owner() -> dict[str, str]:
    """人工 synonyms.json：詞 → 它所屬的英文鍵（小寫、去底線）。"""
    own = {}
    for k, ws in _load(SYN_FILE, {}).get("indication_synonyms", {}).items():
        for w in ws:
            own.setdefault(okey(w), news_links.canon(k.lstrip("_")))
    return own


def okey(t: str) -> str:
    """比對用的鍵：拼音文字不分大小寫（新聞比對本來就不分），中日韓泰照原樣。"""
    t = (t or "").strip()
    return t if SITE.no_space else t.lower()


def term_problems(term: str, en: str, owners: dict[str, set[str]], manual: dict[str, str]) -> list[str]:
    """程式檢查（不判斷語意）：回傳不收的原因，空＝可收。owners：詞 → 提出這個詞的所有英文病名。"""
    t = (term or "").strip()
    p = []
    if not SCRIPT.search(t):
        p.append("不是本站語言的文字")
    if SITE.lang in ("zh", "ja"):
        if not 2 <= len(t) <= 15:
            p.append("長度不在 2～15")
        if re.search(r"[，。；：、（）()「」\s]", t):
            p.append("含標點或空白（不是單一說法）")
    else:
        lo = 2 if SITE.no_space else 4
        if not lo <= len(t) <= 60 or len(t.split()) > 6:
            p.append(f"長度不在 {lo}～60 字或超過 6 個詞")
        if re.search(r"[,;:()\[\]{}\"“”「」，。；：、/]", t):
            p.append("含標點（不是單一說法）")
        if news_links.canon(t) == news_links.canon(en):
            p.append("跟英文標準名相同（已是比對鍵）")
    if t.lower() in stop_words() or t in stop_words():
        p.append("通用大類或太泛的詞")
    o = owners.get(okey(t), set())
    if len(o) > 1:
        p.append(f"同一個詞指到 {len(o)} 個預測病名（{sorted(o)[:3]}）")
    if okey(t) in manual and manual[okey(t)] != news_links.canon(en):
        p.append(f"人工同義詞表已把這個詞給「{manual[okey(t)]}」")
    return p


def _claude_json(prompt: str) -> dict:
    exe = shutil.which("claude")
    if not exe:
        raise RuntimeError("找不到 claude CLI")
    cmd = [exe, "-p", "--output-format", "text", "--tools", "", "--strict-mcp-config", "--mcp-config",
           '{"mcpServers":{}}', "--disable-slash-commands", "--setting-sources", ""]
    res = subprocess.run(cmd, input=prompt, capture_output=True, text=True, timeout=900)
    if res.returncode:
        raise RuntimeError(f"claude CLI 結束碼 {res.returncode}：{(res.stderr or res.stdout)[-300:]}")
    out = res.stdout
    i, j = out.find("{"), out.rfind("}")
    if i < 0 or j < i:
        raise RuntimeError(f"claude CLI 沒有回傳 JSON：{out[:200]}")
    return json.loads(out[i:j + 1])


PROMPT = """你要為新聞比對系統列出疾病的{lang}說法。下面每個是英文疾病名（括號內是網站上已有的中文名，可能沒有）。
對每個疾病，列出{lang}新聞、衛教文章實際會用來「專指這個疾病」的說法，0～4 個：
- 只列專指這個病的說法；不要列更大的類別（例如 HER2 positive breast carcinoma 不能給「乳癌」，只能給「HER2陽性乳癌」）。
- 不要列「癌症」「腫瘤」「疾病」「感染」「發炎」「症候群」這類泛稱。
- 罕見病、細分型若新聞不會用通行說法，就給空清單，不要自己翻譯造詞。
- 每個說法是一個詞或短語，不含標點。
只回 JSON：{{"英文疾病名": ["說法", ...], ...}}，鍵照原樣。

{items}"""


PROMPT_OTHER = """You are listing disease names for a news-matching system. Language: {lang}.
Each item below is an English disease name (in brackets: a name already shown on the website, may be missing).
For each disease, give 0-4 terms that news articles and patient-education articles in {lang} actually use to refer
specifically to THIS disease:
- Only terms that mean this specific disease; never a broader category (e.g. for "HER2-positive breast carcinoma"
  do not give the plain word for breast cancer; for "rheumatoid arthritis" do not give the plain word for arthritis).
- Never generic words such as cancer, tumour, disease, infection, inflammation, syndrome, pain.
- For rare diseases or subtypes that news would not name in {lang}, return an empty list; do not invent translations.
- Each term is a single word or short phrase without punctuation, written as it appears in {lang} news.
{english_note}Reply with JSON only: {{"english disease name": ["term", ...], ...}}, keys exactly as given.

{items}"""


def _cache_path() -> Path | None:
    if not CACHE_DIR:
        return None
    key = SITE.project if SITE.lang == "zh" else SITE.lang
    return Path(CACHE_DIR) / f"{key}.json"


def ask_llm(batch: dict[str, set[str]]) -> dict[str, list[str]]:
    cp = _cache_path()
    cache = _load(cp, {}) if cp else {}
    ask = {en: zh for en, zh in batch.items() if en not in cache}
    got_all: dict[str, list[str]] = {}
    if ask:
        if SITE.lang == "zh":
            items = "\n".join(f"- {en}" + (f"（{'、'.join(sorted(zh))}）" if zh else "") for en, zh in ask.items())
            got = _claude_json(PROMPT.format(lang=LANG_NAME, items=items))
        else:
            items = "\n".join(f"- {en}" + (f" [{'; '.join(sorted(zh))}]" if zh else "") for en, zh in ask.items())
            note = ("- The language is English: give the common everyday or news names (e.g. \"heart attack\" for "
                    "myocardial infarction), not the formal name itself.\n") if SITE.lang == "en" else ""
            got = _claude_json(PROMPT_OTHER.format(lang=LANG_NAME, items=items, english_note=note))
        norm_ = {k.strip().lower(): v for k, v in got.items() if isinstance(v, list)}
        for en in ask:
            got_all[en] = [w for w in norm_.get(en, []) if isinstance(w, str)]
        if cp:
            cache = _load(cp, {}) if cp.exists() else {}
            cache.update(got_all)
            cp.parent.mkdir(parents=True, exist_ok=True)
            tmp = cp.with_suffix(f".{os.getpid()}.tmp")
            tmp.write_text(json.dumps(cache, ensure_ascii=False, indent=0), encoding="utf-8")
            tmp.replace(cp)
    return {en: (got_all[en] if en in got_all else cache.get(en, [])) for en in batch}


def assemble(cands: dict[str, dict[str, str]]) -> tuple[dict, dict]:
    """cands：英文病名 → {詞: 來源}。回傳 (收的 {en: {terms, sources}}, 不收的 {en: {詞: 原因}})。"""
    owners: dict[str, set[str]] = {}
    for en, ws in cands.items():
        for w in ws:
            owners.setdefault(okey(w), set()).add(en)
    manual = manual_owner()
    ok, bad = {}, {}
    for en, ws in sorted(cands.items()):
        seen = set()
        for w, src in ws.items():
            w = w.strip()
            if okey(w) in seen:  # 大小寫不同的同一個詞只留第一個
                continue
            seen.add(okey(w))
            pr = term_problems(w, en, owners, manual)
            if pr:
                bad.setdefault(en, {})[w] = "；".join(pr)
            else:
                ok.setdefault(en, {"terms": [], "sources": {}})
                ok[en]["terms"].append(w)
                ok[en]["sources"][w] = src
    return ok, bad


def check() -> list[str]:
    """gate 用：synonyms_auto.json 每個詞都要過 term_problems()，而且要對得到現行預測病名或已列為舊名。"""
    auto = _load(AUTO_FILE, None)
    if auto is None:
        return []
    cands = {en: {w: s for w, s in v.get("sources", {}).items()} for en, v in auto.get("synonyms", {}).items()}
    ok, bad = assemble(cands)
    errs = []
    if bad:
        ex = [f"{en}「{w}」{r}" for en, d in list(bad.items())[:3] for w, r in list(d.items())[:1]]
        errs.append(f"data/news/synonyms_auto.json 有 {sum(len(d) for d in bad.values())} 個詞沒過程式檢查（例：{ex}），"
                    f"請跑 python3 scripts/build_news_synonyms.py")
    for en, v in auto.get("synonyms", {}).items():
        if sorted(v.get("terms", [])) != sorted(v.get("sources", {})):
            errs.append(f"data/news/synonyms_auto.json「{en}」的 terms 與 sources 不一致")
            break
    # 每個現行預測病名都要處理過（claude CLI 給過答案，空清單也算）；新預測由 generate_search_index.py 結尾自動補
    todo = sorted(set(predicted_names()) - set(auto.get("done", {})))
    if todo:
        errs.append(f"有 {len(todo)} 個預測病名還沒產生新聞同義詞（例：{todo[:3]}），請跑 python3 scripts/build_news_synonyms.py")
    return errs


def main(argv: list[str]) -> int:
    if "--check" in argv:
        errs = check()
        for e in errs:
            print("✗", e)
        print("✓ 預測適應症同義詞通過檢查" if not errs else "")
        return 1 if errs else 0
    names = predicted_names()
    auto = _load(AUTO_FILE, {"synonyms": {}, "done": {}})
    done = auto.setdefault("done", {})  # 已處理過（含 LLM 給空清單）的病名 → 日期，不重問
    cands: dict[str, dict[str, str]] = {en: dict(v.get("sources", {})) for en, v in auto.get("synonyms", {}).items()}
    rejected = auto.get("rejected", {})
    for en in list(rejected):
        cands.setdefault(en, {}).update({w: "llm" for w in rejected[en]})
    for en, zh in names.items():
        for w in zh:
            cands.setdefault(en, {}).setdefault(w, "page")
    todo = {en: zh for en, zh in names.items() if en not in done}
    if "--no-llm" not in argv and todo:
        keys = sorted(todo)
        print(f"claude CLI 產生同義詞：{len(keys)} 個預測病名，每批 {BATCH}")
        for i in range(0, len(keys), BATCH):
            batch = {k: todo[k] for k in keys[i:i + BATCH]}
            try:
                got = ask_llm(batch)
            except Exception as e:  # noqa: BLE001
                print(f"  ✗ 第 {i // BATCH + 1} 批失敗（{e}），這批下次再補")
                continue
            for en, ws in got.items():
                for w in ws:
                    cands.setdefault(en, {}).setdefault(norm(w), "llm")
                done[en] = date.today().isoformat()
            print(f"  ✓ 第 {i // BATCH + 1} 批：{sum(len(v) for v in got.values())} 個候選")
    elif "--no-llm" in argv:
        pass
    ok, bad = assemble(cands)
    out = {
        "description": "新聞比對用的預測適應症在地同義詞，由 scripts/build_news_synonyms.py 產生（頁面中文名＋claude CLI，過程式檢查）；"
                       "人工維護的在 synonyms.json。",
        "generated": date.today().isoformat(),
        "synonyms": ok,
        "rejected": {en: d for en, d in bad.items()},
        "done": done,
    }
    AUTO_FILE.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    n_terms = sum(len(v["terms"]) for v in ok.values())
    print(f"✓ 收 {len(ok)} 個病名、{n_terms} 個詞；不收 {sum(len(d) for d in bad.values())} 個；"
          f"已處理 {len(done)}／{len(names)} 個預測病名")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
