---
layout: default
title: Pembrolizumab
parent: モデル予測のみ
nav_order: 238
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-01
monitor_inn: "Pembrolizumab"
predicted_indications: ["fibromatosis, gingival", "inclusion body myopathy with early-onset Paget disease with or without frontotemporal dementia", "hamartoma of lung", "fibroma of lung", "lung benign neoplasm", "ovarioleukodystrophy", "lung germ cell tumor", "pulmonary sulcus neoplasm", "Leukomelanoderma-infantilism-intellectual disability-hypodontia-hypotrichosis syndrome"]
description: "Pembrolizumab：予測新適応症は歯肉線維腫症 (fibromatosis, gingival)（エビデンスレベル L5）。薬価基準の品目：1 件（現在収載 1 件）"
---

# Pembrolizumab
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

## Pembrolizumab: 歯肉線維腫症 (fibromatosis, gingival)
{: .text-alpha }

## 一言要約

ペムブロリズマブは抗 PD-1 抗体で、元々非小細胞肺癌（NSCLC）や転移性悪性黒色腫などの治療に使用されていました。
TxGNN モデルは**歯肉線維腫症 (Fibromatosis, Gingival)** に有効である可能性を予測していますが、この予測を支持する臨床試験や文献は今回のデータにはなく、**モデル予測のみ**の段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 悪性黒色腫、非小細胞肺癌、古典的ホジキンリンパ腫、尿路上皮癌、MSI-High又はTMB-Highを有する固形癌、腎細胞癌、頭頸部癌、食道癌、MSI-Highを有する結腸・直腸癌、ホルモン受容体陰性かつHER2陰性の乳癌、子宮体癌、子宮頸癌、原発性縦隔大細胞型B細胞リンパ腫、胃癌、胆道癌、悪性胸膜中皮腫、白金系抗悪性腫瘍剤抵抗性の再発卵巣癌（病期・治療ラインの条件付き） |
| 予測新規適応症 | 歯肉線維腫症 (fibromatosis, gingival) |
| TxGNN 予測スコア | 0.9940 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 1 件／全 1 件） |
| 承認番号数 | 1 件（有効 1 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-pembrolizumab-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（キイトルーダ点滴静注100mg）の効能又は効果は「悪性黒色腫、非小細胞肺癌、古典的ホジキンリンパ腫、尿路上皮癌、MSI-High又はTMB-Highを有する固形癌、腎細胞癌、頭頸部癌、食道癌、MSI-Highを有する結腸・直腸癌、ホルモン受容体陰性かつHER2陰性の乳癌、子宮体癌、子宮頸癌、原発性縦隔大細胞型B細胞リンパ腫、胃癌、胆道癌、悪性胸膜中皮腫、白金系抗悪性腫瘍剤抵抗性の再発卵巣癌（病期・治療ラインの条件付き）」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：キイトルーダ点滴静注100mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00068708、2026年9月 改訂（第28版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00068708)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-pembrolizumab-1 -->

## この予測が妥当である理由

現在、詳細な作用機序データは登録されていません。ただし既知の情報では、ペムブロリズマブは PD-1（PDCD1、CD279）を標的とするヒト化抗体で、PD-1 を阻害して腫瘍に対する T 細胞の抗腫瘍活性を回復させる免疫チェックポイント阻害薬です。

一方、歯肉線維腫症は腫瘍ではない線維性の過成長です。PD-1 シグナルとの機序的なつながりを示す根拠はなく、既存適応症（悪性腫瘍）との関連性も見いだせません。TxGNN のスコアは高いものの、機序面・臨床面の裏付けはなく、予測の妥当性は現時点で支持されません。

<!-- review:begin jp-lt-20261225-pembrolizumab-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Pembrolizumab を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT03486873](https://clinicaltrials.gov/study/NCT03486873) | Long-term Safety and Efficacy Extension Study for Participants With Advanced Tumors Who Are Currently on Treatment or in Follow-up in a Pembrolizumab… | Phase 3 | Recruiting | 3500 | National Hospital Organization Nagoya Medical Center ( Site 3109) • Aichi Cancer Center ( Site 3101) • Nagoya University Hospital ( Site 3151) ほか 84 施設 | 2018-08-21 – 2043-08-04 |
| [NCT06966700](https://clinicaltrials.gov/study/NCT06966700) | A Clinical Study of Sacituzumab Tirumotecan (Sac-TMT, MK-2870) in People With Breast Cancer (MK-2870-032) | Phase 3 | Recruiting | 2400 | Nagoya City University Hospital ( Site 2310) • National Hospital Organization Shikoku Cancer Center ( Site 2319) • National Hospital Organization Hokkaido Cancer Center ( Site 2300) ほか 19 施設 | 2025-06-30 – 2034-12-29 |
| [NCT05239728](https://clinicaltrials.gov/study/NCT05239728) | A Study of Belzutifan (MK-6482) Plus Pembrolizumab (MK-3475) Versus Placebo Plus Pembrolizumab in Participants With Clear Cell Renal Cell Carcinoma Po… | Phase 3 | Active Not Recruiting | 1841 | Fujita Health University Hospital ( Site 1709) • National Cancer Center Hospital East ( Site 1704) • Toho University Sakura Medical Center ( Site 1718) ほか 18 施設 | 2022-03-15 – 2029-09-28 |
| [NCT04736706](https://clinicaltrials.gov/study/NCT04736706) | A Study of Pembrolizumab (MK-3475) in Combination With Belzutifan (MK-6482) and Lenvatinib (MK-7902), or Pembrolizumab/Quavonlimab (MK-1308A) in Combi… | Phase 3 | Active Not Recruiting | 1688 | Fujita Health University Hospital ( Site 5003) • National Cancer Center Hospital East ( Site 5000) • Ehime University Hospital ( Site 5020) ほか 20 施設 | 2021-04-14 – 2027-04-22 |
| [NCT05899608](https://clinicaltrials.gov/study/NCT05899608) | Clinical Study of Ivonescimab for First-line Treatment of Metastatic NSCLC Patients | Phase 3 | Active Not Recruiting | 1600 | Fujita Health University Hospital • National Hospital Organization Kyusyu Medical Center • Hirosaki University Hospital ほか 15 施設 | 2023-10-26 – 2029-12-31 |
| [NCT05665595](https://clinicaltrials.gov/study/NCT05665595) | A Study of Adjuvant Pembrolizumab/Vibostolimab (MK-7684A) Versus Pembrolizumab for Resected High-Risk Melanoma in Participants With High-Risk Stage II… | Phase 3 | Terminated | 1594 | Nagoya University Hospital ( Site 1753) • Sapporo Medical University Hospital ( Site 1755) • Niigata Cancer Center Hospital ( Site 1751) ほか 3 施設 | 2023-01-19 – 2025-09-24 |
| [NCT03675737](https://clinicaltrials.gov/study/NCT03675737) | Pembrolizumab (MK-3475) Plus Chemotherapy Versus Placebo Plus Chemotherapy in Participants Gastric or Gastroesophageal Junction (GEJ) Adenocarcinoma (… | Phase 3 | Completed | 1579 | Aichi Cancer Center Hospital ( Site 2619) • National Cancer Center Hospital East ( Site 2617) • Hyogo Cancer Center ( Site 2604) ほか 17 施設 | 2018-11-08 – 2025-03-03 |
| [NCT06393374](https://clinicaltrials.gov/study/NCT06393374) | Sacituzumab Tirumotecan (MK-2870) Plus Pembrolizumab Versus TPC in TNBC Who Did Not Achieve pCR (MK-2870-012) | Phase 3 | Recruiting | 1530 | Nagoya City University Hospital ( Site 3414) • National Cancer Center Hospital East ( Site 3403) • Gunma Prefectural Cancer Center ( Site 3428) ほか 23 施設 | 2024-06-24 – 2037-12-14 |
| [NCT05633654](https://clinicaltrials.gov/study/NCT05633654) | Study of Sacituzumab Govitecan-hziy and Pembrolizumab Versus Treatment of Physician's Choice in Patients With Triple Negative Breast Cancer Who Have R… | Phase 3 | Recruiting | 1514 | Aichi Cancer Center • Juntendo University Hospital • Chiba Cancer Center ほか 5 施設 | 2022-12-12 – 2031-08 |
| [NCT03711032](https://clinicaltrials.gov/study/NCT03711032) | Efficacy and Safety of Pembrolizumab (MK-3475) in Combination With Bacillus Calmette-Guerin (BCG) in High-Risk Non-Muscle Invasive Bladder Cancer (HR… | Phase 3 | Active Not Recruiting | 1397 | Hirosaki University Hospital ( Site 0407) • Ehime University Hospital ( Site 0414) • University of Tsukuba Hospital ( Site 0412) ほか 11 施設 | 2018-12-24 – 2034-11-20 |
| [NCT03740165](https://clinicaltrials.gov/study/NCT03740165) | Study of Chemotherapy With Pembrolizumab (MK-3475) Followed by Maintenance With Olaparib (MK-7339) for the First-Line Treatment of Women With BRCA Non… | Phase 3 | Completed | 1367 | National Cancer Center Hospital East ( Site 2602) • National Hospital Organization Shikoku Cancer Center ( Site 2601) • Ehime University Hospital ( Site 2600) ほか 13 施設 | 2018-12-18 – 2026-06-16 |
| [NCT06312176](https://clinicaltrials.gov/study/NCT06312176) | A Study of Sacituzumab Tirumotecan (MK-2870) as a Single Agent and in Combination With Pembrolizumab (MK-3475) Versus Treatment of Physician's Choice… | Phase 3 | Active Not Recruiting | 1320 | Nagoya City University Hospital ( Site 2474) • National Cancer Center Hospital East ( Site 2463) • Hokkaido University Hospital ( Site 2460) ほか 21 施設 | 2024-04-14 – 2032-06-11 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 200 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-pembrolizumab-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622515801 | キイトルーダ点滴静注１００ｍｇ ４ｍＬ | 有効 |

<!-- licenses:end -->

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 免疫療法（抗 PD-1 モノクローナル抗体）。従来型の細胞毒性薬ではない |
| 骨髄抑制リスク | 添付文書の警告および注意事項を参照してください |
| 催吐性分類 | 添付文書の警告および注意事項を参照してください |
| モニタリング項目 | 添付文書の警告および注意事項を参照してください。免疫関連有害事象（内分泌、肝、腸、皮膚など）の監視が一般的に重要です |
| 取り扱い防護 | 添付文書の警告および注意事項を参照してください |

<!-- review:begin jp-lf-20261225-pembrolizumab-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Pembrolizumab のデータには医薬品コードが 1 件あり、うち有効が 1 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 注１００ｍｇ ４ｍＬ | 1 |
| 単剤／配合剤 | 単剤 | 1 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 1 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-pembrolizumab-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**（13 件を確認）：
  - **重大 (Major)**：レナリドミド、ポマリドミド、サリドマイド
  - **中等度 (Moderate)**：コルチコステロイド系薬（ヒドロコルチゾン、トリアムシノロン、デキサメタゾン、ベタメタゾン、ブデソニド、プレドニゾロン、プレドニゾン、メチルプレドニゾロン、デフラザコート）。免疫抑制作用により効果が減弱する可能性があります。
- その他の警告・禁忌については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測を支持する臨床試験・文献がなく、モデル予測のみ（L5）です。歯肉線維腫症は非腫瘍性の線維性疾患で、PD-1 阻害との機序的関連も見られません。

<!-- review:begin jp-lic-20261106-pembrolizumab-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「歯肉線維腫症は非腫瘍性の線維性疾患で、PD-1 阻害との機序的関連も見られません。また、日本の承認は取消済みで、添付文書ベースの安全性情報も未確認です。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-pembrolizumab-1 -->

**進める場合に必要なもの：**
- 歯肉線維腫症と PD-1 経路を結ぶ機序的・前臨床エビデンス
- 詳細な薬物作用機序データ（MOA）の補充
- 添付文書（警告・禁忌）の確認と安全性スクリーニング
- 関連する臨床試験・文献の再検索

---

**参考：他の予測候補について**
同じ薬物の予測上位 10 件のうち、肺門部肺癌（L4、症例報告のみ）、肺良性腫瘍（L4、悪性 NSCLC/SCLC の文献は間接的）、肺胚細胞腫瘍（L4、間接的な試験のみ）などの肺関連疾患は、歯肉線維腫症よりも機序的な関連性があります。ただし、いずれも直接的な臨床エビデンスは不十分で、推奨は Hold または Research Question にとどまります。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「また、日本の承認は取消済みで、添付文書ベースの安全性情報も未確認です」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→悪性黒色腫、非小細胞肺癌、古典的ホジキンリンパ腫、尿路上皮癌、MSI-High又はTMB-… | 訂正 | [添付文書（効能又は効果）：キイトルーダ点滴静注100mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00068708、2026年9月 改訂（第28版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00068708)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 1 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 12 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：キイトルーダ

**販売名（規格別）**：キイトルーダ点滴静注100mg 4mL
<!-- brand-names:end -->

