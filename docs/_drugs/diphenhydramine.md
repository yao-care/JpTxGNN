---
layout: default
title: Diphenhydramine
parent: モデル予測のみ
nav_order: 95
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-01
description: "Diphenhydramine：予測新適応症は酒さ性結膜炎 (Rosacea Conjunctivitis)（エビデンスレベル L5）。既存適応症：じん麻疹、皮膚疾患に伴うそう痒、枯草熱、アレルギー性鼻炎、血管運動性鼻炎など"
monitor_inn: "Diphenhydramine"
predicted_indications: ["rosacea conjunctivitis"]
---

# Diphenhydramine
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **1** 件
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

## ジフェンヒドラミン：アレルギー性鼻炎から酒さ性結膜炎へ
{: .text-alpha }

## 一言要約

ジフェンヒドラミンは第一世代の H1 受容体拮抗薬で、元々アレルギー性鼻炎などの抗アレルギー目的で使用されていました。
TxGNN モデルは**酒さ性結膜炎 (Rosacea Conjunctivitis)** に有効である可能性を予測していますが、
現在、関連する臨床試験や文献は見つかっておらず、モデル予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | じん麻疹、皮膚疾患に伴うそう痒（湿疹・皮膚炎）、枯草熱、アレルギー性鼻炎、血管運動性鼻炎、急性鼻炎、春季カタルに伴うそう痒（クリーム：じん麻疹、湿疹、小児ストロフルス、皮膚そう痒症、虫さされ） |
| 予測新規適応症 | 酒さ性結膜炎 (Rosacea Conjunctivitis) |
| TxGNN 予測スコア | 0.9920 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 7 件／全 8 件） |
| 承認番号数 | 8 件（有効 7 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201o-diphenhydramine-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／アレルギー性鼻炎（抗アレルギー薬、H1 受容体拮抗薬）」でした。訂正：添付文書（レスタミンコーワ錠10mg、ジフェンヒドラミン塩酸塩注10mg「日新」、レスタミンコーワクリーム1％）の効能・効果は「じん麻疹、皮膚疾患に伴うそう痒（湿疹・皮膚炎）、枯草熱、アレルギー性鼻炎、血管運動性鼻炎、急性鼻炎、春季カタルに伴うそう痒（クリーム：じん麻疹、湿疹、小児ストロフルス、皮膚そう痒症、虫さされ）」です。「アレルギー性鼻炎（抗アレルギー薬、H1 受容体拮抗薬）」は効能・効果の一部しか載せていないか、薬効分類名を含んでいます（2026-12-01 確認）。出典：[添付文書（効能または効果）：レスタミンコーワ錠10mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00056340）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00056340)；[添付文書（効能または効果）：ジフェンヒドラミン塩酸塩注10mg「日新」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00065651）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00065651)；[添付文書（効能または効果）：レスタミンコーワクリーム1％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00055011）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00055011)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-diphenhydramine-1 -->

## この予測が妥当である理由

米国 FDA が承認した Diphenhydramine の添付文書（Prescribing Information）の「Clinical Pharmacology」の項によると（非公式訳）、「ジフェンヒドラミン塩酸塩は、抗コリン作用（乾燥作用）及び鎮静作用の副作用を有する抗ヒスタミン薬である。抗ヒスタミン薬は、効果器細胞上の細胞受容体部位においてヒスタミンと競合すると考えられる。注射剤のジフェンヒドラミン塩酸塩は作用発現が速い。」英語原文："Diphenhydramine hydrochloride is an antihistamine with anticholinergic (drying) and sedative side effects. Antihistamines appear to compete with histamine for cell receptor sites on effector cells. Diphenhydramine hydrochloride in the injectable form has a rapid onset of action."（[DailyMed: diphenhydramine hydrochloride prescribing information, Henry Schein, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=af972e71-62ab-40c6-925a-cbcb4d6720a4)、版 2026-10-28、参照日 2026-11-19）。既知の情報によると、ジフェンヒドラミンは第一世代の H1 受容体拮抗薬で、アレルギー性鼻炎での使用実績があります。ヒスタミンが関与する目のかゆみや充血を和らげる可能性があるため、眼の症状には一定の適用可能性があります。

ただし、酒さ性結膜炎（眼型酒さ）の主な原因は、マイボーム腺機能不全、自然免疫の活性化、炎症です。ヒスタミン経路との関連は間接的にとどまります。今回の予測は TxGNN のスコア（0.992）に基づくもので、臨床的・文献的な裏付けはありません。

<!-- review:begin jp-lt-20261225-diphenhydramine-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Diphenhydramine を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT02441894](https://clinicaltrials.gov/study/NCT02441894) | Combination of Cabazitaxel With Prednisolone With Primary Prophylaxis With PEG-G-CSF in Treatment of Patients With Prostate Cancer | Phase 4 | Completed | 21 | Investigational Site Number 392004 • Investigational Site Number 392008 • Investigational Site Number 392007 ほか 5 施設 | 2015-04 – 2016-11 |
| [NCT05405166](https://clinicaltrials.gov/study/NCT05405166) | SC Versus IV Isatuximab in Combination With Pomalidomide and Dexamethasone in RRMM | Phase 3 | Active Not Recruiting | 531 | Investigational Site Number : 3920001 • Investigational Site Number : 3920007 • Investigational Site Number : 3920005 ほか 7 施設 | 2022-06-23 – 2027-10-22 |
| [NCT07570173](https://clinicaltrials.gov/study/NCT07570173) | A Clinical Trial of MK-1045 in People With B-cell Acute Lymphoblastic Leukemia (MK-1045-005) | Phase 2/3 | Recruiting | 340 | Tokyo Metropolitan Komagome Hospital ( Site 2106) • Toranomon Hospital ( Site 2101) | 2026-05-18 – 2033-10-18 |
| [NCT04270409](https://clinicaltrials.gov/study/NCT04270409) | Isatuximab in Combination With Lenalidomide and Dexamethasone in High-risk Smoldering Multiple Myeloma | Phase 3 | Active Not Recruiting | 337 | Investigational Site Number :3920002 • Investigational Site Number :3920006 • Investigational Site Number :3920008 ほか 4 施設 | 2020-06-16 – 2033-10-21 |
| [NCT05627557](https://clinicaltrials.gov/study/NCT05627557) | A Study to Evaluate the Efficacy and Safety of Obinutuzumab Versus MMF in Participants With Childhood Onset Idiopathic Nephrotic Syndrome | Phase 3 | Completed | 85 | Tokyo Metropolitan Children's Medical Center • Kobe University Hospital • Shiga University Of Medical Science Hospital ほか 4 施設 | 2023-03-29 – 2026-08-27 |
| [NCT05704049](https://clinicaltrials.gov/study/NCT05704049) | A Study to Investigate Subcutaneous Isatuximab in Combination With Carfilzomib and Dexamethasone in Adult Participants With Relapsed and/or Refractory… | Phase 2 | Active Not Recruiting | 118 | Investigational Site Number : 3920001 • Investigational Site Number : 3920002 | 2023-04-05 – 2028-05-12 |
| [NCT03324113](https://clinicaltrials.gov/study/NCT03324113) | Evaluation of SAR408701 in Japanese Patients With Advanced Malignant Solid Tumors | Phase 1 | Completed | 34 | Investigational Site Number : 3920002 • Investigational Site Number : 3920003 • Investigational Site Number : 3920001 | 2017-10-17 – 2022-12-26 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 7 件のうち 7 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-diphenhydramine-1 -->

## 日本市販情報

現在、有効な承認と薬価基準から削除済みの承認があり（件数はクイック概要を参照）、国内で販売されています。

<!-- review:begin jp-lic-20261117-diphenhydramine-1 -->

> **確認による訂正（2026-11-17）**：元の記載は「現在、8件の承認のうち8件が有効で、国内で販売されています。」でした。訂正：医薬品マスター（薬価基準収載品目）の 2026-11-12 全件ファイルでは、次の承認が経過措置期間満了などにより薬価基準から削除されています（620008671（廃止年月日 2026-09-30、後継コード 611410185））。薬価基準からの削除は承認の取消しを意味するものではなく、承認状況はこのデータでは確認できません。出典：[医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx)。

<!-- review:end jp-lic-20261117-diphenhydramine-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620931001 | ジフェンヒドラミン塩酸塩注３０ｍｇ「日新」 １．５％２ｍＬ | 有効 |
| 620930901 | ジフェンヒドラミン塩酸塩注１０ｍｇ「日新」 １％１ｍＬ | 有効 |
| 662640138 | ジフェンヒドラミン ５ｇ | 有効 |
| 620008772 | レスタミンコーワ錠１０ｍｇ | 有効 |
| 620008671 | ネオレスタミンコーワ散１％ | 薬価削除（2026-09-30、後継コード 611410185） |

上表はデータ上の 8 件のうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-diphenhydramine-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Diphenhydramine のデータには医薬品コードが 8 件あり、うち有効が 7 件、薬価基準から削除済みが 1 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 注３０ｍｇ「日新」 １．５％２ｍＬ | 1 |
| 規格・剤形 | クリーム１％ | 1 |
| 規格・剤形 | 注１０ｍｇ「日新」 １％１ｍＬ | 1 |
| 規格・剤形 | シロップ | 1 |
| 規格・剤形 | 軟膏 | 1 |
| 規格・剤形 | 錠１０ｍｇ | 1 |
| 単剤／配合剤 | 単剤 | 6 |
| 単剤／配合剤 | 配合剤 | 1 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 7 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-diphenhydramine-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：相互作用は合計 100 件が確認されています。主なものは次のとおりです。
  - 重大（Major）：カリウムクエン酸塩、エリグルスタット
  - 中等度（Moderate）：抗コリン作用を持つ薬剤（ヒヨスチアミン、アトロピン、グリコピロニウム、ジシクロミン など）、オピオイド（モルヒネ）、ロペラミド、ブプロピオン、メトクロプラミド、ドロナビノール など

  抗コリン作用や中枢抑制作用の重複に注意が必要です。

警告・禁忌については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測は TxGNN のモデルスコアのみに基づき、臨床試験も文献もありません（L5）。酒さ性結膜炎の病態と H1 拮抗作用の関連も間接的です。

<!-- review:begin jp-lic-20261106-diphenhydramine-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「酒さ性結膜炎の病態と H1 拮抗作用の関連も間接的です。さらに、日本では現在有効な承認がありません。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-diphenhydramine-1 -->

**進める場合に必要なもの：**
- 添付文書の警告・禁忌情報の取得（PMDA の添付文書の確認）
- 詳細な作用機序データ（MOA）の補充（DrugBank など）
- 酒さ性結膜炎に対する前臨床研究や臨床研究の文献調査
- 眼科用剤形の実現可能性の検討（投与経路の適合性）

<!-- review:begin jp-lic-20261106-diphenhydramine-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「眼科用剤形の実現可能性の検討（投与経路の適合性）／現在有効な承認がないことを踏まえた、開発・導入方針の整理」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-diphenhydramine-2 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「さらに、日本では現在有効な承認がありません」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「現在有効な承認がないことを踏まえた、開発・導入方針の整理」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-17 | 訂正：承認の件数・状態を医薬品マスターの最新収載状況に合わせました | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: diphenhydramine hydrochloride prescribing information, Henry Schein, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=af972e71-62ab-40c6-925a-cbcb4d6720a4) |
| 2026-12-01 | クイック概要「既存適応症」：アレルギー性鼻炎（抗アレルギー薬、H1 受容体拮抗薬）→じん麻疹、皮膚疾患に伴うそう痒（湿疹・皮膚炎）、枯草熱、アレルギー性鼻炎、血管運… | 訂正 | [添付文書（効能または効果）：レスタミンコーワ錠10mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00056340）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00056340)；[添付文書（効能または効果）：ジフェンヒドラミン塩酸塩注10mg「日新」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00065651）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00065651)；[添付文書（効能または効果）：レスタミンコーワクリーム1％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00055011）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00055011)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：アレルギー性鼻炎（抗アレルギー薬、H1 受容体拮抗薬）→じん麻疹、皮膚疾患に伴うそう痒、枯草熱、アレルギー性鼻炎、血管運動性鼻炎など | 訂正 | [添付文書（効能または効果）：レスタミンコーワ錠10mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00056340）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00056340)；[添付文書（効能または効果）：ジフェンヒドラミン塩酸塩注10mg「日新」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00065651）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00065651)；[添付文書（効能または効果）：レスタミンコーワクリーム1％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00055011）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00055011)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 7 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 7 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：レスタミン、レスタミンコーワ

**販売名（規格別）**：ジフェンヒドラミン 5g、ジフェンヒドラミン塩酸塩注10mg 1%1mL、ジフェンヒドラミン塩酸塩注30mg 1.5%2mL、レスタミンコーワクリーム1%、レスタミンコーワ錠10mg

**配合剤（この成分を含む）**：強力レスタミンコーチゾンコーワ軟膏
<!-- brand-names:end -->

