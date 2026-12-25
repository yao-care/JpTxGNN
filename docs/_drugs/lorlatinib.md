---
layout: default
title: Lorlatinib
parent: モデル予測のみ
nav_order: 194
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Lorlatinib：予測新適応症は遺伝性歯肉線維腫症 (fibromatosis, gingival)（エビデンスレベル L5）。既存適応症：非小細胞肺癌（ALK 陽性）"
monitor_inn: "Lorlatinib"
predicted_indications: ["fibromatosis, gingival", "fibroma of lung", "hamartoma of lung", "lung benign neoplasm", "lung germ cell tumor", "pulmonary sulcus neoplasm", "inclusion body myopathy with early-onset Paget disease with or without frontotemporal dementia", "junctional epidermolysis bullosa", "Leukomelanoderma-infantilism-intellectual disability-hypodontia-hypotrichosis syndrome"]
---

# Lorlatinib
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

## ロルラチニブ：非小細胞肺癌から線維腫性歯肉増殖症（歯肉線維腫症）へ
{: .text-alpha }

## 一言要約

ロルラチニブは脳移行性のある ALK/ROS1 チロシンキナーゼ阻害薬で、元々は非小細胞肺癌（ALK 陽性）の治療に使用されていました。
TxGNN モデルは**遺伝性歯肉線維腫症 (fibromatosis, gingival)** に有効である可能性を予測していますが、この疾患に直接関連する臨床試験・文献はなく、予測はモデルのみに基づいています。
なお、予測順位の下位には肺関連腫瘍（肺門部癌、肺良性腫瘍など）があり、これらでは ALK 陽性肺癌に関する文献が間接的な裏付けとなっています。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 非小細胞肺癌（ALK 陽性） |
| 予測新規適応症 | 遺伝性歯肉線維腫症 (fibromatosis, gingival) |
| TxGNN 予測スコア | 0.9981 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 2 件／全 2 件） |
| 承認番号数 | 2 件（有効 2 件） |
| 推奨決定 | Hold |

注：日本の承認情報には適応症の記載がないため、既存適応症は薬物の既知の用途（ALK 陽性非小細胞肺癌）から記載しています。

## この予測が妥当である理由

現在、詳細な作用機序データは取得できていません。既知の情報によると、ロルラチニブは第三世代の ALK/ROS1 チロシンキナーゼ阻害薬であり、ALK 陽性非小細胞肺癌では Phase 3 の CROWN 試験で、クリゾチニブに対する無増悪生存期間の改善と頭蓋内活性が示されています。

一方、遺伝性歯肉線維腫症で ALK/ROS1 が病因として関与するという根拠は確立されていません。したがって、この予測は計算モデル上の関連性にとどまり、機序的な裏付けは弱いと評価します。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

参考として、予測順位 4 位の「肺門部癌 (lung hilum carcinoma)」には、ALK 陽性肺癌に対するネオアジュバント療法で病理学的完全奏効が得られた症例報告が 1 件あります（[37934724](https://pubmed.ncbi.nlm.nih.gov/37934724/)、2023 年、The American Journal of Case Reports）。ただし単一症例であり、本疾患の予測を裏付けるものではありません。

<!-- review:begin jp-lt-20261225-lorlatinib-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Lorlatinib を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT05144997](https://clinicaltrials.gov/study/NCT05144997) | Lorlatinib Continuation Study | Phase 4 | Active Not Recruiting | 76 | Aichi Cancer Center Hospital | 2021-12-28 – 2029-10-25 |
| [NCT03052608](https://clinicaltrials.gov/study/NCT03052608) | A Study Of Lorlatinib Versus Crizotinib In First Line Treatment Of Patients With ALK-Positive NSCLC | Phase 3 | Active Not Recruiting | 296 | Aichi cancer center central hospital • Nagoya University Hospital • National Hospital Organization Shikoku Cancer Center ほか 16 施設 | 2017-04-27 – 2028-12-31 |
| [NCT07617337](https://clinicaltrials.gov/study/NCT07617337) | AQUA07 in Patients With ALK-Positive Non-Small Cell Lung Cancer | Phase 1 | Recruiting | 102 | Aichi Cancer Center Hospital • National Cancer Center Hospital East • Kindai University Hospital ほか 3 施設 | 2026-07-24 – 2030-08-31 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 3 件のうち 3 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-lorlatinib-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622653201 | ローブレナ錠２５ｍｇ | 有効 |
| 622653301 | ローブレナ錠１００ｍｇ | 有効 |

<!-- licenses:end -->

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 分子標的薬（ALK/ROS1 チロシンキナーゼ阻害薬） |
| 骨髄抑制リスク | 添付文書の警告および注意事項を参照してください |
| 催吐性分類 | 添付文書の警告および注意事項を参照してください |
| モニタリング項目 | 文献上、脂質（高コレステロール血症・高トリグリセリド血症）、体重、中枢神経系症状、肺障害の観察が重要とされています。CBC、肝腎機能も添付文書に従って確認してください |
| 取り扱い防護 | 添付文書および施設の抗悪性腫瘍薬取り扱い規程を参照してください |

<!-- review:begin jp-lf-20261225-lorlatinib-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Lorlatinib のデータには医薬品コードが 2 件あり、うち有効が 2 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠２５ｍｇ | 1 |
| 規格・剤形 | 錠１００ｍｇ | 1 |
| 単剤／配合剤 | 単剤 | 2 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 2 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-lorlatinib-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：100 件の相互作用が検出されています。主なものは以下のとおりです。
  - **Major**：デキサメタゾン、クラリスロマイシン
  - **Moderate**：ヒドロコルチゾン、トリアムシノロン、ベタメタゾン、ブプロピオン、アプレピタント、モルヒネ、シメチジン、アロセトロン、ダパグリフロジン、エンパグリフロジン、サキサグリプチン、リナグリプチン、グリメピリド、クロルプロパミド、ドロナビノール、エリグルスタット、ナルデメジン、ナロキセゴル
- **文献で報告されている有害事象**：高脂血症・複合型脂質異常症、急性呼吸窮迫症候群、Sweet 症候群、神経芽腫患者での抗 GD2 抗体併用時の肺毒性など。

警告・禁忌については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 予測スコアは高いものの、遺伝性歯肉線維腫症に対する臨床試験・文献がなく、ALK/ROS1 阻害との機序的関連も確立されていません（L5）。

<!-- review:begin jp-lic-20261106-lorlatinib-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「予測スコアは高いものの、遺伝性歯肉線維腫症に対する臨床試験・文献がなく、ALK/ROS1 阻害との機序的関連も確立されていません（L5）。／日本の承認は失効しており、添付文書の警告・禁忌も未確認です。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-lorlatinib-1 -->

**進める場合に必要なもの：**
- 添付文書（PMDA）の警告・禁忌の取得と安全性評価
- 詳細な作用機序（MOA）データの取得
- 歯肉線維腫症の病態（遺伝子変異など）と ALK/ROS1 経路の関連を検証する前臨床研究
- 投与経路（経口錠のみ）と対象疾患の適合性の検討
- 予測順位の高い他候補のうち、ALK 陽性肺癌に近い疾患（肺門部癌、肺溝腫瘍など）を優先的に再評価すること

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本の承認は失効しており、添付文書の警告・禁忌も未確認です」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 2 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 3 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ローブレナ

**販売名（規格別）**：ローブレナ錠100mg、ローブレナ錠25mg
<!-- brand-names:end -->

