---
layout: default
title: Metformin
parent: モデル予測のみ
nav_order: 204
evidence_level: L5
indication_count: 5
monitor_inn: "Metformin"
predicted_indications: ["focal stiff limb syndrome", "classic stiff person syndrome", "opsismodysplasia", "thiamine-responsive dysfunction syndrome", "drug-induced localized lipodystrophy"]
last_modified_at: 2026-11-24
description: "Metformin：予測新適応症は焦点性スティッフリム症候群 (focal stiff limb syndrome)（エビデンスレベル L5）。既存適応症：2型糖尿病、多嚢胞性卵巣症候群"
---

# Metformin
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **5** 件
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

## メトホルミン：2型糖尿病から焦点性スティッフリム症候群へ
{: .text-alpha }

## 一言要約

メトホルミンは AMPK 活性化作用を持つ血糖降下薬で、元々 2型糖尿病と多嚢胞性卵巣症候群の治療に使用されていました。
TxGNN モデルは**焦点性スティッフリム症候群 (focal stiff limb syndrome)** に有効である可能性を予測していますが、関連する臨床試験は **0 件**、直接支持する文献も **0 編**です。現時点ではモデル予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 2型糖尿病、多嚢胞性卵巣症候群 |
| 予測新規適応症 | 焦点性スティッフリム症候群 (focal stiff limb syndrome) |
| TxGNN 予測スコア | 0.9945 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 20 件以上） |
| 承認番号数 | 20 件以上 |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Metformin の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「メトホルミンは2型糖尿病患者の耐糖能を改善し、基礎血漿グルコース及び食後血漿グルコースの両方を低下させる抗高血糖薬である。メトホルミンは肝臓での糖産生を減少させ、腸管からのグルコース吸収を減少させるとともに、末梢でのグルコースの取り込み及び利用を増加させることによりインスリン感受性を改善する。」英語原文："Metformin is an antihyperglycemic agent which improves glucose tolerance in patients with type 2 diabetes mellitus, lowering both basal and postprandial plasma glucose. Metformin decreases hepatic glucose production, decreases intestinal absorption of glucose, and improves insulin sensitivity by increasing peripheral glucose uptake and utilization."（[DailyMed: Metformin Hydrochloride Er (metformin hydrochloride) prescribing information, Leading Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3dca884d-ec44-496f-9eeb-31fd8fa3f574)、版 2026-09-21、参照日 2026-11-19）。既知の情報によると、メトホルミンは AMPK 活性化を介して肝での糖新生を抑え、インスリン感受性を改善するビグアナイド系血糖降下薬です。

しかし、焦点性スティッフリム症候群は、自己免疫性または GABA 作動性の機能異常が背景にあると考えられる神経疾患です。メトホルミンの代謝作用がこの病態に対処するという確立した根拠はありません。この予測を支える材料は TxGNN のスコアだけです。

同じ予測スコアで上位にある古典的スティッフパーソン症候群も、抗 GAD 抗体を伴う自己免疫性神経疾患です。自己免疫性糖尿病との併存を介した関連が推測されるにとどまり、機序的な裏付けはありません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

<!-- review:begin jp-lt-20261225-metformin-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Metformin を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT05366868](https://clinicaltrials.gov/study/NCT05366868) | Durable Effect of Imeglimin on the Glycemic Control in Patients With Type 2 Diabetes Mellitus | Phase 4 | Active Not Recruiting | 567 | Center Hospital of the National Center for Global Health and Medicine | 2022-05-26 – 2027-03-31 |
| [NCT01123980](https://clinicaltrials.gov/study/NCT01123980) | Comparison of the Blood Sugar Lowering Effect of Biphasic Insulin Aspart 30 and Insulin Glargine Both Combined With Metformin and Glimepiride in Chine… | Phase 4 | Completed | 521 | Novo Nordisk Investigational Site | 2010-05 – 2011-06 |
| [NCT02002221](https://clinicaltrials.gov/study/NCT02002221) | Study of Efficacy and Safety of Vildagliptin as add-on Insulin Therapy in T2DM Patients | Phase 4 | Completed | 156 | Novartis Investigative Site | 2013-12 – 2015-02 |
| [NCT01368081](https://clinicaltrials.gov/study/NCT01368081) | Empagliflozin (BI 10773) Comprehensive add-on Study in Japanese Subjects With Type 2 Diabetes Mellitus | Phase 3 | Completed | 1162 | 1245.52.023 Boehringer Ingelheim Investigational Site • 1245.52.048 Boehringer Ingelheim Investigational Site • 1245.52.012 Boehringer Ingelheim Investigational Site ほか 84 施設 | 2011-05 – 2013-04 |
| [NCT03214380](https://clinicaltrials.gov/study/NCT03214380) | A Study of LY900014 Compared to Insulin Lispro in Participants With Type 2 Diabetes | Phase 3 | Completed | 933 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. • For additional information regarding investigative sites for this trial, contact 1-888-545-5972 Mon - Fri, 9 AM to 4 PM or 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri, 9 AM to 5 PM Eastern Time or speak with your personal physician. • For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician ほか 1 施設 | 2017-07-14 – 2019-03-13 |
| [NCT00713830](https://clinicaltrials.gov/study/NCT00713830) | GLP-1 Receptor Agonist Lixisenatide in Patients With Type 2 Diabetes for Glycemic Control and Safety Evaluation, on Top of Sulfonylurea | Phase 3 | Completed | 859 | Sanofi-Aventis Administrative Office | 2008-07 – 2011-01 |
| [NCT01204294](https://clinicaltrials.gov/study/NCT01204294) | Comprehensive Add on Study in Japan | Phase 3 | Completed | 574 | 1218.78.008 Boehringer Ingelheim Investigational Site • 1218.78.030 Boehringer Ingelheim Investigational Site • 1218.78.017 Boehringer Ingelheim Investigational Site ほか 40 施設 | 2010-09 – 2012-01 |
| [NCT00900146](https://clinicaltrials.gov/study/NCT00900146) | Dose Finding, Safety and Efficacy of Monthly Subcutaneous Canakinumab Administration in Metformin Monotherapy Treated Type 2 Diabetic Patients | Phase 2/3 | Terminated | 556 | National Hospital Organization Nagoya Medical Center • Saiseikai Fukuoka General Hospital • Kyushu Rosai Hospital ほか 9 施設 | 2009-04 – 2010-11 |
| [NCT02752412](https://clinicaltrials.gov/study/NCT02752412) | Efficacy and Safety of LixiLan Versus Insulin Glargine Alone Both With Metformin in Japanese With Type 2 Diabetes Mellitus Inadequately Controlled on… | Phase 3 | Completed | 513 | Investigational Site Number 392002 • Investigational Site Number 392132 • Investigational Site Number 392009 ほか 119 施設 | 2016-05-17 – 2018-10-04 |
| [NCT02068443](https://clinicaltrials.gov/study/NCT02068443) | Comparative Study to Evaluate Efficacy and Safety When Metformin Hydrochloride 500 mg Once Daily is Added on to SYR-322 25 mg in Type 2 Diabetic Patie… | Phase 3 | Completed | 374 | Nagoya • Chiba • Fukuoka ほか 24 施設 | 2014-02 – 2015-02 |
| [NCT00924573](https://clinicaltrials.gov/study/NCT00924573) | Comparative Study of HOE490 O (Glimepiride and Metformin) Compared With Placebo on Top of Glimepiride | Phase 3 | Completed | 189 | Sanofi-Aventis Administrative Office | 2009-05 – 2010-03 |
| [NCT01135433](https://clinicaltrials.gov/study/NCT01135433) | A Study to Assess the Efficacy and Safety of ASP1941 in Combination With Metformin in Type 2 Diabetic Patients | Phase 3 | Completed | 168 | Chugoku • Chūbu • Hokkaido ほか 4 施設 | 2010-05-15 – 2011-11-28 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 18 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-metformin-1 -->

## 日本市販情報

代表的なものを以下に示します。

<!-- review:begin jp-lic-20261106-metformin-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「現在、有効な承認はなく、20 件すべてが取り消し済みです。代表的なものを以下に示します。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-metformin-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620004480 | グリコラン錠２５０ｍｇ | 有効 |
| 621974701 | メトグルコ錠２５０ｍｇ | 有効 |
| 621676001 | メトホルミン塩酸塩錠２５０ｍｇ「ＳＮ」 | 有効 |
| 622822401 | メトホルミン塩酸塩錠２５０ｍｇＭＴ「明治」 | 有効 |
| 622822501 | メトホルミン塩酸塩錠５００ｍｇＭＴ「明治」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-metformin-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Metformin のデータには医薬品コードが 20 件あり、うち有効が 20 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠 | 2 |
| 規格・剤形 | 錠２５０ｍｇ | 2 |
| 規格・剤形 | 錠２５０ｍｇ「ＳＮ」 | 1 |
| 規格・剤形 | 錠２５０ｍｇＭＴ「明治」 | 1 |
| 規格・剤形 | 錠２５０ｍｇＭＴ「ＤＳＥＰ」 | 1 |
| 規格・剤形 | 錠２５０ｍｇＭＴ「三和」 | 1 |
| 規格・剤形 | 錠２５０ｍｇＭＴ「日医工」 | 1 |
| 規格・剤形 | 錠５００ｍｇＭＴ「ＴＥ」 | 1 |
| 規格・剤形 | ほか 10 種類 | 10 |
| 単剤／配合剤 | 単剤 | 20 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 20 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-metformin-1 -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連疾患**（添付文書の記載ではなく、予測モデルの知識グラフに基づく情報）：肝不全、肝疾患、腎疾患、膵炎、胆嚢疾患、うっ血性心不全、下垂体機能低下症、副腎皮質機能不全など
- **薬物相互作用**（100 件を検出。主なもの）：
  - 重大（Major）：アセタゾラミド、エタノール
  - 中等度（Moderate）：ドルテグラビル、アベマシクリブ、ラニチジン、ニフェジピン、イブプロフェン、ヒドロクロロチアジド、エピネフリン、サルブタモールなど
  - 軽度（Minor）：アカルボース、ヒドロコルチゾン外用薬など

添付文書の警告・禁忌の情報は今回得られていないため、詳細は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 臨床試験も文献も存在せず、機序的にも関連が乏しいため、エビデンスは L5（モデル予測のみ）にとどまります。

<!-- review:begin jp-lic-20261106-metformin-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「臨床試験も文献も存在せず、機序的にも関連が乏しいため、エビデンスは L5（モデル予測のみ）にとどまります。／日本では現在有効な承認がなく、添付文書の安全性情報も未確認です。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-metformin-2 -->

**進める場合に必要なもの：**
- 詳細な作用機序データ（MOA）の取得
- 添付文書の警告・禁忌情報の取得と安全性スクリーニング
- スティッフリム症候群に対する前臨床または臨床の裏付け（現状では存在しない）
- 他の予測疾患のうち、相対的に根拠のあるもの（例：ホモ接合型家族性高コレステロール血症は L4 で、培養線維芽細胞でコレステロール代謝への作用を示す in vitro 研究が 1 件あります）の優先的な再評価

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「現在、有効な承認はなく、20 件すべてが取り消し済みです」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「日本では現在有効な承認がなく、添付文書の安全性情報も未確認です」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Metformin Hydrochloride Er (metformin hydrochloride) prescribing information, Leading Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3dca884d-ec44-496f-9eeb-31fd8fa3f574) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 20 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 12 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：グリコラン、メトグルコ

**販売名（規格別）**：グリコラン錠250mg、メトグルコ錠250mg、メトグルコ錠500mg、メトホルミン塩酸塩250mgMT錠、メトホルミン塩酸塩500mgMT錠、メトホルミン塩酸塩錠250mgMT、メトホルミン塩酸塩錠250mg、メトホルミン塩酸塩錠500mgMT

**配合剤（この成分を含む）**：エクメット配合錠HD、エクメット配合錠LD、メホビル配合錠HD、メホビル配合錠LD
<!-- brand-names:end -->

