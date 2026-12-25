---
layout: default
title: Ezetimibe
parent: モデル予測のみ
nav_order: 146
evidence_level: L5
indication_count: 1
monitor_inn: "Ezetimibe"
predicted_indications: ["cholesterol-ester transfer protein deficiency"]
last_modified_at: 2026-12-01
description: "Ezetimibe：予測新適応症はコレステロールエステル転送蛋白欠損症 (cholesterol-ester transfer protein deficiency)（エビデンスレベル L5）。薬価基準の品目：20 件以上"
---

# Ezetimibe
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

## エゼチミブ：コレステロール吸収阻害薬 → コレステロールエステル転送蛋白欠損症 (cholesterol-ester transfer protein deficiency)
{: .text-alpha }

## 一言要約

エゼチミブは小腸のコレステロール吸収を阻害する脂質異常症治療薬です。
TxGNN モデルは**コレステロールエステル転送蛋白欠損症 (cholesterol-ester transfer protein deficiency)** に有効である可能性を予測していますが、この疾患を直接検討した臨床試験・文献はなく、エビデンスはモデル予測のみ（**臨床試験 0 件**）です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 高コレステロール血症、家族性高コレステロール血症、ホモ接合体性シトステロール血症 |
| 予測新規適応症 | コレステロールエステル転送蛋白欠損症 (cholesterol-ester transfer protein deficiency) |
| TxGNN 予測スコア | 0.9909 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 19 件以上） |
| 承認番号数 | 20 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-ezetimibe-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（ゼチーア錠10mg）の効能又は効果は「高コレステロール血症、家族性高コレステロール血症、ホモ接合体性シトステロール血症」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ゼチーア錠10mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00052867、2023年7月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00052867)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-ezetimibe-1 -->

## この予測が妥当である理由

米国 FDA が承認した Ezetimibe の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「エゼチミブは小腸におけるコレステロールの吸収を阻害することにより血中コレステロールを低下させる。エゼチミブの分子標的は、コレステロール及び植物ステロールの腸管からの取り込みに関与するステロールトランスポーターであるNiemann-Pick C1-Like 1（NPC1L1）であることが示されている。」英語原文："Ezetimibe reduces blood cholesterol by inhibiting the absorption of cholesterol by the small intestine. The molecular target of ezetimibe has been shown to be the sterol transporter, Niemann-Pick C1-Like 1 (NPC1L1), which is involved in the intestinal uptake of cholesterol and phytosterols."（[DailyMed: ezetimibe prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c37c695b-fb40-423c-9b73-d1aa58a34db9)、版 2026-10-08、参照日 2026-11-19）。既知の情報では、エゼチミブは NPC1L1 を介した小腸でのコレステロール吸収を阻害し、LDL-C を低下させる薬剤です。

一方、コレステロールエステル転送蛋白（CETP）欠損症は、HDL-C 高値と CETP を介した脂質転送の低下を特徴とします。エゼチミブをこの疾患に使う確立した機序的根拠や臨床的必要性は見当たりません。スコアが高いのは、脂質代謝ネットワーク上で近い位置にあることを反映しているにすぎないと考えられます。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [40911366](https://pubmed.ncbi.nlm.nih.gov/40911366/) | 2025 | Review | European heart journal | 脂質低下療法の標的を概説。LDL-C に加え、トリグリセライド、apoB、Lp(a) が残余リスクで重要と整理。この疾患を直接検討したものではない |
| [31779098](https://pubmed.ncbi.nlm.nih.gov/31779098/) | 2019 | Animal | International journal of molecular sciences | Ldlr ヘテロ欠損ハムスターで PCSK9 抗体の効果を評価した動物モデル研究。この疾患を直接検討したものではない |

<!-- review:begin jp-lt-20261225-ezetimibe-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Ezetimibe を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT01043380](https://clinicaltrials.gov/study/NCT01043380) | Plaque REgression With Cholesterol Absorption Inhibitor or Synthesis Inhibitor Evaluated by IntraVascular UltraSound | Phase 4 | Completed | 245 | Kumamoto University | 2010-01 – 2014-09 |
| [NCT02984982](https://clinicaltrials.gov/study/NCT02984982) | Evaluation of Effect of Alirocumab on Coronary Atheroma Volume in Japanese Patients Hospitalized for Acute Coronary Syndrome With Hypercholesterolemia | Phase 4 | Completed | 206 | Investigational Site Number 392026 • Investigational Site Number 392022 • Investigational Site Number 392032 ほか 36 施設 | 2016-11-15 – 2018-07-27 |
| [NCT01068093](https://clinicaltrials.gov/study/NCT01068093) | The Effects of Ezetimibe on Coronary Plaque Volume in Patients With Acute Coronary Syndrome | Phase 4 | Unknown | 120 | Yokohama City University Medical Center | 2010-10 – 2015-10 |
| [NCT02260648](https://clinicaltrials.gov/study/NCT02260648) | A Study of Evacetrapib (LY2484595) in Combination With Atorvastatin in Japanese Participants With Primary Hypercholesterolemia | Phase 3 | Terminated | 149 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2015-01 – 2015-11 |
| [NCT02634580](https://clinicaltrials.gov/study/NCT02634580) | Goal Achievement After Utilizing an Anti-PCSK9 Antibody in Statin Intolerant Subjects-4 | Phase 3 | Completed | 61 | Research Site | 2016-02-27 – 2018-05-26 |
| [NCT01890967](https://clinicaltrials.gov/study/NCT01890967) | A Study of LY3015014 in Participants With High Cholesterol | Phase 2 | Completed | 527 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2013-06 – 2014-06 |
| [NCT02055976](https://clinicaltrials.gov/study/NCT02055976) | Dose Ranging Study Of Bococizumab (PF-04950615; RN316) In Hypercholesterolemic Japanese Subjects | Phase 2 | Completed | 218 | Maebashi Hirosegawa Clinic • Yokohama Minoru Clinic • Heishinkai Medical Group Incorporated OCROM Clinic ほか 6 施設 | 2014-03 – 2015-01 |
| [NCT00548145](https://clinicaltrials.gov/study/NCT00548145) | The Clinical Study of Pitavastatin Treatment for Group of Mild to Moderate Alzheimer's Disease | N/A | Terminated | 38 | Osaka University Hospital | 2007-11 – 2012-03 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 8 件のうち 8 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-ezetimibe-1 -->

## 日本市販情報

一覧は一部のみの可能性があります。件数と状態はクイック概要と下表のとおりです。主な承認は以下のとおりです。

<!-- review:begin jp-lic-20261201s-ezetimibe-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本で有効な承認は少なくとも 20 件あり、一覧は一部のみの可能性があります。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-ezetimibe-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620004868 | ゼチーア錠１０ｍｇ | 有効 |
| 622790901 | エゼチミブ錠１０ｍｇ「日医工」 | 有効 |
| 622795201 | エゼチミブ錠１０ｍｇ「武田テバ」 | 薬価削除（2026-09-30、後継コード 622846700） |
| 622704101 | エゼチミブ錠１０ｍｇ「フェルゼン」 | 有効 |
| 622704001 | エゼチミブ錠１０ｍｇ「ＤＳＥＰ」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-ezetimibe-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Ezetimibe のデータには医薬品コードが 20 件あり、うち有効が 19 件、薬価基準から削除済みが 1 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠１０ｍｇ「トーワ」 | 2 |
| 規格・剤形 | 錠１０ｍｇ「日医工」 | 1 |
| 規格・剤形 | 錠１０ｍｇ「フェルゼン」 | 1 |
| 規格・剤形 | 錠１０ｍｇ「ＤＳＥＰ」 | 1 |
| 規格・剤形 | 錠１０ｍｇ「明治」 | 1 |
| 規格・剤形 | 錠１０ｍｇ「ＪＧ」 | 1 |
| 規格・剤形 | 錠１０ｍｇ「ニプロ」 | 1 |
| 規格・剤形 | 錠１０ｍｇ | 1 |
| 規格・剤形 | ほか 10 種類 | 10 |
| 単剤／配合剤 | 単剤 | 19 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 19 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-ezetimibe-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：中等度の相互作用として、ロスバスタチン、シンバスタチン、ケノデオキシコール酸、エルクサドリンが報告されています。その他、カルシトリオール、パントプラゾール、グリメピリド、メトホルミンなど多数の薬剤で、重症度が未確定の相互作用が報告されています（合計 100 件）。

安全性情報の詳細（警告・禁忌）については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
この疾患を直接検討した臨床試験・文献はなく、エビデンスはモデル予測のみ（L5）です。作用機序上の根拠も乏しく、CETP 欠損症では HDL-C 高値が特徴であるため、エゼチミブを使う臨床的必要性も確認できません。

**進める場合に必要なもの：**
- 詳細な作用機序データ（MOA）と、CETP 欠損症との機序的関連の検証
- この疾患を直接対象とした前臨床・臨床研究
- 添付文書の警告・禁忌の確認（安全性スクリーニング前に必須）

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: ezetimibe prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c37c695b-fb40-423c-9b73-d1aa58a34db9) |
| 2026-12-01 | 「日本で有効な承認は少なくとも 20 件あり、一覧は一部のみの可能性があります。」→一覧は一部のみの可能性があります。件数と状態はクイック概要と下表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→高コレステロール血症、家族性高コレステロール血症、ホモ接合体性シトステロール血症… | 訂正 | [添付文書（効能又は効果）：ゼチーア錠10mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00052867、2023年7月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00052867)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 19 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 8 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ゼチーア

**販売名（規格別）**：エゼチミブ10mg錠、エゼチミブOD錠10mg、エゼチミブ錠10mg、ゼチーア錠10mg

**配合剤（この成分を含む）**：アトーゼット配合錠HD、アトーゼット配合錠LD、エゼアト配合錠HD、エゼアト配合錠LD、エゼロス配合錠HD、エゼロス配合錠LD、ロスーゼット配合錠HD、ロスーゼット配合錠LD
<!-- brand-names:end -->

