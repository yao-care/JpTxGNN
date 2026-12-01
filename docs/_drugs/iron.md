---
layout: default
title: Iron
parent: モデル予測のみ
nav_order: 192
evidence_level: L5
indication_count: 5
monitor_inn: "Iron"
predicted_indications: ["vitamin B12- and folate-independent constitutional megaloblastic anemia", "non-syndromic esophageal malformation", "biotin metabolic disease", "vitamin deficiency disorder", "esophageal disease"]
last_modified_at: 2026-12-01
description: "Iron：予測新適応症はVitamin B12- and folate-independent constitutional megaloblastic anemia（エビデンスレベル L5）。薬価基準の品目：7 件（現在収載 7 件）"
---

# Iron
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **5** 件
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

## Iron: Vitamin B12- and folate-independent constitutional megaloblastic anemia
{: .text-alpha }

## 一言要約

鉄は貧血治療薬・造血薬・鉄補充薬として使用されてきた薬剤です。
TxGNN モデルは**ビタミン B12・葉酸非依存性体質性巨赤芽球性貧血 (vitamin B12- and folate-independent constitutional megaloblastic anemia)** に有効である可能性を予測していますが、この疾患を直接検討した臨床試験・文献は現時点でありません。エビデンスは**モデル予測のみ（L5）**です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 鉄欠乏性貧血 |
| 予測新規適応症 | Vitamin B12- and folate-independent constitutional megaloblastic anemia |
| TxGNN 予測スコア | 0.9989 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 7 件／全 7 件） |
| 承認番号数 | 7 件（有効 7 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-iron-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（フェロミア錠50mg）の効能又は効果は「鉄欠乏性貧血」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：フェロミア錠50mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00054284、2025年2月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00054284)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-iron-1 -->

## この予測が妥当である理由

現在、詳細な作用機序データはありません。鉄はヘム合成と赤血球造血を支える必須ミネラルであり、貧血領域で広く用いられています。

一方、この巨赤芽球性貧血はビタミン B12 や葉酸に依存しない DNA 合成の異常を背景とする疾患です。鉄の造血支持作用との関連は TxGNN の予測にとどまり、機序的な裏付けは限定的です。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620730404 | クエン酸第一鉄Ｎａ錠５０ｍｇ「ＮＩＧ」 鉄５０ｍｇ | 有効 |
| 620730201 | クエン酸第一鉄Ｎａ錠５０ｍｇ「サワイ」 鉄５０ｍｇ | 有効 |
| 622288601 | クエン酸第一鉄Ｎａ錠５０ｍｇ「ＪＧ」 鉄５０ｍｇ | 有効 |
| 620005924 | インクレミンシロップ５％ | 有効 |
| 613220039 | フェロミア錠５０ｍｇ 鉄５０ｍｇ | 有効 |

上表はデータ上の 7 件のうち 5 件です。

<!-- licenses:end -->

## 安全性に関する考慮事項

- **薬物相互作用**：79 件の相互作用が報告されています。主なものは以下のとおりです。
  - 重大（Major）：ドルテグラビル、ビクテグラビル
  - 中等度（Moderate）：オメプラゾール、ラベプラゾール、ドキシサイクリン、テトラサイクリン、シプロフロキサシン、アレンドロン酸、リセドロン酸、イバンドロン酸、レボドパ、酸化マグネシウム、デフェリプロンなど（キレート形成や吸収低下が背景として想定されます）

その他の警告・禁忌については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
この疾患を直接検討した臨床試験や文献がなく、機序的な裏付けも限定的で、エビデンスはモデル予測のみ（L5）です。

**進める場合に必要なもの：**
- 詳細な薬物作用機序データ（MOA）
- この疾患に対する鉄の効果を直接検討した症例報告・臨床研究の確認
- 添付文書に基づく警告・禁忌の整理（安全性スクリーニング）

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→鉄欠乏性貧血… | 訂正 | [添付文書（効能又は効果）：フェロミア錠50mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00054284、2025年2月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00054284)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：インクレミン、フェロミア

**販売名（規格別）**：インクレミンシロップ5%、クエン酸第一鉄Na錠50mg 鉄50mg、クエン酸第一鉄ナトリウム鉄50mg錠、クエン酸第一鉄ナトリウム錠50mg 鉄50mg、クエン酸第一鉄ナトリウム顆粒8.3%、フェロミア錠50mg 鉄50mg
<!-- brand-names:end -->

