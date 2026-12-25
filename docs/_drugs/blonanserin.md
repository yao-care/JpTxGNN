---
layout: default
title: Blonanserin
parent: モデル予測のみ
nav_order: 48
evidence_level: L5
indication_count: 9
monitor_inn: "Blonanserin"
predicted_indications: ["retinal dystrophy with or without extraocular anomalies", "congenital disorder of glycosylation with defective fucosylation", "Charcot-Marie-Tooth disease, demyelinating, type 1G", "hydranencephaly (disease)", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "syndromic myopia", "myopia X-linked", "atypical glycine encephalopathy", "myopia 26, X-linked, female-limited"]
last_modified_at: 2026-11-24
description: "Blonanserin：予測新適応症は網膜ジストロフィー（エビデンスレベル L5）。既存適応症：統合失調症"
---

# Blonanserin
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

## ブロナンセリン：統合失調症から網膜ジストロフィーへ
{: .text-alpha }

## 一言要約

ブロナンセリンはドパミン D2/セロトニン 5-HT2A 受容体拮抗薬で、元々統合失調症の治療に使用されていました。
TxGNN モデルは**遺伝性網膜ジストロフィー（retinal dystrophy with or without extraocular anomalies）**に有効である可能性を予測していますが、現時点で裏付けとなる臨床試験や文献は **0 件**で、モデル予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 統合失調症 |
| 予測新規適応症 | 眼外異常を伴う、または伴わない網膜ジストロフィー (retinal dystrophy with or without extraocular anomalies) |
| TxGNN 予測スコア | 0.9998 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 3 件／全 3 件） |
| 承認番号数 | 3 件（有効 3 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

ChEMBL（EMBL-EBI）に登録されている Blonanserin の作用機序（非公式訳）：「セロトニン2a（5-HT2a）受容体拮抗薬；ドパミンD2受容体拮抗薬；ドパミンD3受容体拮抗薬」。英語原文："Serotonin 2a (5-HT2a) receptor antagonist; Dopamine D2 receptor antagonist; Dopamine D3 receptor antagonist"（[ChEMBL CHEMBL178803 (blonanserin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL178803)、CC BY-SA 3.0、参照日 2026-11-19）。ただし薬理情報によると、ブロナンセリンはドパミン D2 受容体と 5-HT2A 受容体に作用する薬剤で、日本では統合失調症の治療薬として承認されています。

統合失調症と遺伝性網膜ジストロフィーの間に、確立した機序的なつながりは見当たりません。網膜変性の病態経路にドパミン・セロトニン受容体拮抗が関与するという根拠はなく、この関連は TxGNN の予測のみに基づいています。したがって、現段階で機序的な妥当性を支持することはできません。

参考として、予測上位の他の疾患（先天性グリコシル化異常症、シャルコー・マリー・トゥース病 1G 型、水無脳症、多小脳回、近視関連疾患、非典型グリシン脳症）についても、臨床試験・文献はなく、機序的な裏付けも乏しい状況です。近視関連疾患のみ、網膜ドパミンが眼球成長に関与するという弱い間接的な仮説がありますが、拮抗薬では逆に不利と考えられます。

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622687801 | ロナセンテープ２０ｍｇ | 有効 |
| 622687901 | ロナセンテープ３０ｍｇ | 有効 |
| 622688001 | ロナセンテープ４０ｍｇ | 有効 |

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-blonanserin-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Blonanserin のデータには医薬品コードが 3 件あり、うち有効が 3 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | テープ２０ｍｇ | 1 |
| 規格・剤形 | テープ３０ｍｇ | 1 |
| 規格・剤形 | テープ４０ｍｇ | 1 |
| 単剤／配合剤 | 単剤 | 3 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 3 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-blonanserin-1 -->

## 安全性に関する考慮事項

安全性情報については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測は TxGNN のモデル出力のみに基づき、臨床試験・文献が一切なく、機序的な裏付けもありません。

<!-- review:begin jp-lic-20261106-blonanserin-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「予測は TxGNN のモデル出力のみに基づき、臨床試験・文献が一切なく、機序的な裏付けもありません。また、日本で現在有効な承認がなく、添付文書の安全性情報も未確認です。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-blonanserin-1 -->

**進める場合に必要なもの：**
- PMDA の添付文書（警告・禁忌）の取得と確認
- 詳細な作用機序（MOA）データの補充
- 網膜ジストロフィーとの機序的関連を示す前臨床研究や文献の調査

<!-- review:begin jp-lic-20261106-blonanserin-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「網膜ジストロフィーとの機序的関連を示す前臨床研究や文献の調査／現時点で有効な承認がない点を踏まえた、開発・供給体制の確認」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-blonanserin-2 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「また、日本で現在有効な承認がなく、添付文書の安全性情報も未確認です」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「現時点で有効な承認がない点を踏まえた、開発・供給体制の確認」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を ChEMBL データベースの抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え（2026-11-20 改訂、旧版は記録に保存） | [ChEMBL CHEMBL178803 (blonanserin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL178803) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 3 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ロナセン

**販売名（規格別）**：ブロナンセリン2%散、ブロナンセリン2mg錠、ブロナンセリン4mg錠、ブロナンセリン8mg錠、ブロナンセリン散2%、ブロナンセリン錠2mg、ブロナンセリン錠4mg、ブロナンセリン錠8mg、ロナセンテープ20mg、ロナセンテープ30mg、ロナセンテープ40mg、ロナセン散2%、ロナセン錠2mg、ロナセン錠4mg、ロナセン錠8mg
<!-- brand-names:end -->

