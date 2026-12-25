---
layout: default
title: Lamotrigine
parent: モデル予測のみ
nav_order: 174
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-01
description: "Lamotrigine：予測新適応症は三叉神経腫瘍 (Trigeminal Nerve Neoplasm)（エビデンスレベル L5）。既存適応症：てんかん（部分発作、強直間代発作、定型欠神発作、Lennox-Gastaut症候群における全般発作）、双極性障害における気分エピソードの再発・再燃抑制"
monitor_inn: "Lamotrigine"
predicted_indications: ["trigeminal nerve neoplasm", "trigeminal neuralgia"]
---

# Lamotrigine
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **2** 件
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

## ラモトリギン：双極性障害・Lennox-Gastaut 症候群から三叉神経腫瘍へ
{: .text-alpha }

## 一言要約

ラモトリギンは元々、双極性障害の気分エピソードの再発抑制と、Lennox-Gastaut 症候群を含むてんかんの治療に使われてきた薬です。
TxGNN モデルは**三叉神経腫瘍 (Trigeminal Nerve Neoplasm)** に有効である可能性を予測しています。ただし、この疾患を直接検証した臨床試験は **0 件**、文献は **2 編**で、2 編とも三叉神経痛に関する内容です。ラモトリギンを三叉神経腫瘍に使った研究はなく、エビデンスは実質的にモデル予測のみです。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | てんかん（部分発作、強直間代発作、定型欠神発作の単剤療法、Lennox-Gastaut症候群における全般発作などの併用療法）、双極性障害における気分エピソードの再発・再燃抑制 |
| 予測新規適応症 | 三叉神経腫瘍 (Trigeminal Nerve Neoplasm) |
| TxGNN 予測スコア | 0.9997 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 20 件以上） |
| 承認番号数 | 21 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201o-lamotrigine-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／双極性障害における気分エピソードの再発・再燃抑制、Lennox-Gastaut 症候群（抗てんかん薬）」でした。訂正：添付文書（ラモトリギン錠25mg「JG」、ラミクタール錠小児用2mg）の効能・効果は「てんかん（部分発作、強直間代発作、定型欠神発作の単剤療法、Lennox-Gastaut症候群における全般発作などの併用療法）、双極性障害における気分エピソードの再発・再燃抑制」です。「双極性障害における気分エピソードの再発・再燃抑制、Lennox-Gastaut 症候群（抗てんかん薬）」は効能・効果の一部しか載せていないか、薬効分類名を含んでいます（2026-12-01 確認）。出典：[添付文書（効能または効果）：ラモトリギン錠25mg「JG」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00069279）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00069279)；[添付文書（効能または効果）：ラミクタール錠小児用2mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00056026）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00056026)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-lamotrigine-1 -->

## この予測が妥当である理由

米国 FDA が承認した Lamotrigine の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「ラモトリギンが抗痙攣作用を発揮する正確な機序は不明である。抗痙攣活性を検出するために設計された動物モデルにおいて、ラモトリギンは最大電撃痙攣（MES）試験及びペンチレンテトラゾール（scMet）試験において発作の伝播の抑制に有効であり、また抗てんかん活性に関する視覚及び電気誘発後発射（EEAD）試験において発作を抑制した。」英語原文："The precise mechanism(s) by which lamotrigine exerts its anticonvulsant action are unknown. In animal models designed to detect anticonvulsant activity, lamotrigine was effective in preventing seizure spread in the maximum electroshock (MES) and pentylenetetrazol (scMet) tests, and prevented seizures in the visually and electrically evoked after-discharge (EEAD) tests for antiepileptic activity."（[DailyMed: Lamotrigine Kit (lamotrigine) prescribing information, OWP Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=474fb321-575c-4b97-9dbe-080061652ee4)、版 2026-10-12、参照日 2026-11-19）。一般的な知見では、ラモトリギンは電位依存性ナトリウムチャネルを遮断し、グルタミン酸の放出を抑えます。この作用で神経の異常な興奮が鎮まり、てんかんや双極性障害に効果を示します。

ただしこの機序は抗腫瘍作用ではありません。ラモトリギンに既知の抗腫瘍作用はなく、三叉神経腫瘍に適用できる機序的な根拠は確認できません。スコアが高い主な理由は、ラモトリギンが三叉神経痛（神経障害性の顔面痛）と関連していることだと考えられます。この予測は腫瘍そのものの治療効果を示すものとは言えません。

**参考：三叉神経痛について**
同じ解析で 2 番目に予測された**三叉神経痛**（スコア 0.9989）には、直接のエビデンスがあります。

- ラモトリギンを検証した臨床試験が 2 件あります。
  - 20 例の二重盲検プラセボ対照アドオン試験（NCT00203229、完了）
  - カルバマゼピンと比較した Phase 2/3 試験（NCT00913107、完了、21 例）
- 神経障害性の顔面痛に対するナトリウムチャネル遮断の機序は、妥当と考えられます。
- 診療ガイドラインでは、ラモトリギンはアドオンまたは二次選択肢として位置づけられています。
- エビデンスレベルは L2 で、推奨は Proceed with Guardrails です。
- ただし、どちらの試験も被験者数が 20 例前後と小規模です。

再利用の方向性としては、三叉神経腫瘍よりも三叉神経痛のほうが現実的です。

## 臨床試験エビデンス

現在、三叉神経腫瘍に関連する臨床試験の登録はありません。

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [17997704](https://pubmed.ncbi.nlm.nih.gov/17997704/) | 2007 | Review | Expert Rev Neurother | 三叉神経痛の内科的・外科的治療の総説。腫瘍に対するラモトリギンの検証ではない |
| [30650431](https://pubmed.ncbi.nlm.nih.gov/30650431/) | 2018 | Case report | Stereotact Funct Neurosurg | 海綿状血管奇形による三叉神経痛へのガンマナイフ治療の症例報告。ラモトリギンの検証ではない |

<!-- review:begin jp-lt-20261225-lamotrigine-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Lamotrigine を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT02100644](https://clinicaltrials.gov/study/NCT02100644) | Valproate Dose Reduction and Its Clinical Evaluation by Introducing Lamotrigine in Japanese Women With Epilepsy - Single Arm, Multicenter, and Open-la… | Phase 4 | Completed | 33 | GSK Investigational Site | 2014-04-12 – 2015-05-11 |
| [NCT06929273](https://clinicaltrials.gov/study/NCT06929273) | A Study to Assess the Long-term Safety of KarXT for the Treatment of Manic Episodes in Bipolar-I Disorder (BALSAM-3) | Phase 3 | Recruiting | 450 | Local Institution - 0008 • Okehazama Hospital • National Kohnodai Medical Center. ほか 21 施設 | 2025-07-18 – 2028-06-13 |
| [NCT00550407](https://clinicaltrials.gov/study/NCT00550407) | An Evaluation Of BW430C (Lamotrigine) Versus Placebo In The Prevention Of Mood Episodes In Bipolar I Disorder Patients | Phase 3 | Completed | 215 | GSK Investigational Site | 2007-11 – 2009-10 |
| [NCT00566020](https://clinicaltrials.gov/study/NCT00566020) | A Clinical Evaluation Of BW430C (Lamotrigine) In Bipolar I Disorder- Long-term Extension Of Study SCA104779 (NCT00550407) - | Phase 3 | Completed | 92 | GSK Investigational Site | 2008-05 – 2010-10 |
| [NCT01431963](https://clinicaltrials.gov/study/NCT01431963) | Clinical Study of Lamotrigine to Treat Newly Diagnosed Epilepsy | Phase 3 | Completed | 70 | GSK Investigational Site | 2011-09 – 2014-10 |
| [NCT01431976](https://clinicaltrials.gov/study/NCT01431976) | Clinical Study of Lamotrigine to Treat Newly Diagnosed Typical Absence Seizure in Children and Adolescents | Phase 3 | Completed | 20 | GSK Investigational Site | 2011-09 – 2015-11 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 6 件のうち 6 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-lamotrigine-1 -->

## 日本市販情報

件数と状態はクイック概要と下表のとおりです。主な承認は次のとおりです。

<!-- review:begin jp-lic-20261201s-lamotrigine-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「20 件の承認が有効で、現在販売中です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-lamotrigine-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620008565 | ラミクタール錠１００ｍｇ | 有効 |
| 670008564 | ラミクタール錠２５ｍｇ（選） | 薬価削除（2026-03-31） |
| 622645201 | ラモトリギン錠２５ｍｇ「アメル」 | 有効 |
| 622627701 | ラモトリギン錠小児用２ｍｇ「トーワ」 | 有効 |
| 622868801 | ラモトリギン錠小児用５ｍｇ「ＪＧ」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-lamotrigine-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Lamotrigine のデータには医薬品コードが 21 件あり、うち有効が 20 件、薬価基準から削除済みが 1 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠 | 3 |
| 規格・剤形 | 錠２５ｍｇ「アメル」 | 1 |
| 規格・剤形 | 錠小児用２ｍｇ「トーワ」 | 1 |
| 規格・剤形 | 錠小児用５ｍｇ「日医工」 | 1 |
| 規格・剤形 | 錠小児用２ｍｇ「サワイ」 | 1 |
| 規格・剤形 | 錠１００ｍｇ「トーワ」 | 1 |
| 規格・剤形 | 錠１００ｍｇ | 1 |
| 規格・剤形 | 錠２５ｍｇ「サワイ」 | 1 |
| 規格・剤形 | ほか 10 種類 | 10 |
| 単剤／配合剤 | 単剤 | 20 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 20 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-lamotrigine-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：100 件の相互作用が登録されています。中等度のものには次があります。
  - モルヒネ（リポソーム製剤を含む）
  - アヘン
  - ドロナビノール
  - ナビロン
  - メトクロプラミド
  - オーリスタット
  - メトホルミンは軽度です。
- **知識グラフ上の禁忌関連疾患**（添付文書の記載ではありません）：次の疾患が挙がっています。
  - 肝疾患、胆嚢疾患
  - 血球減少（血小板減少、好中球減少、無顆粒球症、貧血、汎血球減少、再生不良性貧血）
  - 非感染性髄膜炎
  - 不安障害、神経症性障害、気分変調性障害

警告・禁忌の詳細については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 三叉神経腫瘍に対するラモトリギンの研究は臨床・文献ともになく、ラモトリギンに既知の抗腫瘍作用もありません。
- 高いスコアは、三叉神経痛との関連を反映している可能性が高いです。

**進める場合に必要なもの：**
- 腫瘍細胞や動物モデルでの前臨床データ（抗腫瘍作用の有無）
- 詳細な作用機序データ
- 添付文書の警告・禁忌の確認（安全性スクリーニングに必須）
- 日本での製剤と収載状況の確認（件数と状態はクイック概要と日本市販情報の表を参照）
- 評価対象の見直し：三叉神経痛（L2、Proceed with Guardrails）を優先候補として検討する

<!-- review:begin jp-lic-20261201s-lamotrigine-2 -->

> **確認による訂正（2026-12-01）**：元の記載は「現在日本で販売中の製剤の確認（有効な承認は 20 件）」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-lamotrigine-2 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Lamotrigine Kit (lamotrigine) prescribing information, OWP Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=474fb321-575c-4b97-9dbe-080061652ee4) |
| 2026-12-01 | 「20 件の承認が有効で、現在販売中です。」→件数と状態はクイック概要と下表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 「- 現在日本で販売中の製剤の確認（有効な承認は 20 件）」→- 日本での製剤と収載状況の確認（件数と状態はクイック概要と日本市販情報の表を参照） | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：双極性障害における気分エピソードの再発・再燃抑制、Lennox-Gastaut …→てんかん（部分発作、強直間代発作、定型欠神発作の単剤療法、Lennox-Gast… | 訂正 | [添付文書（効能または効果）：ラモトリギン錠25mg「JG」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00069279）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00069279)；[添付文書（効能または効果）：ラミクタール錠小児用2mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00056026）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00056026)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：双極性障害における気分エピソードの再発・再燃抑制、Lennox-Gastaut …→てんかん（部分発作、強直間代発作、定型欠神発作、Lennox-Gastaut症候… | 訂正 | [添付文書（効能または効果）：ラモトリギン錠25mg「JG」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00069279）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00069279)；[添付文書（効能または効果）：ラミクタール錠小児用2mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00056026）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00056026)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 20 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 6 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ラミクタール

**販売名（規格別）**：ラミクタール錠100mg、ラミクタール錠25mg、ラミクタール錠小児用2mg、ラミクタール錠小児用5mg、ラモトリギン25mg錠、ラモトリギン2mg錠、ラモトリギン5mg錠、ラモトリギン錠100mg、ラモトリギン錠25mg、ラモトリギン錠小児用2mg、ラモトリギン錠小児用5mg
<!-- brand-names:end -->

