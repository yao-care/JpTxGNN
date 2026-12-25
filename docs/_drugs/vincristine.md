---
layout: default
title: Vincristine
parent: モデル予測のみ
nav_order: 338
evidence_level: L5
indication_count: 2
monitor_inn: "Vincristine"
predicted_indications: ["vertebral anomalies and variable endocrine and T-cell dysfunction", "retroperitoneal neoplasm"]
last_modified_at: 2026-12-01
description: "Vincristine：予測新適応症は椎骨異常を伴う内分泌・T細胞機能異常症候群（エビデンスレベル L5）。既存適応症：白血病、悪性リンパ腫、小児腫瘍、多発性骨髄腫などの悪性腫瘍。"
---

# Vincristine
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **2** 件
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

## ビンクリスチン：急性リンパ性白血病などの既知用途から 椎骨異常を伴う内分泌・T細胞機能異常症候群へ
{: .text-alpha }

## 一言要約

ビンクリスチンはビンカアルカロイド系の抗腫瘍薬です。ナレッジグラフ上では急性リンパ性白血病、ホジキンリンパ腫、非ホジキンリンパ腫などとの関係が記録されています。
TxGNN モデルは **椎骨異常を伴う内分泌・T細胞機能異常症候群 (vertebral anomalies and variable endocrine and T-cell dysfunction)** に有効な可能性を予測していますが、この疾患を直接扱った臨床試験・文献は **0 件** で、現時点ではモデル予測のみです。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 白血病（急性白血病、慢性白血病の急性転化時を含む）／悪性リンパ腫（細網肉腫、リンパ肉腫、ホジキン病）／小児腫瘍（神経芽腫、ウィルムス腫瘍、横紋筋肉腫、睾丸胎児性癌、血管肉腫等）／多発性骨髄腫、悪性星細胞腫・乏突起膠腫成分を有する神経膠腫に対する他の抗悪性腫瘍剤との併用療法／褐色細胞腫 |
| 予測新規適応症 | 椎骨異常を伴う内分泌・T細胞機能異常症候群 |
| TxGNN 予測スコア | 0.9924 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 1 件／全 1 件） |
| 承認番号数 | 1 件（有効 1 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-vincristine-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載はありません。ナレッジグラフ上では、急性リンパ性白血病、ホジキンリンパ腫、非ホジキンリンパ腫、マントル細胞リンパ腫、ランゲルハンス細胞組織球症などとの関係が記録されています（承認適応症ではありません）」でした。訂正：添付文書（オンコビン注射用1mg）の効能又は効果は「白血病（急性白血病、慢性白血病の急性転化時を含む）／悪性リンパ腫（細網肉腫、リンパ肉腫、ホジキン病）／小児腫瘍（神経芽腫、ウィルムス腫瘍、横紋筋肉腫、睾丸胎児性癌、血管肉腫等）／多発性骨髄腫、悪性星細胞腫・乏突起膠腫成分を有する神経膠腫に対する他の抗悪性腫瘍剤との併用療法／褐色細胞腫」です。元の記載「日本の承認情報に適応症の記載はありません。ナレッジグラフ上では、急性リンパ性白血病、ホジキンリンパ腫、非ホジキンリンパ腫、マントル細胞リンパ腫、ランゲルハンス細胞組織球症などとの関係が記録されています（承認適応症ではありません）」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：オンコビン注射用1mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00047968、2023年4月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00047968)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-vincristine-1 -->

## この予測が妥当である理由

ビンクリスチンは、チューブリンに結合して微小管の重合を阻害し、分裂中の細胞を有糸分裂期で停止させるビンカアルカロイドです。米国 FDA が承認した Vincristine の添付文書（Prescribing Information）の「Clinical Pharmacology」の項によると（非公式訳）、「ビンクリスチン硫酸塩の作用機序は現在も研究中である。ビンクリスチン硫酸塩の作用機序は、有糸分裂紡錘体における微小管形成の阻害に関連しており、その結果、分裂細胞が中期で停止するとされている。」英語原文："The mechanisms of action of vincristine sulfate remain under investigation. The mechanism of action of vincristine sulfate has been related to the inhibition of microtubule formation in mitotic spindle, resulting in an arrest of dividing cells at the metaphase stage."（[DailyMed: vincristine sulfate prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b22e4c8e-dbe1-4d4b-a026-e1812974071c)、版 2026-02-17、参照日 2026-11-19）。

ナレッジグラフ上の既知用途は、リンパ系腫瘍や組織球症など増殖の速い血液・免疫系の疾患が中心です。一方、予測された疾患は、椎骨の発生異常に内分泌異常と T 細胞機能不全が加わる稀な発生・免疫症候群です。

この疾患とビンクリスチンの抗有糸分裂作用を結ぶ、妥当な機序的関連は見いだせませんでした。高いスコアはモデルによる推定にとどまり、現時点で裏付けはありません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

<!-- review:begin jp-lt-20261225-vincristine-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Vincristine を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT03817853](https://clinicaltrials.gov/study/NCT03817853) | An Open-Label, Single Arm Study of Obinutuzumab Short Duration Infusion in Patients With Previously Untreated Advanced Follicular Lymphoma | Phase 4 | Completed | 114 | Chiba Cancer Center • Hokkaido University Hospital • Kobe City Medical Center General Hospital ほか 3 施設 | 2019-02-26 – 2023-01-25 |
| [NCT01287741](https://clinicaltrials.gov/study/NCT01287741) | A Study of Obinutuzumab in Combination With CHOP Chemotherapy Versus Rituximab With CHOP in Participants With CD20-Positive Diffuse Large B-Cell Lymph… | Phase 3 | Terminated | 1418 | Nagoya Daini Red Cross Hospital; Hematology & Oncology • Chiba University Hospital; Hematology • Kyushu University Hospital; Hematology, Oncology & Cardiovascular medicine ほか 18 施設 | 2011-07-26 – 2018-01-31 |
| [NCT01332968](https://clinicaltrials.gov/study/NCT01332968) | A Study of Obinutuzumab (RO5072759) Plus Chemotherapy in Comparison With Rituximab Plus Chemotherapy Followed by Obinutuzumab or Rituximab Maintenance… | Phase 3 | Completed | 1401 | Aichi Cancer Center Hospital; Hematology and Cell Therapy • Japanese Red Cross Aichi Medical Center Nagoya Daini Hospital; Hematology & Oncology • Nagoya City University Hospital; Hematology and Oncology ほか 21 施設 | 2011-07-06 – 2021-07-30 |
| [NCT06191744](https://clinicaltrials.gov/study/NCT06191744) | Study of Subcutaneous Epcoritamab in Combination With Intravenous Rituximab and Oral Lenalidomide (R2) to Assess Adverse Events and Change in Disease… | Phase 3 | Active Not Recruiting | 1095 | Fujita Health University Hospital /ID# 264679 • Matsuyama Red Cross Hospital /ID# 266426 • University of Fukui Hospital /ID# 265680 ほか 18 施設 | 2024-02-05 – 2037-11 |
| [NCT06717347](https://clinicaltrials.gov/study/NCT06717347) | A Study to Evaluate Zilovertamab Vedotin (MK-2140) Combination With Rituximab Plus Cyclophosphamide, Doxorubicin, and Prednisone (R-CHP) Versus Rituxi… | Phase 3 | Recruiting | 1046 | Nagoya University Hospital ( Site 3309) • National Cancer Center Hospital East ( Site 3303) • National Hospital Organization Shikoku Cancer Center ( Site 3321) ほか 17 施設 | 2025-01-27 – 2032-03-29 |
| [NCT03274492](https://clinicaltrials.gov/study/NCT03274492) | A Study Comparing the Efficacy and Safety of Polatuzumab Vedotin With Rituximab-Cyclophosphamide, Doxorubicin, and Prednisone (R-CHP) Versus Rituximab… | Phase 3 | Completed | 1000 | Aichi Cancer Center • Chiba Cancer Center • National Cancer Center Hospital East ほか 16 施設 | 2017-11-16 – 2026-04-30 |
| [NCT06091865](https://clinicaltrials.gov/study/NCT06091865) | A Study to Compare How Well Odronextamab Combined With Chemotherapy Works and How Safe it is Against Rituximab Combined With Chemotherapy, in Adult Pa… | Phase 3 | Recruiting | 904 | University Hospital Kyoto Prefectural Univ of Medicine | 2023-12-13 – 2029-09-12 |
| [NCT05578976](https://clinicaltrials.gov/study/NCT05578976) | A Study to Evaluate Change in Disease Activity of Subcutaneous (SC) Epcoritamab Combined With Intravenous and Oral Rituximab, Cyclophosphamide, Doxoru… | Phase 3 | Active Not Recruiting | 900 | NHO Nagoya Medical Center /ID# 230677 • Aichi Cancer Center Hospital /ID# 226090 • National Cancer Center Hospital East /ID# 250151 ほか 17 施設 | 2023-02-08 – 2029-12 |
| [NCT04824092](https://clinicaltrials.gov/study/NCT04824092) | Tafasitamab + Lenalidomide + R-CHOP Versus R-CHOP in Newly Diagnosed High-intermediate and High Risk DLBCL Patients | Phase 3 | Active Not Recruiting | 899 | MorphoSys Research Site | 2021-05-11 – 2027-11-01 |
| [NCT06356129](https://clinicaltrials.gov/study/NCT06356129) | Study to Compare the Effectiveness and Safety of Golcadomide Plus R-CHOP vs Placebo Plus R-CHOP in Participants With Previously Untreated High-risk La… | Phase 3 | Active Not Recruiting | 850 | Local Institution - 0371 • Local Institution - 0168 • Local Institution - 0475 ほか 26 施設 | 2024-06-19 – 2029-06-26 |
| [NCT01855750](https://clinicaltrials.gov/study/NCT01855750) | A Study of the Bruton's Tyrosine Kinase Inhibitor, PCI-32765 (Ibrutinib), in Combination With Rituximab, Cyclophosphamide, Doxorubicin, Vincristine, a… | Phase 3 | Completed | 838 | Fukuoka • Hiroshima • Isehara ほか 14 施設 | 2013-09-03 – 2019-04-05 |
| [NCT06091254](https://clinicaltrials.gov/study/NCT06091254) | A Trial to Learn if Odronextamab is Safe and Well-Tolerated and How Well it Works Compared to Rituximab Combined With Different Types of Chemotherapy… | Phase 3 | Recruiting | 822 | University Hospital Kyoto Prefectural University of Medicine | 2023-12-12 – 2029-11-30 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 33 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-vincristine-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 640454006 | オンコビン注射用１ｍｇ | 有効 |

<!-- licenses:end -->

承認適応症（添付文書の効能又は効果）はクイック概要に記載しています。

<!-- review:begin jp-lic-20261201n-vincristine-3 -->

> **確認による訂正（2026-12-01）**：元の記載は「この承認の適応症テキストは、今回まとめたデータには含まれていません。」でした。訂正：本薬の添付文書には効能又は効果があり、クイック概要の既存適応症に記載しました（jp-lic-20261201n-vincristine-1）。「この承認の適応症テキストは、今回まとめたデータには含まれていません。」は本サイトのデータに適応症の欄がないことを前提にした記述でした（2026-12-01 確認）。出典：[添付文書（効能又は効果）：オンコビン注射用1mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00047968、2023年4月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00047968)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-vincristine-3 -->

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 従来型細胞毒性薬（ビンカアルカロイド系、微小管阻害薬） |
| 骨髄抑制リスク | 低〜中（一般に神経毒性が主で、骨髄抑制は比較的軽度とされます。詳細は添付文書を参照してください） |
| 催吐性分類 | 低 |
| モニタリング項目 | CBC（白血球分画を含む）、肝機能、神経学的所見（末梢神経障害） |
| 取り扱い防護 | 細胞毒性薬取り扱い規程に従った防護が必要 |

<!-- review:begin jp-lf-20261225-vincristine-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Vincristine のデータには医薬品コードが 1 件あり、うち有効が 1 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 注射用１ｍｇ | 1 |
| 単剤／配合剤 | 単剤 | 1 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 1 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-vincristine-1 -->

## 安全性に関する考慮事項

- **禁忌（ナレッジグラフ上の関係。添付文書の記載ではありません）**：肝不全、胆汁うっ滞、高ビリルビン血症（ジルベール症候群を含む）、末梢神経障害（シャルコー・マリー・トゥース病、運動性末梢神経障害、神経炎を含む）、神経筋疾患、白血球減少症、急性尿酸腎症、真菌感染症・皮膚糸状菌症を含む感染症が挙げられています。
- **薬物相互作用**（全 100 件中、確認できた主なもの）：
  - 重大（Major）：クラリスロマイシン
  - 中等度（Moderate）：アプレピタント、デキサメタゾン、メトロニダゾール、エリグルスタット、ナルトレキソン、ミコナゾール、ロラピタント、ロスバスタチン、シンバスタチン、チニダゾール、トログリタゾンなど
  - 軽度（Minor）：レボフロキサシン

警告・禁忌の正式な内容は添付文書を参照してください。

## 参考：次点の予測候補（後腹膜腫瘍）

次点の予測候補は **後腹膜腫瘍 (retroperitoneal neoplasm)**（スコア 0.9923）です。20 編の文献があり、エビデンスレベルは L4、評価は「Research Question」です。内容は症例報告や小規模症例集が中心で、多くは多剤併用療法での使用です。ビンクリスチン単独の寄与は切り分けられません。

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [9058098](https://pubmed.ncbi.nlm.nih.gov/9058098/) | 1997 | Case series | Intern Med | 後腹膜と肝に病変のある悪性傍神経節腫に、シクロホスファミド・ビンクリスチン・ダカルバジン併用を実施 |
| [15739629](https://pubmed.ncbi.nlm.nih.gov/15739629/) | 2004 | Case series | Pediatr Hematol Oncol | 小児の悪性後腹膜傍神経節腫。化学療法による腫瘍縮小後の切除の可能性を報告 |
| [4027886](https://pubmed.ncbi.nlm.nih.gov/4027886/) | 1985 | 未分類 | Cancer | 後腹膜に広がる切除不能の乳児線維肉腫 2 例で、ドキソルビシン・ビンクリスチン・シクロホスファミドにより完全奏効 |
| [30054848](https://pubmed.ncbi.nlm.nih.gov/30054848/) | 2018 | Review | World J Pediatr | 小児カポジ型血管内皮腫の治療選択肢を整理 |

## 結論と次のステップ

**決定：Hold**

**理由：**
第一候補の疾患を直接扱った臨床試験・文献がなく、機序的な関連も見いだせないため、エビデンスはモデル予測のみ（L5）です。高いスコアだけでは、開発や臨床応用に進む根拠として不十分です。

**進める場合に必要なもの：**
- 予測疾患に関する前臨床研究または症例報告の探索
- 詳細な作用機序データ（MOA）の補充
- 添付文書（警告・禁忌・適応症）の取得と確認
- 次点候補（後腹膜腫瘍）について、ビンクリスチンを含む併用療法での寄与を検証する追加調査

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: vincristine sulfate prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b22e4c8e-dbe1-4d4b-a026-e1812974071c) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載はありません。ナレッジグラフ上で→白血病（急性白血病、慢性白血病の急性転化時を含む）／悪性リンパ腫（細網肉腫、リンパ肉腫、ホ… | 訂正 | [添付文書（効能又は効果）：オンコビン注射用1mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00047968、2023年4月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00047968)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：日本の承認情報に適応症の記載はありません。→白血病、悪性リンパ腫、小児腫瘍、多発性骨髄腫などの悪性腫瘍 | 訂正 | [添付文書（効能又は効果）：オンコビン注射用1mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00047968、2023年4月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00047968)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 正文：「この承認の適応症テキストは、今回まとめたデータには含まれてい」→「承認適応症（添付文書の効能又は効果）はクイック概要に記載して」 | 訂正 | [添付文書（効能又は効果）：オンコビン注射用1mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00047968、2023年4月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00047968)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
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

**商品名**：オンコビン

**販売名（規格別）**：オンコビン注射用1mg
<!-- brand-names:end -->

