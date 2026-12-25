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

<!-- review:begin jp-lt-20261225-iron-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Iron を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT00298441](https://clinicaltrials.gov/study/NCT00298441) | Efficacy of Intravenous Iron Administration in Hemodialysis Patients | Phase 4 | Completed | 50 | Midorigaoka Clinic • Kumamoto University Hospital | 2005-06 – 2007-03 |
| [NCT03645863](https://clinicaltrials.gov/study/NCT03645863) | Effects of Iron Supplements on the Pharmacokinetics of MT-6548 | Phase 3 | Completed | 61 | Research site | 2018-08-27 – 2018-09-30 |
| [NCT02829320](https://clinicaltrials.gov/study/NCT02829320) | Efficacy and Safety Study of GSK1278863 in Japanese Hemodialysis Subjects With Anemia Associated With Chronic Kidney Disease Who Are Not Taking Erythr… | Phase 3 | Completed | 28 | GSK Investigational Site | 2016-08-08 – 2017-10-17 |
| [NCT01380548](https://clinicaltrials.gov/study/NCT01380548) | Effects of 5-Aminolevulinic Acid on Iron Deficiency Anemia | N/A | Completed | 135 | Hiroshima University | 2011-06 – 2012-12 |
| [NCT03013439](https://clinicaltrials.gov/study/NCT03013439) | Dose-escalation Trial of the Safety, Pharmacokinetics, and Pharmacodynamics of Iron Isomaltoside (Monofer®) | Phase 1 | Completed | 24 | Ikebukuro | 2017-01-06 – 2017-06-04 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 5 件のうち 5 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-iron-1 -->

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

<!-- review:begin jp-lf-20261225-iron-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Iron のデータには医薬品コードが 7 件あり、うち有効が 7 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠５０ｍｇ「ＮＩＧ」 鉄５０ｍｇ | 1 |
| 規格・剤形 | 錠５０ｍｇ「サワイ」 鉄５０ｍｇ | 1 |
| 規格・剤形 | 錠５０ｍｇ「ＪＧ」 鉄５０ｍｇ | 1 |
| 規格・剤形 | シロップ５％ | 1 |
| 規格・剤形 | 錠 | 1 |
| 規格・剤形 | 錠５０ｍｇ「ツルハラ」 鉄５０ｍｇ | 1 |
| 規格・剤形 | 錠５０ｍｇ 鉄５０ｍｇ | 1 |
| 単剤／配合剤 | 単剤 | 7 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 7 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-iron-1 -->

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
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 7 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 5 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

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

