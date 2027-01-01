#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""擋「正文不是本站語言」：藥師報告與已發布的藥物頁都要用本站 docs/_config.yml 的 lang 書寫（2027-01-01）。

為什麼要這一支：2026-09-17 就發生過同一類錯（母 repo .claude/lang_mismatch.20260917.json），
當時量測、清理完畢，偵測也寫好了（母 repo .claude/check_report_language.py），
但**沒有任何一站把它接進 gate**，所以 2027-01-01 建站時又發生（8 國的報告 prompt 整份是捷克文，
UA 據此產了 320 份捷克文報告）。母 CLAUDE.md「檢查寫成程式，不靠人或 AI 每次讀」：
語言正確從此由程式擋；交付前驗證的「每種語言抽樣讀 3 頁」改成額外確認，不是唯一防線。

判定規則是母 repo 的 .claude/report_lang.py（由 sync_site_tools.py 同步到 tools/txgnn/.claude/），
本支只是薄殼：取本站語言、掃 data/notes 與 docs/_drugs、扣掉例外表。

用法：
  python3 scripts/check_report_language.py           # 有不符 exit 1（gate 用同一支的 check_errors()）
  python3 scripts/check_report_language.py --list    # 逐筆列出
兩條獨立的規則都跑：
  A 整頁投票（report_lang.check_text）：整份報告寫錯語言（UA 的 320 份捷克文報告是這一類）。
  B 書寫系統純度（report_lang.script_problems）：整體正確、只有一段或一個字是別的書寫系統
    （Us 的 IgG1қ、Dk 的 auraфasen、Au 的「多毛症」標題、SA 的「ال供」；CZ 2026-12-26 建站時已針對
    西里爾字母做過，這裡一般化到 44 站）。A 抓不到 B 的情形，B 也抓不到 A 的，兩條都要。
例外表 config/report_language_exceptions.json：
  {"pages": {"<檔名>": "理由"}, "notes": {"<藥>": "理由"}, "allow_scripts": ["arabic"]}
每筆都要寫理由；allow_scripts 是本站資料源本來就會帶的書寫系統（例 LB 的 MoPH 有阿拉伯文名稱）。
沒有例外表＝一頁都不准。
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for _c in (ROOT / "tools" / "txgnn" / ".claude", ROOT.parent / "txgnn" / ".claude"):
    if (_c / "report_lang.py").exists():
        sys.path.insert(0, str(_c))
        break
try:
    import report_lang as rl  # noqa: E402
except ImportError as exc:  # 讀不到規則就停，不要靜默通過
    print(f"✗ 找不到 report_lang.py（tools/txgnn/.claude 或母 repo .claude）：{exc}")
    sys.exit(2)

EXC = ROOT / "config" / "report_language_exceptions.json"


def site_lang() -> str:
    cfg = ROOT / "docs" / "_config.yml"
    if cfg.exists():
        for line in cfg.read_text(encoding="utf-8").splitlines():
            if line.strip().startswith("lang:"):
                return line.split(":", 1)[1].strip().strip("'\"")
    fy = ROOT / "config" / "fields.yaml"
    if fy.exists():
        for line in fy.read_text(encoding="utf-8").splitlines():
            if line.strip().startswith("language:"):
                return line.split(":", 1)[1].strip().strip("'\"")
    print("✗ 找不到本站語言（docs/_config.yml 的 lang 或 config/fields.yaml 的 language）")
    sys.exit(2)


def exceptions() -> dict:
    if EXC.exists():
        return json.loads(EXC.read_text(encoding="utf-8"))
    return {"pages": {}, "notes": {}}


def _why(raw: str, want: str, allow) -> str | None:
    """A 整頁投票 + B 書寫系統純度，兩條規則都跑。"""
    why = rl.check_text(raw, want)
    bad = rl.script_problems(raw, want, allow)
    parts = ([why] if why else []) + ([f"出現本站不用的書寫系統 {'、'.join(bad)}"] if bad else [])
    return "；".join(parts) or None


def scan():
    """回傳 [(類別, 名稱, 理由)]；類別＝pages／notes。"""
    want = site_lang()
    exc = exceptions()
    allow = tuple(exc.get("allow_scripts", ()))
    hits = []
    for f in sorted((ROOT / "docs" / "_drugs").glob("*.md")):
        raw = f.read_text(encoding="utf-8", errors="replace")
        if "layout: id_redirect" in raw[:800]:   # 轉址頁沒有正文
            continue
        if f.name in exc.get("pages", {}):
            continue
        why = _why(raw, want, allow)
        if why:
            hits.append(("pages", f.name, why))
    nd = ROOT / "data" / "notes"
    if nd.is_dir():
        for f in sorted(nd.glob("*/drug_pharmacist_notes.md")):
            if f.parent.name in exc.get("notes", {}):
                continue
            why = _why(f.read_text(encoding="utf-8", errors="replace"), want, allow)
            if why:
                hits.append(("notes", f.parent.name, why))
    return hits


def check_errors(include_notes: bool = False):
    """gate（check_seo_docs.py）只擋已發布的藥物頁：data/notes 是本機資料，
    janitor 刪掉之後由 Release 還原，採用這條規則之前產的舊報告會讓每週排程整個停住。
    新產的報告由 scripts/batch_generate_reports.py 當場擋（產完就驗，錯的不留），
    舊報告重產後若還是錯的語言，頁面這一關會擋下來。"""
    hits = [h for h in scan() if include_notes or h[0] == "pages"]
    if not hits:
        return []
    page = [h for h in hits if h[0] == "pages"]
    note = [h for h in hits if h[0] == "notes"]
    msg = []
    if page:
        msg.append(f"藥物頁正文的語言不對 {len(page)} 頁（本站 {rl.base_lang(site_lang())}）："
                   + "；".join(f"{n}（{w}）" for _, n, w in page[:5]))
    if note:
        msg.append(f"藥師報告的語言不對 {len(note)} 份（本站 {rl.base_lang(site_lang())}）："
                   + "；".join(f"{n}（{w}）" for _, n, w in note[:5]))
    return msg


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--list", action="store_true")
    a = ap.parse_args()
    hits = scan()
    if a.list:
        for kind, name, why in hits:
            print(f"{kind}\t{name}\t{why}")
    print(f"報告語言檢查（本站 {rl.base_lang(site_lang())}）：" + ("✓" if not hits else f"✗ {len(hits)} 筆"))
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main())
