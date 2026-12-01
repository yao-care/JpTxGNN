---
layout: default
title: Vildagliptin
parent: モデル予測のみ
nav_order: 337
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Vildagliptin：予測新適応症は限局性硬直肢症候群 (Focal Stiff Limb Syndrome)（エビデンスレベル L5）。既存適応症：2型糖尿病（DPP-4 阻害薬）"
monitor_inn: "Vildagliptin"
predicted_indications: ["focal stiff limb syndrome", "classic stiff person syndrome", "thiamine-responsive dysfunction syndrome", "opsismodysplasia", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy", "idiopathic localized lipodystrophy", "pancreatic agenesis"]
---

# Vildagliptin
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

## ビルダグリプチン：2型糖尿病から限局性硬直肢症候群へ
{: .text-alpha }

## 一言要約

ビルダグリプチンは DPP-4 阻害薬で、元々は2型糖尿病の治療に使用されていました。
TxGNN モデルは**限局性硬直肢症候群 (Focal Stiff Limb Syndrome)** に有効である可能性を予測していますが、現時点で関連する**臨床試験は 0 件、文献も 0 編**です。
予測はモデル上のスコアにとどまり、裏付けとなる実際の研究はありません。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 2型糖尿病（DPP-4 阻害薬） |
| 予測新規適応症 | 限局性硬直肢症候群 (Focal Stiff Limb Syndrome) |
| TxGNN 予測スコア | 0.9988 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 19 件／全 19 件） |
| 承認番号数 | 19 件（有効 19 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

ChEMBL（EMBL-EBI）に登録されている Vildagliptin の作用機序（非公式訳）：「ジペプチジルペプチダーゼIV阻害薬」。英語原文："Dipeptidyl peptidase IV inhibitor"（[ChEMBL CHEMBL142703 (vildagliptin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL142703)、CC BY-SA 3.0、参照日 2026-11-19）。既知の情報によると、ビルダグリプチンは DPP-4 阻害薬に分類され、2型糖尿病での有効性が確立されています。DPP-4 を阻害して活性型 GLP-1/GIP を高め、グルカゴン分泌を抑えることで血糖を下げると考えられます。

一方、限局性硬直肢症候群は、GABA 作動性・グリシン作動性の神経伝達の異常と、それに伴う自己免疫性の過興奮が関わる神経疾患です。この病態と DPP-4 阻害・インクレチン経路との間に、確立した機序的なつながりは見当たりません。

そのため、この予測は機序面でも臨床面でも裏付けがなく、**モデル由来の仮説の域を出ていません**。スコアが高いことは、臨床的な妥当性を意味しません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

## 日本市販情報

件数と状態はクイック概要と下表のとおりです。主な単剤承認は以下のとおりです。

<!-- review:begin jp-lic-20261201s-vildagliptin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では19件の承認のうち19件が有効です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-vildagliptin-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 621980701 | エクア錠５０ｍｇ | 有効 |
| 622976301 | ビルダグリプチン錠５０ｍｇ「ＴＣＫ」 | 有効 |
| 622978701 | ビルダグリプチン錠５０ｍｇ「ニプロ」 | 有効 |
| 622973901 | ビルダグリプチン錠５０ｍｇ「サワイ」 | 有効 |
| 622973001 | ビルダグリプチン錠５０ｍｇ「トーワ」 | 有効 |

上表はデータ上の 19 件のうち 5 件です。

<!-- licenses:end -->

## 安全性に関する考慮事項

安全性情報については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 予測は TxGNN のスコアのみに基づき、臨床試験も文献もありません（L5）。
- 作用機序の面でも、この神経疾患との関連は確認できません。

<!-- review:begin jp-lic-20261106-vildagliptin-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「作用機序の面でも、この神経疾患との関連は確認できません。／日本では現在有効な承認がなく、新規適応症を進める基盤も弱い状態です。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-vildagliptin-1 -->

**進める場合に必要なもの：**
- 疾患病態と DPP-4/インクレチン経路を結ぶ機序的根拠の提示（前臨床研究など）
- 詳細な作用機序データの補充
- 添付文書に基づく警告・禁忌の確認と安全性評価
- 日本での販売状況の確認

<!-- review:begin jp-lic-20261106-vildagliptin-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「日本での販売状況（承認整理の経緯）の確認」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-vildagliptin-2 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本では現在有効な承認がなく、新規適応症を進める基盤も弱い状態です」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「承認整理の経緯」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を ChEMBL データベースの抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え（2026-11-20 改訂、旧版は記録に保存） | [ChEMBL CHEMBL142703 (vildagliptin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL142703) |
| 2026-12-01 | 「日本では19件の承認のうち19件が有効です。」→件数と状態はクイック概要と下表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：エクア

**販売名（規格別）**：エクア錠50mg、ビルダグリプチン錠50mg

**配合剤（この成分を含む）**：エクメット配合錠HD、エクメット配合錠LD、メホビル配合錠HD、メホビル配合錠LD
<!-- brand-names:end -->

