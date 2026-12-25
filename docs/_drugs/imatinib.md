---
layout: default
title: Imatinib
parent: モデル予測のみ
nav_order: 160
evidence_level: L5
indication_count: 10
monitor_inn: "Imatinib"
predicted_indications: ["heart fibrosarcoma", "fibroblastic neoplasm", "conventional fibrosarcoma", "kidney fibrosarcoma", "low grade fibromyxoid sarcoma", "liposarcoma", "liver fibrosarcoma", "autosomal recessive familial Mediterranean fever", "ovarian myxoid liposarcoma", "familial rhabdoid tumor"]
last_modified_at: 2026-11-24
description: "Imatinib：予測新適応症は心臓線維肉腫 (heart fibrosarcoma)（エビデンスレベル L5）。既存適応症：慢性骨髄性白血病、消化管間質腫瘍 (KIT 陽性)、フィラデルフィア染色体陽性急性リンパ性白血病…"
---

# Imatinib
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

## イマチニブ：慢性骨髄性白血病から心臓線維肉腫へ
{: .text-alpha }

## 一言要約

イマチニブは BCR-ABL、KIT、PDGFR を阻害するチロシンキナーゼ阻害薬で、元々は慢性骨髄性白血病や消化管間質腫瘍などの治療に使用されていました。
TxGNN モデルは**心臓線維肉腫 (heart fibrosarcoma)** に有効である可能性を予測していますが、この疾患に直接関わる臨床試験や文献はありません。
関連する線維芽細胞性腫瘍（隆起性皮膚線維肉腫など）では文献が豊富ですが、予測された疾患そのものに対するエビデンスは**モデル予測と間接的な文献のみ**です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 慢性骨髄性白血病、消化管間質腫瘍 (KIT 陽性)、フィラデルフィア染色体陽性急性リンパ性白血病、好酸球増多症候群・慢性好酸球性白血病 (FIP1L1-PDGFRα 陽性) |
| 予測新規適応症 | 心臓線維肉腫 (heart fibrosarcoma) |
| TxGNN 予測スコア | 0.9994 |
| エビデンスレベル | L5（間接的な機序・総説のみ） |
| 日本市販状況 | 販売中（有効な承認 19 件以上） |
| 承認番号数 | 21 件以上 |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Imatinib の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「イマチニブメシル酸塩はプロテインチロシンキナーゼ阻害薬であり、CMLにおけるフィラデルフィア染色体異常によって生じる恒常的に活性化した異常チロシンキナーゼであるBCR-ABLチロシンキナーゼを阻害する。イマチニブは、BCR-ABL陽性細胞株及びフィラデルフィア染色体陽性慢性骨髄性白血病由来の新鮮白血病細胞において、増殖を抑制し、アポトーシスを誘導する。」英語原文："Imatinib mesylate is a protein-tyrosine kinase inhibitor that inhibits the BCR-ABL tyrosine kinase, the constitutive abnormal tyrosine kinase created by the Philadelphia chromosome abnormality in CML. Imatinib inhibits proliferation and induces apoptosis in BCR-ABL positive cell lines as well as fresh leukemic cells from Philadelphia chromosome positive chronic myeloid leukemia."（[DailyMed: Gleevec (imatinib mesylate) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=211ef2da-2868-4a77-8055-1cb2cd78e24b)、版 2026-07-13、参照日 2026-11-19）。ただし、イマチニブは BCR-ABL、KIT、PDGFR のチロシンキナーゼ阻害薬として広く知られており、慢性骨髄性白血病や KIT 陽性の消化管間質腫瘍で有効性が確立しています。

予測上位には、線維芽細胞性腫瘍が多く含まれます。たとえば隆起性皮膚線維肉腫 (DFSP) は COL1A1-PDGFB 融合により PDGFRB シグナルが活性化する腫瘍で、イマチニブが標準的な薬物療法の一つです。総説やガイドラインもこの点を支持しています。

ただし、原発性心臓線維肉腫への外挿は間接的です。この疾患に特異的なデータは今回の資料に含まれておらず、機序的な妥当性は仮説の段階にとどまります。

## 臨床試験エビデンス

現在、心臓線維肉腫に関連する臨床試験の登録はありません。

参考として、下位の予測疾患（腎線維肉腫、脂肪肉腫）では、次の肉腫・希少がんを対象とした試験が見つかっています。心臓線維肉腫に直接当てはまるものではありません。

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT00154388](https://clinicaltrials.gov/study/NCT00154388) | Phase 2 | 完了 | 185 | イマチニブ感受性キナーゼと関連する、生命を脅かす希少悪性疾患を対象とした探索的バスケット試験 |
| [NCT00031915](https://clinicaltrials.gov/study/NCT00031915) | Phase 2 | 完了 | 不明 | 転移性または切除不能な軟部肉腫・骨肉腫に対するイマチニブの有効性 |
| [NCT00006357](https://clinicaltrials.gov/study/NCT00006357) | Phase 1/2 | 完了 | 91 | 進行軟部肉腫における用量探索と第 2 相試験 |

## 文献エビデンス

心臓線維肉腫そのものを扱った文献は見つかっていません。以下は、機序的に関連する総説と、線維芽細胞性腫瘍に関する文献です。

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [18623899](https://pubmed.ncbi.nlm.nih.gov/18623899/) | 2008 | Review | Prescrire international | イマチニブの適応拡大を概説。ただし新たな適応のエビデンスは十分に強固ではないとの評価 |
| [39904126](https://pubmed.ncbi.nlm.nih.gov/39904126/) | 2025 | Review（ガイドライン） | European Journal of Cancer | 隆起性皮膚線維肉腫の診断・治療に関する欧州の学際的ガイドライン（2024 年更新） |
| [36999599](https://pubmed.ncbi.nlm.nih.gov/36999599/) | 2023 | Review | Journal of Surgical Oncology | 隆起性皮膚線維肉腫は手術が基本で、進行例・切除不能例にイマチニブを使用可能 |
| [18230575](https://pubmed.ncbi.nlm.nih.gov/18230575/) | 2008 | Review | Bulletin du Cancer | イマチニブは c-kit、PDGFR を阻害し、固形腫瘍でも試みられている |
| [15794712](https://pubmed.ncbi.nlm.nih.gov/15794712/) | 2005 | Review | Expert Opinion on Drug Safety | イマチニブの開発と臨床応用の概説 |
| [40558511](https://pubmed.ncbi.nlm.nih.gov/40558511/) | 2025 | 基礎研究 | Cells | 患者由来細胞株を用いて、隆起性皮膚線維肉腫におけるイマチニブ感受性を予測。耐性は 10〜50% で発現 |

<!-- review:begin jp-lt-20261225-imatinib-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Imatinib を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT04877522](https://clinicaltrials.gov/study/NCT04877522) | Asciminib Roll-over Study | Phase 4 | Recruiting | 347 | Novartis Investigative Site | 2022-08-30 – 2030-08-30 |
| [NCT00171977](https://clinicaltrials.gov/study/NCT00171977) | Post-Marketing Clinical Study of Postoperative Adjuvant Therapy With Imatinib Mesylate in Patients With Gastrointestinal Stromal Tumors (GIST) | Phase 4 | Completed | 64 | Novartis Investigative Site | 2004-07 |
| [NCT02735707](https://clinicaltrials.gov/study/NCT02735707) | Randomized, Embedded, Multifactorial Adaptive Platform Trial for Community- Acquired Pneumonia | Phase 3 | Recruiting | 20000 | St Marianna University School of Medicine • Yokohama City University Hospital • St. Marianna University Yokohama City Seibu Hospital ほか 7 施設 | 2016-04-11 – 2029-02 |
| [NCT00471497](https://clinicaltrials.gov/study/NCT00471497) | A Study of Imatinib Versus Nilotinib in Adult Patients With Newly Diagnosed Philadelphia Chromosome Positive (Ph+) Chronic Myelogenous Leukemia in Chr… | Phase 3 | Completed | 846 | Novartis Investigative Site | 2007-07-31 – 2019-08-21 |
| [NCT07585266](https://clinicaltrials.gov/study/NCT07585266) | A Study to Investigate Velzatinib Compared With Imatinib in Adult Participants With Previously Untreated Metastatic and/or Unresectable Gastrointestin… | Phase 3 | Recruiting | 800 | GSK Investigational Site | 2026-07-27 – 2032-09-28 |
| [NCT00785785](https://clinicaltrials.gov/study/NCT00785785) | A Study of Nilotinib Versus Imatinib in GIST Patients | Phase 3 | Completed | 644 | Novartis Investigative Site | 2009-03 – 2014-10 |
| [NCT00481247](https://clinicaltrials.gov/study/NCT00481247) | A Phase III Study of Dasatinib vs Imatinib in Patients With Newly Diagnosed Chronic Phase Chronic Myeloid Leukemia | Phase 3 | Completed | 547 | Local Institution | 2007-09 – 2015-12 |
| [NCT00574873](https://clinicaltrials.gov/study/NCT00574873) | Compare Bosutinib To Imatinib In Subjects With Newly Diagnosed Chronic Phase Philadelphia Chromosome Positive CML | Phase 3 | Completed | 502 | Toyohashi Municipal Hospital • Akita University Hospital • National Hospital Organization Kyushu Cancer Center ほか 13 施設 | 2008-02-05 – 2015-05-27 |
| [NCT04971226](https://clinicaltrials.gov/study/NCT04971226) | A Study of Oral Asciminib Versus Other TKIs in Adult Patients With Newly Diagnosed Ph+ CML-CP | Phase 3 | Active Not Recruiting | 405 | Novartis Investigative Site | 2021-10-06 – 2031-01-18 |
| [NCT03112603](https://clinicaltrials.gov/study/NCT03112603) | A Study of Ruxolitinib vs Best Available Therapy (BAT) in Patients With Steroid-refractory Chronic Graft vs. Host Disease (GvHD) After Bone Marrow Tra… | Phase 3 | Completed | 330 | Novartis Investigative Site | 2017-06-29 – 2022-12-15 |
| [NCT03589326](https://clinicaltrials.gov/study/NCT03589326) | A Study of Ponatinib Versus Imatinib in Adults With Acute Lymphoblastic Leukemia | Phase 3 | Active Not Recruiting | 245 | Chiba Aoba Municipal Hospital • National Cancer Center Hospital East • Fukushima Medical University Hospital ほか 3 施設 | 2018-10-04 – 2030-06-30 |
| [NCT00902174](https://clinicaltrials.gov/study/NCT00902174) | Imatinib (QTI571) in Pulmonary Arterial Hypertension | Phase 3 | Completed | 202 | Novartis Investigative Site | 2009-09 – 2011-05 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 20 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-imatinib-1 -->

## 日本市販情報

件数と状態はクイック概要と下表のとおりです。主な承認は次のとおりです。

<!-- review:begin jp-lic-20261201s-imatinib-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「イマチニブは日本で販売されており、現在有効な承認が20件あります。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-imatinib-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620002511 | グリベック錠１００ｍｇ | 有効 |
| 670002511 | グリベック錠１００ｍｇ（選） | 有効 |
| 622496003 | イマチニブ錠１００ｍｇ「ＮＩＧ」 | 有効 |
| 622357701 | イマチニブ錠２００ｍｇ「ニプロ」 | 有効 |
| 622340301 | イマチニブ錠２００ｍｇ「明治」 | 薬価削除（2026-03-31） |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 分子標的薬（チロシンキナーゼ阻害薬） |
| 骨髄抑制リスク | 添付文書の警告および注意事項を参照してください（併存疾患として好中球減少、血小板減少、貧血が禁忌関連疾患に挙がっています） |
| 催吐性分類 | 添付文書の警告および注意事項を参照してください |
| モニタリング項目 | CBC、肝機能、腎機能、体液貯留・心機能（知識グラフ上の禁忌関連疾患に基づく） |
| 取り扱い防護 | 添付文書の警告および注意事項を参照してください |

<!-- review:begin jp-lf-20261225-imatinib-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Imatinib のデータには医薬品コードが 21 件あり、うち有効が 19 件、薬価基準から削除済みが 2 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠 | 2 |
| 規格・剤形 | 錠１００ｍｇ「ＮＩＧ」 | 1 |
| 規格・剤形 | 錠１００ｍｇ「ケミファ」 | 1 |
| 規格・剤形 | 錠１００ｍｇ「タカタ」 | 1 |
| 規格・剤形 | 錠１００ｍｇ「ニプロ」 | 1 |
| 規格・剤形 | 錠１００ｍｇ「ＪＧ」 | 1 |
| 規格・剤形 | 錠２００ｍｇ「ニプロ」 | 1 |
| 規格・剤形 | 錠２００ｍｇ「ヤクルト」 | 1 |
| 規格・剤形 | ほか 10 種類 | 10 |
| 単剤／配合剤 | 単剤 | 19 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 19 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-imatinib-1 -->

## 安全性に関する考慮事項

- **禁忌関連疾患（知識グラフ上の情報であり、添付文書の記載ではありません）**：肝不全・肝疾患、腎疾患、うっ血性心不全・心不全・冠動脈疾患・心臓弁膜症・先天性心疾患、心膜液貯留、肺水腫、脳浮腫、好中球減少症・無顆粒球症・血小板減少症・貧血、高血圧、糖尿病・糖尿病性ケトアシドーシス、高ビリルビン血症（ジルベール症候群を含む）、活動性消化性潰瘍、低リン血症など。
  - 予測疾患が心臓の腫瘍であるため、心疾患・心膜液貯留との関連は特に慎重な確認が必要です。
- **薬物相互作用**（100 件中、主なもの）：
  - 重大 (Major)：エリグルスタット、ナロキセゴル
  - 中等度 (Moderate)：ヒドロコルチゾン、デキサメタゾン、ベタメタゾン、トリアムシノロン、ブデソニド、クラリスロマイシン、シメチジン、アプレピタント、モルヒネ、ピオグリタゾン、グリメピリド、サキサグリプチン、ランソプラゾール、デクスランソプラゾール、ナルトレキソン、ナルデメジン、メトレレプチン
- 関連文献には、イマチニブによる薬剤性過敏症症候群 (DRESS) の症例報告もあります。

添付文書の警告・禁忌については、今回のデータでは確認できていません。詳細は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
心臓線維肉腫に対する直接の臨床試験・文献がなく、エビデンスは間接的な機序（DFSP などでの PDGFR 阻害）とモデル予測にとどまります。加えて、添付文書の警告・禁忌も確認できていません。

<!-- review:begin jp-lic-20261201s-imatinib-2 -->

> **確認による訂正（2026-12-01）**：元の記載は「加えて、日本では販売されており（有効な承認20件）、添付文書の警告・禁忌も確認できていません。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-imatinib-2 -->

**進める場合に必要なもの：**
- PMDA の添付文書から、警告・禁忌・使用上の注意を取得して安全性を評価する（現状の最重要ブロッカー）
- DrugBank などから詳細な作用機序データ (MOA) を補完する
- 心臓線維肉腫の症例報告や、PDGFR/KIT の発現・融合遺伝子に関する分子データを調べる
- 近縁の予測疾患（隆起性皮膚線維肉腫を含む線維芽細胞性腫瘍、エビデンスレベル L4）を優先的な研究課題として検討する
- 心疾患・心膜液貯留を持つ患者への使用リスクを評価する
- 日本での承認状況の再確認（現在の件数と状態はクイック概要と日本市販情報の表を参照）

<!-- review:begin jp-lic-20261201s-imatinib-3 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本での承認状況の再確認（現在、有効な承認が20件あります）」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-imatinib-3 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Gleevec (imatinib mesylate) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=211ef2da-2868-4a77-8055-1cb2cd78e24b) |
| 2026-12-01 | 「イマチニブは日本で販売されており、現在有効な承認が20件あります。」→件数と状態はクイック概要と下表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 「加えて、日本では販売されており（有効な承認20件）、添付文書の警告・禁忌も確…」→加えて、添付文書の警告・禁忌も確認できていません。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 「- 日本での承認状況の再確認（現在、有効な承認が20件あります）」→- 日本での承認状況の再確認（現在の件数と状態はクイック概要と日本市販情報の表を参照） | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 19 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 12 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：グリベック

**販売名（規格別）**：イマチニブメシル酸塩100mg錠、イマチニブ錠100mg、イマチニブ錠200mg、グリベック錠100mg
<!-- brand-names:end -->

