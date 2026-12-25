---
layout: default
title: Capecitabine
parent: モデル予測のみ
nav_order: 74
evidence_level: L5
indication_count: 1
monitor_inn: "Capecitabine"
predicted_indications: ["gastric adenocarcinoma and proximal polyposis of the stomach"]
last_modified_at: 2026-12-01
description: "Capecitabine：予測新適応症は胃腺癌・胃近位部ポリポーシス (gastric adenocarcinoma and proximal polyposis of the stomach)（エビデンスレベル L5）。薬価基準の品目：9 件（現在収載 9 件）"
---

# Capecitabine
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

## カペシタビン：フルオロピリミジン系代謝拮抗薬 → 胃腺癌・胃近位部ポリポーシス (gastric adenocarcinoma and proximal polyposis of the stomach)
{: .text-alpha }

## 一言要約

カペシタビンは経口投与後に 5-フルオロウラシル (5-FU) へ変換されるフルオロピリミジン系の代謝拮抗薬です。
TxGNN モデルは**胃腺癌・胃近位部ポリポーシス (gastric adenocarcinoma and proximal polyposis of the stomach)** に有効である可能性を予測しています。
ただし、この疾患を直接検討した臨床試験・文献は、今回まとめたデータには **0 件**で、エビデンスはモデル予測のみです。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 手術不能又は再発乳癌／結腸・直腸癌／胃癌 |
| 予測新規適応症 | 胃腺癌・胃近位部ポリポーシス (gastric adenocarcinoma and proximal polyposis of the stomach) |
| TxGNN 予測スコア | 0.9994 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 9 件／全 9 件） |
| 承認番号数 | 9 件（有効 9 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-capecitabine-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（ゼローダ錠300）の効能又は効果は「手術不能又は再発乳癌／結腸・直腸癌／胃癌」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ゼローダ錠300（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00049412、2026年2月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00049412)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-capecitabine-1 -->

## この予測が妥当である理由

米国 FDA が承認した Capecitabine の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「カペシタビンは生体内でフルオロウラシルに代謝される。正常細胞及び腫瘍細胞はいずれも、フルオロウラシルを5-フルオロ-2'-デオキシウリジン一リン酸（FdUMP）及び5-フルオロウリジン三リン酸（FUTP）に代謝する。これらの代謝物は2つの異なる機序により細胞傷害を引き起こす。」英語原文："Capecitabine is metabolized to fluorouracil in vivo. Both normal and tumor cells metabolize fluorouracil to 5-fluoro-2'-deoxyuridine monophosphate (FdUMP) and 5-fluorouridine triphosphate (FUTP). These metabolites cause cell injury by two different mechanisms."（[DailyMed: Xeloda (capecitabine) prescribing information, H2-Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e702d84d-7162-4751-bf37-d724cc7e45a5)、版 2026-02-05、参照日 2026-11-19）。一般に、カペシタビンは経口プロドラッグとして 5-FU に変換され、チミジル酸合成酵素を阻害して増殖細胞の DNA 合成を妨げます。

予測された疾患は GAPPS と呼ばれる遺伝性症候群で、APC 遺伝子のプロモーター 1B の変異との関連が知られています。胃の腫瘍性病変という点では、カペシタビンが既に使われている消化管の癌と近い領域にあります。

ただし、GAPPS に対するカペシタビンの有効性を支持する根拠は、TxGNN の予測以外にありません。高いスコアは、胃癌に対する既存の使用実績を反映している可能性が高く、GAPPS 特有の効果を示すとは限りません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

<!-- review:begin jp-lt-20261225-capecitabine-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Capecitabine を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT06966700](https://clinicaltrials.gov/study/NCT06966700) | A Clinical Study of Sacituzumab Tirumotecan (Sac-TMT, MK-2870) in People With Breast Cancer (MK-2870-032) | Phase 3 | Recruiting | 2400 | Nagoya City University Hospital ( Site 2310) • National Hospital Organization Shikoku Cancer Center ( Site 2319) • National Hospital Organization Hokkaido Cancer Center ( Site 2300) ほか 19 施設 | 2025-06-30 – 2034-12-29 |
| [NCT07431281](https://clinicaltrials.gov/study/NCT07431281) | Sonesitatug Vedotin in Combination With Capecitabine With or Without Rilvegostomig in Participants With Advanced or Metastatic Gastric, Gastroesophage… | Phase 3 | Recruiting | 2130 | Research Site | 2026-02-03 – 2031-10-27 |
| [NCT02872116](https://clinicaltrials.gov/study/NCT02872116) | Efficacy Study of Nivolumab Plus Ipilimumab or Nivolumab Plus Chemotherapy Against Chemotherapy in Stomach Cancer or Stomach/Esophagus Junction Cancer | Phase 3 | Completed | 2031 | Local Institution - 0130 • Local Institution - 0128 • Local Institution - 0125 ほか 7 施設 | 2016-10-12 – 2024-06-06 |
| [NCT06112379](https://clinicaltrials.gov/study/NCT06112379) | A Phase III Randomised Study to Evaluate Dato-DXd and Durvalumab for Neoadjuvant/Adjuvant Treatment of Triple-Negative or Hormone Receptor-low/HER2-ne… | Phase 3 | Active Not Recruiting | 1902 | Research Site | 2023-11-14 – 2032-09-23 |
| [NCT03675737](https://clinicaltrials.gov/study/NCT03675737) | Pembrolizumab (MK-3475) Plus Chemotherapy Versus Placebo Plus Chemotherapy in Participants Gastric or Gastroesophageal Junction (GEJ) Adenocarcinoma (… | Phase 3 | Completed | 1579 | Aichi Cancer Center Hospital ( Site 2619) • National Cancer Center Hospital East ( Site 2617) • Hyogo Cancer Center ( Site 2604) ほか 17 施設 | 2018-11-08 – 2025-03-03 |
| [NCT06393374](https://clinicaltrials.gov/study/NCT06393374) | Sacituzumab Tirumotecan (MK-2870) Plus Pembrolizumab Versus TPC in TNBC Who Did Not Achieve pCR (MK-2870-012) | Phase 3 | Recruiting | 1530 | Nagoya City University Hospital ( Site 3414) • National Cancer Center Hospital East ( Site 3403) • Gunma Prefectural Cancer Center ( Site 3428) ほか 23 施設 | 2024-06-24 – 2037-12-14 |
| [NCT05633654](https://clinicaltrials.gov/study/NCT05633654) | Study of Sacituzumab Govitecan-hziy and Pembrolizumab Versus Treatment of Physician's Choice in Patients With Triple Negative Breast Cancer Who Have R… | Phase 3 | Recruiting | 1514 | Aichi Cancer Center • Juntendo University Hospital • Chiba Cancer Center ほか 5 施設 | 2022-12-12 – 2031-08 |
| [NCT06312176](https://clinicaltrials.gov/study/NCT06312176) | A Study of Sacituzumab Tirumotecan (MK-2870) as a Single Agent and in Combination With Pembrolizumab (MK-3475) Versus Treatment of Physician's Choice… | Phase 3 | Active Not Recruiting | 1320 | Nagoya City University Hospital ( Site 2474) • National Cancer Center Hospital East ( Site 2463) • Hokkaido University Hospital ( Site 2460) ほか 21 施設 | 2024-04-14 – 2032-06-11 |
| [NCT05629585](https://clinicaltrials.gov/study/NCT05629585) | A Study of Dato-DXd With or Without Durvalumab Versus Investigator's Choice of Therapy in Patients With Stage I-III Triple-negative Breast Cancer With… | Phase 3 | Active Not Recruiting | 1174 | Research Site | 2022-11-28 – 2030-02-28 |
| [NCT05568095](https://clinicaltrials.gov/study/NCT05568095) | A Clinical Trial of a New Combination Treatment, Domvanalimab and Zimberelimab, Plus Chemotherapy, for People With an Upper Gastrointestinal Tract Can… | Phase 3 | Completed | 1040 | Research Site | 2022-11-21 – 2026-08-28 |
| [NCT03221426](https://clinicaltrials.gov/study/NCT03221426) | Study of Pembrolizumab (MK-3475) Plus Chemotherapy Versus Placebo Plus Chemotherapy in Participants With Gastric or Gastroesophageal Junction (GEJ) Ad… | Phase 3 | Completed | 1007 | Aichi Cancer Center Hospital ( Site 0165) • National Cancer Center Hospital East ( Site 0178) • National Hospital Organization Shikoku Cancer Center ( Site 0186) ほか 27 施設 | 2017-10-09 – 2025-04-23 |
| [NCT07060807](https://clinicaltrials.gov/study/NCT07060807) | A Clinical Study of Patritumab Deruxtecan to Treat Breast Cancer (MK-1022-016) | Phase 3 | Recruiting | 1000 | Aichi Cancer Center ( Site 3200) • Nagoya City University Hospital ( Site 3210) • National Hospital Organization Shikoku Cancer Center ( Site 3218) ほか 17 施設 | 2025-07-21 – 2033-07-14 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 86 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-capecitabine-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 610470009 | ゼローダ錠３００ ３００ｍｇ | 有効 |
| 670470009 | ゼローダ錠３００ ３００ｍｇ（選） | 有効 |
| 622700101 | カペシタビン錠３００ｍｇ「ＪＧ」 | 有効 |
| 622679002 | カペシタビン錠３００ｍｇ「タカタ」 | 有効 |
| 622674301 | カペシタビン錠３００ｍｇ「日医工」 | 有効 |

上表はデータ上の 9 件のうち 5 件です。

<!-- licenses:end -->

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 従来型細胞毒性薬（フルオロピリミジン系） |
| 骨髄抑制リスク | 添付文書の警告および注意事項を参照してください |
| 催吐性分類 | 添付文書の警告および注意事項を参照してください |
| モニタリング項目 | CBC（分画を含む）、肝機能、腎機能 |
| 取り扱い防護 | 細胞毒性薬の取り扱い規程に従う必要があります |

<!-- review:begin jp-lf-20261225-capecitabine-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Capecitabine のデータには医薬品コードが 9 件あり、うち有効が 9 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠３００ｍｇ「ＪＧ」 | 1 |
| 規格・剤形 | 錠３００ｍｇ「タカタ」 | 1 |
| 規格・剤形 | 錠３００ｍｇ「日医工」 | 1 |
| 規格・剤形 | 錠３００ｍｇ「ＮＫ」 | 1 |
| 規格・剤形 | 錠３００ｍｇ「ヤクルト」 | 1 |
| 規格・剤形 | 錠３００ ３００ｍｇ | 1 |
| 規格・剤形 | 錠３００ｍｇ「サワイ」 | 1 |
| 規格・剤形 | 錠３００ ３００ｍｇ（選） | 1 |
| 規格・剤形 | ほか 1 種類 | 1 |
| 単剤／配合剤 | 単剤 | 9 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 9 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-capecitabine-1 -->

## 安全性に関する考慮事項

- **注意が必要な背景疾患**：肝疾患、胆嚢疾患、血小板減少症、好中球減少症、無顆粒球症、貧血、高ビリルビン血症（ギルバート症候群を含む）、腎機能障害、冠動脈疾患、心停止、心伝導障害、壊死性腸炎、口内炎、感染症、ジヒドロピリミジン脱水素酵素 (DPD) 欠損症が、禁忌または注意が必要な病態として関連付けられています。これは添付文書の記載ではないため、必ず添付文書で確認してください。
- **薬物相互作用**：計 100 件の相互作用が確認されています。主なものは次のとおりです。
  - 中等度：メトロニダゾール、チニダゾール
  - 軽微：水酸化アルミニウム、レボフロキサシン、マガルドラート、炭酸マグネシウム、水酸化マグネシウム、酸化マグネシウム

## 結論と次のステップ

**決定：Hold**

**理由：**
予測された疾患を直接検討した臨床試験も文献もなく、エビデンスはモデル予測のみ (L5) です。スコアは高いものの、GAPPS に特化した根拠はありません。

**進める場合に必要なもの：**
- GAPPS 患者におけるカペシタビンの有効性を検討した前臨床・臨床データの収集
- 作用機序データ（MOA）の補充
- PMDA 添付文書の警告・禁忌の取得と安全性スクリーニング
- APC 変異を伴う遺伝性胃腫瘍に対する、治療上の位置づけの専門家評価

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Xeloda (capecitabine) prescribing information, H2-Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e702d84d-7162-4751-bf37-d724cc7e45a5) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→手術不能又は再発乳癌／結腸・直腸癌／胃癌… | 訂正 | [添付文書（効能又は効果）：ゼローダ錠300（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00049412、2026年2月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00049412)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 9 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 12 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ゼローダ

**販売名（規格別）**：カペシタビン錠300mg、ゼローダ錠300 300mg
<!-- brand-names:end -->

