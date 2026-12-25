---
layout: default
title: Bevacizumab
parent: モデル予測のみ
nav_order: 44
evidence_level: L5
indication_count: 10
monitor_inn: "bevacizumab"
predicted_indications: ["epiglottis neoplasm", "benign neoplasm of tongue", "tumor of testis and paratestis", "benign neoplasm of hypopharynx", "benign neoplasm of floor of mouth", "cervical neuroblastoma", "cystic neoplasm", "nasal cavity inverting papilloma", "mesenchymoma", "schwannoma of jugular foramen"]
last_modified_at: 2026-11-24
description: "Bevacizumab：予測新適応症は喉頭蓋腫瘍 (Epiglottis Neoplasm)（第 1 位）／嚢胞性腫瘍 (Cystic Neoplasm)（エビデンス最多）（エビデンスレベル L5）。既存適応症：腹膜癌、原発性腹膜癌、卵巣悪性上皮性腫瘍、乳癌、結腸の転移性腫瘍、膠芽腫など（日本の承認適応症の記載はなし）"
---

# Bevacizumab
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

## ベバシズマブ：卵巣癌・乳癌などの悪性腫瘍から喉頭蓋腫瘍へ
{: .text-alpha }

## 一言要約

ベバシズマブは VEGF-A を中和する抗体薬で、元々は卵巣癌、乳癌、結腸の転移性腫瘍、膠芽腫などの治療対象として知られています。
TxGNN モデルの予測順位第 1 位は**喉頭蓋腫瘍 (Epiglottis Neoplasm)** ですが、実際の研究が最も多いのは第 7 位の**嚢胞性腫瘍 (Cystic Neoplasm)** で、**5 件の臨床試験**と **20 編の文献**があります。ただし、これらの多くは既に確立している卵巣癌の研究であり、直接的な証拠は限定的です。

本レポートでは、予測第 1 位の喉頭蓋腫瘍を基準に概要を示し、エビデンスが最も充実している嚢胞性腫瘍を併せて評価します。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 腹膜癌、原発性腹膜癌、卵巣悪性上皮性腫瘍、乳癌、結腸の転移性腫瘍、膠芽腫など（日本の承認適応症の記載はなし） |
| 予測新規適応症 | 喉頭蓋腫瘍 (Epiglottis Neoplasm)（第 1 位）／嚢胞性腫瘍 (Cystic Neoplasm)（エビデンス最多） |
| TxGNN 予測スコア | 喉頭蓋腫瘍 0.9990／嚢胞性腫瘍 0.9989 |
| エビデンスレベル | 喉頭蓋腫瘍 L5／嚢胞性腫瘍 L2 |
| 日本市販状況 | 販売中（有効な承認 2 件／全 2 件） |
| 承認番号数 | 2 件（有効 2 件） |
| 推奨決定 | 喉頭蓋腫瘍 Hold／嚢胞性腫瘍 Hold（追加検証が必要） |

## この予測が妥当である理由

現在、詳細な作用機序データは登録されていません。ただし、ベバシズマブは VEGF-A を中和し、腫瘍の血管新生を抑えるモノクローナル抗体として知られています。

喉頭蓋腫瘍は頭頸部腫瘍であり、血管新生の関与が考えられるため、機序的には適用可能性があります。ただし、この疾患に特異的な試験や文献はなく、根拠はモデル予測のみです。

嚢胞性腫瘍については、漿液性・粘液性の卵巣嚢胞性腫瘍で VEGF 依存性の血管新生が関与するとされ、第 3 相試験と系統的レビューが存在します。しかしこれらは確立済みの卵巣癌のデータで、「嚢胞性腫瘍」という広い分類との直接性は限られます。

## 臨床試験エビデンス

喉頭蓋腫瘍（第 1 位）には登録試験がありません。以下は、エビデンスが最も多い嚢胞性腫瘍に関する試験です。

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT00565851](https://clinicaltrials.gov/study/NCT00565851) | Phase 3 | 進行中（募集終了） | 1052 | 白金感受性再発卵巣・腹膜・卵管癌で、化学療法へのベバシズマブ上乗せと二次的腫瘍減量手術を評価。最も関連性が高い |
| [NCT03074513](https://clinicaltrials.gov/study/NCT03074513) | Phase 2 | 進行中（募集終了） | 133 | 稀少固形腫瘍におけるアテゾリズマブ＋ベバシズマブの単群試験 |
| [NCT00023959](https://clinicaltrials.gov/study/NCT00023959) | Phase 1 | 完了 | 39 | 予後不良の頭頸部癌でのベバシズマブ＋フルオロウラシル＋ヒドロキシウレア＋放射線療法。安全性の参考情報 |
| [NCT00101348](https://clinicaltrials.gov/study/NCT00101348) | Phase 1/2 | 完了 | 66 | エルロチニブ・セツキシマブ・ベバシズマブの併用。機序と安全性の参考情報 |
| [NCT00492089](https://clinicaltrials.gov/study/NCT00492089) | Phase 2 | 完了 | 11 | 脳放射線障害に対するベバシズマブ。VEGF 阻害機序の参考のみ |

## 文献エビデンス

嚢胞性腫瘍に関する文献のうち、主なものを示します（喉頭蓋腫瘍には文献なし）。

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [37754507](https://pubmed.ncbi.nlm.nih.gov/37754507/) | 2023 | Systematic review | Current Oncology | 低悪性度漿液性卵巣癌に対するベバシズマブの系統的レビュー。一定の活性が示されている |
| [40700681](https://pubmed.ncbi.nlm.nih.gov/40700681/) | 2025 | RCT | J Clin Oncol | 白金抵抗性の高悪性度漿液性卵巣癌でアルペリシブ＋オラパリブと化学療法を比較（ベバシズマブ自体の試験ではない） |
| [38328890](https://pubmed.ncbi.nlm.nih.gov/38328890/) | 2024 | 後ろ向き研究 | Future Oncology | 再発低悪性度漿液性卵巣癌 51 例で奏効率 54.1% |
| [32494876](https://pubmed.ncbi.nlm.nih.gov/32494876/) | 2020 | Review | Current Oncology Reports | 進行高悪性度漿液性卵巣癌の一次治療。VEGF 阻害の位置づけを解説 |
| [31989304](https://pubmed.ncbi.nlm.nih.gov/31989304/) | 2020 | Review | Current Oncology Reports | 低悪性度漿液性腫瘍の標準治療と新規治療の概説 |
| [38428089](https://pubmed.ncbi.nlm.nih.gov/38428089/) | 2024 | Cohort | Respiratory Investigation | 肺の浸潤性粘液性腺癌でベバシズマブ併用療法が良好な反応 |
| [37657955](https://pubmed.ncbi.nlm.nih.gov/37657955/) | 2023 | 観察研究 | Clinical Colorectal Cancer | 虫垂原発の腹膜偽粘液腫でマイトマイシン C＋カペシタビン＋ベバシズマブ |
| [27498762](https://pubmed.ncbi.nlm.nih.gov/27498762/) | 2016 | Cohort | Scientific Reports | 間葉系卵巣癌に濃縮される VEGF 依存性遺伝子シグネチャーが予後を予測 |

<!-- review:begin jp-lt-20261225-bevacizumab-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Bevacizumab を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT01854593](https://clinicaltrials.gov/study/NCT01854593) | Prospective Randomized Controlled Study of Intravitreal Injection of Bevacizumab for Proliferative Diabetic Retinopathy | Phase 4 | Completed | 69 | Surugadai Nihon University Hospital | 2012-05 – 2014-03 |
| [NCT00528567](https://clinicaltrials.gov/study/NCT00528567) | BEATRICE Study: A Study of Bevacizumab (Avastin) Adjuvant Therapy in Triple Negative Breast Cancer | Phase 3 | Completed | 2591 | Aichi • Ehime • Fukuoka ほか 4 施設 | 2007-12 – 2014-06 |
| [NCT00262847](https://clinicaltrials.gov/study/NCT00262847) | Carboplatin and Paclitaxel With or Without Bevacizumab in Treating Patients With Stage III or Stage IV Ovarian Epithelial, Primary Peritoneal, or Fall… | Phase 3 | Completed | 1873 | Tohoku University School of Medicine • Kure National Hospital • Iwate Medical University School of Medicine ほか 7 施設 | 2005-09 – 2015-04 |
| [NCT07213804](https://clinicaltrials.gov/study/NCT07213804) | A Three-Part Phase 3 Study of Sofetabart Mipitecan in Participants With Platinum-Resistant (Part A) and Platinum-Sensitive (Parts B and C) Ovarian Can… | Phase 3 | Recruiting | 1630 | Hyogo Cancer Center • National Cancer Center Hospital • National Hospital Organization Kyushu Cancer Center ほか 13 施設 | 2025-10-22 – 2031-08 |
| [NCT03737643](https://clinicaltrials.gov/study/NCT03737643) | Durvalumab Treatment in Combination With Chemotherapy and Bevacizumab, Followed by Maintenance Durvalumab, Bevacizumab and Olaparib Treatment in Advan… | Phase 3 | Active Not Recruiting | 1407 | Research Site | 2019-01-04 – 2026-12-23 |
| [NCT03740165](https://clinicaltrials.gov/study/NCT03740165) | Study of Chemotherapy With Pembrolizumab (MK-3475) Followed by Maintenance With Olaparib (MK-7339) for the First-Line Treatment of Women With BRCA Non… | Phase 3 | Completed | 1367 | National Cancer Center Hospital East ( Site 2602) • National Hospital Organization Shikoku Cancer Center ( Site 2601) • Ehime University Hospital ( Site 2600) ほか 13 施設 | 2018-12-18 – 2026-06-16 |
| [NCT03038100](https://clinicaltrials.gov/study/NCT03038100) | A Study of Atezolizumab Versus Placebo in Combination With Paclitaxel, Carboplatin, and Bevacizumab in Participants With Newly-Diagnosed Stage III or… | Phase 3 | Completed | 1301 | Nagoya University Hospital • National Hospital Organization Shikoku Cancer Center • Ehime University Hospital ほか 19 施設 | 2017-03-08 – 2022-08-12 |
| [NCT02753127](https://clinicaltrials.gov/study/NCT02753127) | A Study of Napabucasin (BBI-608) in Combination With FOLFIRI in Adult Patients With Previously Treated Metastatic Colorectal Cancer | Phase 3 | Completed | 1253 | Aichi Cancer Center Hospital • National Cancer Center Hospital East • National Hospital Organization Shikoku Cancer Center ほか 13 施設 | 2016-06 – 2021-05-12 |
| [NCT06921785](https://clinicaltrials.gov/study/NCT06921785) | Phase III Study of Rilvegostomig in Combination With Bevacizumab With or Without Tremelimumab as First-line Treatment of Hepatocellular Carcinoma | Phase 3 | Recruiting | 1220 | Research Site | 2025-05-06 – 2030-09-30 |
| [NCT02366143](https://clinicaltrials.gov/study/NCT02366143) | A Study of Atezolizumab in Combination With Carboplatin Plus (+) Paclitaxel With or Without Bevacizumab Compared With Carboplatin+Paclitaxel+Bevacizum… | Phase 3 | Completed | 1202 | National Hospital Organization Shikoku Cancer Center • National Hospital Organization Kyushu Medical Center • NHO Kyushu Cancer Center ほか 12 施設 | 2015-03-31 – 2020-12-07 |
| [NCT00565851](https://clinicaltrials.gov/study/NCT00565851) | Carboplatin, Paclitaxel and Gemcitabine Hydrochloride With or Without Bevacizumab After Surgery in Treating Patients With Recurrent Ovarian, Epithelia… | Phase 3 | Active Not Recruiting | 1052 | Tohoku University School of Medicine • Kure Medical Center and Chugoku Cancer Center • Hokkaido University Hospital ほか 13 施設 | 2007-12-06 – 2028-01-01 |
| [NCT07216703](https://clinicaltrials.gov/study/NCT07216703) | A Clinical Study of Sacituzumab Tirumotecan (MK-2870) in Combination With Pembrolizumab (MK-3475) as First-line Maintenance Treatment of Cervical Canc… | Phase 3 | Recruiting | 1023 | Aichi Cancer Center ( Site 2114) • Ehime University Hospital ( Site 2105) • Kurume University Hospital ( Site 2112) ほか 16 施設 | 2026-01-19 – 2031-10-29 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 138 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-bevacizumab-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620004873 | アバスチン点滴静注用４００ｍｇ／１６ｍＬ | 有効 |
| 620004872 | アバスチン点滴静注用１００ｍｇ／４ｍＬ | 有効 |

<!-- licenses:end -->

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 分子標的薬（抗 VEGF モノクローナル抗体）。従来型の細胞毒性薬ではない |
| 骨髄抑制リスク | 単剤では低い（併用する化学療法に依存） |
| 催吐性分類 | 低 |
| モニタリング項目 | 添付文書の警告および注意事項を参照してください |
| 取り扱い防護 | 添付文書および施設の抗悪性腫瘍薬取り扱い規程に従ってください |

<!-- review:begin jp-lf-20261225-bevacizumab-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Bevacizumab のデータには医薬品コードが 2 件あり、うち有効が 2 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 注用４００ｍｇ／１６ｍＬ | 1 |
| 規格・剤形 | 注用１００ｍｇ／４ｍＬ | 1 |
| 単剤／配合剤 | 単剤 | 2 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 2 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-bevacizumab-1 -->

## 安全性に関する考慮事項

**薬物相互作用**（22 件の報告があり、重要度が高いものを示します）：
- **Major**：デフェリプロン、サマリウム (153Sm) レキシドロナム、パニツムマブ、スニチニブ、サリドマイド
- **Moderate**：ビスホスホネート系（アレンドロン酸、リセドロン酸、エチドロン酸、イバンドロン酸、パミドロン酸、チルドロン酸）、フィルグラスチム、ペグフィルグラスチム、サルグラモスチム、パリフェルミン、ストロンチウム-89、ラジウム-223、ロモソズマブ、イデラリシブ、リン-32 ほか

その他の警告・禁忌については、添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 予測第 1 位の喉頭蓋腫瘍は、モデル予測のみで臨床試験も文献もなく（L5）、現時点では評価できません。
- 嚢胞性腫瘍は L2 相当のデータがありますが、卵巣癌という既存用途の延長で、対象疾患との直接性が低いため、現時点での推進は難しい状況です。

<!-- review:begin jp-lic-20261106-bevacizumab-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「嚢胞性腫瘍は L2 相当のデータがありますが、卵巣癌という既存用途の延長で、対象疾患との直接性が低いため、現時点での推進は難しい状況です。／日本ではアバスチンの承認が 2 件とも取消済みで、市販品がありません。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-bevacizumab-1 -->

**進める場合に必要なもの：**
- PMDA の添付文書から警告・禁忌を取得し、安全性スクリーニングを実施する（必須）
- DrugBank から作用機序 (MOA) データを取得し、機序的な関連性を分析する
- 喉頭蓋腫瘍および嚢胞性腫瘍の具体的な病型（悪性か良性か）を定義し直し、疾患特異的な文献・試験を再検索する
- 日本の現行の販売状況と承認適応症を確認する（他社製品や後続品の有無を含む）
- 予測順位上位の頭頸部領域の腫瘍について、前臨床・症例レベルのエビデンスを追加調査する

<!-- review:begin jp-lic-20261106-bevacizumab-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「日本の現行の販売状況と承認適応症を確認する（取消の理由、他社製品や後続品の有無を含む）」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-bevacizumab-2 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本ではアバスチンの承認が 2 件とも取消済みで、市販品がありません」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「取消の理由」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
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

**商品名**：アバスチン

**販売名（規格別）**：アバスチン点滴静注用100mg/4mL、アバスチン点滴静注用400mg/16mL
<!-- brand-names:end -->

