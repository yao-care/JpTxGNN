---
layout: default
title: Salmeterol
parent: モデル予測のみ
nav_order: 276
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-01
monitor_inn: "Salmeterol"
predicted_indications: ["respiratory malformation", "Rienhoff syndrome", "atopic eczema"]
description: "Salmeterol：予測新適応症は呼吸器奇形 (respiratory malformation)（エビデンスレベル L5）。薬価基準の品目：1 件（現在収載 1 件）"
---

# Salmeterol
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **3** 件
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

## Salmeterol: 呼吸器奇形 (respiratory malformation)
{: .text-alpha }

## 一言要約

サルメテロールは長時間作用型β2刺激薬 (LABA) です（日本での件数と状態はクイック概要と日本市販情報の表にあります）。
TxGNN モデルは**呼吸器奇形 (respiratory malformation)** に有効である可能性を予測していますが、この疾患を直接検討した研究はありません。関連する **2 件の臨床試験**（嚢胞性線維症、妊娠中の喘息治療）と**間接的な文献**があるのみです。

<!-- review:begin jp-lic-20261201s-salmeterol-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「サルメテロールは長時間作用型β2刺激薬 (LABA) で、日本で市販されています。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-salmeterol-1 -->

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 気管支喘息、慢性閉塞性肺疾患（慢性気管支炎、肺気腫）の気道閉塞性障害に基づく諸症状の緩解 |
| 予測新規適応症 | 呼吸器奇形 (respiratory malformation) |
| TxGNN 予測スコア | 0.9991 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 1 件／全 1 件） |
| 承認番号数 | 1 件（有効 1 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-salmeterol-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（セレベント50ディスカス）の効能又は効果は「気管支喘息、慢性閉塞性肺疾患（慢性気管支炎、肺気腫）の気道閉塞性障害に基づく諸症状の緩解」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：セレベント50ディスカス（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00070811、2025年12月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00070811)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-salmeterol-1 -->

## この予測が妥当である理由

米国 FDA が承認した Salmeterol の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「サルメテロールは選択的LABAである。in vitro試験において、サルメテロールはβ 2 -アドレナリン受容体に対してアルブテロールよりも少なくとも50倍高い選択性を示す。β 2 -アドレナリン受容体は気管支平滑筋における主要なアドレナリン受容体であり、β 1 -アドレナリン受容体は心臓における主要な受容体であるが、ヒトの心臓にもβ 2 -アドレナリン受容体が存在し、β-アドレナリン受容体全体の10%～50%を占める。」英語原文："Salmeterol is a selective LABA. In vitro studies show salmeterol to be at least 50 times more selective for beta 2 -adrenoceptors than albuterol. Although beta 2 -adrenoceptors are the predominant adrenergic receptors in bronchial smooth muscle and beta 1 -adrenoceptors are the predominant receptors in the heart, there are also beta 2 -adrenoceptors in the human heart comprising 10% to 50% of the total beta-adrenoceptors."（[DailyMed: Serevent Diskus (salmeterol xinafoate) prescribing information, GlaxoSmithKline LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=12d9728e-6b5c-4aee-bfb0-745e542ed2e4)、版 2022-10-10、参照日 2026-11-19）。既知の情報によると、サルメテロールはβ2アドレナリン受容体を刺激する長時間作用型の気管支拡張薬です。

β2刺激には、気道平滑筋の弛緩と線毛運動の促進が期待できます。そのため、線毛機能異常や気道クリアランスの低下を伴う先天性の気道疾患（嚢胞性線維症、原発性線毛運動異常症など）で、症状緩和につながる可能性があります。

ただし、「呼吸器奇形」は範囲が広く非特異的な疾患カテゴリです。上記の機序は構造的な奇形そのものを治療するものではなく、根拠は間接的です。現時点では、モデル予測を補足する仮説の段階にとどまります。

## 臨床試験エビデンス

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT00005110](https://clinicaltrials.gov/study/NCT00005110) | 適用なし | 中断 | 記載なし | 嚢胞性線維症におけるサルメテロールとアルブテロールの長期比較（1日2回吸入、6か月）。結果は未公開 |
| [NCT01681979](https://clinicaltrials.gov/study/NCT01681979) | 適用なし | 完了 | 1 | 妊娠中の喘息治療と妊娠転帰の関連を検討。安全性の周辺情報にとどまり、奇形に対する有効性を示すものではない |

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [34902004](https://pubmed.ncbi.nlm.nih.gov/34902004/) | 2022 | RCT | JAMA Pediatrics | 早産児に見られる肺機能低下に対する吸入ステロイド単独および LABA との併用の検討 |
| [20703071](https://pubmed.ncbi.nlm.nih.gov/20703071/) | 2010 | 症例報告 | Arerugi | 喘息として治療されていた原発性線毛運動異常症の 1 例 |

いずれも呼吸器奇形そのものを対象とした研究ではありません。

<!-- review:begin jp-lt-20261225-salmeterol-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Salmeterol を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT01762800](https://clinicaltrials.gov/study/NCT01762800) | Evaluating the Control of COPD Symptoms in Patients Treated With Tiotropium Bromide 18mcg Once Daily Alone, ADOAIR 50/250mcg Twice Daily Alone or ADOA… | Phase 4 | Completed | 407 | GSK Investigational Site | 2013-02 – 2015-09 |
| [NCT01751113](https://clinicaltrials.gov/study/NCT01751113) | A 3 Way Cross-over Study Evaluating the Effects of ADOAIR Twice Daily Plus Tiotropium Bromide Once Daily Compared With the Individual Treatments of Ja… | Phase 4 | Completed | 53 | GSK Investigational Site | 2013-02 – 2013-11 |
| [NCT02571777](https://clinicaltrials.gov/study/NCT02571777) | Study to Compare the Efficacy and Safety of QVM149 With QMF149 in Patients With Asthma | Phase 3 | Completed | 3092 | Novartis Investigative Site | 2015-12-08 – 2019-06-14 |
| [NCT02924688](https://clinicaltrials.gov/study/NCT02924688) | A Phase III Parallel Group Study, Comparing the Efficacy, Safety and Tolerability of the Fixed Dose Combination (FDC) of Fluticasone Furoate+Umeclidin… | Phase 3 | Completed | 2436 | GSK Investigational Site | 2016-10-13 – 2019-02-22 |
| [NCT02554786](https://clinicaltrials.gov/study/NCT02554786) | A Multicenter Randomized 52 Week Treatment Double-blind, Triple Dummy Parallel Group Study to Assess the Efficacy and Safety of QMF149 Compared to Mom… | Phase 3 | Completed | 2216 | Novartis Investigative Site | 2015-12-29 – 2019-06-28 |
| [NCT01172808](https://clinicaltrials.gov/study/NCT01172808) | Evaluation of Tiotropium 2.5 and 5 mcg Once Daily Delivered Via the Respimat® Inhaler Compared to Placebo and Salmeterol HydroFluoroAlkane (HFA) Meter… | Phase 3 | Completed | 1071 | 205.418.81018 Boehringer Ingelheim Investigational Site • 205.418.81030 Boehringer Ingelheim Investigational Site • 205.418.81001 Boehringer Ingelheim Investigational Site ほか 27 施設 | 2010-08 – 2012-11 |
| [NCT01172821](https://clinicaltrials.gov/study/NCT01172821) | Evaluation of Tiotropium 2.5 and 5 mcg Once Daily Delivered Via the Respimat® Inhaler Compared to Placebo and Salmeterol HydroFluoroAlkane (HFA) Meter… | Phase 3 | Completed | 1032 | 205.419.81085 Boehringer Ingelheim Investigational Site • 205.419.81062 Boehringer Ingelheim Investigational Site • 205.419.81073 Boehringer Ingelheim Investigational Site ほか 32 施設 | 2010-08 – 2012-11 |
| [NCT00876694](https://clinicaltrials.gov/study/NCT00876694) | Confirmatory Study of Indacaterol in Patients With Chronic Obstructive Pulmonary Disease (COPD) | Phase 3 | Completed | 186 | Novartis Investigator Site | 2009-03 – 2010-10 |
| [NCT00269126](https://clinicaltrials.gov/study/NCT00269126) | Clinical Evaluation Of GW815SF For Chronic Obstructive Pulmonary Disease (Chronic Bronchitis, Emphysema) | Phase 3 | Completed | 150 | GSK Investigational Site | 2005-02 – 2005-08 |
| [NCT00269087](https://clinicaltrials.gov/study/NCT00269087) | GW815SF For Chronic Obstructive Pulmonary Disease (Chronic Bronchitis, Emphysema) | Phase 3 | Completed | 122 | GSK Investigational Site | 2005-01-28 – 2006-10-25 |
| [NCT00448435](https://clinicaltrials.gov/study/NCT00448435) | Clinical Assessment Of GW815SF HFA MDI In Pediatric Patients With Bronchial Asthma | Phase 3 | Completed | 51 | GSK Investigational Site | 2007-04 – 2008-01 |
| [NCT00449046](https://clinicaltrials.gov/study/NCT00449046) | Clinical Assessment Of GW815SF Salmeterol/Fluticasone Propionate(HFA MDI) In Pediatric Patients With Bronchial Asthma -A Long Term (24-week) Study- | Phase 3 | Completed | 40 | GSK Clinical Trials Call Center | 2007-03 – 2007-11 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 14 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-salmeterol-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620001944 | セレベント５０ディスカス ５０μｇ６０ブリスター | 有効 |

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-salmeterol-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Salmeterol のデータには医薬品コードが 1 件あり、うち有効が 1 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 単剤／配合剤 | 単剤 | 1 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 1 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-salmeterol-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：相互作用は合計 100 件が報告されています。
  - 重大 (Major)：クラリスロマイシン
  - 中等度 (Moderate)：エピネフリン、アカルボース、ファモチジン、およびカナグリフロジン・ダパグリフロジン・エンパグリフロジンなどの血糖降下薬
  - 軽度 (Minor)：ヒドロコルチゾン、デキサメタゾン、ブデソニドなどのコルチコステロイド

警告および禁忌の詳細については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 呼吸器奇形を直接検討した臨床試験や文献がなく、エビデンスはモデル予測と間接的な機序に限られます（L5）。
- 疾患カテゴリが広く、機序的な裏付けも弱いため、現時点で開発を進める根拠は不十分です。

**進める場合に必要なもの：**
- 対象とする具体的な疾患（嚢胞性線維症、原発性線毛運動異常症など）の絞り込み
- 絞り込んだ疾患でのサルメテロール有効性に関する文献の体系的レビュー
- 詳細な作用機序データ (MOA) の補完
- 添付文書に基づく警告・禁忌の確認と安全性評価

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Serevent Diskus (salmeterol xinafoate) prescribing information, GlaxoSmithKline LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=12d9728e-6b5c-4aee-bfb0-745e542ed2e4) |
| 2026-12-01 | 「サルメテロールは長時間作用型β2刺激薬 (LABA) で、日本で市販されてい…」→サルメテロールは長時間作用型β2刺激薬 (LABA) です（日本での件数と状態はクイック概要と日… | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→気管支喘息、慢性閉塞性肺疾患（慢性気管支炎、肺気腫）の気道閉塞性障害に基づく諸症状の緩解… | 訂正 | [添付文書（効能又は効果）：セレベント50ディスカス（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00070811、2025年12月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00070811)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 1 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 12 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：セレベント50ディスカス

**販売名（規格別）**：セレベント50ディスカス 50μg60ブリスター

**配合剤（この成分を含む）**：アドエア100ディスカス28吸入用 28ブリスター、アドエア100ディスカス60吸入用 60ブリスター、アドエア125エアゾール120吸入用 12.0g、アドエア250エアゾール120吸入用 12.0g、アドエア250ディスカス28吸入用 28ブリスター、アドエア250ディスカス60吸入用 60ブリスター、アドエア500ディスカス28吸入用 28ブリスター、アドエア500ディスカス60吸入用 60ブリスター、アドエア50エアゾール120吸入用 12.0g
<!-- brand-names:end -->

