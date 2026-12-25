---
layout: default
title: Ipragliflozin
parent: モデル予測のみ
nav_order: 164
evidence_level: L5
indication_count: 7
monitor_inn: "Ipragliflozin"
predicted_indications: ["opsismodysplasia", "thiamine-responsive dysfunction syndrome", "focal stiff limb syndrome", "classic stiff person syndrome", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy"]
last_modified_at: 2026-11-24
description: "Ipragliflozin：予測新適応症はオプシスモ異形成症 (Opsismodysplasia)（エビデンスレベル L5）。既存適応症：2 型糖尿病"
---

# Ipragliflozin
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **7** 件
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

## イプラグリフロジン：2型糖尿病から オプシスモ異形成症 へ
{: .text-alpha }

## 一言要約

イプラグリフロジンは SGLT2 阻害薬で、元々 2 型糖尿病の治療に使用されていました。
TxGNN モデルは**オプシスモ異形成症 (Opsismodysplasia)** に有効である可能性を予測していますが、
現時点で裏付けとなる**臨床試験は 0 件、文献も 0 編**で、モデル予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 2 型糖尿病 |
| 予測新規適応症 | オプシスモ異形成症 (Opsismodysplasia) |
| TxGNN 予測スコア | 0.9939 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 2 件／全 2 件） |
| 承認番号数 | 2 件（有効 2 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

ChEMBL（EMBL-EBI）に登録されている Ipragliflozin の作用機序（非公式訳）：「ナトリウム/グルコース共輸送体2阻害剤」。英語原文："Sodium/glucose cotransporter 2 inhibitor"（[ChEMBL CHEMBL2018096 (ipragliflozin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2018096)、CC BY-SA 3.0、参照日 2026-11-19）。既知の情報によると、イプラグリフロジンは SGLT2 阻害薬で、腎臓でのグルコース再吸収を抑えて血糖を下げます。日本、韓国、タイで 2 型糖尿病の治療薬として承認されています。薬理学データ上の標的は SGLT2 (SLC5A2) と SGLT1 (SLC5A1) です。

オプシスモ異形成症は INPPL1 遺伝子に関連する骨格異形成症です。SGLT2 阻害による糖排泄の仕組みと、この疾患の経路との間に、明確な機序的つながりは確認できていません。

そのため、この予測は TxGNN のネットワーク解析によるシグナルにとどまります。臨床的な裏付けはなく、仮説生成の段階として扱うのが適切です。

なお、他の上位予測（チアミン反応性機能不全症候群、限局性スティッフリム症候群、古典的スティッフパーソン症候群、薬剤性限局性リポジストロフィー、遠心性リポジストロフィー、圧迫性限局性脂肪萎縮）も、すべてエビデンスレベル L5 で Hold です。

<!-- review:begin jp-lt-20261225-ipragliflozin-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Ipragliflozin を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT02175784](https://clinicaltrials.gov/study/NCT02175784) | A Study to Assess the Efficacy and Safety of Ipragliflozin in Combination With Insulin in Subjects With Type 2 Diabetes Mellitus | Phase 4 | Completed | 262 | Chugoku • Chūbu • Hokkaido ほか 5 施設 | 2014-03-31 – 2015-12-07 |
| [NCT02847091](https://clinicaltrials.gov/study/NCT02847091) | Study of Ipragliflozin in Patients With Type 2 Diabetes Mellitus Receiving Insulin Therapy | Phase 4 | Completed | 103 | Site JP00007 • Site JP00008 • Site JP00009 ほか 12 施設 | 2016-07-29 – 2017-11-09 |
| [NCT02291874](https://clinicaltrials.gov/study/NCT02291874) | Post-Marketing Study to Evaluate the Long-term Safety, Tolerability, and Efficacy of Ipragliflozin in Combination With GLP-1 Receptor Agonists in Japa… | Phase 4 | Completed | 100 | Chugoku • Chūbu • Hokkaido ほか 3 施設 | 2014-10-08 – 2016-07-07 |
| [NCT01242215](https://clinicaltrials.gov/study/NCT01242215) | A Study to Assess the Efficacy and Safety of ASP1941 in Combination With Sulfonylurea in Type 2 Diabetic Patients | Phase 3 | Completed | 243 | Chugoku • Chūbu • Hokkaido ほか 4 施設 | 2010-09-17 – 2012-04-25 |
| [NCT01054092](https://clinicaltrials.gov/study/NCT01054092) | A Study to Assess the Long-term Safety and Efficacy of ASP1941 in Japanese Diabetic Patients | Phase 3 | Completed | 182 | Chugoku • Chūbu • Hokkaido ほか 4 施設 | 2010-01-14 – 2011-07-22 |
| [NCT02897219](https://clinicaltrials.gov/study/NCT02897219) | A Study of ASP1941 in Combination With Insulin in Patients With Type 1 Diabetes Mellitus | Phase 3 | Completed | 175 | Site JP00005 • Site JP00028 • Site JP00003 ほか 33 施設 | 2016-08-29 – 2018-03-15 |
| [NCT01672762](https://clinicaltrials.gov/study/NCT01672762) | A Study to Evaluate Long-term Safety and Efficacy of ASP1941 in Diabetes Patients | Phase 3 | Completed | 174 | Chūbu • Hokkaido • Kansai ほか 4 施設 | 2012-05-25 – 2013-04-13 |
| [NCT01135433](https://clinicaltrials.gov/study/NCT01135433) | A Study to Assess the Efficacy and Safety of ASP1941 in Combination With Metformin in Type 2 Diabetic Patients | Phase 3 | Completed | 168 | Chugoku • Chūbu • Hokkaido ほか 4 施設 | 2010-05-15 – 2011-11-28 |
| [NCT01225081](https://clinicaltrials.gov/study/NCT01225081) | A Study to Assess the Efficacy and Safety of ASP1941 in Combination With Pioglitazone in Type 2 Diabetic Patients | Phase 3 | Completed | 152 | Chugoku • Chūbu • Hokkaido ほか 4 施設 | 2010-09-15 – 2012-04-28 |
| [NCT01057628](https://clinicaltrials.gov/study/NCT01057628) | A Study to Assess the Efficacy and Safety of ASP1941 in Japanese Type 2 Diabetes Patients | Phase 3 | Completed | 130 | Hokkaido • Kansai • Kantou ほか 2 施設 | 2010-01-13 – 2010-11-06 |
| [NCT01316107](https://clinicaltrials.gov/study/NCT01316107) | A Study to Assess Safety and Efficacy of ASP1941 in Combination With Nateglinide in Type 2 Diabetic Patients | Phase 3 | Completed | 122 | Hokkaido • Kantou • Kyushu ほか 1 施設 | 2011-01-15 – 2012-10-19 |
| [NCT01242202](https://clinicaltrials.gov/study/NCT01242202) | A Study to Assess the Safety and Efficacy of ASP1941 in Combination With α-glucosidase Inhibitor in Type 2 Diabetic Patients | Phase 3 | Completed | 113 | Chūbu • Hokkaido • Kansai ほか 3 施設 | 2010-10-21 – 2012-05-25 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 14 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-ipragliflozin-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622306701 | スーグラ錠５０ｍｇ | 有効 |
| 622306601 | スーグラ錠２５ｍｇ | 有効 |

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-ipragliflozin-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Ipragliflozin のデータには医薬品コードが 2 件あり、うち有効が 2 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠５０ｍｇ | 1 |
| 規格・剤形 | 錠２５ｍｇ | 1 |
| 単剤／配合剤 | 単剤 | 2 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 2 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-ipragliflozin-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：今回の照会では、薬理学データ上の標的として SGLT1 と SGLT2 が挙がっています。個別の併用禁忌薬や相互作用レベルのデータはありません。

警告や禁忌の詳細については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 予測スコアは高い（0.9939）ものの、臨床試験も文献もなく、機序的な関連も見えません。
- 日本での件数と状態はクイック概要と日本市販情報の表にあります。安全性の確認に必要な添付文書情報も不足しています。

<!-- review:begin jp-lic-20261201s-ipragliflozin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では販売されており、有効な販売承認は2件中2件です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-ipragliflozin-1 -->

**進める場合に必要なもの：**
- PMDA 添付文書の警告・禁忌情報の取得（現状は安全性評価を進められない状態）
- 詳細な作用機序データ（MOA）の補完
- INPPL1 関連経路と SGLT2 阻害との関連を検証する前臨床研究
- 日本での販売状況の確認
- 他の予測疾患も含めた、機序的に妥当性の高い候補の再選定

<!-- review:begin jp-lic-20261106-ipragliflozin-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「日本での販売状況（取消の経緯）の確認」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-ipragliflozin-1 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「取消の経緯」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を ChEMBL データベースの抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え（2026-11-20 改訂、旧版は記録に保存） | [ChEMBL CHEMBL2018096 (ipragliflozin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2018096) |
| 2026-12-01 | 「- 日本では販売されており、有効な販売承認は2件中2件です。」→- 日本での件数と状態はクイック概要と日本市販情報の表にあります。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 2 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 12 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：スーグラ

**販売名（規格別）**：スーグラ錠25mg、スーグラ錠50mg
<!-- brand-names:end -->

