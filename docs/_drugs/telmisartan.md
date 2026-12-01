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

