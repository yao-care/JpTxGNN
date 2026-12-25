---
layout: default
title: Lorazepam
parent: モデル予測のみ
nav_order: 193
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-01
description: "Lorazepam：予測新適応症は三叉神経腫瘍 (trigeminal nerve neoplasm)（エビデンスレベル L5）。既存適応症：神経症における不安・緊張・抑うつ、心身症（自律神経失調症、心臓神経症）における身体症候並びに不安・緊張・抑うつ"
monitor_inn: "Lorazepam"
predicted_indications: ["trigeminal nerve neoplasm"]
---

# Lorazepam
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

## ロラゼパム：神経症における不安から三叉神経腫瘍へ
{: .text-alpha }

## 一言要約

ロラゼパムはベンゾジアゼピン系の抗不安薬で、元々は神経症における不安の治療に使用されていました。
TxGNN モデルの第 1 位予測は**三叉神経腫瘍 (trigeminal nerve neoplasm)** ですが、臨床試験も文献もなく、**モデル予測のみ**で機序的な裏付けもありません。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 神経症における不安・緊張・抑うつ、心身症（自律神経失調症、心臓神経症）における身体症候並びに不安・緊張・抑うつ |
| 予測新規適応症 | 三叉神経腫瘍 (trigeminal nerve neoplasm) |
| TxGNN 予測スコア | 0.9987 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 5 件／全 8 件） |
| 承認番号数 | 8 件（有効 5 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201o-lorazepam-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／神経症における不安（抗不安薬、抗けいれん薬、マイナートランキライザー）」でした。訂正：添付文書（ワイパックス錠0.5）の効能・効果は「神経症における不安・緊張・抑うつ、心身症（自律神経失調症、心臓神経症）における身体症候並びに不安・緊張・抑うつ」です。「神経症における不安（抗不安薬、抗けいれん薬、マイナートランキライザー）」は効能・効果の一部しか載せていないか、薬効分類名を含んでいます（2026-12-01 確認）。出典：[添付文書（効能または効果）：ワイパックス錠0.5（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00004628）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00004628)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-lorazepam-1 -->

## この予測が妥当である理由

現在、詳細な作用機序データは収録されていません。ただし既知の情報では、ロラゼパムは GABA-A 受容体の正のアロステリックモジュレーターで、抗不安・鎮静・抗けいれん作用を持ちます。

第 1 位の三叉神経腫瘍については、抗腫瘍作用につながる機序は知られていません。この予測は機序的に裏付けられておらず、せいぜい症状緩和の示唆にとどまります。

一方、下位の予測には機序的に説明しやすいものがあります。不眠症は GABA-A を介した鎮静と入眠潜時の短縮、反射てんかん系（読書誘発発作、驚愕てんかんなど）は GABA 作用による発作閾値の上昇で説明できます。ただし、これらは症状への対処であり、疾患そのものの治療ではありません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

第 1 位の三叉神経腫瘍について、現在、関連する文献はありません。参考として、第 2 位の不眠症で得られた主な文献を示します（RCT を優先）。

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [3280615](https://pubmed.ncbi.nlm.nih.gov/3280615/) | 1988 | RCT | J Clin Pharmacol | 慢性不眠症 8 例の二重盲検クロスオーバー試験。ロラゼパム 2 mg はフルラゼパム 30 mg より多くの睡眠指標で良好 |
| [10220122](https://pubmed.ncbi.nlm.nih.gov/10220122/) | 1999 | Cohort | Int Clin Psychopharmacol | 原発性不眠症で、ロラゼパム 0.5 mg 1 日 3 回（24 時間投与）と就寝前 1.5 mg を比較 |
| [36692463](https://pubmed.ncbi.nlm.nih.gov/36692463/) | 2023 | Cohort（メタ解析） | Acta Pharm | 慢性疾患のある高齢者における鎮静療法の有効性と有害事象の検討 |
| [30625122](https://pubmed.ncbi.nlm.nih.gov/30625122/) | 2018 | Review | Med Lett Drugs Ther | 慢性不眠症治療薬のレビュー |
| [35087274](https://pubmed.ncbi.nlm.nih.gov/35087274/) | 2022 | Review | J Multidiscip Healthc | COVID-19 患者の不眠症治療における有効性、安全性、薬物相互作用 |
| [23330992](https://pubmed.ncbi.nlm.nih.gov/23330992/) | 2013 | Review | Expert Opin Drug Metab Toxicol | 抗不安薬の薬物動態 |
| [36340306](https://pubmed.ncbi.nlm.nih.gov/36340306/) | 2022 | Review | J Clin Exp Hepatol | アルコール性肝疾患患者の離脱症候群の管理 |

<!-- review:begin jp-lt-20261225-lorazepam-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Lorazepam を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT02239380](https://clinicaltrials.gov/study/NCT02239380) | Lorazepam for the Treatment of Status Epilepticus or Repetitive Status Epilepticus in Japan | Phase 3 | Completed | 26 | Aichi Children's Health and Medical Center • National Hospital Organization Fukuoka-Higashi Medical Center • Hokkaido Medical Center for Child Health and Rehabilitation ほか 17 施設 | 2014-11 – 2016-08 |
| [NCT01994668](https://clinicaltrials.gov/study/NCT01994668) | Phase 1 Study to Characterize the Safety and Pharmacokinetics of Single Intravenous Dose of Lorazepam in Healthy Japanese Adult Subjects | Phase 1 | Completed | 8 | Pfizer Investigational Site | 2014-01 – 2014-02 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 2 件のうち 2 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-lorazepam-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 671170471 | ワイパックス錠１．０ １ｍｇ（選） | 薬価削除（2026-03-31） |
| 620049101 | ロラゼパム錠０．５ｍｇ「サワイ」 | 有効 |
| 611170471 | ワイパックス錠１．０ １ｍｇ | 有効 |
| 620049401 | ロラゼパム錠１ｍｇ「サワイ」 | 有効 |
| 611170470 | ワイパックス錠０．５ ０．５ｍｇ | 有効 |

上表はデータ上の 8 件のうち 5 件です。

<!-- licenses:end -->

上表以外にも承認があり、有効なものと薬価基準から削除済みのものがあります（件数はクイック概要を参照）。

<!-- review:begin jp-lic-20261117-lorazepam-1 -->

> **確認による訂正（2026-11-17）**：元の記載は「他に 2 件の承認があり、合計 7 件はすべて有効です。」でした。訂正：医薬品マスター（薬価基準収載品目）の 2026-11-12 全件ファイルでは、次の承認が経過措置期間満了などにより薬価基準から削除されています（671170471（廃止年月日 2026-03-31）、622707100（廃止年月日 2026-03-31）、671170470（廃止年月日 2026-03-31））。薬価基準からの削除は承認の取消しを意味するものではなく、承認状況はこのデータでは確認できません。出典：[医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx)。

<!-- review:end jp-lic-20261117-lorazepam-1 -->

<!-- review:begin jp-lf-20261225-lorazepam-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Lorazepam のデータには医薬品コードが 8 件あり、うち有効が 5 件、薬価基準から削除済みが 3 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠０．５ｍｇ「サワイ」 | 1 |
| 規格・剤形 | 錠１．０ １ｍｇ | 1 |
| 規格・剤形 | 錠１ｍｇ「サワイ」 | 1 |
| 規格・剤形 | 錠０．５ ０．５ｍｇ | 1 |
| 規格・剤形 | 注２ｍｇ １ｍＬ | 1 |
| 単剤／配合剤 | 単剤 | 5 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 5 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-lorazepam-1 -->

## 安全性に関する考慮事項

- **禁忌（知識グラフ上の情報）**：添付文書の記載ではなく、知識グラフ由来の情報です。肝不全、肝性脳症・肝性昏睡、腎疾患、急性閉塞隅角緑内障を含む緑内障、閉塞性睡眠時無呼吸症候群を含む睡眠時無呼吸、呼吸不全、ポルフィリン症、物質依存・乱用などが挙げられています。
- **薬物相互作用**：100 件の相互作用が記録されています。重大（Major）なものはモルヒネ、リポソーム化モルヒネで、中等度（Moderate）にはブプロピオン、ドロナビノール、ナビロン、メトクロプラミド、アヘン、シブトラミン、テデュグルチドなどがあります。制酸薬（酸化マグネシウム、水酸化アルミニウム、炭酸カルシウムなど）は軽度（Minor）です。
- **依存・耐性**：不眠症などへの長期使用では、依存や耐性に注意が必要です。

添付文書の警告・禁忌の内容は確認できていないため、詳細は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 第 1 位の三叉神経腫瘍には臨床試験も文献もなく、抗腫瘍作用の機序的根拠もありません。モデル予測のみ（L5）で、日本では販売されており、販売承認には有効なものがあります（件数はクイック概要を参照）。
- 参考までに、他の予測候補の状況は以下のとおりです。
  - 不眠症：L3、Research Question。ロラゼパムの RCT が 1 件あります。
  - 反射てんかん系（読書誘発発作、thinking seizures、micturation-induced seizures など）：L4、機序的には妥当ですが、エビデンスは間接的です。

<!-- review:begin jp-lic-20261117-lorazepam-2 -->

> **確認による訂正（2026-11-17）**：元の記載は「7 件の販売承認はすべて有効です。」でした。訂正：医薬品マスター（薬価基準収載品目）の 2026-11-12 全件ファイルでは、次の承認が経過措置期間満了などにより薬価基準から削除されています（671170471（廃止年月日 2026-03-31）、622707100（廃止年月日 2026-03-31）、671170470（廃止年月日 2026-03-31））。薬価基準からの削除は承認の取消しを意味するものではなく、承認状況はこのデータでは確認できません。出典：[医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx)。

<!-- review:end jp-lic-20261117-lorazepam-2 -->

**進める場合に必要なもの：**
- 三叉神経腫瘍については、機序の裏付けとなる前臨床・臨床データ（なければ追加検討は不要）
- 添付文書（PMDA）の警告・禁忌の取得と、安全性の事前確認
- DrugBank からの作用機序（MOA）データの補充
- 不眠症を優先候補として検討する場合は、現行の適応を持つ他の催眠薬と比較する文献精査と、依存・耐性・相互作用リスクの評価

<!-- review:begin jp-lic-20261112-lorazepam-1 -->

> **確認による訂正（2026-11-12）**：元の記載は「不眠症を優先候補として検討する場合は、現行の適応を持つ他の催眠薬と比較する文献精査と、依存・耐性・相互作用リスクの評価／市販が取り消されているため、再導入や製剤供給の可否の確認」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-05 のデータ）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261112-lorazepam-1 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-12 | 削除：「市販が取り消されているため、再導入や製剤供給の可否の確認」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-17 | 訂正：承認の件数・状態を医薬品マスターの最新収載状況に合わせました | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx) |
| 2026-11-17 | 訂正：承認の件数・状態を医薬品マスターの最新収載状況に合わせました | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx) |
| 2026-11-17 | 表：671170471 は有効ではなく薬価基準から削除済み | プログラム生成の承認情報表に置き換え（元の対応：訂正） | [医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx) |
| 2026-12-01 | クイック概要「既存適応症」：神経症における不安（抗不安薬、抗けいれん薬、マイナートランキライザー）→神経症における不安・緊張・抑うつ、心身症（自律神経失調症、心臓神経症）における身… | 訂正 | [添付文書（効能または効果）：ワイパックス錠0.5（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00004628）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00004628)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：神経症における不安（抗不安薬、抗けいれん薬、マイナートランキライザー）→神経症における不安・緊張・抑うつ、心身症（自律神経失調症、心臓神経症）における身… | 訂正 | [添付文書（効能または効果）：ワイパックス錠0.5（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00004628）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00004628)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 5 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 2 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ワイパックス

**販売名（規格別）**：ロラゼパム1mg錠、ロラゼパム錠0.5mg、ロラゼパム錠1mg、ワイパックス錠0.5 0.5mg、ワイパックス錠1.0 1mg
<!-- brand-names:end -->

