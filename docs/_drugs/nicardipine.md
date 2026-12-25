---
layout: default
title: Nicardipine
parent: モデル予測のみ
nav_order: 220
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
description: "Nicardipine：予測新適応症は原因不明の多因子性肺高血圧症 (pulmonary hypertension with unclear multifactorial me…（エビデンスレベル L5）。既存適応症：高血圧性緊急症、急性心不全、本態性高血圧症"
monitor_inn: "Nicardipine"
predicted_indications: ["pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "malignant hypertensive renal disease", "Braddock syndrome"]
---

# Nicardipine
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

## ニカルジピン：高血圧性緊急症・急性心不全・本態性高血圧症から原因不明の多因子性肺高血圧症へ
{: .text-alpha }

## 一言要約

ニカルジピンはカルシウムチャネル遮断薬（血管拡張薬）で、元々高血圧性緊急症、急性心不全、本態性高血圧症の治療に使用されていました。
TxGNN モデルは**原因不明の多因子性肺高血圧症 (pulmonary hypertension with unclear multifactorial mechanism)** に有効である可能性を予測していますが、この適応症に直接関連する臨床試験・文献は見つかっていません。
現時点の根拠はモデル予測のみ（**臨床試験 0 件、文献 0 編**）です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 高血圧性緊急症、急性心不全、本態性高血圧症 |
| 予測新規適応症 | 原因不明の多因子性肺高血圧症 (pulmonary hypertension with unclear multifactorial mechanism) |
| TxGNN 予測スコア | 0.9926 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 19 件／全 20 件） |
| 承認番号数 | 20 件（有効 19 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Nicardipine の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「ニカルジピンは、血清カルシウム濃度を変化させることなく、心筋及び平滑筋へのカルシウムイオンの膜貫通流入を阻害する。心筋及び血管平滑筋の収縮過程は、特異的なイオンチャネルを介した細胞外カルシウムイオンのこれらの細胞内への移動に依存している。」英語原文："Nicardipine inhibits the transmembrane influx of calcium ions into cardiac muscle and smooth muscle without changing serum calcium concentrations. The contractile processes of cardiac muscle and vascular smooth muscle are dependent upon the movement of extracellular calcium ions into these cells through specific ion channels."（[DailyMed: Nicardipine Hydrochloride In Sodium Chloride (nicardipine hydrochloride) prescribing information, WG Critical Care, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9ffe6b6f-b8bc-413f-9bec-7639e9d71d3d)、版 2026-07-31、参照日 2026-11-19）。既知の情報によると、ニカルジピンはジヒドロピリジン系の L 型カルシウムチャネル遮断薬で、血管平滑筋を弛緩させて血管抵抗を下げます。

肺高血圧症は肺血管の緊張と抵抗の上昇を特徴とするため、血管拡張作用という点で既存適応症（高血圧）と理論上の接点があります。ただし、これは機序からの推測であり、肺高血圧症に対する直接的な裏付けはありません。

注意点として、全身性の血管拡張は肺疾患で換気血流のバランスを悪化させる可能性があります。この予測は仮説段階にとどまります。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

予測上位の疾患（原因不明の多因子性肺高血圧症）に直接紐づく文献はありません。参考として、近縁の「肺疾患・低酸素に伴う肺高血圧症」（予測順位 2 位）で抽出された文献のうち、関連性のあるものを示します。いずれも肺高血圧症に対する臨床的有効性を示すものではありません。

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [3132192](https://pubmed.ncbi.nlm.nih.gov/3132192/) | 1988 | 動物実験 | British Journal of Anaesthesia | イヌの開胸モデルで、ニカルジピンの局所的な低酸素性肺血管収縮への影響を検討 |
| [19035721](https://pubmed.ncbi.nlm.nih.gov/19035721/) | 2008 | コホート | Journal of Neurosurgery | 急性脳疾患に伴う高血圧緊急症で、静注ニカルジピンの脳組織酸素分圧への影響を評価 |
| [14751848](https://pubmed.ncbi.nlm.nih.gov/14751848/) | 2004 | 基礎研究 | Am J Physiol Lung Cell Mol Physiol | ラット肺小動脈での 5-HT 誘発カルシウム流入の機序を検討（肺高血圧症との関連） |
| [2693295](https://pubmed.ncbi.nlm.nih.gov/2693295/) | 1989 | Review | Fundamental & Clinical Pharmacology | カルシウム拮抗薬の中枢神経系への作用（脳虚血・低酸素での使用）を概説 |

<!-- review:begin jp-lt-20261225-nicardipine-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Nicardipine を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT01176565](https://clinicaltrials.gov/study/NCT01176565) | Antihypertensive Treatment of Acute Cerebral Hemorrhage-II | Phase 3 | Terminated | 1000 | Nagoya Medical Center • Nakamura Memorial Hospital • Saiseikai Yokohamashi Tobu Hospital ほか 13 施設 | 2011-05-15 – 2016-03-08 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 1 件のうち 1 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-nicardipine-1 -->

## 日本市販情報

件数と状態はクイック概要と下表のとおりです。以下は主な承認です。

<!-- review:begin jp-lic-20261201s-nicardipine-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「承認20件のうち19件が現在有効です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-nicardipine-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 621402901 | ニカルジピン塩酸塩注射液１０ｍｇ「日医工」 １０ｍＬ | 有効 |
| 620303501 | ニカルジピン塩酸塩注射液１０ｍｇ「サワイ」 １０ｍＬ | 有効 |
| 610454081 | ペルジピン錠２０ｍｇ | 有効 |
| 620349302 | ニカルジピン塩酸塩錠２０ｍｇ「ツルハラ」 | 有効 |
| 622010502 | ニカルジピン塩酸塩注射液２５ｍｇ「サワイ」 ２５ｍＬ | 有効 |

上表はデータ上の 20 件のうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-nicardipine-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Nicardipine のデータには医薬品コードが 20 件あり、うち有効が 19 件、薬価基準から削除済みが 1 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 注射液 | 3 |
| 規格・剤形 | 注射液１０ｍｇ「日医工」 １０ｍＬ | 1 |
| 規格・剤形 | 注射液２ｍｇ「日医工」 ２ｍＬ | 1 |
| 規格・剤形 | 注射液１０ｍｇ「サワイ」 １０ｍＬ | 1 |
| 規格・剤形 | 錠２０ｍｇ | 1 |
| 規格・剤形 | 錠２０ｍｇ「ツルハラ」 | 1 |
| 規格・剤形 | 注射液２ｍｇ「サワイ」 ２ｍＬ | 1 |
| 規格・剤形 | 注射液２５ｍｇ「サワイ」 ２５ｍＬ | 1 |
| 規格・剤形 | ほか 9 種類 | 9 |
| 単剤／配合剤 | 単剤 | 19 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 19 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-nicardipine-1 -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連疾患**（添付文書の記載ではなく、TxGNN の知識グラフに基づく）：肝疾患、胆嚢疾患、低血圧性疾患、腎機能障害、脳出血、脳梗塞、脳血管障害、脳動脈閉塞、脳幹梗塞、虚血性脳卒中の感受性
- **薬物相互作用**（100 件を検出、主なもの）：
  - 重大（Major）：ドラセトロン
  - 中等度（Moderate）：ヒドロコルチゾン、ブプロピオン、アプレピタント、モルヒネ、アセチルサリチル酸、デキサメタゾン、シメチジン、ミコナゾール、硫酸マグネシウム、SGLT2 阻害薬（カナグリフロジン、ダパグリフロジン、エンパグリフロジン）など

添付文書の警告・禁忌の情報は取得できていないため、PMDA の添付文書で確認してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
根拠は TxGNN の予測のみ（L5）で、この適応症に対する臨床試験も文献もありません。また、日本では販売されており、有効な承認がありますが（薬価基準から削除済みのものもあり、件数はクイック概要を参照）、添付文書の安全性情報は未取得です。機序上の仮説はありますが、全身性血管拡張が肺の換気血流バランスを悪化させる懸念もあります。

<!-- review:begin jp-lic-20261117-nicardipine-1 -->

> **確認による訂正（2026-11-17）**：元の記載は「承認12件のうち12件が有効ですが、」でした。訂正：医薬品マスター（薬価基準収載品目）の 2026-11-12 全件ファイルでは、次の承認が経過措置期間満了などにより薬価基準から削除されています（670454081（廃止年月日 2026-03-31））。薬価基準からの削除は承認の取消しを意味するものではなく、承認状況はこのデータでは確認できません。出典：[医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx)。

<!-- review:end jp-lic-20261117-nicardipine-1 -->

**進める場合に必要なもの：**
- PMDA 添付文書の警告・禁忌の取得と確認（現在の最優先課題）
- 詳細な作用機序データ（DrugBank など）の補完
- 肺高血圧症に対する前臨床・臨床データの体系的な文献調査
- 肺血行動態への影響（肺血管抵抗、換気血流比）の評価

<!-- review:begin jp-lic-20261106-nicardipine-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「肺血行動態への影響（肺血管抵抗、換気血流比）の評価／日本で承認が取消されている経緯と、現在の供給状況の確認」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-nicardipine-1 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本で承認が取消されている経緯と、現在の供給状況の確認」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-17 | 訂正：承認の件数・状態を医薬品マスターの最新収載状況に合わせました | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Nicardipine Hydrochloride In Sodium Chloride (nicardipine hydrochloride) prescribing information, WG Critical Care, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9ffe6b6f-b8bc-413f-9bec-7639e9d71d3d) |
| 2026-12-01 | 「承認20件のうち19件が現在有効です。」→件数と状態はクイック概要と下表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 19 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 1 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ペルジピン

**販売名（規格別）**：ニカルジピン塩酸塩10mg10mL注射液、ニカルジピン塩酸塩2mg2mL注射液、ニカルジピン塩酸塩注射液10mg 10mL、ニカルジピン塩酸塩注射液25mg 25mL、ニカルジピン塩酸塩注射液2mg 2mL、ニカルジピン塩酸塩錠10mg、ニカルジピン塩酸塩錠20mg、ペルジピン錠20mg
<!-- brand-names:end -->

