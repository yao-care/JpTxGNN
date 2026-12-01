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

