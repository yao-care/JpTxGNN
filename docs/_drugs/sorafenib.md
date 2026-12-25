---
layout: default
title: Sorafenib
parent: モデル予測のみ
nav_order: 284
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-01
monitor_inn: "Sorafenib"
predicted_indications: ["liposarcoma", "ovarian myxoid liposarcoma", "female breast carcinoma", "renal pelvis carcinoma", "vulva sarcoma", "dermatofibrosarcoma protuberans"]
description: "Sorafenib：予測新適応症は脂肪肉腫 (liposarcoma)（エビデンスレベル L5）。薬価基準の品目：1 件（現在収載 1 件）"
---

# Sorafenib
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

## Sorafenib: 脂肪肉腫 (liposarcoma)
{: .text-alpha }

## 一言要約

ソラフェニブは RAF、VEGFR、PDGFR、KIT などを標的とする経口のマルチキナーゼ阻害薬です。
TxGNN モデルは**脂肪肉腫 (liposarcoma)** に有効である可能性を予測しています。
ただし、脂肪肉腫そのものを直接調べた臨床試験や文献はなく、エビデンスレベルは **L5**（モデル予測が中心）です。軟部肉腫全般を対象とした **1 件の臨床試験**と、関連する文献が間接的な手がかりとなっています。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 根治切除不能又は転移性の腎細胞癌／切除不能な肝細胞癌／根治切除不能な甲状腺癌 |
| 予測新規適応症 | 脂肪肉腫 (liposarcoma) |
| TxGNN 予測スコア | 0.9982 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 1 件／全 1 件） |
| 承認番号数 | 1 件（有効 1 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-sorafenib-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（ネクサバール錠200mg）の効能又は効果は「根治切除不能又は転移性の腎細胞癌／切除不能な肝細胞癌／根治切除不能な甲状腺癌」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ネクサバール錠200mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00054545、2026年4月 改訂（第8版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00054545)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-sorafenib-1 -->

## この予測が妥当である理由

米国 FDA が承認した Sorafenib の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「ソラフェニブはin vitroにおいて腫瘍細胞の増殖を抑制するキナーゼ阻害剤である。ソラフェニブは複数の細胞内キナーゼ（c-CRAF、BRAF及び変異型BRAF）及び細胞表面キナーゼ（KIT、FLT- 3、RET、RET/PTC、VEGFR-1、VEGFR- 2、VEGFR- 3及びPDGFR-ß）を阻害することが示された。」英語原文："Sorafenib is a kinase inhibitor that decreases tumor cell proliferation in vitro. Sorafenib was shown to inhibit multiple intracellular (c-CRAF, BRAF and mutant BRAF) and cell surface kinases (KIT, FLT- 3, RET, RET/PTC, VEGFR-1, VEGFR- 2, VEGFR- 3, and PDGFR-ß)."（[DailyMed: Nexavar (sorafenib) prescribing information, Bayer HealthCare Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b50667e4-5ebc-4968-a646-d605058dbef0)、版 2023-08-28、参照日 2026-11-19）。ソラフェニブは RAF、VEGFR、PDGFR、KIT を阻害するマルチキナーゼ阻害薬として知られています。腫瘍の血管新生と MAPK シグナルを抑える可能性があり、軟部肉腫でも同様の経路が関与すると考えられます。

脂肪肉腫は軟部肉腫の一種です。研究室レベルでは、脱分化型脂肪肉腫の細胞株でソラフェニブによる MAPK シグナルの抑制や増殖抑制が検討されています。ただし、これは脂肪肉腫の細胞株を含む前臨床研究であり、患者での有効性を示すものではありません。軟部肉腫に対する臨床的な活性は限定的で、組織型によって差があるとみられます。

したがって、機序的な妥当性はあるものの、脂肪肉腫での有効性を直接裏付ける研究は見当たりません。

## 臨床試験エビデンス

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT00217620](https://clinicaltrials.gov/study/NCT00217620) | Phase 2 | 完了 | 51 | 進行軟部肉腫に対するソラフェニブの第 2 相試験。軟部肉腫全般が対象で、脂肪肉腫に限定した試験ではありません。 |

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [21751200](https://pubmed.ncbi.nlm.nih.gov/21751200/) | 2012 | 第 2 相試験（コホート） | Cancer | 進行軟部肉腫を対象とした SWOG 主導の多施設第 2 相試験（S0505）。脂肪肉腫に限定した試験ではありません。 |
| [24554062](https://pubmed.ncbi.nlm.nih.gov/24554062/) | 2014 | 第 1 相試験（コホート） | Ann Surg Oncol | 四肢の局所進行軟部肉腫で、術前の放射線治療とソラフェニブの併用を評価。 |
| [24712007](https://pubmed.ncbi.nlm.nih.gov/24712007/) | 2014 | Review | Magyar onkologia | 軟部肉腫の薬物治療が組織型ごとに決まる傾向を概説。 |
| [22987955](https://pubmed.ncbi.nlm.nih.gov/22987955/) | 2012 | Review | Ann Oncol | 組織型別の軟部肉腫治療を概説。脂肪肉腫ではトラベクテジンの活性が示されています。 |
| [18413802](https://pubmed.ncbi.nlm.nih.gov/18413802/) | 2008 | 前臨床（in vitro） | Mol Cancer Ther | 悪性末梢神経鞘腫瘍と脱分化型脂肪肉腫の細胞株を用い、ソラフェニブによる増殖と MAPK シグナルへの影響を検討。 |

<!-- review:begin jp-lt-20261225-sorafenib-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Sorafenib を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT00858871](https://clinicaltrials.gov/study/NCT00858871) | First Line Hepato Cellular Carcinoma (HCC) | Phase 3 | Completed | 1714 | Local Institution | 2009-05 – 2013-09 |
| [NCT03298451](https://clinicaltrials.gov/study/NCT03298451) | Study of Durvalumab and Tremelimumab as First-line Treatment in Patients With Advanced Hepatocellular Carcinoma | Phase 3 | Active Not Recruiting | 1324 | Research Site | 2017-10-11 – 2027-12-31 |
| [NCT00692770](https://clinicaltrials.gov/study/NCT00692770) | Sorafenib as Adjuvant Treatment in the Prevention Of Recurrence of Hepatocellular Carcinoma (STORM) | Phase 3 | Completed | 1114 | Kashiwa-shi • Kanazawa • Yokohama ほか 14 施設 | 2008-08-15 – 2014-11-28 |
| [NCT00699374](https://clinicaltrials.gov/study/NCT00699374) | Study Of Sunitinib Malate Versus Sorafenib In Patients With Inoperable Liver Cancer | Phase 3 | Terminated | 1075 | Pfizer Investigational Site | 2008-07 – 2011-12 |
| [NCT01009593](https://clinicaltrials.gov/study/NCT01009593) | Efficacy and Tolerability of ABT-869 Versus Sorafenib in Advanced Hepatocellular Carcinoma (HCC) | Phase 3 | Terminated | 1035 | Site Reference ID/Investigator# 26506 • Site Reference ID/Investigator# 36308 • Site Reference ID/Investigator# 37602 ほか 17 施設 | 2010-01 – 2012-07 |
| [NCT01761266](https://clinicaltrials.gov/study/NCT01761266) | A Multicenter, Open-Label, Phase 3 Trial to Compare the Efficacy and Safety of Lenvatinib (E7080) Versus Sorafenib in First-line Treatment of Particip… | Phase 3 | Completed | 954 | Facility # 1 • Facility # 2 | 2013-03-01 – 2021-03-10 |
| [NCT02576509](https://clinicaltrials.gov/study/NCT02576509) | An Investigational Immuno-therapy Study of Nivolumab Compared to Sorafenib as a First Treatment in Patients With Advanced Hepatocellular Carcinoma | Phase 3 | Completed | 743 | Local Institution - 0100 • Local Institution - 0103 • Local Institution - 0107 ほか 16 施設 | 2015-12-07 – 2024-02-07 |
| [NCT04039607](https://clinicaltrials.gov/study/NCT04039607) | A Study of Nivolumab in Combination With Ipilimumab in Participants With Advanced Hepatocellular Carcinoma | Phase 3 | Completed | 732 | Local Institution - 0193 • Local Institution - 0203 • Local Institution - 0176 ほか 17 施設 | 2019-09-30 – 2026-07-09 |
| [NCT00678392](https://clinicaltrials.gov/study/NCT00678392) | Axitinib (AG 013736) As Second Line Therapy For Metastatic Renal Cell Cancer | Phase 3 | Completed | 723 | Hokkaido University Hospital • Sapporo Medical University School of Medicine • University of Tsukuba, Graduate School of Comprehensive Human Sciences, Department of Urology ほか 15 施設 | 2008-09-03 – 2016-02-25 |
| [NCT00863746](https://clinicaltrials.gov/study/NCT00863746) | A 3rd/4th Line Placebo-controlled Trial of Sorafenib in Patients With Predominantly Non Squamous Non-Small Cell Lung Cancer (NSCLC). | Phase 3 | Completed | 703 | Nagoya • Kashiwa • Fukuoka ほか 5 施設 | 2009-04 – 2013-04 |
| [NCT03412773](https://clinicaltrials.gov/study/NCT03412773) | A Study of Tislelizumab Versus Sorafenib in Participants With Unresectable Hepatocellular Carcinoma (HCC) | Phase 3 | Completed | 684 | Fujita Health University Hospital • Ehime Prefectural Central Hospital Gastroenterologic Medicine • National Hospital Organization Kyushu Medical Center ほか 23 施設 | 2017-12-18 – 2023-12-14 |
| [NCT01223027](https://clinicaltrials.gov/study/NCT01223027) | Study of Dovitinib Versus Sorafenib in Patients With Metastatic Renal Cell Carcinoma | Phase 3 | Completed | 564 | Novartis Investigative Site | 2011-03 – 2014-06 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 36 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-sorafenib-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620006778 | ネクサバール錠２００ｍｇ | 有効 |

<!-- licenses:end -->

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 分子標的薬（マルチキナーゼ阻害薬） |

骨髄抑制リスク、催吐性、モニタリング項目、取り扱い防護については、添付文書の警告および注意事項を参照してください。

<!-- review:begin jp-lf-20261225-sorafenib-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Sorafenib のデータには医薬品コードが 1 件あり、うち有効が 1 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠２００ｍｇ | 1 |
| 単剤／配合剤 | 単剤 | 1 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 1 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-sorafenib-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：相互作用データが 100 件あります。主なものは次のとおりです。
  - **Major**：ドラセトロン
  - **Moderate**：ファモチジン、ロペラミド、デキサメタゾン、クラリスロマイシン、レボフロキサシン、パロノセトロン、ナルトレキソンなど

その他の警告や禁忌については、添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 脂肪肉腫を直接調べた臨床試験や文献がなく、エビデンスレベルは L5 です。
- 軟部肉腫全般の試験や前臨床データは参考になりますが、脂肪肉腫での有効性を示す根拠にはなりません。

**進める場合に必要なもの：**
- 脂肪肉腫（特に脱分化型など組織型別）を対象とした臨床データの収集
- 軟部肉腫の第 2 相試験の組織型別の結果の精査
- 詳細な作用機序データの補充
- 添付文書の警告・禁忌・注意事項の確認と安全性評価

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Nexavar (sorafenib) prescribing information, Bayer HealthCare Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b50667e4-5ebc-4968-a646-d605058dbef0) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→根治切除不能又は転移性の腎細胞癌／切除不能な肝細胞癌／根治切除不能な甲状腺癌… | 訂正 | [添付文書（効能又は効果）：ネクサバール錠200mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00054545、2026年4月 改訂（第8版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00054545)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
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

**商品名**：ネクサバール

**販売名（規格別）**：ネクサバール錠200mg
<!-- brand-names:end -->

