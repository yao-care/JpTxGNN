---
layout: default
title: Temozolomide
parent: モデル予測のみ
nav_order: 299
evidence_level: L5
indication_count: 1
monitor_inn: "temozolomide"
predicted_indications: ["cauda equina neoplasm"]
last_modified_at: 2026-11-24
description: "Temozolomide：予測新適応症は馬尾腫瘍 (Cauda equina neoplasm)（エビデンスレベル L5）."
---

# Temozolomide
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **1** 件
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

## テモゾロミド：脳腫瘍・星細胞腫から馬尾腫瘍へ
{: .text-alpha }

## 一言要約

テモゾロミドは DNA アルキル化薬で、ナレッジグラフ上では退形成性星細胞腫、星細胞腫（膠芽腫を除く）、脳膠芽腫との関連が記録されています。
TxGNN モデルは**馬尾腫瘍 (Cauda equina neoplasm)** に有効である可能性を予測しています。
ただし、この疾患を直接検討した臨床試験の登録はなく、文献は症例報告レベルのものが 1 編あるのみで、エビデンスは限定的です。

## クイック概要

| 項目 | 内容 |
|------|------|
| ナレッジグラフ上の既知の関連疾患 | 退形成性星細胞腫、星細胞腫（膠芽腫を除く）、脳膠芽腫（ナレッジグラフに記録された関係であり、日本での承認適応症ではありません） |
| 予測新規適応症 | 馬尾腫瘍 (Cauda equina neoplasm) |
| TxGNN 予測スコア | 0.9930 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 5 件／全 5 件） |
| 承認番号数 | 5 件（有効 5 件） |
| 推奨決定 | Hold |

※ 馬尾部の脊髄粘液乳頭状上衣腫の症例報告が 1 編あり、この疾患領域を直接扱っているため L4 としています。ただし症例報告のみで、質の高い研究はありません。

## この予測が妥当である理由

米国 FDA が承認した Temozolomide の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「テモゾロミドはそれ自体には直接的な活性はないが、生理的pHにおいて速やかに非酵素的に変換され、反応性化合物である5-(3-メチルトリアゼン-1-イル)-イミダゾール-4-カルボキサミド（MTIC）となる。MTICの細胞傷害作用は、主にDNAのアルキル化、主としてグアニンのO 6位及びN 7位のアルキル化によるものと考えられており、これによりDNA二本鎖切断が引き起こされ、プログラム細胞死に至る。」英語原文："Temozolomide is not directly active but undergoes rapid nonenzymatic conversion at physiologic pH to the reactive compound 5-(3-methyltriazen-1-yl)-imidazole-4-carboxamide (MTIC). The cytotoxicity of MTIC is thought to be primarily due to DNA alkylation, mainly at the O 6 and N 7 positions of guanine, which causes DNA double strand breaks and results in programmed cell death."（[DailyMed: Temodar (temozolomide) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=046a9011-3911-4d3f-a15f-fbb56d5aad56)、版 2026-02-20、参照日 2026-11-19）。ただし一般に、テモゾロミドは O6 位・N7 位のグアニンをメチル化する DNA アルキル化薬で、腫瘍細胞に DNA 損傷とアポトーシスを引き起こし、中枢神経系にも移行します。

馬尾部は脊髄末端の神経上皮系腫瘍が生じる部位で、粘液乳頭状上衣腫などが代表的です。中枢神経系腫瘍で用いられてきた薬理特性から、機序的には馬尾・脊髄領域の腫瘍にも活性を示す可能性があります。

ただし、この関連性を裏付ける根拠は症例レベルの報告にとどまっており、現時点では研究課題の段階と考えるのが妥当です。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [29270703](https://pubmed.ncbi.nlm.nih.gov/29270703/) | 2018 | 症例報告（文献レビュー併記） | European Spine Journal | 多発再発と脳脊髄播種を伴う再発性脊髄粘液乳頭状上衣腫に対し、テモゾロミドが著明な効果を示した症例 |

※ このほか 2 編（鼻腔 NUT 癌の症例報告、橋膠腫治療中の免疫不全患者に生じた髄膜クリプトコッカス症の症例報告）が検索で抽出されましたが、馬尾腫瘍を直接検討したものではないため記載を省略しています。

<!-- review:begin jp-lt-20261225-temozolomide-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Temozolomide を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT00943826](https://clinicaltrials.gov/study/NCT00943826) | A Study of Bevacizumab (Avastin®) in Combination With Temozolomide and Radiotherapy in Participants With Newly Diagnosed Glioblastoma | Phase 3 | Completed | 921 | Hiroshima University Hospital; Neurosurgery • Tsukuba University Hospital; Neurology • Kumamoto University Hospital; Neurosurgery ほか 5 施設 | 2009-06-29 – 2015-09-09 |
| [NCT06556563](https://clinicaltrials.gov/study/NCT06556563) | EF-41/KEYNOTE D58: Phase 3 Study of Optune Concomitant With Temozolomide Plus Pembrolizumab in Newly Diagnosed Glioblastoma | Phase 3 | Active Not Recruiting | 741 | Fujita Health University Hospital • Tokai University Hospital • Kyushu University Hospital ほか 9 施設 | 2025-02-03 – 2029-04 |
| [NCT02667587](https://clinicaltrials.gov/study/NCT02667587) | An Investigational Immuno-therapy Study of Temozolomide Plus Radiation Therapy With Nivolumab or Placebo, for Newly Diagnosed Patients With Glioblasto… | Phase 3 | Completed | 716 | Local Institution - 0110 • Local Institution - 0099 • Local Institution - 0100 ほか 18 施設 | 2016-05-09 – 2024-04-09 |
| [NCT00482677](https://clinicaltrials.gov/study/NCT00482677) | Radiation Therapy With or Without Temozolomide in Treating Older Patients With Newly Diagnosed Glioblastoma Multiforme | Phase 3 | Completed | 562 | Hiroshima University Hospital | 2007-11-14 – 2016-08-10 |
| [NCT02617589](https://clinicaltrials.gov/study/NCT02617589) | An Investigational Immuno-therapy Study of Nivolumab Compared to Temozolomide, Each Given With Radiation Therapy, for Newly-diagnosed Patients With Gl… | Phase 3 | Completed | 560 | Local Institution - 0115 • Local Institution - 0125 • Local Institution - 0123 ほか 18 施設 | 2016-03-01 – 2022-03-04 |
| [NCT04164199](https://clinicaltrials.gov/study/NCT04164199) | Study of Tislelizumab, Pamiparib, and Other Investigational Agents in Participants With Advanced Malignancies | Phase 3 | Completed | 404 | Akita University Hospital • Chiba Cancer Center • Nho Kyushu Cancer Center ほか 4 施設 | 2019-12-19 – 2026-05-23 |
| [NCT02761070](https://clinicaltrials.gov/study/NCT02761070) | Bevacizumab Alone Versus Dose-dense Temozolomide Followed by Bevacizumab for Recurrent Glioblastoma, Phase III | Phase 3 | Completed | 146 | Nagoya University Hospital • Fujita Health University Hospital • Hirosaki University School of Medicine ほか 34 施設 | 2016-07-11 – 2025-04-17 |
| [NCT03899155](https://clinicaltrials.gov/study/NCT03899155) | Pan Tumor Rollover Study | Phase 2 | Recruiting | 1500 | Local Institution - 0242 • Chiba Cancer Center • National Cancer Center Hospital East ほか 20 施設 | 2019-08-09 – 2029-08-25 |
| [NCT07492680](https://clinicaltrials.gov/study/NCT07492680) | A Study of Navlimetostat (BMS-986504) Monotherapy and in Combination With Other Agents in Participants With Advanced and/or Metastatic Solid Tumors Wi… | Phase 2 | Recruiting | 254 | National Cancer Center Hospital | 2026-07-27 – 2032-05-20 |
| [NCT05999994](https://clinicaltrials.gov/study/NCT05999994) | A Master Protocol (LY900023) That Includes Several Clinical Trials of Drugs for Children and Young Adults With Cancer | Phase 2 | Recruiting | 105 | National Cancer Center Hospital • Kyushu University Hospital • Hyogo Prefectural Kobe Children's Hospital | 2020-01-22 – 2027-05 |
| [NCT04566380](https://clinicaltrials.gov/study/NCT04566380) | ONO-4538 Phase II Rollover Study (ONO-4538-98) | Phase 2 | Recruiting | 70 | Chiba Clinical Site2 • Chiba Clinical Site1 • Ehime Clinical Site1 ほか 20 施設 | 2020-09-10 – 2027-12-31 |
| [NCT02590263](https://clinicaltrials.gov/study/NCT02590263) | Study Evaluating ABT-414 in Japanese Subjects With Malignant Glioma | Phase 1/2 | Completed | 53 | Nagoya University Hospital /ID# 138559 • Hiroshima University Hospital /ID# 139399 • Hokkaido University Hospital /ID# 150589 ほか 19 施設 | 2015-08-24 – 2020-08-27 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 17 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-temozolomide-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620004353 | テモダールカプセル20mg | 有効 |
| 620004354 | テモダールカプセル100mg | 有効 |
| 621982101 | テモダール点滴静注用100mg | 有効 |
| 622576801 | テモゾロミド錠20mg「NK」 | 有効 |
| 622576901 | テモゾロミド錠100mg「NK」 | 有効 |

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-temozolomide-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Temozolomide のデータには医薬品コードが 5 件あり、うち有効が 5 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 単剤／配合剤 | 単剤 | 5 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 5 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-temozolomide-1 -->

## 安全性に関する考慮事項

- **ナレッジグラフ上の禁忌関連疾患**（添付文書の記載ではありません）：肝不全、血小板減少症、好中球減少症、無顆粒球症、貧血、大球性貧血、ニューモシスチス症、汎血球減少症、リンパ球減少症、骨髄異形成症候群、特発性再生不良性貧血、再生不良性貧血。骨髄抑制に関わる病態が多く含まれています。
- **薬物相互作用**：相互作用データベースで 100 件が確認されました。主なものは次のとおりです。
  - 中等度：ナルトレキソン
  - 軽度：レボフロキサシン
  - 重症度不明：カルシトリオール、パントプラゾール、ドキシサイクリン、モルヒネ、メトホルミン、オメプラゾール、プレドニゾンなど

添付文書の警告・禁忌は今回のデータに含まれていないため、詳細は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
TxGNN の予測スコアは高いものの、馬尾腫瘍を直接検討した臨床試験はなく、文献も症例報告 1 編のみです。

<!-- review:begin jp-lic-20261106-temozolomide-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「TxGNN の予測スコアは高いものの、馬尾腫瘍を直接検討した臨床試験はなく、文献も症例報告 1 編のみです。日本では市販されておらず、承認も取得されていないため、現時点では研究課題として位置づけるのが適切です。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-temozolomide-1 -->

**進める場合に必要なもの：**
- 日本の添付文書（警告・禁忌）の確認と安全性スクリーニング
- 詳細な薬物作用機序データ（MOA）の補充
- 脊髄・馬尾領域の上衣腫など関連腫瘍に対する、より多くの症例報告・観察研究・臨床試験データの収集
- 日本での販売状況・供給体制の確認
- 骨髄抑制リスクに対する血液学的モニタリング計画の策定

<!-- review:begin jp-lic-20261106-temozolomide-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「日本での販売状況・供給体制の確認（現在は市販なし）」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-temozolomide-2 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本では市販されておらず、承認も取得されていないため、現時点では研究課題として位置づけるのが適切です」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「現在は市販なし」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Temodar (temozolomide) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=046a9011-3911-4d3f-a15f-fbb56d5aad56) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 5 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 12 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：テモダール

**販売名（規格別）**：テモゾロミド錠100mg、テモゾロミド錠20mg、テモダールカプセル100mg、テモダールカプセル20mg
<!-- brand-names:end -->

