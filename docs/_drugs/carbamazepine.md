---
layout: default
title: Carbamazepine
parent: 中エビデンスレベル
nav_order: 59
evidence_level: L4
indication_count: 3
last_modified_at: 2026-12-01
description: "Carbamazepine：予測新適応症は三叉神経腫瘍 (trigeminal nerve neoplasm)（エビデンスレベル L4）。既存適応症：てんかん（精神運動発作、強直間代発作等）、躁病・躁うつ病の躁状態・統合失調症の興奮状態、三叉神経痛"
monitor_inn: "Carbamazepine"
predicted_indications: ["trigeminal nerve neoplasm", "beta-ketothiolase deficiency", "Rett syndrome, congenital variant"]
---

# Carbamazepine
{: .fs-9 }

エビデンスレベル: **L4** | 予測適応症: **3** 件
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

## カルバマゼピン：三叉神経痛・躁病から三叉神経腫瘍（trigeminal nerve neoplasm）へ
{: .text-alpha }

## 一言要約

カルバマゼピンは、元々躁病・躁うつ病の躁状態、統合失調症、三叉神経痛の治療に使われてきた抗てんかん薬・鎮痛薬です。
TxGNN モデルは**三叉神経腫瘍 (trigeminal nerve neoplasm)** に有効である可能性を高いスコアで予測しています。ただし、この予測を直接支持する臨床試験は **0 件**、関連文献は **19 編**で、その大半は腫瘍に伴う二次性の三叉神経痛の症例報告や総説です。腫瘍そのものへの効果を示す証拠はなく、症状緩和の範囲にとどまります。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 精神運動発作、てんかん性格及びてんかんに伴う精神障害、てんかんの痙攣発作（強直間代発作）、躁病・躁うつ病の躁状態・統合失調症の興奮状態、三叉神経痛 |
| 予測新規適応症 | 三叉神経腫瘍 (trigeminal nerve neoplasm) |
| TxGNN 予測スコア | 1.0000 |
| エビデンスレベル | L4 |
| 日本市販状況 | 販売中（有効な承認 11 件／全 12 件） |
| 承認番号数 | 12 件（有効 11 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201o-carbamazepine-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／躁病、躁うつ病の躁状態、統合失調症、三叉神経痛（鎮痛薬・抗てんかん薬）」でした。訂正：添付文書（テグレトール錠100mg）の効能・効果は「精神運動発作、てんかん性格及びてんかんに伴う精神障害、てんかんの痙攣発作（強直間代発作）、躁病・躁うつ病の躁状態・統合失調症の興奮状態、三叉神経痛」です。「躁病、躁うつ病の躁状態、統合失調症、三叉神経痛（鎮痛薬・抗てんかん薬）」は効能・効果の一部しか載せていないか、薬効分類名を含んでいます（2026-12-01 確認）。出典：[添付文書（効能または効果）：テグレトール錠100mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00050240）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00050240)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-carbamazepine-1 -->

## この予測が妥当である理由

米国 FDA が承認した Carbamazepine の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「Tegretolは、電気的及び化学的に誘発した痙攣を有するラット及びマウスにおいて抗痙攣作用を示した。本剤は多シナプス性反応を減弱させ、テタヌス後増強を遮断することにより作用すると考えられる。[…] Tegretolの主代謝物であるカルバマゼピン-10,11-エポキシドは、いくつかの生体内痙攣動物モデルで示されたとおり、抗痙攣作用を有する。」英語原文："Tegretol has demonstrated anticonvulsant properties in rats and mice with electrically and chemically induced seizures. It appears to act by reducing polysynaptic responses and blocking the post-tetanic potentiation. […] The principal metabolite of Tegretol, carbamazepine-10,11-epoxide, has anticonvulsant activity as demonstrated in several in vivo animal models of seizures."（[DailyMed: Tegretol (carbamazepine) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8d409411-aa9f-4f3a-a52c-fbcb0c3ec053)、版 2026-08-20、参照日 2026-11-19）。ただし、カルバマゼピンは電位依存性ナトリウムチャネルを遮断する抗てんかん薬として知られています。三叉神経痛の標準的な第一選択薬でもあります。

三叉神経腫瘍では、腫瘍による神経の圧迫や浸潤で二次性の三叉神経痛が起こることがあります。ナトリウムチャネル遮断により、この神経痛を症状として和らげる可能性があります。文献でも、腫瘍に伴う三叉神経痛の患者にカルバマゼピンが処方された例が複数報告されています。

注意すべき点は、カルバマゼピンが腫瘍自体に作用するという根拠がないことです。機序的な妥当性は「腫瘍随伴性の神経痛に対する対症療法」としてのみ成り立ちます。実際、カルバマゼピンが効かなかった、または効果が続かなかったことで腫瘍が見つかった症例も報告されています。

## 文献エビデンス

臨床試験の登録はありません。文献は症例報告・総説が中心で、RCT はありません。以下は関連性の高いものです。

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [36824641](https://pubmed.ncbi.nlm.nih.gov/36824641/) | 2022 | Review | Acta Clin Croat | 三叉神経痛の治療選択肢。血管圧迫や腫瘍が原因となりうることを整理 |
| [17997704](https://pubmed.ncbi.nlm.nih.gov/17997704/) | 2007 | Review | Expert Rev Neurother | 三叉神経痛の内科的・外科的治療の総説 |
| [30741017](https://pubmed.ncbi.nlm.nih.gov/30741017/) | 2023 | Case series | Br J Neurosurg | 三叉神経原発性悪性リンパ腫。カルバマゼピンで症状改善せず |
| [25142539](https://pubmed.ncbi.nlm.nih.gov/25142539/) | 2014 | Case series | Rinsho Shinkeigaku | 三叉神経に沿った悪性リンパ腫。初期はカルバマゼピンで改善したが、その後無効 |
| [15235745](https://pubmed.ncbi.nlm.nih.gov/15235745/) | 2004 | Case report | Arq Neuropsiquiatr | Meckel 腔の原発性悪性黒色腫。カルバマゼピンで疼痛が緩和せず |
| [25433061](https://pubmed.ncbi.nlm.nih.gov/25433061/) | 2014 | Case series | No Shinkei Geka | 小脳橋角部脂肪腫による三叉神経痛。副作用のためカルバマゼピンで十分に管理できず |
| [33989821](https://pubmed.ncbi.nlm.nih.gov/33989821/) | 2021 | Case series | World Neurosurg | 錐体斜台部髄膜腫による三叉神経痛。外科的切除を実施 |
| [32454201](https://pubmed.ncbi.nlm.nih.gov/32454201/) | 2020 | Case series | World Neurosurg | 翼口蓋窩の三叉神経鞘腫を内視鏡下で切除 |
| [3181365](https://pubmed.ncbi.nlm.nih.gov/3181365/) | 1988 | 動物実験 | Exp Neurol | ラットの実験的神経腫で、カルバマゼピンが自発放電を抑制 |

<!-- review:begin jp-lt-20261225-carbamazepine-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Carbamazepine を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT01243177](https://clinicaltrials.gov/study/NCT01243177) | Trial Comparing the Efficacy and Safety of Lacosamide (LCM) to Carbamazepine Controlled-Release (CBZ-CR); Initial Monotherapy in Epilepsy; Subjects Ag… | Phase 3 | Completed | 888 | 831 • 833 • 834 ほか 11 施設 | 2011-04 – 2015-08 |
| [NCT01465997](https://clinicaltrials.gov/study/NCT01465997) | Evaluating Long Term Safety of Lacosamide (LCM) to Carbamazepine Controlled-release (CBZ-CR); Initial Monotherapy in Epilepsy Subjects 16 Years and Ol… | Phase 3 | Completed | 551 | 831 • 833 • 834 ほか 7 施設 | 2012-05 – 2017-01 |
| [NCT00266630](https://clinicaltrials.gov/study/NCT00266630) | Efficacy and Safety of Olanzapine in the Extended Treatment for Manic or Mixed Episode of Bipolar I Disorder | Phase 3 | Completed | 139 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2005-11 – 2009-05 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 3 件のうち 3 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-carbamazepine-1 -->

## 日本市販情報

日本で承認されたカルバマゼピン製剤は販売されており、承認には有効なものと薬価基準から削除済みのものがあります（件数はクイック概要を参照）。主な承認は以下のとおりです。

<!-- review:begin jp-lic-20261117-carbamazepine-1 -->

> **確認による訂正（2026-11-17）**：元の記載は「11件の承認のうち11件が有効です。」でした。訂正：医薬品マスター（薬価基準収載品目）の 2026-11-12 全件ファイルでは、次の承認が経過措置期間満了などにより薬価基準から削除されています（671130100（廃止年月日 2026-03-31））。薬価基準からの削除は承認の取消しを意味するものではなく、承認状況はこのデータでは確認できません。出典：[医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx)。

<!-- review:end jp-lic-20261117-carbamazepine-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 611130100 | テグレトール錠１００ｍｇ | 有効 |
| 611130101 | テグレトール錠２００ｍｇ | 有効 |
| 610453040 | カルバマゼピン錠１００ｍｇ「アメル」 | 有効 |
| 620062901 | カルバマゼピン錠２００ｍｇ「フジナガ」 | 有効 |
| 620062701 | カルバマゼピン細粒５０％「フジナガ」 | 有効 |

上表はデータ上の 12 件のうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-carbamazepine-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Carbamazepine のデータには医薬品コードが 12 件あり、うち有効が 11 件、薬価基準から削除済みが 1 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠 | 2 |
| 規格・剤形 | 錠１００ｍｇ「アメル」 | 1 |
| 規格・剤形 | 錠２００ｍｇ「フジナガ」 | 1 |
| 規格・剤形 | 細粒５０％「フジナガ」 | 1 |
| 規格・剤形 | 錠１００ｍｇ | 1 |
| 規格・剤形 | 細粒５０％ | 1 |
| 規格・剤形 | 細粒５０％「アメル」 | 1 |
| 規格・剤形 | 錠２００ｍｇ「アメル」 | 1 |
| 規格・剤形 | ほか 2 種類 | 2 |
| 単剤／配合剤 | 単剤 | 11 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 11 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-carbamazepine-1 -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連疾患**：高血圧、腎疾患、肝疾患、胆嚢疾患、血小板減少症、好中球減少症、無顆粒球症、汎血球減少症、貧血、房室ブロックなどの心伝導障害、緑内障、抗利尿ホルモン不適合分泌症候群、不安障害などが挙げられています。
- **薬物相互作用**：100 件が検出されています。重要度が高い（Major）ものは、クラリスロマイシンとエリグルスタットです。そのほか、ドキシサイクリン、副腎皮質ステロイド（ヒドロコルチゾン、デキサメタゾンなど）、ビタミン D 類、ピオグリタゾン、ブプロピオン、アプレピタント、モルヒネ、メトロニダゾール、シメチジンなどが中等度（Moderate）です。

詳細な警告・禁忌は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
腫瘍そのものへの効果を示す臨床試験も機序データもありません。文献は腫瘍随伴性の三叉神経痛に対する対症的な使用を示すにとどまり、エビデンスレベルは L4 です。

<!-- review:begin jp-lic-20261106-carbamazepine-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「文献は腫瘍随伴性の三叉神経痛に対する対症的な使用を示すにとどまり、エビデンスレベルは L4 です。また、日本では現在、有効な承認がありません。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-carbamazepine-1 -->

**進める場合に必要なもの：**
- 添付文書の警告・禁忌の確認（安全性スクリーニングの前提となるデータ）
- 詳細な作用機序データの補充
- 「腫瘍の抑制」ではなく「腫瘍随伴性神経痛の症状緩和」という位置づけに再定義したうえでの研究課題の設定
- 腫瘍に伴う三叉神経痛患者を対象とした観察研究または臨床試験の計画
- 日本での承認状況の再確認（現行の有効な製剤の有無）

なお、同じ予測リストには、てんかん関連の予測として startle epilepsy、反射てんかん関連の予測（thinking seizures、audiogenic seizures、reading seizures など）が上位にあります。いずれも症例報告や動物実験が中心で、L4 の「研究課題」にとどまります。orgasm-induced seizures、beta-ketothiolase deficiency、Rett 症候群先天型は文献・試験がなく L5（Hold）です。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「また、日本では現在、有効な承認がありません」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-17 | 訂正：承認の件数・状態を医薬品マスターの最新収載状況に合わせました | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Tegretol (carbamazepine) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8d409411-aa9f-4f3a-a52c-fbcb0c3ec053) |
| 2026-12-01 | クイック概要「既存適応症」：躁病、躁うつ病の躁状態、統合失調症、三叉神経痛（鎮痛薬・抗てんかん薬）→精神運動発作、てんかん性格及びてんかんに伴う精神障害、てんかんの痙攣発作（強直間… | 訂正 | [添付文書（効能または効果）：テグレトール錠100mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00050240）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00050240)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：躁病、躁うつ病の躁状態、統合失調症、三叉神経痛（鎮痛薬・抗てんかん薬）→てんかん（精神運動発作、強直間代発作等）、躁病・躁うつ病の躁状態・統合失調症の興… | 訂正 | [添付文書（効能または効果）：テグレトール錠100mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00050240）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00050240)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 11 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 3 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：テグレトール

**販売名（規格別）**：カルバマゼピン100mg錠、カルバマゼピン細粒50%、カルバマゼピン錠100mg、カルバマゼピン錠200mg、テグレトール細粒50%、テグレトール錠100mg、テグレトール錠200mg
<!-- brand-names:end -->

