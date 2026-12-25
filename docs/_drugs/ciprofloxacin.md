---
layout: default
title: Ciprofloxacin
parent: モデル予測のみ
nav_order: 86
evidence_level: L5
indication_count: 9
monitor_inn: "Ciprofloxacin"
predicted_indications: ["diffuse scleroderma", "hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia", "blood group incompatibility", "premalignant hematological system disease", "punctate epithelial keratoconjunctivitis", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy"]
last_modified_at: 2026-12-01
description: "Ciprofloxacin：予測新適応症はびまん性強皮症 (diffuse scleroderma)（エビデンスレベル L5）。薬価基準の品目：6 件（現在収載 4 件）"
---

# Ciprofloxacin
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **9** 件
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

## Ciprofloxacin: びまん性強皮症 (diffuse scleroderma)
{: .text-alpha }

## 一言要約

シプロフロキサシンは DNA ジャイレース／トポイソメラーゼ IV を阻害するフルオロキノロン系抗菌薬です。
TxGNN モデルは**びまん性強皮症 (diffuse scleroderma)** に有効である可能性を予測しており、スコアは 0.9987 です。
ただし、この疾患を直接検討した臨床試験の登録はなく、関連する文献は **2 編**にとどまります。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 成人：感性菌による敗血症、外傷・熱傷及び手術創等の二次感染、肺炎、腹膜炎、胆嚢炎、胆管炎、炭疽／小児：複雑性膀胱炎、腎盂腎炎、炭疽、嚢胞性線維症における緑膿菌による呼吸器感染に伴う症状の改善 |
| 予測新規適応症 | びまん性強皮症 (diffuse scleroderma) |
| TxGNN 予測スコア | 0.9987 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 4 件／全 6 件） |
| 承認番号数 | 6 件（有効 4 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-ciprofloxacin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（シプロキサン注200mg）の効能又は効果は「成人：感性菌による敗血症、外傷・熱傷及び手術創等の二次感染、肺炎、腹膜炎、胆嚢炎、胆管炎、炭疽／小児：複雑性膀胱炎、腎盂腎炎、炭疽、嚢胞性線維症における緑膿菌による呼吸器感染に伴う症状の改善」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：シプロキサン注200mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00066050、2026年9月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00066050)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-ciprofloxacin-1 -->

## この予測が妥当である理由

米国 FDA が承認した Ciprofloxacin の添付文書（Prescribing Information）の「Mechanism of Action」および「Microbiology」の項によると（非公式訳）、「シプロフロキサシンはフルオロキノロン系抗菌薬に属する。[…] シプロフロキサシンの殺菌作用は、細菌のDNA複製、転写、修復および組換えに必要な酵素であるトポイソメラーゼII（DNAジャイレース）およびトポイソメラーゼIV（いずれもII型トポイソメラーゼ）の阻害によるものである。」英語原文："Ciprofloxacin is a member of the fluoroquinolone class of antibacterial agents. […] The bactericidal action of ciprofloxacin results from inhibition of the enzymes topoisomerase II (DNA gyrase) and topoisomerase IV (both Type II topoisomerases), which are required for bacterial DNA replication, transcription, repair, and recombination."（[DailyMed: Ciprofloxacin In Dextrose (ciprofloxacin) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cbbbf939-3219-4515-a48e-ca264daa4d07)、版 2025-11-04、参照日 2026-11-19）。シプロフロキサシンは細菌の DNA ジャイレースとトポイソメラーゼ IV を阻害するフルオロキノロン系抗菌薬として知られています。

強皮症との関連については、2 つの間接的な経路が報告されています。1 つは、強皮症患者由来の皮膚細胞で線維芽細胞のコラーゲン産生を低下させる抗線維化シグナルです。もう 1 つは、全身性強皮症に合併しやすい小腸細菌過剰増殖の治療です。

ただし、どちらの経路も間接的で、臨床的な有効性を示すデータはありません。現時点では、確立した治療というより、検証すべき研究課題と位置づけられます。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [20507401](https://pubmed.ncbi.nlm.nih.gov/20507401/) | 2010 | In vitro 分類 | The Journal of Dermatology | 強皮症の皮膚に対する経口シプロフロキサシンの抗線維化作用を、二重盲検ランダム化試験で検討した報告 |
| [7728404](https://pubmed.ncbi.nlm.nih.gov/7728404/) | 1995 | Cohort | British Journal of Rheumatology | 全身性硬化症 24 例で小腸細菌過剰増殖を評価し、治療経過を検討した研究 |

<!-- review:begin jp-lt-20261225-ciprofloxacin-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Ciprofloxacin を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT01595438](https://clinicaltrials.gov/study/NCT01595438) | Ceftazidime-Avibactam Compared With Doripenem Followed by Oral Therapy for Hospitalized Adults With Complicated UTIs (Urinary Tract Infections) | Phase 3 | Completed | 598 | Research Site | 2012-10 – 2014-08 |
| [NCT01764841](https://clinicaltrials.gov/study/NCT01764841) | Ciprofloxacin Dry Powder for Inhalation in Non-cystic Fibrosis Bronchiectasis (Non-CF BE) | Phase 3 | Completed | 416 | Tōon • Nakagun • Kōshi ほか 7 施設 | 2013-05-02 – 2016-03-09 |
| [NCT00137787](https://clinicaltrials.gov/study/NCT00137787) | Comparing Ciprofloxacin (CPFX) With Cefepime (CFPM) in Febrile Neutropenic Patients With Hematologic Diseases | Phase 3 | Completed | 51 | Nagoya University Graduate School of Medicine | 2005-04 – 2010-05 |
| [NCT01561794](https://clinicaltrials.gov/study/NCT01561794) | A Phase III Study to Evaluate the Safety, Efficacy and Pharmacokinetics/Pharmacodynamics of BAYQ3939 in Patients With Bacterial Pneumonia | Phase 3 | Completed | 44 | Nagakute • Kobe • Kahoku-gun ほか 12 施設 | 2012-05 – 2015-03 |
| [NCT01072942](https://clinicaltrials.gov/study/NCT01072942) | To Evaluate the Safety, Tolerability, Pulmonary Deposition, Pharmacokinetics and Pharmacodynamics of Ciprofloxacin Inhale in Japanese Patients With Mo… | Phase 1 | Completed | 16 | Yufu | 2010-01 – 2010-07 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 5 件のうち 5 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-ciprofloxacin-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620009552 | シプロフロキサシン点滴静注液２００ｍｇ「ＮＰ」 １００ｍＬ | 有効 |
| 622605501 | シプロフロキサシン点滴静注液４００ｍｇ「ニプロ」 ２００ｍＬ | 有効 |
| 622905400 | シプロフロキサシン４００ｍｇ２００ｍＬ注射液 | 薬価削除（2026-03-31） |
| 622905200 | シプロフロキサシン２００ｍｇ１００ｍＬ注射液 | 薬価削除（2026-03-31） |

上表はデータ上の 6 件のうち 4 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-ciprofloxacin-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Ciprofloxacin のデータには医薬品コードが 6 件あり、うち有効が 4 件、薬価基準から削除済みが 2 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 注液２００ｍｇ「ＮＰ」 １００ｍＬ | 1 |
| 規格・剤形 | 注液４００ｍｇ「ニプロ」 ２００ｍＬ | 1 |
| 規格・剤形 | 注２００ｍｇ １００ｍＬ | 1 |
| 規格・剤形 | 注４００ｍｇ ２００ｍＬ | 1 |
| 単剤／配合剤 | 単剤 | 4 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 4 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-ciprofloxacin-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：相互作用の報告が 100 件あります。主なものは次のとおりです。
  - Major：ヒドロコルチゾン、トリアムシノロン、デキサメタゾン、ベタメタゾン、ブプロピオン
  - Moderate：メトホルミン、ピオグリタゾン、ロペラミド、アスピリン、ファモチジンなど

添付文書の警告および禁忌については、添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 強皮症に関する文献は 2 編ありますが、いずれも間接的な示唆にとどまり、臨床試験の登録もありません。現段階では臨床応用を検討する根拠は不十分です。

**進める場合に必要なもの：**
- 強皮症の皮膚線維化に対する効果を評価する、前向きの臨床試験またはランダム化比較試験
- 抗線維化作用の機序を裏付ける前臨床・機序データ
- 添付文書の警告・禁忌の確認と、安全性の評価
- 強皮症で併用されることの多い副腎皮質ステロイドとの相互作用の確認

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Ciprofloxacin In Dextrose (ciprofloxacin) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cbbbf939-3219-4515-a48e-ca264daa4d07) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→成人：感性菌による敗血症、外傷・熱傷及び手術創等の二次感染、肺炎、腹膜炎、胆嚢炎、胆管炎、… | 訂正 | [添付文書（効能又は効果）：シプロキサン注200mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00066050、2026年9月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00066050)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 4 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 5 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**販売名（規格別）**：シプロフロキサシン200mg100mL注射液、シプロフロキサシン400mg200mL注射液、シプロフロキサシン点滴静注液200mg 100mL、シプロフロキサシン点滴静注液400mg 200mL
<!-- brand-names:end -->

