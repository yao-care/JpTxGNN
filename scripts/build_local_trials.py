#!/usr/bin/env python3
"""藥物頁「## 日本で登録されている臨床試験」（在地試驗表）的薄殼（JpTxGNN，2026-12-25 建；照 ThTxGNN 試點）。

共用程式在母 repo .claude/local_trials_lib.py（由 sync_site_tools.py 同步到 tools/txgnn/.claude/），
為什麼要有這個區塊、跟既有「臨床試験エビデンス」有什麼不同，都寫在那支的檔頭。
本檔只放本站差異：國別代碼（CTG 的 LocationCountry）、日文字樣、插入位置、紀錄 id 前綴。

試験名と実施医療機関名は**ClinicalTrials.gov の登録原文のまま（翻訳しない）**。

用法（repo 根目錄）：
  python3 scripts/build_local_trials.py [--dry-run] [--check] [--check-online]
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for _p in (ROOT / "tools" / "txgnn" / ".claude", Path("/home/user/txgnn/.claude")):
    if (_p / "local_trials_lib.py").exists():
        sys.path.insert(0, str(_p))
        break
import local_trials_lib as L  # noqa: E402

COUNTRY = "Japan"
HEADING = "## 日本で登録されている臨床試験"
BEFORE = [r"^## 日本市販情報\b", r"^## 安全性に関する考慮事項\b", r"^## 結論と次のステップ\b",
          r"^## 確認記録\b", r"^## 免責事項\b"]

TEXT = {
    "country": "日本",
    "cols": ["登録番号", "試験名", "試験相", "ステータス", "目標症例数", "日本の実施医療機関", "期間"],
    "lead": ("この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、{drug} を介入として用い、"
             "かつ実施医療機関が少なくとも 1 施設{country}にある試験を示しています。"
             "本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、"
             "この表は「この薬は{country}で登録された試験があるか」に答えるものです。"
             "試験名と実施医療機関名は登録原文のままで、翻訳していません。"
             "試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。"),
    "fac_sep": " • ",   # 分隔符：CTG の施設名には「;」「 / 」「 | 」だけでなく「 · 」も含まれる（「General Rehabilitation Center · Midori Hospital」）。2026-12-25 に日本の全施設名 20,706 件で実測し、「 • 」は 0 件
    "fac_more": " ほか {n} 施設",
    "tail": ("出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。"
             "該当 {total} 件のうち {shown} 件を試験相と目標症例数の順に表示。参照日：{accessed}"),
    "summary": "{country}で登録されている臨床試験 {n} 件（ClinicalTrials.gov を実施医療機関の国で絞り込み）",
    "finding": ("在地差異化（2026-12-25 用戶決定）：本站沒有可程式取得的在地仿單（KEGG 的授權另有限制），"
                "差異化靠 CTG 國別篩選的在地試驗表。只收本藥是介入、而且至少一個實施醫療機關在日本的登記試驗；"
                "欄位照登錄原文、不翻譯，不寫 AI 的結論。模型預測、證據等級與其他正文不動。"),
    "note": ("この表は登録情報のみを示します。登録は有効性の証拠ではなく、本ページのエビデンスレベルは変更していません。"),
}

CFG = L.Cfg(ROOT, "jp", COUNTRY, HEADING, BEFORE, TEXT)

if __name__ == "__main__":
    sys.exit(L.run(CFG))
