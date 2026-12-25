---
layout: default
title: Amlodipine
parent: モデル予測のみ
nav_order: 24
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-08
description: "Amlodipine：予測新適応症は脳幹梗塞 (Brain Stem Infarction)（エビデンスレベル L5）。既存適応症：高血圧症、狭心症"
monitor_inn: "Amlodipine"
predicted_indications: ["brain stem infarction", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "malignant hypertensive renal disease", "cerebral artery occlusion", "Braddock syndrome", "MRI defined brain infarct", "ABri amyloidosis", "intracerebral hemorrhage"]
---

# Amlodipine
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **9** 件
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

## アムロジピン：血圧降下薬・血管拡張薬から脳幹梗塞へ
{: .text-alpha }

## 一言要約

アムロジピンはジヒドロピリジン系のカルシウムチャネル遮断薬で、日本では血圧降下薬・血管拡張薬として承認されています（最新の件数と状態はクイック概要と日本市販情報の表にあります）。
TxGNN モデルは**脳幹梗塞 (Brain Stem Infarction)** に有効である可能性を予測しています（スコア 0.9994）。
ただし、この適応症を直接支持する臨床試験・文献は **0 件**で、現時点ではモデル予測のみです。

<!-- review:begin jp-lic-20261201p-amlodipine-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では血圧降下薬・血管拡張薬として承認されていました。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201p-amlodipine-1 -->

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 高血圧症、狭心症 |
| 予測新規適応症 | 脳幹梗塞 (Brain Stem Infarction) |
| TxGNN 予測スコア | 0.9994 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 18 件以上） |
| 承認番号数 | 23 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201o-amlodipine-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／血圧降下薬、血管拡張薬、カルシウムチャネル遮断薬」でした。訂正：添付文書（アムロジピン錠2.5mg「杏林」）の効能・効果は「高血圧症、狭心症」です。「血圧降下薬、血管拡張薬、カルシウムチャネル遮断薬」は効能・効果ではなく薬効分類の名称（KEGG の薬効分類）です（2026-12-01 確認）。出典：[添付文書（効能または効果）：アムロジピン錠2.5mg「杏林」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00072131）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00072131)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-amlodipine-1 -->

## この予測が妥当である理由

米国 FDA が承認した Amlodipine の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「アムロジピンはジヒドロピリジン系カルシウム拮抗薬（カルシウムイオン拮抗薬またはスローチャネル遮断薬）であり、血管平滑筋および心筋へのカルシウムイオンの膜貫通流入を阻害する。実験データから、アムロジピンはジヒドロピリジン結合部位および非ジヒドロピリジン結合部位の両方に結合することが示唆されている。」英語原文："Amlodipine is a dihydropyridine calcium antagonist (calcium ion antagonist or slow-channel blocker) that inhibits the transmembrane influx of calcium ions into vascular smooth muscle and cardiac muscle. Experimental data suggest that amlodipine binds to both dihydropyridine and nondihydropyridine binding sites."（[DailyMed: Sdamlo (amlodipine) prescribing information, Pangea Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=886a7f97-60a4-4206-a6c7-5206069ed487)、版 2026-09-28、参照日 2026-11-19）。既知の情報によると、アムロジピンは L型カルシウムチャネルを遮断して血管平滑筋を弛緩させ、末梢血管抵抗と血圧を下げます。高血圧はこの機序でコントロールされ、脳血管イベントの主要な危険因子でもあります。

血圧管理は脳卒中の予防・再発抑制の中心的な戦略です。そのため、血圧降下作用により脳血管リスクを下げる可能性は、機序的にもっともらしいと考えられます。

ただし、脳幹梗塞に対する直接の試験・文献はなく、この関連づけは TxGNN の予測に基づく仮説の段階です。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

## 他の予測候補の状況（参考）

今回のデータには、脳幹梗塞より根拠が充実した予測候補もあります。

| 予測適応症 | TxGNN スコア | エビデンスレベル | 主な根拠 |
|-----------|-------------|-----------------|---------|
| 脳内出血 (Intracerebral Hemorrhage) | 0.9979 | L2 | 完了した Phase 3 試験 [NCT02699645](https://clinicaltrials.gov/study/NCT02699645)（TRIDENT、1,671 例）と RCT 論文 [42019018](https://pubmed.ncbi.nlm.nih.gov/42019018/)。いずれもアムロジピンを含む低用量 3 剤配合錠の効果で、単剤の効果ではありません |
| 脳動脈閉塞 (Cerebral Artery Occlusion) | 0.9989 | L4 | 動物の虚血モデルで梗塞サイズ縮小の報告あり。臨床試験は少数例で中止 |
| 肺高血圧症（低酸素・肺疾患に伴うもの） | 0.9991 | L5 | 前臨床研究のみ。換気血流比を悪化させる懸念あり |

<!-- review:begin jp-lt-20261225-amlodipine-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Amlodipine を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT00454662](https://clinicaltrials.gov/study/NCT00454662) | Combination of OLMesartan and CCB or Low Dose Diuretics in High Risk Elderly Hypertensive Patients Study (COLM-Study) | Phase 4 | Completed | 5141 | COLM-Study Data Center | 2007-04 – 2011-09 |
| [NCT01198496](https://clinicaltrials.gov/study/NCT01198496) | Recurrent Stroke Prevention Clinical Outcome Study | Phase 4 | Unknown | 5000 | Jichi Medical Univercity | 2010-10 – 2019-12 |
| [NCT00198562](https://clinicaltrials.gov/study/NCT00198562) | Hypertension Control Based on Home Blood Pressure | Phase 4 | Unknown | 2600 | National Cardiovascular Center | 2000-04 – 2012-03 |
| [NCT00129233](https://clinicaltrials.gov/study/NCT00129233) | Comparison of Valsartan With Amlodipine in Hypertensive Patients With Glucose Intolerance | Phase 4 | Completed | 1150 | Department of Cardiology, Nagoya University Graduate School of Medicine | 2004-10 – 2013-04 |
| [NCT00134160](https://clinicaltrials.gov/study/NCT00134160) | OlmeSartan and Calcium Antagonists Randomized (OSCAR) Study | Phase 4 | Completed | 1000 | Department of Cardiovascular Medicine Graduate School of Medical Science Kumamoto University • OSCAR-Study Data Center | 2005-08 – 2010-05 |
| [NCT01518855](https://clinicaltrials.gov/study/NCT01518855) | Controlled Release Nifedipine and Valsartan Combination Therapy in Patients With Essential Hypertension | Phase 4 | Completed | 514 | Hiroshima • Sapporo • Setagaya-ku ほか 1 施設 | 2004-03 – 2005-04 |
| [NCT00294567](https://clinicaltrials.gov/study/NCT00294567) | Azelnidipine Anti-Coronary Atherosclerotic Trial in Hypertensive Patients by Serial Volumetric IVUS Analysis(ALPS-J) | Phase 4 | Completed | 199 | Department of Cardiology, Juntendo University School of Medicine | 2005-12 – 2011-01 |
| [NCT00492128](https://clinicaltrials.gov/study/NCT00492128) | Kanagawa Combination Anti-hypertensive Therapy (K-CAT) | Phase 4 | Completed | 196 | Yokohama City University Graduate School of Medicine | 2007-09 – 2010-08 |
| [NCT00202618](https://clinicaltrials.gov/study/NCT00202618) | Rationale and Design for Shiga Microalbuminuria Reduction Trial | Phase 4 | Unknown | 160 | Shiga University of Medical Science | 2003-12 – 2006-06 |
| [NCT02996916](https://clinicaltrials.gov/study/NCT02996916) | Efficacy of Olmesartan on Cerebral Glucose Metabolism, Vascular Inflammation and Adipose Tissue | Phase 4 | Unknown | 100 | Kurume University Hospital | 2015-12 – 2020-12 |
| [NCT00509470](https://clinicaltrials.gov/study/NCT00509470) | Evaluation of Effect of Combination With Telmisartan and Hydrochlorothiazide in Hypertensives Uncontrolled on Amlodipine | Phase 4 | Completed | 75 | Department of Nephrology and Endocrinology, University of Tokyo Graduate School of Medicine | 2007-07 – 2012-10 |
| [NCT00425373](https://clinicaltrials.gov/study/NCT00425373) | Efficacy and Safety of Valsartan and Amlodipine in Patients With Essential Hypertension | Phase 2/3 | Completed | 1474 | Novartis Pharmaceuticals | 2006-11 – 2008-03 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 31 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-amlodipine-1 -->

## 日本市販情報

件数と状態はクイック概要と下表のとおりです。主な承認は次のとおりです。

<!-- review:begin jp-lic-20261201s-amlodipine-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では現在販売されており、有効な承認は 20 件あります。主な承認は次のとおりです。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-amlodipine-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 612170709 | ノルバスク錠２．５ｍｇ | 有効 |
| 672170710 | ノルバスク錠５ｍｇ（選） | 薬価削除（2026-03-31） |
| 620007831 | アムロジピン錠２．５ｍｇ「科研」 | 有効 |
| 622143001 | アムロジピン錠１０ｍｇ「トーワ」 | 有効 |
| 621852402 | アムロジピン錠５ｍｇ「ＤＳＥＰ」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-amlodipine-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Amlodipine のデータには医薬品コードが 23 件あり、うち有効が 18 件、薬価基準から削除済みが 5 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠ＨＤ「ＥＥ」 | 1 |
| 規格・剤形 | 錠２．５ｍｇ「科研」 | 1 |
| 規格・剤形 | 錠１０ｍｇ「トーワ」 | 1 |
| 規格・剤形 | 錠２．５ｍｇ「明治」 | 1 |
| 規格・剤形 | 錠５ｍｇ「あすか」 | 1 |
| 規格・剤形 | 錠５ｍｇ「ＤＳＥＰ」 | 1 |
| 規格・剤形 | 錠ＬＤ「ツルハラ」 | 1 |
| 規格・剤形 | 錠２．５ｍｇ「ＹＤ」 | 1 |
| 規格・剤形 | ほか 10 種類 | 10 |
| 単剤／配合剤 | 単剤 | 11 |
| 単剤／配合剤 | 配合剤 | 7 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 18 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-amlodipine-1 -->

## 安全性に関する考慮事項

添付文書の警告・禁忌の情報は、今回のデータには含まれていません。詳細は添付文書を参照してください。

- **知識グラフ上の禁忌関連疾患**（添付文書ではなく TxGNN の知識グラフ由来）：肝不全・肝疾患、腎疾患、膵炎、胆嚢疾患、甲状腺機能低下症、血管性浮腫（遺伝性を含む）、全身性エリテマトーデス、ミオパチー、糖尿病（糖尿病性ケトアシドーシスを含む）、好中球減少症、無顆粒球症、低血圧性疾患、副甲状腺機能亢進症など。
- **薬物相互作用**：100 件の相互作用が確認され、提示された上位はいずれも中等度です。代表例は次のとおりです。
  - ステロイド（ヒドロコルチゾン、ベタメタゾン、ブデソニド、デキサメタゾン）
  - アプレピタント
  - アスピリン
  - クラリスロマイシン
  - ブプロピオン
  - 各種カルシウム製剤
  - SGLT2 阻害薬（カナグリフロジン、ダパグリフロジン）
  - クロトリマゾール

## 結論と次のステップ

**決定：Hold**

**理由：**
脳幹梗塞については臨床試験・文献が一件もなく、モデル予測のみ（L5）のため、進める根拠がありません。日本での件数と状態はクイック概要と日本市販情報の表にあります。一方、脳内出血では完了した Phase 3 試験があり、再評価の候補になります。ただしその結果は配合錠の効果であり、アムロジピン単剤の効果ではありません。

<!-- review:begin jp-lic-20261201s-amlodipine-2 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では現在販売されており、有効な承認は 20 件あります。一方、」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-amlodipine-2 -->

**進める場合に必要なもの：**
- 脳幹梗塞に関する前臨床・臨床研究の文献調査
- 詳細な作用機序データ（MOA）の補充
- 添付文書（PMDA）からの警告・禁忌情報の取得と安全性評価
- 脳内出血など根拠の強い候補について、配合錠の結果から単剤の寄与を切り分ける解析

<!-- review:begin jp-lic-20261106-amlodipine-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「脳内出血など根拠の強い候補について、配合錠の結果から単剤の寄与を切り分ける解析／日本で有効な承認がない現状を踏まえた、販売・承認面の確認」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-amlodipine-1 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本で有効な承認がない現状を踏まえた、販売・承認面の確認」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Sdamlo (amlodipine) prescribing information, Pangea Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=886a7f97-60a4-4206-a6c7-5206069ed487) |
| 2026-12-01 | 「日本では現在販売されており、有効な承認は 20 件あります。主な承認は次のと…」→件数と状態はクイック概要と下表のとおりです。主な承認は次のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 「日本では現在販売されており、有効な承認は 20 件あります。一方、」→日本での件数と状態はクイック概要と日本市販情報の表にあります。一方、 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 「承認されていました」→承認されています（件数と状態はクイック概要と表） | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：血圧降下薬、血管拡張薬、カルシウムチャネル遮断薬→高血圧症、狭心症 | 訂正 | [添付文書（効能または効果）：アムロジピン錠2.5mg「杏林」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00072131）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00072131)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：血圧降下薬、血管拡張薬、カルシウムチャネル遮断薬→高血圧症、狭心症 | 訂正 | [添付文書（効能または効果）：アムロジピン錠2.5mg「杏林」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00072131）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00072131)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 18 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 12 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：アムロジン、ノルバスク

**販売名（規格別）**：アムロジピンOD錠10mg、アムロジピンOD錠2.5mg、アムロジピンOD錠5mg、アムロジピンベシル酸塩10mg口腔内崩壊錠、アムロジピンベシル酸塩10mg錠、アムロジピンベシル酸塩2.5mg口腔内崩壊錠、アムロジピンベシル酸塩2.5mg錠、アムロジピンベシル酸塩5mg口腔内崩壊錠、アムロジピンベシル酸塩5mg錠、アムロジピン錠10mg、アムロジピン錠2.5mg、アムロジピン錠5mg、アムロジンOD錠10mg、アムロジンOD錠2.5mg、アムロジンOD錠5mg、アムロジン錠10mg、アムロジン錠2.5mg、アムロジン錠5mg、ノルバスクOD錠10mg、ノルバスクOD錠2.5mg、ノルバスクOD錠5mg、ノルバスク錠10mg、ノルバスク錠2.5mg、ノルバスク錠5mg

**配合剤（この成分を含む）**：アイミクス配合錠HD、アイミクス配合錠LD、アマルエット配合錠1番、アマルエット配合錠2番、アマルエット配合錠3番、アマルエット配合錠4番、アムバロ配合OD錠、アムバロ配合錠、アムロジピンベシル酸塩・アトルバスタチンカルシウム2番錠、アムロジピンベシル酸塩・アトルバスタチンカルシウム3番錠、アムロジピンベシル酸塩・アトルバスタチンカルシウム4番錠、イルアミクス配合錠HD、イルアミクス配合錠LD、イルベサルタン・アムロジピンベシル酸塩HD錠、イルベサルタン・アムロジピンベシル酸塩LD錠、エックスフォージ配合OD錠、エックスフォージ配合錠、カデュエット配合錠1番、カデュエット配合錠2番、カデュエット配合錠3番、カデュエット配合錠4番、カムシア配合錠HD、カムシア配合錠LD、ザクラス配合錠HD、ザクラス配合錠LD、ジルムロ配合OD錠HD、ジルムロ配合OD錠LD、ジルムロ配合錠HD、ジルムロ配合錠LD、テラムロ配合錠AP、テラムロ配合錠BP、テルミサルタン・アムロジピンベシル酸塩AP錠、テルミサルタン・アムロジピンベシル酸塩BP錠、ミカムロ配合錠AP、ミカムロ配合錠BP、ユニシア配合錠HD、ユニシア配合錠LD
<!-- brand-names:end -->

