---
layout: default
title: Ibuprofen
parent: モデル予測のみ
nav_order: 158
evidence_level: L5
indication_count: 7
monitor_inn: "Ibuprofen"
predicted_indications: ["acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome", "myosclerosis", "brachyolmia", "brachydactyly-syndactyly syndrome", "pseudoachondroplasia", "colobomatous microphthalmia-rhizomelic dysplasia syndrome"]
last_modified_at: 2026-12-01
description: "Ibuprofen：予測新適応症は先端中間異形成 Hunter-Thompson 型 (acromesomelic dysplasia, Hunter-Thompson type)（エビデンスレベル L5）。薬価基準の品目：20 件（現在収載 18 件）"
---

# Ibuprofen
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

## Ibuprofen: 先端中間異形成 Hunter-Thompson 型 (acromesomelic dysplasia, Hunter-Thompson type)
{: .text-alpha }

## 一言要約

イブプロフェンは COX（シクロオキシゲナーゼ）阻害作用をもつ鎮痛・抗炎症・解熱薬で、日本では関節リウマチなどに使用されてきました。
TxGNN モデルは**先端中間異形成 Hunter-Thompson 型 (acromesomelic dysplasia, Hunter-Thompson type)** に有効である可能性を予測していますが、
現在、関連する臨床試験や文献は**ありません**。根拠はモデル予測のみです。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 関節リウマチ、関節痛及び関節炎、神経痛及び神経炎、背腰痛、頸腕症候群、子宮付属器炎、月経困難症、紅斑の消炎・鎮痛／手術並びに外傷後の消炎・鎮痛／急性上気道炎の解熱・鎮痛 |
| 予測新規適応症 | 先端中間異形成 Hunter-Thompson 型 (acromesomelic dysplasia, Hunter-Thompson type) |
| TxGNN 予測スコア | 0.9974 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 18 件／全 20 件） |
| 承認番号数 | 20 件（有効 18 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-ibuprofen-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（ブルフェン錠100）の効能又は効果は「関節リウマチ、関節痛及び関節炎、神経痛及び神経炎、背腰痛、頸腕症候群、子宮付属器炎、月経困難症、紅斑の消炎・鎮痛／手術並びに外傷後の消炎・鎮痛／急性上気道炎の解熱・鎮痛」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ブルフェン錠100 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00054856、2024年10月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00054856)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-ibuprofen-1 -->

## この予測が妥当である理由

米国 FDA が承認した Ibuprofen の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「イブプロフェンは鎮痛、抗炎症及び解熱作用を有する。CALDOLORの作用機序は、他のNSAIDsと同様に完全には解明されていないが、シクロオキシゲナーゼ（COX-1及びCOX-2）の阻害が関与している。」英語原文："Ibuprofen has analgesic, anti-inflammatory, and antipyretic properties. The mechanism of action of CALDOLOR, like that of other NSAIDs, is not completely understood but involves inhibition of cyclooxygenase (COX-1 and COX-2)."（[DailyMed: Caldolor (ibuprofen) prescribing information, Cumberland Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1eaa7790-f1a1-4f51-b10a-cbbaf033f684)、版 2026-01-29、参照日 2026-11-19）。既知の情報によると、イブプロフェンは COX 阻害により、プロスタグランジン合成を抑えて鎮痛・抗炎症・解熱作用を示す薬剤です。

一方、先端中間異形成 Hunter-Thompson 型は、CDMP1/GDF5 に関連する遺伝性の骨格異形成症です。COX 阻害とこの疾患の病態との間に、確立した機序的関連はありません。既存適応症である関節リウマチとの類似性も未評価です。

そのため、この予測の裏付けは TxGNN のスコアのみです。症状緩和（疼痛など）以外の効果を期待できる根拠は、現時点では示されていません。

なお、予測上位には他に、brachyolmia-amelogenesis imperfecta syndrome（0.9971）、myosclerosis（0.9968）、brachyolmia（0.9967）、brachydactyly-syndactyly syndrome（0.9966）、pseudoachondroplasia（0.9966）などがあります。いずれもエビデンスレベルは L5 で、臨床試験・文献はなく、推奨は Hold です。

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620007068 | ブルフェン顆粒２０％ | 有効 |
| 622058203 | イブプロフェン錠２００ｍｇ「ＮＩＧ」 | 有効 |
| 622066702 | イブプロフェン錠２００ｍｇ「ＴＣＫ」 | 有効 |
| 620088902 | イブプロフェン顆粒２０％「ツルハラ」 | 有効 |
| 620090604 | イブプロフェン錠１００ｍｇ「ＮＩＧ」 | 有効 |

上表はデータ上の 20 件のうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lic-20261201s-ibuprofen-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「※ 上記を含む 20 件のうち、18 件が有効な承認です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-ibuprofen-1 -->

<!-- review:begin jp-lf-20261225-ibuprofen-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Ibuprofen のデータには医薬品コードが 20 件あり、うち有効が 18 件、薬価基準から削除済みが 2 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠１００ １００ｍｇ | 1 |
| 規格・剤形 | 顆粒２０％ | 1 |
| 規格・剤形 | 錠２００ｍｇ「ＮＩＧ」 | 1 |
| 規格・剤形 | 錠２００ ２００ｍｇ | 1 |
| 規格・剤形 | 錠２００ｍｇ「ＴＣＫ」 | 1 |
| 規格・剤形 | 顆粒２０％「ツルハラ」 | 1 |
| 規格・剤形 | 錠１００ｍｇ「ＮＩＧ」 | 1 |
| 規格・剤形 | 錠１００ｍｇ「ＴＣＫ」 | 1 |
| 規格・剤形 | ほか 10 種類 | 10 |
| 単剤／配合剤 | 単剤 | 18 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 18 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-ibuprofen-1 -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連疾患**（添付文書の記載ではなく、TxGNN 知識グラフの情報）：高血圧、肝不全・肝疾患、腎疾患、消化性潰瘍、炎症性腸疾患、血小板減少症、血液凝固障害、脳卒中・脳梗塞・心筋梗塞、てんかん、COPD、全身性エリテマトーデス、糖尿病・糖尿病性ケトアシドーシス、甲状腺機能低下症などが挙げられています。
- **薬物相互作用**（100 件を確認、主なもの）：
  - **重大 (Major)**：アセチルサリチル酸
  - **中等度 (Moderate)**：スルホニル尿素系血糖降下薬（グリメピリド、グリピジド、グリブリド、クロルプロパミド、アセトヘキサミド）、副腎皮質ステロイド（デキサメタゾン、ベタメタゾン、ブデソニド、ヒドロコルチゾン）、アプレピタント、バルサラジド、エキセナチド、カナマイシン、レボフロキサシン、フェンフルラミン類
  - **軽微 (Minor)**：ファモチジン、ラニチジン、シメチジン

添付文書の警告・禁忌については、改めて確認してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測は TxGNN モデルのスコアのみに基づいており、臨床試験も文献もありません。COX 阻害との機序的関連も確認できていません。日本では販売されており、承認には有効なものと薬価基準から削除済みのものがあります（件数はクイック概要を参照）。

<!-- review:begin jp-lic-20261117-ibuprofen-1 -->

> **確認による訂正（2026-11-17）**：元の記載は「日本では販売されており、10 件の承認のうち 10 件が有効です。」でした。訂正：医薬品マスター（薬価基準収載品目）の 2026-11-12 全件ファイルでは、次の承認が経過措置期間満了などにより薬価基準から削除されています（670007068（廃止年月日 2026-03-31）、622709600（廃止年月日 2026-03-31））。薬価基準からの削除は承認の取消しを意味するものではなく、承認状況はこのデータでは確認できません。出典：[医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx)。

<!-- review:end jp-lic-20261117-ibuprofen-1 -->

**進める場合に必要なもの：**
- 添付文書（PMDA）の警告・禁忌の確認（安全性スクリーニングの前提条件）
- 詳細な作用機序データ（MOA）の補充
- 対象疾患の病態（GDF5 関連の骨形成異常）と COX 阻害を結びつける前臨床・機序研究
- 臨床試験・文献の系統的な調査
- 投与経路の適合性評価
- 現在の販売状況を踏まえた供給・開発戦略の検討

<!-- review:begin jp-lic-20261106-ibuprofen-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「現在の販売状況（取消済み）を踏まえた供給・開発戦略の検討」でした。削除：医薬品マスター（薬価基準収載品目）の収載情報と一致しない記載でした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-ibuprofen-1 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「取消済み」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-17 | 訂正：承認の件数・状態を医薬品マスターの最新収載状況に合わせました | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Caldolor (ibuprofen) prescribing information, Cumberland Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1eaa7790-f1a1-4f51-b10a-cbbaf033f684) |
| 2026-12-01 | 「※ 上記を含む 20 件のうち、18 件が有効な承認です。」→（削除） | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→関節リウマチ、関節痛及び関節炎、神経痛及び神経炎、背腰痛、頸腕症候群、子宮付属器炎、月経困… | 訂正 | [添付文書（効能又は効果）：ブルフェン錠100 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00054856、2024年10月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00054856)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 18 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ブルフェン

**販売名（規格別）**：イブプロフェン20%顆粒、イブプロフェン錠100mg、イブプロフェン錠200mg、イブプロフェン顆粒20%、ブルフェン錠100 100mg、ブルフェン錠200 200mg、ブルフェン顆粒20%
<!-- brand-names:end -->

