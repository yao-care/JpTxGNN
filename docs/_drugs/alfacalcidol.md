---
layout: default
title: Alfacalcidol
parent: モデル予測のみ
nav_order: 18
evidence_level: L5
indication_count: 3
monitor_inn: "alfacalcidol"
predicted_indications: ["craniofacial conodysplasia", "acromesomelic dysplasia, Campailla Martinelli type", "renal tubular acidosis"]
last_modified_at: 2026-12-01
description: "Alfacalcidol：予測新適応症は頭蓋顔面円錐異形成（エビデンスレベル L5）。既存適応症：慢性腎不全等におけるビタミンD代謝異常に伴う諸症状の改善、骨粗鬆症。スコアはTxGNNモデル（ディープラーニング）によるもので、関連疾患間でモデルが学習した類似性を反映している可能性があり、生物学的エビデンスではありません。"
---

# Alfacalcidol
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **3** 件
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

## アルファカルシドール：頭蓋顔面円錐異形成
{: .text-alpha }

## 一言要約

アルファカルシドールは活性型ビタミン D の前駆体で、ナレッジグラフ上では副甲状腺機能亢進症、線維性骨炎、副甲状腺機能低下症、腎性骨異栄養症との関連が記録されています。
TxGNN モデルは**頭蓋顔面円錐異形成 (craniofacial conodysplasia)** に有効である可能性を予測しています。ただし、この疾患を直接検討した臨床試験や文献は **0 件**で、モデル予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 慢性腎不全、副甲状腺機能低下症、ビタミンD抵抗性クル病・骨軟化症（内用液は未熟児を含む）におけるビタミンD代謝異常に伴う諸症状（低カルシウム血症、テタニー、骨痛、骨病変等）の改善／骨粗鬆症 |
| 予測新規適応症 | 頭蓋顔面円錐異形成 |
| TxGNN 予測スコア | 0.9955 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 36 件／全 36 件） |
| 承認番号数 | 36 件（有効 36 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-alfacalcidol-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載がなく、確認できません。ナレッジグラフ上の関連は副甲状腺機能亢進症、線維性骨炎、副甲状腺機能低下症、腎性骨異栄養症（承認適応症ではなく、ナレッジグラフに記録された関係）」でした。訂正：添付文書（ワンアルファ錠0.25μg、アルファロール内用液0.5μg／mL）の効能又は効果は「慢性腎不全、副甲状腺機能低下症、ビタミンD抵抗性クル病・骨軟化症（内用液は未熟児を含む）におけるビタミンD代謝異常に伴う諸症状（低カルシウム血症、テタニー、骨痛、骨病変等）の改善／骨粗鬆症」です。元の記載「日本の承認情報に適応症の記載がなく、確認できません。ナレッジグラフ上の関連は副甲状腺機能亢進症、線維性骨炎、副甲状腺機能低下症、腎性骨異栄養症（承認適応症ではなく、ナレッジグラフに記録された関係）」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ワンアルファ錠0.25μg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00057673、2024年2月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00057673)；[添付文書（効能又は効果）：アルファロール内用液0.5μg／mL（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00051577、2024年2月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00051577)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-alfacalcidol-1 -->

## この予測が妥当である理由

アルファカルシドールは肝臓で水酸化されて活性型ビタミン D（カルシトリオール）になるプロドラッグです。カルシトリオールはカルシウムとリン酸の恒常性、および骨のミネラル化を調節します。ChEMBL（EMBL-EBI）に登録されている Alfacalcidol の作用機序（非公式訳）：「ビタミンD受容体作動薬」。英語原文："Vitamin D receptor agonist"（[ChEMBL CHEMBL1601669 (alfacalcidol): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1601669)、CC BY-SA 3.0、参照日 2026-11-19）。

予測された疾患は希少な骨格形成異常症です。骨代謝を支える薬剤という点で関連づけることはできますが、この関連は TxGNN の予測にもとづく推測にとどまります。ビタミン D の補充が骨格異形成の根本的な原因を改善するとは考えにくく、機序面での裏付けは現時点では弱いといえます。

既存の関連疾患（副甲状腺機能異常や腎性骨異栄養症）との類似性についても、まだ評価されていません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

### 参考：同じ薬の他の予測候補

予測順位 3 位の**尿細管性アシドーシス**（スコア 0.9927）には、5 編の症例報告・症例集積があります。いずれも、尿細管性アシドーシスに伴う骨軟化症にアルファカルシドールを含む治療を行った報告で、シェーグレン症候群に合併した例が複数あります。

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [22740247](https://pubmed.ncbi.nlm.nih.gov/22740247/) | 2013 | 症例報告 | Modern Rheumatology | シェーグレン症候群に伴う尿細管性アシドーシス性骨軟化症に、重曹・リセドロン酸・アルファカルシドール・プレドニゾロンを併用。24 か月で骨密度が正常化 |
| [11518137](https://pubmed.ncbi.nlm.nih.gov/11518137/) | 2001 | 症例報告 | Internal Medicine | シェーグレン症候群・関節リウマチ・1 型尿細管性アシドーシスに伴う骨軟化症で、アルカリ補充を含む治療により速やかに改善 |
| [33398781](https://pubmed.ncbi.nlm.nih.gov/33398781/) | 2021 | 症例報告 | CEN Case Reports | 非典型的な尿細管性アシドーシスとビタミン D 欠乏による骨軟化症。活性型ビタミン D による治療歴あり |
| [28509074](https://pubmed.ncbi.nlm.nih.gov/28509074/) | 2012 | 症例報告 | CEN Case Reports | シェーグレン症候群に伴う尿細管性アシドーシスによる骨軟化症の報告と文献レビュー |
| [36412607](https://pubmed.ncbi.nlm.nih.gov/36412607/) | 2023 | 症例報告 | Kidney & Blood Pressure Research | ゾレドロン酸に関連した腎性ファンコニ症候群と遠位型尿細管性アシドーシスによる重度の低リン血症 |

これらは症例報告が中心で、アルファカルシドール単独の効果を示すものではありません。

<!-- review:begin jp-lt-20261225-alfacalcidol-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Alfacalcidol を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT03183557](https://clinicaltrials.gov/study/NCT03183557) | Efficacy of Zoledronic Acid in Osteoporosis | Phase 2 | Unknown | 100 | Yukio Nakamura | 2017-10-12 – 2025-06-08 |
| [NCT01974167](https://clinicaltrials.gov/study/NCT01974167) | Eldecalcitol for GLucocorticoid Induced OsteopoRosIs Versus Alfacalcidol | N/A | Unknown | 400 | Nara Hospital Kinki University Faculty of Medicine | 2013-12 |
| [NCT01020253](https://clinicaltrials.gov/study/NCT01020253) | The Effectiveness of Two Osteoporosis Drugs on Prosthetic Bone Mineral Density (BMD) Loss After Total Hip Arthroplasty(THA) | N/A | Unknown | 60 | Department of orthopaedic surgery, Yokohama City University | 2006-01 |
| [NCT00828347](https://clinicaltrials.gov/study/NCT00828347) | Maintenance Vitamin D Therapy for Secondary Hyperparathyroidism (2HPT) | N/A | Completed | 35 | Kumamoto University Hospital | 2008-01 – 2009-07 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 4 件のうち 4 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-alfacalcidol-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620003509 | アルファロール内用液０．５μｇ／ｍＬ | 有効 |
| 620003508 | アルファロール散１μｇ／ｇ | 有効 |

上表はデータ上の 36 件のうち 2 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-alfacalcidol-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Alfacalcidol のデータには医薬品コードが 36 件あり、うち有効が 36 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | カプセル | 3 |
| 規格・剤形 | 液０．５μｇ／ｍＬ | 1 |
| 規格・剤形 | 散１μｇ／ｇ | 1 |
| 規格・剤形 | カプセル０．２５μｇ | 1 |
| 規格・剤形 | カプセル０．５μｇ | 1 |
| 規格・剤形 | カプセル１μｇ | 1 |
| 規格・剤形 | カプセル３μｇ | 1 |
| 規格・剤形 | 錠０．２５μｇ | 1 |
| 規格・剤形 | ほか 26 種類 | 26 |
| 単剤／配合剤 | 単剤 | 36 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 36 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-alfacalcidol-1 -->

## 安全性に関する考慮事項

安全性情報については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
頭蓋顔面円錐異形成を直接検討した臨床試験・文献がなく、TxGNN の予測のみのためエビデンスレベルは L5 です。作用機序上の関連も推測の域を出ません。

**進める場合に必要なもの：**
- 頭蓋顔面円錐異形成に関する病態・既存治療の文献調査
- 詳細な作用機序データ（MOA）の補充
- 添付文書にもとづく警告・禁忌の確認
- 尿細管性アシドーシスなど、文献の裏付けがある他の予測候補を優先して検討するかどうかの判断

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を ChEMBL データベースの抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え（2026-11-20 改訂、旧版は記録に保存） | [ChEMBL CHEMBL1601669 (alfacalcidol): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1601669) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載がなく、確認できません。ナレッジ→慢性腎不全、副甲状腺機能低下症、ビタミンD抵抗性クル病・骨軟化症（内用液は未熟児を含む）に… | 訂正 | [添付文書（効能又は効果）：ワンアルファ錠0.25μg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00057673、2024年2月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00057673)；[添付文書（効能又は効果）：アルファロール内用液0.5μg／mL（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00051577、2024年2月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00051577)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：日本の承認情報に適応症の記載がなく、確認できません。→慢性腎不全等におけるビタミンD代謝異常に伴う諸症状の改善、骨粗鬆症 | 訂正 | [添付文書（効能又は効果）：ワンアルファ錠0.25μg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00057673、2024年2月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00057673)；[添付文書（効能又は効果）：アルファロール内用液0.5μg／mL（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00051577、2024年2月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00051577)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 36 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 4 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：アルファロール、ワンアルファ

**販売名（規格別）**：アルファロールカプセル0.25μg、アルファロールカプセル0.5μg、アルファロールカプセル1μg、アルファロールカプセル3μg、アルファロール内用液0.5μg/mL、アルファロール散1μg/g
<!-- brand-names:end -->

