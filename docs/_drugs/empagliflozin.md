---
layout: default
title: Empagliflozin
parent: モデル予測のみ
nav_order: 108
evidence_level: L5
indication_count: 3
monitor_inn: "Empagliflozin"
predicted_indications: ["focal stiff limb syndrome", "classic stiff person syndrome", "opsismodysplasia"]
last_modified_at: 2026-11-24
description: "Empagliflozin：予測新適応症はfocal stiff limb syndrome（局所性スティフ・リム症候群）（エビデンスレベル L5）。既存適応症：2 型糖尿病"
---

# Empagliflozin
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **3** 件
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

## エンパグリフロジン：2型糖尿病から focal stiff limb syndrome へ
{: .text-alpha }

## 一言要約

エンパグリフロジンは SGLT2 阻害薬で、元々 2 型糖尿病の治療に使用されていました。
TxGNN モデルは **focal stiff limb syndrome（局所性スティフ・リム症候群）** に有効である可能性を予測していますが、関連する臨床試験も文献も見つかっておらず、**モデル予測のみ**の段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 2 型糖尿病 |
| 予測新規適応症 | focal stiff limb syndrome（局所性スティフ・リム症候群） |
| TxGNN 予測スコア | 0.9906 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 2 件／全 2 件） |
| 承認番号数 | 2 件（有効 2 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

エンパグリフロジンは SGLT2 阻害薬で、腎臓でのグルコース再吸収を抑えて血糖を下げます。米国 FDA が承認した Empagliflozin の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「エンパグリフロジンは、糸球体ろ液から循環血中へのグルコース再吸収を担う主要なトランスポーターであるSGLT2の阻害薬である。SGLT2を阻害することにより、エンパグリフロジンはろ過されたグルコースの腎再吸収を減少させるとともにグルコースの腎閾値を低下させ、それにより尿中グルコース排泄を増加させる。」英語原文："Empagliflozin is an inhibitor of SGLT2, the predominant transporter responsible for reabsorption of glucose from the glomerular filtrate back into the circulation. By inhibiting SGLT2, empagliflozin reduces renal reabsorption of filtered glucose and lowers the renal threshold for glucose, and thereby increases urinary glucose excretion."（[DailyMed: Jardiance (empagliflozin) prescribing information, Boehringer Ingelheim Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=faf3dd6a-9cd0-39c2-0d2e-232cb3f67565)、版 2026-11-10、参照日 2026-11-19）。

focal stiff limb syndrome は、スティフパーソン症候群の仲間に属する自己免疫関連の疾患です。糖尿病や SGLT2 阻害との間に、確立した機序上のつながりは見当たりません。既存適応症との類似性の評価も未実施です。この予測は TxGNN のスコアのみに基づいており、妥当性を裏付ける根拠は現時点でありません。

同じスコア帯で、次の疾患も予測されています。

| 順位 | 予測疾患 | TxGNN スコア | エビデンスレベル |
|------|---------|-------------|----------------|
| 2 | classic stiff person syndrome（古典的スティフパーソン症候群） | 0.9906 | L5 |
| 3 | opsismodysplasia（オプシスモ異形成症） | 0.9903 | L5 |

いずれも機序的な裏付けはなく、臨床試験・文献もありません。

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622401301 | ジャディアンス錠２５ｍｇ | 有効 |
| 622401201 | ジャディアンス錠１０ｍｇ | 有効 |

<!-- licenses:end -->

## 安全性に関する考慮事項

- **薬物相互作用**：相互作用は 100 件が検出されました。主なものは次のとおりです。
  - 中等度：フェニレフリン、アセブトロール、アセタゾラミド、ホルモテロール、プソイドエフェドリン、ニフェジピン、エピネフリン、エチニルエストラジオール、ヒドロコルチゾン、サルブタモール、エタノール、フロセミドなど
  - 軽度：ヒドロコルチゾン（外用）、アルクロメタゾン（外用）

薬物相互作用以外の警告・禁忌については、添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 根拠は TxGNN の予測スコアのみで、臨床試験も文献もなく、機序的な関連も確認できません。
- 安全性に関する添付文書情報も確認できていません。

<!-- review:begin jp-lic-20261031-empagliflozin-1 -->

> **確認による訂正（2026-10-31）**：元の記載は「日本での承認は取消済みのみで、安全性に関する添付文書情報も確認できていません。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-10-31）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261031-empagliflozin-1 -->

**進める場合に必要なもの：**
- 作用機序（MOA）データの取得
- PMDA 添付文書の警告・禁忌情報の取得と確認
- スティフパーソン症候群スペクトラムと SGLT2 阻害との機序的関連を示す前臨床・文献的根拠の調査
- 投与経路や用量の適合性の評価

<!-- review:begin jp-lic-20261106-empagliflozin-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「投与経路や用量の適合性の評価／日本での承認状況（取消の経緯と現行の流通状況）の確認」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-empagliflozin-2 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-10-31 | 削除：「日本での承認は取消済みのみで」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「日本での承認状況（取消の経緯と現行の流通状況）の確認」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Jardiance (empagliflozin) prescribing information, Boehringer Ingelheim Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=faf3dd6a-9cd0-39c2-0d2e-232cb3f67565) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ジャディアンス

**販売名（規格別）**：ジャディアンス錠10mg、ジャディアンス錠25mg
<!-- brand-names:end -->

