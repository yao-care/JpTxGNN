---
layout: default
title: Sennosides
parent: モデル予測のみ
nav_order: 278
evidence_level: L5
indication_count: 6
monitor_inn: "Sennosides"
predicted_indications: ["hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "diffuse alopecia areata", "open-angle glaucoma", "primary hereditary glaucoma", "alopecia"]
last_modified_at: 2026-12-01
description: "Sennosides：予測新適応症は頭皮の単純性乏毛症 (hypotrichosis simplex of the scalp)（エビデンスレベル L5）。既存適応症：便秘症"
---

# Sennosides
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **6** 件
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

## センノシド：下剤から頭皮の単純性乏毛症へ
{: .text-alpha }

## 一言要約

センノシドはアントラキノン系の刺激性下剤で、元々は便秘の治療（下剤）に使用されていました。
TxGNN モデルは**頭皮の単純性乏毛症 (hypotrichosis simplex of the scalp)** に有効である可能性を予測していますが、
現時点で裏付けとなる**臨床試験は 0 件、文献も 0 編**で、モデル予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 便秘症 |
| 予測新規適応症 | 頭皮の単純性乏毛症 (hypotrichosis simplex of the scalp) |
| TxGNN 予測スコア | 0.9929 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 14 件／全 15 件） |
| 承認番号数 | 15 件（有効 14 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201o-sennosides-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／下剤」でした。訂正：添付文書（プルゼニド錠12mg）の効能・効果は「便秘症」です。「下剤」は効能・効果ではなく薬効分類の名称（KEGG の薬効分類）です（2026-12-01 確認）。出典：[添付文書（効能または効果）：プルゼニド錠12mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00057083）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00057083)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-sennosides-1 -->

## この予測が妥当である理由

現在、詳細な作用機序データはありません。既知の情報によると、センノシドはアントラキノン系の刺激性下剤で、大腸の運動と分泌に作用して排便を促すとされています。

一方、乏毛症は毛包の発生・機能に関わる疾患です。センノシドの下剤作用と毛包生物学との間に、確立した機序的な関連は見つかっていません。したがって、この予測の妥当性を裏付ける根拠は現時点でなく、TxGNN のスコアのみに基づく仮説にとどまります。

同じ予測群には、先天性乏毛症・稗粒腫、びまん性円形脱毛症、脱毛症、開放隅角緑内障、原発性遺伝性緑内障、食道静脈瘤（出血あり／なし）も含まれます。いずれも臨床試験・文献がなく、センノシドとの機序的な関連も示されていません。

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620480708 | センノシド錠１２ｍｇ「ＮＩＧ」 | 有効 |
| 620480504 | センノシド錠１２ｍｇ「ＹＤ」 | 有効 |
| 620480205 | センノシド錠１２ｍｇ「セイコー」 | 有効 |
| 620481301 | プルゼニド錠１２ｍｇ | 有効 |
| 620480601 | センノシド錠１２ｍｇ「サワイ」 | 有効 |

上表はデータ上の 15 件のうち 5 件です。

<!-- licenses:end -->

承認は単剤のみで、現在有効なものと薬価基準から削除済みのものがあります（件数はクイック概要を参照）。

<!-- review:begin jp-lic-20261117-sennosides-1 -->

> **確認による訂正（2026-11-17）**：元の記載は「全 15 件はすべて単剤で、15 件すべてが現在有効な承認です。」でした。訂正：医薬品マスター（薬価基準収載品目）の 2026-11-12 全件ファイルでは、次の承認が経過措置期間満了などにより薬価基準から削除されています（620481503（廃止年月日 2026-09-30、後継コード 622895100））。薬価基準からの削除は承認の取消しを意味するものではなく、承認状況はこのデータでは確認できません。出典：[医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx)。

<!-- review:end jp-lic-20261117-sennosides-1 -->

## 安全性に関する考慮事項

安全性情報については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測された新規適応症に対する臨床試験・文献がなく、機序的な裏付けもないため、エビデンスは L5（モデル予測のみ）です。

<!-- review:begin jp-lic-20261201s-sennosides-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「エビデンスは L5（モデル予測のみ）です。日本では有効な承認も残っていません。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-sennosides-1 -->

**進める場合に必要なもの：**
- 添付文書（PMDA）から警告・禁忌情報を取得し、安全性スクリーニングを実施する
- 詳細な薬物作用機序データ（MOA）を DrugBank から補完する
- 毛包生物学や眼圧調節との機序的関連を示す前臨床研究の有無を調査する
- 投与経路の適合性評価（現在の剤形は経口錠のみで、頭皮疾患には局所投与などの検討が必要となる可能性がある）
- 上位予測の中で機序的に最も妥当性のある候補を再選定する

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-17 | 訂正：承認の件数・状態を医薬品マスターの最新収載状況に合わせました | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx) |
| 2026-12-01 | 「エビデンスは L5（モデル予測のみ）です。日本では有効な承認も残っていません。」→エビデンスは L5（モデル予測のみ）です。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：下剤→便秘症 | 訂正 | [添付文書（効能または効果）：プルゼニド錠12mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00057083）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00057083)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：下剤→便秘症 | 訂正 | [添付文書（効能または効果）：プルゼニド錠12mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00057083）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00057083)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：アローゼン、プルゼニド

**販売名（規格別）**：センノシド12mg錠、センノシド錠12mg、プルゼニド錠12mg
<!-- brand-names:end -->

