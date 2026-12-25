---
layout: default
title: Denosumab
parent: モデル予測のみ
nav_order: 88
evidence_level: L5
indication_count: 2
monitor_inn: "Denosumab"
predicted_indications: ["severe nonproliferative diabetic retinopathy", "diabetic retinopathy"]
last_modified_at: 2026-11-24
description: "Denosumab：予測新適応症は重症非増殖性糖尿病網膜症 (Severe Nonproliferative Diabetic Retinopathy)（エビデンスレベル L5）。既存適応症：骨粗鬆症（閉経後骨粗鬆症、薬剤性骨粗鬆症）"
---

# Denosumab
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **2** 件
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

## デノスマブ：骨粗鬆症から重症非増殖性糖尿病網膜症へ
{: .text-alpha }

## 一言要約

デノスマブは RANKL を標的とする薬で、元々骨粗鬆症（閉経後骨粗鬆症、薬剤性骨粗鬆症を含む）の治療に使用されていました。
TxGNN モデルは**重症非増殖性糖尿病網膜症 (Severe Nonproliferative Diabetic Retinopathy)** に有効である可能性を予測していますが、この予測を直接支持する臨床試験や文献はありません。
関連する疾患である**糖尿病網膜症**については、周辺的な文献が **2 編**あるのみで、エビデンスは限定的です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 骨粗鬆症（閉経後骨粗鬆症、薬剤性骨粗鬆症） |
| 予測新規適応症 | 重症非増殖性糖尿病網膜症 (Severe Nonproliferative Diabetic Retinopathy) |
| TxGNN 予測スコア | 0.9963 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 4 件／全 4 件） |
| 承認番号数 | 4 件（有効 4 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Denosumab の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「デノスマブ製剤は、骨吸収を担う細胞である破骨細胞の形成、機能及び生存に必須の膜貫通型又は可溶型タンパク質であるRANKLに結合する。デノスマブ製剤は、RANKLが破骨細胞及びその前駆細胞の表面にある受容体RANKを活性化することを阻止する。」英語原文："Denosumab products bind to RANKL, a transmembrane or soluble protein essential for the formation, function, and survival of osteoclasts, the cells responsible for bone resorption. Denosumab products prevent RANKL from activating its receptor, RANK, on the surface of osteoclasts and their precursors."（[DailyMed: Conexxence (denosumab) prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=39a0a789-778f-4695-b3a9-61643e6396cd)、版 2026-11-04、参照日 2026-11-19）。既知の情報によると、デノスマブは RANKL を阻害するヒト型モノクローナル抗体で、骨吸収を抑えることで骨粗鬆症での有効性が確認されています。

RANKL/RANK シグナルは、糖尿病における炎症や血管病変との関連が緩やかに示唆されています。ただし、RANKL 阻害が網膜の微小血管疾患に結びつくことを直接示す証拠はなく、この関連性は TxGNN の予測のみに基づいています。

2 位の予測である**糖尿病網膜症**（スコア 0.9923）についても、取得された文献は糖尿病患者での代謝面や微小血管に隣接する利益の可能性を示唆するにとどまり、網膜症のアウトカムを直接扱ったものはありません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

以下は、第 2 位の予測である糖尿病網膜症に対して取得された文献です。第 1 位の予測（重症非増殖性糖尿病網膜症）に対する文献はありません。

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [38899553](https://pubmed.ncbi.nlm.nih.gov/38899553/) | 2024 | コホート研究 | Diabetes, Obesity & Metabolism | 骨粗鬆症に対するデノスマブと、2 型糖尿病の発症、微小血管合併症（網膜症を含む）・大血管合併症、全死亡との関連を、実臨床コホートとメタアナリシスで評価。網膜症に特化した結果は示されていません。 |
| [36960265](https://pubmed.ncbi.nlm.nih.gov/36960265/) | 2023 | コホート研究 | Cureus | 2 型糖尿病患者における FRAX による骨折リスク評価の実施状況。網膜症との直接的な関連はありません。 |

<!-- review:begin jp-lt-20261225-denosumab-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Denosumab を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT02156960](https://clinicaltrials.gov/study/NCT02156960) | Changes of Bone Metabolic Markers and Bone Mineral Density After Denosumab and/or Teriparatide Treatment in Japanese Osteoporotic Patients | Phase 4 | Unknown | 100 | Yukio Nakamura | 2014-05 – 2022-11 |
| [NCT01575834](https://clinicaltrials.gov/study/NCT01575834) | Efficacy and Safety of Romosozumab Treatment in Postmenopausal Women With Osteoporosis | Phase 3 | Completed | 7180 | Research Site | 2012-03-15 – 2016-12-28 |
| [NCT01077154](https://clinicaltrials.gov/study/NCT01077154) | Study of Denosumab as Adjuvant Treatment for Women With High Risk Early Breast Cancer Receiving Neoadjuvant or Adjuvant Therapy (D-CARE) | Phase 3 | Terminated | 4509 | Research Site | 2010-06-02 – 2018-03-26 |
| [NCT01345019](https://clinicaltrials.gov/study/NCT01345019) | Denosumab Compared to Zoledronic Acid in the Treatment of Bone Disease in Patients With Multiple Myeloma | Phase 3 | Completed | 1718 | Research Site | 2012-05-17 – 2019-03-29 |
| [NCT00680953](https://clinicaltrials.gov/study/NCT00680953) | Denosumab Fracture Intervention Randomized Placebo Controlled Trial in Japanese Patients With Osteoporosis | Phase 3 | Completed | 1262 | Fukuoka • Osaka • Sapporo ほか 1 施設 | 2008-05 – 2012-07 |
| [NCT03974100](https://clinicaltrials.gov/study/NCT03974100) | Study Investigating PK, PD, Efficacy, Safety, and Immunogenicity of Biosimilar Denosumab (GP2411) in Patients With Postmenopausal Osteoporosis | Phase 3 | Completed | 527 | Sandoz Investigational Site | 2019-07-02 – 2022-04-22 |
| [NCT03324932](https://clinicaltrials.gov/study/NCT03324932) | Efficacy of Denosumab on Normal BMD in Women Receiving Adjuvant Aromatase Inhibitors for Early Breast Cancer | Phase 3 | Active Not Recruiting | 160 | Hisako Ono | 2017-09-25 – 2027-12 |
| [NCT01419717](https://clinicaltrials.gov/study/NCT01419717) | Open-Label Access Protocol of Denosumab for Subjects With Advanced Cancer | Phase 3 | Completed | 129 | Research Site | 2011-11-22 – 2018-08-10 |
| [NCT01973569](https://clinicaltrials.gov/study/NCT01973569) | AMG 162 (Denosumab) Phase 3 Study (DESIRABLE Study) in Participants With Rheumatoid Arthritis on Disease-modifying Antirheumatic Drugs (DMARDs) Treatm… | N/A | Completed | 679 | Tokyo | 2013-10 – 2017-09-19 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 9 件のうち 9 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-denosumab-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 629934601 | プラリアＨＩ皮下注６０ｍｇシリンジ０．５ｍＬ | 有効 |
| 622239101 | プラリア皮下注６０ｍｇシリンジ １ｍＬ | 有効 |

上表はデータ上の 4 件のうち 2 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-denosumab-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Denosumab のデータには医薬品コードが 4 件あり、うち有効が 4 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 注６０ｍｇシリンジ０．５ｍＬ | 1 |
| 規格・剤形 | 注６０ｍｇシリンジ １ｍＬ | 1 |
| 規格・剤形 | 注１２０ｍｇ １．７ｍＬ | 1 |
| 規格・剤形 | 注１２０ｍｇシリンジ１．０ｍＬ １ｍＬ | 1 |
| 単剤／配合剤 | 単剤 | 4 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 4 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-denosumab-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：DDI データベースで 100 件の相互作用が登録されており、いずれも中等度（Moderate）です。主なものは以下のとおりです。
  - 副腎皮質ステロイド（ヒドロコルチゾン、トリアムシノロン、デキサメタゾン、ベタメタゾン、ブデソニド、プレドニゾロン、プレドニゾン、メチルプレドニゾロン）
  - 免疫抑制薬・免疫調節薬（タクロリムス、デュピルマブ、レバミゾール）
  - 抗がん剤・放射性医薬品（メルカプトプリン、トリメトレキサート、イブリツモマブ チウキセタン、トシツモマブ、ヨウ素 131 イオベングアン）
  - 副腎皮質刺激ホルモン製剤（コルチコトロピン、テトラコサクチド）

これ以外の警告・禁忌については、添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測は TxGNN モデルのみに基づいており、重症非増殖性糖尿病網膜症に対する臨床試験も文献もなく（L5）、隣接疾患の文献も網膜症のアウトカムを直接扱っていません。なお、添付文書に基づく安全性の確認はまだ完了していません。

<!-- review:begin jp-lic-20261201s-denosumab-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「なお、日本では販売されており（有効な販売承認は4件中4件）、添付文書に基づく安全性の確認はまだ完了していません。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-denosumab-1 -->

**進める場合に必要なもの：**
- 添付文書（PMDA）の警告・禁忌の取得と解析（安全性スクリーニングの前提条件）
- 詳細な作用機序データ（DrugBank 等）の取得と、RANKL 阻害と網膜微小血管病変との機序的関連の検証
- 糖尿病網膜症のアウトカムを直接評価する前臨床研究または観察研究の探索
- 投与経路の適合性（眼科領域への適用可否）の評価

<!-- review:begin jp-lic-20261106-denosumab-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「日本での承認状況（取り消しの経緯と現行製品の有無）の再確認／投与経路の適合性（眼科領域への適用可否）の評価」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-denosumab-1 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本での承認状況（取り消しの経緯と現行製品の有無）の再確認」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Conexxence (denosumab) prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=39a0a789-778f-4695-b3a9-61643e6396cd) |
| 2026-12-01 | 「なお、日本では販売されており（有効な販売承認は4件中4件）、添付文書に基づく…」→なお、添付文書に基づく安全性の確認はまだ完了していません。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 4 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 9 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：プラリア

**販売名（規格別）**：プラリアHI皮下注60mgシリンジ0.5mL、プラリア皮下注60mgシリンジ 1mL
<!-- brand-names:end -->

