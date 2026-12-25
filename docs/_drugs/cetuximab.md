---
layout: default
title: Cetuximab
parent: モデル予測のみ
nav_order: 68
evidence_level: L5
indication_count: 10
monitor_inn: "Cetuximab"
predicted_indications: ["chondroid hamartoma", "non-seminomatous lesion", "bronchial adenomas/carcinoids childhood", "ductal or ductular proliferation", "tumor of testis and paratestis", "odontogenic cyst", "thyroglossal duct cyst", "cystic neoplasm", "epiglottis neoplasm", "pre-malignant neoplasm"]
last_modified_at: 2026-11-24
description: "Cetuximab：予測新適応症は軟骨様過誤腫 (Chondroid Hamartoma)（エビデンスレベル L5）。既存適応症：結腸直腸癌、頭頸部扁平上皮癌（咽頭・喉頭の扁平上皮癌を含む）"
---

# Cetuximab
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

## セツキシマブ：結腸直腸癌・頭頸部扁平上皮癌から軟骨様過誤腫へ
{: .text-alpha }

## 一言要約

セツキシマブは抗 EGFR モノクローナル抗体で、元々は結腸直腸癌や頭頸部の扁平上皮癌の治療に使用されてきました。
TxGNN モデルは、予測スコア上位に**軟骨様過誤腫 (Chondroid Hamartoma)** を挙げていますが、この疾患に関する臨床試験・文献はなく、モデル予測のみに基づいています。
なお、予測上位 10 件の中では、**前悪性腫瘍 (Pre-malignant Neoplasm)** に **4 件の臨床試験**と **2 編の文献**があり、最も裏付けが進んでいます。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 結腸直腸癌、頭頸部扁平上皮癌（咽頭・喉頭の扁平上皮癌を含む） |
| 予測新規適応症 | 軟骨様過誤腫 (Chondroid Hamartoma) |
| TxGNN 予測スコア | 0.9995 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 2 件／全 2 件） |
| 承認番号数 | 2 件（有効 2 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Cetuximab の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「上皮成長因子受容体（EGFR、HER1、c-ErbB-1）は膜貫通型糖タンパク質であり、EGFR、HER2、HER3およびHER4を含むI型受容体チロシンキナーゼのサブファミリーの一員である。EGFRは、皮膚および毛包を含む多くの正常上皮組織において恒常的に発現している。[…] セツキシマブは正常細胞および腫瘍細胞の両方のEGFRに特異的に結合し、上皮成長因子（EGF）およびトランスフォーミング増殖因子αなどのその他のリガンドの結合を競合的に阻害する。」英語原文："The epidermal growth factor receptor (EGFR, HER1, c-ErbB-1) is a transmembrane glycoprotein that is a member of a subfamily of type I receptor tyrosine kinases including EGFR, HER2, HER3, and HER4. The EGFR is constitutively expressed in many normal epithelial tissues, including the skin and hair follicle. […] Cetuximab binds specifically to the EGFR on both normal and tumor cells, and competitively inhibits the binding of epidermal growth factor (EGF) and other ligands, such as transforming growth factor-alpha."（[DailyMed: Erbitux (cetuximab) prescribing information, ImClone LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8bc6397e-4bd8-4d37-a007-a327e4da34d9)、版 2026-04-16、参照日 2026-11-19）。既知の情報によると、セツキシマブは上皮成長因子受容体 (EGFR) を標的とする抗体医薬で、EGFR を発現する転移性結腸直腸癌や、放射線療法併用の頭頸部扁平上皮癌で使用されてきました。

ただし、軟骨様過誤腫に EGFR 依存性があることを示す根拠は確認されていません。この予測は TxGNN モデル(ディープラーニング)のスコアに基づくもので、モデルが関連疾患間で学習した類似性を反映している可能性があり、生物学的な根拠ではありません。

参考として、予測上位 10 件のうち一部は機序的にもっともらしい候補です。
- **前悪性腫瘍**：EGFR は上気道消化管の発がん初期から過剰発現するため、化学予防的な役割の可能性があります。
- **嚢胞性腫瘍**：EGFR を発現する腺様嚢胞癌などの唾液腺癌で検討されていますが、有効性は限定的です。
- **歯原性嚢胞**：嚢胞から生じる原発性骨内癌（扁平上皮癌）での EGFR 阻害に関連しますが、嚢胞自体の治療根拠ではありません。

## 臨床試験エビデンス

軟骨様過誤腫（予測第 1 位）に関連する臨床試験の登録は、現在ありません。

参考として、前悪性腫瘍（予測第 10 位）の試験を示します。

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT00524017](https://clinicaltrials.gov/study/NCT00524017) | Phase 2 | 完了 | 35 | 高リスク前悪性上気道消化管病変に対するセツキシマブ単剤の無作為化試験 |
| [NCT00482222](https://clinicaltrials.gov/study/NCT00482222) | Phase 3 | 不明 | 340 | 切除可能な大腸肝転移における、オキサリプラチン/フルオロピリミジンへのセツキシマブ上乗せの比較（間接的な支持のみ） |
| [NCT00719199](https://clinicaltrials.gov/study/NCT00719199) | Phase 1 | 中止 | 21 | 進行大腸癌における FOLFIRI + セツキシマブ + IMO-2055 の第 1b 相試験 |
| [NCT00537823](https://clinicaltrials.gov/study/NCT00537823) | Phase 2 | 中止 | 9 | 大腸癌肝転移の肝切除前の短期 FOLFOX 療法と術後合併症（周辺的な支持のみ） |

## 文献エビデンス

軟骨様過誤腫に関連する文献は、現在ありません。

参考として、前悪性腫瘍（予測第 10 位）の文献を示します。

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [24412287](https://pubmed.ncbi.nlm.nih.gov/24412287/) | 2014 | Review | Oral Oncology | 口腔前悪性病変では EGFR 発現が増加しており、頭頸部癌の化学予防の標的となり得る |
| [33243986](https://pubmed.ncbi.nlm.nih.gov/33243986/) | 2020 | Review | Nature Reviews Disease Primers | 頭頸部扁平上皮癌の疫学、発症機序、治療の総説 |

<!-- review:begin jp-lt-20261225-cetuximab-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Cetuximab を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT06662786](https://clinicaltrials.gov/study/NCT06662786) | A Study of Amivantamab and mFOLFOX6 or FOLFIRI Versus Cetuximab and mFOLFOX6 or FOLFIRI as First-line Treatment in Participants With KRAS/NRAS and BRA… | Phase 3 | Recruiting | 1000 | Chiba Cancer Center • National Cancer Center Hospital • National Cancer Center Hospital East ほか 6 施設 | 2024-10-18 – 2032-01-20 |
| [NCT02741570](https://clinicaltrials.gov/study/NCT02741570) | Study of Nivolumab in Combination With Ipilimumab Compared to the Standard of Care (Extreme Regimen) as First Line Treatment in Patients With Recurren… | Phase 3 | Completed | 947 | Local Institution - 0106 • Local Institution - 0100 • Local Institution - 0113 ほか 16 施設 | 2016-10-05 – 2022-09-22 |
| [NCT00678535](https://clinicaltrials.gov/study/NCT00678535) | Erbitux in Combination With Xeloda and Cisplatin in Advanced Esophago-gastric Cancer | Phase 3 | Completed | 904 | Research site | 2008-06 – 2013-02 |
| [NCT04607421](https://clinicaltrials.gov/study/NCT04607421) | A Study of Encorafenib Plus Cetuximab With or Without Chemotherapy in People With Previously Untreated Metastatic Colorectal Cancer | Phase 3 | Active Not Recruiting | 841 | Chiba cancer center • National Cancer Center Hospital East • Hokkaido University Hospital ほか 16 施設 | 2020-12-21 – 2027-07-29 |
| [NCT04008030](https://clinicaltrials.gov/study/NCT04008030) | A Study of Nivolumab, Nivolumab Plus Ipilimumab, or Investigator's Choice Chemotherapy for the Treatment of Participants With Deficient Mismatch Repai… | Phase 3 | Active Not Recruiting | 839 | Local Institution - 0109 • Local Institution - 0112 • Local Institution - 0107 ほか 17 施設 | 2019-08-05 – 2027-03-23 |
| [NCT02551159](https://clinicaltrials.gov/study/NCT02551159) | Phase III Open Label Study of MEDI 4736 With/Without Tremelimumab Versus Standard of Care (SOC) in Recurrent/Metastatic Head and Neck Cancer | Phase 3 | Completed | 823 | Research Site | 2015-10-15 – 2021-05-21 |
| [NCT02928224](https://clinicaltrials.gov/study/NCT02928224) | Study of Encorafenib + Cetuximab Plus or Minus Binimetinib vs. Irinotecan/Cetuximab or Infusional 5-Fluorouracil (5-FU)/Folinic Acid (FA)/Irinotecan (… | Phase 3 | Completed | 702 | Chayagasaka Eye Clinic • Aichi Cancer Center Hospital • National Cancer Center Hospital East ほか 10 施設 | 2016-10-13 – 2022-11-10 |
| [NCT06750094](https://clinicaltrials.gov/study/NCT06750094) | A Study of Amivantamab and FOLFIRI Versus Cetuximab/Bevacizumab and FOLFIRI in Participants With KRAS/NRAS and BRAF Wild-type Colorectal Cancer Who Ha… | Phase 3 | Recruiting | 700 | Chiba Cancer Center • National Cancer Center Hospital • National Cancer Center Hospital East ほか 7 施設 | 2024-12-12 – 2029-04-13 |
| [NCT04892173](https://clinicaltrials.gov/study/NCT04892173) | JNJ-90301900 (NBTXR3) Activated by Radiotherapy With or Without Cetuximab in LA-HNSCC | Phase 3 | Recruiting | 500 | Tokyo Medical and Dental University Hospital • Hiroshima University Hospital • National Cancer Center Hospital East ほか 7 施設 | 2021-12-10 – 2028-06-30 |
| [NCT06997497](https://clinicaltrials.gov/study/NCT06997497) | A Clinical Study of Calderasib (MK-1084) With Targeted Therapy and Chemotherapy in People With Colorectal Cancer (MK-1084-012/KANDLELIT-012) | Phase 3 | Recruiting | 477 | Aichi Cancer Center ( Site 0855) • National Cancer Center Hospital East ( Site 0851) • Teine Keijinkai Hospital ( Site 0864) ほか 13 施設 | 2025-07-16 – 2030-10-27 |
| [NCT04590963](https://clinicaltrials.gov/study/NCT04590963) | Assessment of Efficacy and Safety of Monalizumab Plus Cetuximab Compared to Placebo Plus Cetuximab in Recurrent or Metastatic Head and Neck Cancer | Phase 3 | Active Not Recruiting | 370 | Research Site | 2020-10-02 – 2027-03-24 |
| [NCT02105636](https://clinicaltrials.gov/study/NCT02105636) | Trial of Nivolumab vs Therapy of Investigator's Choice in Recurrent or Metastatic Head and Neck Carcinoma (CheckMate 141) | Phase 3 | Completed | 361 | Local Institution - 0056 • Local Institution - 0060 • Local Institution - 0062 ほか 5 施設 | 2014-05-29 – 2021-09-10 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 46 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-cetuximab-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 629926601 | アービタックス注射液５００ｍｇ １００ｍＬ | 有効 |
| 620008443 | アービタックス注射液１００ｍｇ ２０ｍＬ | 有効 |

<!-- licenses:end -->

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 分子標的薬（抗 EGFR モノクローナル抗体） |
| 骨髄抑制リスク | 添付文書の警告および注意事項を参照してください |
| 催吐性分類 | 添付文書の警告および注意事項を参照してください |
| モニタリング項目 | 添付文書を参照してください。文献上は重度の infusion reaction や皮膚障害の報告があります |
| 取り扱い防護 | 添付文書の警告および注意事項を参照してください |

<!-- review:begin jp-lf-20261225-cetuximab-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Cetuximab のデータには医薬品コードが 2 件あり、うち有効が 2 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 注射液５００ｍｇ １００ｍＬ | 1 |
| 規格・剤形 | 注射液１００ｍｇ ２０ｍＬ | 1 |
| 単剤／配合剤 | 単剤 | 2 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 2 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-cetuximab-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：20 件が確認されています。
  - **Major**：アミノレブリン酸、サリドマイド
  - **Moderate**：プロトンポンプ阻害薬（オメプラゾール、エソメプラゾール、ランソプラゾール、パントプラゾール、ラベプラゾールなど）、フルオロウラシル、カペシタビン、シスプラチン、カルボプラチン、オキサリプラチン、イデラリシブ、メトキサレン、ベルテポルフィンなど
- 添付文書の警告・禁忌の情報は、現時点で取得できていません。詳細は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 予測第 1 位の軟骨様過誤腫には、臨床試験・文献がなく、機序的な根拠もありません（L5）。
- 上位候補の中では前悪性腫瘍（L2）が最も進んでいますが、結果が未報告で長期投与の毒性も懸念されます。

<!-- review:begin jp-lic-20261106-cetuximab-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「また、日本での承認は 2 件とも取消済みです。上位候補の中では前悪性腫瘍（L2）が最も進んでいますが、結果が未報告で長期投与の毒性も懸念されます。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-cetuximab-1 -->

**進める場合に必要なもの：**
- 作用機序（MOA）データの補完
- PMDA 添付文書の警告・禁忌の取得と安全性評価
- 軟骨様過誤腫における EGFR 発現・依存性の基礎的な検証
- 前悪性腫瘍を優先候補とする場合、NCT00524017 の結果データの確認
- 日本での販売状況と、供給可能性の確認

<!-- review:begin jp-lic-20261106-cetuximab-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「日本での販売状況（承認取消の経緯を含む）と、供給可能性の確認」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-cetuximab-2 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「また、日本での承認は 2 件とも取消済みです」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「承認取消の経緯を含む」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Erbitux (cetuximab) prescribing information, ImClone LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8bc6397e-4bd8-4d37-a007-a327e4da34d9) |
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

**商品名**：アービタックス

**販売名（規格別）**：アービタックス注射液100mg 20mL、アービタックス注射液500mg 100mL
<!-- brand-names:end -->

