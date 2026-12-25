---
layout: default
title: Panitumumab
parent: モデル予測のみ
nav_order: 235
evidence_level: L5
indication_count: 2
monitor_inn: "Panitumumab"
predicted_indications: ["drug-induced osteoporosis", "severe nonproliferative diabetic retinopathy"]
last_modified_at: 2026-11-24
description: "Panitumumab：予測新適応症は薬剤性骨粗鬆症 (Drug-induced Osteoporosis)（エビデンスレベル L5）。既存適応症：転移性結腸癌"
---

# Panitumumab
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

## パニツムマブ：転移性結腸癌から薬剤性骨粗鬆症へ
{: .text-alpha }

## 一言要約

パニツムマブは抗 EGFR モノクローナル抗体で、元々転移性結腸癌の治療に使用されていました。
TxGNN モデルは**薬剤性骨粗鬆症 (Drug-induced Osteoporosis)** に有効である可能性を予測していますが、
現在、関連する臨床試験や文献は **0 件**で、モデル予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 転移性結腸癌 |
| 予測新規適応症 | 薬剤性骨粗鬆症 (Drug-induced Osteoporosis) |
| TxGNN 予測スコア | 0.9913 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 2 件／全 2 件） |
| 承認番号数 | 2 件（有効 2 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Panitumumab の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「EGFR は膜貫通型糖タンパク質であり、EGFR、HER2、HER3 及び HER4 を含む I 型受容体チロシンキナーゼのサブファミリーの一員である。EGFR は、皮膚及び毛包を含む正常上皮組織において恒常的に発現している。[…] パニツムマブは正常細胞及び腫瘍細胞の両方の EGFR に特異的に結合し、EGFR に対するリガンドの結合を競合的に阻害する。」英語原文："The EGFR is a transmembrane glycoprotein that is a member of a subfamily of type I receptor tyrosine kinases, including EGFR, HER2, HER3, and HER4. EGFR is constitutively expressed in normal epithelial tissues, including the skin and hair follicle. […] Panitumumab binds specifically to EGFR on both normal and tumor cells, and competitively inhibits the binding of ligands for EGFR."（[DailyMed: Vectibix (panitumumab) prescribing information, Amgen, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e0fa4bca-f245-4d92-ae29-b0c630a315c2)、版 2026-06-23、参照日 2026-11-19）。既知の情報によると、パニツムマブは抗 EGFR モノクローナル抗体であり、転移性結腸癌での使用が知られています。

EGFR シグナルは骨芽細胞の分化や骨リモデリングに関与するとされますが、この関連は間接的で推測の域を出ません。むしろ EGFR 阻害により、低マグネシウム血症や低カルシウム血症が生じ、骨の健康を悪化させる可能性も考えられます。

したがって、この適応症は TxGNN の予測のみに基づいており、機序的な裏付けは弱いと評価されます。

なお、2 番目の予測候補は**重症非増殖性糖尿病網膜症**（スコア 0.9905、エビデンスレベル L5、推奨 Hold）です。EGFR 阻害が VEGF 依存の血管新生や炎症経路と相互作用する可能性はありますが、仮説の段階です。全身投与の大型抗体であり眼への確立した投与経路がなく、EGFR 阻害薬には眼毒性のリスクもあります。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

<!-- review:begin jp-lt-20261225-panitumumab-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Panitumumab を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT02394795](https://clinicaltrials.gov/study/NCT02394795) | Panitumumab and RAS, Diagnostically-useful Gene Mutation for mCRC | Phase 3 | Completed | 823 | Ichinomiya • Komaki • Kōnan ほか 151 施設 | 2015-05-29 – 2022-01-14 |
| [NCT06252649](https://clinicaltrials.gov/study/NCT06252649) | Study of Sotorasib, Panitumumab and FOLFIRI Versus FOLFIRI With or Without Bevacizumab-awwb in Treatment-naïve Participants With Metastatic Colorectal… | Phase 3 | Recruiting | 450 | Aichi Cancer Center • Chiba Cancer Center • National Cancer Center Hospital East ほか 18 施設 | 2024-07-17 – 2032-04-25 |
| [NCT05198934](https://clinicaltrials.gov/study/NCT05198934) | Sotorasib and Panitumumab Versus Investigator's Choice for Participants With Kirsten Rat Sarcoma (KRAS) p.G12C Mutation | Phase 3 | Completed | 160 | Aichi Medical University Hospital • Chiba Cancer Center • National Cancer Center Hospital East ほか 12 施設 | 2022-04-19 – 2026-04-14 |
| [NCT05786924](https://clinicaltrials.gov/study/NCT05786924) | Phase 1/2 Trial of S241656 in Selected RAS/MAPK Mutation- Positive Malignancies | Phase 1/2 | Recruiting | 623 | Kindai University Hospital • National Cancer Center Hospital East • Kanagawa Cancer Center ほか 2 施設 | 2023-04-18 – 2028-06 |
| [NCT06820463](https://clinicaltrials.gov/study/NCT06820463) | A Study to Evaluate the Adverse Events, and Efficacy of Intravenous (IV) of Telisotuzumab Adizutecan in Combination With IV Oxaliplatin, Fluorouracil,… | Phase 2 | Recruiting | 390 | Aichi Cancer Center /ID# 270113 • National Cancer Center Hospital East /ID# 270114 • St Marianna University School Of Medicine /ID# 270111 ほか 2 施設 | 2025-04-24 – 2028-04 |
| [NCT01750918](https://clinicaltrials.gov/study/NCT01750918) | BRAF/MEK/EGFR Inhibitor Combination Study in Colorectal Cancer (CRC) | Phase 1/2 | Completed | 166 | Novartis Investigative Site | 2012-12-19 – 2020-06-18 |
| [NCT02337946](https://clinicaltrials.gov/study/NCT02337946) | Safety and Efficacy Study of mFOLFOX6 + Panitumumab Combination Therapy and 5-FU/LV + Panitumumab Combination Therapy in Participants With Chemotherap… | Phase 2 | Completed | 164 | Nagakute • Nagoya • Okazaki ほか 46 施設 | 2014-10-16 – 2017-08-31 |
| [NCT02613221](https://clinicaltrials.gov/study/NCT02613221) | A Phase I/II Study for the Safety and Efficacy of Panitumumab in Combination With TAS-102 for Patients With Colorectal Cancer | Phase 1/2 | Completed | 56 | Nagoya • Kashiwa • Matsuyama ほか 29 施設 | 2015-12-07 – 2018-03-30 |
| [NCT07172919](https://clinicaltrials.gov/study/NCT07172919) | A Rollover Study Evaluating Sotorasib With or Without Panitumumab in Participants With KRAS p.G12C Mutation | Phase 2 | Recruiting | 14 | Aichi Cancer Center • National Hospital Organization Hokkaido Cancer Center | 2026-01-02 – 2028-07-01 |
| [NCT04185883](https://clinicaltrials.gov/study/NCT04185883) | Sotorasib Activity in Subjects With Advanced Solid Tumors With KRAS p.G12C Mutation (CodeBreak 101) | Phase 1 | Active Not Recruiting | 610 | Aichi Cancer Center • National Cancer Center Hospital East • The Cancer Institute Hospital of Japanese Foundation for Cancer Research | 2019-12-17 – 2028-12-05 |
| [NCT07094113](https://clinicaltrials.gov/study/NCT07094113) | AMG 410 Alone and in Combination With Other Agents in Participants With KRAS Altered Advanced or Metastatic Solid Tumors | Phase 1 | Recruiting | 434 | Aichi Cancer Center • National Cancer Center Hospital East • National Cancer Center Hospital | 2025-07-31 – 2031-04-20 |
| [NCT07094204](https://clinicaltrials.gov/study/NCT07094204) | A Study to Find a Suitable Dose of ASP5834 in Adults With Solid Tumors | Phase 1 | Recruiting | 404 | Kansai Medical University Hospital • Cancer Institute Hospital of JFCR | 2025-07-25 – 2029-04-30 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 12 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-panitumumab-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622086201 | ベクティビックス点滴静注４００ｍｇ ２０ｍＬ | 有効 |
| 621985901 | ベクティビックス点滴静注１００ｍｇ ５ｍＬ | 有効 |

<!-- licenses:end -->

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 分子標的薬（抗 EGFR モノクローナル抗体） |
| 骨髄抑制リスク | 添付文書の警告および注意事項を参照してください |
| 催吐性分類 | 添付文書の警告および注意事項を参照してください |
| モニタリング項目 | 電解質（特にマグネシウム、カルシウム）、皮膚・眼症状の観察 |
| 取り扱い防護 | 添付文書の警告および注意事項を参照してください |

<!-- review:begin jp-lf-20261225-panitumumab-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Panitumumab のデータには医薬品コードが 2 件あり、うち有効が 2 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 注４００ｍｇ ２０ｍＬ | 1 |
| 規格・剤形 | 注１００ｍｇ ５ｍＬ | 1 |
| 単剤／配合剤 | 単剤 | 2 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 2 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-panitumumab-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：27 件の相互作用が報告されています（DDInter）。主なものは以下の通りです。
  - **Major**：ベバシズマブ、イリノテカン（リポソーム製剤を含む）、アミオダロン、三酸化ヒ素、ドフェチリド、ドロネダロン、ドロペリドール、アミノレブリン酸、レバセチルメサドール
  - **Moderate**：プロトンポンプ阻害薬（ラベプラゾール、オメプラゾール、デクスランソプラゾール、エソメプラゾール、ランソプラゾール、パントプラゾール）、メトキサレン、ジソピラミド、イデラリシブ など

警告・禁忌については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測は TxGNN モデルのみに基づき、臨床試験・文献のエビデンスがありません。EGFR 阻害による電解質異常（低マグネシウム・低カルシウム血症）が骨代謝を悪化させる懸念もあります。なお、日本での件数と状態はクイック概要と日本市販情報の表にあります。

<!-- review:begin jp-lic-20261201s-panitumumab-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「なお、日本では販売されており、2件の承認のうち2件が有効です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-panitumumab-1 -->

**進める場合に必要なもの：**
- 添付文書（PMDA）の警告・禁忌情報の取得と安全性評価
- 詳細な薬物作用機序データ（MOA）の補完
- EGFR 経路と骨代謝の関連を示す前臨床・機序研究
- 薬剤性骨粗鬆症に対する観察研究または臨床試験の有無の確認
- 既存の注射剤の日本での再供給可否の確認

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Vectibix (panitumumab) prescribing information, Amgen, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e0fa4bca-f245-4d92-ae29-b0c630a315c2) |
| 2026-12-01 | 「なお、日本では販売されており、2件の承認のうち2件が有効です。」→なお、日本での件数と状態はクイック概要と日本市販情報の表にあります。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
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

**商品名**：ベクティビックス

**販売名（規格別）**：ベクティビックス点滴静注100mg 5mL、ベクティビックス点滴静注400mg 20mL
<!-- brand-names:end -->

