---
layout: default
title: Meloxicam
parent: モデル予測のみ
nav_order: 200
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-01
description: "Meloxicam：予測新適応症は肢中間部異形成症 Hunter-Thompson 型 (acromesomelic dysplasia…（エビデンスレベル L5）。既存適応症：関節リウマチ、変形性関節症、腰痛症、肩関節周囲炎、頸肩腕症候群の消炎・鎮痛"
monitor_inn: "Meloxicam"
predicted_indications: ["acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome", "myosclerosis", "brachyolmia", "pseudoachondroplasia", "rheumatoid nodulosis", "WHIM syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome"]
---

# Meloxicam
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

## メロキシカム：関節リウマチから先天性骨系統疾患（acromesomelic dysplasia, Hunter-Thompson type）へ
{: .text-alpha }

## 一言要約

メロキシカムは COX-2 を選択的に阻害する鎮痛・抗炎症薬で、元々は関節リウマチの治療に使用されていました。
TxGNN モデルは**肢中間部異形成症 Hunter-Thompson 型 (acromesomelic dysplasia, Hunter-Thompson type)** に有効である可能性を予測していますが、この予測に対応する臨床試験・文献は **0 件**で、モデル予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 関節リウマチ、変形性関節症、腰痛症、肩関節周囲炎、頸肩腕症候群の消炎・鎮痛 |
| 予測新規適応症 | 肢中間部異形成症 Hunter-Thompson 型 (acromesomelic dysplasia, Hunter-Thompson type) |
| TxGNN 予測スコア | 0.9992 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 17 件以上） |
| 承認番号数 | 20 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201o-meloxicam-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／関節リウマチ（鎮痛薬、抗炎症薬、シクロオキシゲナーゼ2阻害薬）」でした。訂正：添付文書（モービック錠5mg）の効能・効果は「関節リウマチ、変形性関節症、腰痛症、肩関節周囲炎、頸肩腕症候群の消炎・鎮痛」です。「関節リウマチ（鎮痛薬、抗炎症薬、シクロオキシゲナーゼ2阻害薬）」は効能・効果の一部しか載せていないか、薬効分類名を含んでいます（2026-12-01 確認）。出典：[添付文書（効能または効果）：モービック錠5mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00050466）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00050466)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-meloxicam-1 -->

## この予測が妥当である理由

米国 FDA が承認した Meloxicam の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「メロキシカムは鎮痛作用、抗炎症作用及び解熱作用を有する。Zybic™の作用機序は、他のNSAIDsと同様に完全には解明されていないが、シクロオキシゲナーゼ（COX-1及びCOX-2）の阻害が関与している。」英語原文："Meloxicam has analgesic, anti-inflammatory, and antipyretic properties. The mechanism of action of Zybic™, like that of other NSAIDs, is not completely understood but involves inhibition of cyclooxygenase (COX-1 and COX-2)."（[DailyMed: Zybic (meloxicam) prescribing information, Redmont Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a1c2d65f-ebb1-48bf-8fa1-c216f7d570ec)、版 2026-09-25、参照日 2026-11-19）。既知の情報によると、メロキシカムは COX-2 を優先的に阻害する非ステロイド性抗炎症薬（NSAID）で、プロスタグランジンを介した炎症と疼痛を抑えます。関節リウマチでの使用が既存適応症です。

一方、予測された疾患は CDMP1/GDF5 の異常による遺伝性の骨格形成異常で、COX-2 を介した炎症が主な病態とは考えられていません。そのため、機序面からこの予測を裏付ける根拠は乏しく、TxGNN のスコアは高いものの生物学的な裏付けは弱いといえます。

参考として、上位 10 件の予測の中には機序的にやや説明しやすいものもあります。
- **脊椎関節症（感受性）**：NSAID は脊椎関節炎の対症療法として確立されていますが、この項目に対する試験・文献はありません。
- **リウマトイド因子陽性多関節型若年性特発性関節炎**：唯一、関連文献が 1 編あります（下記参照）。ただし、セレコキシブと非選択的 NSAID の安全性を扱うもので、メロキシカムに直接関わるものではありません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

予測第 1 位の疾患に対する文献はありません。参考として、予測第 8 位（リウマトイド因子陽性多関節型若年性特発性関節炎）の関連文献を示します。

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [25057265](https://pubmed.ncbi.nlm.nih.gov/25057265/) | 2014 | Review | Pediatric rheumatology online journal | 若年性特発性関節炎の小児で、セレコキシブと非選択的 NSAID の長期安全性・発達への影響を日常診療で評価した第4相レジストリ研究（メロキシカムへの直接的な言及なし） |

## 日本市販情報

主な承認は以下のとおりです。

<!-- review:begin jp-lic-20261106-meloxicam-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「現在有効な承認はなく、20 件すべてが取消済みです。主な承認は以下のとおりです。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-meloxicam-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620002431 | モービック錠５ｍｇ | 有効 |
| 620002432 | モービック錠１０ｍｇ | 有効 |
| 620008124 | メロキシカム錠５ｍｇ「タカタ」 | 薬価削除（2026-03-31） |
| 620008139 | メロキシカム錠１０ｍｇ「サワイ」 | 有効 |
| 620008147 | メロキシカム錠１０ｍｇ「日医工」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-meloxicam-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Meloxicam のデータには医薬品コードが 20 件あり、うち有効が 17 件、薬価基準から削除済みが 3 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠５ｍｇ（選） | 1 |
| 規格・剤形 | 錠１０ｍｇ（選） | 1 |
| 規格・剤形 | 錠１０ｍｇ「トーワ」 | 1 |
| 規格・剤形 | 錠１０ｍｇ | 1 |
| 規格・剤形 | 錠１０ｍｇ「ＮＰ」 | 1 |
| 規格・剤形 | 錠１０ｍｇ「サワイ」 | 1 |
| 規格・剤形 | 錠５ｍｇ「ＮＰＩ」 | 1 |
| 規格・剤形 | 錠１０ｍｇ「ケミファ」 | 1 |
| 規格・剤形 | ほか 9 種類 | 9 |
| 単剤／配合剤 | 単剤 | 17 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 17 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-meloxicam-1 -->

## 安全性に関する考慮事項

- **禁忌に関連する疾患（知識グラフ上の情報、添付文書の記載ではありません）**：高血圧、腎疾患・腎機能障害、うっ血性心不全、胃炎、活動性消化性潰瘍、糖尿病、血液凝固障害、脳血管障害・脳梗塞、心筋梗塞、心血管疾患、貧血、高脂血症などが挙げられています。NSAID に共通するリスクと整合しますが、実際の禁忌は添付文書で確認が必要です。
- **薬物相互作用**：100 件の相互作用が確認されており、ほとんどが中等度です。主なものは以下のとおりです。
  - 副腎皮質ステロイド（ヒドロコルチゾン、デキサメタゾン、ベタメタゾン、ブデソニド、トリアムシノロン）
  - アセチルサリチル酸
  - メトホルミン、グリメピリド、クロルプロパミドなどの糖尿病治療薬
  - メサラジン、バルサラジド
  - バンコマイシン、カナマイシン
  - カリウム製剤、塩類下剤

添付文書の警告・禁忌の詳細は、今回の評価では確認できていません。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測第 1 位の疾患には臨床試験も文献もなく（L5）、機序的にも COX-2 阻害との関連が見いだせません。添付文書の安全性情報は未確認のため、現時点で先に進める根拠はありません。

<!-- review:begin jp-lic-20261201s-meloxicam-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では販売されており有効な販売承認が 20 件ありますが、添付文書の安全性情報は未確認のため、現時点で先に進める根拠はありません。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-meloxicam-1 -->

**進める場合に必要なもの：**
- 添付文書（警告・禁忌）の取得と安全性評価
- メロキシカムの詳細な作用機序データ（MOA）
- 予測疾患に対する前臨床研究や機序研究
- 機序的に妥当性のある候補（脊椎関節症、若年性特発性関節炎など）への優先順位の見直しと、メロキシカム自体を扱った文献・試験の調査

<!-- review:begin jp-lic-20261106-meloxicam-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「機序的に妥当性のある候補（脊椎関節症、若年性特発性関節炎など）への優先順位の見直しと、メロキシカム自体を扱った文献・試験の調査／日本で承認が取り消されている経緯の確認」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-meloxicam-2 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「現在有効な承認はなく、20 件すべてが取消済みです」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「日本で承認が取り消されている経緯の確認」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Zybic (meloxicam) prescribing information, Redmont Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a1c2d65f-ebb1-48bf-8fa1-c216f7d570ec) |
| 2026-12-01 | 「日本では販売されており有効な販売承認が 20 件ありますが、添付文書の安全性…」→添付文書の安全性情報は未確認のため、現時点で先に進める根拠はありません。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：関節リウマチ（鎮痛薬、抗炎症薬、シクロオキシゲナーゼ2阻害薬）→関節リウマチ、変形性関節症、腰痛症、肩関節周囲炎、頸肩腕症候群の消炎・鎮痛 | 訂正 | [添付文書（効能または効果）：モービック錠5mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00050466）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00050466)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：関節リウマチ（鎮痛薬、抗炎症薬、シクロオキシゲナーゼ2阻害薬）→関節リウマチ、変形性関節症、腰痛症、肩関節周囲炎、頸肩腕症候群の消炎・鎮痛 | 訂正 | [添付文書（効能または効果）：モービック錠5mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00050466）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00050466)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 17 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：モービック

**販売名（規格別）**：メロキシカム10mg錠、メロキシカム5mg錠、メロキシカム錠10mg、メロキシカム錠5mg、モービック錠10mg、モービック錠5mg
<!-- brand-names:end -->

