---
layout: default
title: Crizotinib
parent: モデル予測のみ
nav_order: 97
evidence_level: L5
indication_count: 9
monitor_inn: "Crizotinib"
predicted_indications: ["fibromatosis, gingival", "fibroma of lung", "hamartoma of lung", "lung benign neoplasm", "pulmonary sulcus neoplasm", "lung germ cell tumor", "inclusion body myopathy with early-onset Paget disease with or without frontotemporal dementia", "junctional epidermolysis bullosa", "Leukomelanoderma-infantilism-intellectual disability-hypodontia-hypotrichosis syndrome"]
last_modified_at: 2026-12-01
description: "Crizotinib：予測新適応症は歯肉線維腫症 (fibromatosis, gingival)（エビデンスレベル L5）。薬価基準の品目：2 件（現在収載 2 件）"
---

# Crizotinib
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **9** 件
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

## クリゾチニブ：ALK/ROS1/MET チロシンキナーゼ阻害薬 → 歯肉線維腫症 (fibromatosis, gingival)
{: .text-alpha }

## 一言要約

クリゾチニブは ALK・ROS1・MET を阻害するチロシンキナーゼ阻害薬です。
TxGNN モデルは**歯肉線維腫症 (fibromatosis, gingival)** に有効である可能性を予測していますが、この疾患を直接検討した臨床試験・文献は **0 件**で、予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | ALK融合遺伝子陽性又はROS1融合遺伝子陽性の切除不能な進行・再発の非小細胞肺癌 |
| 予測新規適応症 | 歯肉線維腫症 (fibromatosis, gingival) |
| TxGNN 予測スコア | 0.9981 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 2 件／全 2 件） |
| 承認番号数 | 2 件（有効 2 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-crizotinib-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（ザーコリカプセル200mg）の効能又は効果は「ALK融合遺伝子陽性又はROS1融合遺伝子陽性の切除不能な進行・再発の非小細胞肺癌」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ザーコリカプセル200mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00060351、2023年3月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00060351)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-crizotinib-1 -->

## この予測が妥当である理由

米国 FDA が承認した Crizotinib の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「クリゾチニブは、ALK、肝細胞増殖因子受容体（HGFR、c-Met）、ROS1（c-ros）およびRecepteur d'Origine Nantais（RON）を含む受容体チロシンキナーゼの阻害薬である。転座がALK遺伝子に影響を及ぼし、その結果、発がん性融合タンパク質が発現することがある。」英語原文："Crizotinib is an inhibitor of receptor tyrosine kinases including ALK, Hepatocyte Growth Factor Receptor (HGFR, c-Met), ROS1 (c-ros), and Recepteur d'Origine Nantais (RON). Translocations can affect the ALK gene resulting in the expression of oncogenic fusion proteins."（[DailyMed: Xalkori (crizotinib) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2a51b0de-47d6-455e-a94c-d2c737b04ff7)、版 2026-10-29、参照日 2026-11-19）。クリゾチニブは ALK、ROS1、MET の各チロシンキナーゼを阻害する薬剤として知られています。

歯肉線維腫症とこれらの標的との間に、確立した関連はありません。したがって、機序面の裏付けは現時点では乏しく、この予測はモデルによるスコアに基づくものにとどまります。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

<!-- review:begin jp-lt-20261225-crizotinib-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Crizotinib を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT05160922](https://clinicaltrials.gov/study/NCT05160922) | Crizotinib Continuation Clinical Study | Phase 4 | Active Not Recruiting | 27 | National Hospital Organization Nagoya Medical Center | 2021-12-27 – 2028-03-21 |
| [NCT03052608](https://clinicaltrials.gov/study/NCT03052608) | A Study Of Lorlatinib Versus Crizotinib In First Line Treatment Of Patients With ALK-Positive NSCLC | Phase 3 | Active Not Recruiting | 296 | Aichi cancer center central hospital • Nagoya University Hospital • National Hospital Organization Shikoku Cancer Center ほか 16 施設 | 2017-04-27 – 2028-12-31 |
| [NCT06140836](https://clinicaltrials.gov/study/NCT06140836) | A Study of Repotrectinib Versus Crizotinib in Participants With Locally Advanced or Metastatic Tyrosine Kinase Inhibitor (TKI)-naïve ROS1-positive Non… | Phase 3 | Active Not Recruiting | 190 | Local Institution - 0190 • Local Institution - 0132 • Local Institution - 0174 ほか 9 施設 | 2023-12-21 – 2028-01-03 |
| [NCT01970865](https://clinicaltrials.gov/study/NCT01970865) | A Study Of PF-06463922 An ALK/ROS1 Inhibitor In Patients With Advanced Non Small Cell Lung Cancer With Specific Molecular Alterations | Phase 1/2 | Completed | 364 | Aichi Cancer Center Hospital • Nagoya University Hospital • National Cancer Center Hospital East ほか 8 施設 | 2014-01-08 – 2023-05-24 |
| [NCT01945021](https://clinicaltrials.gov/study/NCT01945021) | Phase II Safety and Efficacy Study of Crizotinib in East Asian Patients With ROS1 Positive, ALK Negative Advanced NSCLC | Phase 2 | Completed | 129 | Shizuoka Cancer Center • Aichi Cancer Center Hospital • National Cancer Center Hospital East ほか 8 施設 | 2013-09-30 – 2020-01-22 |
| [NCT02584634](https://clinicaltrials.gov/study/NCT02584634) | Study to Evaluate Safety, Efficacy, Pharmacokinetics And Pharmacodynamics Of Avelumab In Combination With Either Crizotinib Or PF-06463922 In Patients… | Phase 1/2 | Terminated | 43 | Aichi cancer center central hospital • National Hospital Organization Kyushu Cancer Center • The Cancer Institute Hospital of JFCR | 2015-12-18 – 2022-07-13 |
| [NCT00828919](https://clinicaltrials.gov/study/NCT00828919) | Continuing Access to Axitinib (A406- AG- 013736 ) For Patients Previously Receiving AG 013736 In Clinical Trials | N/A | Completed | 52 | National Cancer Center Hospital East • Kinki University Hospital • Chiba Cancer Center ほか 2 施設 | 2003-03-07 – 2023-08-14 |
| [NCT01121588](https://clinicaltrials.gov/study/NCT01121588) | Studying An Investigational Drug Crizotinib (PF-02341066) In Non Non-Small Cell Lung Cancer Tumors That Are Positive For Anaplastic Lymphoma Kinase (A… | Phase 1 | Terminated | 44 | National Hospital Organization Nagoya Medical Center • National Cancer Center Hospital • National Hospital Organization Kyushu Cancer Center | 2011-03-22 – 2023-09-07 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 8 件のうち 8 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-crizotinib-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622149601 | ザーコリカプセル２００ｍｇ | 有効 |
| 622149701 | ザーコリカプセル２５０ｍｇ | 有効 |

<!-- licenses:end -->

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 分子標的薬（ALK/ROS1/MET チロシンキナーゼ阻害薬） |
| 骨髄抑制リスク | 添付文書の警告および注意事項を参照してください |
| 催吐性分類 | 添付文書の警告および注意事項を参照してください |
| モニタリング項目 | CBC、肝機能、腎機能、心電図（QT 延長・徐脈の報告あり） |
| 取り扱い防護 | 添付文書および施設の抗悪性腫瘍薬取り扱い規程に従ってください |

<!-- review:begin jp-lf-20261225-crizotinib-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Crizotinib のデータには医薬品コードが 2 件あり、うち有効が 2 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | カプセル２００ｍｇ | 1 |
| 規格・剤形 | カプセル２５０ｍｇ | 1 |
| 単剤／配合剤 | 単剤 | 2 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 2 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-crizotinib-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：相互作用 100 件が確認されています。主なものは以下のとおりです。
  - 重大 (Major)：クラリスロマイシン、シサプリド、ドラセトロン、エリグルスタット、グラニセトロン
  - 中等度 (Moderate)：ファモチジン、メトホルミン、ロペラミド、ブプロピオン、アプレピタント、デキサメタゾン、ブデソニド など

その他の安全性情報については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
歯肉線維腫症を直接検討した臨床試験や文献がなく、機序的な裏付けも確認できません。エビデンスはモデル予測のみ（L5）です。

**進める場合に必要なもの：**
- 歯肉線維腫症の病態と ALK/ROS1/MET 経路の関連を示す前臨床・機序研究
- 詳細な作用機序データ（MOA）
- 添付文書（PMDA）の警告・禁忌情報の取得と安全性評価
- 非腫瘍性疾患に対する抗腫瘍性キナーゼ阻害薬の利益・リスク評価

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Xalkori (crizotinib) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2a51b0de-47d6-455e-a94c-d2c737b04ff7) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→ALK融合遺伝子陽性又はROS1融合遺伝子陽性の切除不能な進行・再発の非小細胞肺癌… | 訂正 | [添付文書（効能又は効果）：ザーコリカプセル200mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00060351、2023年3月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00060351)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 2 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 8 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ザーコリ

**販売名（規格別）**：ザーコリカプセル200mg、ザーコリカプセル250mg
<!-- brand-names:end -->

