---
layout: default
title: Ipragliflozin
parent: モデル予測のみ
nav_order: 164
evidence_level: L5
indication_count: 7
monitor_inn: "Ipragliflozin"
predicted_indications: ["opsismodysplasia", "thiamine-responsive dysfunction syndrome", "focal stiff limb syndrome", "classic stiff person syndrome", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy"]
last_modified_at: 2026-11-24
description: "Ipragliflozin：予測新適応症はオプシスモ異形成症 (Opsismodysplasia)（エビデンスレベル L5）。既存適応症：2 型糖尿病"
---

# Ipragliflozin
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **7** 件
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

## イプラグリフロジン：2型糖尿病から オプシスモ異形成症 へ
{: .text-alpha }

## 一言要約

イプラグリフロジンは SGLT2 阻害薬で、元々 2 型糖尿病の治療に使用されていました。
TxGNN モデルは**オプシスモ異形成症 (Opsismodysplasia)** に有効である可能性を予測していますが、
現時点で裏付けとなる**臨床試験は 0 件、文献も 0 編**で、モデル予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 2 型糖尿病 |
| 予測新規適応症 | オプシスモ異形成症 (Opsismodysplasia) |
| TxGNN 予測スコア | 0.9939 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 2 件／全 2 件） |
| 承認番号数 | 2 件（有効 2 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

ChEMBL（EMBL-EBI）に登録されている Ipragliflozin の作用機序（非公式訳）：「ナトリウム/グルコース共輸送体2阻害剤」。英語原文："Sodium/glucose cotransporter 2 inhibitor"（[ChEMBL CHEMBL2018096 (ipragliflozin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2018096)、CC BY-SA 3.0、参照日 2026-11-19）。既知の情報によると、イプラグリフロジンは SGLT2 阻害薬で、腎臓でのグルコース再吸収を抑えて血糖を下げます。日本、韓国、タイで 2 型糖尿病の治療薬として承認されています。薬理学データ上の標的は SGLT2 (SLC5A2) と SGLT1 (SLC5A1) です。

オプシスモ異形成症は INPPL1 遺伝子に関連する骨格異形成症です。SGLT2 阻害による糖排泄の仕組みと、この疾患の経路との間に、明確な機序的つながりは確認できていません。

そのため、この予測は TxGNN のネットワーク解析によるシグナルにとどまります。臨床的な裏付けはなく、仮説生成の段階として扱うのが適切です。

なお、他の上位予測（チアミン反応性機能不全症候群、限局性スティッフリム症候群、古典的スティッフパーソン症候群、薬剤性限局性リポジストロフィー、遠心性リポジストロフィー、圧迫性限局性脂肪萎縮）も、すべてエビデンスレベル L5 で Hold です。

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622306701 | スーグラ錠５０ｍｇ | 有効 |
| 622306601 | スーグラ錠２５ｍｇ | 有効 |

<!-- licenses:end -->

## 安全性に関する考慮事項

- **薬物相互作用**：今回の照会では、薬理学データ上の標的として SGLT1 と SGLT2 が挙がっています。個別の併用禁忌薬や相互作用レベルのデータはありません。

警告や禁忌の詳細については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 予測スコアは高い（0.9939）ものの、臨床試験も文献もなく、機序的な関連も見えません。
- 日本での件数と状態はクイック概要と日本市販情報の表にあります。安全性の確認に必要な添付文書情報も不足しています。

<!-- review:begin jp-lic-20261201s-ipragliflozin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では販売されており、有効な販売承認は2件中2件です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-ipragliflozin-1 -->

**進める場合に必要なもの：**
- PMDA 添付文書の警告・禁忌情報の取得（現状は安全性評価を進められない状態）
- 詳細な作用機序データ（MOA）の補完
- INPPL1 関連経路と SGLT2 阻害との関連を検証する前臨床研究
- 日本での販売状況の確認
- 他の予測疾患も含めた、機序的に妥当性の高い候補の再選定

<!-- review:begin jp-lic-20261106-ipragliflozin-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「日本での販売状況（取消の経緯）の確認」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-ipragliflozin-1 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「取消の経緯」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を ChEMBL データベースの抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え（2026-11-20 改訂、旧版は記録に保存） | [ChEMBL CHEMBL2018096 (ipragliflozin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2018096) |
| 2026-12-01 | 「- 日本では販売されており、有効な販売承認は2件中2件です。」→- 日本での件数と状態はクイック概要と日本市販情報の表にあります。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：スーグラ

**販売名（規格別）**：スーグラ錠25mg、スーグラ錠50mg
<!-- brand-names:end -->

