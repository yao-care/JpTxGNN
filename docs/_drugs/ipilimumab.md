---
layout: default
title: Ipilimumab
parent: モデル予測のみ
nav_order: 188
evidence_level: L5
indication_count: 1
monitor_inn: "Ipilimumab"
predicted_indications: ["choroideremia"]
last_modified_at: 2026-12-01
description: "Ipilimumab：予測新適応症は脈絡膜欠損症 (choroideremia)（エビデンスレベル L5）。薬価基準の品目：2 件（現在収載 2 件）"
---

# Ipilimumab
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

## イピリムマブ：抗CTLA-4抗体 → 脈絡膜欠損症 (choroideremia)
{: .text-alpha }

## 一言要約

イピリムマブは、T細胞の活性化を高める抗CTLA-4抗体です。
TxGNN モデルは**脈絡膜欠損症 (choroideremia)** に有効である可能性を予測していますが、関連する臨床試験・文献は現在ありません。予測はモデル上のものにとどまります。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 根治切除不能な悪性黒色腫／根治切除不能又は転移性の腎細胞癌／MSI-Highを有する治癒切除不能な進行・再発の結腸・直腸癌／切除不能な進行・再発の非小細胞肺癌／切除不能な進行・再発の悪性胸膜中皮腫／根治切除不能な進行・再発の食道癌／切除不能な肝細胞癌 |
| 予測新規適応症 | 脈絡膜欠損症 (choroideremia) |
| TxGNN 予測スコア | 0.9906 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 2 件／全 2 件） |
| 承認番号数 | 2 件（有効 2 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-ipilimumab-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（ヤーボイ点滴静注液20mg）の効能又は効果は「根治切除不能な悪性黒色腫／根治切除不能又は転移性の腎細胞癌／MSI-Highを有する治癒切除不能な進行・再発の結腸・直腸癌／切除不能な進行・再発の非小細胞肺癌／切除不能な進行・再発の悪性胸膜中皮腫／根治切除不能な進行・再発の食道癌／切除不能な肝細胞癌」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ヤーボイ点滴静注液20mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00070074、2026年9月 改訂（第21版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00070074)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-ipilimumab-1 -->

## この予測が妥当である理由

米国 FDA が承認した Ipilimumab の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「CTLA-4はT細胞活性の負の調節因子である。イピリムマブはCTLA-4に結合し、CTLA-4とそのリガンドであるCD80/CD86との相互作用を阻害するモノクローナル抗体である。CTLA-4の阻害により、腫瘍浸潤エフェクターT細胞の活性化及び増殖を含め、T細胞の活性化及び増殖が増強されることが示されている。」英語原文："CTLA-4 is a negative regulator of T-cell activity. Ipilimumab is a monoclonal antibody that binds to CTLA-4 and blocks the interaction of CTLA-4 with its ligands, CD80/CD86. Blockade of CTLA-4 has been shown to augment T-cell activation and proliferation, including the activation and proliferation of tumor infiltrating T-effector cells."（[DailyMed: Yervoy (ipilimumab) prescribing information, E.R. Squibb & Sons, L.L.C.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2265ef30-253e-11df-8a39-0800200c9a66)、版 2026-08-20、参照日 2026-11-19）。イピリムマブは抗CTLA-4抗体であり、T細胞の活性化を促進して抗腫瘍免疫を高める薬剤です。

一方、脈絡膜欠損症は CHM/REP1 遺伝子の変異による単一遺伝子性の遺伝性網膜変性症です。免疫活性化を主作用とするイピリムマブとの間に、機序上の妥当な接点は見いだせません。

TxGNN のスコアは高い値ですが、これを裏付ける臨床試験や文献はありません。現時点では、モデル予測の域を出ない仮説として扱うべきです。

<!-- review:begin jp-lt-20261225-ipilimumab-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Ipilimumab を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT02477826](https://clinicaltrials.gov/study/NCT02477826) | An Investigational Immuno-therapy Trial of Nivolumab, or Nivolumab Plus Ipilimumab, or Nivolumab Plus Platinum-doublet Chemotherapy, Compared to Plati… | Phase 3 | Completed | 2747 | Local Institution - 0153 • Local Institution - 0152 • Local Institution - 0260 ほか 32 施設 | 2015-08-05 – 2024-10-25 |
| [NCT02872116](https://clinicaltrials.gov/study/NCT02872116) | Efficacy Study of Nivolumab Plus Ipilimumab or Nivolumab Plus Chemotherapy Against Chemotherapy in Stomach Cancer or Stomach/Esophagus Junction Cancer | Phase 3 | Completed | 2031 | Local Institution - 0130 • Local Institution - 0128 • Local Institution - 0125 ほか 7 施設 | 2016-10-12 – 2024-06-06 |
| [NCT03138512](https://clinicaltrials.gov/study/NCT03138512) | A Study Comparing Nivolumab, Nivolumab in Combination With Ipilimumab and Placebo in Participants With Localized Kidney Cancer Who Underwent Surgery t… | Phase 3 | Completed | 1641 | Local Institution - 0129 • Local Institution - 0193 • Local Institution - 0158 ほか 21 施設 | 2017-07-07 – 2024-02-01 |
| [NCT01450761](https://clinicaltrials.gov/study/NCT01450761) | Trial in Extensive-Disease Small Cell Lung Cancer (ED-SCLC) Subjects Comparing Ipilimumab Plus Etoposide and Platinum Therapy to Etoposide and Platinu… | Phase 3 | Completed | 1351 | Local Institution | 2011-12-13 – 2017-05-17 |
| [NCT03036098](https://clinicaltrials.gov/study/NCT03036098) | Study of Nivolumab in Combination With Ipilimumab or Standard of Care Chemotherapy Compared to the Standard of Care Chemotherapy Alone in Treatment of… | Phase 3 | Completed | 1314 | Local Institution - 0136 • Local Institution - 0135 • Local Institution - 0147 ほか 17 施設 | 2017-03-24 – 2026-10-20 |
| [NCT01285609](https://clinicaltrials.gov/study/NCT01285609) | Phase 3 Trial in Squamous Non Small Cell Lung Cancer Subjects Comparing Ipilimumab Versus Placebo in Addition to Paclitaxel and Carboplatin | Phase 3 | Completed | 1289 | Local Institution | 2011-01-16 – 2017-08-22 |
| [NCT02231749](https://clinicaltrials.gov/study/NCT02231749) | Nivolumab Combined With Ipilimumab Versus Sunitinib in Previously Untreated Advanced or Metastatic Renal Cell Carcinoma (CheckMate 214) | Phase 3 | Completed | 1096 | Local Institution - 0192 • Local Institution - 0209 • Local Institution - 0187 ほか 23 施設 | 2014-10-16 – 2025-03-21 |
| [NCT03143153](https://clinicaltrials.gov/study/NCT03143153) | A Study to Evaluate Efficacy in Subjects With Esophageal Cancer Treated With Nivolumab and Ipilimumab or Nivolumab Combined With Fluorouracil Plus Cis… | Phase 3 | Completed | 970 | Local Institution - 0152 • Local Institution - 0104 • Local Institution - 0101 ほか 51 施設 | 2017-06-29 – 2025-01-13 |
| [NCT02741570](https://clinicaltrials.gov/study/NCT02741570) | Study of Nivolumab in Combination With Ipilimumab Compared to the Standard of Care (Extreme Regimen) as First Line Treatment in Patients With Recurren… | Phase 3 | Completed | 947 | Local Institution - 0106 • Local Institution - 0100 • Local Institution - 0113 ほか 16 施設 | 2016-10-05 – 2022-09-22 |
| [NCT04026412](https://clinicaltrials.gov/study/NCT04026412) | A Study of Nivolumab and Ipilimumab in Untreated Participants With Stage 3 Non-small Cell Lung Cancer (NSCLC) That is Unable or Not Planned to be Remo… | Phase 3 | Completed | 925 | Local Institution - 0204 • Local Institution - 0212 • Local Institution - 0211 ほか 17 施設 | 2019-10-08 – 2024-11-26 |
| [NCT02538666](https://clinicaltrials.gov/study/NCT02538666) | An Investigational Immuno-therapy Study of Nivolumab, or Nivolumab in Combination With Ipilimumab, or Placebo in Patients With Extensive-Stage Disease… | Phase 3 | Completed | 907 | Local Institution - 0139 • Local Institution - 0142 • Local Institution - 0146 ほか 19 施設 | 2015-10-13 – 2021-11-11 |
| [NCT02388906](https://clinicaltrials.gov/study/NCT02388906) | Efficacy Study of Nivolumab Compared to Ipilimumab in Prevention of Recurrence of Melanoma After Complete Resection of Stage IIIb/c or Stage IV Melano… | Phase 3 | Completed | 906 | Local Institution - 0179 • Local Institution - 0161 • Local Institution - 0174 ほか 7 施設 | 2015-03-16 – 2024-10-16 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 40 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-ipilimumab-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622440501 | ヤーボイ点滴静注液５０ｍｇ １０ｍＬ | 有効 |
| 629917301 | ヤーボイ点滴静注液２０ｍｇ ４ｍＬ | 有効 |

<!-- licenses:end -->

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 免疫療法（免疫チェックポイント阻害薬） |
| 骨髄抑制リスク | 添付文書の警告および注意事項を参照してください |
| 催吐性分類 | 添付文書の警告および注意事項を参照してください |
| モニタリング項目 | 添付文書の警告および注意事項を参照してください |
| 取り扱い防護 | 添付文書の警告および注意事項を参照してください |

<!-- review:begin jp-lf-20261225-ipilimumab-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Ipilimumab のデータには医薬品コードが 2 件あり、うち有効が 2 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 注液５０ｍｇ １０ｍＬ | 1 |
| 規格・剤形 | 注液２０ｍｇ ４ｍＬ | 1 |
| 単剤／配合剤 | 単剤 | 2 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 2 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-ipilimumab-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：本レポート用にまとめたデータでは、相互作用が100件報告されています。主なものは次のとおりです。
  - 重要度「Major」：抗凝固薬（アピキサバン、エドキサバン、ダルテパリン、アルガトロバン、ベトリキサバン、ビバリルジン、デシルジン、ダナパロイドなど）
  - 重要度「Moderate」：副腎皮質ステロイド（ヒドロコルチゾン、デキサメタゾン、プレドニゾロン、プレドニゾン、トリアムシノロン、ベタメタゾン、ブデソニド）、メトロニダゾール、チニダゾール、ナルトレキソン、ロスバスタチン、シンバスタチン

  ステロイドは免疫抑制作用により、イピリムマブの効果に影響する可能性があります。併用時は注意が必要です。

警告・禁忌の詳細は、添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 予測スコアは高いものの、脈絡膜欠損症を直接調べた臨床試験・文献がなく、機序上の接点も見いだせません。エビデンスはモデル予測のみ（L5）です。

**進める場合に必要なもの：**
- 脈絡膜欠損症とCTLA-4経路を結ぶ機序的根拠（前臨床研究など）
- 詳細な作用機序データ（MOA）
- 添付文書の警告・禁忌情報の取得と安全性評価
- 眼科領域への投与経路の適合性の検討

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Yervoy (ipilimumab) prescribing information, E.R. Squibb & Sons, L.L.C.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2265ef30-253e-11df-8a39-0800200c9a66) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→根治切除不能な悪性黒色腫／根治切除不能又は転移性の腎細胞癌／MSI-Highを有する治癒切… | 訂正 | [添付文書（効能又は効果）：ヤーボイ点滴静注液20mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00070074、2026年9月 改訂（第21版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00070074)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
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

**商品名**：ヤーボイ

**販売名（規格別）**：ヤーボイ点滴静注液20mg 4mL、ヤーボイ点滴静注液50mg 10mL
<!-- brand-names:end -->

