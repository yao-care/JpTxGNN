---
layout: default
title: Celecoxib
parent: モデル予測のみ
nav_order: 81
evidence_level: L5
indication_count: 7
monitor_inn: "Celecoxib"
predicted_indications: ["acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome", "myosclerosis", "hypermobility of coccyx", "brachyolmia", "rheumatoid nodulosis", "WHIM syndrome"]
last_modified_at: 2026-12-01
description: "Celecoxib：予測新適応症は先端中間肢異形成症 Hunter-Thompson 型 (acromesomelic dysplasia, Hunter-Thompson type)（エビデンスレベル L5）。薬価基準の品目：20 件以上"
---

# Celecoxib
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

## セレコキシブ：COX-2 阻害薬 → 先端中間肢異形成症 Hunter-Thompson 型 (acromesomelic dysplasia, Hunter-Thompson type)
{: .text-alpha }

## 一言要約

セレコキシブは、選択的シクロオキシゲナーゼ2（COX-2）阻害作用をもつ鎮痛・抗炎症薬です。
TxGNN モデルは**先端中間肢異形成症 Hunter-Thompson 型 (acromesomelic dysplasia, Hunter-Thompson type)** に有効である可能性を予測していますが、関連する臨床試験・文献は **0 件**で、予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 関節リウマチ、変形性関節症、腰痛症、肩関節周囲炎、頸肩腕症候群、腱・腱鞘炎の消炎・鎮痛／手術後、外傷後並びに抜歯後の消炎・鎮痛 |
| 予測新規適応症 | 先端中間肢異形成症 Hunter-Thompson 型 (acromesomelic dysplasia, Hunter-Thompson type) |
| TxGNN 予測スコア | 0.9988 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 19 件以上） |
| 承認番号数 | 20 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-celecoxib-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（セレコックス錠100mg）の効能又は効果は「関節リウマチ、変形性関節症、腰痛症、肩関節周囲炎、頸肩腕症候群、腱・腱鞘炎の消炎・鎮痛／手術後、外傷後並びに抜歯後の消炎・鎮痛」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：セレコックス錠100mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00052751、2025年7月 改訂（第6版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00052751)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-celecoxib-1 -->

## この予測が妥当である理由

米国 FDA が承認した Celecoxib の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「セレコキシブは鎮痛作用、抗炎症作用および解熱作用を有する。セレコキシブの作用機序は、主としてCOX-2の阻害を介したプロスタグランジン合成の阻害によるものと考えられている。セレコキシブはin vitroにおいてプロスタグランジン合成の強力な阻害薬である。」英語原文："Celecoxib has analgesic, anti-inflammatory, and antipyretic properties. The mechanism of action of celecoxib is believed to be due to inhibition of prostaglandin synthesis, primarily via inhibition of COX-2. Celecoxib is a potent inhibitor of prostaglandin synthesis in vitro."（[DailyMed: Vyscoxa (celecoxib) prescribing information, Carwin Pharmaceutical Associates, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5094d47e-f791-4190-9397-b7500143a74d)、版 2025-07-31、参照日 2026-11-19）。公知の情報では、セレコキシブは選択的 COX-2 阻害薬で、プロスタグランジンを介した炎症を抑える薬剤です。

一方、この疾患は CDMP1/GDF5 に関連する遺伝性の骨格異形成で、炎症性の要素はほとんどありません。COX-2 阻害との機序的なつながりは見当たらず、今回のスコアはデータ上の関連性に基づくもので、生物学的な裏付けは乏しいと考えられます。

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622704301 | セレコキシブ錠２００ｍｇ「フェルゼン」 | 有効 |
| 622785001 | セレコキシブ錠１００ｍｇ「ケミファ」 | 有効 |
| 622785101 | セレコキシブ錠２００ｍｇ「ケミファ」 | 有効 |
| 622787601 | セレコキシブ錠１００ｍｇ「日医工」 | 有効 |
| 622787701 | セレコキシブ錠２００ｍｇ「日医工」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

## 安全性に関する考慮事項

- **薬物相互作用**：データ上、100 件の相互作用が登録されています。主なものは次のとおりです。
  - 重大（Major）：エリグルスタット
  - 中等度（Moderate）：ヒドロコルチゾン、メトホルミン、シメチジン、レボフロキサシン、メトロニダゾール、ナルトレキソン、メサラジン、および複数のスルホニル尿素系血糖降下薬（グリメピリド、グリピジド、グリベンクラミドなど）

その他の警告・禁忌については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 裏付けとなる臨床試験も文献もなく、エビデンスはモデル予測のみ（L5）です。
- 疾患の成因（遺伝性骨格異形成）と COX-2 阻害の間に妥当な機序的関連が見いだせません。

**進める場合に必要なもの：**
- 疾患の病態と COX-2 経路の関連を示す前臨床研究・機序研究
- 詳細な作用機序データ（MOA）の補完
- 添付文書の警告・禁忌情報の確認（PMDA）

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Vyscoxa (celecoxib) prescribing information, Carwin Pharmaceutical Associates, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5094d47e-f791-4190-9397-b7500143a74d) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→関節リウマチ、変形性関節症、腰痛症、肩関節周囲炎、頸肩腕症候群、腱・腱鞘炎の消炎・鎮痛／手… | 訂正 | [添付文書（効能又は効果）：セレコックス錠100mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00052751、2025年7月 改訂（第6版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00052751)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：セレコックス

**販売名（規格別）**：セレコキシブ100mg錠、セレコキシブ200mg錠、セレコキシブ錠100mg、セレコキシブ錠200mg、セレコックス錠100mg、セレコックス錠200mg
<!-- brand-names:end -->

