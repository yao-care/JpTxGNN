---
layout: default
title: Axitinib
parent: モデル予測のみ
nav_order: 43
evidence_level: L5
indication_count: 4
monitor_inn: "Axitinib"
predicted_indications: ["liposarcoma", "ovarian myxoid liposarcoma", "angiolipoma", "familial spontaneous pneumothorax"]
last_modified_at: 2026-12-01
description: "Axitinib：予測新適応症は脂肪肉腫 (liposarcoma)（エビデンスレベル L5）。薬価基準の品目：2 件（現在収載 2 件）"
---

# Axitinib
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **4** 件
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

## アキシチニブ：VEGFR 阻害薬 → 脂肪肉腫 (liposarcoma)
{: .text-alpha }

## 一言要約

アキシチニブは血管新生に関わる VEGFR を阻害する薬剤です。
TxGNN モデルは**脂肪肉腫 (liposarcoma)** に有効である可能性を予測しています。
ただし、裏付けとなるのは粘液型脂肪肉腫を対象とした前臨床（動物・細胞）研究 **1 編**のみで、臨床試験の登録はありません。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 根治切除不能又は転移性の腎細胞癌 |
| 予測新規適応症 | 脂肪肉腫 (liposarcoma) |
| TxGNN 予測スコア | 0.9987 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 2 件／全 2 件） |
| 承認番号数 | 2 件（有効 2 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-axitinib-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（インライタ錠1mg）の効能又は効果は「根治切除不能又は転移性の腎細胞癌」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：インライタ錠1mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00060729、2026年2月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00060729)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-axitinib-1 -->

## この予測が妥当である理由

米国 FDA が承認した Axitinib の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「アキシチニブは、治療域の血漿中濃度において、血管内皮増殖因子受容体（VEGFR）-1、VEGFR-2およびVEGFR-3を含む受容体型チロシンキナーゼを阻害することが示されている。これらの受容体は、病的血管新生、腫瘍増殖および癌の進行に関与している。」英語原文："Axitinib has been shown to inhibit receptor tyrosine kinases including vascular endothelial growth factor receptors (VEGFR)-1, VEGFR-2, and VEGFR-3 at therapeutic plasma concentrations. These receptors are implicated in pathologic angiogenesis, tumor growth, and cancer progression."（[DailyMed: Inlyta (axitinib) prescribing information, U.S. Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8a903e31-936e-4ed7-8a59-59f32374f338)、版 2026-03-12、参照日 2026-11-19）。ただし、アキシチニブは血管内皮増殖因子受容体（VEGFR）を阻害し、抗血管新生作用を示す薬剤として知られています。

粘液型脂肪肉腫の細胞株を用いた研究（2016 年）では、血管新生を標的とする薬剤が抗腫瘍活性を示し、アキシチニブにも抗血管新生・抗腫瘍作用が報告されています。このため、機序的には脂肪肉腫への適用可能性が考えられます。

ただし、この研究は粘液型脂肪肉腫に限られた前臨床データです。脂肪肉腫全般を直接検討した臨床試験や研究は、今回のデータには含まれていません。そのため、エビデンスレベルは L5（モデル予測が中心）と判定しました。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [27822137](https://pubmed.ncbi.nlm.nih.gov/27822137/) | 2016 | 動物・前臨床研究 | Sarcoma | 粘液型脂肪肉腫の細胞株で、アキシチニブが抗血管新生作用と抗腫瘍作用を示した |

<!-- review:begin jp-lt-20261225-axitinib-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Axitinib を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT02684006](https://clinicaltrials.gov/study/NCT02684006) | A Study of Avelumab With Axitinib Versus Sunitinib In Advanced Renal Cell Cancer (JAVELIN Renal 101) | Phase 3 | Completed | 886 | Nagoya University Hospital • Hirosaki University School of Medicine & Hospital • Hokkaido University Hospital ほか 13 施設 | 2016-03-23 – 2024-06-26 |
| [NCT01599754](https://clinicaltrials.gov/study/NCT01599754) | Adjuvant Axitinib Therapy of Renal Cell Cancer in High Risk Patients | Phase 3 | Terminated | 724 | Aichi • Akita • Aomori ほか 17 施設 | 2012-04 – 2018-05 |
| [NCT00678392](https://clinicaltrials.gov/study/NCT00678392) | Axitinib (AG 013736) As Second Line Therapy For Metastatic Renal Cell Cancer | Phase 3 | Completed | 723 | Hokkaido University Hospital • Sapporo Medical University School of Medicine • University of Tsukuba, Graduate School of Comprehensive Human Sciences, Department of Urology ほか 15 施設 | 2008-09-03 – 2016-02-25 |
| [NCT05059522](https://clinicaltrials.gov/study/NCT05059522) | Continued Access Study for Participants Deriving Benefit in Pfizer-Sponsored Avelumab Parent Studies That Are Closing | Phase 3 | Active Not Recruiting | 77 | Oita University Hospital • National Cancer Center Hospital • Japanese Foundation for Cancer Research ほか 1 施設 | 2021-09-29 – 2026-12-31 |
| [NCT01210495](https://clinicaltrials.gov/study/NCT01210495) | Axitinib For The Treatment Of Advanced Hepatocellular Carcinoma | Phase 2 | Completed | 224 | Aichi Cancer Center Central Hospital, Diagnostic and Interventional Radiology • Chiba University Hospital • Gifu Municipal Hospital ほか 6 施設 | 2010-12-06 – 2016-12-20 |
| [NCT07227415](https://clinicaltrials.gov/study/NCT07227415) | Symbiotic-GU-08: A Study to Learn About the Medicine Called PF-08634404 Dosed Alone and in Combination With Other Anticancer Therapies in Adults With… | Phase 1/2 | Recruiting | 224 | Yokohama City University Medical Center • The University of Osaka Hospital • Keio university hospital ほか 2 施設 | 2026-02-10 – 2028-11-01 |
| [NCT00835978](https://clinicaltrials.gov/study/NCT00835978) | Axitinib (AG-013736) With Or Without Dose Titration (Increase) In Patients With Kidney Cancer | Phase 2 | Completed | 213 | Nagoya University Hospital • Sapporo Medical University Hospital • Hokkaido University Hospital ほか 12 施設 | 2009-08 – 2016-02 |
| [NCT00768755](https://clinicaltrials.gov/study/NCT00768755) | Evaluation Of The Efficacy Of The Combination Of Axitinib With Pemetrexed And Cisplatin In The Treatment Of Non-Squamous Non-Small Cell Lung Cancer | Phase 1/2 | Completed | 180 | Pfizer Investigational Site | 2009-01 – 2012-03 |
| [NCT00615056](https://clinicaltrials.gov/study/NCT00615056) | A Study Combining FOLFOX or FOLFIRI With AG-013736 or Bevacizumab (Avastin) in Patients With Metastatic Colorectal Cancer After Failure Of One First L… | Phase 2 | Completed | 171 | Pfizer Investigational Site | 2008-03 – 2012-04 |
| [NCT00569946](https://clinicaltrials.gov/study/NCT00569946) | Study Of AG-013736 (Axitinib) As Second-Line Treatment In Patients With Metastatic Renal Cell Cancer (mRCC) | Phase 2 | Completed | 64 | National Cancer Center East Hospital • Hokkaido University Hospital • Tsukuba University Hospital ほか 15 施設 | 2007-12-12 – 2012-10-30 |
| [NCT05017012](https://clinicaltrials.gov/study/NCT05017012) | A Study to Evaluate the Bioavailability of Pembrolizumab (MK-3475) Via Subcutaneous (SC) Injection of Pembrolizumab Formulated With Berahyaluronidase… | Phase 1 | Completed | 142 | Kansai Medical University Hospital ( Site 0112) • Saitama Prefectural Cancer Center ( Site 0110) • Shizuoka Cancer Center ( Site 0111) ほか 2 施設 | 2021-09-21 – 2026-05-19 |
| [NCT04458259](https://clinicaltrials.gov/study/NCT04458259) | Study of PF-07265807 in Participants With Metastatic Solid Tumors. | Phase 1 | Terminated | 88 | National Cancer Center Hospital East | 2020-09-24 – 2024-11-15 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 18 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-axitinib-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622183401 | インライタ錠５ｍｇ | 有効 |
| 622183301 | インライタ錠１ｍｇ | 有効 |

<!-- licenses:end -->

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 分子標的薬（チロシンキナーゼ阻害薬） |
| 骨髄抑制リスク | 添付文書の警告および注意事項を参照してください |
| 催吐性分類 | 添付文書の警告および注意事項を参照してください |
| モニタリング項目 | 添付文書の警告および注意事項を参照してください |
| 取り扱い防護 | 添付文書の警告および注意事項を参照してください |

<!-- review:begin jp-lf-20261225-axitinib-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Axitinib のデータには医薬品コードが 2 件あり、うち有効が 2 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠５ｍｇ | 1 |
| 規格・剤形 | 錠１ｍｇ | 1 |
| 単剤／配合剤 | 単剤 | 2 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 2 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-axitinib-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：今回まとめたデータでは 100 件の相互作用が報告されています。主なものは以下のとおりです。
  - **重大 (Major)**：クラリスロマイシン、デキサメタゾン
  - **中等度 (Moderate)**：アプレピタント、クロトリマゾール、ミコナゾール、ナルトレキソン
  - **軽微 (Minor)**：H2 ブロッカー（ファモチジン、ラニチジン、シメチジン、ニザチジン）、プロトンポンプ阻害薬（ラベプラゾール、エソメプラゾール、ランソプラゾール、デクスランソプラゾール）、制酸薬（水酸化アルミニウム、炭酸カルシウム、マグネシウム製剤）

警告および禁忌については、添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
脂肪肉腫を直接対象とした臨床試験はなく、裏付けは粘液型脂肪肉腫の前臨床研究 1 編にとどまります。現時点では TxGNN の予測を実臨床に進める根拠が不足しています。

**進める場合に必要なもの：**
- 脂肪肉腫（特に組織型ごと）を対象とした臨床データまたは追加の前臨床データ
- 詳細な作用機序データ（MOA）
- 添付文書に基づく警告・禁忌の確認（日本での安全性情報の取得）
- 強い相互作用を示す薬剤（クラリスロマイシン、デキサメタゾンなど）の併用管理計画
- 日本での承認状況（現在の承認適応症と各承認番号の状態）の再確認

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Inlyta (axitinib) prescribing information, U.S. Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8a903e31-936e-4ed7-8a59-59f32374f338) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→根治切除不能又は転移性の腎細胞癌… | 訂正 | [添付文書（効能又は効果）：インライタ錠1mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00060729、2026年2月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00060729)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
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

**商品名**：インライタ

**販売名（規格別）**：インライタ錠1mg、インライタ錠5mg
<!-- brand-names:end -->

