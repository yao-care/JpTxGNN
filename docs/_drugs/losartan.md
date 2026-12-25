---
layout: default
title: Losartan
parent: 中エビデンスレベル
nav_order: 196
evidence_level: L4
indication_count: 7
last_modified_at: 2026-11-24
description: "Losartan：予測新適応症は悪性高血圧性腎疾患 (Malignant Hypertensive Renal Disease)（エビデンスレベル L4）。既存適応症：高血圧症、糖尿病性腎症"
monitor_inn: "Losartan"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "Braddock syndrome", "Prinzmetal angina", "autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome", "brain small vessel disease 1 with or without ocular anomalies"]
---

# Losartan
{: .fs-9 }

エビデンスレベル: **L4** | 予測適応症: **7** 件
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

## ロサルタン：高血圧症・糖尿病性腎症から悪性高血圧性腎疾患へ
{: .text-alpha }

## 一言要約

ロサルタンはアンジオテンシンII受容体拮抗薬（ARB）で、元々高血圧症と糖尿病性腎症の治療に使用されていました。
TxGNN モデルは**悪性高血圧性腎疾患 (Malignant Hypertensive Renal Disease)** に有効である可能性を予測していますが、この疾患に関する臨床試験は登録されておらず、裏付けは動物実験の**文献 1 編**のみです。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 高血圧症、糖尿病性腎症 |
| 予測新規適応症 | 悪性高血圧性腎疾患 (Malignant Hypertensive Renal Disease) |
| TxGNN 予測スコア | 0.9973 |
| エビデンスレベル | L4 |
| 日本市販状況 | 販売中（有効な承認 19 件以上） |
| 承認番号数 | 20 件以上 |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Losartan の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「アンジオテンシンII［アンジオテンシン変換酵素（ACE、キニナーゼII）が触媒する反応によりアンジオテンシンIから生成される］は強力な血管収縮物質であり、レニン・アンジオテンシン系の主要な血管作動性ホルモンであって、高血圧の病態生理における重要な構成要素である。アンジオテンシンIIはまた、副腎皮質によるアルドステロン分泌を刺激する。[…] ロサルタン及びその主要活性代謝物は、多くの組織（例：血管平滑筋、副腎）に存在するAT 1受容体へのアンジオテンシンIIの結合を選択的に遮断することにより、アンジオテンシンIIの血管収縮作用及びアルドステロン分泌作用を遮断する。」英語原文："Angiotensin II [formed from angiotensin I in a reaction catalyzed by angiotensin converting enzyme (ACE, kininase II)] is a potent vasoconstrictor, the primary vasoactive hormone of the renin-angiotensin system, and an important component in the pathophysiology of hypertension. It also stimulates aldosterone secretion by the adrenal cortex. […] Losartan and its principal active metabolite block the vasoconstrictor and aldosterone-secreting effects of angiotensin II by selectively blocking the binding of angiotensin II to the AT 1 receptor found in many tissues, (e.g., vascular smooth muscle, adrenal gland)."（[DailyMed: Losartan Potassium 50 Mg (losartan potassium) prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=498f26a1-5030-4f9b-9599-07d50e912d41)、版 2026-09-15、参照日 2026-11-19）。ただしロサルタンは AT1 受容体を遮断する ARB として知られています。この作用により、アンジオテンシンII が引き起こす NF-κB の活性化や腎血管の障害が抑えられると考えられます。

高血圧症と悪性高血圧性腎疾患は、どちらもレニン・アンジオテンシン系の過剰な活性化が関わる点で共通しています。悪性高血圧性腎硬化症のラットモデルでも、アンジオテンシンII と NF-κB 系の関与が報告されています。そのため、機序的には適用できる可能性があります。

ただし、この裏付けは前臨床研究に限られ、ヒトでの有効性を示すデータはありません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [30809002](https://pubmed.ncbi.nlm.nih.gov/30809002/) | 2019 | 動物実験 | Hypertension Research | 悪性高血圧性腎硬化症のラットモデルで、アンジオテンシンII と NF-κB 系が病態に関与することを検討 |

<!-- review:begin jp-lt-20261225-losartan-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Losartan を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT01198496](https://clinicaltrials.gov/study/NCT01198496) | Recurrent Stroke Prevention Clinical Outcome Study | Phase 4 | Unknown | 5000 | Jichi Medical Univercity | 2010-10 – 2019-12 |
| [NCT00198562](https://clinicaltrials.gov/study/NCT00198562) | Hypertension Control Based on Home Blood Pressure | Phase 4 | Unknown | 2600 | National Cardiovascular Center | 2000-04 – 2012-03 |
| [NCT00795847](https://clinicaltrials.gov/study/NCT00795847) | Morning Hypertension and Preminent Therapy Study | Phase 4 | Completed | 216 | Cardio-vascular Medicine, Kurume University | 2008-11 – 2010-11 |
| [NCT00492128](https://clinicaltrials.gov/study/NCT00492128) | Kanagawa Combination Anti-hypertensive Therapy (K-CAT) | Phase 4 | Completed | 196 | Yokohama City University Graduate School of Medicine | 2007-09 – 2010-08 |
| [NCT00670787](https://clinicaltrials.gov/study/NCT00670787) | Combination Pill of Losartan Potassium and Hydrochlorothiazide for Improvement of Medication Compliance Trial | Phase 3 | Completed | 207 | Department of Medicine and Clinical Science, Kyushu University | 2008-06 – 2011-02 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 5 件のうち 5 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-losartan-1 -->

## 日本市販情報

主な承認を以下に示します。

<!-- review:begin jp-lic-20261106-losartan-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「日本では、ロサルタンの承認 20 件はすべて承認整理済みで、現在販売中のものはありません。承認適応症のテキストが登録されている主な承認を以下に示します。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-losartan-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622152501 | ロサルタンカリウム錠５０ｍｇ「ＺＥ」 | 有効 |
| 622168701 | ロサルタンカリウム錠５０ｍｇ「サワイ」 | 有効 |
| 622174701 | ロサルタンカリウム錠５０ｍｇ「ＤＫ」 | 有効 |
| 622174801 | ロサルタンカリウム錠１００ｍｇ「ＤＫ」 | 有効 |
| 622156801 | ロサルタンカリウム錠１００ｍｇ「ＴＣＫ」 | 薬価削除（2026-03-31） |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-losartan-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Losartan のデータには医薬品コードが 20 件あり、うち有効が 19 件、薬価基準から削除済みが 1 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠５０ｍｇ「ＺＥ」 | 1 |
| 規格・剤形 | 錠５０ｍｇ「サワイ」 | 1 |
| 規格・剤形 | 錠５０ｍｇ「ＤＫ」 | 1 |
| 規格・剤形 | 錠１００ｍｇ「ＤＫ」 | 1 |
| 規格・剤形 | 錠２５ｍｇ「アメル」 | 1 |
| 規格・剤形 | 錠２５ｍｇ「ＹＤ」 | 1 |
| 規格・剤形 | 錠 | 1 |
| 規格・剤形 | 錠５０ｍｇ「サンド」 | 1 |
| 規格・剤形 | ほか 11 種類 | 11 |
| 単剤／配合剤 | 単剤 | 19 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 19 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-losartan-1 -->

## 安全性に関する考慮事項

- **禁忌に関連する疾患（知識グラフ上の情報、添付文書の記載ではありません）**：膵炎、肝疾患、胆嚢疾患、全身性エリテマトーデス、カリウム欠乏症、糖尿病、糖尿病性ケトアシドーシス、低血圧性障害、無尿、痛風、高カルシウム血症、腎動脈閉塞、腎機能障害などが挙げられています。
- **薬物相互作用**：計 100 件が確認されています。重要度が高い（Major）ものは、クエン酸カリウムと炭酸水素カリウムで、高カリウム血症のリスクに注意が必要です。中等度（Moderate）のものには、副腎皮質ステロイド（ヒドロコルチゾン、デキサメタゾン、ベタメタゾン、ブデソニド、トリアムシノロン）、SGLT2 阻害薬（カナグリフロジン、ダパグリフロジン、エンパグリフロジン）、インスリン製剤、アスピリン、モルヒネ、ブプロピオン、アプレピタントなどがあります。
- **留意点**：添付文書の警告・禁忌の情報は取得できていないため、添付文書で確認してください。ロサルタン投与後の一過性無尿を報告した症例もあるため、腎機能が低下している患者では特に注意が必要です。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 予測スコアは高いものの、臨床試験がなく、文献も動物実験 1 編にとどまります（L4）。
- 添付文書上の警告・禁忌が未確認のため、安全性の評価に進めません。
- 悪性高血圧は管理が難しい緊急性の高い病態であり、有効性が検証されていない段階での適用は慎重に判断する必要があります。

**進める場合に必要なもの：**
- 添付文書（PMDA）の警告・禁忌の取得と解析
- 詳細な作用機序データの補完
- 悪性高血圧性腎障害に対するヒトでの観察研究や臨床試験の調査
- 腎機能障害のある患者でのリスク評価と、高カリウム血症を含む相互作用の管理計画

<!-- review:begin jp-lic-20261106-losartan-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「腎機能障害のある患者でのリスク評価と、高カリウム血症を含む相互作用の管理計画／日本では現在販売中の承認がないため、再利用を進める場合の薬事上の位置づけの確認」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-losartan-2 -->

---

**参考（他の予測候補）**：予測順位 2 位以下には、肺高血圧症、脳小血管病などがあります。いずれも臨床試験での確認は不十分で、エビデンスレベルは L4〜L5 です。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本では、ロサルタンの承認 20 件はすべて承認整理済みで、現在販売中のものはありません」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「日本では現在販売中の承認がないため、再利用を進める場合の薬事上の位置づけの確認」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Losartan Potassium 50 Mg (losartan potassium) prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=498f26a1-5030-4f9b-9599-07d50e912d41) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 19 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 5 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ニューロタン

**販売名（規格別）**：ニューロタン錠100mg、ニューロタン錠25mg、ニューロタン錠50mg、ロサルタンK錠100mg、ロサルタンK錠25mg、ロサルタンK錠50mg、ロサルタンカリウム100mg錠、ロサルタンカリウム25mg錠、ロサルタンカリウム50mg錠、ロサルタンカリウム錠100mg、ロサルタンカリウム錠25mg、ロサルタンカリウム錠50mg

**配合剤（この成分を含む）**：プレミネント配合錠HD、プレミネント配合錠LD、ロサルタンカリウム・ヒドロクロロチアジドHD錠、ロサルヒド配合錠HD、ロサルヒド配合錠LD
<!-- brand-names:end -->

