---
layout: default
title: Moxifloxacin
parent: モデル予測のみ
nav_order: 216
evidence_level: L5
indication_count: 9
monitor_inn: "Moxifloxacin"
predicted_indications: ["polyclonal hyperviscosity syndrome", "hyperamylasemia", "congenital analbuminemia", "blood group incompatibility", "premalignant hematological system disease", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy", "congenital hematological disorder", "hematopoietic and lymphoid system neoplasm"]
last_modified_at: 2026-11-24
description: "Moxifloxacin：予測新適応症は多クローン性高粘稠度症候群 (polyclonal hyperviscosity syndrome)（エビデンスレベル L5）。既存適応症：眼瞼炎、結膜炎（点眼液の承認適応症）"
---

# Moxifloxacin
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

## モキシフロキサシン：眼瞼炎・結膜炎から多クローン性高粘稠度症候群へ
{: .text-alpha }

## 一言要約

モキシフロキサシンはフルオロキノロン系の抗菌薬（核酸合成阻害薬）で、日本では眼瞼炎・結膜炎などに使う点眼薬のほか、経口錠も薬価基準に収載されています。
TxGNN モデルは**多クローン性高粘稠度症候群 (polyclonal hyperviscosity syndrome)** に有効である可能性を予測していますが、この疾患を直接検討した臨床試験・文献はなく、エビデンスはモデル予測のみ（L5）です。

<!-- review:begin jp-lic-20261124b-moxifloxacin-1 -->

> **確認による訂正（2026-11-24）**：元の記載は「日本では眼瞼炎・結膜炎の点眼薬として承認されています。」でした。訂正：医薬品マスター（薬価基準収載品目）と本ページの表には、点眼液（ベガモックス点眼液０．５％など）のほか、経口錠（アベロックス錠４００ｍｇ、620003125、有効）も含まれています。出典：[医薬品マスター（全件ファイル y_ALL20261112.zip）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261124b-moxifloxacin-1 -->

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 眼瞼炎、結膜炎（点眼液の承認適応症） |
| 予測新規適応症 | 多クローン性高粘稠度症候群 (polyclonal hyperviscosity syndrome) |
| TxGNN 予測スコア | 0.9998 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 6 件／全 6 件） |
| 承認番号数 | 6 件（有効 6 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Moxifloxacin の添付文書（Prescribing Information）の「Mechanism of Action」および「Microbiology」の項によると（非公式訳）、「モキシフロキサシン錠はフルオロキノロン系抗菌薬に属する。[…] モキシフロキサシンの殺菌作用は、細菌のDNAの複製、転写、修復及び組換えに必要なトポイソメラーゼII（DNAジャイレース）及びトポイソメラーゼIVの阻害によるものである。」英語原文："Moxifloxacin Tablet is a member of the fluoroquinolone class of antibacterial agents. […] The bactericidal action of moxifloxacin results from inhibition of the topoisomerase II (DNA gyrase) and topoisomerase IV required for bacterial DNA replication, transcription, repair, and recombination."（[DailyMed: Moxifloxacin (moxifloxacin hydrochloride) prescribing information, Kesin Pharma Corportation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5a6d3ff1-e853-a3d8-e063-6394a90a18f5)、版 2026-11-06、参照日 2026-11-19）。既知の情報によると、モキシフロキサシンはフルオロキノロン系抗菌薬で、細菌の DNA ジャイレースとトポイソメラーゼ IV を阻害します。

この作用は細菌感染症に対するものです。多クローン性高粘稠度症候群は、免疫グロブリンの多クローン性増加による血清粘度上昇が本態であり、感染症を治療する薬との機序的な関連は見当たりません。したがって、現時点でこの予測を支持する根拠はありません。

他に上位に挙がった予測（高アミラーゼ血症、先天性無アルブミン血症、血液型不適合、単クローン性ガンマグロブリン血症など）も、同様に機序的な裏付けがありません。

## 臨床試験エビデンス

予測された新規適応症（多クローン性高粘稠度症候群）を対象とした臨床試験の登録は、現在ありません。

## 文献エビデンス

予測された新規適応症（多クローン性高粘稠度症候群）に関する文献は、現在ありません。

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622808501 | モキシフロキサシン点眼液０．５％「ニットー」 | 有効 |
| 622784801 | モキシフロキサシン点眼液０．５％「日点」 | 有効 |
| 622871301 | モキシフロキサシン点眼液０．５％「サンド」 | 有効 |
| 620004368 | ベガモックス点眼液０．５％ | 有効 |
| 620003125 | アベロックス錠４００ｍｇ | 有効 |

上表はデータ上の 6 件のうち 5 件です。

<!-- licenses:end -->

ほかに「ベガモックス点眼液０．５％（選）」（670004368）があります。

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連**（添付文書の記載ではなく、知識グラフ上の関係です）：QT延長症候群、トルサード・ド・ポアンツ、てんかん、肝硬変、低カリウム血症、腱炎、末梢神経障害、偽膜性大腸炎（Clostridium difficile 大腸炎）、重症筋無力症、薬剤性肝障害、心筋虚血、冠動脈疾患など。
- **薬物相互作用**：100 件の相互作用が確認されています。重大（Major）レベルの主なものは、ヒドロコルチゾン、トリアムシノロン、デキサメタゾン、ベタメタゾン（いずれもコルチコステロイド）、ブプロピオン、クロルプロパミドです。中等度（Moderate）にはメトホルミン、ピオグリタゾン、アカルボースなどの糖尿病治療薬、制酸・カルシウム製剤などが含まれます。
- 予測疾患のうち「末梢神経障害を伴う血液疾患」については、フルオロキノロン系に末梢神経障害の警告があるため、薬理学的にむしろ懸念があります。

添付文書上の警告・禁忌の詳細は、本レポート作成時点で未取得です。添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測された適応症を直接検討した臨床試験・文献はなく、機序的な関連も見当たらないため、エビデンスはモデル予測のみ（L5）です。上位の予測疾患に関する試験は、好中球減少患者での感染予防など間接的な文脈にとどまっています。

**進める場合に必要なもの：**
- 添付文書の警告・禁忌の取得（PMDA）
- 作用機序データの補充（DrugBank）
- 多クローン性高粘稠度症候群に対する機序仮説の提示と前臨床での検証
- 予測疾患を直接対象とした臨床試験・文献の確認

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Moxifloxacin (moxifloxacin hydrochloride) prescribing information, Kesin Pharma Corportation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5a6d3ff1-e853-a3d8-e063-6394a90a18f5) |
| 2026-11-24 | 訂正：日本の製剤は点眼薬だけではない（経口錠もある） | 訂正 | [医薬品マスター（全件ファイル y_ALL20261112.zip）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：アベロックス、ベガモックス

**販売名（規格別）**：アベロックス錠400mg、ベガモックス点眼液0.5%、モキシフロキサシン点眼液0.5%
<!-- brand-names:end -->

