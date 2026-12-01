---
layout: default
title: Rosuvastatin
parent: モデル予測のみ
nav_order: 272
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-01
monitor_inn: "Rosuvastatin"
predicted_indications: ["cholesterol-ester transfer protein deficiency", "brain stem infarction", "HIV infectious disease", "hypoalphalipoproteinemia", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "ABri amyloidosis"]
description: "Rosuvastatin：予測新適応症はコレステロールエステル転送蛋白欠損症 (cholesterol-ester transfer protein deficiency)（エビデンスレベル L5）。薬価基準の品目：22 件以上"
---

# Rosuvastatin
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **6** 件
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

## Rosuvastatin: コレステロールエステル転送蛋白欠損症 (cholesterol-ester transfer protein deficiency)
{: .text-alpha }

## 一言要約

ロスバスタチンは HMG-CoA 還元酵素阻害薬（スタチン）で、元々は高コレステロール血症と家族性高コレステロール血症の治療に使用されていました。
TxGNN モデルは**コレステロールエステル転送蛋白欠損症 (cholesterol-ester transfer protein deficiency)** に有効である可能性を予測しています。ただし、この疾患に直接関連する臨床試験と文献は **0 件**で、モデル予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 高コレステロール血症／家族性高コレステロール血症 |
| 予測新規適応症 | コレステロールエステル転送蛋白欠損症 (cholesterol-ester transfer protein deficiency) |
| TxGNN 予測スコア | 0.9954 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 20 件以上） |
| 承認番号数 | 22 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-rosuvastatin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（ロスバスタチン錠2.5mg「YD」）の効能又は効果は「高コレステロール血症／家族性高コレステロール血症」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ロスバスタチン錠2.5mg「YD」 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00067092、2026年4月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00067092)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-rosuvastatin-1 -->

## この予測が妥当である理由

米国 FDA が承認した Rosuvastatin の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「CRESTORは、3-ヒドロキシ-3-メチルグルタリル補酵素Aをコレステロールの前駆体であるメバロン酸に変換する律速酵素であるHMG-CoA還元酵素の阻害薬である。」英語原文："CRESTOR is an inhibitor of HMG‑CoA reductase, the rate-limiting enzyme that converts 3‑hydroxy‑3‑methylglutaryl coenzyme A to mevalonate, a precursor of cholesterol."（[DailyMed: Crestor (rosuvastatin) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=325a5d0e-9a72-4015-9fcd-1655fb504cee)、版 2026-09-23、参照日 2026-11-19）。既知の情報によると、ロスバスタチンは肝臓の HMG-CoA 還元酵素を阻害してコレステロール合成を抑え、LDL 受容体を介した LDL-C のクリアランスを高めるスタチンです。高コレステロール血症と家族性高コレステロール血症での有効性は確立しています。

一方、CETP 欠損症は主に **HDL-C が著しく高くなる**疾患です。ロスバスタチンの主な作用は LDL-C 低下であり、この疾患の中心的な病態を直接標的にするわけではありません。どちらも脂質代謝の異常という点では共通しますが、機序面のつながりは弱く、この予測は TxGNN モデルの出力だけに依存しています。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

## 日本市販情報

件数と状態はクイック概要と下表のとおりです。

<!-- review:begin jp-lic-20261201s-rosuvastatin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「収載されている承認 20 件はいずれも有効で、日本で販売されています。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-rosuvastatin-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622582502 | ロスバスタチン錠２．５ｍｇ「ＫＭＰ」 | 有効 |
| 622640901 | ロスバスタチン錠５ｍｇ「ツルハラ」 | 有効 |
| 622660101 | ロスバスタチン錠５ｍｇ「フェルゼン」 | 薬価削除（2026-09-30、後継コード 622692600） |
| 622595301 | ロスバスタチン錠２．５ｍｇ「日新」 | 有効 |
| 622598401 | ロスバスタチン錠５ｍｇ「日医工」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

## 安全性に関する考慮事項

- **薬物相互作用**：相互作用データが合計 100 件あります。
  - 重大（Major）：フェノフィブラート、アタザナビル
  - 中等度（Moderate）：アトルバスタチン、エゼチミブ、ベムペド酸、アミオダロン、パクリタキセル、エタノールなど
- **知識グラフ上の禁忌関連疾患**（添付文書の記載ではありません）：肝疾患、胆嚢疾患、甲状腺機能低下症、ミオパチー、横紋筋融解症、蛋白尿など。

警告・禁忌の正式な内容は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- CETP 欠損症に対しては、臨床試験も文献もなく、モデル予測だけが根拠です。
- CETP 欠損症の中心病態は高 HDL-C で、ロスバスタチンの LDL-C 低下作用とは機序上の整合性が弱いです。

**進める場合に必要なもの：**
- 添付文書の警告・禁忌情報の確認
- 詳細な作用機序データの整理と、CETP 欠損症との機序的関連の検証
- 前臨床または観察研究レベルのエビデンスの収集
- 日本での現在の販売状況の再確認（件数と状態はクイック概要と日本市販情報の表を参照）

<!-- review:begin jp-lic-20261201s-rosuvastatin-2 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本での現在の販売状況の再確認（収載された承認 20 件は有効）」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-rosuvastatin-2 -->

**参考：**同じ予測リストでは、HIV 感染症が L2 のエビデンスで、Proceed with Guardrails と判定されています。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Crestor (rosuvastatin) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=325a5d0e-9a72-4015-9fcd-1655fb504cee) |
| 2026-12-01 | 「収載されている承認 20 件はいずれも有効で、日本で販売されています。」→件数と状態はクイック概要と下表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 「- 日本での現在の販売状況の再確認（収載された承認 20 件は有効）」→- 日本での現在の販売状況の再確認（件数と状態はクイック概要と日本市販情報の表を参照） | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→高コレステロール血症／家族性高コレステロール血症… | 訂正 | [添付文書（効能又は効果）：ロスバスタチン錠2.5mg「YD」 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00067092、2026年4月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00067092)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：クレストール

**販売名（規格別）**：クレストールOD錠2.5mg、クレストールOD錠5mg、クレストール錠2.5mg、クレストール錠5mg、ロスバスタチンOD錠10mg、ロスバスタチンOD錠2.5mg、ロスバスタチンOD錠5mg、ロスバスタチンカルシウム2.5mg口腔内崩壊錠、ロスバスタチンカルシウム2.5mg錠、ロスバスタチンカルシウム5mg口腔内崩壊錠、ロスバスタチンカルシウム5mg錠、ロスバスタチン錠10mg、ロスバスタチン錠2.5mg、ロスバスタチン錠5mg

**配合剤（この成分を含む）**：エゼロス配合錠HD、エゼロス配合錠LD、ロスーゼット配合錠HD、ロスーゼット配合錠LD
<!-- brand-names:end -->

