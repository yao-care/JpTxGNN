#!/usr/bin/env python3
"""Google News 搜尋 RSS：依本站有預測適應症的在地病名查新聞（2026-12-02 起）。

健康頻道 RSS（google_rss.py）每小時只有幾十則、而且是綜合健康新聞；這支用 data/news/keywords.json 裡
「有預測藥物」（related_drugs 非空）的在地關鍵字逐一查 Google News 搜尋 RSS，抓近 7 天、每個詞最多 PER_QUERY 則。
每小時輪替查 PER_RUN 個詞（依整點時數決定從第幾個開始，不需要狀態檔），全部詞約半天輪一遍。
輸出 data/news/google_search.json（格式同 google_rss.json），比對、去重、產生頁面照舊由 process_news.py 做；
查到的新聞仍要被關鍵字比對到才會上頁面。
"""
import hashlib
import json
import re
import sys
import time
import urllib.parse
from datetime import datetime, timezone
from pathlib import Path

import feedparser

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import news_lang  # noqa: E402

PROJECT_ROOT = Path(__file__).parent.parent.parent
DATA_DIR = PROJECT_ROOT / "data" / "news"

SITE = news_lang.site_for(PROJECT_ROOT)
SEARCH_URL = SITE.search_url()  # 語言與地區照本站（news_lang.SITES，跟 google_rss.py 相同）
PER_RUN = 60      # 每小時查幾個詞（2026-12-02：792 個詞約 13 小時輪一遍）
PER_QUERY = 10    # 每個詞最多收幾則（最新的）
WINDOW = "7d"     # Google News when: 參數


def generate_id(title: str, link: str) -> str:
    return hashlib.sha256(f"{title}:{link}".encode()).hexdigest()[:12]


def clean(text: str) -> str:
    text = re.sub(r"<[^>]+>", "", text or "")
    text = re.sub(r"\s+", " ", text).strip()
    return text[:500]


def query_terms() -> list[str]:
    """有預測藥物的關鍵字的在地詞（排序固定，輪替才穩定）。英文站的在地詞放在 local 鍵；
    英文標準名（en）只在英文站、而且 3 個詞以內時也查（長的罕見病全名查不到新聞）。"""
    kw = json.loads((DATA_DIR / "keywords.json").read_text(encoding="utf-8"))
    terms = set()
    for e in kw.get("indications", []):
        if not e.get("related_drugs"):
            continue
        k = e.get("keywords", {})
        for lang, words in (k.items() if isinstance(k, dict) else []):
            if lang == "en" and not (SITE.lang == "en"):
                continue
            for w in words or []:
                if not isinstance(w, str):
                    continue
                w = w.strip()
                if lang == "en" and len(w.split()) > 3:
                    continue
                if SITE.is_local(w) and len(w) >= SITE.min_len():
                    terms.add(w)
    return sorted(terms)


def this_run(terms: list[str], now: datetime) -> list[str]:
    if not terms:
        return []
    n = min(PER_RUN, len(terms))
    start = (int(now.timestamp() // 3600) * n) % len(terms)
    return [terms[(start + i) % len(terms)] for i in range(n)]


def fetch(term: str) -> list[dict]:
    url = SEARCH_URL.format(q=urllib.parse.quote(f'"{term}" when:{WINDOW}'))
    feed = feedparser.parse(url)
    status = feed.get("status")
    if (status and status >= 400) or (feed.get("bozo") and not feed.entries):
        # feedparser 連線失敗或回錯誤頁不會丟例外，這裡要當成查詢失敗（news_health.py 依 failed 判定全部失敗）
        raise RuntimeError(f"HTTP {status}" if status else str(feed.get("bozo_exception", "無法解析")))
    items = []
    for e in feed.entries:
        title, link = e.get("title", ""), e.get("link", "")
        if not title or not link:
            continue
        pub = e.get("published_parsed")
        published = datetime(*pub[:6], tzinfo=timezone.utc).isoformat() if pub else datetime.now(timezone.utc).isoformat()
        src = e.source.title if hasattr(e, "source") and hasattr(e.source, "title") else "Google News"
        items.append({"id": generate_id(title, link), "title": title, "published": published,
                      "summary": clean(e.get("summary", "")), "sources": [{"name": src, "link": link}],
                      "query": term})
    items.sort(key=lambda x: x["published"], reverse=True)
    return items[:PER_QUERY]


def main() -> int:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    now = datetime.now(timezone.utc)
    terms = query_terms()
    run = this_run(terms, now)
    print(f"Google News 搜尋：關鍵字 {len(terms)} 個，這次查 {len(run)} 個")
    news, seen, failed = [], set(), 0
    for t in run:
        try:
            got = fetch(t)
        except Exception as e:  # noqa: BLE001
            failed += 1
            print(f"  ✗ {t}：{e}")
            continue
        for it in got:
            if it["id"] not in seen:
                seen.add(it["id"])
                news.append(it)
        time.sleep(0.5)
    out = {"source": "google_search", "fetched_at": now.isoformat(), "count": len(news),
           "queries": run, "failed": failed, "news": news}
    (DATA_DIR / "google_search.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"  收 {len(news)} 則（查詢失敗 {failed} 個）")
    return 1 if run and failed == len(run) else 0


if __name__ == "__main__":
    sys.exit(main())
