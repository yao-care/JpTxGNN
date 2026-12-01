---
layout: default
title: Valsartan
parent: 中エビデンスレベル
nav_order: 331
evidence_level: L4
indication_count: 6
last_modified_at: 2026-11-24
description: "Valsartan：予測新適応症は悪性高血圧性腎疾患 (malignant hypertensive renal disease)（エビデンスレベル L4）。既存適応症：高血圧症"
monitor_inn: "Valsartan"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "Braddock syndrome", "chronic pulmonary heart disease", "Prinzmetal angina"]
---

# Valsartan
{: .fs-9 }

エビデンスレベル: **L4** | 予測適応症: **6** 件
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

## バルサルタン：高血圧症から悪性高血圧性腎疾患へ
{: .text-alpha }

## 一言要約

バルサルタンはアンジオテンシンII受容体拮抗薬（ARB）で、元々高血圧症の治療に使用されていました。
TxGNN モデルは**悪性高血圧性腎疾患 (malignant hypertensive renal disease)** に有効である可能性を予測していますが、直接の臨床試験はなく、裏付けとなる文献は **1 編**（動物試験、かつ別薬剤を対象としたもの）にとどまります。現時点ではモデル予測を中心とした段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 高血圧症 |
| 予測新規適応症 | 悪性高血圧性腎疾患 (malignant hypertensive renal disease) |
| TxGNN 予測スコア | 0.9997 |
| エビデンスレベル | L4 |
| 日本市販状況 | 販売中（有効な承認 19 件以上） |
| 承認番号数 | 20 件以上 |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Valsartan の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「アンジオテンシンIIは、アンジオテンシン変換酵素（ACE、キニナーゼII）により触媒される反応によってアンジオテンシンIから生成される。アンジオテンシンIIはレニン-アンジオテンシン系の主要な昇圧物質であり、その作用には血管収縮、アルドステロンの合成及び分泌の刺激、心臓刺激並びにナトリウムの腎再吸収が含まれる。[…] Diovan（バルサルタン）は、血管平滑筋や副腎など多くの組織において、アンジオテンシンIIのAT 1受容体への結合を選択的に遮断することにより、アンジオテンシンIIの血管収縮作用及びアルドステロン分泌作用を遮断する。」英語原文："Angiotensin II is formed from angiotensin I in a reaction catalyzed by angiotensin-converting enzyme (ACE, kininase II). Angiotensin II is the principal pressor agent of the renin-angiotensin system, with effects that include vasoconstriction, stimulation of synthesis and release of aldosterone, cardiac stimulation, and renal reabsorption of sodium. […] Diovan (valsartan) blocks the vasoconstrictor and aldosterone-secreting effects of angiotensin II by selectively blocking the binding of angiotensin II to the AT 1 receptor in many tissues, such as vascular smooth muscle and the adrenal gland."（[DailyMed: Diovan (valsartan) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5ddba454-f3e6-43c2-a7a6-58365d297213)、版 2026-08-11、参照日 2026-11-19）。既知の情報によると、バルサルタンは AT1 受容体を遮断する ARB に分類され、高血圧症での有効性が確立されています。

悪性高血圧では、アンジオテンシンII の上昇が腎血管障害の一因になると考えられています。AT1 受容体遮断により、血圧とは別に腎血管の傷害や炎症を抑える可能性があり、機序的には適用可能と考えられます。

ただし、裏付けとなる論文（PMID 24368192）はエンドセリン拮抗薬アボセンタンの動物試験で、バルサルタン自体の直接的なエビデンスではありません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [24368192](https://pubmed.ncbi.nlm.nih.gov/24368192/) | 2014 | 動物試験 | Pharmacological Research | ヒトレニン・アンジオテンシノーゲン遺伝子導入ラットで、アボセンタン（エンドセリン拮抗薬）が水分貯留を起こさない用量で高血圧性腎症に保護効果を示した（バルサルタンではなく間接的な根拠） |

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622348201 | バルサルタン錠８０ｍｇ「ＪＧ」 | 有効 |
| 622346601 | バルサルタン錠８０ｍｇ「ＦＦＰ」 | 有効 |
| 670443044 | ディオバン錠８０ｍｇ（選） | 有効 |
| 610443042 | ディオバン錠２０ｍｇ | 有効 |
| 622359601 | バルサルタン錠８０ｍｇ「日医工」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lic-20261201s-valsartan-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「上記を含む 20 件の承認が現在有効です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-valsartan-1 -->

## 安全性に関する考慮事項

- **禁忌（モデル上の関連）**：添付文書の記載ではなく、TxGNNモデル（ディープラーニング）が学習した関連疾患間の類似性に基づく情報であり、生物学的な根拠ではありません。肝不全・肝疾患、膵炎、血管性浮腫（遺伝性・ACE/RAS遮断薬誘発性を含む）、全身性エリテマトーデス、糖尿病・糖尿病性ケトアシドーシス、好中球減少・無顆粒球症、低血圧、無尿、腎動脈閉塞、腎機能障害、痛風、高カルシウム血症、カリウム欠乏などが関連疾患として挙げられています。
- **薬物相互作用**：計 100 件が確認されています。
  - **重大（Major）**：塩化カリウム、炭酸水素カリウム（高カリウム血症のリスク）
  - **中等度（Moderate）**：各種インスリン製剤、エキセナチド、ヒドロコルチゾン、エルクサドリン、ポリエチレングリコール（電解質配合）など

添付文書の警告・禁忌の詳細は、PMDA の添付文書で確認してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測先の悪性高血圧性腎疾患には、臨床試験がなく、文献も別薬剤の動物試験 1 編のみで、バルサルタン自体の根拠が不足しています。なお、日本での件数と状態はクイック概要と日本市販情報の表にあります。

<!-- review:begin jp-lic-20261201s-valsartan-2 -->

> **確認による訂正（2026-12-01）**：元の記載は「なお日本では販売されており、有効な承認が 20 件あります。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-valsartan-2 -->

**進める場合に必要なもの：**
- バルサルタンを直接評価した前臨床・臨床データ（悪性高血圧に伴う腎障害を対象としたもの）
- DrugBank からの作用機序（MOA）データの補充
- PMDA 添付文書の警告・禁忌の取得と解析（安全性スクリーニングの前提）
- 市販状況の確認（現行の承認・供給状況）
- 次点候補として、悪性腎血管性高血圧（ARB クラスの動物データあり）や、慢性肺性心（観察研究が多数）の評価も検討

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Diovan (valsartan) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5ddba454-f3e6-43c2-a7a6-58365d297213) |
| 2026-12-01 | 「上記を含む 20 件の承認が現在有効です。」→（削除） | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 「なお日本では販売されており、有効な承認が 20 件あります。」→なお、日本での件数と状態はクイック概要と日本市販情報の表にあります。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ディオバン

**販売名（規格別）**：ディオバンOD錠160mg、ディオバンOD錠20mg、ディオバンOD錠40mg、ディオバンOD錠80mg、ディオバン錠160mg、ディオバン錠20mg、ディオバン錠40mg、ディオバン錠80mg、バルサルタン20mg錠、バルサルタン40mg錠、バルサルタンOD錠160mg、バルサルタンOD錠20mg、バルサルタンOD錠40mg、バルサルタンOD錠80mg、バルサルタン錠160mg、バルサルタン錠20mg、バルサルタン錠40mg、バルサルタン錠80mg

**配合剤（この成分を含む）**：アムバロ配合OD錠、アムバロ配合錠、エックスフォージ配合OD錠、エックスフォージ配合錠、コディオ配合錠EX、コディオ配合錠MD、バルヒディオ配合錠EX、バルヒディオ配合錠MD
<!-- brand-names:end -->

