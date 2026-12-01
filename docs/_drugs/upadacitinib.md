---
layout: default
title: Upadacitinib
parent: モデル予測のみ
nav_order: 328
evidence_level: L5
indication_count: 2
monitor_inn: "Upadacitinib"
predicted_indications: ["colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachydactyly-syndactyly syndrome"]
last_modified_at: 2026-11-24
description: "Upadacitinib：予測新適応症はcolobomatous microphthalmia-rhizomelic dysplasia syndrome（エビデンスレベル L5）。既存適応症：関節リウマチ"
---

# Upadacitinib
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **2** 件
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

## ウパダシチニブ：関節リウマチからコロボーマ性小眼球症-根幹肢異形成症候群へ
{: .text-alpha }

## 一言要約

ウパダシチニブ (Upadacitinib) は選択的 JAK1 阻害薬で、元々関節リウマチの治療に使用されていました。
TxGNN モデルは **colobomatous microphthalmia-rhizomelic dysplasia syndrome（眼コロボーマ性小眼球症・根幹部肢異形成症候群）** に有効である可能性を予測していますが、現時点で関連する臨床試験・文献は **0 件** で、予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 関節リウマチ |
| 予測新規適応症 | colobomatous microphthalmia-rhizomelic dysplasia syndrome |
| TxGNN 予測スコア | 0.9961 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 5 件／全 5 件） |
| 承認番号数 | 5 件（有効 5 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Upadacitinib の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「ウパダシチニブはヤヌスキナーゼ(JAK)阻害剤である。JAKは細胞内酵素であり、細胞膜上のサイトカイン又は増殖因子と受容体との相互作用から生じるシグナルを伝達し、造血及び免疫細胞機能の細胞内過程に影響を及ぼす。」英語原文："Upadacitinib is a Janus kinase (JAK) inhibitor. JAKs are intracellular enzymes which transmit signals arising from cytokine or growth factor-receptor interactions on the cellular membrane to influence cellular processes of hematopoiesis and immune cell function."（[DailyMed: Rinvoq (upadacitinib) prescribing information, AbbVie Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2966aec7-2ef0-923c-d8ff-fe1a957bf095)、版 2026-06-30、参照日 2026-11-19）。既知の情報によると、ウパダシチニブは選択的 JAK1 阻害薬であり、関節リウマチでの有効性が知られています。

一方で、予測された新規適応症は、眼のコロボーマ、小眼球症、根幹部の骨格異形成を特徴とするまれな発生異常症候群です。今回まとめたデータの範囲では、JAK-STAT シグナルとこの疾患を結ぶ妥当な機序的関連は確認できません。高い予測スコアはモデル計算による予測にすぎず、機序的な裏付けは現時点で不十分です。

参考として、第 2 位の予測は **brachydactyly-syndactyly syndrome（短指症・合指症症候群）**（スコア 0.9958）です。こちらも先天性の肢奇形症候群で、JAK 阻害との関連を支持するデータはなく、臨床試験・文献もありません（エビデンスレベル L5、推奨は Hold）。

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622793801 | リンヴォック錠７．５ｍｇ | 有効 |
| 622920101 | リンヴォック錠４５ｍｇ | 有効 |
| 622875101 | リンヴォック錠３０ｍｇ | 有効 |
| 622793901 | リンヴォック錠１５ｍｇ | 有効 |

上表はデータ上の 5 件のうち 4 件です。

<!-- licenses:end -->

## 安全性に関する考慮事項

- **薬物相互作用**：今回まとめたデータでは 100 件の相互作用が報告されています。主なものは次のとおりです。
  - **Major**：ヒドロコルチゾン、トリアムシノロン、デキサメタゾン、ベクロメタゾン、ベタメタゾン、ブデソニド、プレドニゾン、プレドニゾロンなどのコルチコステロイド類、クラリスロマイシン、コビシスタット、デフェリプロン、イオベングアン (I-131)
  - **Moderate**：アプレピタント、シメチジン、ミコナゾール、デフェラシロクス
  - **Minor**：硫酸亜鉛、酢酸亜鉛、グルコン酸亜鉛

警告・禁忌については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測はモデル計算のみで、臨床試験も文献もなく（L5）、JAK1 阻害と対象疾患を結ぶ機序的根拠も確認できません。また、添付文書の警告・禁忌は未確認です。

<!-- review:begin jp-lic-20261201s-upadacitinib-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「また、日本では承認 5 件すべてが有効で販売されていますが、添付文書の警告・禁忌は未確認です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-upadacitinib-1 -->

**進める場合に必要なもの：**
- PMDA 添付文書の警告・禁忌の取得と解析（安全性スクリーニングの前提となる必須項目）
- 作用機序 (MOA) データの補充（DrugBank などから取得）
- JAK-STAT シグナルと対象疾患の病態との関連を示す前臨床・機序研究の調査
- 関連する臨床試験・文献の再検索

<!-- review:begin jp-lic-20261106-upadacitinib-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「関連する臨床試験・文献の再検索／日本での承認取り消しの経緯と現在の供給状況の確認」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-upadacitinib-1 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本での承認取り消しの経緯と現在の供給状況の確認」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Rinvoq (upadacitinib) prescribing information, AbbVie Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2966aec7-2ef0-923c-d8ff-fe1a957bf095) |
| 2026-12-01 | 「また、日本では承認 5 件すべてが有効で販売されていますが、添付文書の警告・…」→また、添付文書の警告・禁忌は未確認です。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：リンヴォック

**販売名（規格別）**：リンヴォック錠15mg、リンヴォック錠30mg、リンヴォック錠45mg、リンヴォック錠7.5mg
<!-- brand-names:end -->

