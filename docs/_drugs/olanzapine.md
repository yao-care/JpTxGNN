---
layout: default
title: Olanzapine
parent: モデル予測のみ
nav_order: 224
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Olanzapine：予測新適応症は良性乳児発作性斜頸 (benign paroxysmal torticollis of infancy)（エビデンスレベル L5）。既存適応症：統合失調症、双極性障害"
monitor_inn: "Olanzapine"
predicted_indications: ["benign paroxysmal torticollis of infancy", "agoraphobia"]
---

# Olanzapine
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

## オランザピン：統合失調症から良性乳児発作性斜頸へ
{: .text-alpha }

## 一言要約

オランザピンは、元々統合失調症および双極性障害の治療に使用されていた抗精神病薬です。
TxGNN モデルは**良性乳児発作性斜頸 (benign paroxysmal torticollis of infancy)** に有効である可能性を予測していますが、臨床試験も文献も見つかっていません。
予測スコアは高いものの、裏付けはモデル予測のみです。

なお、同じ予測リストには、より裏付けの厚い候補（神経症性うつ病、メランコリア）があり、下記「他の予測候補」で補足します。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 統合失調症、双極性障害 |
| 予測新規適応症 | 良性乳児発作性斜頸 (benign paroxysmal torticollis of infancy) |
| TxGNN 予測スコア | 0.9954 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 19 件以上） |
| 承認番号数 | 22 件以上 |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Olanzapine の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「記載された適応症におけるオランザピンの作用機序は明らかではない。しかしながら、統合失調症におけるオランザピンの有効性は、ドパミン及びセロトニン2型（5HT 2 ）拮抗作用の組み合わせを介している可能性がある。」英語原文："The mechanism of action of olanzapine, in the listed indications, is unclear. However, the efficacy of olanzapine in schizophrenia could be mediated through a combination of dopamine and serotonin type 2 (5HT 2 ) antagonism."（[DailyMed: Weltruza (olanzapine) prescribing information, Teva Pharmaceuticals USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a23e99c7-fb76-46d2-95af-e03d5a4d1f2c)、版 2026-10-26、参照日 2026-11-19）。既知の情報では、オランザピンはドパミン D2 受容体とセロトニン 5-HT2A 受容体に拮抗する非定型抗精神病薬で、統合失調症と双極性障害での有効性が確立しています。

一方、良性乳児発作性斜頸は、小児期のチャネル病（CACNA1A 関連が多い）に関連する運動障害です。オランザピンの D2/5-HT2A 拮抗作用が、この疾患の病態に関与するという根拠は確認できません。既存適応症との機序的な関連性も乏しく、支持材料は TxGNN の予測のみです。

## 他の予測候補

TxGNN の上位 10 件のうち、エビデンスに差があります。参考として要点をまとめます。

| 順位 | 疾患 | スコア | エビデンスレベル | 推奨 | 補足 |
|------|------|--------|-----------------|------|------|
| 2 | 広場恐怖症 | 0.9947 | L5 | Research Question | 治療抵抗性パニック障害での増強療法（主に非盲検）による間接的な根拠のみ |

神経症性うつ病とメランコリアの文献には、薬剤クラス全体や双極性うつ病を対象としたものが含まれます。オランザピン単独の根拠として読む際は注意が必要です。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

<!-- review:begin jp-lt-20261225-olanzapine-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Olanzapine を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT02287259](https://clinicaltrials.gov/study/NCT02287259) | Olanzapine Versus Lithium in the Treatment of Acute Depression in Patients With Bipolar II or Bipolar Not Otherwise Specified(OL Study) | Phase 4 | Completed | 50 | Chiba University Hospital | 2014-11 – 2019-03-31 |
| [NCT01129674](https://clinicaltrials.gov/study/NCT01129674) | A Long-Term, Open-Label, Study on Schizophrenia | Phase 2/3 | Terminated | 560 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2010-06 – 2012-10 |
| [NCT00510146](https://clinicaltrials.gov/study/NCT00510146) | Olanzapine Treatment of Patients With Bipolar I Disorder | Phase 3 | Completed | 514 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2007-08 – 2010-07 |
| [NCT00396565](https://clinicaltrials.gov/study/NCT00396565) | A Study to Evaluate Effectiveness and Safety of ER OROS Paliperidone in Patients With Schizophrenia | Phase 3 | Completed | 394 | Aizu-Wakamatsu • Fujioka • Fujisawa ほか 53 施設 | 2006-07 – 2007-11 |
| [NCT00129220](https://clinicaltrials.gov/study/NCT00129220) | Trial of Olanzapine in Patients With Manic or Mixed Episode of Bipolar I Disorder | Phase 3 | Completed | 224 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2005-07 – 2009-01 |
| [NCT00266630](https://clinicaltrials.gov/study/NCT00266630) | Efficacy and Safety of Olanzapine in the Extended Treatment for Manic or Mixed Episode of Bipolar I Disorder | Phase 3 | Completed | 139 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2005-11 – 2009-05 |
| [NCT03230864](https://clinicaltrials.gov/study/NCT03230864) | Efficacy of Lu AF35700 in Patients With Early-in-disease or Late-in-disease Treatment-resistant Schizophrenia | Phase 3 | Terminated | 119 | Takeda General Hospital - JP0009 • Takeda General Hospital • Kohnodai Hospital ほか 7 施設 | 2017-07-20 – 2019-02-05 |
| [NCT00618748](https://clinicaltrials.gov/study/NCT00618748) | Safety and Efficacy of Olanzapine in the Long-term Treatment for Bipolar I Disorder, Depressed | Phase 3 | Completed | 101 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2008-02 – 2010-09 |
| [NCT00970281](https://clinicaltrials.gov/study/NCT00970281) | A Study of Olanzapine in Patients With Schizophrenia | Phase 3 | Completed | 91 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2009-09 – 2011-04 |
| [NCT00640510](https://clinicaltrials.gov/study/NCT00640510) | A Study Comparing Rapid Acting Intramuscular Olanzapine and Placebo in Agitated Patients With Schizophrenia | Phase 3 | Completed | 34 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2008-03 – 2008-07 |
| [NCT00316238](https://clinicaltrials.gov/study/NCT00316238) | A Study Using Rapid Acting Intramuscular Olanzapine in Agitated Patients With Schizophrenia | Phase 2 | Completed | 160 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2006-04 – 2007-05 |
| [NCT00485810](https://clinicaltrials.gov/study/NCT00485810) | Examining Rapid Acting Intra-Muscular Olanzapine in Japanese Patients With Schizophrenia | Phase 1/2 | Completed | 31 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2004-06 – 2004-11 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 12 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-olanzapine-1 -->

## 日本市販情報

主な承認は以下のとおりです。

<!-- review:begin jp-lic-20261106-olanzapine-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「販売中の承認はなく、20 件すべてが整理済み（取消）です。主な承認は以下のとおりです。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-olanzapine-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622506401 | オランザピン細粒１％「ニプロ」 | 有効 |
| 622498701 | オランザピン錠２．５ｍｇ「アメル」 | 有効 |
| 622478901 | オランザピン錠１０ｍｇ「トーワ」 | 有効 |
| 622497401 | オランザピン錠５ｍｇ「サワイ」 | 有効 |
| 620002518 | ジプレキサザイディス錠５ｍｇ | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-olanzapine-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Olanzapine のデータには医薬品コードが 22 件あり、うち有効が 19 件、薬価基準から削除済みが 3 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠 | 2 |
| 規格・剤形 | 細粒１％「ニプロ」 | 1 |
| 規格・剤形 | 錠５ｍｇ「ＪＧ」 | 1 |
| 規格・剤形 | 錠５ｍｇ | 1 |
| 規格・剤形 | 錠５ｍｇ「タカタ」 | 1 |
| 規格・剤形 | 錠１０ｍｇ「ＤＳＥＰ」 | 1 |
| 規格・剤形 | 細粒１％「ＤＳＥＰ」 | 1 |
| 規格・剤形 | 錠２．５ｍｇ「アメル」 | 1 |
| 規格・剤形 | ほか 10 種類 | 10 |
| 単剤／配合剤 | 単剤 | 19 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 19 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-olanzapine-1 -->

## 安全性に関する考慮事項

添付文書の警告・禁忌のデータは取得できていません。以下は知識グラフ上の禁忌関連情報と相互作用データです（添付文書の記載ではありません）。

- **禁忌・注意が示唆される疾患（知識グラフ）**：糖尿病、糖尿病性ケトアシドosis、高血糖、高脂血症、肥満、肝疾患・肝不全、肝硬変、てんかん、起立性低血圧、好中球減少症、無顆粒球症、良性前立腺肥大、脳血管障害・脳卒中、心筋梗塞、乳癌など。
- **薬物相互作用（計 100 件を確認、主なもの）**：
  - 重大（Major）：ブプロピオン、モルヒネ、クエン酸カリウム
  - 中等度（Moderate）：メトホルミン、アカルボース、ダパグリフロジン、カナグリフロジン、クラリスロマイシン、ファモチジン、アトロピン、エピネフリンなど。血糖降下薬や抗コリン作用薬との併用が目立ちます。

詳細は添付文書で確認してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
最上位の予測（良性乳児発作性斜頸）には臨床試験も文献もなく、機序的な関連も確認できないため、現時点で進める根拠がありません。

**進める場合に必要なもの：**
- 添付文書の警告・禁忌情報の取得（PMDA。安全性スクリーニングの前提）
- 作用機序（MOA）データの補充（DrugBank）
- 優先度の高い候補への切り替え検討。神経症性うつ病・メランコリアは、治療抵抗性うつ病の増強療法でオランザピン単独の根拠を精査すれば、Proceed with Guardrails の対象になり得ます。広場恐怖症と気分変調性障害は、研究課題として前向き試験の設計を検討できます。
- 再利用を進める場合は供給と承認状況の確認が必要です。

<!-- review:begin jp-lic-20261106-olanzapine-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「国内で販売中の製剤がないため、再利用を進める場合は供給と承認状況の確認が必要です。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-olanzapine-2 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「販売中の承認はなく、20 件すべてが整理済み（取消）です」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「国内で販売中の製剤がないため」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Weltruza (olanzapine) prescribing information, Teva Pharmaceuticals USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a23e99c7-fb76-46d2-95af-e03d5a4d1f2c) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 19 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 12 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ジプレキサ、ジプレキサザイディス

**販売名（規格別）**：オランザピン1%細粒、オランザピン10mg口腔内崩壊錠、オランザピン10mg錠、オランザピン2.5mg口腔内崩壊錠、オランザピン2.5mg錠、オランザピン5mg口腔内崩壊錠、オランザピン5mg錠、オランザピンOD錠1.25mg、オランザピンOD錠10mg、オランザピンOD錠2.5mg、オランザピンOD錠5mg、オランザピン細粒1%、オランザピン錠1.25mg、オランザピン錠10mg、オランザピン錠2.5mg、オランザピン錠20mg、オランザピン錠5mg、ジプレキサザイディス錠10mg、ジプレキサザイディス錠2.5mg、ジプレキサザイディス錠5mg、ジプレキサ筋注用10mg、ジプレキサ細粒1%、ジプレキサ錠10mg、ジプレキサ錠2.5mg、ジプレキサ錠5mg
<!-- brand-names:end -->

