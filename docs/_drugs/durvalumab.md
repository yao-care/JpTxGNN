---
layout: default
title: Durvalumab
parent: モデル予測のみ
nav_order: 124
evidence_level: L5
indication_count: 6
monitor_inn: "durvalumab"
predicted_indications: ["uterine ligament adenocarcinoma", "endocervical carcinoma", "adenoid cystic carcinoma of the cervix uteri", "uterine ligament serous adenocarcinoma", "signet ring cell variant cervical mucinous adenocarcinoma", "intestinal variant cervical mucinous adenocarcinoma"]
last_modified_at: 2026-12-01
description: "Durvalumab：予測新適応症は子宮靭帯腺癌 (uterine ligament adenocarcinoma)（エビデンスレベル L5）。薬価基準の品目：2 件（現在収載 2 件）"
---

# Durvalumab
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

## デュルバルマブ：PD-L1 阻害抗体 → 子宮靭帯腺癌 (uterine ligament adenocarcinoma)
{: .text-alpha }

## 一言要約

デュルバルマブは PD-L1 を阻害する抗体医薬で、日本では「イミフィンジ」として市販されています。
TxGNN モデルは**子宮靭帯腺癌 (uterine ligament adenocarcinoma)** に有効である可能性を予測していますが、この疾患を直接検討した臨床試験・文献は、今回まとめたデータには **0 件**です。現時点ではモデル予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 非小細胞肺癌（切除不能な局所進行例の根治的化学放射線療法後の維持療法、切除不能な進行・再発、術前・術後補助療法）、進展型小細胞肺癌、限局型小細胞肺癌の維持療法、切除不能な肝細胞癌、治癒切除不能な胆道癌、進行・再発の子宮体癌、膀胱癌の術前・術後補助療法、高リスク筋層非浸潤性膀胱癌、胃癌の術前・術後補助療法 |
| 予測新規適応症 | 子宮靭帯腺癌 (uterine ligament adenocarcinoma) |
| TxGNN 予測スコア | 0.9992 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 2 件／全 2 件） |
| 承認番号数 | 2 件（有効 2 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-durvalumab-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（イミフィンジ点滴静注120mg）の効能又は効果は「非小細胞肺癌（切除不能な局所進行例の根治的化学放射線療法後の維持療法、切除不能な進行・再発、術前・術後補助療法）、進展型小細胞肺癌、限局型小細胞肺癌の維持療法、切除不能な肝細胞癌、治癒切除不能な胆道癌、進行・再発の子宮体癌、膀胱癌の術前・術後補助療法、高リスク筋層非浸潤性膀胱癌、胃癌の術前・術後補助療法」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：イミフィンジ点滴静注120mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00067624、2026年9月 改訂（第15版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00067624)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-durvalumab-1 -->

## この予測が妥当である理由

デュルバルマブは PD-L1 を遮断し、抑制されていた T 細胞の抗腫瘍活性を回復させる抗体です。米国 FDA が承認した Durvalumab の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「プログラム細胞死リガンド1（PD-L1）の発現は炎症シグナル（例：IFN-gamma）により誘導されることがあり、PD-L1は腫瘍微小環境において腫瘍細胞及び腫瘍関連免疫細胞の両方に発現しうる。PD-L1はPD-1及びCD80（B7.1）との相互作用を介してT細胞の機能及び活性化を阻害する。[…] デュルバルマブは、PD-L1に結合し、PD-L1とPD-1及びCD80（B7.1）との相互作用を阻害するヒト免疫グロブリンG1カッパ（IgG1κ）モノクローナル抗体である。」英語原文："Expression of programmed cell death ligand-1 (PD-L1) can be induced by inflammatory signals (e.g., IFN-gamma) and can be expressed on both tumor cells and tumor-associated immune cells in the tumor microenvironment. PD-L1 blocks T-cell function and activation through interaction with PD-1 and CD80 (B7.1). […] Durvalumab is a human immunoglobulin G1 kappa (IgG1κ) monoclonal antibody that binds to PD-L1 and blocks the interaction of PD-L1 with PD-1 and CD80 (B7.1)."（[DailyMed: Imfinzi (durvalumab) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8baba4ea-2855-42fa-9bd9-5a7548d4cec3)、版 2026-08-31、参照日 2026-11-19）。ただし、PD-L1 阻害は腫瘍免疫を介した広範な固形がんに共通する考え方です。

子宮靭帯腺癌は稀な婦人科腺癌で、デュルバルマブとの関連は TxGNN の予測のみに基づきます。この疾患に特化した PD-L1 発現の根拠や臨床データは、今回まとめたデータには含まれていません。そのため、機序的な適用可能性は仮説の段階です。

<!-- review:begin jp-lt-20261225-durvalumab-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Durvalumab を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT04078152](https://clinicaltrials.gov/study/NCT04078152) | Durvalumab Long-Term Safety and Efficacy Study | Phase 4 | Completed | 163 | Research Site | 2019-09-05 – 2024-10-31 |
| [NCT06112379](https://clinicaltrials.gov/study/NCT06112379) | A Phase III Randomised Study to Evaluate Dato-DXd and Durvalumab for Neoadjuvant/Adjuvant Treatment of Triple-Negative or Hormone Receptor-low/HER2-ne… | Phase 3 | Active Not Recruiting | 1902 | Research Site | 2023-11-14 – 2032-09-23 |
| [NCT03737643](https://clinicaltrials.gov/study/NCT03737643) | Durvalumab Treatment in Combination With Chemotherapy and Bevacizumab, Followed by Maintenance Durvalumab, Bevacizumab and Olaparib Treatment in Advan… | Phase 3 | Active Not Recruiting | 1407 | Research Site | 2019-01-04 – 2026-12-23 |
| [NCT05687266](https://clinicaltrials.gov/study/NCT05687266) | Phase III, Open-label, First-line Study of Dato-DXd in Combination With Durvalumab and Carboplatin for Advanced NSCLC Without Actionable Genomic Alter… | Phase 3 | Active Not Recruiting | 1350 | Research Site | 2022-12-29 – 2027-11-01 |
| [NCT03298451](https://clinicaltrials.gov/study/NCT03298451) | Study of Durvalumab and Tremelimumab as First-line Treatment in Patients With Advanced Hepatocellular Carcinoma | Phase 3 | Active Not Recruiting | 1324 | Research Site | 2017-10-11 – 2027-12-31 |
| [NCT03682068](https://clinicaltrials.gov/study/NCT03682068) | Study of Durvalumab Given With Chemotherapy, Durvalumab in Combination With Tremelimumab Given With Chemotherapy, or Chemotherapy in Patients With Unr… | Phase 3 | Active Not Recruiting | 1246 | Research Site | 2018-09-27 – 2027-06-01 |
| [NCT03164616](https://clinicaltrials.gov/study/NCT03164616) | Study of Durvalumab + Tremelimumab With Chemotherapy or Durvalumab With Chemotherapy or Chemotherapy Alone for Patients With Lung Cancer (POSEIDON). | Phase 3 | Active Not Recruiting | 1186 | Research Site | 2017-06-01 – 2027-11-15 |
| [NCT05629585](https://clinicaltrials.gov/study/NCT05629585) | A Study of Dato-DXd With or Without Durvalumab Versus Investigator's Choice of Therapy in Patients With Stage I-III Triple-negative Breast Cancer With… | Phase 3 | Active Not Recruiting | 1174 | Research Site | 2022-11-28 – 2030-02-28 |
| [NCT02516241](https://clinicaltrials.gov/study/NCT02516241) | Study of MEDI4736 (Durvalumab) With or Without Tremelimumab Versus Standard of Care Chemotherapy in Urothelial Cancer | Phase 3 | Active Not Recruiting | 1126 | Research Site | 2015-11-02 – 2026-12-31 |
| [NCT02453282](https://clinicaltrials.gov/study/NCT02453282) | Phase III Open Label First Line Therapy Study of MEDI 4736 (Durvalumab) With or Without Tremelimumab Versus SOC in Non Small-Cell Lung Cancer (NSCLC) | Phase 3 | Active Not Recruiting | 1118 | Research Site | 2015-07-21 – 2026-12-31 |
| [NCT07221253](https://clinicaltrials.gov/study/NCT07221253) | A Study of Rilvegostomig or Durvalumab Plus Chemotherapy for First-Line Treatment of Biliary Tract Cancer (ARTEMIDE-Biliary02) | Phase 3 | Recruiting | 1100 | Research Site | 2025-12-04 – 2029-07-31 |
| [NCT03732677](https://clinicaltrials.gov/study/NCT03732677) | Durvalumab+ Gemcitabine/Cisplatin (Neoadjuvant Treatment) and Durvalumab (Adjuvant Treatment) in Patients With MIBC | Phase 3 | Active Not Recruiting | 1063 | Research Site | 2018-11-16 – 2027-11-08 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 73 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-durvalumab-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622633201 | イミフィンジ点滴静注１２０ｍｇ ２．４ｍＬ | 有効 |
| 622633301 | イミフィンジ点滴静注５００ｍｇ １０ｍＬ | 有効 |

<!-- licenses:end -->

## 細胞毒性

デュルバルマブは免疫チェックポイント阻害薬（免疫療法）に分類され、従来型の細胞毒性薬ではありません。

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 免疫療法（抗 PD-L1 抗体） |
| 骨髄抑制リスク | 添付文書の警告および注意事項を参照してください |
| 催吐性分類 | 添付文書の警告および注意事項を参照してください |
| モニタリング項目 | 添付文書の警告および注意事項を参照してください |
| 取り扱い防護 | 添付文書の警告および注意事項を参照してください |

<!-- review:begin jp-lf-20261225-durvalumab-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Durvalumab のデータには医薬品コードが 2 件あり、うち有効が 2 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 注１２０ｍｇ ２．４ｍＬ | 1 |
| 規格・剤形 | 注５００ｍｇ １０ｍＬ | 1 |
| 単剤／配合剤 | 単剤 | 2 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 2 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-durvalumab-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：今回の検索で 81 件の相互作用が確認されました。主なものは次のとおりです。
  - **重大 (Major)**：アダリムマブ
  - **中等度 (Moderate)**：ヒドロコルチゾン、トリアムシノロン、デキサメタゾン、ベタメタゾン、ブデソニド、プレドニゾロン、プレドニゾン、メチルプレドニゾロン、デフラザコート（いずれも副腎皮質ステロイド）、ロフルミラスト、アレムツズマブ、アナキンラ、破傷風トキソイド
  - **軽度 (Minor)**：各種亜鉛製剤（酢酸亜鉛、グルコン酸亜鉛、硫酸亜鉛、塩化亜鉛）

警告・禁忌の詳細は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 子宮靭帯腺癌を直接検討した臨床試験・文献がなく、根拠は TxGNN の予測のみ（L5）です。
- 添付文書の警告・禁忌情報も未取得で、安全性評価に進めません。

**進める場合に必要なもの：**
- 子宮靭帯腺癌における PD-L1 発現などの前臨床・病理学的データの収集
- この疾患を対象とした症例報告・臨床試験の調査
- PMDA 添付文書の警告・禁忌の取得と解析
- DrugBank からの作用機序データの補完

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Imfinzi (durvalumab) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8baba4ea-2855-42fa-9bd9-5a7548d4cec3) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→非小細胞肺癌（切除不能な局所進行例の根治的化学放射線療法後の維持療法、切除不能な進行・再発… | 訂正 | [添付文書（効能又は効果）：イミフィンジ点滴静注120mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00067624、2026年9月 改訂（第15版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00067624)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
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

**商品名**：イミフィンジ

**販売名（規格別）**：イミフィンジ点滴静注120mg 2.4mL、イミフィンジ点滴静注500mg 10mL
<!-- brand-names:end -->

