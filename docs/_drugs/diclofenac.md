---
layout: default
title: Diclofenac
parent: モデル予測のみ
nav_order: 93
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-01
description: "Diclofenac：予測新適応症は頭皮の単純性乏毛症 (hypotrichosis simplex of the scalp)（エビデンスレベル L5）。既存適応症：関節リウマチ、変形性関節症、腰痛症、手術後などの鎮痛・消炎、急性上気道炎の解熱・鎮痛、白内障手術時の炎症防止（点眼）"
monitor_inn: "Diclofenac"
predicted_indications: ["hypotrichosis simplex of the scalp", "acromesomelic dysplasia, Hunter-Thompson type", "pseudoachondroplasia", "brachyolmia", "brachyolmia-amelogenesis imperfecta syndrome", "congenital hypotrichosis milia", "myosclerosis", "diffuse alopecia areata", "juvenile idiopathic arthritis", "WHIM syndrome"]
---

# Diclofenac
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **10** 件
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

## ジクロフェナク：鎮痛・抗炎症から頭皮の単純性乏毛症へ
{: .text-alpha }

## 一言要約

ジクロフェナクは非ステロイド性抗炎症薬 (NSAID) で、シクロオキシゲナーゼ (COX) 阻害による鎮痛・抗炎症・解熱を目的に使われてきました。
TxGNN モデルは**頭皮の単純性乏毛症 (hypotrichosis simplex of the scalp)** に有効である可能性を予測しましたが、**関連する臨床試験・文献はどちらも 0 件**で、モデル予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 内服・坐剤：関節リウマチ、変形性関節症、腰痛症などの鎮痛・消炎、手術後の鎮痛・消炎、急性上気道炎の解熱・鎮痛／外用剤：変形性関節症、肩関節周囲炎、腱・腱鞘炎、筋肉痛、外傷後の腫脹・疼痛などの鎮痛・消炎／点眼液：白内障手術時の術後炎症症状、術中・術後合併症の防止 |
| 予測新規適応症 | 頭皮の単純性乏毛症 (hypotrichosis simplex of the scalp) |
| TxGNN 予測スコア | 0.9969 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 51 件以上） |
| 承認番号数 | 55 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201o-diclofenac-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／鎮痛薬、抗炎症薬、解熱薬、シクロオキシゲナーゼ阻害薬」でした。訂正：添付文書（ボルタレン錠25mg、ボルタレンサポ12.5mg、ボルタレンゲル1％ほか）の効能・効果は「内服・坐剤：関節リウマチ、変形性関節症、腰痛症などの鎮痛・消炎、手術後の鎮痛・消炎、急性上気道炎の解熱・鎮痛／外用剤：変形性関節症、肩関節周囲炎、腱・腱鞘炎、筋肉痛、外傷後の腫脹・疼痛などの鎮痛・消炎／点眼液：白内障手術時の術後炎症症状、術中・術後合併症の防止」です。「鎮痛薬、抗炎症薬、解熱薬、シクロオキシゲナーゼ阻害薬」は効能・効果ではなく薬効分類の名称（KEGG の薬効分類）です（2026-12-01 確認）。出典：[添付文書（効能または効果）：ボルタレン錠25mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00055113）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00055113)；[添付文書（効能または効果）：ボルタレンサポ12.5mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00003840）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00003840)；[添付文書（効能または効果）：ボルタレンゲル1％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00055125）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00055125)；[添付文書（効能または効果）：ジクロード点眼液0.1％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00052683）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00052683)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-diclofenac-1 -->

## この予測が妥当である理由

米国 FDA が承認した Diclofenac の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「ジクロフェナクは鎮痛作用、抗炎症作用及び解熱作用を有する。ジクロフェナクの作用機序は、他のNSAIDsと同様に完全には解明されていないが、シクロオキシゲナーゼ（COX-1及びCOX-2）の阻害が関与している。」英語原文："Diclofenac has analgesic, anti-inflammatory, and antipyretic properties. The mechanism of action of diclofenac, like that of other NSAIDs, is not completely understood but involves inhibition of cyclooxygenase (COX-1 and COX-2)."（[DailyMed: Diclofenac Sodium Delayed Release (diclofenac sodium) prescribing information, Preferred Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bc99e6af-7050-4653-a681-5b252305a970)、版 2026-09-24、参照日 2026-11-19）。ジクロフェナクは非選択的 COX 阻害薬として知られ、プロスタグランジン産生を抑えて炎症と疼痛を軽減します。

一方、頭皮の単純性乏毛症は遺伝性の毛包疾患で、COX 阻害やプロスタグランジン経路との関連は知られていません。既存適応症との機序上のつながりも確認できず、予測を裏付ける臨床的・機序的根拠はありません。スコアは高いものの、現時点ではモデル由来の仮説にとどまります。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

## 日本市販情報

<!-- review:begin jp-lic-20261201s-diclofenac-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「## 日本市販情報／日本で販売されており、有効な承認が 20 件あります。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-diclofenac-1 -->

件数と状態はクイック概要と下表のとおりです。

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622780100 | ジクロフェナクナトリウム１％クリーム | 有効 |
| 621939701 | ジクロフェナクナトリウム坐剤５０ｍｇ「ＪＧ」 | 有効 |
| 622772200 | ジクロフェナクナトリウム０．１％１ｍＬ点眼液 | 有効 |
| 620084701 | ジクロフェナクナトリウム坐剤５０ｍｇ「ゼリア」 | 有効 |
| 620079311 | ジクロフェナクＮａ錠２５ｍｇ「ＴＣＫ」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連疾患**（添付文書の記載ではなく、TxGNN の知識グラフに基づく）：
  - 高血圧、うっ血性心不全、心筋梗塞などの心血管疾患
  - 脳卒中・脳梗塞などの脳血管疾患
  - 活動性消化性潰瘍、炎症性腸疾患
  - 肝不全、肝疾患、薬剤性肝障害
  - 喘息（内因性・アレルギー性を含む）
  - 糖尿病、糖尿病性ケトアシドーシス
  - 血液凝固疾患、貧血、ヘモグロビン異常症
  - 胆嚢疾患、角膜炎、物質乱用・依存
- **薬物相互作用**：相互作用は計 100 件が確認されており、そのうち取得できた上位 20 件の内訳は次のとおりです。
  - 中等度 (Moderate)：アセチルサリチル酸、ヒドロコルチゾン、デキサメタゾン、ベタメタゾン、ブデソニド、トリアムシノロン、メトホルミン、メサラジン、バルサラジド、アプレピタント、グリメピリド、グリピジドなど
  - 軽度 (Minor)：ファモチジン、ラニチジン、シメチジン

  ステロイドや他の NSAID との併用では消化管障害の増強に注意が必要です。血糖降下薬との併用では血糖コントロールへの影響が懸念されます。

添付文書上の警告・禁忌については未確認のため、必ず添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 予測スコアは高いものの、臨床試験・文献がなく、作用機序上の根拠も見当たりません（L5）。
- 日本での件数と状態はクイック概要と日本市販情報の表にあります。

<!-- review:begin jp-lic-20261201s-diclofenac-2 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本で販売されており、有効な承認が 20 件あります。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-diclofenac-2 -->

**進める場合に必要なもの：**
- 添付文書（警告・禁忌）の取得と確認
- 詳細な作用機序データ (MOA) の補充
- 毛包でのプロスタグランジン関与を示す前臨床データ

**参考：同じ予測リスト内で唯一エビデンスのある候補（若年性特発性関節炎）**
- 若年性特発性関節炎 (JIA) の予測スコアは 0.9925 です。
- 小児を対象としたジクロフェナク関連の文献が複数あります。例として、1988 年のナプロキセン・トルメチンとの単盲検クロスオーバー試験（28 例）と、1983 年の小児コホート研究があります。いずれも古く小規模で、エビデンスレベルは L3 です。
- 機序（COX 阻害による関節の炎症・疼痛の症状緩和）とは整合します。ただし既存の抗炎症・鎮痛作用の延長にあたり、新規性は限定的です。
- 再利用候補として優先的に検討する場合は、こちらを独立して評価するのが現実的です。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Diclofenac Sodium Delayed Release (diclofenac sodium) prescribing information, Preferred Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bc99e6af-7050-4653-a681-5b252305a970) |
| 2026-12-01 | 「## 日本市販情報  日本で販売されており、有効な承認が 20 件あります。」→## 日本市販情報  件数と状態はクイック概要と下表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 「- 日本で販売されており、有効な承認が 20 件あります。」→- 日本での件数と状態はクイック概要と日本市販情報の表にあります。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：鎮痛薬、抗炎症薬、解熱薬、シクロオキシゲナーゼ阻害薬→内服・坐剤：関節リウマチ、変形性関節症、腰痛症などの鎮痛・消炎、手術後の鎮痛・消… | 訂正 | [添付文書（効能または効果）：ボルタレン錠25mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00055113）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00055113)；[添付文書（効能または効果）：ボルタレンサポ12.5mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00003840）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00003840)；[添付文書（効能または効果）：ボルタレンゲル1％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00055125）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00055125)；[添付文書（効能または効果）：ジクロード点眼液0.1％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00052683）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00052683)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：鎮痛薬、抗炎症薬、解熱薬、シクロオキシゲナーゼ阻害薬→関節リウマチ、変形性関節症、腰痛症、手術後などの鎮痛・消炎、急性上気道炎の解熱・… | 訂正 | [添付文書（効能または効果）：ボルタレン錠25mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00055113）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00055113)；[添付文書（効能または効果）：ボルタレンサポ12.5mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00003840）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00003840)；[添付文書（効能または効果）：ボルタレンゲル1％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00055125）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00055125)；[添付文書（効能または効果）：ジクロード点眼液0.1％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00052683）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00052683)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ジクトル、ジクロード、ナボール、ボルタレン、ボルタレンSR、ボルタレンサポ、ボルタレンローション

**販売名（規格別）**：ジクロフェナクNaクリーム1%、ジクロフェナクNaゲル1%、ジクロフェナクNaテープ15mg 7cm×10cm、ジクロフェナクNaテープ30mg 10cm×14cm、ジクロフェナクNaパップ140mg 10×14cm、ジクロフェナクNaパップ70mg 7cm×10cm、ジクロフェナクNaローション1%、ジクロフェナクNa・PF点眼液0.1%、ジクロフェナクNa坐剤12.5mg、ジクロフェナクNa坐剤25mg、ジクロフェナクNa坐剤50mg、ジクロフェナクNa点眼液0.1%、ジクロフェナクNa錠25mg、ジクロフェナクナトリウム(15mg)7cm×10cm貼付剤、ジクロフェナクナトリウム(30mg)10cm×14cm貼付剤、ジクロフェナクナトリウム(70mg)7cm×10cm貼付剤、ジクロフェナクナトリウム0.1%1mL点眼液、ジクロフェナクナトリウム1%クリーム、ジクロフェナクナトリウム1%ゲル、ジクロフェナクナトリウム1%ローション、ジクロフェナクナトリウム12.5mg坐剤、ジクロフェナクナトリウム25mg坐剤、ジクロフェナクナトリウム25mg錠、ジクロフェナクナトリウム50mg坐剤、ジクロフェナクナトリウムクリーム1%、ジクロフェナクナトリウムテープ15mg 7cm×10cm、ジクロフェナクナトリウムテープ15mg 7×10cm、ジクロフェナクナトリウムテープ30mg 10×14cm、ジクロフェナクナトリウムテープ30mgテイコク 10×14cm、ジクロフェナクナトリウムテープ30mgユートク 10×14cm、ジクロフェナクナトリウム坐剤12.5mg、ジクロフェナクナトリウム坐剤25mg、ジクロフェナクナトリウム坐剤50mg、ジクロード点眼液0.1%、ナボールゲル1%、ナボールテープ15mg 7cm×10cm、ナボールパップ70mg 7cm×10cm、ボルタレンSRカプセル37.5mg、ボルタレンゲル1%、ボルタレンサポ12.5mg、ボルタレンサポ25mg、ボルタレンサポ50mg、ボルタレンテープ15mg 7cm×10cm、ボルタレンテープ30mg 10cm×14cm、ボルタレンローション1%、ボルタレン錠25mg
<!-- brand-names:end -->

