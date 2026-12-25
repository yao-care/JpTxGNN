---
layout: default
title: Telmisartan
parent: モデル予測のみ
nav_order: 298
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Telmisartan：予測新適応症はPrinzmetal 狭心症 (Prinzmetal angina)（エビデンスレベル L5）。既存適応症：高血圧症（血圧降下薬、アンジオテンシンII受容体拮抗薬）"
monitor_inn: "Telmisartan"
predicted_indications: ["Prinzmetal angina", "brain stem infarction", "ABri amyloidosis", "cerebral artery occlusion", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "malignant hypertensive renal disease", "intracerebral hemorrhage", "Braddock syndrome"]
---

# Telmisartan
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

## テルミサルタン：高血圧症から Prinzmetal 狭心症へ
{: .text-alpha }

## 一言要約

テルミサルタンはアンジオテンシンII受容体拮抗薬（ARB）で、元々高血圧症の治療に使用されていました。
TxGNN モデルは **Prinzmetal 狭心症 (Prinzmetal angina)** に有効である可能性を予測していますが、この疾患について現時点で裏付けとなる臨床試験や文献はなく、**モデル予測のみ**の段階です。
なお、予測順位 4 位の脳動脈閉塞と 9 位の脳出血には一定のエビデンスがあるため、補足情報として後述します。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 高血圧症（血圧降下薬、アンジオテンシンII受容体拮抗薬） |
| 予測新規適応症 | Prinzmetal 狭心症 (Prinzmetal angina) |
| TxGNN 予測スコア | 0.9998 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 18 件以上） |
| 承認番号数 | 20 件以上 |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Telmisartan の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「アンジオテンシンIIは、アンジオテンシン変換酵素(ACE、キニナーゼII)が触媒する反応によりアンジオテンシンIから生成される。アンジオテンシンIIはレニン-アンジオテンシン系の主要な昇圧物質であり、その作用には血管収縮、アルドステロンの合成及び分泌の刺激、心臓刺激、並びに腎におけるナトリウム再吸収が含まれる。[…] テルミサルタンは、血管平滑筋や副腎など多くの組織において、アンジオテンシンIIのAT1受容体への結合を選択的に遮断することにより、アンジオテンシンIIの血管収縮作用及びアルドステロン分泌作用を遮断する。」英語原文："Angiotensin II is formed from angiotensin I in a reaction catalyzed by angiotensin-converting enzyme (ACE, kininase II). Angiotensin II is the principal pressor agent of the reninangiotensin system, with effects that include vasoconstriction, stimulation of synthesis and release of aldosterone, cardiac stimulation, and renal reabsorption of sodium. […] Telmisartan blocks the vasoconstrictor and aldosterone-secreting effects of angiotensin II by selectively blocking the binding of angiotensin II to the AT 1 receptor in many tissues, such as vascular smooth muscle and the adrenal gland."（[DailyMed: telmisartan prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=56a72ddf-c2a2-45ce-91b1-1fcfbff52c10)、版 2026-11-02、参照日 2026-11-19）。既知の情報によると、テルミサルタンは AT1 受容体を遮断する ARB であり、PPAR-γ 部分作動薬としての活性も持つとされています。高血圧症での有効性は確立しています。

血管の緊張を和らげる作用により、血管攣縮性の疾患である Prinzmetal 狭心症にも機序的に適用できる可能性があります。ただし、これは仮説の段階です。この疾患について臨床試験や文献は提供されておらず、根拠は TxGNN の予測のみです。

## 臨床試験・文献エビデンス（Prinzmetal 狭心症）

現在、関連する臨床試験の登録および関連する文献はありません。

## 参考：エビデンスのある他の予測適応症

上位 10 件の予測のうち、実際の研究が確認できたのは次の 2 疾患です。

### 脳出血（予測 9 位、スコア 0.9993、エビデンスレベル L2）

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT02699645](https://clinicaltrials.gov/study/NCT02699645) | Phase 3 | 完了 | 1671 | 脳出血既往患者で、テルミサルタンを含む低用量 3 剤配合錠による強化降圧が再発性脳卒中を減らすかを検証 |
| [NCT03783754](https://clinicaltrials.gov/study/NCT03783754) | NA | 中止 | 4 | TRIDENT の MRI サブスタディ。被験者が少なく有効性の評価は困難 |
| [NCT03785067](https://clinicaltrials.gov/study/NCT03785067) | Phase 3 | 中止 | 1 | TRIDENT の認知機能サブスタディ。有効性データなし |

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [42019018](https://pubmed.ncbi.nlm.nih.gov/42019018/) | 2026 | RCT | N Engl J Med | 脳出血後の低用量 3 剤配合錠の効果を検討 |
| [34994269](https://pubmed.ncbi.nlm.nih.gov/34994269/) | 2022 | RCT（試験デザイン） | Int J Stroke | TRIDENT 試験の rationale と設計 |
| [17538008](https://pubmed.ncbi.nlm.nih.gov/17538008/) | 2007 | 動物研究 | J Pharmacol Exp Ther | AT1 遮断が脳出血ラットで細胞死・炎症・酸化ストレスを軽減 |

臨床エビデンスは 3 剤配合錠としての結果であり、テルミサルタン単剤の効果を示すものではありません。

### 脳動脈閉塞（予測 4 位、スコア 0.9995、エビデンスレベル L4）

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT01075698](https://clinicaltrials.gov/study/NCT01075698) | Phase 4 | 完了 | 1228 | 高リスク高血圧患者での心血管疾患予防。閉塞の治療そのものは対象外 |

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [19604102](https://pubmed.ncbi.nlm.nih.gov/19604102/) | 2009 | 動物研究 | J Neurotrauma | ラット脳梗塞モデルで梗塞体積を縮小 |
| [20498620](https://pubmed.ncbi.nlm.nih.gov/20498620/) | 2010 | 動物研究 | J Hypertens | 糖尿病マウスで PPAR-γ 活性化を介し虚血性脳障害を予防 |
| [21901125](https://pubmed.ncbi.nlm.nih.gov/21901125/) | 2011 | 動物研究 | PLoS One | ラット脳卒中モデルでラミプリルとの比較・併用を検討 |

こちらは動物実験が中心で、ヒトでの直接的な裏付けはありません。

<!-- review:begin jp-lt-20261225-telmisartan-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Telmisartan を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT01075698](https://clinicaltrials.gov/study/NCT01075698) | A Trial of Telmisartan Prevention of Cardiovascular Disease | Phase 4 | Completed | 1228 | Department of Cardiovascular Clinical and Translational Research, Kumamoto University Hospital | 2009-07 – 2016-03 |
| [NCT00153088](https://clinicaltrials.gov/study/NCT00153088) | INNOVATION Study - Telmisartan (Micardis) in Incipient Diabetic Nephropathy | Phase 4 | Completed | 527 | Boehringer Ingelheim Investigational Site | 2003-01 – 2005-11 |
| [NCT00509470](https://clinicaltrials.gov/study/NCT00509470) | Evaluation of Effect of Combination With Telmisartan and Hydrochlorothiazide in Hypertensives Uncontrolled on Amlodipine | Phase 4 | Completed | 75 | Department of Nephrology and Endocrinology, University of Tokyo Graduate School of Medicine | 2007-07 – 2012-10 |
| [NCT02079805](https://clinicaltrials.gov/study/NCT02079805) | A Study to Explore the Effects of Azilsartan Compared to Telmisartan on Insulin Resistance of Patients With Essential Hypertension on Type 2 Diabetes… | Phase 4 | Completed | 33 | Kyoto | 2014-06 – 2016-04 |
| [NCT00558064](https://clinicaltrials.gov/study/NCT00558064) | Filtered Trial for Amlodipine Non-responder | Phase 3 | Completed | 531 | 1235.13.037 Boehringer Ingelheim Investigational Site • 1235.13.023 Boehringer Ingelheim Investigational Site • 1235.13.021 Boehringer Ingelheim Investigational Site ほか 38 施設 | 2007-10 |
| [NCT00550953](https://clinicaltrials.gov/study/NCT00550953) | Filtered Trial for Telmisartan 40mg Non-responder | Phase 3 | Completed | 314 | 1235.14.002 Boehringer Ingelheim Investigational Site • 1235.14.003 Boehringer Ingelheim Investigational Site • 1235.14.005 Boehringer Ingelheim Investigational Site ほか 2 施設 | 2007-10 |
| [NCT01975246](https://clinicaltrials.gov/study/NCT01975246) | Add-on to Micamlo BP Trial | Phase 3 | Completed | 309 | 1348.1.015 Boehringer Ingelheim Investigational Site • 1348.1.006 Boehringer Ingelheim Investigational Site • 1348.1.002 Boehringer Ingelheim Investigational Site ほか 27 施設 | 2013-11 – 2014-07 |
| [NCT01286558](https://clinicaltrials.gov/study/NCT01286558) | Comparison in Japan T80/A5 (Telmisartan 80 mg and Amlodipine 5 mg) and T40/A5 (Telmisartan 40 mg and Amlodipine 5 mg) | Phase 3 | Completed | 225 | 1235.37.01 Boehringer Ingelheim Investigational Site • 1235.37.07 Boehringer Ingelheim Investigational Site • 1235.37.08 Boehringer Ingelheim Investigational Site ほか 5 施設 | 2011-01 |
| [NCT00144222](https://clinicaltrials.gov/study/NCT00144222) | Combination of Telmisartan 40 mg Plus Hydrochlorothiazide (HCTZ) 12.5 mg vs. Telmisartan 40 mg Alone in Patients With Essential Hypertension Who Fail… | Phase 3 | Completed | 218 | Boehringer Ingelheim Investigational Site | 2005-01 – 2005-08 |
| [NCT00326768](https://clinicaltrials.gov/study/NCT00326768) | Trial of Telmisartan 80 mg/HCTZ 12.5 mg and Telmisartan 40 mg/HCTZ 12.5 mg in Patients With Hypertension | Phase 3 | Completed | 184 | Boehringer Ingelheim Investigational Site | 2006-05 – 2007-08 |
| [NCT01222520](https://clinicaltrials.gov/study/NCT01222520) | Telmisartan 80mg Non-responder Trial | Phase 3 | Completed | 174 | 1235.36.01 Boehringer Ingelheim Investigational Site • 1235.36.04 Boehringer Ingelheim Investigational Site • 1235.36.02 Boehringer Ingelheim Investigational Site ほか 1 施設 | 2010-10 |
| [NCT01911780](https://clinicaltrials.gov/study/NCT01911780) | Compare Efficacy and Safety of Telmisartan/Hydrochlorothiazide With Telmisartan/Hydrochlorothiazide Plus Amlodipine | Phase 3 | Completed | 132 | 1348.2.020 Boehringer Ingelheim Investigational Site • 1348.2.008 Boehringer Ingelheim Investigational Site • 1348.2.018 Boehringer Ingelheim Investigational Site ほか 14 施設 | 2013-07 – 2015-01 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 18 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-telmisartan-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620002430 | ミカルディス錠４０ｍｇ | 有効 |
| 621999101 | ミカルディス錠８０ｍｇ | 有効 |
| 622558401 | テルミサルタン錠４０ｍｇ「サワイ」 | 有効 |
| 622569001 | テルミサルタン錠８０ｍｇ「日医工」 | 有効 |
| 622570501 | テルミサルタン錠２０ｍｇ「ニプロ」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lic-20261201s-telmisartan-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「20 件の承認が有効で、現在販売されています。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-telmisartan-1 -->

<!-- review:begin jp-lf-20261225-telmisartan-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Telmisartan のデータには医薬品コードが 20 件あり、うち有効が 18 件、薬価基準から削除済みが 2 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠２０ｍｇ「ニプロ」 | 1 |
| 規格・剤形 | 錠ＡＰ「ＮＩＧ」 | 1 |
| 規格・剤形 | 錠８０ｍｇ「ＹＤ」 | 1 |
| 規格・剤形 | 錠ＢＰ「ＤＳＥＰ」 | 1 |
| 規格・剤形 | 錠８０ｍｇ | 1 |
| 規格・剤形 | 錠２０ｍｇ「ＤＳＥＰ」 | 1 |
| 規格・剤形 | 錠４０ｍｇ「サワイ」 | 1 |
| 規格・剤形 | 錠８０ｍｇ「ＦＦＰ」 | 1 |
| 規格・剤形 | ほか 10 種類 | 10 |
| 単剤／配合剤 | 単剤 | 16 |
| 単剤／配合剤 | 配合剤 | 2 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 18 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-telmisartan-1 -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連疾患**：肝不全、腎疾患、無尿、膵炎、胆汁うっ滞、糖尿病（糖尿病性ケトアシドーシス含む）、低血圧、痛風、カリウム欠乏症、高カルシウム血症、腎動脈閉塞などが挙げられています（添付文書の記載ではなく、知識グラフ由来の情報です）。
- **薬物相互作用**：100 件が確認されています。主要（Major）なものは**クエン酸カリウム**と**炭酸水素カリウム**で、高カリウム血症のリスクに注意が必要です。中等度のものには、ステロイド（ヒドロコルチゾン、デキサメタゾンなど）、アセチルサリチル酸、SGLT2 阻害薬（カナグリフロジン、ダパグリフロジン、エンパグリフロジン）、インスリン、エキセナチド、モルヒネ、ブプロピオンなどがあります。

添付文書の警告・禁忌については、正式な確認が必要です。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 第 1 位の Prinzmetal 狭心症は、臨床試験・文献ともになく、TxGNN のスコアだけが根拠です。

<!-- review:begin jp-lic-20261106-telmisartan-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「第 1 位の Prinzmetal 狭心症は、臨床試験・文献ともになく、TxGNN のスコアだけが根拠です。／現在有効な日本の承認がない点と、添付文書の警告・禁忌が未確認である点も、先に進めない要因です。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-telmisartan-1 -->

**進める場合に必要なもの：**
- Prinzmetal 狭心症に関する文献調査（血管攣縮に対する ARB の知見）と、前臨床・小規模臨床の検討
- PMDA 添付文書の警告・禁忌の取得と確認
- 詳細な作用機序データ（MOA）の補充
- 開発・供給体制の確認
- エビデンスが比較的充実している脳出血（TRIDENT 試験の結果の精査）を、優先的な評価候補として検討

<!-- review:begin jp-lic-20261106-telmisartan-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「日本での承認整理済みの状況を踏まえた、開発・供給体制の確認」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-telmisartan-2 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「現在有効な日本の承認がない点と、添付文書の警告・禁忌が未確認である点も、先に進めない要因です」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「日本での承認整理済みの状況を踏まえた」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: telmisartan prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=56a72ddf-c2a2-45ce-91b1-1fcfbff52c10) |
| 2026-12-01 | 「20 件の承認が有効で、現在販売されています。」→（削除） | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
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

**商品名**：ミカルディス

**販売名（規格別）**：テルミサルタン20mg口腔内崩壊錠、テルミサルタン20mg錠、テルミサルタン40mg口腔内崩壊錠、テルミサルタン40mg錠、テルミサルタン80mg錠、テルミサルタンOD錠20mg、テルミサルタンOD錠40mg、テルミサルタン錠20mg、テルミサルタン錠40mg、テルミサルタン錠80mg、ミカルディス錠20mg、ミカルディス錠40mg、ミカルディス錠80mg

**配合剤（この成分を含む）**：テラムロ配合錠AP、テラムロ配合錠BP、テルチア配合錠AP、テルチア配合錠BP、テルミサルタン・アムロジピンベシル酸塩AP錠、テルミサルタン・アムロジピンベシル酸塩BP錠、テルミサルタン・ヒドロクロロチアジドAP錠、テルミサルタン・ヒドロクロロチアジドBP錠、ミカムロ配合錠AP、ミカムロ配合錠BP、ミコンビ配合錠AP、ミコンビ配合錠BP
<!-- brand-names:end -->

