---
layout: default
title: Donepezil
parent: モデル予測のみ
nav_order: 116
evidence_level: L5
indication_count: 8
monitor_inn: "Donepezil"
predicted_indications: ["psychogenic movement disorders", "chronic tic disorder", "primary orthostatic tremor", "benign shuddering attacks", "extrapyramidal and movement disease", "tremor-nystagmus-duodenal ulcer syndrome", "benign paroxysmal tonic upgaze of childhood with ataxia", "lingual-facial-buccal dyskinesia"]
last_modified_at: 2026-12-01
description: "Donepezil：予測新適応症は心因性運動障害 (psychogenic movement disorders)（エビデンスレベル L5）。薬価基準の品目：20 件以上"
---

# Donepezil
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **8** 件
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

## ドネペジル：アセチルコリンエステラーゼ阻害薬 → 心因性運動障害 (psychogenic movement disorders)
{: .text-alpha }

## 一言要約

ドネペジルはアセチルコリンエステラーゼ阻害薬に分類される薬剤です。
TxGNN モデルは**心因性運動障害 (psychogenic movement disorders)** に有効である可能性を予測していますが、この疾患を直接検討した臨床試験・文献は **0 件**です。
現時点の根拠はモデル予測のみです。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | アルツハイマー型認知症及びレビー小体型認知症における認知症症状の進行抑制 |
| 予測新規適応症 | 心因性運動障害 (psychogenic movement disorders) |
| TxGNN 予測スコア | 0.9923 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 17 件以上） |
| 承認番号数 | 20 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-donepezil-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（アリセプト内服ゼリー3mg）の効能又は効果は「アルツハイマー型認知症及びレビー小体型認知症における認知症症状の進行抑制」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：アリセプト内服ゼリー3mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00058139、2024年9月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00058139)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-donepezil-1 -->

## この予測が妥当である理由

米国 FDA が承認した Donepezil の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「アルツハイマー病の認知に関する徴候及び症状の病因についての現在の理論では、その一部はコリン作動性神経伝達の欠乏に起因するとされている。ドネペジル塩酸塩は、コリン作動性機能を増強することにより治療効果を発揮すると推測されている。」英語原文："Current theories on the pathogenesis of the cognitive signs and symptoms of Alzheimer’s disease attribute some of them to a deficiency of cholinergic neurotransmission. Donepezil hydrochloride is postulated to exert its therapeutic effect by enhancing cholinergic function."（[DailyMed: Aricept (donepezil hydrochloride) prescribing information, Eisai Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=98e451e1-e4d7-4439-a675-c5457ba20975)、版 2021-12-30、参照日 2026-11-19）。ドネペジルはアセチルコリンエステラーゼを阻害してシナプスのアセチルコリン濃度を高める薬剤であり、大脳基底核のコリン作動性とドパミン作動性のバランスに影響し得ると考えられます。

ただし、心因性運動障害は機能性の疾患です。機序面でも臨床面でも、この予測を裏づける根拠は今回の収集データにはありません。したがって、この予測はモデル出力の段階にとどまり、機序的な妥当性は確認できていません。

<!-- review:begin jp-lt-20261225-donepezil-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Donepezil を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT01063556](https://clinicaltrials.gov/study/NCT01063556) | Pharmacokinetics Study of Donepezil HCl in Subjects Receiving Haemodialysis. | Phase 4 | Completed | 6 | Moriya | 2010-02 – 2010-03 |
| [NCT01539031](https://clinicaltrials.gov/study/NCT01539031) | Compare the Efficacy and Safety of Donepezil Hydrochloride 23 mg Treatment With Continuation of Donepezil Hydrochloride 10 mg Treatment in Japanese Su… | Phase 3 | Completed | 351 | Anjo • Ōbu • Toyoake ほか 50 施設 | 2012-03 – 2015-03 |
| [NCT01278407](https://clinicaltrials.gov/study/NCT01278407) | A Study of E2020 in Patients With Dementia With Lewy Bodies (DLB), Followed by a Long-term Extension Phase | Phase 3 | Completed | 142 | Anjo-shi • Nagoya • Toyokawa-shi ほか 53 施設 | 2011-02 – 2013-04 |
| [NCT00895895](https://clinicaltrials.gov/study/NCT00895895) | Study Comparing 3 Dosage Levels Of SAM-531 In Outpatients With Mild To Moderate Alzheimer Disease | Phase 2 | Terminated | 526 | Pfizer Investigational Site | 2009-05 – 2011-05 |
| [NCT00543855](https://clinicaltrials.gov/study/NCT00543855) | A Double-blind Study of E2020 (Donepezil Hydrochloride) in Patients With Dementia With Lewy Bodies (DLB) (Study E2020-J081-431) | Phase 2 | Completed | 167 | Nagoya • Ōbu • Toyokawa ほか 40 施設 | 2007-11 – 2010-02 |
| [NCT02094053](https://clinicaltrials.gov/study/NCT02094053) | A Double-blind, Placebo-controlled Comparative Study and Open-label Extension Study to Confirm the Efficacy and Safety of E2020 in Subjects With Down… | Phase 2 | Completed | 36 | Fukuoka • Sapporo • Yokohama ほか 7 施設 | 2013-09-12 – 2017-04-21 |
| [NCT00165659](https://clinicaltrials.gov/study/NCT00165659) | A Multi-Center, Randomized, Double-Blind, Parallel Group Study With 3 Groups Receiving Placebo, 5 mg of E2020 and 10 mg of E2020 | Phase 2 | Completed | – | Chita • Nagoya • Toyohashi ほか 51 施設 | 2002-11 |
| [NCT00348309](https://clinicaltrials.gov/study/NCT00348309) | Rosiglitazone (Extended Release Tablets) As Adjunctive Therapy For Subjects With Mild To Moderate Alzheimer's Disease | N/A | Completed | 1496 | GSK Investigational Site | 2006-07-06 – 2009-01-28 |
| [NCT00776347](https://clinicaltrials.gov/study/NCT00776347) | Donepezil Therapy and Changes of Symptoms and Glucose Metabolism in Patients With Dementia With Lewy Bodies (DLB) | N/A | Completed | 24 | Osaka University Hospital | 2008-10 – 2015-02 |
| [NCT01506752](https://clinicaltrials.gov/study/NCT01506752) | A Bioequivalence Study Comparing Improved Versus Current Orally Disintegrating E2020 10 mg Tablet in Healthy Japanese Adult Males | Phase 1 | Completed | 20 | Sumida-ku | 2011-07 – 2011-09 |
| [NCT01506739](https://clinicaltrials.gov/study/NCT01506739) | A Bioequivalence Study of Film-coated Tablet and Dry Syrup 1% Form for E2020 in Healthy Japanese Adult Males | Phase 1 | Completed | 12 | Sumida-ku | 2011-03 – 2011-05 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 11 件のうち 11 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-donepezil-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 621957801 | アリセプト内服ゼリー３ｍｇ | 有効 |
| 622095102 | ドネペジル塩酸塩ＯＤ錠５ｍｇ「ニプロ」 | 有効 |
| 622105601 | ドネペジル塩酸塩ＯＤ錠５ｍｇ「ＴＣＫ」 | 有効 |
| 622107501 | ドネペジル塩酸塩ＯＤ錠５ｍｇ「日新」 | 有効 |
| 622112601 | ドネペジル塩酸塩錠５ｍｇ「明治」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-donepezil-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Donepezil のデータには医薬品コードが 20 件あり、うち有効が 17 件、薬価基準から削除済みが 3 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠５ｍｇ「ＦＦＰ」 | 1 |
| 規格・剤形 | 錠１０ｍｇ「ＤＳＥＰ」 | 1 |
| 規格・剤形 | 錠５ｍｇ「クニヒロ」 | 1 |
| 規格・剤形 | 錠３ｍｇ「杏林」 | 1 |
| 規格・剤形 | 錠５ｍｇ「ニプロ」 | 1 |
| 規格・剤形 | 錠１０ｍｇ「ニプロ」 | 1 |
| 規格・剤形 | 錠５ｍｇ「ＴＣＫ」 | 1 |
| 規格・剤形 | 液５ｍｇ「トーワ」 ２．５ｍＬ | 1 |
| 規格・剤形 | ほか 7 種類 | 7 |
| 単剤／配合剤 | 単剤 | 17 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 17 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-donepezil-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**（DDInter 収載、総数 100 件のうち一部）：
  - 重大（Major）：ブプロピオン
  - 中等度（Moderate）：ファモチジン、ラニチジン、シメチジン、ヒヨスチアミン、アトロピン、グリコピロニウム、ジシクロミン、ロペラミド、デキサメタゾン、メトロニダゾール、ドラセトロン など
  - 軽微（Minor）：アプレピタント、アセチルサリチル酸、クラリスロマイシン など
  - 抗コリン薬とは作用が拮抗し得る点に注意が必要です。
- 添付文書上の警告・禁忌は今回のデータでは確認できていません。詳細は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
心因性運動障害を直接検討した臨床試験・文献がなく、根拠は TxGNN の予測のみ（L5）です。機序面の裏づけもないため、現段階では開発を進めるべきではありません。

**進める場合に必要なもの：**
- 作用機序（MOA）データの補完
- 添付文書の警告・禁忌の取得と確認
- 心因性運動障害に対する前臨床または探索的臨床研究の有無の調査
- 心因性運動障害の病態に即した機序的仮説の整理

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Aricept (donepezil hydrochloride) prescribing information, Eisai Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=98e451e1-e4d7-4439-a675-c5457ba20975) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→アルツハイマー型認知症及びレビー小体型認知症における認知症症状の進行抑制… | 訂正 | [添付文書（効能又は効果）：アリセプト内服ゼリー3mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00058139、2024年9月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00058139)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 17 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 11 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：アリセプト、アリセプトD、アリセプト内服ゼリー

**販売名（規格別）**：アリセプトD錠10mg、アリセプトD錠3mg、アリセプトD錠5mg、アリセプトドライシロップ1%、アリセプト内服ゼリー10mg、アリセプト内服ゼリー3mg、アリセプト内服ゼリー5mg、アリセプト細粒0.5%、アリセプト錠10mg、アリセプト錠3mg、アリセプト錠5mg、ドネペジル塩酸塩0.5%細粒、ドネペジル塩酸塩10mg5mL液、ドネペジル塩酸塩10mg口腔内崩壊錠、ドネペジル塩酸塩10mg錠、ドネペジル塩酸塩3mg1.5mL液、ドネペジル塩酸塩3mg口腔内崩壊錠、ドネペジル塩酸塩3mg錠、ドネペジル塩酸塩5mg2.5mL液、ドネペジル塩酸塩5mg口腔内崩壊錠、ドネペジル塩酸塩5mg錠、ドネペジル塩酸塩OD錠10mg、ドネペジル塩酸塩OD錠3mg、ドネペジル塩酸塩OD錠5mg、ドネペジル塩酸塩内服ゼリー10mg、ドネペジル塩酸塩内服ゼリー3mg、ドネペジル塩酸塩内服ゼリー5mg、ドネペジル塩酸塩内用液10mg 5mL、ドネペジル塩酸塩内用液3mg 1.5mL、ドネペジル塩酸塩内用液5mg 2.5mL、ドネペジル塩酸塩細粒0.5%、ドネペジル塩酸塩錠10mg、ドネペジル塩酸塩錠3mg、ドネペジル塩酸塩錠5mg
<!-- brand-names:end -->

