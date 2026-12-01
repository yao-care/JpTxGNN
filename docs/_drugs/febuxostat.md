---
layout: default
title: Febuxostat
parent: 中エビデンスレベル
nav_order: 129
evidence_level: L4
indication_count: 3
monitor_inn: "Febuxostat"
predicted_indications: ["hypouricemia, renal", "hypoxanthine guanine phosphoribosyltransferase partial deficiency", "Lesch-Nyhan syndrome"]
last_modified_at: 2026-11-24
description: "Febuxostat：予測新適応症は腎性低尿酸血症 (hypouricemia, renal)（エビデンスレベル L4）。既存適応症：痛風"
---

# Febuxostat
{: .fs-9 }

エビデンスレベル: **L4** | 予測適応症: **3** 件
{: .fs-6 .fw-300 }

---

## 目次
{: .no_toc .text-delta }

1. TOC
{:toc}

---

<div id="pharmacist" markdown="1">

## 薬剤師評価レポート

</div>

## フェブキソスタット：痛風から腎性低尿酸血症へ
{: .text-alpha }

## 一言要約

フェブキソスタットは非プリン型のキサンチンオキシダーゼ阻害薬で、元々痛風（高尿酸血症）の治療に使用されていました。
TxGNN モデルは**腎性低尿酸血症 (hypouricemia, renal)** に有効である可能性を予測していますが、尿酸がすでに低い疾患であるため機序的な裏付けは乏しく、現在は **1 件の臨床試験**（関連性は低い）と **2 編の文献**があるのみです。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 痛風 |
| 予測新規適応症 | 腎性低尿酸血症 (hypouricemia, renal) |
| TxGNN 予測スコア | 0.9999 |
| エビデンスレベル | L4 |
| 日本市販状況 | 販売中（有効な承認 20 件以上） |
| 承認番号数 | 20 件以上 |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Febuxostat の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「キサンチンオキシダーゼ阻害薬であるULORICは、血清尿酸値を低下させることにより治療効果を発揮する。ULORICは治療濃度において、プリン及びピリミジンの合成及び代謝に関与する他の酵素を阻害しないと考えられる。」英語原文："ULORIC, a xanthine oxidase inhibitor, achieves its therapeutic effect by decreasing serum uric acid. ULORIC is not expected to inhibit other enzymes involved in purine and pyrimidine synthesis and metabolism at therapeutic concentrations."（[DailyMed: Uloric (febuxostat) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=54de10ef-fe5f-4930-b91d-6bbb04c664bd)、版 2025-12-24、参照日 2026-11-19）。既知の情報によると、フェブキソスタットは尿酸生合成抑制薬（キサンチンオキシダーゼ阻害薬）に分類され、痛風での有効性が確立しています。

ただし、腎性低尿酸血症は URAT1 や GLUT9 などの尿酸トランスポーターの異常により、血清尿酸値がもともと低い疾患です。尿酸をさらに下げる薬は、機序的には治療上の意味がありません。

唯一の手がかりは、腎性低尿酸血症に合併しやすい運動後急性腎障害（EIAKI）です。URAT1 変異を持つ 16 歳のサッカー選手で、予防策として本薬が使われた症例報告があります。これは仮説的な位置づけにとどまり、一般的な使用を支持するものではありません。

## 臨床試験エビデンス

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT04398251](https://clinicaltrials.gov/study/NCT04398251) | Phase 4 | 不明 | 100 | 高尿酸血症を伴う結石患者で、尿酸コントロールが結石再発と腎機能に与える影響を検討。腎性低尿酸血症との直接の関連は確認できない |

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [36754409](https://pubmed.ncbi.nlm.nih.gov/36754409/) | 2023 | 症例報告（分類上は Review） | Internal Medicine | URAT1 変異を伴う家族性腎性低尿酸血症のサッカー選手で、再発する運動後急性腎障害の予防にフェブキソスタットの使用を検討 |
| [31650389](https://pubmed.ncbi.nlm.nih.gov/31650389/) | 2020 | Review | Clinical Rheumatology | 低尿酸血症（血清尿酸 2 mg/dL 未満）の病因と臨床対応をまとめた総説 |

## 日本市販情報

件数と状態はクイック概要と下表のとおりです。

<!-- review:begin jp-lic-20261201s-febuxostat-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「現在、日本国内で有効な承認が20件あり、販売されています。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-febuxostat-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622908001 | フェブキソスタット錠２０ｍｇ「ＤＳＥＰ」 | 有効 |
| 622912601 | フェブキソスタット錠４０ｍｇ「杏林」 | 有効 |
| 672057201 | フェブリク錠１０ｍｇ（選） | 有効 |
| 622913301 | フェブキソスタット錠１０ｍｇ「トーワ」 | 有効 |
| 672057401 | フェブリク錠４０ｍｇ（選） | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連疾患**：脳卒中、脳血管障害、脳梗塞、心筋梗塞、冠動脈血栓症、ヘモグロビン異常症（添付文書の記載ではなく、モデルの知識グラフに基づく情報）。心血管系リスクには特に注意が必要です。
- **薬物相互作用**（22 件中、主なもの）：
  - 重大（Major）：メルカプトプリン、アザチオプリン、レフルノミド、テリフルノミド
  - 中等度（Moderate）：テオフィリン類（テオフィリン、アミノフィリン、ジプロフィリン、オキストリフィリン）、メトトレキサート、チオグアニン、クロファラビン、エピルビシン、トラベクテジン、アスパラギナーゼ製剤、インターフェロン ベータ製剤 など

## 結論と次のステップ

**決定：Hold**

**理由：**
- 腎性低尿酸血症は尿酸がもともと低い疾患であり、尿酸を下げる本薬には機序的な根拠がありません。エビデンスも症例レベルの報告と関連性の低い試験 1 件にとどまります。

<!-- review:begin jp-lic-20261106-febuxostat-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「エビデンスも症例レベルの報告と関連性の低い試験 1 件にとどまります。／日本では現在有効な承認がなく、添付文書の警告・禁忌情報も未取得のため、安全性評価を進められません。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-febuxostat-1 -->

**進める場合に必要なもの：**
- PMDA の添付文書（警告・禁忌）の取得と安全性スクリーニング
- 作用機序データの補完（DrugBank など）
- EIAKI 予防という限定的な仮説を検証する臨床研究の設計（尿酸の過度な低下や心血管リスクの評価を含む）
- 参考：同じ予測リストの Lesch-Nyhan 症候群や部分的 HPRT 欠損症は、尿酸産生抑制という点で機序的に整合しており、優先的な検討候補になり得ます。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本では現在有効な承認がなく、添付文書の警告・禁忌情報も未取得のため、安全性評価を進められません」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Uloric (febuxostat) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=54de10ef-fe5f-4930-b91d-6bbb04c664bd) |
| 2026-12-01 | 「現在、日本国内で有効な承認が20件あり、販売されています。」→件数と状態はクイック概要と下表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：フェブリク

**販売名（規格別）**：フェブキソスタット10mg口腔内崩壊錠、フェブキソスタット10mg錠、フェブキソスタット20mg口腔内崩壊錠、フェブキソスタット20mg錠、フェブキソスタットOD錠10mg、フェブキソスタットOD錠20mg、フェブキソスタットOD錠40mg、フェブキソスタット錠10mg、フェブキソスタット錠20mg、フェブキソスタット錠40mg、フェブリク錠10mg、フェブリク錠20mg、フェブリク錠40mg
<!-- brand-names:end -->

