---
layout: default
title: Bisoprolol
parent: モデル予測のみ
nav_order: 59
evidence_level: L5
indication_count: 4
monitor_inn: "Bisoprolol"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "Braddock syndrome"]
last_modified_at: 2026-12-08
description: "Bisoprolol：予測新適応症は悪性高血圧性腎疾患 (malignant hypertensive renal disease)（エビデンスレベル L5）。薬価基準の品目：28 件以上"
---

# Bisoprolol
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

## ビソプロロール：β1遮断薬 → 悪性高血圧性腎疾患 (malignant hypertensive renal disease)
{: .text-alpha }

## 一言要約

ビソプロロールは心臓選択性の高いβ1遮断薬で、日本で市販されています。
TxGNN モデルは**悪性高血圧性腎疾患 (malignant hypertensive renal disease)** に有効である可能性を予測しています。
ただし、この疾患を直接検討した臨床試験や文献は現時点でなく、**モデル予測のみ**の段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 内服：本態性高血圧症（軽症〜中等症）、狭心症、心室性期外収縮、虚血性心疾患又は拡張型心筋症に基づく慢性心不全、頻脈性心房細動（錠0.625mgは慢性心不全のみ）／貼付：本態性高血圧症（軽症〜中等症）、頻脈性心房細動（2mgは頻脈性心房細動のみ） |
| 予測新規適応症 | 悪性高血圧性腎疾患 (malignant hypertensive renal disease) |
| TxGNN 予測スコア | 0.9994 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 26 件以上） |
| 承認番号数 | 28 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-bisoprolol-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（メインテート錠0.625mg、ビソノテープ2mg）の効能又は効果は「内服：本態性高血圧症（軽症〜中等症）、狭心症、心室性期外収縮、虚血性心疾患又は拡張型心筋症に基づく慢性心不全、頻脈性心房細動（錠0.625mgは慢性心不全のみ）／貼付：本態性高血圧症（軽症〜中等症）、頻脈性心房細動（2mgは頻脈性心房細動のみ）」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：メインテート錠0.625mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00060634、2026年9月 改訂（第4版 D14））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00060634)；[添付文書（効能又は効果）：ビソノテープ2mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00067882、2025年8月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00067882)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-bisoprolol-1 -->

## この予測が妥当である理由

米国 FDA が承認した Bisoprolol の添付文書（Prescribing Information）の「Clinical Pharmacology」の項によると（非公式訳）、「ビソプロロールフマル酸塩は、治療用量範囲において有意な膜安定化作用又は内因性交感神経刺激作用を有しないbeta 1 選択的（心臓選択的）アドレナリン受容体遮断薬である。しかしながら、心臓選択性は絶対的なものではなく、高用量（≥ 20 mg）では、ビソプロロールフマル酸塩は主に気管支及び血管の筋層に存在するbeta 2 アドレナリン受容体も阻害する。したがって、選択性を維持するためには最小有効量を使用することが重要である。」英語原文："BISOPROLOL FUMARATE is a beta 1 -selective (cardioselective) adrenoceptor blocking agent without significant membrane stabilizing activity or intrinsic sympathomimetic activity in its therapeutic dosage range. Cardioselectivity is not absolute, however, and at higher doses (≥ 20 mg) bisoprolol fumarate also inhibits beta 2 -adrenoceptors, chiefly located in the bronchial and vascular musculature; to retain selectivity it is therefore important to use the lowest effective dose."（[DailyMed: bisoprolol fumarate prescribing information, ANI Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6517d564-ea55-4084-a8ab-34fea548c24e)、版 2026-11-11、参照日 2026-11-19）。ビソプロロールはβ1アドレナリン受容体を選択的に遮断する薬剤として知られています。

β1遮断はレニン・アンジオテンシン系の活性化と血圧を下げる方向に働きます。そのため、重度の高血圧に伴う腎障害の進行を抑える可能性があると考えられます。

ただしこの関連はあくまで理論上のものです。今回まとめたデータには、この疾患を直接検討した試験や論文は含まれていません。薬物と疾患の類似性に関する評価も未実施です。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

<!-- review:begin jp-lt-20261225-bisoprolol-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Bisoprolol を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT01243827](https://clinicaltrials.gov/study/NCT01243827) | Comparison of Effect of cARvedilol Compared To bISoprolol on cenTral Pulse Pressure in Hypertension (ARTIST) Study | Phase 4 | Unknown | 200 | Iwakuni City Medical Center | 2010-11 – 2013-04 |
| [NCT02137733](https://clinicaltrials.gov/study/NCT02137733) | The Cardiac Insufficiency BIsoprolol Study in Japanese Patients With Chronic Heart Failure (CIBIS-J) | N/A | Unknown | 220 | Banbuntane Hotokukai Hospital • Chukyo Hospital • Nagoya City University Hospital ほか 107 施設 | 2013-06 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 2 件のうち 2 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-bisoprolol-1 -->

## 日本市販情報

日本では単剤の承認が複数あり、市販中です。主な承認は以下のとおりです。

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620256101 | メインテート錠２．５ｍｇ | 有効 |
| 670256101 | メインテート錠２．５ｍｇ（選） | 有効 |
| 620001875 | ビソプロロールフマル酸塩５ｍｇ錠 | 有効 |
| 621400001 | ビソプロロールフマル酸塩錠５ｍｇ「トーワ」 | 有効 |
| 621399501 | ビソプロロールフマル酸塩錠２．５ｍｇ「サンド」 | 薬価削除（2026-09-30、後継コード 622719200） |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

承認記録は一部のみの可能性があり、上記は主要なものに限っています。上表の品目はいずれも経口錠です。

<!-- review:begin jp-lic-20261124b-bisoprolol-1 -->

> **確認による訂正（2026-11-24）**：元の記載は「剤形はすべて経口錠です。」でした。訂正：医薬品マスター（薬価基準収載品目）には、経口錠のほか、ビソプロロールの貼付剤（ビソノテープ２ｍｇ・４ｍｇ・８ｍｇ）も収載されています。上表の品目はいずれも経口錠です。出典：[医薬品マスター（全件ファイル y_ALL20261112.zip）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261124b-bisoprolol-1 -->

<!-- review:begin jp-lf-20261225-bisoprolol-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Bisoprolol のデータには医薬品コードが 28 件あり、うち有効が 26 件、薬価基準から削除済みが 2 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠 | 3 |
| 規格・剤形 | 錠０．６２５ｍｇ「トーワ」 | 1 |
| 規格・剤形 | 錠２．５ｍｇ「ＪＧ」 | 1 |
| 規格・剤形 | 錠５ｍｇ「ＤＳＥＰ」 | 1 |
| 規格・剤形 | 錠５ｍｇ「日新」 | 1 |
| 規格・剤形 | 錠５ｍｇ「日医工」 | 1 |
| 規格・剤形 | 錠５ｍｇ「トーワ」 | 1 |
| 規格・剤形 | 錠５ｍｇ「サワイ」 | 1 |
| 規格・剤形 | ほか 16 種類 | 16 |
| 単剤／配合剤 | 単剤 | 26 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 26 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-bisoprolol-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：相互作用データを照会した結果、100 件が該当しました。主なものは次のとおりです。
  - 中等度：エピネフリン、副腎皮質ステロイド（ヒドロコルチゾン、デキサメタゾン、ベタメタゾン、トリアムシノロン、ブデソニド）、抗コリン薬（アトロピン、ヒヨスチアミン、メスコポラミン）、ブプロピオン、モルヒネ、アセトヘキサミド、各種カルシウム塩
  - 軽度：アセチルサリチル酸、水酸化アルミニウム、アタパルジャイト

警告・禁忌の詳細については、添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測スコアは高いものの、悪性高血圧性腎疾患を直接検討した臨床試験・文献がなく、エビデンスはモデル予測のみ (L5) です。作用機序データと添付文書の警告・禁忌情報も未整備のため、現時点では保留が妥当です。

**進める場合に必要なもの：**
- 添付文書（PMDA）の警告・禁忌情報の取得と整理
- 詳細な薬物作用機序データ（MOA）の補充
- 悪性高血圧性腎疾患に対する前臨床研究や観察研究の文献調査
- 重度腎障害・高血圧緊急症の患者を対象とした安全性評価計画の検討

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: bisoprolol fumarate prescribing information, ANI Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6517d564-ea55-4084-a8ab-34fea548c24e) |
| 2026-11-24 | 訂正：ビソプロロールの剤形は経口錠だけではない（貼付剤もある） | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター（全件ファイル y_ALL20261112.zip）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→内服：本態性高血圧症（軽症〜中等症）、狭心症、心室性期外収縮、虚血性心疾患又は拡張型心筋症… | 訂正 | [添付文書（効能又は効果）：メインテート錠0.625mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00060634、2026年9月 改訂（第4版 D14））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00060634)；[添付文書（効能又は効果）：ビソノテープ2mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00067882、2025年8月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00067882)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 26 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 2 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ビソノ、メインテート

**販売名（規格別）**：ビソノテープ2mg、ビソノテープ4mg、ビソノテープ8mg、ビソプロロールフマル酸塩0.625mg錠、ビソプロロールフマル酸塩2.5mg錠、ビソプロロールフマル酸塩5mg錠、ビソプロロールフマル酸塩錠0.625mg、ビソプロロールフマル酸塩錠2.5mg、ビソプロロールフマル酸塩錠5mg、メインテート錠0.625mg、メインテート錠2.5mg、メインテート錠5mg
<!-- brand-names:end -->

