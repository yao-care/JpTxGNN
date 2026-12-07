---
layout: default
title: Teneligliptin
parent: モデル予測のみ
nav_order: 300
evidence_level: L5
indication_count: 8
monitor_inn: "Teneligliptin"
predicted_indications: ["opsismodysplasia", "thiamine-responsive dysfunction syndrome", "classic stiff person syndrome", "focal stiff limb syndrome", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy", "idiopathic localized lipodystrophy"]
last_modified_at: 2026-12-08
description: "Teneligliptin：予測新適応症はOpsismodysplasia（オプシスモ異形成症）（エビデンスレベル L5）。既存適応症：2 型糖尿病"
---

# Teneligliptin
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **8** 件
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

## テネリグリプチン：2型糖尿病から骨異形成症 (Opsismodysplasia) へ
{: .text-alpha }

## 一言要約

テネリグリプチンは DPP-4 阻害薬で、元々 2 型糖尿病の治療に使用されていました。
TxGNN モデルは **Opsismodysplasia（オプシスモ異形成症）** に有効である可能性を予測していますが、
現時点で関連する臨床試験や文献はなく、**モデル予測のみ**の段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 2 型糖尿病 |
| 予測新規適応症 | Opsismodysplasia（オプシスモ異形成症） |
| TxGNN 予測スコア | 0.9945 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 6 件／全 6 件） |
| 承認番号数 | 6 件（有効 6 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

ChEMBL（EMBL-EBI）に登録されている Teneligliptin の作用機序（非公式訳）：「ジペプチジルペプチダーゼIV阻害薬」。英語原文："Dipeptidyl peptidase IV inhibitor"（[ChEMBL CHEMBL2147777 (teneligliptin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2147777)、CC BY-SA 3.0、参照日 2026-11-19）。既知の情報によると、テネリグリプチンは DPP-4 阻害薬で、インクレチンシグナルを増強することで 2 型糖尿病の血糖コントロールを改善します。DPP-4 のほか、DPP8 や DPP9 にも作用することが示されています。

一方、Opsismodysplasia は INPPL1 (SHIP2) 変異による骨格異形成症です。DPP-4 阻害とこの経路との間に、確立した関連は見当たりません。この予測は TxGNN モデルの出力のみに基づいており、機序的な裏付けは現時点で弱いと考えられます。

なお、同時に予測された他の候補（thiamine-responsive dysfunction syndrome、classic stiff person syndrome、focal stiff limb syndrome、各種限局性リポジストロフィー）も、いずれも L5 で臨床試験・文献はありません。stiff person 症候群は糖尿病との合併が多く、これが予測に影響した可能性がありますが、DPP-4 阻害の治療的役割は示されていません。

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622182601 | テネリア錠２０ｍｇ | 有効 |
| 622861201 | テネリアＯＤ錠２０ｍｇ | 有効 |
| 622660601 | テネリア錠４０ｍｇ | 有効 |
| 622861301 | テネリアＯＤ錠４０ｍｇ | 有効 |

上表はデータ上の 6 件のうち 4 件です。

<!-- licenses:end -->

<!-- review:begin jp-lic-20261201s-teneligliptin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「4 件すべてが有効な承認です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-teneligliptin-1 -->

## 安全性に関する考慮事項

- **薬理学的ターゲット**：DPP-4、DPP-8、DPP-9 に作用します。

その他の安全性情報については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測新規適応症にはモデル予測以外の根拠（臨床試験、文献、機序的関連）がなく、エビデンスレベルは L5 です。

<!-- review:begin jp-lic-20261106-teneligliptin-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「予測新規適応症にはモデル予測以外の根拠（臨床試験、文献、機序的関連）がなく、エビデンスレベルは L5 です。また、日本での承認は全て取消済みで、現在市販されていません。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-teneligliptin-1 -->

**進める場合に必要なもの：**
- DPP-4 阻害と INPPL1/SHIP2 経路との機序的関連を検討する前臨床データ
- 詳細な作用機序データ（MOA）の補充
- PMDA 添付文書の警告・禁忌情報の取得と安全性評価
- 他の上位候補（stiff person 症候群など）を含めた優先順位の再検討

<!-- review:begin jp-lic-20261106-teneligliptin-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「取消済み承認の経緯の確認（再申請や他国での承認状況を含む）／他の上位候補（stiff person 症候群など）を含めた優先順位の再検討」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-teneligliptin-2 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「また、日本での承認は全て取消済みで、現在市販されていません」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「取消済み承認の経緯の確認（再申請や他国での承認状況を含む」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を ChEMBL データベースの抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え（2026-11-20 改訂、旧版は記録に保存） | [ChEMBL CHEMBL2147777 (teneligliptin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2147777) |
| 2026-12-01 | 「4 件すべてが有効な承認です。」→（削除） | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：テネリア

**販売名（規格別）**：テネリアOD錠20mg、テネリアOD錠40mg、テネリア錠20mg、テネリア錠40mg
<!-- brand-names:end -->

