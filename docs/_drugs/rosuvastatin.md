---
layout: default
title: Rosuvastatin
parent: モデル予測のみ
nav_order: 272
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-01
monitor_inn: "Rosuvastatin"
predicted_indications: ["cholesterol-ester transfer protein deficiency", "brain stem infarction", "HIV infectious disease", "hypoalphalipoproteinemia", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "ABri amyloidosis"]
description: "Rosuvastatin：予測新適応症はコレステロールエステル転送蛋白欠損症 (cholesterol-ester transfer protein deficiency)（エビデンスレベル L5）。薬価基準の品目：22 件以上"
---

# Rosuvastatin
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **6** 件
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

## Rosuvastatin: コレステロールエステル転送蛋白欠損症 (cholesterol-ester transfer protein deficiency)
{: .text-alpha }

## 一言要約

ロスバスタチンは HMG-CoA 還元酵素阻害薬（スタチン）で、元々は高コレステロール血症と家族性高コレステロール血症の治療に使用されていました。
TxGNN モデルは**コレステロールエステル転送蛋白欠損症 (cholesterol-ester transfer protein deficiency)** に有効である可能性を予測しています。ただし、この疾患に直接関連する臨床試験と文献は **0 件**で、モデル予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 高コレステロール血症／家族性高コレステロール血症 |
| 予測新規適応症 | コレステロールエステル転送蛋白欠損症 (cholesterol-ester transfer protein deficiency) |
| TxGNN 予測スコア | 0.9954 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 20 件以上） |
| 承認番号数 | 22 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-rosuvastatin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（ロスバスタチン錠2.5mg「YD」）の効能又は効果は「高コレステロール血症／家族性高コレステロール血症」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ロスバスタチン錠2.5mg「YD」 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00067092、2026年4月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00067092)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-rosuvastatin-1 -->

## この予測が妥当である理由

米国 FDA が承認した Rosuvastatin の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「CRESTORは、3-ヒドロキシ-3-メチルグルタリル補酵素Aをコレステロールの前駆体であるメバロン酸に変換する律速酵素であるHMG-CoA還元酵素の阻害薬である。」英語原文："CRESTOR is an inhibitor of HMG‑CoA reductase, the rate-limiting enzyme that converts 3‑hydroxy‑3‑methylglutaryl coenzyme A to mevalonate, a precursor of cholesterol."（[DailyMed: Crestor (rosuvastatin) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=325a5d0e-9a72-4015-9fcd-1655fb504cee)、版 2026-09-23、参照日 2026-11-19）。既知の情報によると、ロスバスタチンは肝臓の HMG-CoA 還元酵素を阻害してコレステロール合成を抑え、LDL 受容体を介した LDL-C のクリアランスを高めるスタチンです。高コレステロール血症と家族性高コレステロール血症での有効性は確立しています。

一方、CETP 欠損症は主に **HDL-C が著しく高くなる**疾患です。ロスバスタチンの主な作用は LDL-C 低下であり、この疾患の中心的な病態を直接標的にするわけではありません。どちらも脂質代謝の異常という点では共通しますが、機序面のつながりは弱く、この予測は TxGNN モデルの出力だけに依存しています。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

<!-- review:begin jp-lt-20261225-rosuvastatin-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Rosuvastatin を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT00329160](https://clinicaltrials.gov/study/NCT00329160) | Rosuvastatin in the Long-term Treatment of Hypercholesterolaemic Subjects With Coronary Heart Disease | Phase 4 | Completed | 214 | Research Site | 2005-10 – 2008-10 |
| [NCT02984982](https://clinicaltrials.gov/study/NCT02984982) | Evaluation of Effect of Alirocumab on Coronary Atheroma Volume in Japanese Patients Hospitalized for Acute Coronary Syndrome With Hypercholesterolemia | Phase 4 | Completed | 206 | Investigational Site Number 392026 • Investigational Site Number 392022 • Investigational Site Number 392032 ほか 36 施設 | 2016-11-15 – 2018-07-27 |
| [NCT01325818](https://clinicaltrials.gov/study/NCT01325818) | The Effects of Pravastatin and Rosuvastatin on Coronary Plaques in Patients With Stable Angina Pectoris | Phase 4 | Unknown | 150 | Yokohama City University Medical Center | 2011-03 – 2016-02 |
| [NCT03657758](https://clinicaltrials.gov/study/NCT03657758) | Lesional Evaluation of High Risk Patients With Neoatherosclerosis Treated With Rosuvastatin and Eicosapentaenoic Acid Using Optical Coherence Tomograp… | Phase 4 | Unknown | 75 | Kobe University Graduate School of Medicine, Department of Cardiology | 2018-09-17 – 2021-08-31 |
| [NCT03529253](https://clinicaltrials.gov/study/NCT03529253) | Effect of Alirocumab(Proprotein Convertase Subtilisin/Kexin type9 Inhibitor) and Rosuvastatin or Rosuvastatin Alone on Lipid Core Plaques in Coronary… | Phase 4 | Unknown | 30 | Kobe University Graduate School of Medicine, Department of Cardiology | 2018-04-01 – 2020-09-30 |
| [NCT01173939](https://clinicaltrials.gov/study/NCT01173939) | Primary Prevention of Major Adverse Cardiac Events (MACE) With Standard and Intensive Statin Treatment in Patients With Diabetes: Survival and Cardiov… | N/A | Terminated | 10000 | Hiramitsu Heart Clinic • Medical Dock&Clinic • Matsuno Medical Clinic ほか 306 施設 | 2010-07 |
| [NCT01544309](https://clinicaltrials.gov/study/NCT01544309) | LIpid Lowering With Highly Potent Statins in Hyperlipidaemia With Type 2 Diabetes patiENts | N/A | Completed | 1049 | Hiramitsu Heart Clinic • Honjo Daiichi Hospital • Iryouhoujin Syadan Yanagisawakai Yanagisawa Iin ほか 130 施設 | 2012-03 |
| [NCT05614739](https://clinicaltrials.gov/study/NCT05614739) | FORAGER-1: A Study of Vepugratinib (LY3866288; LOXO-435) in Participants With Cancer With a Change in a Gene Called FGFR3 | Phase 1 | Recruiting | 677 | National Cancer Center Hospital East • Aichi Cancer Center Hospital • National Cancer Center Hospital ほか 1 施設 | 2023-01-12 – 2027-06 |
| [NCT04481789](https://clinicaltrials.gov/study/NCT04481789) | Clinical Pharmacology Study of Oral Edaravone in Healthy Adult Males (Drug Interaction Study and Preliminary Regimen-Finding Study) | Phase 1 | Completed | 84 | Investigational site | 2018-10-17 – 2019-01-08 |
| [NCT02341794](https://clinicaltrials.gov/study/NCT02341794) | Rosuvastatin Treatment for Intracranial Arterial Stenosis Based on Magnetic Resonance Angiography | N/A | Unknown | 60 | Tokyo Medical University | 2015-01 – 2018-07 |
| [NCT06594159](https://clinicaltrials.gov/study/NCT06594159) | A Study of LY4065967 in Healthy Japanese Participants | Phase 1 | Completed | 59 | Souseikai Fukuoka Mirai Hospital | 2024-10-22 – 2025-03-11 |
| [NCT03970798](https://clinicaltrials.gov/study/NCT03970798) | A Drug Interaction Study of KW-6356 With Midazolam, Caffeine, or Rosuvastatin | Phase 1 | Completed | 50 | Fukuoka Mirai Hospital Clinical Research Center | 2019-05-22 – 2019-07-31 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 12 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-rosuvastatin-1 -->

## 日本市販情報

件数と状態はクイック概要と下表のとおりです。

<!-- review:begin jp-lic-20261201s-rosuvastatin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「収載されている承認 20 件はいずれも有効で、日本で販売されています。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-rosuvastatin-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622582502 | ロスバスタチン錠２．５ｍｇ「ＫＭＰ」 | 有効 |
| 622640901 | ロスバスタチン錠５ｍｇ「ツルハラ」 | 有効 |
| 622660101 | ロスバスタチン錠５ｍｇ「フェルゼン」 | 薬価削除（2026-09-30、後継コード 622692600） |
| 622595301 | ロスバスタチン錠２．５ｍｇ「日新」 | 有効 |
| 622598401 | ロスバスタチン錠５ｍｇ「日医工」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-rosuvastatin-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Rosuvastatin のデータには医薬品コードが 22 件あり、うち有効が 20 件、薬価基準から削除済みが 2 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠２．５ｍｇ「ＫＭＰ」 | 2 |
| 規格・剤形 | 錠 | 2 |
| 規格・剤形 | 錠１０ｍｇ「トーワ」 | 1 |
| 規格・剤形 | 錠２．５ｍｇ「サワイ」 | 1 |
| 規格・剤形 | 錠５ｍｇ「ツルハラ」 | 1 |
| 規格・剤形 | 錠２．５ｍｇ「日新」 | 1 |
| 規格・剤形 | 錠５ｍｇ「サワイ」 | 1 |
| 規格・剤形 | 錠５ｍｇ「日医工」 | 1 |
| 規格・剤形 | ほか 10 種類 | 10 |
| 単剤／配合剤 | 単剤 | 17 |
| 単剤／配合剤 | 配合剤 | 3 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 20 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-rosuvastatin-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：相互作用データが合計 100 件あります。
  - 重大（Major）：フェノフィブラート、アタザナビル
  - 中等度（Moderate）：アトルバスタチン、エゼチミブ、ベムペド酸、アミオダロン、パクリタキセル、エタノールなど
- **知識グラフ上の禁忌関連疾患**（添付文書の記載ではありません）：肝疾患、胆嚢疾患、甲状腺機能低下症、ミオパチー、横紋筋融解症、蛋白尿など。

警告・禁忌の正式な内容は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- CETP 欠損症に対しては、臨床試験も文献もなく、モデル予測だけが根拠です。
- CETP 欠損症の中心病態は高 HDL-C で、ロスバスタチンの LDL-C 低下作用とは機序上の整合性が弱いです。

**進める場合に必要なもの：**
- 添付文書の警告・禁忌情報の確認
- 詳細な作用機序データの整理と、CETP 欠損症との機序的関連の検証
- 前臨床または観察研究レベルのエビデンスの収集
- 日本での現在の販売状況の再確認（件数と状態はクイック概要と日本市販情報の表を参照）

<!-- review:begin jp-lic-20261201s-rosuvastatin-2 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本での現在の販売状況の再確認（収載された承認 20 件は有効）」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-rosuvastatin-2 -->

**参考：**同じ予測リストでは、HIV 感染症が L2 のエビデンスで、Proceed with Guardrails と判定されています。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Crestor (rosuvastatin) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=325a5d0e-9a72-4015-9fcd-1655fb504cee) |
| 2026-12-01 | 「収載されている承認 20 件はいずれも有効で、日本で販売されています。」→件数と状態はクイック概要と下表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 「- 日本での現在の販売状況の再確認（収載された承認 20 件は有効）」→- 日本での現在の販売状況の再確認（件数と状態はクイック概要と日本市販情報の表を参照） | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→高コレステロール血症／家族性高コレステロール血症… | 訂正 | [添付文書（効能又は効果）：ロスバスタチン錠2.5mg「YD」 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00067092、2026年4月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00067092)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 20 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 12 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：クレストール

**販売名（規格別）**：クレストールOD錠2.5mg、クレストールOD錠5mg、クレストール錠2.5mg、クレストール錠5mg、ロスバスタチンOD錠10mg、ロスバスタチンOD錠2.5mg、ロスバスタチンOD錠5mg、ロスバスタチンカルシウム2.5mg口腔内崩壊錠、ロスバスタチンカルシウム2.5mg錠、ロスバスタチンカルシウム5mg口腔内崩壊錠、ロスバスタチンカルシウム5mg錠、ロスバスタチン錠10mg、ロスバスタチン錠2.5mg、ロスバスタチン錠5mg

**配合剤（この成分を含む）**：エゼロス配合錠HD、エゼロス配合錠LD、ロスーゼット配合錠HD、ロスーゼット配合錠LD
<!-- brand-names:end -->

