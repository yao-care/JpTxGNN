#!/usr/bin/env python3
"""搜尋索引（docs/data/search-index.json）的 drugs[].original 照藥物頁的既存適応症同步。

2026-12-01（用戶決定「不要留沒做完的事」，照 TwTxGNN 第七輪 _sync_originals_from_pages）：
索引的 original 以前取自證據包（KEGG 的薬効分類・疾患名原文，例「消化性潰瘍薬\\n疾患 胃潰瘍 [DS:H01634]」），
跟頁面上依添付文書訂正過的既存適応症對不上（SMART App 與站內搜尋顯示的是索引的值）。
規則：頁面快速概要「既存適応症」格的文字；沒有這格就用 front matter description 的「既存適応症：…」；
都沒有（已知用途頁等）＝空字串（SMART 顯示「—」）。照母目錄 rebuild_search_index.py 截 50 字。
母目錄 rebuild_search_index.py 會沿用索引既有的 original，所以同步一次之後重產不會被改回。

用法：python3 scripts/sync_search_index_originals.py [--check]
apply_drug_reviews.py（非 --check）結尾自動跑；check_seo_docs.py 第 24 項擋不一致。
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "docs" / "data" / "search-index.json"
DRUGS = ROOT / "docs" / "_drugs"
MAXLEN = 50
CELL = re.compile(r"^\| 既存適応症 \| (.*?) \|\s*$", re.M)
DESC = re.compile(r'^description:\s*"(.*)"\s*$', re.M)


def _plain(s):
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    s = s.replace("**", "").replace("<br>", " ")
    return re.sub(r"\s+", " ", s).strip()


def page_original(slug):
    f = DRUGS / f"{slug.replace('-', '_')}.md"
    if not f.exists():
        f = DRUGS / f"{slug}.md"
    if not f.exists():
        return None
    t = f.read_text(encoding="utf-8")
    m = CELL.search(t)
    if m:
        return _plain(m.group(1))[:MAXLEN]
    d = DESC.search(t)
    if d:
        m = re.search(r"既存適応症：(.*)$", d.group(1))
        if m:
            return _plain(m.group(1))[:MAXLEN]
    return ""


def _load():
    raw = INDEX.read_text(encoding="utf-8")
    return raw, json.loads(raw)


def problems():
    _, d = _load()
    out = []
    for x in d.get("drugs", []):
        p = page_original(x.get("slug", ""))
        if p is not None and x.get("original", "") != p:
            out.append(f"{x.get('slug')}：索引「{x.get('original','')[:20]}」≠頁面「{p[:20]}」")
    return out


def run():
    raw, d = _load()
    n = 0
    for x in d.get("drugs", []):
        p = page_original(x.get("slug", ""))
        if p is not None and x.get("original", "") != p:
            x["original"] = p
            n += 1
    if n:
        compact = "\n" not in raw.strip()
        out = json.dumps(d, ensure_ascii=False, separators=(",", ":") if compact and ", " not in raw[:300] else None)
        INDEX.write_text(out + ("\n" if raw.endswith("\n") else ""), encoding="utf-8")
    return n


if __name__ == "__main__":
    if "--check" in sys.argv:
        p = problems()
        for e in p[:20]:
            print("  ✗", e)
        print(f"搜尋索引原適応症：{'✗' if p else '✓'} 跟頁面不一致 {len(p)} 個")
        sys.exit(1 if p else 0)
    print(f"搜尋索引原適応症：已同步 {run()} 個")
