---
layout: default
title: Sulpiride
parent: モデル予測のみ
nav_order: 289
evidence_level: L5
indication_count: 9
monitor_inn: "sulpiride"
predicted_indications: ["retinal dystrophy with or without extraocular anomalies", "hydranencephaly (disease)", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "Charcot-Marie-Tooth disease, demyelinating, type 1G", "myopia X-linked", "congenital disorder of glycosylation with defective fucosylation", "myopia 26, X-linked, female-limited", "syndromic myopia", "atypical glycine encephalopathy"]
last_modified_at: 2026-11-24
description: "Sulpiride：予測新適応症は網膜ジストロフィー（retinal dystrophy with or without extraocular anomalies）（エビデンスレベル L5）。既存適応症：統合失調症、うつ病・うつ状態、胃・十二指腸潰瘍"
---

# Sulpiride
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

## スルピリド：うつ病・統合失調症・胃十二指腸潰瘍から網膜ジストロフィーへ
{: .text-alpha }

## 一言要約

スルピリドはドパミン D2/D3 受容体拮抗薬で、元々統合失調症、うつ病・うつ状態、胃・十二指腸潰瘍の治療に使用されていました。
TxGNN モデルは**網膜ジストロフィー（retinal dystrophy with or without extraocular anomalies）**に有効である可能性を予測しています。
ただし、裏付けは**動物実験 2 編**のみで、臨床試験は登録されていません。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 統合失調症、うつ病・うつ状態、胃・十二指腸潰瘍 |
| 予測新規適応症 | 網膜ジストロフィー（retinal dystrophy with or without extraocular anomalies） |
| TxGNN 予測スコア | 0.9995 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 15 件以上） |
| 承認番号数 | 22 件以上 |
| 推奨決定 | Hold |

## この予測が妥当である理由

スルピリドはドパミン D2 および D3 受容体に選択的な拮抗薬です。D4 受容体への親和性は低いとされています。ここでの説明は薬理学的な標的情報に基づきます。ChEMBL（EMBL-EBI）に登録されている Sulpiride の作用機序（非公式訳）：「ドパミンD2受容体拮抗薬」。英語原文："Dopamine D2 receptor antagonist"（[ChEMBL CHEMBL26 (sulpiride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL26)、CC BY-SA 3.0、参照日 2026-11-19）。

網膜ではドパミン D2 様受容体の信号が神経節細胞の光応答を調節しています。網膜色素変性のモデルであるP23Hラットでは、スルピリドなどの D2 拮抗薬が、神経節細胞の光感受性を高める可能性が示されています。また、異常な長潜時の ON 型細胞を OFF 型細胞に変える可能性も示されています。

ただし、これは前臨床での間接的な機序の裏付けにとどまります。ヒトの網膜ジストロフィーでの有効性を示すデータはありません。予測の大部分は TxGNN モデルによるものと考えるべきです。

なお、予測順位 2〜9 位（水頭無脳症、シャルコー・マリー・トゥース病 1G 型、近視関連疾患など）には、臨床試験も文献もありません。近視は網膜ドパミン信号との緩やかな理論的関連がありますが、いずれもモデル予測のみ（L5）です。

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [27788033](https://pubmed.ncbi.nlm.nih.gov/27788033/) | 2016 | 動物実験 | J Ocul Pharmacol Ther | P23H ラット網膜色素変性モデルで、D2 拮抗薬のスルピリドとエティクロプリドが神経節細胞の視覚応答を改善する可能性が示された。この研究では、典型的抗精神病薬のハロペリドールと非定型のクロザピンの効果も検証された。 |
| [26717015](https://pubmed.ncbi.nlm.nih.gov/26717015/) | 2015 | 動物実験 | PLoS One | 野生型および P23H ラットの網膜で、D2 様受容体拮抗薬が神経節細胞の光応答に与える影響を細胞外記録で検討した。 |

## 日本市販情報

主な承認は以下のとおりです。

<!-- review:begin jp-lic-20261106-sulpiride-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「現在、有効な承認はなく、20 件すべてが承認整理済みです。主な承認は以下のとおりです。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-sulpiride-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620002520 | スルピリド細粒１０％「アメル」 | 薬価削除（2026-03-31） |
| 620009328 | スルピリド錠１００ｍｇ「トーワ」 | 有効 |
| 671170249 | ドグマチール錠１００ｍｇ（選） | 薬価削除（2026-03-31） |
| 612320199 | ドグマチール細粒１０％ | 有効 |
| 622734000 | スルピリド５０ｍｇ錠 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

## 安全性に関する考慮事項

- **薬理学的標的**：D2/D3 受容体に加え、炭酸脱水酵素（CA1、CA7、CA12）との相互作用が薬理学データに示されています。具体的な併用禁忌・併用注意の薬剤情報は、今回まとめたデータにはありません。

警告・禁忌については、添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 網膜ジストロフィーについては動物実験 2 編のみで、ヒトでの臨床試験や臨床研究はありません。
- 日本での件数と状態はクイック概要と日本市販情報の表にあります。
- 添付文書の警告・禁忌が未確認で、安全性評価を進められません。

<!-- review:begin jp-lic-20261201s-sulpiride-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では有効な承認が残っていません。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-sulpiride-1 -->

**進める場合に必要なもの：**
- 添付文書（PMDA）の警告・禁忌の確認（安全性評価の前提となる必須事項）
- 詳細な作用機序データの補充
- 網膜疾患に対するヒトでのデータ（症例報告、観察研究、早期臨床試験）の収集
- 網膜への薬物到達性と投与経路（全身投与か局所投与か）の検討
- 日本での販売状況の再確認

<!-- review:begin jp-lic-20261106-sulpiride-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「日本での販売状況の再確認（承認整理済みの経緯を含む）」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-sulpiride-2 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「現在、有効な承認はなく、20 件すべてが承認整理済みです」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「承認整理済みの経緯を含む」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-20 | "今回まとめたデータには、詳細な作用機序の記載はありません。ここでの説明は薬理学的な標的情報に基づきます。" replaced with a sourced mechanism-of-action statement | 作用機序データがないとする記述を、出典付きの抜粋に置き換え（2026-11-20 改訂、旧版は記録に保存） | [ChEMBL CHEMBL26 (sulpiride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL26) |
| 2026-12-01 | 「- 日本では有効な承認が残っていません。」→- 日本での件数と状態はクイック概要と日本市販情報の表にあります。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ドグマチール

**販売名（規格別）**：スルピリド10%細粒、スルピリド100mg錠、スルピリド200mg錠、スルピリド50%細粒、スルピリド50mg錠、スルピリドカプセル50mg、スルピリド細粒10%、スルピリド細粒50%、スルピリド錠100mg、スルピリド錠200mg、スルピリド錠50mg、ドグマチールカプセル50mg、ドグマチール細粒10%、ドグマチール細粒50%、ドグマチール錠100mg、ドグマチール錠200mg、ドグマチール錠50mg
<!-- brand-names:end -->

