---
layout: default
title: Aripiprazole
parent: モデル予測のみ
nav_order: 29
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-08
monitor_inn: "Aripiprazole"
predicted_indications: ["gaze palsy, familial horizontal, with progressive scoliosis", "Phelan-McDermid syndrome", "amelocerebrohypohidrotic syndrome", "distal 17p13.3 microdeletion syndrome", "trichotillomania", "Malan overgrowth syndrome", "retinal dystrophy with or without extraocular anomalies", "hydranencephaly (disease)"]
description: "Aripiprazole：予測新適応症はGaze palsy, familial horizontal, with progressive scoliosis（エビデンスレベル L5）。薬価基準の品目：23 件以上"
---

# Aripiprazole
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **8** 件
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

## Aripiprazole: Gaze palsy, familial horizontal, with progressive scoliosis
{: .text-alpha }

## 一言要約

アリピプラゾールは、元々統合失調症の治療薬として使用され、日本では双極性障害の躁症状やうつ病・うつ状態にも適応を持っています。
ただし、日本の既存ラベルがすでにうつ病・うつ状態を含むため、本件は真の再利用というより、適応内またはそれに近いシグナルです。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 統合失調症／双極性障害における躁症状の改善／うつ病・うつ状態（既存治療で十分な効果が認められない場合に限る）／小児期の自閉スペクトラム症に伴う易刺激性 |
| 予測新規適応症 | Gaze palsy, familial horizontal, with progressive scoliosis |
| TxGNN 予測スコア | 0.9960 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 22 件以上） |
| 承認番号数 | 23 件以上 |
| 推奨決定 | Proceed with Guardrails |

<!-- review:begin jp-lic-20261201n-aripiprazole-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（エビリファイ錠1mg）の効能又は効果は「統合失調症／双極性障害における躁症状の改善／うつ病・うつ状態（既存治療で十分な効果が認められない場合に限る）／小児期の自閉スペクトラム症に伴う易刺激性」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：エビリファイ錠1mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00066520、2025年12月 改訂（第6版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00066520)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-aripiprazole-1 -->

## この予測が妥当である理由

現在、詳細な作用機序データ（DrugBank 由来）は取得できていません。ただし、今回の解析では、アリピプラゾールはドパミン D2 受容体およびセロトニン 5-HT1A 受容体の部分作動薬であり、5-HT2A 受容体の拮抗薬として、モノアミン神経伝達を調節すると整理されています。

この作用により、既存の抗うつ薬で効果が不十分な治療抵抗性うつ病に対して、増強療法（上乗せ）として効果を示すと考えられます。日本の既存ラベルにもうつ病・うつ状態が含まれており、統合失調症や双極性障害の躁症状で確立された薬理作用が、気分障害にも適用できる点で機序的な整合性があります。

## 臨床試験エビデンス

関連性の高い試験を 10 件記載します。

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT00095823](https://clinicaltrials.gov/study/NCT00095823) | Phase 3 | 完了 | 1200 | 抗うつ薬へのアリピプラゾール併用を評価した 14 週の二重盲検プラセボ対照試験 |
| [NCT00095758](https://clinicaltrials.gov/study/NCT00095758) | Phase 3 | 完了 | 1151 | 大うつ病性障害における併用療法の安全性と有効性を評価した 14 週のプラセボ対照試験 |
| [NCT01421342](https://clinicaltrials.gov/study/NCT01421342) | Phase 3 | 完了 | 1522 | VAST-D 試験。アリピプラゾール併用、ブプロピオン併用、ブプロピオン単剤への切替を退役軍人で比較 |
| [NCT00683852](https://clinicaltrials.gov/study/NCT00683852) | Phase 3 | 完了 | 225 | 抗うつ薬で効果不十分な患者における減量アリピプラゾール併用の二重盲検プラセボ対照試験 |
| [NCT00876343](https://clinicaltrials.gov/study/NCT00876343) | Phase 3 | 完了 | 586 | SSRI/SNRI 併用の補助療法としてのアリピプラゾールのプラセボ対照試験（日本） |
| [NCT00095745](https://clinicaltrials.gov/study/NCT00095745) | Phase 3 | 完了 | 1002 | 補助療法としての 52 週の長期安全性・忍容性試験（非盲検） |
| [NCT00882362](https://clinicaltrials.gov/study/NCT00882362) | Phase 3 | 完了 | 155 | SSRI/SNRI 併用の補助療法としての長期投与試験 |
| [NCT01111539](https://clinicaltrials.gov/study/NCT01111539) | Phase 3 | 中止 | 211 | アリピプラゾール/エスシタロプラム配合療法の二重盲検試験。早期中止のため解釈に限界あり |
| [NCT01488266](https://clinicaltrials.gov/study/NCT01488266) | 該当なし | 不明 | 90 | 効果不十分なうつ病で、アリピプラゾール併用と他系統抗うつ薬への切替を比較 |
| [NCT00608543](https://clinicaltrials.gov/study/NCT00608543) | Phase 4 | 完了 | 17 | 難治性うつ病における SSRI へのアリピプラゾール併用（症例数が非常に少ない） |

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [42090141](https://pubmed.ncbi.nlm.nih.gov/42090141/) | 2026 | メタ解析 | JAMA Psychiatry | 大うつ病性障害における補助的抗精神病薬のネットワークメタ解析。FDA は 5 種の非定型抗精神病薬を承認 |
| [34986373](https://pubmed.ncbi.nlm.nih.gov/34986373/) | 2022 | メタ解析 | J Affect Disord | 治療抵抗性うつ病における増強療法薬の有効性と中止率をネットワークメタ解析で比較 |
| [35861202](https://pubmed.ncbi.nlm.nih.gov/35861202/) | 2023 | メタ解析 | J Psychopharmacol | 早期の治療抵抗性うつ病に対する増強・併用療法のシステマティックレビュー |
| [34238049](https://pubmed.ncbi.nlm.nih.gov/34238049/) | 2021 | メタ解析 | J Psychopharmacol | 抗うつ薬＋第二世代抗精神病薬、エスケタミン、リチウムの有効性と忍容性の比較 |
| [38454079](https://pubmed.ncbi.nlm.nih.gov/38454079/) | 2024 | RCT | Mol Psychiatry | ASCERTAIN-TRD。アリピプラゾール増強、rTMS、ベンラファキシン切替を比較 |
| [39739012](https://pubmed.ncbi.nlm.nih.gov/39739012/) | 2025 | メタ解析 | Neuropsychopharmacology | 治療抵抗性うつ病における各種治療の相対的有効性のネットワークメタ解析 |
| [37149344](https://pubmed.ncbi.nlm.nih.gov/37149344/) | 2023 | レビュー | Psychiatr Clin North Am | 非定型抗精神病薬は最も研究された増強薬で、アリピプラゾールなどが含まれる |
| [36855876](https://pubmed.ncbi.nlm.nih.gov/36855876/) | 2023 | レビュー | Am J Psychiatry | 治療抵抗性うつ病治療における抗精神病薬の位置づけ |
| [25963405](https://pubmed.ncbi.nlm.nih.gov/25963405/) | 2016 | レビュー | Asia Pac Psychiatry | アリピプラゾールは抗精神病量未満の用量でうつ病に有効とされる |
| [42283956](https://pubmed.ncbi.nlm.nih.gov/42283956/) | 2026 | ネットワークメタ解析 | Adv Ther | 米国で承認された補助療法用非定型抗精神病薬の有効性・安全性の比較 |

なお、PMID 38669232（アリピプラゾールまたはブプロピオンの増強・切替に関するメタ解析）は撤回済みのため、評価から除外しています。

<!-- review:begin jp-lt-20261225-aripiprazole-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Aripiprazole を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT00392197](https://clinicaltrials.gov/study/NCT00392197) | Study of Aripiprazole in Patients With Schizophrenia- Effects on Glucose Metabolism- | Phase 4 | Completed | 111 | Hokkaido Region • Kanto Region • Kinki Region ほか 2 施設 | 2006-11 – 2010-03 |
| [NCT01710709](https://clinicaltrials.gov/study/NCT01710709) | Open-label Study to Evaluate the Effectiveness of an Intramuscular Formulation of Aripiprazole (OPC-14597) as Maintenance Treatment in Patients With B… | Phase 3 | Completed | 748 | Fukuoka • Fukushima • Gunma ほか 16 施設 | 2012-11 – 2016-12 |
| [NCT01567527](https://clinicaltrials.gov/study/NCT01567527) | Efficacy, Safety, and Tolerability of an Intramuscular Formulation of Aripiprazole (OPC-14597) as Maintenance Treatment in Bipolar I Patients | Phase 3 | Completed | 731 | Aizu-Wakamatsu • Sapporo • Morioka ほか 15 施設 | 2012-08 – 2016-04 |
| [NCT00876343](https://clinicaltrials.gov/study/NCT00876343) | Study of Aripiprazole as an Adjunctive Therapy in Patients With Major Depressive Disorder | Phase 3 | Completed | 586 | Chubu Region • Chugoku Region • Hokkaido Region ほか 5 施設 | 2009-03 – 2012-07 |
| [NCT01129674](https://clinicaltrials.gov/study/NCT01129674) | A Long-Term, Open-Label, Study on Schizophrenia | Phase 2/3 | Terminated | 560 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2010-06 – 2012-10 |
| [NCT00606281](https://clinicaltrials.gov/study/NCT00606281) | A Multicenter, Randomized, Double-blind, Placebo-controlled, Parallel Group-comparison Trial of Aripiprazole in the Treatment of Patients With Bipolar… | Phase 3 | Completed | 258 | Chubu Region • Chugoku Region • Hokkaido Region ほか 6 施設 | 2008-01 – 2010-11 |
| [NCT00882362](https://clinicaltrials.gov/study/NCT00882362) | Long-Term Administration Study of Aripiprazole as an Adjunctive Therapy in Patients With Major Depressive Disorder | Phase 3 | Completed | 155 | Chubu Region • Chugoku Region • Hokkaido Region ほか 5 施設 | 2009-03 – 2012-07 |
| [NCT01942161](https://clinicaltrials.gov/study/NCT01942161) | A Short Treatment Study of Aripiprazole in Pediatric Patients With Schizophrenia | Phase 2/3 | Completed | 106 | Chubu Region • Chugoku Region • Hokkaido Region ほか 5 施設 | 2010-08 – 2014-11 |
| [NCT00606177](https://clinicaltrials.gov/study/NCT00606177) | A Multicenter, Placebo-controlled, Double-blind Investigative Extension Trial of the Safety and Efficacy of Aripiprazole in the Treatment of Patients… | Phase 3 | Completed | 99 | Chubu Region • Chugoku Region • Hokkaido Region ほか 6 施設 | 2008-01 – 2010-11 |
| [NCT01617447](https://clinicaltrials.gov/study/NCT01617447) | A Short Treatment Study of Aripiprazole in Pediatric Patients With Autistic Disorder | Phase 3 | Completed | 92 | Chubu Region • Chugoku Region • Kanto Region ほか 2 施設 | 2012-07 – 2015-06 |
| [NCT01617460](https://clinicaltrials.gov/study/NCT01617460) | A Long-term, Extended Treatment Study of Aripiprazole in Pediatric Patients With Autistic Disorder | Phase 3 | Completed | 86 | Chubu Region • Chugoku Region • Kanto Region ほか 2 施設 | 2012-09 – 2016-10 |
| [NCT01942148](https://clinicaltrials.gov/study/NCT01942148) | A Long-term, Extended Treatment Study of Aripiprazole in Pediatric Patients With Schizophrenia | Phase 3 | Completed | 68 | Chubu Region • Chugoku Region • Hokkaido Region ほか 5 施設 | 2010-08 – 2015-11 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 16 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-aripiprazole-1 -->

## 日本市販情報

件数と状態はクイック概要と下表のとおりです。主な承認は以下のとおりです。

<!-- review:begin jp-lic-20261201s-aripiprazole-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では販売されており、有効な承認が 20 件あります。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-aripiprazole-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620003479 | エビリファイ錠３ｍｇ | 有効 |
| 622559301 | アリピプラゾール錠２４ｍｇ「サワイ」 | 有効 |
| 622561701 | アリピプラゾール錠６ｍｇ「アメル」 | 有効 |
| 622562001 | アリピプラゾール散１％「アメル」 | 有効 |
| 622556401 | アリピプラゾール散１％「明治」 | 薬価削除（2026-03-31） |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-aripiprazole-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Aripiprazole のデータには医薬品コードが 23 件あり、うち有効が 22 件、薬価基準から削除済みが 1 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠６ｍｇ「ニプロ」 | 2 |
| 規格・剤形 | 錠６ｍｇ「日医工」 | 2 |
| 規格・剤形 | 錠２４ｍｇ「サワイ」 | 1 |
| 規格・剤形 | 錠 | 1 |
| 規格・剤形 | 錠２４ｍｇ「ＪＧ」 | 1 |
| 規格・剤形 | 錠６ｍｇ「アメル」 | 1 |
| 規格・剤形 | 散１％「アメル」 | 1 |
| 規格・剤形 | 錠１２ｍｇ「サワイ」 | 1 |
| 規格・剤形 | ほか 12 種類 | 12 |
| 単剤／配合剤 | 単剤 | 22 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 22 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-aripiprazole-1 -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連疾患**：起立性低血圧、てんかん、高血糖・糖尿病（糖尿病性ケトアシドーシスを含む）、好中球減少症・無顆粒球症・白血球減少症、脂質異常症、肥満、心筋梗塞・冠動脈疾患、心伝導障害、脳血管障害、悪性症候群などが挙げられています。これは知識グラフ由来の情報で、添付文書の記載ではありません。
- **薬物相互作用**：100 件が検出されました。重大（Major）はブプロピオンです。中等度には、血糖降下薬（メトホルマン、ピオグリタゾン、アカルボース、アログリプチン、カナグリフロジンなど）、抗コリン薬（アトロピン、ヒヨスチアミン）、CYP 阻害薬（クラリスロマイシン、シメチジン）、エピネフリン、シサプリドなどが含まれます。

添付文書の警告・禁忌の正式な情報は取得できていないため、添付文書を必ず確認してください。

## 結論と次のステップ

**決定：Proceed with Guardrails**

**理由：**
大うつ病性障害の補助療法として、完了した複数の Phase 3 二重盲検試験と、メタ解析を含む多数の文献があり、エビデンスは強固です（L1）。ただし、日本の既存ラベルがすでにうつ病・うつ状態を含むため、新規性は限定的で、安全性データも不足しています。

**進める場合に必要なもの：**
- PMDA の添付文書から警告・禁忌を取得し、安全性スクリーニングを完了すること
- 詳細な作用機序データ（DrugBank）の補完
- 血糖、脂質、体重、好中球数などのモニタリング計画、および併用薬（特にブプロピオン）の管理方針

<!-- review:begin jp-lic-20261106-aripiprazole-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「現在有効な日本の承認がないため、販売状況と承認の現状を確認すること／血糖、脂質、体重、好中球数などのモニタリング計画、および併用薬（特にブプロピオン）の管理方針」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-aripiprazole-1 -->

## 補足：その他の予測適応症

上位 10 件のうち、他の予測は裏付けが乏しい状態です。

- **トリコチロマニア（抜毛症、スコア 0.9926）**：エビデンスレベル L3。非盲検試験 1 件と症例報告があります。Phase 2 のプラセボ対照試験は未開始です。一方で、アリピプラゾール自体が抜毛症などの衝動・強迫行動を引き起こす報告もあり、リスクとベネフィットの評価が必要です。
- **アスペルガー症候群感受性、Phelan-McDermid 症候群ほか希少疾患 7 件**：臨床試験・文献ともになく、モデル予測のみ（L5、Hold）です。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「現在有効な日本の承認がないため、販売状況と承認の現状を確認すること」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-12-01 | 「日本では販売されており、有効な承認が 20 件あります。」→件数と状態はクイック概要と下表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→統合失調症／双極性障害における躁症状の改善／うつ病・うつ状態（既存治療で十分な効果が認めら… | 訂正 | [添付文書（効能又は効果）：エビリファイ錠1mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00066520、2025年12月 改訂（第6版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00066520)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 22 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 12 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：エビリファイ

**販売名（規格別）**：アリピプラゾール1%散、アリピプラゾール1%細粒、アリピプラゾール12mg口腔内崩壊錠、アリピプラゾール12mg錠、アリピプラゾール24mg口腔内崩壊錠、アリピプラゾール24mg錠、アリピプラゾール3mg口腔内崩壊錠、アリピプラゾール3mg錠、アリピプラゾール6mg口腔内崩壊錠、アリピプラゾール6mg錠、アリピプラゾールOD錠12mg、アリピプラゾールOD錠24mg、アリピプラゾールOD錠3mg、アリピプラゾールOD錠6mg、アリピプラゾール内用液12mg分包 0.1%12mL、アリピプラゾール内用液1mg分包 0.1%1mL、アリピプラゾール内用液3mg分包 0.1%3mL、アリピプラゾール内用液6mg分包 0.1%6mL、アリピプラゾール内用液分包12mg 0.1%12mL、アリピプラゾール内用液分包3mg 0.1%3mL、アリピプラゾール内用液分包6mg 0.1%6mL、アリピプラゾール散1%、アリピプラゾール細粒1%、アリピプラゾール錠12mg、アリピプラゾール錠1mg、アリピプラゾール錠24mg、アリピプラゾール錠3mg、アリピプラゾール錠6mg、エビリファイOD錠12mg、エビリファイOD錠24mg、エビリファイOD錠3mg、エビリファイOD錠6mg、エビリファイ内用液0.1%、エビリファイ持続性水懸筋注用300mg (懸濁用液付)、エビリファイ持続性水懸筋注用300mgシリンジ、エビリファイ持続性水懸筋注用400mg (懸濁用液付)、エビリファイ持続性水懸筋注用400mgシリンジ、エビリファイ散1%、エビリファイ錠12mg、エビリファイ錠1mg、エビリファイ錠3mg、エビリファイ錠6mg
<!-- brand-names:end -->

