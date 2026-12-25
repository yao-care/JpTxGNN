---
layout: default
title: Empagliflozin
parent: モデル予測のみ
nav_order: 108
evidence_level: L5
indication_count: 3
monitor_inn: "Empagliflozin"
predicted_indications: ["focal stiff limb syndrome", "classic stiff person syndrome", "opsismodysplasia"]
last_modified_at: 2026-11-24
description: "Empagliflozin：予測新適応症はfocal stiff limb syndrome（局所性スティフ・リム症候群）（エビデンスレベル L5）。既存適応症：2 型糖尿病"
---

# Empagliflozin
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **3** 件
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

## エンパグリフロジン：2型糖尿病から focal stiff limb syndrome へ
{: .text-alpha }

## 一言要約

エンパグリフロジンは SGLT2 阻害薬で、元々 2 型糖尿病の治療に使用されていました。
TxGNN モデルは **focal stiff limb syndrome（局所性スティフ・リム症候群）** に有効である可能性を予測していますが、関連する臨床試験も文献も見つかっておらず、**モデル予測のみ**の段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 2 型糖尿病 |
| 予測新規適応症 | focal stiff limb syndrome（局所性スティフ・リム症候群） |
| TxGNN 予測スコア | 0.9906 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 2 件／全 2 件） |
| 承認番号数 | 2 件（有効 2 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

エンパグリフロジンは SGLT2 阻害薬で、腎臓でのグルコース再吸収を抑えて血糖を下げます。米国 FDA が承認した Empagliflozin の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「エンパグリフロジンは、糸球体ろ液から循環血中へのグルコース再吸収を担う主要なトランスポーターであるSGLT2の阻害薬である。SGLT2を阻害することにより、エンパグリフロジンはろ過されたグルコースの腎再吸収を減少させるとともにグルコースの腎閾値を低下させ、それにより尿中グルコース排泄を増加させる。」英語原文："Empagliflozin is an inhibitor of SGLT2, the predominant transporter responsible for reabsorption of glucose from the glomerular filtrate back into the circulation. By inhibiting SGLT2, empagliflozin reduces renal reabsorption of filtered glucose and lowers the renal threshold for glucose, and thereby increases urinary glucose excretion."（[DailyMed: Jardiance (empagliflozin) prescribing information, Boehringer Ingelheim Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=faf3dd6a-9cd0-39c2-0d2e-232cb3f67565)、版 2026-11-10、参照日 2026-11-19）。

focal stiff limb syndrome は、スティフパーソン症候群の仲間に属する自己免疫関連の疾患です。糖尿病や SGLT2 阻害との間に、確立した機序上のつながりは見当たりません。既存適応症との類似性の評価も未実施です。この予測は TxGNN のスコアのみに基づいており、妥当性を裏付ける根拠は現時点でありません。

同じスコア帯で、次の疾患も予測されています。

| 順位 | 予測疾患 | TxGNN スコア | エビデンスレベル |
|------|---------|-------------|----------------|
| 2 | classic stiff person syndrome（古典的スティフパーソン症候群） | 0.9906 | L5 |
| 3 | opsismodysplasia（オプシスモ異形成症） | 0.9903 | L5 |

いずれも機序的な裏付けはなく、臨床試験・文献もありません。

<!-- review:begin jp-lt-20261225-empagliflozin-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Empagliflozin を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT02589639](https://clinicaltrials.gov/study/NCT02589639) | Efficacy and Safety Study of Empagliflozin as add-on to Insulin in Japanese Patients With Type 2 Diabetes Mellitus | Phase 4 | Completed | 269 | Nakayama Clinic • Kashiwa City Hospital • Kunisaki Makoto Clinic ほか 45 施設 | 2015-10-28 – 2018-01-05 |
| [NCT03050229](https://clinicaltrials.gov/study/NCT03050229) | SGLT-2i and ARB Combination Therapy in Patients With T2DM and Nocturnal Hypertension (SACRA Study) | Phase 4 | Completed | 174 | Fukuoka University Chikushi Hospital • Kotake Hospital • Onga Hospital ほか 9 施設 | 2017-01 – 2018-03 |
| [NCT04531462](https://clinicaltrials.gov/study/NCT04531462) | A Study to Test How Well Empagliflozin Works in Japanese People With Type 2 Diabetes Who Are Older Than 65 Years | Phase 4 | Completed | 129 | Meitetsu Hospital • Chubu Rosai Hospital • Daido Hospital ほか 15 施設 | 2020-10-05 – 2022-08-26 |
| [NCT02589626](https://clinicaltrials.gov/study/NCT02589626) | Long-term Safety and Efficacy of Empagliflozin as Add on to GLP-1 RA | Phase 4 | Completed | 65 | Kunisaki Makoto Clinic • Seino I.M. Clinic, Fukushima, I.M. • Nippon Kokan Fukuyama Hospital ほか 13 施設 | 2015-10-29 – 2017-06-02 |
| [NCT07064473](https://clinicaltrials.gov/study/NCT07064473) | EASi-PROTKT™ - A Study to Test Vicadrostat (BI 690517) Taken Together With Empagliflozin in People With Type 2 Diabetes, High Blood Pressure, and Card… | Phase 3 | Recruiting | 11800 | Kariya Toyota General Hospital • Kasugai Municipal Hospital • Japan Community Healthcare Organization Chukyo Hospital ほか 77 施設 | 2025-07-22 – 2029-12-21 |
| [NCT06531824](https://clinicaltrials.gov/study/NCT06531824) | EASi-KIDNEY™ (The Studies of Heart & Kidney Protection With BI 690517 in Combination With Empagliflozin) | Phase 3 | Active Not Recruiting | 8371 | Asahikawa Medical University Hospital • Chiba University Hospital • University of Yamanashi Hospital ほか 22 施設 | 2024-08-30 – 2026-12-31 |
| [NCT01131676](https://clinicaltrials.gov/study/NCT01131676) | BI 10773 (Empagliflozin) Cardiovascular Outcome Event Trial in Type 2 Diabetes Mellitus Patients (EMPA-REG OUTCOME). | Phase 3 | Completed | 7064 | 1245.25.81008 Boehringer Ingelheim Investigational Site • 1245.25.81010 Boehringer Ingelheim Investigational Site • 1245.25.81002 Boehringer Ingelheim Investigational Site ほか 11 施設 | 2010-07 – 2015-04 |
| [NCT06424288](https://clinicaltrials.gov/study/NCT06424288) | A Study to Test Whether Vicadrostat in Combination With Empagliflozin Helps People With Heart Failure | Phase 3 | Recruiting | 6712 | Kasugai Municipal Hospital • Azumino Red Cross Hospital • Chiba Heart Clinic ほか 51 施設 | 2024-06-17 – 2028-05-22 |
| [NCT03594110](https://clinicaltrials.gov/study/NCT03594110) | EMPA-KIDNEY (The Study of Heart and Kidney Protection With Empagliflozin) | Phase 3 | Completed | 6609 | Aichi Medical University Hospital • Chubu Rosai Hospital • Fukui Prefectural Hospital ほか 22 施設 | 2019-01-31 – 2024-07-02 |
| [NCT04509674](https://clinicaltrials.gov/study/NCT04509674) | EMPACT-MI: A Study to Test Whether Empagliflozin Can Lower the Risk of Heart Failure and Death in People Who Had a Heart Attack (Myocardial Infarction… | Phase 3 | Completed | 6522 | Kasugai Municipal Hospital • Toyota Memorial Hospital • Chibanishi General Hospital ほか 26 施設 | 2020-12-16 – 2023-11-05 |
| [NCT03057951](https://clinicaltrials.gov/study/NCT03057951) | EMPagliflozin outcomE tRial in Patients With chrOnic heaRt Failure With Preserved Ejection Fraction (EMPEROR-Preserved) | Phase 3 | Completed | 5988 | Kasugai Municipal Hospital • Japanese Red Cross Nagoya Daini Hospital • Chiba Heart Clinic ほか 62 施設 | 2017-03-02 – 2021-04-26 |
| [NCT06935370](https://clinicaltrials.gov/study/NCT06935370) | A Study to Test Whether Vicadrostat (BI 690517) in Combination With Empagliflozin Helps People With Heart Failure and a Weak Pumping Function of the L… | Phase 3 | Recruiting | 4200 | Hyogo Prefectural Amagasaki General Medical Center • Asahi General Hospital • Fukuokaken Saiseikai Futsukaichi Hospital ほか 55 施設 | 2025-05-20 – 2029-02-22 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 32 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-empagliflozin-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622401301 | ジャディアンス錠２５ｍｇ | 有効 |
| 622401201 | ジャディアンス錠１０ｍｇ | 有効 |

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-empagliflozin-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Empagliflozin のデータには医薬品コードが 2 件あり、うち有効が 2 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠２５ｍｇ | 1 |
| 規格・剤形 | 錠１０ｍｇ | 1 |
| 単剤／配合剤 | 単剤 | 2 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 2 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-empagliflozin-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：相互作用は 100 件が検出されました。主なものは次のとおりです。
  - 中等度：フェニレフリン、アセブトロール、アセタゾラミド、ホルモテロール、プソイドエフェドリン、ニフェジピン、エピネフリン、エチニルエストラジオール、ヒドロコルチゾン、サルブタモール、エタノール、フロセミドなど
  - 軽度：ヒドロコルチゾン（外用）、アルクロメタゾン（外用）

薬物相互作用以外の警告・禁忌については、添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 根拠は TxGNN の予測スコアのみで、臨床試験も文献もなく、機序的な関連も確認できません。
- 安全性に関する添付文書情報も確認できていません。

<!-- review:begin jp-lic-20261031-empagliflozin-1 -->

> **確認による訂正（2026-10-31）**：元の記載は「日本での承認は取消済みのみで、安全性に関する添付文書情報も確認できていません。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-10-31）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261031-empagliflozin-1 -->

**進める場合に必要なもの：**
- 作用機序（MOA）データの取得
- PMDA 添付文書の警告・禁忌情報の取得と確認
- スティフパーソン症候群スペクトラムと SGLT2 阻害との機序的関連を示す前臨床・文献的根拠の調査
- 投与経路や用量の適合性の評価

<!-- review:begin jp-lic-20261106-empagliflozin-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「投与経路や用量の適合性の評価／日本での承認状況（取消の経緯と現行の流通状況）の確認」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-empagliflozin-2 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-10-31 | 削除：「日本での承認は取消済みのみで」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「日本での承認状況（取消の経緯と現行の流通状況）の確認」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Jardiance (empagliflozin) prescribing information, Boehringer Ingelheim Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=faf3dd6a-9cd0-39c2-0d2e-232cb3f67565) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 2 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 12 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ジャディアンス

**販売名（規格別）**：ジャディアンス錠10mg、ジャディアンス錠25mg
<!-- brand-names:end -->

