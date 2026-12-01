---
layout: default
title: Tofisopam
parent: モデル予測のみ
nav_order: 312
evidence_level: L5
indication_count: 1
monitor_inn: "tofisopam"
predicted_indications: ["insomnia (disease)"]
last_modified_at: 2026-11-24
description: "Tofisopam：予測新適応症は不眠症 (Insomnia)（エビデンスレベル L5）。既存適応症：自律神経症状（更年期障害・卵巣欠落症状、自律神経失調症、頭部・頸部損傷）"
---

# Tofisopam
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

## トフィソパム：不眠症 (insomnia)
{: .text-alpha }

## 一言要約

トフィソパムは、日本で自律神経症状の治療薬として承認されている薬です（薬効分類は催眠鎮静剤・抗不安剤）。
TxGNN モデルは**不眠症 (Insomnia)** に有効である可能性を予測していますが、
現時点で支持する**臨床試験は 0 件、文献も 0 編**で、モデル予測のみの段階です。

<!-- review:begin jp-lic-20261201i-tofisopam-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「トフィソパムは、元々抗不安薬・催眠鎮静薬として使用されていた薬です。」でした。訂正：トフィソパム製剤（グランダキシン錠50 ほか現行収載品目）の添付文書の効能・効果は「下記疾患における心悸亢進、発汗、頭痛・頭重、倦怠感等の自律神経症状：更年期障害・卵巣欠落症状、自律神経失調症、頭部・頸部損傷」で、不安や不眠は効能・効果に含まれていません。「抗不安薬・催眠鎮静薬」は薬効分類（YJ コード 112：催眠鎮静剤、抗不安剤）の名称です（2026-12-01 確認）。出典：[添付文書（効能または効果）：グランダキシン錠50（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00070816）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00070816)；[添付文書（効能または効果）：トフィソパム錠50mg「サワイ」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00065681）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00065681)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201i-tofisopam-1 -->

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 自律神経症状（更年期障害・卵巣欠落症状、自律神経失調症、頭部・頸部損傷）。薬効分類は催眠鎮静剤・抗不安剤 |
| 予測新規適応症 | 不眠症 (Insomnia) |
| TxGNN 予測スコア | 0.9916 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 6 件／全 6 件） |
| 承認番号数 | 6 件（有効 6 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201i-tofisopam-2 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／抗不安薬、催眠鎮静薬」でした。訂正：トフィソパム製剤（グランダキシン錠50 ほか現行収載品目）の添付文書の効能・効果は「下記疾患における心悸亢進、発汗、頭痛・頭重、倦怠感等の自律神経症状：更年期障害・卵巣欠落症状、自律神経失調症、頭部・頸部損傷」で、不安や不眠は効能・効果に含まれていません。「抗不安薬・催眠鎮静薬」は薬効分類（YJ コード 112：催眠鎮静剤、抗不安剤）の名称です（2026-12-01 確認）。出典：[添付文書（効能または効果）：グランダキシン錠50（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00070816）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00070816)；[添付文書（効能または効果）：トフィソパム錠50mg「サワイ」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00065681）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00065681)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201i-tofisopam-2 -->

## この予測が妥当である理由

現在、詳細な作用機序データはありません。既知の情報によると、トフィソパムは 2,3-ベンゾジアゼピン系の化合物で、一般的なベンゾジアゼピン系薬のように GABA-A 受容体のベンゾジアゼピン結合部位に作用する薬とは異なるとされています。

日本では、更年期障害・卵巣欠落症状、自律神経失調症、頭部・頸部損傷における心悸亢進、発汗、頭痛・頭重、倦怠感等の自律神経症状を効能・効果として承認されています。催眠鎮静作用が既に適応として認められていたことから、不眠症にも関連しうると考えられます。ただし、これは適応症の近さに基づく推測です。作用機序の裏付けや臨床的な裏付けは、今回のデータにはありません。

<!-- review:begin jp-lic-20261201j-tofisopam-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では抗不安薬・催眠鎮静薬として承認されていました。」でした。訂正：トフィソパム製剤（グランダキシン錠50 ほか現行収載品目）の添付文書の効能・効果は「下記疾患における心悸亢進、発汗、頭痛・頭重、倦怠感等の自律神経症状：更年期障害・卵巣欠落症状、自律神経失調症、頭部・頸部損傷」で、不安や不眠は効能・効果に含まれていません。「抗不安薬・催眠鎮静薬」は薬効分類（YJ コード 112：催眠鎮静剤、抗不安剤）の名称です（2026-12-01 確認）。また、医薬品マスター（薬価基準収載品目）の 2026-11-12 全件ファイルでは現在も有効な収載品目があるため、過去形を現在形に改めました。件数と状態はクイック概要と日本市販情報の表にあります。出典：[添付文書（効能または効果）：グランダキシン錠50（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00070816）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00070816)；[添付文書（効能または効果）：トフィソパム錠50mg「サワイ」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00065681）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00065681)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201j-tofisopam-1 -->

<!-- review:begin jp-lic-20261201i-tofisopam-3 -->

> **確認による注記（2026-12-01）**：注記：この推論は「催眠鎮静作用が適応として認められている」ことを前提にしていますが、トフィソパム製剤の添付文書の効能・効果は自律神経症状（更年期障害・卵巣欠落症状、自律神経失調症、頭部・頸部損傷）で、催眠・鎮静や不眠は含まれていません（薬効分類が催眠鎮静剤・抗不安剤であるだけです）。予測そのもの（不眠症）とエビデンスレベルは変えていません（2026-12-01 確認）。出典：[添付文書（効能または効果）：グランダキシン錠50（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00070816）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00070816)；[添付文書（効能または効果）：トフィソパム錠50mg「サワイ」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00065681）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00065681)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201i-tofisopam-3 -->

0.9916 という TxGNN スコアは計算モデルによる予測にすぎません。実際の臨床試験や文献による裏付けは得られておらず、評価は慎重に行う必要があります。

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 671170639 | グランダキシン錠５０ ５０ｍｇ（選） | 有効 |
| 611170639 | グランダキシン錠５０ ５０ｍｇ | 有効 |
| 622707500 | トフィソパム５０ｍｇ錠 | 有効 |
| 621361508 | トフィソパム錠５０ｍｇ「トーワ」 | 有効 |
| 621361402 | トフィソパム細粒１０％「ツルハラ」 | 有効 |

上表はデータ上の 6 件のうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lic-20261201s-tofisopam-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「※ 6 件の承認はすべて有効です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-tofisopam-1 -->

## 結論と次のステップ

**決定：Hold**

**理由：**
予測スコアは高いものの、裏付けとなる臨床試験も文献もなく、エビデンスはモデル予測のみ (L5) です。

<!-- review:begin jp-lic-20261106-tofisopam-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「予測スコアは高いものの、裏付けとなる臨床試験も文献もなく、エビデンスはモデル予測のみ (L5) です。さらに、日本ではすべての承認が失効しており、現在は市販されていません。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-tofisopam-1 -->

**進める場合に必要なもの：**
- 添付文書の警告・禁忌情報の取得（現状は安全性評価に進めない）
- 作用機序（MOA）データの補充
- 不眠症に関する臨床試験・文献の検索と評価
- 市販が終了している経緯の確認と、再導入する場合の剤形・投与経路の検討

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「さらに、日本ではすべての承認が失効しており、現在は市販されていません」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-12-01 | 「※ 6 件の承認はすべて有効です。」→（削除） | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 「抗不安薬・催眠鎮静薬として承認」→自律神経症状を効能・効果として承認（過去形も現在形に） | 訂正（2026-12-01 改訂、旧版は記録に保存） | [添付文書（効能または効果）：グランダキシン錠50（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00070816）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00070816)；[添付文書（効能または効果）：トフィソパム錠50mg「サワイ」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00065681）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00065681)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 「元々抗不安薬・催眠鎮静薬として使用」→自律神経症状の治療薬（薬効分類は催眠鎮静剤・抗不安剤） | 訂正 | [添付文書（効能または効果）：グランダキシン錠50（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00070816）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00070816)；[添付文書（効能または効果）：トフィソパム錠50mg「サワイ」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00065681）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00065681)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：抗不安薬、催眠鎮静薬→自律神経症状（薬効分類は催眠鎮静剤・抗不安剤） | 訂正 | [添付文書（効能または効果）：グランダキシン錠50（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00070816）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00070816)；[添付文書（効能または効果）：トフィソパム錠50mg「サワイ」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00065681）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00065681)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 「催眠鎮静作用が既に適応として認められていた」という前提に注記 | 注記を追加 | [添付文書（効能または効果）：グランダキシン錠50（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00070816）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00070816)；[添付文書（効能または効果）：トフィソパム錠50mg「サワイ」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00065681）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00065681)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：抗不安薬、催眠鎮静薬→自律神経症状 | 訂正 | [添付文書（効能または効果）：グランダキシン錠50（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00070816）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00070816)；[添付文書（効能または効果）：トフィソパム錠50mg「サワイ」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00065681）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00065681)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：グランダキシン

**販売名（規格別）**：グランダキシン錠50 50mg、トフィソパム50mg錠、トフィソパム細粒10%、トフィソパム錠50mg
<!-- brand-names:end -->

