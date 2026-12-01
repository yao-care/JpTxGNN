#!/usr/bin/env python3
"""概覽表裡跟程式狀態列／張數列同義、每週排程不認的列，照同頁程式列同步（2026-12-01 用戶決定，照 FRTxGNN 81dd592 的 sync_known_row）。

每週許可證排程（母目錄 license_table_sync_20261029.sync_market_rows）只改本站標準的狀態列「日本市販状況」與張數列「承認番号数」。
報告（AI）在同一張或另一張概覽表另寫的同義列（例：KNOWN 裡的標籤）不會跟著事實層更新，一直停在舊數字或舊狀態。
這支把它們的值換成同頁程式列的值：狀態類照狀態列、張數類照張數列。
不動：寫「見上列」的指向寫法（POINTER）、頁上沒有程式列的頁、轉址頁、這一列在查核紀錄 claim／replacement／anchor 裡的（改了會跟紀錄衝突，列出）。

用法：python3 scripts/sync_known_rows.py [--check] [--dry-run] [--touch]
  apply_drug_reviews.py（非 --check）結尾會跑（sync_notes_to_docs.py、每週排程 4b 都經過）；check_seo_docs.py 用 problems() 擋兩列不一致。
"""
import datetime
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DRUGS = ROOT / "docs" / "_drugs"
REVIEWS = ROOT / "docs" / "_data" / "drug_reviews.json"

# ---- 本站設定 ----
STATUS = "日本市販状況"
COUNT = "承認番号数"
KNOWN = {"日本での販売状況": "status", "日本での市場状況": "status"}          # 標籤 → "status" 或 "count"
POINTER = re.compile(r'(?i)^(see\b|siehe\b|見上|見「|voir\b|zie\b|vedi\b|lihat\b|ver\b|consulte\b|上記|上表|参照|se\s)')
# ------------------

ROW = re.compile(r"^\|\s*(?P<lab>[^|]*?)\s*\|(?P<val>[^|]*)\|\s*$")
INACTIVE = ("superseded", "withdrawn", "resolved_by_regeneration")


def _records():
    if not REVIEWS.exists():
        return {}
    out = {}
    for r in json.loads(REVIEWS.read_text(encoding="utf-8")).get("records", []):
        if str(r.get("status", "")).startswith(INACTIVE):
            continue
        f = r.get("file") or f"{r.get('drug')}.md"
        out.setdefault(f, []).extend(str(r.get(k) or "") for k in ("claim", "replacement", "anchor"))
    return out


def _protected(line, lab, val, fields):
    v = val.strip()
    for f in fields:
        f2 = f.strip()
        if not f2:
            continue
        if len(f2) >= 8 and f2 in line:
            return True
        if lab in f2 and v and v in f2:
            return True
    return False


def _is_redirect(t):
    head = t[:3000]
    return 'http-equiv="refresh"' in head or re.search(r"^layout:\s*id_redirect", head, re.M)


def sync_text(text, fields=()):
    """回傳 (新文字, [(標籤, 舊值, 新值)], [受保護的列])"""
    lines = text.split("\n")
    src = {}
    for l in lines:
        m = ROW.match(l)
        if m and m.group("lab") in (STATUS, COUNT) and m.group("lab") not in src:
            src[m.group("lab")] = m.group("val")
    done, skipped = [], []
    for i, l in enumerate(lines):
        m = ROW.match(l)
        if not m or m.group("lab") not in KNOWN:
            continue
        lab, val = m.group("lab"), m.group("val")
        s = src.get(STATUS if KNOWN[lab] == "status" else COUNT)
        if s is None or val.strip() == s.strip() or POINTER.search(val.strip()):
            continue
        if _protected(l, lab, val, fields):
            skipped.append(l.strip())
            continue
        lines[i] = f"| {lab} |{s}|"
        done.append((lab, val.strip(), s.strip()))
    return "\n".join(lines), done, skipped


def problems():
    """gate：同義列的值要跟程式列一樣（指向上列的寫法、受查核紀錄保護的列除外）"""
    recs = _records()
    out = []
    for p in sorted(DRUGS.glob("*.md")):
        t = p.read_text(encoding="utf-8")
        if _is_redirect(t):
            continue
        _, done, _ = sync_text(t, recs.get(p.name, ()))
        out += [f"{p.name}：「{lab}」列（{old}）跟程式列（{new}）不一致（跑 python3 scripts/sync_known_rows.py）" for lab, old, new in done]
    return out


def _touch(t):
    return re.sub(r"^last_modified_at:.*$", f"last_modified_at: {datetime.date.today().isoformat()}", t, count=1, flags=re.M)


def run(only=None, touch_date=False, dry=False):
    recs = _records()
    names = {n if n.endswith(".md") else n + ".md" for n in only} if only else None
    changed, skipped_all = [], []
    for p in sorted(DRUGS.glob("*.md")):
        if names and p.name not in names:
            continue
        raw = p.read_bytes().decode("utf-8")
        crlf = "\r\n" in raw
        t = raw.replace("\r\n", "\n")
        if _is_redirect(t):
            continue
        new, done, skipped = sync_text(t, recs.get(p.name, ()))
        skipped_all += [(p.name, s) for s in skipped]
        if done:
            changed.append(p.name)
            if not dry:
                if touch_date:
                    new = _touch(new)
                p.write_bytes((new.replace("\n", "\r\n") if crlf else new).encode("utf-8"))
    run.skipped = skipped_all
    return changed


if __name__ == "__main__":
    if "--check" in sys.argv:
        ps = problems()
        for x in ps[:50]:
            print(" ✗", x)
        print(f"同義列跟程式列不一致：{len(ps)} 列")
        sys.exit(1 if ps else 0)
    ch = run(touch_date="--touch" in sys.argv, dry="--dry-run" in sys.argv)
    for n, s in getattr(run, "skipped", []):
        print(f" ! 受查核紀錄保護、未同步：{n} {s}")
    print(f"同義列同步：{len(ch)} 頁{'（dry-run）' if '--dry-run' in sys.argv else ''}")
    for n in ch:
        print("  ", n)
