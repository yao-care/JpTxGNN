---
layout: default
title: Bromperidol
parent: モデル予測のみ
nav_order: 52
evidence_level: L5
indication_count: 1
monitor_inn: "bromperidol"
predicted_indications: ["insomnia (disease)"]
last_modified_at: 2026-12-01
description: "Bromperidol：予測新適応症は不眠症 (Insomnia)（エビデンスレベル L5）。既存適応症：統合失調症"
---

# Bromperidol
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

## ブロムペリドール：統合失調症から不眠症へ
{: .text-alpha }

## 一言要約

ブロムペリドールはブチロフェノン系のドパミン D2 受容体拮抗薬で、元々統合失調症の治療に使用されていました。
TxGNN モデルは**不眠症 (Insomnia)** に有効である可能性を予測していますが、現時点で裏付けとなる**臨床試験は 0 件、文献も 0 編**で、モデル予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 統合失調症 |
| 予測新規適応症 | 不眠症 (Insomnia) |
| TxGNN 予測スコア | 0.9985 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 10 件／全 10 件） |
| 承認番号数 | 10 件（有効 10 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201o-bromperidol-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／統合失調症治療薬、ドパミン D2 受容体拮抗薬」でした。訂正：添付文書（ブロムペリドール錠1mg「サワイ」）の効能・効果は「統合失調症」です。「統合失調症治療薬、ドパミン D2 受容体拮抗薬」は効能・効果ではなく薬効分類の名称（KEGG の薬効分類）です（2026-12-01 確認）。出典：[添付文書（効能または効果）：ブロムペリドール錠1mg「サワイ」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00061638）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00061638)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-bromperidol-1 -->

## この予測が妥当である理由

ChEMBL（EMBL-EBI）に登録されている Bromperidol の作用機序（非公式訳）：「ドパミンD2受容体拮抗薬」。英語原文："Dopamine D2 receptor antagonist"（[ChEMBL CHEMBL28218 (bromperidol): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL28218)、CC BY-SA 3.0、参照日 2026-11-19）。既知の情報によると、ブロムペリドールはブチロフェノン系の抗精神病薬で、ドパミン D2 受容体を遮断することで統合失調症に用いられてきました。

鎮静作用を持つ抗精神病薬は、D2 遮断に加え、抗ヒスタミン作用やα アドレナリン遮断作用といった D2 以外の作用を介して、間接的に睡眠を改善する可能性があります。ただし、これはあくまで推測であり、ブロムペリドール自体でこれらの作用が確認されているわけではありません。

TxGNN のスコアは高い（0.9985）ものの、計算上の予測にすぎず、現時点では臨床試験も文献も裏付けとなっていません。

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 621220501 | ブロムペリドール錠１ｍｇ「アメル」 | 有効 |
| 620153201 | ブロムペリドール錠６ｍｇ「サワイ」 | 有効 |
| 622100102 | ブロムペリドール錠１ｍｇ「サワイ」 | 有効 |
| 620151501 | ブロムペリドール細粒１％「サワイ」 | 有効 |
| 620152401 | ブロムペリドール錠３ｍｇ「サワイ」 | 有効 |

上表はデータ上の 10 件のうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lic-20261106-bromperidol-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「上記は主要な 5 件で、このほかに 4 件の承認があります。9 件すべてが失効済みです。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-bromperidol-1 -->

## 安全性に関する考慮事項

安全性情報については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
不眠症に対する予測は TxGNN のモデルスコアのみに基づいており、臨床試験・文献の裏付けがありません（L5）。

<!-- review:begin jp-lic-20261106-bromperidol-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「不眠症に対する予測は TxGNN のモデルスコアのみに基づいており、臨床試験・文献の裏付けがありません（L5）。さらに、日本では現在販売中の製剤がなく、安全性情報（警告・禁忌）も確認できていないため、先に進める段階にはありません。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-bromperidol-2 -->

**進める場合に必要なもの：**
- PMDA の添付文書から警告・禁忌情報を取得し、安全性スクリーニングを実施する
- DrugBank などから詳細な作用機序（MOA）データを取得し、睡眠に関わる受容体親和性（ヒスタミン H1、α1 アドレナリンなど）を検証する
- 不眠症に関する臨床試験・文献を再調査し、前臨床または観察研究レベルのエビデンスを確認する
- 供給体制や他の D2 拮抗薬との比較を検討する

<!-- review:begin jp-lic-20261106-bromperidol-3 -->

> **確認による訂正（2026-11-06）**：元の記載は「販売中の製剤がない現状を踏まえ、供給体制や他の D2 拮抗薬との比較を検討する」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-bromperidol-3 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「9 件すべてが失効済みです」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「さらに、日本では現在販売中の製剤がなく、安全性情報（警告・禁忌）も確認できていないため、先に進める段階にはありません」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「販売中の製剤がない現状を踏まえ」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を ChEMBL データベースの抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え（2026-11-20 改訂、旧版は記録に保存） | [ChEMBL CHEMBL28218 (bromperidol): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL28218) |
| 2026-12-01 | クイック概要「既存適応症」：統合失調症治療薬、ドパミン D2 受容体拮抗薬→統合失調症 | 訂正 | [添付文書（効能または効果）：ブロムペリドール錠1mg「サワイ」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00061638）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00061638)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：統合失調症治療薬、ドパミン D2 受容体拮抗薬→統合失調症 | 訂正 | [添付文書（効能または効果）：ブロムペリドール錠1mg「サワイ」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00061638）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00061638)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**販売名（規格別）**：ブロムペリドール1mg錠、ブロムペリドール細粒1%、ブロムペリドール錠1mg、ブロムペリドール錠3mg、ブロムペリドール錠6mg
<!-- brand-names:end -->

