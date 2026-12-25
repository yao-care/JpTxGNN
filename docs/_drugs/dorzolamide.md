---
layout: default
title: Dorzolamide
parent: モデル予測のみ
nav_order: 117
evidence_level: L5
indication_count: 7
monitor_inn: "dorzolamide"
predicted_indications: ["hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "alopecia", "diffuse alopecia areata", "congestive heart failure", "acute pulmonary heart disease", "respiratory failure"]
last_modified_at: 2026-12-01
description: "Dorzolamide：予測新適応症は頭皮の単純性乏毛症 (hypotrichosis simplex of the scalp)（エビデンスレベル L5）。薬価基準の品目：2 件（現在収載 2 件）"
---

# Dorzolamide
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

## ドルゾラミド：炭酸脱水酵素阻害薬 → 頭皮の単純性乏毛症 (hypotrichosis simplex of the scalp)
{: .text-alpha }

## 一言要約

ドルゾラミドは炭酸脱水酵素を阻害する点眼薬です。
TxGNN モデルは**頭皮の単純性乏毛症 (hypotrichosis simplex of the scalp)** に有効である可能性を予測していますが、この予測を支持する臨床試験や文献はなく、**エビデンスはモデル予測のみ**です。

---

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 他の緑内障治療薬で効果不十分な場合の緑内障、高眼圧症（併用療法） |
| 予測新規適応症 | 頭皮の単純性乏毛症 (hypotrichosis simplex of the scalp) |
| TxGNN 予測スコア | 0.9995 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 2 件／全 2 件） |
| 承認番号数 | 2 件（有効 2 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-dorzolamide-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（トルソプト点眼液0.5％）の効能又は効果は「他の緑内障治療薬で効果不十分な場合の緑内障、高眼圧症（併用療法）」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：トルソプト点眼液0.5％ 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00045289、2022年4月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00045289)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-dorzolamide-1 -->

---

## この予測が妥当かどうか

米国 FDA が承認した Dorzolamide の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「炭酸脱水酵素（CA）は、眼を含む体内の多くの組織に存在する酵素である。CAは二酸化炭素の水和及び炭酸の脱水を伴う可逆反応を触媒する。[…] ドルゾラミド塩酸塩点眼液は、ヒト炭酸脱水酵素IIの阻害薬であるドルゾラミド塩酸塩を含有する。」英語原文："Carbonic anhydrase (CA) is an enzyme found in many tissues of the body including the eye. It catalyzes the reversible reaction involving the hydration of carbon dioxide and the dehydration of carbonic acid. […] Dorzolamide hydrochloride ophthalmic solution contains dorzolamide hydrochloride, an inhibitor of human carbonic anhydrase II."（[DailyMed: Dorzolamide Hydrochloride Ophthalmic Solution (dorzolamide hydrochloride) prescribing information, Micro Labs Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4698e4e1-c5f6-4db1-9328-74464a85afea)、版 2026-11-14、参照日 2026-11-19）。ドルゾラミドは炭酸脱水酵素（CA1、CA7、CA12、CA14 など）を標的とする薬理作用が確認されています。点眼液として使用される薬剤で、全身への曝露は少ないと考えられます。

一方、頭皮の単純性乏毛症は毛包の遺伝性疾患です。炭酸脱水酵素の阻害と毛包生物学との間に、現時点で明確な機序的関連は見当たりません。この予測は TxGNN モデルの出力のみに基づいており、機序面の裏付けはありません。

そのため、本予測は仮説の段階にとどまります。評価を進めるには、機序の検証と前臨床データが必要です。

---

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

---

## 文献エビデンス

現在、関連する文献はありません。

---

<!-- review:begin jp-lt-20261225-dorzolamide-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Dorzolamide を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT02325518](https://clinicaltrials.gov/study/NCT02325518) | Comparison of Intraocular Pressure (IOP)-Lowering Efficacy and Safety of AZORGA® Ophthalmic Suspension and COSOPT® Ophthalmic Solution | Phase 4 | Completed | 218 | Contact Alcon Japan Ltd. for Trial Locations | 2014-12 – 2015-12 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 1 件のうち 1 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-dorzolamide-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 660432003 | トルソプト点眼液１％ | 有効 |
| 660432002 | トルソプト点眼液０．５％ | 有効 |

<!-- licenses:end -->

---

<!-- review:begin jp-lf-20261225-dorzolamide-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Dorzolamide のデータには医薬品コードが 2 件あり、うち有効が 2 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 液１％ | 1 |
| 規格・剤形 | 液０．５％ | 1 |
| 単剤／配合剤 | 単剤 | 2 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 2 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-dorzolamide-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：薬理学的な標的として炭酸脱水酵素 1、7、12、14 が確認されています。薬物間の相互作用として具体的に記載できる情報はありません。

その他の安全性情報については添付文書を参照してください。

---

## 結論と次のステップ

**決定：Hold**

**理由：**
- 予測を支持する臨床試験・文献がなく、炭酸脱水酵素阻害と毛包生物学との間にも機序的な関連が見当たらないため、現時点では TxGNN の予測のみが根拠です。

**進める場合に必要なもの：**
- 添付文書の警告・禁忌情報の取得と確認
- 詳細な作用機序データ（MOA）の整備
- 炭酸脱水酵素と毛包の関連を検討する前臨床研究
- 点眼薬から頭皮への適用に向けた投与経路・剤形の検討

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Dorzolamide Hydrochloride Ophthalmic Solution (dorzolamide hydrochloride) prescribing information, Micro Labs Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4698e4e1-c5f6-4db1-9328-74464a85afea) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→他の緑内障治療薬で効果不十分な場合の緑内障、高眼圧症（併用療法）… | 訂正 | [添付文書（効能又は効果）：トルソプト点眼液0.5％ 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00045289、2022年4月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00045289)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 2 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 1 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：トルソプト

**販売名（規格別）**：トルソプト点眼液0.5%、トルソプト点眼液1%

**配合剤（この成分を含む）**：コソプト配合点眼液、ドルモロール配合点眼液
<!-- brand-names:end -->

