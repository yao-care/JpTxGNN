---
layout: default
title: Sertraline
parent: モデル予測のみ
nav_order: 279
evidence_level: L5
indication_count: 7
monitor_inn: "Sertraline"
predicted_indications: ["schizoid personality disorder", "schizotypal personality disorder", "paranoid personality disorder", "histrionic personality disorder (disease)", "benign paroxysmal torticollis of infancy", "dependent personality disorder", "narcissistic personality disorder"]
last_modified_at: 2026-12-01
description: "Sertraline：予測新適応症はシゾイドパーソナリティ障害 (schizoid personality disorder)（エビデンスレベル L5）。薬価基準の品目：23 件以上"
---

# Sertraline
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **7** 件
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

## Sertraline: シゾイドパーソナリティ障害 (schizoid personality disorder)
{: .text-alpha }

## 一言要約

セルトラリンは選択的セロトニン再取り込み阻害薬（SSRI）で、日本では元々うつ病・うつ状態とパニック障害の治療に使われています。
TxGNN モデルは**シゾイドパーソナリティ障害 (Schizoid Personality Disorder)** に有効である可能性を予測していますが、この疾患を直接調べた臨床試験・文献はありません。
エビデンスは**モデル予測のみ（L5）**で、関連する文献 1 編も別の疾患（むちゃ食い障害）を対象としています。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | うつ病・うつ状態／パニック障害／外傷後ストレス障害 |
| 予測新規適応症 | シゾイドパーソナリティ障害 (schizoid personality disorder) |
| TxGNN 予測スコア | 0.9993 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 17 件以上） |
| 承認番号数 | 23 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-sertraline-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（ジェイゾロフト錠25mg）の効能又は効果は「うつ病・うつ状態／パニック障害／外傷後ストレス障害」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ジェイゾロフト錠25mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00063132、2024年7月 改訂（第6版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00063132)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-sertraline-1 -->

## この予測が妥当である理由

米国 FDA が承認した Sertraline の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「セルトラリンは、セロトニン(5-HT)の神経細胞への再取り込みを阻害することにより、中枢神経系におけるセロトニン作動性活性を増強する。」英語原文："Sertraline potentiates serotonergic activity in the central nervous system through inhibition of neuronal reuptake of serotonin (5-HT)."（[DailyMed: Zoloft (sertraline hydrochloride) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fda754f6-d0f3-4dce-a17a-927d64f912f7)、版 2023-08-08、参照日 2026-11-19）。既知の情報によると、セルトラリンはセロトニンの再取り込みを選択的に阻害する SSRI で、うつ病・うつ状態とパニック障害での有効性が日本で承認されています。

シゾイドパーソナリティ障害の特徴である社会的引きこもりや感情の平板化に対して、セロトニン系の調節が理論上は影響しうると考えられます。ただし、これは推測の域を出ません。この疾患に対する直接的な裏付けはなく、取得できた唯一の文献もむちゃ食い障害の研究です。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [19794312](https://pubmed.ncbi.nlm.nih.gov/19794312/) | 2009 | Case series | Int Clin Psychopharmacol | むちゃ食い障害の患者 30 名に、食事療法、認知行動療法、セルトラリン（50〜150 mg/日）を組み合わせた 6 か月の治療を比較。対象疾患が異なり、シゾイドパーソナリティ障害への直接的な根拠にはならない |

<!-- review:begin jp-lt-20261225-sertraline-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Sertraline を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT01109693](https://clinicaltrials.gov/study/NCT01109693) | Strategic Use of New Generation Antidepressants for Depression | Phase 4 | Completed | 2011 | Nagoya City University Hospital • Kochi Medical School Hospital | 2010-12 – 2015-12 |
| [NCT00677352](https://clinicaltrials.gov/study/NCT00677352) | A Study Of Sertraline Compared With Paroxetine In The Treatment Of Panic Disorder | Phase 4 | Completed | 321 | Pfizer Investigational Site | 2008-05 – 2010-02 |
| [NCT00519012](https://clinicaltrials.gov/study/NCT00519012) | Benefits of Switching Antidepressants Following Early Nonresponse | Phase 4 | Unknown | 200 | Oizumi Hospital | 2007-08 – 2010-12 |
| [NCT01454635](https://clinicaltrials.gov/study/NCT01454635) | Analisis of Facors Involved in Antidepressant Treatment Response of Major Depressive Disorder | N/A | Completed | 96 | Showa University Northern Yokohama Hospital | 2008-06 – 2010-03 |
| [NCT03342963](https://clinicaltrials.gov/study/NCT03342963) | Bioequivalence Between Single Administration of ASC-01 (Aripiprazole/Sertraline Combination Drug) and Concomitant Single Administration of Aripiprazol… | Phase 1 | Completed | 74 | Clinic of Kyusyu Region | 2017-11-21 – 2018-01-18 |
| [NCT01699724](https://clinicaltrials.gov/study/NCT01699724) | Bioequivalence Of Zoloft ODT To Jzoloft In Healthy Japanese Subjects | Phase 1 | Completed | 30 | Pfizer Investigational Site | 2012-09 – 2012-10 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 6 件のうち 6 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-sertraline-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622446702 | セルトラリン錠２５ｍｇ「ＮＰ」 | 薬価削除（2026-09-30、後継コード 622610900） |
| 622504402 | セルトラリン錠１００ｍｇ「ＮＰ」 | 薬価削除（2026-09-30、後継コード 622611100） |
| 622457601 | セルトラリン錠５０ｍｇ「サワイ」 | 有効 |
| 622442801 | セルトラリン錠２５ｍｇ「杏林」 | 有効 |
| 670003481 | ジェイゾロフト錠２５ｍｇ（選） | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

承認番号は 20 件以上あり、上記は一部です。いずれも単剤で、経口剤です。

<!-- review:begin jp-lf-20261225-sertraline-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Sertraline のデータには医薬品コードが 23 件あり、うち有効が 17 件、薬価基準から削除済みが 6 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠 | 3 |
| 規格・剤形 | 錠５０ｍｇ「サワイ」 | 1 |
| 規格・剤形 | 錠２５ｍｇ「杏林」 | 1 |
| 規格・剤形 | 錠２５ｍｇ「アメル」 | 1 |
| 規格・剤形 | 錠２５ｍｇ「ＹＤ」 | 1 |
| 規格・剤形 | 錠２５ｍｇ「ＪＧ」 | 1 |
| 規格・剤形 | 錠５０ｍｇ「アメル」 | 1 |
| 規格・剤形 | 錠２５ｍｇ「トーワ」 | 1 |
| 規格・剤形 | ほか 7 種類 | 7 |
| 単剤／配合剤 | 単剤 | 17 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 17 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-sertraline-1 -->

## 安全性に関する考慮事項

- **禁忌関連（知識グラフ上の記録）**：知識グラフには、てんかん、双極性障害、主要感情障害、肝疾患、胆嚢疾患、血液凝固障害、悪性症候群、抗利尿ホルモン不適合分泌症候群、腎性抗利尿ホルモン不適合症候群、セロトニン症候群との関係が記録されています。これは添付文書の記載ではなく、知識グラフ上の関係です。
- **薬物相互作用**：相互作用は合計 100 件が確認されています。重大（Major）なものには、ブプロピオン、ロルカセリン、ジエチルプロピオン、ドラセトロン、エリグルスタット、パロノセトロン、フェンテルミンがあります。中等度（Moderate）にはアスピリン、モルヒネ、クラリスロマイシン、ファモチジンなどがあります。

警告・禁忌の詳細は、添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測スコアは高いものの、シゾイドパーソナリティ障害を直接調べた臨床試験や文献がなく、エビデンスはモデル予測のみ（L5）です。現時点で進める根拠は不十分です。

**進める場合に必要なもの：**
- シゾイドパーソナリティ障害そのものを対象とした臨床試験・文献の探索
- 詳細な作用機序データ（MOA）の取得
- 添付文書の警告・禁忌情報の確認
- 重大な相互作用（ブプロピオンなど）への対応方針の整理

ただし、これは既承認のパニック障害と大きく重なります。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Zoloft (sertraline hydrochloride) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fda754f6-d0f3-4dce-a17a-927d64f912f7) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→うつ病・うつ状態／パニック障害／外傷後ストレス障害… | 訂正 | [添付文書（効能又は効果）：ジェイゾロフト錠25mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00063132、2024年7月 改訂（第6版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00063132)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 17 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 6 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ジェイゾロフト

**販売名（規格別）**：ジェイゾロフトOD錠100mg、ジェイゾロフトOD錠25mg、ジェイゾロフトOD錠50mg、ジェイゾロフト錠100mg、ジェイゾロフト錠25mg、ジェイゾロフト錠50mg、セルトラリンOD錠100mg、セルトラリンOD錠25mg、セルトラリンOD錠50mg、セルトラリン塩酸塩100mg錠、セルトラリン塩酸塩25mg口腔内崩壊錠、セルトラリン塩酸塩25mg錠、セルトラリン塩酸塩50mg口腔内崩壊錠、セルトラリン塩酸塩50mg錠、セルトラリン錠100mg、セルトラリン錠25mg、セルトラリン錠50mg
<!-- brand-names:end -->

