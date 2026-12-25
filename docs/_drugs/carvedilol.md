---
layout: default
title: Carvedilol
parent: モデル予測のみ
nav_order: 63
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-01
description: "Carvedilol：予測新適応症は悪性高血圧性腎疾患 (malignant hypertensive renal disease)（エビデンスレベル L5）。既存適応症：本態性高血圧症（軽症〜中等症）、腎実質性高血圧症、狭心症、虚血性心疾患又は拡張型心筋症に基づく慢性心不全、頻脈性心房細動"
monitor_inn: "Carvedilol"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "Braddock syndrome"]
---

# Carvedilol
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **4** 件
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

## カルベジロール：高血圧・狭心症・心筋症から悪性高血圧性腎疾患へ
{: .text-alpha }

## 一言要約

カルベジロールは α1β 遮断薬で、元々本態性高血圧症、狭心症、拡張型心筋症、頻脈性心房細動の治療に使用されていました。
TxGNN モデルは**悪性高血圧性腎疾患 (malignant hypertensive renal disease)** に有効である可能性を予測していますが、この疾患を直接支持する臨床試験や文献はありません。
予測はモデルによるもののみ (エビデンスレベル L5) で、現時点では**保留 (Hold)** が妥当です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 本態性高血圧症（軽症〜中等症）、腎実質性高血圧症、狭心症、虚血性心疾患又は拡張型心筋症に基づく慢性心不全、頻脈性心房細動 |
| 予測新規適応症 | 悪性高血圧性腎疾患 (malignant hypertensive renal disease) |
| TxGNN 予測スコア | 0.9955 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 20 件以上） |
| 承認番号数 | 21 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201o-carvedilol-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／本態性高血圧症、狭心症、拡張型心筋症、頻脈性心房細動（血圧降下薬、α1β遮断薬）」でした。訂正：添付文書（アーチスト錠1.25mg）の効能・効果は「本態性高血圧症（軽症〜中等症）、腎実質性高血圧症、狭心症、虚血性心疾患又は拡張型心筋症に基づく慢性心不全、頻脈性心房細動」です。「本態性高血圧症、狭心症、拡張型心筋症、頻脈性心房細動（血圧降下薬、α1β遮断薬）」は効能・効果の一部しか載せていないか、薬効分類名を含んでいます（2026-12-01 確認）。出典：[添付文書（効能または効果）：アーチスト錠1.25mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00049146）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00049146)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-carvedilol-1 -->

## この予測が妥当である理由

米国 FDA が承認した Carvedilol の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「COREGはラセミ混合物であり、非選択的β-アドレナリン受容体遮断作用はS(-)エナンチオマーに存在し、α1-アドレナリン遮断作用はR(+)およびS(-)の両エナンチオマーに同等の強さで存在する。COREGは内因性交感神経刺激作用を有さない。」英語原文："COREG is a racemic mixture in which nonselective β-adrenoreceptor blocking activity is present in the S(-) enantiomer and α1-adrenergic blocking activity is present in both R(+) and S(-) enantiomers at equal potency. COREG has no intrinsic sympathomimetic activity."（[DailyMed: Coreg (carvedilol) prescribing information, Waylis Therapeutics LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=07c619c6-4a0c-445e-94fa-664a54f68a39)、版 2026-07-31、参照日 2026-11-19）。既知の情報によると、カルベジロールは α1 遮断作用と β 遮断作用を併せ持つ血圧降下薬で、本態性高血圧症などで使用されてきました。

悪性高血圧性腎疾患は、重度の高血圧による腎障害です。カルベジロールの血圧低下作用と血管抵抗の低下作用は、機序的にはこの病態に関連し得ます。ただし、これは推測の域を出ず、裏付けとなる臨床・文献データはありません。

## 臨床試験エビデンス

現在、予測新規適応症（悪性高血圧性腎疾患）に関連する臨床試験の登録はありません。

参考として、他の予測疾患には次の試験がありました。

| 予測疾患 | 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|---------|--------|------|----------|---------|
| 慢性肺性心疾患 | [NCT00517725](https://clinicaltrials.gov/study/NCT00517725) | Phase 4 | 完了 | 60 | 心不全におけるネビボロール、ビソプロロール、カルベジロールの運動耐容能・低酸素・肺機能への影響の比較（心不全集団で、肺性心そのものではない） |
| 慢性肺性心疾患 | [NCT00384566](https://clinicaltrials.gov/study/NCT00384566) | Phase 4 | 中止 (Withdrawn) | 0 | 心不全でのカルベジロールとメトプロロールの呼吸機能評価（登録 0 例で結果なし） |
| 脳血管障害 | [NCT00741585](https://clinicaltrials.gov/study/NCT00741585) | Phase 4 | 完了 | 21,983 | 24 時間血圧パターンの予後的価値（カルベジロール特異的ではなく、一般的な血圧・脳血管リスクの参考情報のみ） |

## 文献エビデンス

悪性高血圧性腎疾患に直接関連する文献はありません。参考として、他の予測疾患に関する主な文献を示します。

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [17336720](https://pubmed.ncbi.nlm.nih.gov/17336720/) | 2007 | RCT | J Am Coll Cardiol | 心不全 (COMET) で、カルベジロールがメトプロロールより血管イベントを抑制（脳血管障害の間接的参考） |
| [31544227](https://pubmed.ncbi.nlm.nih.gov/31544227/) | 2019 | Meta-analysis | Cochrane Database Syst Rev | 心臓手術における周術期β遮断薬の効果 |
| [26844454](https://pubmed.ncbi.nlm.nih.gov/26844454/) | 2016 | Cohort | Medicine | 心不全と COPD を併発する患者でのβ遮断薬使用と生存（台湾の全国調査） |
| [12490274](https://pubmed.ncbi.nlm.nih.gov/12490274/) | 2002 | Cohort | J Heart Lung Transplant | 心不全と COPD/喘息を併発する患者でのカルベジロールの忍容性 |
| [26291659](https://pubmed.ncbi.nlm.nih.gov/26291659/) | 2015 | Animal | Eur J Pharmacol | 慢性間欠的低酸素で誘発したラットの高血圧をカルベジロールが改善 |
| [10950380](https://pubmed.ncbi.nlm.nih.gov/10950380/) | 2000 | Animal | J Cereb Blood Flow Metab | 一過性局所脳虚血モデルでカルベジロールが神経保護作用を示した |

<!-- review:begin jp-lt-20261225-carvedilol-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Carvedilol を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT01155635](https://clinicaltrials.gov/study/NCT01155635) | Carvedilol Post-intervention Long-term Administration in Large-scale Trial | Phase 4 | Completed | 801 | Division of Cardiology, Kyoto University Hospital | 2010-07 – 2017-03 |
| [NCT01243827](https://clinicaltrials.gov/study/NCT01243827) | Comparison of Effect of cARvedilol Compared To bISoprolol on cenTral Pulse Pressure in Hypertension (ARTIST) Study | Phase 4 | Unknown | 200 | Iwakuni City Medical Center | 2010-11 – 2013-04 |
| [NCT00606775](https://clinicaltrials.gov/study/NCT00606775) | The Preventive Efficacy of Carvedilol on Cardiac Dysfunction in Duchenne Muscular Dystrophy | Phase 4 | Unknown | 60 | Suzuka Hospial | 2007-12 – 2012-12 |
| [NCT00198614](https://clinicaltrials.gov/study/NCT00198614) | Carvedilol Versus Metoprolol for the Prevention of Atrial Fibrillation After Off-Pump Coronary Bypass Surgery | N/A | Completed | 650 | National Cardiovascular Center | 2005-01 |
| [NCT02137733](https://clinicaltrials.gov/study/NCT02137733) | The Cardiac Insufficiency BIsoprolol Study in Japanese Patients With Chronic Heart Failure (CIBIS-J) | N/A | Unknown | 220 | Banbuntane Hotokukai Hospital • Chukyo Hospital • Nagoya City University Hospital ほか 107 施設 | 2013-06 |
| [NCT00742508](https://clinicaltrials.gov/study/NCT00742508) | A Phase I/II Clinical Study of SK&F-105517-D in Japanese Patients With Chronic Heart Failure | Phase 1 | Completed | 41 | GSK Investigational Site | 2008-08-28 – 2009-08-21 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 6 件のうち 6 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-carvedilol-1 -->

## 日本市販情報

件数と状態はクイック概要と下表のとおりです。以下は主な承認です。

<!-- review:begin jp-lic-20261201s-carvedilol-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本ではカルベジロールの有効な承認が 20 件あり、販売されています。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-carvedilol-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 612140703 | アーチスト錠２０ｍｇ | 有効 |
| 670462040 | アーチスト錠２．５ｍｇ（選） | 薬価削除（2026-03-31） |
| 672140702 | アーチスト錠１０ｍｇ（選） | 有効 |
| 622095602 | カルベジロール錠２０ｍｇ「ニプロ」 | 有効 |
| 621470201 | カルベジロール錠１０ｍｇ「トーワ」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-carvedilol-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Carvedilol のデータには医薬品コードが 21 件あり、うち有効が 20 件、薬価基準から削除済みが 1 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠２０ｍｇ「ニプロ」 | 1 |
| 規格・剤形 | 錠２．５ｍｇ「Ｍｅ」 | 1 |
| 規格・剤形 | 錠１０ｍｇ「トーワ」 | 1 |
| 規格・剤形 | 錠１．２５ｍｇ「トーワ」 | 1 |
| 規格・剤形 | 錠２．５ｍｇ「トーワ」 | 1 |
| 規格・剤形 | 錠２．５ｍｇ「ＤＳＥＰ」 | 1 |
| 規格・剤形 | 錠１０ｍｇ「ニプロ」 | 1 |
| 規格・剤形 | 錠１０ｍｇ「ＮＩＧ」 | 1 |
| 規格・剤形 | ほか 12 種類 | 12 |
| 単剤／配合剤 | 単剤 | 20 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 20 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-carvedilol-1 -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連疾患**：肝不全、気管支炎、喘息（内因性・アレルギー性を含む）、糖尿病、糖尿病性ケトアシドーシス、低血圧、末梢血管疾患（間欠性跛行、末梢動脈疾患を含む）、房室ブロック、肺気腫、気管支疾患、異型狭心症、洞不全症候群、アナフィラキシー、術中虹彩緊張低下症候群。
  これは TxGNN モデル（ディープラーニング）のスコアであり、関連する疾患間でモデルが学習した類似性を反映している可能性があります。生物学的エビデンスではなく、添付文書の記載でもありません。
- **薬物相互作用**（100 件を確認、主なもの）：
  - 重大 (Major)：エピネフリン
  - 中等度 (Moderate)：ヒドロコルチゾン、ヒヨスチアミン、ブプロピオン、トリアムシノロン、モルヒネ、アトロピン、デキサメタゾン、ロルカセリン、ベタメタゾン、ブデソニド、カナグリフロジン、アセトヘキサミド、各種カルシウム製剤
  - 軽微 (Minor)：アセチルサリチル酸、水酸化アルミニウム、アタパルジャイト

添付文書の警告・禁忌の記載は確認できていないため、添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
悪性高血圧性腎疾患への予測は TxGNN スコアのみに基づき、臨床試験・文献による裏付けがありません。

<!-- review:begin jp-lic-20261106-carvedilol-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「悪性高血圧性腎疾患への予測は TxGNN スコアのみに基づき、臨床試験・文献による裏付けがありません。日本でも現在有効な承認がなく、添付文書の安全性情報も未確認のため、先に進める根拠が不足しています。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-carvedilol-1 -->

**進める場合に必要なもの：**
- 添付文書（警告・禁忌）の取得と確認
- 詳細な作用機序データ (MOA) の補充
- 悪性高血圧性腎疾患に対する臨床・前臨床エビデンスの調査
- 既存適応症との類似性、投与経路の適合性の評価
- 悪性高血圧という重症病態での安全性（急激な降圧リスクなど）の検討

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本でも現在有効な承認がなく、添付文書の安全性情報も未確認のため、先に進める根拠が不足しています」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Coreg (carvedilol) prescribing information, Waylis Therapeutics LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=07c619c6-4a0c-445e-94fa-664a54f68a39) |
| 2026-12-01 | 「日本ではカルベジロールの有効な承認が 20 件あり、販売されています。」→件数と状態はクイック概要と下表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：本態性高血圧症、狭心症、拡張型心筋症、頻脈性心房細動（血圧降下薬、α1β遮断薬）→本態性高血圧症（軽症〜中等症）、腎実質性高血圧症、狭心症、虚血性心疾患又は拡張型… | 訂正 | [添付文書（効能または効果）：アーチスト錠1.25mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00049146）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00049146)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：本態性高血圧症、狭心症、拡張型心筋症、頻脈性心房細動（血圧降下薬、α1β遮断薬）→本態性高血圧症（軽症〜中等症）、腎実質性高血圧症、狭心症、虚血性心疾患又は拡張型… | 訂正 | [添付文書（効能または効果）：アーチスト錠1.25mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00049146）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00049146)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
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

**商品名**：アーチスト

**販売名（規格別）**：アーチスト錠10mg、アーチスト錠2.5mg、アーチスト錠20mg、カルベジロール1.25mg錠、カルベジロール10mg錠、カルベジロール2.5mg錠、カルベジロール20mg錠、カルベジロール錠1.25mg、カルベジロール錠10mg、カルベジロール錠2.5mg、カルベジロール錠20mg
<!-- brand-names:end -->

