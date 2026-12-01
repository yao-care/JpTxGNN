---
layout: default
title: Pitavastatin
parent: モデル予測のみ
nav_order: 248
evidence_level: L5
indication_count: 4
monitor_inn: "Pitavastatin"
predicted_indications: ["cholesterol-ester transfer protein deficiency", "HIV infectious disease", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "simian immunodeficiency virus infection"]
last_modified_at: 2026-12-01
description: "Pitavastatin：予測新適応症はコレステロールエステル転送蛋白欠損症 (cholesterol-ester transfer protein deficiency)（エビデンスレベル L5）。既存適応症：高コレステロール血症、家族性高コレステロール血症"
---

# Pitavastatin
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **4** 件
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

## ピタバスタチン：脂質異常症からコレステロールエステル転送蛋白欠損症へ
{: .text-alpha }

## 一言要約

ピタバスタチンは HMG-CoA 還元酵素阻害薬（スタチン）で、元々は脂質異常症の治療に使用されています。
TxGNN モデルは**コレステロールエステル転送蛋白欠損症 (cholesterol-ester transfer protein deficiency)** に有効である可能性を予測していますが、この疾患を直接検討した臨床試験・文献は**0 件**です。エビデンスはモデル予測のみ (L5) です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 高コレステロール血症、家族性高コレステロール血症 |
| 予測新規適応症 | コレステロールエステル転送蛋白欠損症 (cholesterol-ester transfer protein deficiency) |
| TxGNN 予測スコア | 0.9998 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 19 件以上） |
| 承認番号数 | 23 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201o-pitavastatin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／脂質異常症（HMG-CoA 還元酵素阻害薬）」でした。訂正：添付文書（リバロOD錠1mg）の効能・効果は「高コレステロール血症、家族性高コレステロール血症」です。「脂質異常症（HMG-CoA 還元酵素阻害薬）」は効能・効果の一部しか載せていないか、薬効分類名を含んでいます（2026-12-01 確認）。出典：[添付文書（効能または効果）：リバロOD錠1mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00062116）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00062116)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-pitavastatin-1 -->

## この予測が妥当である理由

米国 FDA が承認した Pitavastatin の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「ピタバスタチンは、コレステロール生合成経路の律速段階である HMG-CoA からメバロン酸への変換を触媒する酵素、3-ヒドロキシ-3-メチルグルタリル補酵素 A（HMG-CoA）還元酵素の阻害薬である。その結果、LDL 受容体の発現とそれに続く血中から肝臓への LDL の取り込みが促進され、血漿 TC が低下する。」英語原文："Pitavastatin is an inhibitor of 3-hydroxy-3-methylglutaryl-coenzyme A (HMG-CoA) reductase, the enzyme that catalyzes the conversion of HMG-CoA to mevalonate, a rate-limiting step in the biosynthetic pathway for cholesterol. As a result, the expression of LDL-receptors followed by the uptake of LDL from blood to liver is accelerated and then the plasma TC decreases."（[DailyMed: Livalo (pitavastatin calcium) prescribing information, Kowa Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=44dcbf97-99ec-427c-ba50-207e0069d6d2)、版 2026-03-31、参照日 2026-11-19）。既知の情報では、ピタバスタチンは HMG-CoA 還元酵素阻害薬に分類され、肝臓でのコレステロール合成を抑えて LDL コレステロールを下げることで脂質異常症に使用されています。

CETP 欠損症は、コレステロールエステル転送蛋白の機能低下により、主に HDL コレステロールが著しく高くなる脂質代謝異常です。どちらも脂質代謝に関わる疾患という点では関連があります。しかし、スタチンの主作用は LDL-C の低下であり、HDL-C 高値を特徴とする本疾患で治療上の利益が得られるという直接の機序的根拠も臨床的根拠もありません。したがって現時点では、モデルによる予測の域を出ません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

## 日本市販情報

日本では多数の後発品とリバロ（先発品）が承認されています（単一成分製剤の件数と状態はクイック概要と下表のとおりです）。このほか、エゼチミブとの配合錠（リバゼブ配合錠ＬＤ・ＨＤ）も薬価基準に収載されています。

<!-- review:begin jp-lic-20261201s-pitavastatin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では多数の後発品とリバロ（先発品）が承認されており、いずれも単一成分製剤で、すべて有効な承認です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました。また 2026-11-12 全件ファイルにはピタバスタチンとエゼチミブの配合錠リバゼブ配合錠ＬＤ・ＨＤ（医薬品コード 622927801、622927901）が収載されており、「いずれも単一成分製剤」は当てはまらないため改めました（2026-12-01 確認）。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-pitavastatin-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622604101 | ピタバスタチンカルシウム錠２ｍｇ「ＫＯＧ」 | 有効 |
| 620000422 | リバロ錠１ｍｇ | 有効 |
| 622239301 | リバロＯＤ錠２ｍｇ | 有効 |
| 622299101 | ピタバスタチンＣａ錠２ｍｇ「科研」 | 有効 |
| 622457801 | ピタバスタチンＣａ・ＯＤ錠２ｍｇ「サワイ」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

## 安全性に関する考慮事項

- **薬物相互作用**：86 件の相互作用が記録されています。
  - 重大 (Major)：エリスロマイシン
  - 中等度 (Moderate)：ロスバスタチン、シンバスタチン、コビシスタット、エルトロンボパグ、メトロニダゾール、ヒドロキシクロロキン、クロロキン、ダプソン、ジスルフィラム、エタノールなど
  - 軽度 (Minor)：ワルファリン、ジクマロール
- **ナレッジグラフ上の禁忌関係**（添付文書の記載ではありません）：肝疾患、胆嚢疾患、甲状腺機能低下症、ミオパチー、横紋筋融解症、腎機能障害などとの関係が記録されています。

警告・禁忌の詳細は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
この疾患を直接検討した臨床試験・文献がなく、エビデンスは L5（モデル予測のみ）です。スタチンは LDL-C を下げる薬であり、HDL-C 高値が主体の CETP 欠損症で利益が見込まれる機序的根拠もありません。

**進める場合に必要なもの：**
- 詳細な作用機序データ (MOA) の補充
- CETP 欠損症の病態と、スタチンの脂質・酸化ストレス・血管への作用との関連を整理する前臨床または機序研究
- 添付文書の警告・禁忌の確認（安全性スクリーニングの前提）

**参考（別の予測候補）：** 同じデータには、HIV 感染症に関する予測もあります。第 3 相 RCT の REPRIEVE 試験などがあり、評価は Proceed with Guardrails（L1）です。ただしこれは抗ウイルス効果ではなく、HIV 感染者の心血管疾患予防に関するエビデンスです。別途、独立した評価が必要です。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Livalo (pitavastatin calcium) prescribing information, Kowa Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=44dcbf97-99ec-427c-ba50-207e0069d6d2) |
| 2026-12-01 | 「日本では多数の後発品とリバロ（先発品）が承認されており、いずれも単一成分製剤で、」→日本では多数の後発品とリバロ（先発品）が承認されています（単一成分製剤の件数と状態はクイック概要と下 | 訂正（2026-12-01 改訂、旧版は記録に保存） | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：脂質異常症（HMG-CoA 還元酵素阻害薬）→高コレステロール血症、家族性高コレステロール血症 | 訂正 | [添付文書（効能または効果）：リバロOD錠1mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00062116）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00062116)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：脂質異常症（HMG-CoA 還元酵素阻害薬）→高コレステロール血症、家族性高コレステロール血症 | 訂正 | [添付文書（効能または効果）：リバロOD錠1mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00062116）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00062116)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：リバロ

**販売名（規格別）**：ピタバスタチンCa・OD錠1mg、ピタバスタチンCa・OD錠2mg、ピタバスタチンCa・OD錠4mg、ピタバスタチンCa錠1mg、ピタバスタチンCa錠2mg、ピタバスタチンCa錠4mg、ピタバスタチンカルシウム1mg口腔内崩壊錠、ピタバスタチンカルシウム1mg錠、ピタバスタチンカルシウム2mg口腔内崩壊錠、ピタバスタチンカルシウム2mg錠、ピタバスタチンカルシウム4mg錠、ピタバスタチンカルシウムOD錠1mg、ピタバスタチンカルシウムOD錠2mg、ピタバスタチンカルシウムOD錠4mg、ピタバスタチンカルシウム錠1mg、ピタバスタチンカルシウム錠2mg、ピタバスタチンカルシウム錠4mg、リバロOD錠1mg、リバロOD錠2mg、リバロOD錠4mg、リバロ錠1mg、リバロ錠2mg、リバロ錠4mg
<!-- brand-names:end -->

