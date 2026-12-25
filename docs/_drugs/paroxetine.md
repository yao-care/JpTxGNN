---
layout: default
title: Paroxetine
parent: モデル予測のみ
nav_order: 236
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-01
monitor_inn: "Paroxetine"
predicted_indications: ["Ohdo syndrome and variants"]
description: "Paroxetine：予測新適応症はOhdo 症候群および類縁疾患 (Ohdo syndrome and variants)（エビデンスレベル L5）。薬価基準の品目：22 件以上"
---

# Paroxetine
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

## Paroxetine: Ohdo 症候群および類縁疾患 (Ohdo syndrome and variants)
{: .text-alpha }

## 一言要約

パロキセチンは選択的セロトニン再取り込み阻害薬（SSRI）で、元々は抗うつ薬として使用されていました。
TxGNN モデルは最上位の予測として **Ohdo 症候群および類縁疾患 (Ohdo syndrome and variants)** を挙げていますが、この予測を裏付ける臨床試験や文献はなく、モデル予測のみです。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | うつ病・うつ状態／パニック障害／強迫性障害／社会不安障害／外傷後ストレス障害（製剤により異なる） |
| 予測新規適応症 | Ohdo 症候群および類縁疾患 (Ohdo syndrome and variants) |
| TxGNN 予測スコア | 0.9911 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 20 件以上） |
| 承認番号数 | 22 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-paroxetine-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（パキシルCR錠6.25mg、パロキセチン錠5mg「明治」）の効能又は効果は「うつ病・うつ状態／パニック障害／強迫性障害／社会不安障害／外傷後ストレス障害（製剤により異なる）」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：パキシルCR錠6.25mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00067871、2025年12月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00067871)；[添付文書（効能又は効果）：パロキセチン錠5mg「明治」 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00060582、2025年7月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00060582)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-paroxetine-1 -->

※最上位候補（Ohdo 症候群）のみの評価です。他の候補の評価は「結論と次のステップ」に示します。

## この予測が妥当である理由

米国 FDA が承認した Paroxetine の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「大うつ病性障害（MDD）、パニック障害（PD）、社交不安障害（SAD）及び月経前不快気分障害（PMDD）の治療におけるPAXIL CRの作用機序は不明であるが、神経細胞におけるセロトニン（5-HT）の再取り込み阻害に起因する中枢神経系のセロトニン作動性活性の増強に関連すると推定されている。」英語原文："The mechanism of action of PAXIL CR in the treatment of major depressive disorder (MDD), panic disorder (PD), social anxiety disorder (SAD), and premenstrual dysphoric disorder (PMDD) is unknown, but is presumed to be linked to potentiation of serotonergic activity in the central nervous system resulting from inhibition of neuronal reuptake of serotonin (5-HT)."（[DailyMed: Paxil Cr (paroxetine hydrochloride) prescribing information, Apotex Corp](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=483bd97f-c4d0-4e23-aaa8-6334f4471e0c)、版 2026-09-30、参照日 2026-11-19）。既知の情報によると、パロキセチンは SSRI に分類され、セロトニンの再取り込みを阻害してシナプスのセロトニン濃度を高めることで、うつ病に対する有効性が確立されています。

しかし、Ohdo 症候群は KAT6B 関連の発達障害症候群であり、セロトニン再取り込み阻害との間に妥当な機序的関連は見当たりません。この予測を支えているのは TxGNN のスコアだけで、実質的な裏付けはないと考えられます。

なお、2 位以下の予測には妥当性の高いものがあります。メランコリー型うつ病は既存の適応症に近く、真の再利用というより本来の使用に近いものです。神経症性うつ病は旧来の診断名で、既存のうつ病適応と重なります。

## 臨床試験エビデンス

最上位候補（Ohdo 症候群および類縁疾患）に関連する臨床試験の登録は、現在ありません。

参考として、2 位以下の候補で確認された主な試験を示します。

| 試験番号 | 対象疾患 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|---------|--------|------|----------|---------|
| [NCT01916824](https://clinicaltrials.gov/study/NCT01918824) | メランコリー（大うつ病） | Phase 4 | 完了 | 53 | 大うつ病における意思決定への治療効果を評価（薬剤名は題名に明記なし） |
| [NCT02852577](https://clinicaltrials.gov/study/NCT02852577) | 広場恐怖症（パニック障害） | Phase 4 | 完了 | 120 | 広場恐怖症を伴う／伴わないパニック障害で、クロナゼパムとパロキセチンを比較する無作為化試験 |
| [NCT00000368](https://clinicaltrials.gov/study/NCT00000368) | 広場恐怖症（パニック障害） | Phase 3 | 完了 | 379 | パニック障害における認知行動療法の長期戦略（薬剤アームは未確認） |

## 文献エビデンス

最上位候補（Ohdo 症候群および類縁疾患）に関連する文献は、現在ありません。

参考として、2 位以下の候補で確認された主な文献を示します。

| PMID | 年 | タイプ | ジャーナル | 対象 | 主な知見 |
|------|-----|------|------|------|---------|
| [38014714](https://pubmed.ncbi.nlm.nih.gov/38014714/) | 2023 | メタ解析 | Cochrane Database Syst Rev | 広場恐怖症（パニック障害） | 成人パニック障害の薬物療法のネットワークメタ解析 |
| [10665629](https://pubmed.ncbi.nlm.nih.gov/10665629/) | 1999 | RCT | J Clin Psychiatry | 広場恐怖症（パニック障害） | パロキセチン、クロミプラミン、認知療法を比較したプラセボ対照試験 |
| [8739658](https://pubmed.ncbi.nlm.nih.gov/8739658/) | 1996 | RCT | Acta Psychiatr Scand | 神経症性うつ病 | 一般診療でのパロキセチンとアミトリプチリンの比較。効果は同等 |
| [1487627](https://pubmed.ncbi.nlm.nih.gov/1487627/) | 1992 | コホート（メタ解析） | Int Clin Psychopharmacol | メランコリー型うつ病 | メランコリー患者でプラセボより有意に優れ、用量反応関係を確認 |
| [11110016](https://pubmed.ncbi.nlm.nih.gov/11110016/) | 2000 | レビュー | Int Clin Psychopharmacol | 広場恐怖症 | SSRI（パロキセチンを含む）はパニック障害・広場恐怖症でプラセボより優れる |
| [9595892](https://pubmed.ncbi.nlm.nih.gov/9595892/) | 1998 | 症例報告 | J Psychiatry Neurosci | 失調型パーソナリティ障害 | 強迫性障害・神経性やせ症を合併する患者での使用例 |

<!-- review:begin jp-lt-20261225-paroxetine-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Paroxetine を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT00677352](https://clinicaltrials.gov/study/NCT00677352) | A Study Of Sertraline Compared With Paroxetine In The Treatment Of Panic Disorder | Phase 4 | Completed | 321 | Pfizer Investigational Site | 2008-05 – 2010-02 |
| [NCT00519012](https://clinicaltrials.gov/study/NCT00519012) | Benefits of Switching Antidepressants Following Early Nonresponse | Phase 4 | Unknown | 200 | Oizumi Hospital | 2007-08 – 2010-12 |
| [NCT00812812](https://clinicaltrials.gov/study/NCT00812812) | Paxil Japanese Post Marketing Paediatric Study in Depression (Double-blind, Placebo Controlled Study) | Phase 4 | Terminated | 56 | GSK Investigational Site | 2009-03 – 2011-02 |
| [NCT00866294](https://clinicaltrials.gov/study/NCT00866294) | Controlled-release Paroxetine in Major Depressive Disorder (Double-blind, Placebo-controlled Study) | Phase 3 | Completed | 416 | GSK Investigational Site | 2009-04 – 2010-02 |
| [NCT00318669](https://clinicaltrials.gov/study/NCT00318669) | Social Anxiety Disorder Study Of Paroxetine | Phase 3 | Completed | 390 | GSK Investigational Site | 2005-12 – 2006-11 |
| [NCT00264654](https://clinicaltrials.gov/study/NCT00264654) | Long-term Study Of Paroxetine in Women and Men | Phase 3 | Completed | 50 | GSK Investigational Site | 2005-10 – 2005-11 |
| [NCT00557622](https://clinicaltrials.gov/study/NCT00557622) | Clinical Evaluation of BRL29060A (Paroxetine Hydrochloride Hydrate) in Posttraumatic Stress Disorder (PTSD) | Phase 2 | Terminated | 5 | GSK Investigational Site | 2008-01-25 – 2008-12-11 |
| [NCT01000857](https://clinicaltrials.gov/study/NCT01000857) | Repeat Dose Study of Controlled-Release Paroxetine Tablets and Immediate-Release Paroxetine Tablets in Healthy Japanese Male Subjects | Phase 1 | Completed | 26 | GSK Investigational Site | 2009-11-05 – 2010-02-25 |
| [NCT00938184](https://clinicaltrials.gov/study/NCT00938184) | Single Dose Study of Controlled-Release Paroxetine Tablets in Healthy Japanese Male Subjects | Phase 1 | Completed | 18 | GSK Investigational Site | 2009-07-14 – 2009-09-02 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 9 件のうち 9 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-paroxetine-1 -->

## 日本市販情報

承認の例を示します。

<!-- review:begin jp-lic-20261106-paroxetine-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「取り消された承認の例を示します。」でした。削除：医薬品マスター（薬価基準収載品目）の収載情報と一致しない記載でした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-paroxetine-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622134001 | パロキセチン錠２０ｍｇ「明治」 | 有効 |
| 622141601 | パロキセチン錠２０ｍｇ「トーワ」 | 有効 |
| 622145801 | パロキセチン錠２０ｍｇ「タカタ」 | 有効 |
| 622161002 | パロキセチン錠２０ｍｇ「ニプロ」 | 有効 |
| 622168401 | パロキセチン錠２０ｍｇ「サワイ」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-paroxetine-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Paroxetine のデータには医薬品コードが 22 件あり、うち有効が 20 件、薬価基準から削除済みが 2 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠 | 3 |
| 規格・剤形 | 錠２０ｍｇ「明治」 | 1 |
| 規格・剤形 | 錠１０ｍｇ「トーワ」 | 1 |
| 規格・剤形 | 錠２０ｍｇ「タカタ」 | 1 |
| 規格・剤形 | 錠２０ｍｇ「トーワ」 | 1 |
| 規格・剤形 | 錠５ｍｇ「日新」 | 1 |
| 規格・剤形 | 錠２０ｍｇ「ニプロ」 | 1 |
| 規格・剤形 | 錠２０ｍｇ「オーハラ」 | 1 |
| 規格・剤形 | ほか 10 種類 | 10 |
| 単剤／配合剤 | 単剤 | 20 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 20 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-paroxetine-1 -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連疾患**（添付文書の記載ではありません）：てんかん、双極性障害、大うつ病性障害、肝疾患、胆嚢疾患、血液凝固疾患、悪性症候群、ADH 不適合分泌症候群、腎性 ADH 不適合症候群、セロトニン症候群、薬剤性アカシジア
- **薬物相互作用**（100 件を検出、うち重大度 Major の例）：ブプロピオン、ロルカセリン、ジエチルプロピオン、ドラセトロン、エリグルスタット、パロノセトロン、フェンテルミン。中等度の例として、モルヒネ、アセチルサリチル酸、シメチジン、クラリスロマイシン、グリメピリド、レパグリニドなどがあります。

警告および禁忌の詳細は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**（最上位候補 Ohdo 症候群について）

**理由：**
- Ohdo 症候群は臨床試験・文献が皆無で、機序的な関連も認められず、TxGNN のスコアのみが根拠です。
- ただし、うつ病関連の 2 つは既存適応に近く、新規性は低いと考えられます。

**進める場合に必要なもの：**
- 添付文書の警告・禁忌の確認（現在データなし。安全性評価の前提条件）
- 詳細な作用機序データ（DrugBank などから取得）
- 日本での現在の流通状況の確認
- 失調型・妄想性など他のパーソナリティ障害候補（L4〜L5）は、直接的な根拠が得られるまで保留

<!-- review:begin jp-lic-20261106-paroxetine-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「日本での取り消し理由と現在の流通状況の確認」でした。削除：医薬品マスター（薬価基準収載品目）の収載情報と一致しない記載でした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-paroxetine-2 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「取り消された」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「取り消し理由と」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Paxil Cr (paroxetine hydrochloride) prescribing information, Apotex Corp](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=483bd97f-c4d0-4e23-aaa8-6334f4471e0c) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→うつ病・うつ状態／パニック障害／強迫性障害／社会不安障害／外傷後ストレス障害（製剤により異… | 訂正 | [添付文書（効能又は効果）：パキシルCR錠6.25mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00067871、2025年12月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00067871)；[添付文書（効能又は効果）：パロキセチン錠5mg「明治」 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00060582、2025年7月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00060582)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 20 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 9 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：パキシルCR

**販売名（規格別）**：パキシルCR錠12.5mg、パキシルCR錠25mg、パキシルCR錠6.25mg、パロキセチンOD錠10mg、パロキセチンOD錠20mg、パロキセチンOD錠5mg、パロキセチン塩酸塩10mg錠、パロキセチン塩酸塩20mg錠、パロキセチン塩酸塩5mg錠、パロキセチン錠10mg、パロキセチン錠20mg、パロキセチン錠5mg
<!-- brand-names:end -->

