---
layout: default
title: Upadacitinib
parent: モデル予測のみ
nav_order: 328
evidence_level: L5
indication_count: 2
monitor_inn: "Upadacitinib"
predicted_indications: ["colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachydactyly-syndactyly syndrome"]
last_modified_at: 2026-11-24
description: "Upadacitinib：予測新適応症はcolobomatous microphthalmia-rhizomelic dysplasia syndrome（エビデンスレベル L5）。既存適応症：関節リウマチ"
---

# Upadacitinib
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

## ウパダシチニブ：関節リウマチからコロボーマ性小眼球症-根幹肢異形成症候群へ
{: .text-alpha }

## 一言要約

ウパダシチニブ (Upadacitinib) は選択的 JAK1 阻害薬で、元々関節リウマチの治療に使用されていました。
TxGNN モデルは **colobomatous microphthalmia-rhizomelic dysplasia syndrome（眼コロボーマ性小眼球症・根幹部肢異形成症候群）** に有効である可能性を予測していますが、現時点で関連する臨床試験・文献は **0 件** で、予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 関節リウマチ |
| 予測新規適応症 | colobomatous microphthalmia-rhizomelic dysplasia syndrome |
| TxGNN 予測スコア | 0.9961 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 5 件／全 5 件） |
| 承認番号数 | 5 件（有効 5 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Upadacitinib の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「ウパダシチニブはヤヌスキナーゼ(JAK)阻害剤である。JAKは細胞内酵素であり、細胞膜上のサイトカイン又は増殖因子と受容体との相互作用から生じるシグナルを伝達し、造血及び免疫細胞機能の細胞内過程に影響を及ぼす。」英語原文："Upadacitinib is a Janus kinase (JAK) inhibitor. JAKs are intracellular enzymes which transmit signals arising from cytokine or growth factor-receptor interactions on the cellular membrane to influence cellular processes of hematopoiesis and immune cell function."（[DailyMed: Rinvoq (upadacitinib) prescribing information, AbbVie Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2966aec7-2ef0-923c-d8ff-fe1a957bf095)、版 2026-06-30、参照日 2026-11-19）。既知の情報によると、ウパダシチニブは選択的 JAK1 阻害薬であり、関節リウマチでの有効性が知られています。

一方で、予測された新規適応症は、眼のコロボーマ、小眼球症、根幹部の骨格異形成を特徴とするまれな発生異常症候群です。今回まとめたデータの範囲では、JAK-STAT シグナルとこの疾患を結ぶ妥当な機序的関連は確認できません。高い予測スコアはモデル計算による予測にすぎず、機序的な裏付けは現時点で不十分です。

参考として、第 2 位の予測は **brachydactyly-syndactyly syndrome（短指症・合指症症候群）**（スコア 0.9958）です。こちらも先天性の肢奇形症候群で、JAK 阻害との関連を支持するデータはなく、臨床試験・文献もありません（エビデンスレベル L5、推奨は Hold）。

<!-- review:begin jp-lt-20261225-upadacitinib-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Upadacitinib を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT05507580](https://clinicaltrials.gov/study/NCT05507580) | A Study to Assess Treat-to-Target and Dosing Flexibility of Oral Upadacitinib Tablets in Adult Participants With Moderate to Severe Atopic Dermatitis | Phase 4 | Completed | 461 | Miyata Dermatology Clinic /ID# 255491 • Fukuoka University Hospital /ID# 255182 • Takagi Dermatological Clinic /ID# 255181 ほか 3 施設 | 2023-05-29 – 2024-08-15 |
| [NCT03104400](https://clinicaltrials.gov/study/NCT03104400) | A Study Comparing Upadacitinib (ABT-494) to Placebo and to Adalimumab in Participants With Psoriatic Arthritis Who Have an Inadequate Response to at L… | Phase 3 | Completed | 1705 | Nagoya City University Hospital /ID# 162564 • Fukuoka University Hospital /ID# 162086 • Hospital of the University of Occupational and Environmental Health /ID# 161473 ほか 3 施設 | 2017-04-27 – 2024-09-09 |
| [NCT03568318](https://clinicaltrials.gov/study/NCT03568318) | A Study to Evaluate Upadacitinib in Combination With Topical Corticosteroids in Adolescent and Adult Participants With Moderate to Severe Atopic Derma… | Phase 3 | Active Not Recruiting | 1533 | Chukyo Hospital /ID# 202311 • Medical Corporation Matsuo Clinic /ID# 202312 • Hiroshima University Hospital /ID# 201914 ほか 13 施設 | 2018-08-09 – 2030-10-23 |
| [NCT06012240](https://clinicaltrials.gov/study/NCT06012240) | A Study to Evaluate the Safety and Effectiveness of Upadacitinib Tablets in Adult and Adolescent Participants With Severe Alopecia Areata | Phase 3 | Recruiting | 1500 | Kurume University Hospital /ID# 257255 • Kitasato University Hospital /ID# 257285 • Niigata University Medical and Dental Hospital /ID# 259425 ほか 5 施設 | 2023-10-11 – 2030-04 |
| [NCT05889182](https://clinicaltrials.gov/study/NCT05889182) | A Study to Assess Change in Disease Activity and Adverse Events of Oral Upadacitinib in Adult and Adolescent Participants With Moderate to Severe Hidr… | Phase 3 | Active Not Recruiting | 1328 | Fukuoka University Hospital /ID# 254729 • Meiwa Hospital /ID# 254728 • University of Tsukuba Hospital /ID# 254638 ほか 7 施設 | 2023-06-21 – 2028-08 |
| [NCT02819635](https://clinicaltrials.gov/study/NCT02819635) | A Study to Evaluate the Safety and Efficacy of Upadacitinib (ABT-494) for Induction and Maintenance Therapy in Participants With Moderately to Severel… | Phase 2/3 | Completed | 1302 | Aichi Medical University Hospital /ID# 151993 • Nagoya University Hospital /ID# 152709 • Nagoya City University Hospital /ID# 151950 ほか 70 施設 | 2016-09-26 – 2021-12-13 |
| [NCT05843643](https://clinicaltrials.gov/study/NCT05843643) | Program to Assess Adverse Events and Change in Disease Activity of Oral Upadacitinib in Adult Participants With Moderate to Severe Systemic Lupus Eryt… | Phase 3 | Active Not Recruiting | 1014 | Hospital Of The University Of Occupational And Environmental Health, Japan /ID# 253269 • Hokkaido University Hospital /ID# 253306 • Tohoku University Hospital /ID# 253267 ほか 8 施設 | 2023-07-25 – 2027-10 |
| [NCT02706873](https://clinicaltrials.gov/study/NCT02706873) | A Study to Compare Upadacitinib (ABT-494) Monotherapy to Methotrexate (MTX) Monotherapy in Adults With Rheumatoid Arthritis (RA) Who Have Not Previous… | Phase 3 | Completed | 1002 | Nagoya University Hospital /ID# 148031 • NHO Toyohashi Medical Center /ID# 161033 • Teikyo University Chiba Medical Center /ID# 159618 ほか 46 施設 | 2016-02-23 – 2022-11-10 |
| [NCT03006068](https://clinicaltrials.gov/study/NCT03006068) | A Study to Evaluate the Long-Term Safety and Efficacy of Upadacitinib (ABT-494) in Participants With Ulcerative Colitis (UC) | Phase 3 | Active Not Recruiting | 950 | Aichi Medical University Hospital /ID# 151994 • Nagoya University Hospital /ID# 152728 • Nagoya City University Hospital /ID# 151949 ほか 71 施設 | 2017-01-31 – 2027-07 |
| [NCT05601882](https://clinicaltrials.gov/study/NCT05601882) | A Study to Evaluate Adverse Events and Change in Disease Activity Comparing Oral Upadacitinib to Subcutaneous Dupilumab in Adolescent and Adult Partic… | Phase 3 | Completed | 920 | Medical Corporation Kojinkai Sapporo Skin Clinic /ID# 252549 • Medical corporation Kojunkai Kosugi Dermatology Clinic /ID# 252554 • National Hospital Organization Sagamihara National Hospital /ID# 254518 ほか 4 施設 | 2022-11-28 – 2024-08-08 |
| [NCT03569293](https://clinicaltrials.gov/study/NCT03569293) | Evaluation of Upadacitinib in Adolescent and Adult Patients With Moderate to Severe Atopic Dermatitis (Eczema) | Phase 3 | Completed | 912 | Aichi Medical University Hospital /ID# 202833 • Fukuoka University Hospital /ID# 201309 • Kyushu Central Hospital of the Mutual Aid Association of Public School Teachers /ID# 202891 ほか 8 施設 | 2018-08-13 – 2025-10-10 |
| [NCT03345823](https://clinicaltrials.gov/study/NCT03345823) | A Maintenance and Long-Term Extension Study of the Efficacy and Safety of Upadacitinib (ABT-494) in Participants With Crohn's Disease Who Completed th… | Phase 3 | Active Not Recruiting | 747 | Aichi Medical University Hospital /ID# 165989 • Nagoya University Hospital /ID# 165987 • Nagoya City University Hospital /ID# 165988 ほか 47 施設 | 2018-03-21 – 2027-09 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 39 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-upadacitinib-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622793801 | リンヴォック錠７．５ｍｇ | 有効 |
| 622920101 | リンヴォック錠４５ｍｇ | 有効 |
| 622875101 | リンヴォック錠３０ｍｇ | 有効 |
| 622793901 | リンヴォック錠１５ｍｇ | 有効 |

上表はデータ上の 5 件のうち 4 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-upadacitinib-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Upadacitinib のデータには医薬品コードが 5 件あり、うち有効が 5 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠７．５ｍｇ | 1 |
| 規格・剤形 | 錠４５ｍｇ | 1 |
| 規格・剤形 | 錠３０ｍｇ | 1 |
| 規格・剤形 | 錠１５ｍｇ | 1 |
| 規格・剤形 | 液０．１％（１ｍｇ／ｍＬ） １８０ｍｇ１８０ｍＬ | 1 |
| 単剤／配合剤 | 単剤 | 5 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 5 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-upadacitinib-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：今回まとめたデータでは 100 件の相互作用が報告されています。主なものは次のとおりです。
  - **Major**：ヒドロコルチゾン、トリアムシノロン、デキサメタゾン、ベクロメタゾン、ベタメタゾン、ブデソニド、プレドニゾン、プレドニゾロンなどのコルチコステロイド類、クラリスロマイシン、コビシスタット、デフェリプロン、イオベングアン (I-131)
  - **Moderate**：アプレピタント、シメチジン、ミコナゾール、デフェラシロクス
  - **Minor**：硫酸亜鉛、酢酸亜鉛、グルコン酸亜鉛

警告・禁忌については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測はモデル計算のみで、臨床試験も文献もなく（L5）、JAK1 阻害と対象疾患を結ぶ機序的根拠も確認できません。また、添付文書の警告・禁忌は未確認です。

<!-- review:begin jp-lic-20261201s-upadacitinib-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「また、日本では承認 5 件すべてが有効で販売されていますが、添付文書の警告・禁忌は未確認です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-upadacitinib-1 -->

**進める場合に必要なもの：**
- PMDA 添付文書の警告・禁忌の取得と解析（安全性スクリーニングの前提となる必須項目）
- 作用機序 (MOA) データの補充（DrugBank などから取得）
- JAK-STAT シグナルと対象疾患の病態との関連を示す前臨床・機序研究の調査
- 関連する臨床試験・文献の再検索

<!-- review:begin jp-lic-20261106-upadacitinib-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「関連する臨床試験・文献の再検索／日本での承認取り消しの経緯と現在の供給状況の確認」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-upadacitinib-1 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本での承認取り消しの経緯と現在の供給状況の確認」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Rinvoq (upadacitinib) prescribing information, AbbVie Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2966aec7-2ef0-923c-d8ff-fe1a957bf095) |
| 2026-12-01 | 「また、日本では承認 5 件すべてが有効で販売されていますが、添付文書の警告・…」→また、添付文書の警告・禁忌は未確認です。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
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

**商品名**：リンヴォック

**販売名（規格別）**：リンヴォック錠15mg、リンヴォック錠30mg、リンヴォック錠45mg、リンヴォック錠7.5mg
<!-- brand-names:end -->

