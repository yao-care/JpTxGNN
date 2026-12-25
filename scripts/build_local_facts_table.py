#!/usr/bin/env python3
"""藥物頁「## 日本の収載品目の事実サマリー」（程式產生的在地事實表）的薄殼（JpTxGNN，2026-12-25 建；照 ThTxGNN 試點）。

共用程式在母 repo .claude/local_facts_table_lib.py（由 sync_site_tools.py 同步到 tools/txgnn/.claude/）。
不需要任何新來源：資料全部來自 snapshots/jp_licenses.json.gz 的 drugs[<頁>].local
（scripts/build_license_snapshot.py 產生快照時依證據包 pmda.records 數出來的分布）。

本站放哪些欄（2026-12-25 量測證據包 32,328 筆現行有効紀錄的「非空筆數／相異值數」後才決定，只放快照真的有的）：
  dosage_form  規格・剤形（医薬品マスター原文，2,831 種寫法，95.2% 非空）
  kind         単剤／配合剤（依 scripts/sync_license_tables.py 的 is_combo：医薬品名・規格名或一般名寫「配合」，
               跟本站許可證表、正文件數改寫同一條規則；證據包沒有這個欄位，所以在這裡算出來再存進快照）
沒有放的欄：manufacturer／license_holder／expiry_date（医薬品マスター沒有，證據包全空）、
  approval_date（只有 20 種值，是転換後的収載日，意義未確認，不推測）、
  ingredients（カナ品名，1,840 種，當分布沒有意義）、indication（KEGG 的薬効分類文字，不是本站口徑的事實）。

「現行有効」的判定照本站 scripts/sync_license_tables.py 的 is_cancelled：license_status 不是 cancelled 就是有効
（薬価削除のコードだけ cancelled；没寫＝有効）。

用法：python3 scripts/build_local_facts_table.py [--dry-run] [--refresh] [--check]
"""
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for _p in (ROOT / "tools" / "txgnn" / ".claude", Path("/home/user/txgnn/.claude")):
    if (_p / "local_facts_table_lib.py").exists():
        sys.path.insert(0, str(_p))
        break
import local_facts_table_lib as L  # noqa: E402

_s = importlib.util.spec_from_file_location("jp_slt_for_lf", ROOT / "scripts" / "sync_license_tables.py")
SLT = importlib.util.module_from_spec(_s)
_s.loader.exec_module(SLT)

SOURCE_RECORDS = None       # 證據包 pmda.records 全收（本站只有医薬品マスター一個來源）
HEADING = "## 日本の収載品目の事実サマリー"
BEFORE = [r"^## 安全性に関する考慮事項\b", r"^## 結論と次のステップ\b",
          r"^## 確認記録\b", r"^## 免責事項\b"]
FIELDS = [("dosage_form", "規格・剤形", 8),
          ("kind", "単剤／配合剤", 2)]


def is_valid(r):
    """照 scripts/sync_license_tables.py 的 is_cancelled：license_status が cancelled でなければ有効。"""
    return str(r.get("license_status") or "").lower() != "cancelled"


def local(records):
    """給 scripts/build_license_snapshot.py 用：證據包紀錄 → 快照的 local 區塊（kind は本站の is_combo で算出）。"""
    recs = [dict(r, kind=("combo" if SLT.is_combo(r) else "single")) for r in records or []]
    return L.local_block(recs, FIELDS, source=SOURCE_RECORDS, valid=is_valid)


TEXT = {
    "country": "日本",
    "cols": ["区分", "項目（医薬品マスターの原文）", "収載品目数（有効）"],
    "lead": ("この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。"
             "{drug} のデータには医薬品コードが {total} 件あり、うち有効が {valid} 件、薬価基準から削除済みが {cancelled} 件です。"
             "表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。"),
    "other": "ほか {n} 種類",
    "names": {"single": "単剤", "combo": "配合剤"},
    "tail": ("出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 {valid} 件を集計。"
             "データが更新されるたびにプログラムが集計し直します。参照日：{accessed}"),
    "summary": "{country}の収載品目の事実サマリー（有効な収載品目 {valid} 件を集計）",
    "finding": ("在地差異化（2026-12-25 用戶決定）：把頁面上 AI 寫的在地敘述換成程式產生、可重算的在地事實表；"
                "資料全部來自本站許可證快照（規格・剤形、単剤／配合剤的分布，只數現行有効的収載品目），不需要新來源。"
                "模型預測、證據等級與其他正文不動。"),
    "note": ("表の件数は本レポートで使用している医薬品マスターのデータから数えたもので、"
             "データが変わるたびにプログラムが再計算します。"),
    "source": {"title": "医薬品マスター（薬価基準収載品目）",
               "url": "https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/"},
}

CFG = L.Cfg(ROOT, "jp", HEADING, BEFORE, TEXT, FIELDS, source=SOURCE_RECORDS)

if __name__ == "__main__":
    sys.exit(L.run(CFG))
