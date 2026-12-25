---
layout: default
title: Cabozantinib
parent: モデル予測のみ
nav_order: 71
evidence_level: L5
indication_count: 5
monitor_inn: "Cabozantinib"
predicted_indications: ["liposarcoma", "ovarian myxoid liposarcoma", "amyotrophic lateral sclerosis", "bilateral parasagittal parieto-occipital polymicrogyria", "angiolipoma"]
last_modified_at: 2026-12-01
description: "Cabozantinib：予測新適応症は脂肪肉腫 (liposarcoma)（エビデンスレベル L5）。薬価基準の品目：2 件（現在収載 2 件）"
---

# Cabozantinib
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **5** 件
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

## カボザンチニブ：VEGFR・MET・AXL 阻害薬（キナーゼ阻害薬） → 脂肪肉腫 (liposarcoma)
{: .text-alpha }

## 一言要約

カボザンチニブは VEGFR2、MET、AXL を阻害するキナーゼ阻害薬です。
TxGNN モデルは**脂肪肉腫 (liposarcoma)** に有効である可能性を予測しています。
現在、軟部肉腫を対象とした **1 件の臨床試験**と **1 編の文献**が関連しますが、脂肪肉腫そのものを直接検討した研究はありません。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 根治切除不能又は転移性の腎細胞癌／がん化学療法後に増悪した切除不能な肝細胞癌 |
| 予測新規適応症 | 脂肪肉腫 (liposarcoma) |
| TxGNN 予測スコア | 0.9983 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 2 件／全 2 件） |
| 承認番号数 | 2 件（有効 2 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-cabozantinib-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（カボメティクス錠20mg）の効能又は効果は「根治切除不能又は転移性の腎細胞癌／がん化学療法後に増悪した切除不能な肝細胞癌」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：カボメティクス錠20mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00068700、2024年2月 改訂（第7版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00068700)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-cabozantinib-1 -->

## この予測が妥当である理由

現在、詳細な作用機序データは薬物情報に登録されていません。ただし、カボザンチニブは VEGFR2、MET、AXL を阻害するキナーゼ阻害薬と整理されています。これらは血管新生や腫瘍と間質のシグナル伝達に関わる分子です。

軟部肉腫ではこれらの経路が腫瘍の増殖に関与すると考えられており、脂肪肉腫は軟部肉腫の一種です。そのため、機序的には脂肪肉腫にも効果を示す可能性があります。ただし、脂肪肉腫に特化したエビデンスは限られており、現時点では推測の域を出ません。

## 臨床試験エビデンス

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT05836571](https://clinicaltrials.gov/study/NCT05836571) | Phase 2 | 進行中（募集終了） | 66 | 進行軟部肉腫で、イピリムマブ＋ニボルマブ単独とカボザンチニブ併用を比較するランダム化試験。脂肪肉腫は対象に含まれる亜型の一つですが、脂肪肉腫専用の試験ではなく、結果は未報告です。 |

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [41770651](https://pubmed.ncbi.nlm.nih.gov/41770651/) | 2026 | Phase 1 | American Journal of Clinical Oncology | 四肢軟部肉腫に対する術前カボザンチニブと放射線療法の併用の安全性を検討。瘻孔や穿孔のリスクが懸念されていました。 |

<!-- review:begin jp-lt-20261225-cabozantinib-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Cabozantinib を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT03768063](https://clinicaltrials.gov/study/NCT03768063) | A Study in Patients Previously Enrolled in a Genentech and/or F. Hoffmann-La Roche Ltd Sponsored Atezolizumab Study | Phase 3 | Active Not Recruiting | 1000 | Nagoya University Hospital • National Hospital Organization Shikoku Cancer Center • National Hospital Organization Kyushu Medical Center ほか 8 施設 | 2019-02-28 – 2028-07-05 |
| [NCT04586231](https://clinicaltrials.gov/study/NCT04586231) | A Study of Belzutifan (MK-6482) in Combination With Lenvatinib Versus Cabozantinib for Treatment of Renal Cell Carcinoma (MK-6482-011) | Phase 3 | Active Not Recruiting | 747 | Fujita Health University Hospital ( Site 5003) • National Cancer Center Hospital East ( Site 5000) • Toho University Sakura Medical Center ( Site 5014) ほか 15 施設 | 2021-02-25 – 2027-02-11 |
| [NCT07011719](https://clinicaltrials.gov/study/NCT07011719) | Study of Casdatifan and Cabozantinib Versus Placebo and Cabozantinib in Patients With Advanced Clear Cell Renal Cell Carcinoma | Phase 3 | Recruiting | 720 | Research Site | 2025-09-08 – 2030-12 |
| [NCT03141177](https://clinicaltrials.gov/study/NCT03141177) | A Study of Nivolumab Combined With Cabozantinib Compared to Sunitinib in Previously Untreated Advanced or Metastatic Renal Cell Carcinoma | Phase 3 | Completed | 701 | Local Institution - 0148 • Local Institution - 0156 • Local Institution - 0164 ほか 22 施設 | 2017-07-23 – 2026-04-01 |
| [NCT04446117](https://clinicaltrials.gov/study/NCT04446117) | Study of Cabozantinib in Combination With Atezolizumab Versus Second NHT in Subjects With mCRPC | Phase 3 | Active Not Recruiting | 575 | Exelixis Clinical Site #232 • Exelixis Clinical Site #100 • Exelixis Clinical Site #104 ほか 21 施設 | 2020-10-19 – 2026-10-16 |
| [NCT04338269](https://clinicaltrials.gov/study/NCT04338269) | A Study of Atezolizumab in Combination With Cabozantinib Compared to Cabozantinib Alone in Participants With Advanced Renal Cell Carcinoma After Immun… | Phase 3 | Terminated | 522 | Hokkaido University Hospital • University of Tsukuba Hospital • Yokohama City University Hospital ほか 5 施設 | 2020-07-28 – 2025-03-24 |
| [NCT07405164](https://clinicaltrials.gov/study/NCT07405164) | Extension Study for Participants in Studies That Include Belzutifan (MK-6482-043/LITESPARK-043) | Phase 3 | Recruiting | 450 | Toranomon Hospital ( Site 3100) • Kyushu University Hospital ( Site 3101) • Tokushima University Hospital ( Site 3102) | 2026-03-23 – 2034-04-22 |
| [NCT04471428](https://clinicaltrials.gov/study/NCT04471428) | Study of Atezolizumab in Combination With Cabozantinib Versus Docetaxel in Patients With Metastatic Non-Small Cell Lung Cancer Previously Treated With… | Phase 3 | Completed | 366 | Hyogo Cancer Center • Sendai Kousei Hospital • Osaka International Cancer Institute ほか 2 施設 | 2020-10-01 – 2025-01-17 |
| [NCT04211337](https://clinicaltrials.gov/study/NCT04211337) | A Study of Selpercatinib (LY3527723) in Participants With RET-Mutant Medullary Thyroid Cancer | Phase 3 | Active Not Recruiting | 291 | Aichi Cancer Center Hospital • National Cancer Center Hospital East • Hokkaido University Hospital ほか 5 施設 | 2020-02-11 – 2027-11 |
| [NCT03899155](https://clinicaltrials.gov/study/NCT03899155) | Pan Tumor Rollover Study | Phase 2 | Recruiting | 1500 | Local Institution - 0242 • Chiba Cancer Center • National Cancer Center Hospital East ほか 20 施設 | 2019-08-09 – 2029-08-25 |
| [NCT01658878](https://clinicaltrials.gov/study/NCT01658878) | An Immuno-therapy Study to Evaluate the Effectiveness, Safety and Tolerability of Nivolumab or Nivolumab in Combination With Other Agents in Patients… | Phase 1/2 | Completed | 657 | Local Institution - 0036 • Local Institution - 0038 • Local Institution - 0049 ほか 3 施設 | 2012-10-30 – 2024-11-12 |
| [NCT07293351](https://clinicaltrials.gov/study/NCT07293351) | A Study to Evaluate the Safety, Tolerability, and Efficacy of Pumitamig Alone or in Combination With Other Agents in Participants With Advanced Renal… | Phase 1/2 | Recruiting | 474 | Local Institution - 0180 • Local Institution - 0179 • The Cancer Institute Hospital of JFCR ほか 3 施設 | 2026-03-26 – 2031-11-26 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 16 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-cabozantinib-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622797001 | カボメティクス錠６０ｍｇ | 有効 |
| 622796901 | カボメティクス錠２０ｍｇ | 有効 |

<!-- licenses:end -->

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 分子標的薬（キナーゼ阻害薬） |
| 骨髄抑制リスク | 添付文書の警告および注意事項を参照してください |
| 催吐性分類 | 添付文書の警告および注意事項を参照してください |
| モニタリング項目 | CBC、肝腎機能、電解質など。詳細は添付文書を参照してください |
| 取り扱い防護 | 添付文書の警告および注意事項を参照してください |

<!-- review:begin jp-lf-20261225-cabozantinib-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Cabozantinib のデータには医薬品コードが 2 件あり、うち有効が 2 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠６０ｍｇ | 1 |
| 規格・剤形 | 錠２０ｍｇ | 1 |
| 単剤／配合剤 | 単剤 | 2 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 2 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-cabozantinib-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：データ上、100 件の相互作用が報告されています。主なものは次のとおりです。
  - 重大（Major）：アセチルサリチル酸、シサプリド、クラリスロマイシン、ドラセトロン、グラニセトロン、レボフロキサシン
  - 中等度（Moderate）：ロペラミド、アプレピタント、デキサメタゾン、ビサコジルなど

  QT 延長に関わる薬剤や CYP3A4 に影響する薬剤との併用には注意が必要です。そのほかの警告・禁忌については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
脂肪肉腫を直接検討した臨床試験や文献はなく、関連するのは軟部肉腫全般を対象とした Phase 2 試験 1 件と Phase 1 試験 1 件のみです。そのためエビデンスレベルは L5 にとどまり、現時点では TxGNN の予測を支持する裏付けは限定的です。

**進める場合に必要なもの：**
- 脂肪肉腫の亜型別の解析を含む臨床データ（NCT05836571 の結果など）
- 詳細な作用機序データ（MOA）
- 添付文書に基づく警告・禁忌の確認
- 放射線療法併用時の瘻孔・穿孔リスクなど、安全性モニタリング計画の策定

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→根治切除不能又は転移性の腎細胞癌／がん化学療法後に増悪した切除不能な肝細胞癌… | 訂正 | [添付文書（効能又は効果）：カボメティクス錠20mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00068700、2024年2月 改訂（第7版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00068700)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 2 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 12 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：カボメティクス

**販売名（規格別）**：カボメティクス錠20mg、カボメティクス錠60mg
<!-- brand-names:end -->

