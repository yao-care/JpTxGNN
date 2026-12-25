---
layout: default
title: Regorafenib
parent: 高エビデンスレベル
nav_order: 265
evidence_level: L2
indication_count: 8
monitor_inn: "regorafenib"
predicted_indications: ["liposarcoma", "ovarian myxoid liposarcoma", "clear cell renal carcinoma", "unclassified renal cell carcinoma", "renal cell carcinoma associated with Xp11.2 translocations/TFE3 gene fusions", "renal cell carcinoma associated with neuroblastoma", "childhood kidney cell carcinoma", "vulva sarcoma"]
last_modified_at: 2026-11-24
description: "Regorafenib：予測新適応症は脂肪肉腫 (Liposarcoma)（エビデンスレベル L2）。既存適応症：転移性大腸癌、肝細胞癌、消化管間質腫瘍 (GIST) など（日本の承認適応症の記載はなし）"
---

# Regorafenib
{: .fs-9 }

エビデンスレベル: **L2** | 予測適応症: **8** 件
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

## レゴラフェニブ：消化管間質腫瘍・肝細胞癌から脂肪肉腫へ
{: .text-alpha }

## 一言要約

レゴラフェニブは経口のマルチキナーゼ阻害薬で、元々は転移性大腸癌、肝細胞癌、消化管間質腫瘍 (GIST) などの治療に関連づけられていた薬です。
TxGNN モデルは**脂肪肉腫 (Liposarcoma)** に有効である可能性を予測していますが、**脂肪肉腫を対象とした無作為化試験では有効性が支持されませんでした**。
現在、**1 件の臨床試験**と **9 編の文献**がこの予測に関連しています。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 転移性大腸癌、肝細胞癌、消化管間質腫瘍 (GIST) など（日本の承認適応症の記載はなし） |
| 予測新規適応症 | 脂肪肉腫 (Liposarcoma) |
| TxGNN 予測スコア | 0.9976 |
| エビデンスレベル | L2 |
| 日本市販状況 | 販売中（有効な承認 1 件／全 1 件） |
| 承認番号数 | 1 件（有効 1 件） |
| 推奨決定 | Hold |

> データ上の評価は「Proceed with Guardrails」ですが、下記の否定的な RCT 結果を踏まえ、本レポートでは Hold を推奨します（理由は結論を参照）。

## この予測が妥当である理由

現在、詳細な作用機序データは薬物情報に登録されていません。文献情報によると、レゴラフェニブは血管新生関連キナーゼ (VEGFR1-3、TIE2)、間質関連キナーゼ (PDGFR、FGFR)、がん遺伝子関連キナーゼ (KIT、RET、RAF) を阻害するマルチキナーゼ阻害薬です。

既存の適応症である GIST や大腸癌、肝細胞癌では、この血管新生とがん化シグナルの阻害が有効性の基盤とされています。軟部肉腫でも血管新生が重要な役割を果たすため、脂肪肉腫を含む軟部肉腫への適用は機序的に考えられます。

ただし、臨床データでは様相が異なります。REGOSARC 試験では非脂肪細胞性肉腫（平滑筋肉腫、滑膜肉腫など）で有効性が示された一方、脂肪肉腫では示されませんでした。つまり、TxGNN の予測スコアは高いものの、脂肪肉腫に限ると実際の臨床結果とは合致していません。

## 臨床試験エビデンス

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT02048371](https://clinicaltrials.gov/study/NCT02048371) | Phase 2 | 完了 | 131 | SARC024：脂肪肉腫などの特定の肉腫サブタイプに対する経口レゴラフェニブのブランケットプロトコル試験 |

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [32701199](https://pubmed.ncbi.nlm.nih.gov/32701199/) | 2020 | RCT | The Oncologist | SARC024 の脂肪肉腫コホート。二重盲検プラセボ対照 Phase 2 で、既報を確認し、本集団でのレゴラフェニブの日常的使用は支持されないと結論 |
| [27751846](https://pubmed.ncbi.nlm.nih.gov/27751846/) | 2016 | RCT | The Lancet Oncology | REGOSARC：アントラサイクリン既治療の進行軟部肉腫に対するレゴラフェニブの無作為化二重盲検 Phase 2 試験 |
| [29902612](https://pubmed.ncbi.nlm.nih.gov/29902612/) | 2018 | RCT | European Journal of Cancer | REGOSARC の更新解析。非脂肪細胞性肉腫では有効だが、脂肪肉腫では有効性が示されなかった |
| [28295221](https://pubmed.ncbi.nlm.nih.gov/28295221/) | 2017 | RCT | Cancer | REGOSARC の Q-TWiST 解析。ドキソルビシン既治療の非脂肪細胞性肉腫における臨床的有用性を評価 |
| [25884155](https://pubmed.ncbi.nlm.nih.gov/25884155/) | 2015 | RCT | BMC Cancer | REGOSARC 試験のプロトコル。進行軟部肉腫での有効性と安全性を検証する多国間無作為化 Phase 2 試験 |
| [29931504](https://pubmed.ncbi.nlm.nih.gov/29931504/) | 2018 | Review | Targeted Oncology | 肉腫におけるレゴラフェニブの役割拡大についてのレビュー |
| [40975452](https://pubmed.ncbi.nlm.nih.gov/40975452/) | 2025 | Review | Critical Reviews in Oncology/Hematology | 進行軟部肉腫の一次治療後の維持療法に関するレビュー |
| [33290314](https://pubmed.ncbi.nlm.nih.gov/33290314/) | 2021 | Cohort | Anti-Cancer Drugs | 分化型/脱分化型脂肪肉腫に対するアンロチニブの後ろ向き研究（関連 TKI の参考情報） |

<!-- review:begin jp-lt-20261225-regorafenib-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Regorafenib を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT05328908](https://clinicaltrials.gov/study/NCT05328908) | A Study of Nivolumab-relatlimab Fixed-dose Combination Versus Regorafenib or TAS-102 in Participants With Later-lines of Metastatic Colorectal Cancer | Phase 3 | Terminated | 769 | Local Institution - 0110 • Local Institution - 0107 • Local Institution - 0103 ほか 11 施設 | 2022-04-28 – 2025-07-14 |
| [NCT01103323](https://clinicaltrials.gov/study/NCT01103323) | Patients With Metastatic Colorectal Cancer Treated With Regorafenib or Placebo After Failure of Standard Therapy | Phase 3 | Completed | 760 | Nagoya • Chiba • Kashiwa ほか 17 施設 | 2010-04 – 2014-01 |
| [NCT01774344](https://clinicaltrials.gov/study/NCT01774344) | Study of Regorafenib After Sorafenib in Patients With Hepatocellular Carcinoma | Phase 3 | Completed | 573 | Chiba • Kashiwa-shi • Fukuoka ほか 9 施設 | 2013-05-14 – 2019-07-05 |
| [NCT04776148](https://clinicaltrials.gov/study/NCT04776148) | Study of Lenvatinib (MK-7902/E7080) in Combination With Pembrolizumab (MK-3475) Versus Standard of Care in Participants With Metastatic Colorectal Can… | Phase 3 | Completed | 563 | Aichi Cancer Center Hospital ( Site 1701) • National Cancer Center Hospital East ( Site 1700) • Kobe City Medical Center General Hospital ( Site 1707) ほか 8 施設 | 2021-03-29 – 2024-09-27 |
| [NCT04879368](https://clinicaltrials.gov/study/NCT04879368) | RegoNivo vs Standard of Care Chemotherapy in AGOC | Phase 3 | Completed | 462 | National Cancer Centre Hospital East • Hokkaido University Hospital • Kyushu Cancer Center ほか 3 施設 | 2021-05-05 – 2025-04-30 |
| [NCT05064059](https://clinicaltrials.gov/study/NCT05064059) | A Study of Coformulated Favezelimab/Pembrolizumab (MK-4280A) Versus Standard of Care in Subjects With Previously Treated Metastatic PD-L1 Positive Col… | Phase 3 | Completed | 441 | National Cancer Center Hospital East ( Site 0600) • Kagawa University Hospital ( Site 0608) • Kindai University Hospital ( Site 0607) ほか 5 施設 | 2021-11-10 – 2025-02-21 |
| [NCT02773524](https://clinicaltrials.gov/study/NCT02773524) | A Study of Regorafenib in Refractory Advanced Gastro-Oesophageal Cancer | Phase 3 | Unknown | 250 | National Cancer Centre Hospital East • Hokkaido University Hospital | 2016-11 – 2022-12 |
| [NCT01271712](https://clinicaltrials.gov/study/NCT01271712) | Study of Regorafenib as a 3rd-line or Beyond Treatment for Gastrointestinal Stromal Tumors (GIST) | Phase 3 | Completed | 199 | Nagoya • Kashiwa • Sapporo ほか 3 施設 | 2011-01-04 – 2019-04-15 |
| [NCT05198934](https://clinicaltrials.gov/study/NCT05198934) | Sotorasib and Panitumumab Versus Investigator's Choice for Participants With Kirsten Rat Sarcoma (KRAS) p.G12C Mutation | Phase 3 | Completed | 160 | Aichi Medical University Hospital • Chiba Cancer Center • National Cancer Center Hospital East ほか 12 施設 | 2022-04-19 – 2026-04-14 |
| [NCT01939223](https://clinicaltrials.gov/study/NCT01939223) | Colorectal Cancer Treated With Adjuvant Regorafenib Versus Placebo After Curative Treatment of Liver Metastases in a Randomized, Double-blind, Placebo… | Phase 3 | Terminated | 25 | Kashiwa • Sapporo • Akashi ほか 14 施設 | 2013-12-02 – 2016-08-29 |
| [NCT04704154](https://clinicaltrials.gov/study/NCT04704154) | A Trial to Learn Whether Regorafenib in Combination With Nivolumab Can Improve Tumor Responses and How Safe it is for Participants With Solid Tumors | Phase 2 | Completed | 175 | Aichi Cancer Center Hospital • Kobe University Hospital • Saitama Cancer Center ほか 2 施設 | 2021-02-03 – 2024-03-29 |
| [NCT04696055](https://clinicaltrials.gov/study/NCT04696055) | Regorafenib Plus Pembrolizumab in Patients With Advanced or Spreading Liver Cancer Who Have Been Previously Treated With PD-1/PD-L1 Immune Checkpoint… | Phase 2 | Completed | 95 | Chiba University Hospital • National Cancer Center Hospital East • Japanese Red Cross Society Musashino Red Cross Hospital | 2021-02-03 – 2024-04-23 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 19 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-regorafenib-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622225801 | スチバーガ錠４０ｍｇ | 有効 |

<!-- licenses:end -->

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 分子標的薬（マルチキナーゼ阻害薬） |
| 骨髄抑制リスク | 添付文書の警告および注意事項を参照してください |
| 催吐性分類 | 添付文書の警告および注意事項を参照してください |
| モニタリング項目 | 肝機能（肝毒性の報告あり）、血圧、尿蛋白、皮膚症状（手足症候群）、CBC |
| 取り扱い防護 | 添付文書の警告および注意事項を参照してください |

<!-- review:begin jp-lf-20261225-regorafenib-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Regorafenib のデータには医薬品コードが 1 件あり、うち有効が 1 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠４０ｍｇ | 1 |
| 単剤／配合剤 | 単剤 | 1 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 1 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-regorafenib-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：100 件の相互作用情報があります。主な重要度「Major」のものは次のとおりです。
  - アセチルサリチル酸（アスピリン）
  - デフェラシロクス
  - イブリツモマブ チウキセタン
  - トシツモマブ（I-131 標識を含む）
  - アブシキシマブ
  - アルテプラーゼ
  - アンチトロンビン III
  - アピキサバン
  
  抗血栓薬・抗凝固薬との併用では出血リスクに注意が必要です。「Moderate」にはデキサメタゾン、クラリスロマイシン、ロスバスタチン、コビシスタットなどが含まれます。
- **文献で報告されている class 効果の毒性**：手足皮膚反応、肝毒性、蛋白尿などが抗血管新生 TKI で報告されています。

警告・禁忌の詳細については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 脂肪肉腫を対象とした SARC024 および REGOSARC のプラセボ対照 Phase 2 試験で有効性が示されず、著者らも日常的使用を支持しないと結論づけています。

<!-- review:begin jp-lic-20261106-regorafenib-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「脂肪肉腫を対象とした SARC024 および REGOSARC のプラセボ対照 Phase 2 試験で有効性が示されず、著者らも日常的使用を支持しないと結論づけています。／日本では販売中の承認がなく、警告・禁忌データも不足しているため、現時点での再利用推進は困難です。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-regorafenib-1 -->

**進める場合に必要なもの：**
- 脂肪肉腫の特定サブタイプ（例：脱分化型）や併用療法に絞った新たな仮説と、その検証データ
- PMDA 添付文書の警告・禁忌情報の取得
- 詳細な作用機序データ（MOA）の補充
- 日本での承認・供給状況の確認
- 参考：REGOSARC で有効性が示された非脂肪細胞性軟部肉腫（平滑筋肉腫、滑膜肉腫など）への検討の方が、エビデンス上は有望です。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本では販売中の承認がなく、警告・禁忌データも不足しているため、現時点での再利用推進は困難です」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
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

**商品名**：スチバーガ

**販売名（規格別）**：スチバーガ錠40mg
<!-- brand-names:end -->

