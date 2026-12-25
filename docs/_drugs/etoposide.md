---
layout: default
title: Etoposide
parent: モデル予測のみ
nav_order: 145
evidence_level: L5
indication_count: 10
monitor_inn: "Etoposide"
predicted_indications: ["well-differentiated fetal adenocarcinoma of the lung", "primary pulmonary lymphoma", "pulmonary blastoma", "Ewing sarcoma", "botryoid-type embryonal rhabdomyosarcoma of the vagina", "rhabdomyosarcoma (disease)", "embryonal extrahepatic bile duct rhabdomyosarcoma", "parameningeal embryonal rhabdomyosarcoma", "extrahepatic bile duct rhabdomyosarcoma", "prostate embryonal rhabdomyosarcoma"]
last_modified_at: 2026-12-01
description: "Etoposide：予測新適応症は高分化型胎児型肺腺癌 (well-differentiated fetal adenocarcinoma of the lung)（エビデンスレベル L5）。薬価基準の品目：7 件（現在収載 6 件）"
---

# Etoposide
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **10** 件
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

## エトポシド：トポイソメラーゼII阻害薬 → 高分化型胎児型肺腺癌 (well-differentiated fetal adenocarcinoma of the lung)
{: .text-alpha }

## 一言要約

エトポシドは細胞毒性を持つ抗悪性腫瘍薬で、DNA の複製に関わるトポイソメラーゼIIを阻害します。
TxGNN モデルは**高分化型胎児型肺腺癌 (well-differentiated fetal adenocarcinoma of the lung)** に有効である可能性を予測しています。
ただし、この疾患に直接対応する臨床試験は **0 件**で、関連文献も肺芽腫の症例報告 **1 編**にとどまり、エビデンスはモデル予測が中心です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 肺小細胞癌、悪性リンパ腫、急性白血病、睾丸腫瘍、膀胱癌、絨毛性疾患、胚細胞腫瘍（精巣腫瘍、卵巣腫瘍、性腺外腫瘍）／小児悪性固形腫瘍に対する他の抗悪性腫瘍剤との併用療法／腫瘍特異的T細胞輸注療法の前処置 |
| 予測新規適応症 | 高分化型胎児型肺腺癌 (well-differentiated fetal adenocarcinoma of the lung) |
| TxGNN 予測スコア | 0.9994 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 6 件／全 7 件） |
| 承認番号数 | 7 件（有効 6 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-etoposide-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（ベプシド注100mg）の効能又は効果は「肺小細胞癌、悪性リンパ腫、急性白血病、睾丸腫瘍、膀胱癌、絨毛性疾患、胚細胞腫瘍（精巣腫瘍、卵巣腫瘍、性腺外腫瘍）／小児悪性固形腫瘍に対する他の抗悪性腫瘍剤との併用療法／腫瘍特異的T細胞輸注療法の前処置」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ベプシド注100mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00052575、2024年7月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00052575)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-etoposide-1 -->

## この予測が妥当である理由

米国 FDA が承認した Etoposide の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「エトポシドはDNAトポイソメラーゼIIとの相互作用又はフリーラジカルの生成によりDNA鎖切断を誘導し、主に細胞周期のG2期での細胞周期停止及び細胞死をもたらす。」英語原文："Etoposide causes the induction of DNA strand breaks by an interaction with DNA-topoisomerase II or the formation of free radicals, leading to cell cycle arrest, primarily at the G2 stage of the cell cycle, and cell death."（[DailyMed: Avopef (etoposide) prescribing information, AVYXA Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=acc1e443-ef7b-486f-a638-710a20e81059)、版 2026-10-07、参照日 2026-11-19）。エトポシドは一般に、トポイソメラーゼIIを阻害して DNA 二本鎖切断を起こし、増殖の盛んな腫瘍細胞にアポトーシスを誘導する細胞毒性薬と理解されています。

高分化型胎児型腺癌は、まれな肺悪性腫瘍である肺芽腫の一型として分類されます。増殖の速い上皮性腫瘍であるため、細胞毒性薬が機序的に作用しうるという推論は成り立ちます。ただしこれは間接的な推論にすぎず、この疾患でエトポシドの効果を示したデータは、今回まとめたデータには含まれていません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [33107372](https://pubmed.ncbi.nlm.nih.gov/33107372/) | 2020 | 症例報告・レビュー | The Journal of International Medical Research | 古典的二相性肺芽腫の症例報告。肺芽腫は高分化型胎児型腺癌を含むまれな肺悪性腫瘍で、標準的な治療指針はありません。報告例では右上葉切除後にネダプラチンとパクリタキセルによる補助化学療法が行われました。エトポシドの効果を直接示すものではありません。 |

<!-- review:begin jp-lt-20261225-etoposide-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Etoposide を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT00002823](https://clinicaltrials.gov/study/NCT00002823) | Combination Chemotherapy Compared With No Treatment Following Surgery in Treating Patients With Non-small Cell Lung Cancer | Phase 3 | Completed | 3300 | National Kinki Central Hospital | 1995-02 |
| [NCT03067181](https://clinicaltrials.gov/study/NCT03067181) | Active Surveillance, Bleomycin, Etoposide, Carboplatin or Cisplatin in Treating Pediatric and Adult Patients With Germ Cell Tumors | Phase 3 | Recruiting | 1780 | Tohoku University School of Medicine • Chiba University • Niigata Cancer Centre ほか 14 施設 | 2017-05-25 – 2027-06-30 |
| [NCT01450761](https://clinicaltrials.gov/study/NCT01450761) | Trial in Extensive-Disease Small Cell Lung Cancer (ED-SCLC) Subjects Comparing Ipilimumab Plus Etoposide and Platinum Therapy to Etoposide and Platinu… | Phase 3 | Completed | 1351 | Local Institution | 2011-12-13 – 2017-05-17 |
| [NCT03043872](https://clinicaltrials.gov/study/NCT03043872) | Durvalumab ± Tremelimumab in Combination With Platinum Based Chemotherapy in Untreated Extensive-Stage Small Cell Lung Cancer (CASPIAN) | Phase 3 | Active Not Recruiting | 987 | Research Site | 2017-03-27 – 2027-12-31 |
| [NCT04380636](https://clinicaltrials.gov/study/NCT04380636) | Study of Pembrolizumab With Concurrent Chemoradiation Therapy Followed by Pembrolizumab With or Without Olaparib in Stage III Non-Small Cell Lung Canc… | Phase 3 | Active Not Recruiting | 870 | Kurume University Hospital ( Site 3112) • Kobe Minimally Invasive Cancer Center ( Site 3100) • Kanagawa Cancer Center ( Site 3101) ほか 9 施設 | 2020-07-06 – 2029-07-06 |
| [NCT04624204](https://clinicaltrials.gov/study/NCT04624204) | Placebo-controlled, Study of Concurrent Chemoradiation Therapy With Pembrolizumab Followed by Pembrolizumab and Olaparib in Newly Diagnosed Treatment-… | Phase 3 | Active Not Recruiting | 672 | Aichi Cancer Center ( Site 4010) • Kobe Minimally Invasive Cancer Center ( Site 4003) • Takarazuka City Hospital ( Site 4013) ほか 13 施設 | 2020-12-08 – 2027-11-15 |
| [NCT07472517](https://clinicaltrials.gov/study/NCT07472517) | DAREON ® -Lung-1: A Study in People With Advanced Small Cell Lung Cancer to Compare Obrixtamig Plus Atezolizumab, Carboplatin, and Etoposide Treatment… | Phase 3 | Recruiting | 670 | Fujita Health University Hospital • Hirosaki University Hospital • Kyushu University Hospital ほか 9 施設 | 2026-04-13 – 2029-07-30 |
| [NCT06712355](https://clinicaltrials.gov/study/NCT06712355) | Safety and Efficacy of BNT327, an Investigational Therapy in Combination With Chemotherapy for Patients With Untreated Small-cell Lung Cancer | Phase 3 | Recruiting | 621 | Ageo Central General Hospital • Tokyo Metropolitan Komagome Hospital • National Cancer Center Hospital ほか 19 施設 | 2025-02-03 – 2029-07 |
| [NCT05298423](https://clinicaltrials.gov/study/NCT05298423) | Study of Pembrolizumab/Vibostolimab (MK-7684A) in Combination With Concurrent Chemoradiotherapy Followed by Pembrolizumab/Vibostolimab Versus Concurre… | Phase 3 | Completed | 610 | National Hospital Organization Shikoku Cancer Center ( Site 1211) • Kurume University Hospital ( Site 1212) • Kobe Minimally Invasive Cancer Center ( Site 1210) ほか 10 施設 | 2022-05-03 – 2026-06-15 |
| [NCT03811002](https://clinicaltrials.gov/study/NCT03811002) | Testing the Addition of a New Immunotherapy Drug, Atezolizumab (MPDL3280A), to the Usual Chemoradiation (CRT) Therapy Treatment for Limited Stage Smal… | Phase 3 | Active Not Recruiting | 544 | Tohoku University School of Medicine • Ehime University Hospital • Hokkaido University Hospital ほか 7 施設 | 2019-07-26 – 2029-02-21 |
| [NCT06646276](https://clinicaltrials.gov/study/NCT06646276) | A Study to Compare the Efficacy and Safety of BMS-986489 (Atigotatug+ Nivolumab Fixed Dose Combination) in Combination With Carboplatin Plus Etoposide… | Phase 3 | Recruiting | 530 | Local Institution - 0319 • Local Institution - 0292 • Local Institution - 0313 ほか 15 施設 | 2025-02-25 – 2031-07-14 |
| [NCT02763579](https://clinicaltrials.gov/study/NCT02763579) | A Study of Carboplatin Plus Etoposide With or Without Atezolizumab in Participants With Untreated Extensive-Stage (ES) Small Cell Lung Cancer (SCLC) | Phase 3 | Completed | 503 | Kyushu University Hospital; Respiratory • National Hospital Organization Himeji Medical Center • Kanagawa Cancer Center;Thoracic Oncology ほか 10 施設 | 2016-06-07 – 2022-07-07 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 37 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-etoposide-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622101703 | エトポシド点滴静注１００ｍｇ「ＮＩＧ」 ５ｍＬ | 有効 |
| 622903600 | エトポシド１００ｍｇ５ｍＬ注射液 | 薬価削除（2026-03-31） |
| 620008173 | エトポシド点滴静注液１００ｍｇ「サンド」 ５ｍＬ | 有効 |
| 622220501 | エトポシド点滴静注液１００ｍｇ「ＳＮ」 ５ｍＬ | 有効 |

上表はデータ上の 7 件のうち 4 件です。

<!-- licenses:end -->

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 従来型細胞毒性薬（トポイソメラーゼII阻害薬） |
| 骨髄抑制リスク | 高（好中球減少、血小板減少、貧血に注意） |
| 催吐性分類 | 低〜中等度 |
| モニタリング項目 | CBC（分画含む）、肝機能、腎機能 |
| 取り扱い防護 | 細胞毒性薬取り扱い規程に従った曝露防止措置が必要 |

詳細は添付文書の警告および注意事項を参照してください。

<!-- review:begin jp-lf-20261225-etoposide-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Etoposide のデータには医薬品コードが 7 件あり、うち有効が 6 件、薬価基準から削除済みが 1 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 注１００ｍｇ「ＮＩＧ」 ５ｍＬ | 1 |
| 規格・剤形 | 注液１００ｍｇ「サンド」 ５ｍＬ | 1 |
| 規格・剤形 | 注液１００ｍｇ「ＳＮ」 ５ｍＬ | 1 |
| 規格・剤形 | 注１００ｍｇ ５ｍＬ | 1 |
| 規格・剤形 | 注１００ｍｇ／５ｍＬ | 1 |
| 規格・剤形 | 注１００ｍｇ ５ｍＬ（選） | 1 |
| 単剤／配合剤 | 単剤 | 6 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 6 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-etoposide-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：今回まとめたデータでは 100 件の相互作用が報告されています。中等度のものには、アプレピタント、ロラピタント、メトロニダゾール、チニダゾール、エリグルスタット、ロスバスタチン、シンバスタチンがあります。併用薬の確認が必要です。

そのほかの安全性情報については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- この疾患に直接対応する臨床試験はありません。関連文献も肺芽腫の症例報告 1 編のみで、その報告でもエトポシドは使われていません。現時点ではモデル予測の段階です。
- 骨髄抑制が強く出やすい薬でもあり、直接のエビデンスなしに進めるのは適切ではありません。

**進める場合に必要なもの：**
- 高分化型胎児型肺腺癌、または肺芽腫でのエトポシド含有レジメンの症例集積や後ろ向き研究
- 詳細な作用機序データ（MOA）の整備
- 添付文書の警告・禁忌の確認と、骨髄抑制を含む安全性モニタリング計画

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Avopef (etoposide) prescribing information, AVYXA Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=acc1e443-ef7b-486f-a638-710a20e81059) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→肺小細胞癌、悪性リンパ腫、急性白血病、睾丸腫瘍、膀胱癌、絨毛性疾患、胚細胞腫瘍（精巣腫瘍、… | 訂正 | [添付文書（効能又は効果）：ベプシド注100mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00052575、2024年7月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00052575)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 6 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 12 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**販売名（規格別）**：エトポシド100mg5mL注射液、エトポシド点滴静注100mg 5mL、エトポシド点滴静注液100mg 5mL
<!-- brand-names:end -->

