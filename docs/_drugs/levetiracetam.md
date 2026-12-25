---
layout: default
title: Levetiracetam
parent: モデル予測のみ
nav_order: 208
evidence_level: L5
indication_count: 1
monitor_inn: "Levetiracetam"
predicted_indications: ["beta-ketothiolase deficiency"]
last_modified_at: 2026-12-01
description: "Levetiracetam：予測新適応症はβ-ケトチオラーゼ欠損症 (beta-ketothiolase deficiency)（エビデンスレベル L5）。薬価基準の品目：20 件以上"
---

# Levetiracetam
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

## レボチラセタム：抗てんかん薬 → β-ケトチオラーゼ欠損症 (beta-ketothiolase deficiency)
{: .text-alpha }

## 一言要約

レボチラセタムは抗てんかん薬として使用されてきた薬です。
TxGNN モデルは **β-ケトチオラーゼ欠損症 (beta-ketothiolase deficiency)** に有効である可能性を予測していますが、現在この方向性を支持する臨床試験は **0 件**、文献も **0 編**です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | てんかん患者の部分発作（二次性全般化発作を含む）／他の抗てんかん薬で十分な効果が認められないてんかん患者の強直間代発作に対する抗てんかん薬との併用療法／注射は経口投与ができない場合の代替療法及びてんかん重積状態 |
| 予測新規適応症 | β-ケトチオラーゼ欠損症 (beta-ketothiolase deficiency) |
| TxGNN 予測スコア | 0.9990 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 20 件以上） |
| 承認番号数 | 20 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-levetiracetam-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（イーケプラ錠250mg、イーケプラ点滴静注500mg）の効能又は効果は「てんかん患者の部分発作（二次性全般化発作を含む）／他の抗てんかん薬で十分な効果が認められないてんかん患者の強直間代発作に対する抗てんかん薬との併用療法／注射は経口投与ができない場合の代替療法及びてんかん重積状態」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：イーケプラ錠250mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00058813、2026年3月 改訂（第6版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00058813)；[添付文書（効能又は効果）：イーケプラ点滴静注500mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00063084、2024年4月 改訂（第6版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00063084)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-levetiracetam-1 -->

## この予測が妥当である理由

米国 FDA が承認した Levetiracetam の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「レベチラセタムが抗てんかん作用を発揮する正確な機序は不明である。ラット脳組織において、レベチラセタムの飽和性かつ立体選択的な神経結合部位が報告されている。実験データから、この結合部位は小胞エキソサイトーシスの調節に関与すると考えられているシナプス小胞タンパク質SV2Aであることが示されている。」英語原文："The precise mechanism(s) by which levetiracetam exerts its antiepileptic effect is unknown. A saturable and stereoselective neuronal binding site in rat brain tissue has been described for levetiracetam. Experimental data indicate that this binding site is the synaptic vesicle protein SV2A, thought to be involved in the regulation of vesicle exocytosis."（[DailyMed: Keppra (levetiracetam) prescribing information, UCB, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c6d5784d-abf9-45fe-ac5a-d5c53bd50f7e)、版 2026-11-11、参照日 2026-11-19）。

β-ケトチオラーゼ欠損症は、イソロイシンとケトン体の代謝に関わる先天代謝異常症です。レベチラセタムとの間に既知の機序的なつながりはなく、症候性のてんかん発作に対する間接的な役割が考えられる程度です。

本予測を裏付ける臨床データや文献は、現時点で確認されていません。したがって、この予測はモデルによる仮説の段階にとどまります。

<!-- review:begin jp-lt-20261225-levetiracetam-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Levetiracetam を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT01491113](https://clinicaltrials.gov/study/NCT01491113) | Pharmacokinetic (PK) Study in Japanese Non-epileptic Renal Impaired Patients | Phase 4 | Completed | 30 | 1 • 2 | 2011-11 – 2012-11 |
| [NCT00367432](https://clinicaltrials.gov/study/NCT00367432) | A Long Term Follow up Administration Study of L059 (Levetiracetam) in Epilepsy Patients With Partial Onset Seizures | Phase 3 | Completed | 398 | Aichi-gun • Nagoya • Hirosaki ほか 50 施設 | 2006-07 – 2010-12 |
| [NCT01228747](https://clinicaltrials.gov/study/NCT01228747) | A Double-blind, Placebo-controlled Study of Levetiracetam in Epilepsy Patients With Generalized Tonic-clonic Seizures (Except Partial Seizures Evolvin… | Phase 3 | Completed | 361 | 152 • 112 • 113 ほか 36 施設 | 2010-10 – 2014-05 |
| [NCT00280696](https://clinicaltrials.gov/study/NCT00280696) | A Double-blind Confirmatory Trial of Levetiracetam in Epilepsy Patients With Partial Onset Seizures | Phase 3 | Completed | 352 | Aichi-gun • Nagoya • Nayoga ほか 33 施設 | 2005-11 – 2007-11 |
| [NCT01063764](https://clinicaltrials.gov/study/NCT01063764) | An Open Label Study of Levetiracetam in Japanese Pediatric Patients With Partial Seizures | Phase 3 | Completed | 73 | 21 • 12 • 22 ほか 26 施設 | 2010-01 – 2013-10 |
| [NCT01506882](https://clinicaltrials.gov/study/NCT01506882) | An Open Label Study of Levetiracetam Monotherapy in Patients With Newly Diagnosed Focal Epilepsy | Phase 3 | Completed | 71 | 19 • 33 • 21 ほか 24 施設 | 2011-12 – 2015-04 |
| [NCT01398956](https://clinicaltrials.gov/study/NCT01398956) | An Open Label Study of L059 (Levetiracetam) in Japanese Epilepsy Subjects With Generalized Tonic-clonic Seizures | Phase 3 | Completed | 44 | 152 • 112 • 113 ほか 29 施設 | 2011-06 – 2016-04 |
| [NCT03340064](https://clinicaltrials.gov/study/NCT03340064) | A Study of Levetiracetam as Monotherapy or Adjunctive Treatment of Partial Seizures in Pediatric Epileptic Subjects Ranging From 1 Month to Less Than… | Phase 3 | Completed | 38 | Ep0100 15 • EP0100 3 • EP0100 6 ほか 18 施設 | 2017-11-30 – 2023-07-28 |
| [NCT01292837](https://clinicaltrials.gov/study/NCT01292837) | A Study of Levetiracetam in Japanese Pediatric Patients With Generalized Tonic-clonic Seizures | Phase 3 | Completed | 13 | 191 • 184 • 309 ほか 23 施設 | 2011-02 – 2013-06 |
| [NCT01407523](https://clinicaltrials.gov/study/NCT01407523) | An Open Label Study of L059 Intravenous (IV) in Japanese Epilepsy Subjects With Partial Onset Seizures | Phase 2 | Completed | 16 | 1 • 2 • 3 ほか 1 施設 | 2011-07 – 2012-02 |
| [NCT01725009](https://clinicaltrials.gov/study/NCT01725009) | Multiple-dose Study of Levetiracetam Injection in Japanese and Caucasian Healthy Males | Phase 1 | Completed | 32 | 01 | 2012-10 – 2012-12 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 11 件のうち 11 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-levetiracetam-1 -->

## 日本市販情報

日本では単剤の承認があり、一覧は一部のみの可能性があります（最新の件数と状態はクイック概要と日本市販情報の表にあります）。主な承認は以下のとおりです。

<!-- review:begin jp-lic-20261201p-levetiracetam-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では単剤の承認が計 20 件あり、そのうち少なくとも一部の記録が含まれています（一覧は一部のみの可能性があります）。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201p-levetiracetam-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622308401 | イーケプラ点滴静注５００ｍｇ ５ｍＬ | 有効 |
| 671997401 | イーケプラ錠２５０ｍｇ（選） | 有効 |
| 622880001 | レベチラセタム錠２５０ｍｇ「日医工」 | 有効 |
| 622863701 | レベチラセタム錠５００ｍｇ「フェルゼン」 | 有効 |
| 622880201 | レベチラセタムドライシロップ５０％「日医工」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-levetiracetam-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Levetiracetam のデータには医薬品コードが 20 件あり、うち有効が 20 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 注５００ｍｇ ５ｍＬ | 1 |
| 規格・剤形 | 錠２５０ｍｇ「日医工」 | 1 |
| 規格・剤形 | 錠５００ｍｇ「フェルゼン」 | 1 |
| 規格・剤形 | シロップ５０％「日医工」 | 1 |
| 規格・剤形 | 錠２５０ｍｇ「明治」 | 1 |
| 規格・剤形 | 錠５００ｍｇ「サンド」 | 1 |
| 規格・剤形 | 錠２５０ｍｇ「トーワ」 | 1 |
| 規格・剤形 | 錠２５０ｍｇ「ＪＧ」 | 1 |
| 規格・剤形 | ほか 9 種類 | 9 |
| 単剤／配合剤 | 単剤 | 20 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 20 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-levetiracetam-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：100 件の相互作用が登録されています。中等度のものとして、モルヒネ（リポソーム製剤を含む）、ドロナビノール、メトクロプラミド、ナビロン、アヘン、シブトラミンが挙げられます。カルシトリオール、パントプラゾール、グリメピリド、メトホルミンなどは、重症度が不明です。

その他の安全性情報（警告・禁忌）については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測スコアは高いものの、臨床試験も文献もなく、機序的な裏付けもないため、エビデンスはモデル予測のみ（L5）です。

**進める場合に必要なもの：**
- 詳細な薬物作用機序データ（MOA）の取得
- 添付文書の警告・禁忌情報の確認
- β-ケトチオラーゼ欠損症との機序的関連を示す前臨床または臨床研究の有無の調査

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Keppra (levetiracetam) prescribing information, UCB, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c6d5784d-abf9-45fe-ac5a-d5c53bd50f7e) |
| 2026-12-01 | 「単剤の承認が計 20 件」→件数を書かず、クイック概要と表を参照 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→てんかん患者の部分発作（二次性全般化発作を含む）／他の抗てんかん薬で十分な効果が認められな… | 訂正 | [添付文書（効能又は効果）：イーケプラ錠250mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00058813、2026年3月 改訂（第6版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00058813)；[添付文書（効能又は効果）：イーケプラ点滴静注500mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00063084、2024年4月 改訂（第6版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00063084)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 20 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 11 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：イーケプラ

**販売名（規格別）**：イーケプラドライシロップ50%、イーケプラ点滴静注500mg 5mL、イーケプラ錠250mg、イーケプラ錠500mg、レベチラセタムDS50%、レベチラセタムドライシロップ50%、レベチラセタム点滴静注500mg 5mL、レベチラセタム粒状錠250mg、レベチラセタム粒状錠500mg、レベチラセタム錠250mg、レベチラセタム錠500mg
<!-- brand-names:end -->

