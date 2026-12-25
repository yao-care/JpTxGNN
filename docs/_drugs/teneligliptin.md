---
layout: default
title: Teneligliptin
parent: モデル予測のみ
nav_order: 300
evidence_level: L5
indication_count: 8
monitor_inn: "Teneligliptin"
predicted_indications: ["opsismodysplasia", "thiamine-responsive dysfunction syndrome", "classic stiff person syndrome", "focal stiff limb syndrome", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy", "idiopathic localized lipodystrophy"]
last_modified_at: 2026-12-08
description: "Teneligliptin：予測新適応症はOpsismodysplasia（オプシスモ異形成症）（エビデンスレベル L5）。既存適応症：2 型糖尿病"
---

# Teneligliptin
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **8** 件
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

## テネリグリプチン：2型糖尿病から骨異形成症 (Opsismodysplasia) へ
{: .text-alpha }

## 一言要約

テネリグリプチンは DPP-4 阻害薬で、元々 2 型糖尿病の治療に使用されていました。
TxGNN モデルは **Opsismodysplasia（オプシスモ異形成症）** に有効である可能性を予測していますが、
現時点で関連する臨床試験や文献はなく、**モデル予測のみ**の段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 2 型糖尿病 |
| 予測新規適応症 | Opsismodysplasia（オプシスモ異形成症） |
| TxGNN 予測スコア | 0.9945 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 6 件／全 6 件） |
| 承認番号数 | 6 件（有効 6 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

ChEMBL（EMBL-EBI）に登録されている Teneligliptin の作用機序（非公式訳）：「ジペプチジルペプチダーゼIV阻害薬」。英語原文："Dipeptidyl peptidase IV inhibitor"（[ChEMBL CHEMBL2147777 (teneligliptin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2147777)、CC BY-SA 3.0、参照日 2026-11-19）。既知の情報によると、テネリグリプチンは DPP-4 阻害薬で、インクレチンシグナルを増強することで 2 型糖尿病の血糖コントロールを改善します。DPP-4 のほか、DPP8 や DPP9 にも作用することが示されています。

一方、Opsismodysplasia は INPPL1 (SHIP2) 変異による骨格異形成症です。DPP-4 阻害とこの経路との間に、確立した関連は見当たりません。この予測は TxGNN モデルの出力のみに基づいており、機序的な裏付けは現時点で弱いと考えられます。

なお、同時に予測された他の候補（thiamine-responsive dysfunction syndrome、classic stiff person syndrome、focal stiff limb syndrome、各種限局性リポジストロフィー）も、いずれも L5 で臨床試験・文献はありません。stiff person 症候群は糖尿病との合併が多く、これが予測に影響した可能性がありますが、DPP-4 阻害の治療的役割は示されていません。

<!-- review:begin jp-lt-20261225-teneligliptin-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Teneligliptin を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT02449330](https://clinicaltrials.gov/study/NCT02449330) | Teneligliptin on the Progressive Left Ventricular Diastolic Dysfunction With Type 2 Diabetes Mellitus Study | Phase 4 | Unknown | 936 | National Cerebral and Cardiovascular Center | 2015-06 – 2023-06 |
| [NCT02081599](https://clinicaltrials.gov/study/NCT02081599) | Efficacy and Safety Study of Teneligliptin (MP-513) in Combination With Insulin in Patients With Type 2 Diabetes | Phase 4 | Completed | 148 | Investigational site | 2014-01 – 2016-01 |
| [NCT01301833](https://clinicaltrials.gov/study/NCT01301833) | Long-term Safety Study of MP-513 in Patients With Type 2 Diabetes | Phase 3 | Completed | 462 | Chitose-shi | 2011-02 – 2012-09 |
| [NCT02314637](https://clinicaltrials.gov/study/NCT02314637) | Long-term Safety Study of MP-513 as Monotherapy or in Combination With Sulfonylurea in Japanese Type 2 Diabetic Patients | Phase 3 | Completed | 240 | Reserch site | 2009-08 – 2011-07 |
| [NCT01026194](https://clinicaltrials.gov/study/NCT01026194) | Efficacy and Safety Study of MP-513 in Combination With Thiazolidinedione in Patients With Type 2 Diabetes | Phase 3 | Completed | 204 | Shinjukuku | 2009-12 – 2011-06 |
| [NCT00998881](https://clinicaltrials.gov/study/NCT00998881) | Monotherapy Study of MP-513 in Patients With Type 2 Diabetes | Phase 3 | Completed | 203 | Sapporo | 2009-09 – 2010-06 |
| [NCT00974090](https://clinicaltrials.gov/study/NCT00974090) | Efficacy and Safety Study of MP-513 in Combination With Sulfonylurea in Patients With Type 2 Diabetes | Phase 3 | Completed | 194 | Sapporo | 2009-09 – 2011-03 |
| [NCT02354222](https://clinicaltrials.gov/study/NCT02354222) | Confirmatory Study of MT-2412 in Japanese Patients With Type 2 Diabetes (Add-on Study of Teneligliptin) | Phase 3 | Completed | 154 | Reserch site | 2015-01 – 2016-02 |
| [NCT02220907](https://clinicaltrials.gov/study/NCT02220907) | Long-Term Safety Study of MT-2412 in Japanese Patients With Type 2 Diabetes | Phase 3 | Completed | 153 | Research site | 2014-08 – 2016-02 |
| [NCT02354235](https://clinicaltrials.gov/study/NCT02354235) | Confirmatory Study of MT-2412 in Japanese Patients With Type 2 Diabetes (Add-on Study of Canagliflozin) | Phase 3 | Completed | 138 | Reserch site | 2015-01 – 2016-01 |
| [NCT00628212](https://clinicaltrials.gov/study/NCT00628212) | Efficacy and Safety Study of MP-513 in Patients With Type 2 Diabetes | Phase 2 | Completed | 324 | Takikawa-shi | 2008-01 – 2009-01 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 11 件のうち 11 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-teneligliptin-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622182601 | テネリア錠２０ｍｇ | 有効 |
| 622861201 | テネリアＯＤ錠２０ｍｇ | 有効 |
| 622660601 | テネリア錠４０ｍｇ | 有効 |
| 622861301 | テネリアＯＤ錠４０ｍｇ | 有効 |

上表はデータ上の 6 件のうち 4 件です。

<!-- licenses:end -->

<!-- review:begin jp-lic-20261201s-teneligliptin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「4 件すべてが有効な承認です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-teneligliptin-1 -->

<!-- review:begin jp-lf-20261225-teneligliptin-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Teneligliptin のデータには医薬品コードが 6 件あり、うち有効が 6 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠２０ｍｇ | 2 |
| 規格・剤形 | 錠４０ｍｇ | 2 |
| 規格・剤形 | 錠２０ｍｇ「サワイ」 | 1 |
| 規格・剤形 | 錠４０ｍｇ「サワイ」 | 1 |
| 単剤／配合剤 | 単剤 | 6 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 6 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-teneligliptin-1 -->

## 安全性に関する考慮事項

- **薬理学的ターゲット**：DPP-4、DPP-8、DPP-9 に作用します。

その他の安全性情報については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測新規適応症にはモデル予測以外の根拠（臨床試験、文献、機序的関連）がなく、エビデンスレベルは L5 です。

<!-- review:begin jp-lic-20261106-teneligliptin-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「予測新規適応症にはモデル予測以外の根拠（臨床試験、文献、機序的関連）がなく、エビデンスレベルは L5 です。また、日本での承認は全て取消済みで、現在市販されていません。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-teneligliptin-1 -->

**進める場合に必要なもの：**
- DPP-4 阻害と INPPL1/SHIP2 経路との機序的関連を検討する前臨床データ
- 詳細な作用機序データ（MOA）の補充
- PMDA 添付文書の警告・禁忌情報の取得と安全性評価
- 他の上位候補（stiff person 症候群など）を含めた優先順位の再検討

<!-- review:begin jp-lic-20261106-teneligliptin-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「取消済み承認の経緯の確認（再申請や他国での承認状況を含む）／他の上位候補（stiff person 症候群など）を含めた優先順位の再検討」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-teneligliptin-2 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「また、日本での承認は全て取消済みで、現在市販されていません」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「取消済み承認の経緯の確認（再申請や他国での承認状況を含む」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を ChEMBL データベースの抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え（2026-11-20 改訂、旧版は記録に保存） | [ChEMBL CHEMBL2147777 (teneligliptin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2147777) |
| 2026-12-01 | 「4 件すべてが有効な承認です。」→（削除） | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 6 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 11 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：テネリア

**販売名（規格別）**：テネリアOD錠20mg、テネリアOD錠40mg、テネリア錠20mg、テネリア錠40mg
<!-- brand-names:end -->

