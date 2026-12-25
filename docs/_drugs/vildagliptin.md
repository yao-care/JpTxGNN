---
layout: default
title: Vildagliptin
parent: モデル予測のみ
nav_order: 337
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Vildagliptin：予測新適応症は限局性硬直肢症候群 (Focal Stiff Limb Syndrome)（エビデンスレベル L5）。既存適応症：2型糖尿病（DPP-4 阻害薬）"
monitor_inn: "Vildagliptin"
predicted_indications: ["focal stiff limb syndrome", "classic stiff person syndrome", "thiamine-responsive dysfunction syndrome", "opsismodysplasia", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy", "idiopathic localized lipodystrophy", "pancreatic agenesis"]
---

# Vildagliptin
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

## ビルダグリプチン：2型糖尿病から限局性硬直肢症候群へ
{: .text-alpha }

## 一言要約

ビルダグリプチンは DPP-4 阻害薬で、元々は2型糖尿病の治療に使用されていました。
TxGNN モデルは**限局性硬直肢症候群 (Focal Stiff Limb Syndrome)** に有効である可能性を予測していますが、現時点で関連する**臨床試験は 0 件、文献も 0 編**です。
予測はモデル上のスコアにとどまり、裏付けとなる実際の研究はありません。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 2型糖尿病（DPP-4 阻害薬） |
| 予測新規適応症 | 限局性硬直肢症候群 (Focal Stiff Limb Syndrome) |
| TxGNN 予測スコア | 0.9988 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 19 件／全 19 件） |
| 承認番号数 | 19 件（有効 19 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

ChEMBL（EMBL-EBI）に登録されている Vildagliptin の作用機序（非公式訳）：「ジペプチジルペプチダーゼIV阻害薬」。英語原文："Dipeptidyl peptidase IV inhibitor"（[ChEMBL CHEMBL142703 (vildagliptin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL142703)、CC BY-SA 3.0、参照日 2026-11-19）。既知の情報によると、ビルダグリプチンは DPP-4 阻害薬に分類され、2型糖尿病での有効性が確立されています。DPP-4 を阻害して活性型 GLP-1/GIP を高め、グルカゴン分泌を抑えることで血糖を下げると考えられます。

一方、限局性硬直肢症候群は、GABA 作動性・グリシン作動性の神経伝達の異常と、それに伴う自己免疫性の過興奮が関わる神経疾患です。この病態と DPP-4 阻害・インクレチン経路との間に、確立した機序的なつながりは見当たりません。

そのため、この予測は機序面でも臨床面でも裏付けがなく、**モデル由来の仮説の域を出ていません**。スコアが高いことは、臨床的な妥当性を意味しません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

<!-- review:begin jp-lt-20261225-vildagliptin-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Vildagliptin を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT05366868](https://clinicaltrials.gov/study/NCT05366868) | Durable Effect of Imeglimin on the Glycemic Control in Patients With Type 2 Diabetes Mellitus | Phase 4 | Active Not Recruiting | 567 | Center Hospital of the National Center for Global Health and Medicine | 2022-05-26 – 2027-03-31 |
| [NCT02002221](https://clinicaltrials.gov/study/NCT02002221) | Study of Efficacy and Safety of Vildagliptin as add-on Insulin Therapy in T2DM Patients | Phase 4 | Completed | 156 | Novartis Investigative Site | 2013-12 – 2015-02 |
| [NCT01309698](https://clinicaltrials.gov/study/NCT01309698) | Drug Interaction of Vildagliptin (LAF237) With Voglibose in Japanese Patients With Type 2 Diabetes | Phase 4 | Completed | 24 | Novartis Investigative Site | 2011-02 |
| [NCT00368134](https://clinicaltrials.gov/study/NCT00368134) | To Compare the Efficacy and Safey of Vildagliptin Compared to Voglibose in Patients With Type 2 Diabetes | Phase 3 | Completed | 370 | Novartis Pharmaceuticals | 2006-08 |
| [NCT01159249](https://clinicaltrials.gov/study/NCT01159249) | Long-term Safety Study of Vildagliptin in Patients With Type 2 Diabetes | Phase 3 | Completed | 245 | Novartis Investigative Site | 2010-06 – 2012-01 |
| [NCT00351832](https://clinicaltrials.gov/study/NCT00351832) | A Study To Compare the Effect of Vildagliptin Compared to Placebo in Patients With Type 2 Diabetes | Phase 3 | Completed | 236 | Novartis Pharmaceuticals | 2006-06 |
| [NCT00325117](https://clinicaltrials.gov/study/NCT00325117) | To Assess the Efficacy and Safety of Vildagliptin as Add-on Therapy to Sulfonylurea in Patients With Type 2 Diabetes Inadequately Controlled With Sulf… | Phase 3 | Completed | 200 | Novartis Pharmaceuticals | 2006-04 |
| [NCT01497522](https://clinicaltrials.gov/study/NCT01497522) | Efficacy and Safety of Vildagliptin as add-on Therapy to Metformin in Patients With Type 2 Diabetes | Phase 3 | Completed | 183 | Novartis Investigative Site | 2011-12 – 2013-02 |
| [NCT00325429](https://clinicaltrials.gov/study/NCT00325429) | Long-Term Safety Study of Vildagliptin in Patients With Type 2 Diabetes | Phase 3 | Completed | 150 | Novartis Pharmaceuticals | 2006-04 |
| [NCT00389415](https://clinicaltrials.gov/study/NCT00389415) | Long Term Safety of Vildagliptin (100mg qd) In Patients With Type 2 Diabetes | Phase 3 | Completed | 150 | Novartis Pharmaceuticals | 2006-10 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 10 件のうち 10 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-vildagliptin-1 -->

## 日本市販情報

件数と状態はクイック概要と下表のとおりです。主な単剤承認は以下のとおりです。

<!-- review:begin jp-lic-20261201s-vildagliptin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では19件の承認のうち19件が有効です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-vildagliptin-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 621980701 | エクア錠５０ｍｇ | 有効 |
| 622976301 | ビルダグリプチン錠５０ｍｇ「ＴＣＫ」 | 有効 |
| 622978701 | ビルダグリプチン錠５０ｍｇ「ニプロ」 | 有効 |
| 622973901 | ビルダグリプチン錠５０ｍｇ「サワイ」 | 有効 |
| 622973001 | ビルダグリプチン錠５０ｍｇ「トーワ」 | 有効 |

上表はデータ上の 19 件のうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-vildagliptin-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Vildagliptin のデータには医薬品コードが 19 件あり、うち有効が 19 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠ＨＤ「日新」 | 1 |
| 規格・剤形 | 錠ＨＤ | 1 |
| 規格・剤形 | 錠ＬＤ | 1 |
| 規格・剤形 | 錠５０ｍｇ「ＴＣＫ」 | 1 |
| 規格・剤形 | 錠５０ｍｇ「ニプロ」 | 1 |
| 規格・剤形 | 錠５０ｍｇ「フェルゼン」 | 1 |
| 規格・剤形 | 錠５０ｍｇ「杏林」 | 1 |
| 規格・剤形 | 錠５０ｍｇ「日新」 | 1 |
| 規格・剤形 | ほか 11 種類 | 11 |
| 単剤／配合剤 | 単剤 | 11 |
| 単剤／配合剤 | 配合剤 | 8 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 19 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-vildagliptin-1 -->

## 安全性に関する考慮事項

安全性情報については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 予測は TxGNN のスコアのみに基づき、臨床試験も文献もありません（L5）。
- 作用機序の面でも、この神経疾患との関連は確認できません。

<!-- review:begin jp-lic-20261106-vildagliptin-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「作用機序の面でも、この神経疾患との関連は確認できません。／日本では現在有効な承認がなく、新規適応症を進める基盤も弱い状態です。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-vildagliptin-1 -->

**進める場合に必要なもの：**
- 疾患病態と DPP-4/インクレチン経路を結ぶ機序的根拠の提示（前臨床研究など）
- 詳細な作用機序データの補充
- 添付文書に基づく警告・禁忌の確認と安全性評価
- 日本での販売状況の確認

<!-- review:begin jp-lic-20261106-vildagliptin-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「日本での販売状況（承認整理の経緯）の確認」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-vildagliptin-2 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本では現在有効な承認がなく、新規適応症を進める基盤も弱い状態です」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「承認整理の経緯」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を ChEMBL データベースの抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え（2026-11-20 改訂、旧版は記録に保存） | [ChEMBL CHEMBL142703 (vildagliptin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL142703) |
| 2026-12-01 | 「日本では19件の承認のうち19件が有効です。」→件数と状態はクイック概要と下表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 19 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 10 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：エクア

**販売名（規格別）**：エクア錠50mg、ビルダグリプチン錠50mg

**配合剤（この成分を含む）**：エクメット配合錠HD、エクメット配合錠LD、メホビル配合錠HD、メホビル配合錠LD
<!-- brand-names:end -->

