---
layout: default
title: Alectinib
parent: モデル予測のみ
nav_order: 17
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-01
description: "Alectinib：予測新適応症は歯肉線維腫症 (Fibromatosis, Gingival)（エビデンスレベル L5）。既存適応症：ALK融合遺伝子陽性の進行・再発の固形癌、ALK融合遺伝子陽性の非小細胞肺癌における術後補助療法など"
monitor_inn: "Alectinib"
predicted_indications: ["fibromatosis, gingival", "fibroma of lung", "hamartoma of lung", "lung benign neoplasm", "lung germ cell tumor", "pulmonary sulcus neoplasm", "Leukomelanoderma-infantilism-intellectual disability-hypodontia-hypotrichosis syndrome", "inclusion body myopathy with early-onset Paget disease with or without frontotemporal dementia", "junctional epidermolysis bullosa"]
---

# Alectinib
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

## アレクチニブ：非小細胞肺癌から歯肉線維腫症へ
{: .text-alpha }

## 一言要約

アレクチニブは ALK 阻害薬で、元々 ALK 陽性の非小細胞肺癌（肺癌）の治療に使用されていました。
TxGNN モデルは**歯肉線維腫症 (Fibromatosis, Gingival)** に有効である可能性を予測していますが、この予測を支持する臨床試験や文献は**ありません**（モデル予測のみ）。
なお、上位 10 件の予測のうち、肺の悪性腫瘍に近い「肺門部癌」「肺胚細胞腫瘍」では、間接的な文献や症例報告が見つかっています。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | ALK融合遺伝子陽性の進行・再発の固形癌／ALK融合遺伝子陽性の非小細胞肺癌における術後補助療法／再発又は難治性のALK融合遺伝子陽性の未分化大細胞リンパ腫 |
| 予測新規適応症 | 歯肉線維腫症 (Fibromatosis, Gingival) |
| TxGNN 予測スコア | 0.9997 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 1 件／全 1 件） |
| 承認番号数 | 1 件（有効 1 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-alectinib-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／非小細胞肺癌、肺癌（承認文書の適応症テキストは、今回のデータにはありません）」でした。訂正：添付文書（アレセンサカプセル150mg）の効能又は効果は「ALK融合遺伝子陽性の進行・再発の固形癌／ALK融合遺伝子陽性の非小細胞肺癌における術後補助療法／再発又は難治性のALK融合遺伝子陽性の未分化大細胞リンパ腫」です。元の記載「非小細胞肺癌、肺癌（承認文書の適応症テキストは、今回のデータにはありません）」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：アレセンサカプセル150mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00065914、2026年9月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00065914)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-alectinib-1 -->

## この予測が妥当である理由

米国 FDA が承認した Alectinib の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「アレクチニブはALKおよびRETを標的とするチロシンキナーゼ阻害剤である。非臨床試験において、アレクチニブはALKのリン酸化、ならびにALKを介した下流シグナル伝達タンパク質STAT3およびAKTの活性化を阻害し、ALK融合遺伝子、遺伝子増幅または活性化変異を有する複数の細胞株において腫瘍細胞の生存率を低下させた。」英語原文："Alectinib is a tyrosine kinase inhibitor that targets ALK and RET. In nonclinical studies, alectinib inhibited ALK phosphorylation and ALK-mediated activation of the downstream signaling proteins STAT3 and AKT, and decreased tumor cell viability in multiple cell lines harboring ALK fusions, amplifications, or activating mutations."（[DailyMed: Alecensa (alectinib hydrochloride) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=42c49deb-713b-427a-9670-08af08adcffb)、版 2026-08-21、参照日 2026-11-19）。既知の情報によると、アレクチニブは ALK（および RET）キナーゼを阻害する分子標的薬で、ALK 融合遺伝子陽性の非小細胞肺癌で有効性が確立しています。

しかし、歯肉線維腫症は ALK や RET のシグナルに依存する疾患として知られておらず、既存適応症との機序的な関連は確認できません。この予測は TxGNN モデルのスコアのみに基づいており、現時点では妥当性を裏付ける根拠は乏しい状況です。

### 参考：その他の上位予測

| 順位 | 予測疾患 | スコア | エビデンスレベル | 備考 |
|------|---------|--------|----------------|------|
| 2 | 肺線維腫 | 0.9996 | L5 | ALK 依存性は知られていない |
| 3 | 肺過誤腫 | 0.9996 | L5 | ALK 駆動腫瘍ではない |
| 4 | 肺門部癌 | 0.9996 | L5 | ALK 陽性なら機序的に妥当。文献は安全性の症例報告 1 編のみ |
| 5 | 肺良性腫瘍 | 0.9995 | L4 | 文献は悪性の ALK 陽性 NSCLC が中心で間接的 |
| 6 | 肺胚細胞腫瘍 | 0.9995 | L4 | ALK 陽性神経内分泌腫瘍などの症例報告あり。胚細胞腫瘍の報告はなし |
| 7〜10 | 肺溝腫瘍、その他の希少疾患 | 0.9995 前後 | L5 | 機序的関連は確認できない |

## 臨床試験エビデンス

第 1 位の予測疾患（歯肉線維腫症）に関連する臨床試験の登録は、現在ありません。

参考として、第 6 位の肺胚細胞腫瘍に関連して以下の試験が見つかっています。

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT04644315](https://clinicaltrials.gov/study/NCT04644315) | Phase 2 | 中止 | 1 | 肺癌以外の ALK 陽性固形腫瘍に対するアレクチニブの単群試験。1 例で中止となり、有効性データは得られていない |

## 文献エビデンス

第 1 位の予測疾患（歯肉線維腫症）に関連する文献は、現在ありません。

参考として、第 5 位（肺良性腫瘍）で検索された文献のうち、主要なものを示します。ただし、いずれも悪性の ALK 陽性非小細胞肺癌（既存適応症）に関する内容で、予測された疾患を直接検証したものではありません。

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [38598794](https://pubmed.ncbi.nlm.nih.gov/38598794/) | 2024 | RCT | N Engl J Med | 切除後 ALK 陽性 NSCLC に対する術後補助アレクチニブとプラチナ化学療法の比較 |
| [28586279](https://pubmed.ncbi.nlm.nih.gov/28586279/) | 2017 | RCT | N Engl J Med | 未治療 ALK 陽性 NSCLC でのアレクチニブとクリゾチニブの比較（ALEX 試験） |
| [41110693](https://pubmed.ncbi.nlm.nih.gov/41110693/) | 2026 | RCT | Ann Oncol | ALEX 試験の最終全生存期間解析 |
| [32418886](https://pubmed.ncbi.nlm.nih.gov/32418886/) | 2020 | RCT | Ann Oncol | ALEX 試験の更新された全生存期間と無増悪生存期間 |
| [30902613](https://pubmed.ncbi.nlm.nih.gov/30902613/) | 2019 | RCT | J Thorac Oncol | ALEX 試験の更新データと EML4-ALK 変異型の影響 |
| [28501140](https://pubmed.ncbi.nlm.nih.gov/28501140/) | 2017 | RCT | Lancet | 日本人 ALK 陽性 NSCLC でのアレクチニブとクリゾチニブの比較（J-ALEX 試験） |
| [39368244](https://pubmed.ncbi.nlm.nih.gov/39368244/) | 2024 | Meta-analysis | Lung Cancer | 初回治療の ALK 阻害薬のネットワークメタ解析 |
| [30069772](https://pubmed.ncbi.nlm.nih.gov/30069772/) | 2018 | Review | Recent Results Cancer Res | アレクチニブの薬理と臨床成績のレビュー |
| [32054410](https://pubmed.ncbi.nlm.nih.gov/32054410/) | 2020 | Case report | J Oncol Pharm Pract | アレクチニブ関連の重症高トリグリセリド血症性膵炎（第 4 位の肺門部癌に関連） |
| [29151522](https://pubmed.ncbi.nlm.nih.gov/29151522/) | 2018 | Case report | Intern Med | ALK 再構成を伴う大細胞神経内分泌癌でアレクチニブが奏効（第 6 位に関連） |

<!-- review:begin jp-lt-20261225-alectinib-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Alectinib を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT03178552](https://clinicaltrials.gov/study/NCT03178552) | A Study to Evaluate the Efficacy and Safety of Multiple Targeted Therapies as Treatments for Participants With Non-Small Cell Lung Cancer (NSCLC) | Phase 2/3 | Active Not Recruiting | 1000 | Tokyo Metropolitan Cancer and Infectious diseases Center Komagome Hospital • National Hospital Organization Kyushu Medical Center • National Hospital Organization Kyushu Cancer Center ほか 19 施設 | 2017-09-22 – 2027-06-30 |
| [NCT03768063](https://clinicaltrials.gov/study/NCT03768063) | A Study in Patients Previously Enrolled in a Genentech and/or F. Hoffmann-La Roche Ltd Sponsored Atezolizumab Study | Phase 3 | Active Not Recruiting | 1000 | Nagoya University Hospital • National Hospital Organization Shikoku Cancer Center • National Hospital Organization Kyushu Medical Center ほか 8 施設 | 2019-02-28 – 2028-07-05 |
| [NCT06765109](https://clinicaltrials.gov/study/NCT06765109) | Neladalkib (NVL-655) for TKI-naive Patients With Advanced ALK-Positive NSCLC | Phase 3 | Recruiting | 450 | Kyushu University Hospital • National Cancer Center East • Aichi Cancer Center ほか 8 施設 | 2025-07-17 – 2029-12 |
| [NCT05170204](https://clinicaltrials.gov/study/NCT05170204) | A Study Evaluating the Efficacy and Safety of Multiple Therapies in Cohorts of Participants With Locally Advanced, Unresectable, Stage III Non-Small C… | Phase 3 | Active Not Recruiting | 68 | NHO Kyushu Cancer Center • Kurume University Hospital • Kobe City Medical Center General Hospital ほか 5 施設 | 2022-11-01 – 2030-06-16 |
| [NCT04589845](https://clinicaltrials.gov/study/NCT04589845) | Tumor-agnostic Precision Immuno-oncology and Somatic Targeting Rational for You (TAPISTRY) Platform Study | Phase 2 | Active Not Recruiting | 920 | Kindai University Hospital • National Cancer Center Hospital | 2021-01-18 – 2032-09-25 |
| [NCT03498521](https://clinicaltrials.gov/study/NCT03498521) | A Phase II Randomized Study Comparing the Efficacy and Safety of Targeted Therapy or Cancer Immunotherapy Versus Platinum-Based Chemotherapy in Patien… | Phase 2 | Completed | 529 | Aichi Cancer Center • National Cancer Center Hospital East • National Hospital Organization Kyushu Cancer Center | 2018-07-10 – 2024-11-07 |
| [NCT03944772](https://clinicaltrials.gov/study/NCT03944772) | Phase 2 Platform Study in Patients With Advanced Non-Small Lung Cancer Who Progressed on First-Line Osimertinib Therapy (ORCHARD) | Phase 2 | Active Not Recruiting | 247 | Research Site | 2019-06-25 – 2025-05-06 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 7 件のうち 7 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-alectinib-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622443801 | アレセンサカプセル１５０ｍｇ | 有効 |

<!-- licenses:end -->

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 分子標的薬（ALK/RET チロシンキナーゼ阻害薬） |
| 骨髄抑制リスク | 低〜中（今回のデータでは貧血の症例報告あり。溶血性貧血の報告も含む） |
| 催吐性分類 | 低 |
| モニタリング項目 | CBC、肝機能、血中脂質、CK、体重、心拍数・ECG |
| 取り扱い防護 | 添付文書の警告および注意事項を参照してください |

<!-- review:begin jp-lf-20261225-alectinib-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Alectinib のデータには医薬品コードが 1 件あり、うち有効が 1 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | カプセル１５０ｍｇ | 1 |
| 単剤／配合剤 | 単剤 | 1 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 1 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-alectinib-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：92 件の相互作用が登録されています。Major は **アミノレブリン酸**（光線過敏のリスク）が確認されています。Moderate には、ドラセトロン、ナルトレキソン、エドロホニウム、フィゾスチグミン、メフロキン、キニーネ、メトキサレン、アテノロール、ビソプロロール、アタザナビルなどが含まれ、QT 延長や徐脈に関連する薬剤が目立ちます。
- **文献で報告された有害事象**：高トリグリセリド血症性膵炎、溶血性貧血、DRESS 症候群、多形紅斑、体重増加などの症例報告があります。

警告・禁忌については、添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
第 1 位の歯肉線維腫症を含め、上位予測の多くは TxGNN のスコアのみに基づいており、臨床試験・文献による裏付けも機序的関連もありません。

<!-- review:begin jp-lic-20261106-alectinib-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「第 1 位の歯肉線維腫症を含め、上位予測の多くは TxGNN のスコアのみに基づいており、臨床試験・文献による裏付けも機序的関連もありません。また、日本での販売承認は現在失効・整理済みの状態です。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-alectinib-1 -->

**進める場合に必要なもの：**
- 添付文書（警告・禁忌）の確認（安全性評価の前提となる不足データ）
- DrugBank からの作用機序（MOA）データの補完
- 予測疾患のうち ALK/RET の関与が示唆されるもの（肺門部癌、肺胚細胞腫瘍など）を優先して、ALK 陽性例の有無を調べる
- 優先候補について、ALK 陽性腫瘍を対象にした症例集積や前臨床研究の実施
- 日本での承認状況の再確認（現行製品の有無）

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「また、日本での販売承認は現在失効・整理済みの状態です」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Alecensa (alectinib hydrochloride) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=42c49deb-713b-427a-9670-08af08adcffb) |
| 2026-12-01 | クイック概要「既存適応症」：非小細胞肺癌、肺癌（承認文書の適応症テキストは、今回のデータ→ALK融合遺伝子陽性の進行・再発の固形癌／ALK融合遺伝子陽性の非小細胞肺癌における術後補… | 訂正 | [添付文書（効能又は効果）：アレセンサカプセル150mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00065914、2026年9月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00065914)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：非小細胞肺癌、肺癌（承認文書の適応症テキストは、今回のデータ→ALK融合遺伝子陽性の進行・再発の固形癌、ALK融合遺伝子陽性の非小細胞肺癌にお | 訂正 | [添付文書（効能又は効果）：アレセンサカプセル150mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00065914、2026年9月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00065914)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 1 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 7 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：アレセンサ

**販売名（規格別）**：アレセンサカプセル150mg
<!-- brand-names:end -->

