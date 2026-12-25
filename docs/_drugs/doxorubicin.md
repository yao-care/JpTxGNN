---
layout: default
title: Doxorubicin
parent: 高エビデンスレベル
nav_order: 101
evidence_level: L1
indication_count: 8
last_modified_at: 2026-11-24
description: "Doxorubicin：予測新適応症はユーイング肉腫 (Ewing sarcoma)（エビデンスレベル L1）。既存適応症：悪性リンパ腫、肺癌、胃癌、胆のう・胆管癌、膵臓癌、肝癌、結腸・直腸癌、乳癌、膀胱腫瘍、子宮体癌、骨肉腫、軟部腫瘍、多発性骨髄腫…"
monitor_inn: "Doxorubicin"
predicted_indications: ["Ewing sarcoma", "well-differentiated fetal adenocarcinoma of the lung", "primary pulmonary lymphoma", "pulmonary blastoma", "monocytic leukemia", "botryoid-type embryonal rhabdomyosarcoma of the vagina", "parameningeal embryonal rhabdomyosarcoma", "rhabdomyosarcoma (disease)"]
---

# Doxorubicin
{: .fs-9 }

エビデンスレベル: **L1** | 予測適応症: **8** 件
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

## ドキソルビシン：悪性腫瘍（がん種横断）からユーイング肉腫へ
{: .text-alpha }

## 一言要約

ドキソルビシンはトポイソメラーゼII阻害作用をもつ抗悪性腫瘍薬で、日本では悪性リンパ腫、肺癌、乳癌、骨肉腫、軟部腫瘍など幅広い癌に使われてきました。
TxGNN モデルは**ユーイング肉腫 (Ewing sarcoma)** に有効である可能性を予測しており（予測スコア 0.9990）、本レポート用に集めたデータでは **29 件の臨床試験**と **20 編の文献**がこの方向性を支持しています。完了した Phase 3 試験も複数含まれます。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 悪性リンパ腫、肺癌、胃癌、胆のう・胆管癌、膵臓癌、肝癌、結腸・直腸癌、乳癌、膀胱腫瘍、子宮体癌、骨肉腫、軟部腫瘍、多発性骨髄腫、ユーイング肉腫ファミリー腫瘍、横紋筋肉腫、神経芽腫、網膜芽腫、腎芽腫、卵巣癌、エイズ関連カポジ肉腫 |
| 予測新規適応症 | ユーイング肉腫 (Ewing sarcoma) |
| TxGNN 予測スコア | 0.9990 |
| エビデンスレベル | L1 |
| 日本市販状況 | 販売中（有効な承認 9 件／全 9 件） |
| 承認番号数 | 9 件（有効 9 件） |
| 推奨決定 | Proceed with Guardrails |

なお、既存適応症にはすでに「ユーイング肉腫ファミリー腫瘍」が含まれます。そのため、今回の予測は完全な新規適応というより、既存適応の裏付けに近い位置づけです。

## この予測が妥当である理由

米国 FDA が承認した Doxorubicin の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「悪性細胞に対するドキソルビシン塩酸塩の細胞傷害作用及び各種臓器に対する毒性作用は、ドキソルビシンのヌクレオチド塩基へのインターカレーション作用及び細胞膜脂質結合作用に関連すると考えられている。インターカレーションは、ヌクレオチドの複製並びにDNAポリメラーゼ及びRNAポリメラーゼの作用を阻害する。」英語原文："The cytotoxic effect of doxorubicin hydrochloride on malignant cells and its toxic effects on various organs are thought to be related to nucleotide base intercalation and cell membrane lipid binding activities of doxorubicin. Intercalation inhibits nucleotide replication and action of DNA and RNA polymerases."（[DailyMed: Oxderys (doxorubicin hydrochloride) prescribing information, Avyxa Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f280fb2e-5070-46e1-a4ed-ba191359cedd)、版 2026-11-12、参照日 2026-11-19）。ただし、ドキソルビシンは DNA にインターカレートし、トポイソメラーゼIIを阻害して DNA 二本鎖切断を起こす抗悪性腫瘍薬として知られています。急速に増殖するユーイング肉腫細胞に対して細胞毒性を示すと考えられます。

ユーイング肉腫の標準的な多剤化学療法（VDC/IE 療法：ビンクリスチン・ドキソルビシン・シクロホスファミドとイホスファミド・エトポシドの交替療法）では、ドキソルビシンが中核薬剤です。さらに、日本の承認適応症にも「ユーイング肉腫ファミリー腫瘍」が含まれており、機序面でも臨床面でも予測と整合します。

## 臨床試験エビデンス

関連性の高い試験を 10 件掲載します（ユーイング肉腫に対する予測の全試験は 29 件）。

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT00006734](https://clinicaltrials.gov/study/NCT00006734) | Phase 3 | 完了 | 587 | ユーイング肉腫での間隔短縮（compression）化学療法の比較 |
| [NCT01231906](https://clinicaltrials.gov/study/NCT01231906) | Phase 3 | 完了 | 642 | 非転移性ユーイング肉腫で標準 5 剤（ドキソルビシン含む）にビンクリスチン・トポテカン・シクロホスファミドを追加する RCT |
| [NCT02063022](https://clinicaltrials.gov/study/NCT02063022) | Phase 3 | 完了 | 278 | 非転移性ユーイング肉腫での用量強化（標準療法 vs 強化療法） |
| [NCT02306161](https://clinicaltrials.gov/study/NCT02306161) | Phase 3 | 進行中（募集終了） | 312 | 転移性ユーイング肉腫で多剤化学療法に IGF-1R 抗体ガニツマブを追加 |
| [NCT00020566](https://clinicaltrials.gov/study/NCT00020566) | Phase 3 | 不明 | 1200 | EURO-E.W.I.N.G.99：ユーイング腫瘍の化学療法・放射線・幹細胞移植の比較 |
| [NCT00002516](https://clinicaltrials.gov/study/NCT00002516) | Phase 3 | 不明 | 記載なし | EICESS 92：ユーイング肉腫での多剤化学療法の比較 |
| [NCT00003667](https://clinicaltrials.gov/study/NCT00003667) | Phase 2 | 完了 | 記載なし | 高リスクのユーイング肉腫で VAC＋デクスラゾキサン（ImmTher 併用の有無）を比較する無作為化試験 |
| [NCT00038142](https://clinicaltrials.gov/study/NCT00038142) | Phase 2 | 中止 | 46 | 同上の VACdxr 療法の無作為化試験（早期中止） |
| [NCT00002466](https://clinicaltrials.gov/study/NCT00002466) | Phase 2 | 完了 | 記載なし | シクロホスファミド・ドキソルビシン・ビンクリスチン・エトポシド・イホスファミド後の切除と放射線治療 |
| [NCT01313884](https://clinicaltrials.gov/study/NCT01313884) | Phase 2 | 中止 | 3 | 転移性ユーイング肉腫で CDV とイリノテカン・テモゾロミドを交替（登録が極めて少数） |

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [12594313](https://pubmed.ncbi.nlm.nih.gov/12594313/) | 2003 | RCT | N Engl J Med | 標準化学療法にイホスファミドとエトポシドを追加した効果の検証 |
| [23091096](https://pubmed.ncbi.nlm.nih.gov/23091096/) | 2012 | RCT | J Clin Oncol | 限局性ユーイング肉腫での間隔短縮化学療法の無作為化試験 |
| [36522207](https://pubmed.ncbi.nlm.nih.gov/36522207/) | 2022 | RCT | Lancet | 新規診断ユーイング肉腫（EE2012）での 2 つの化学療法レジメンの比較（第3相） |
| [36669140](https://pubmed.ncbi.nlm.nih.gov/36669140/) | 2023 | RCT | J Clin Oncol | 転移性ユーイング肉腫でのガニツマブ併用第3相試験 |
| [31952545](https://pubmed.ncbi.nlm.nih.gov/31952545/) | 2020 | RCT | Trials | EURO EWING 2012 プロトコール（試験デザイン） |
| [37403815](https://pubmed.ncbi.nlm.nih.gov/37403815/) | 2023 | Review | Cancer | 全米ユーイング肉腫キャンサーボードによる管理の合意提言 |
| [26304893](https://pubmed.ncbi.nlm.nih.gov/26304893/) | 2015 | Review | J Clin Oncol | 現在の管理と今後の国際協力 |
| [20152770](https://pubmed.ncbi.nlm.nih.gov/20152770/) | 2010 | Review | Lancet Oncol | 化学療法導入により限局例の生存率が約 10% から約 75% に改善 |
| [25993235](https://pubmed.ncbi.nlm.nih.gov/25993235/) | 2015 | Review | ASCO Educ Book | 骨肉腫・ユーイング肉腫の全身療法 |
| [1833556](https://pubmed.ncbi.nlm.nih.gov/1833556/) | 1991 | 解析研究 | J Natl Cancer Inst | ドキソルビシンの用量強度と、骨肉腫・ユーイング肉腫の奏効・転帰との関連 |

<!-- review:begin jp-lt-20261225-doxorubicin-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Doxorubicin を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT03817853](https://clinicaltrials.gov/study/NCT03817853) | An Open-Label, Single Arm Study of Obinutuzumab Short Duration Infusion in Patients With Previously Untreated Advanced Follicular Lymphoma | Phase 4 | Completed | 114 | Chiba Cancer Center • Hokkaido University Hospital • Kobe City Medical Center General Hospital ほか 3 施設 | 2019-02-26 – 2023-01-25 |
| [NCT01358877](https://clinicaltrials.gov/study/NCT01358877) | A Study of Pertuzumab in Addition to Chemotherapy and Trastuzumab as Adjuvant Therapy in Participants With Human Epidermal Growth Receptor 2 (HER2)-Po… | Phase 3 | Completed | 4804 | Aichi Cancer Center Hospital, Breast Oncology • Chiba Cancer Center • National Cancer Center Hospital East ほか 22 施設 | 2011-11-08 – 2024-11-28 |
| [NCT06966700](https://clinicaltrials.gov/study/NCT06966700) | A Clinical Study of Sacituzumab Tirumotecan (Sac-TMT, MK-2870) in People With Breast Cancer (MK-2870-032) | Phase 3 | Recruiting | 2400 | Nagoya City University Hospital ( Site 2310) • National Hospital Organization Shikoku Cancer Center ( Site 2319) • National Hospital Organization Hokkaido Cancer Center ( Site 2300) ほか 19 施設 | 2025-06-30 – 2034-12-29 |
| [NCT03498716](https://clinicaltrials.gov/study/NCT03498716) | A Study Comparing Atezolizumab (Anti PD-L1 Antibody) In Combination With Adjuvant Anthracycline/Taxane-Based Chemotherapy Versus Chemotherapy Alone In… | Phase 3 | Terminated | 2199 | Aichi Cancer Center Hospital • Chiba Cancer Center • Shikoku Cancer Center ほか 19 施設 | 2018-08-02 – 2023-08-14 |
| [NCT06112379](https://clinicaltrials.gov/study/NCT06112379) | A Phase III Randomised Study to Evaluate Dato-DXd and Durvalumab for Neoadjuvant/Adjuvant Treatment of Triple-Negative or Hormone Receptor-low/HER2-ne… | Phase 3 | Active Not Recruiting | 1902 | Research Site | 2023-11-14 – 2032-09-23 |
| [NCT01966471](https://clinicaltrials.gov/study/NCT01966471) | A Study of Trastuzumab Emtansine (Kadcyla) Plus Pertuzumab (Perjeta) Following Anthracyclines in Comparison With Trastuzumab (Herceptin) Plus Pertuzum… | Phase 3 | Completed | 1846 | Aichi Cancer Center Hospital, Breast Oncology • Nagoya City University Hospital; Breast Surgery • Natl Hosp Org Shikoku; Cancer Ctr, Surgery ほか 29 施設 | 2014-01-31 – 2021-06-04 |
| [NCT07213804](https://clinicaltrials.gov/study/NCT07213804) | A Three-Part Phase 3 Study of Sofetabart Mipitecan in Participants With Platinum-Resistant (Part A) and Platinum-Sensitive (Parts B and C) Ovarian Can… | Phase 3 | Recruiting | 1630 | Hyogo Cancer Center • National Cancer Center Hospital • National Hospital Organization Kyushu Cancer Center ほか 13 施設 | 2025-10-22 – 2031-08 |
| [NCT01287741](https://clinicaltrials.gov/study/NCT01287741) | A Study of Obinutuzumab in Combination With CHOP Chemotherapy Versus Rituximab With CHOP in Participants With CD20-Positive Diffuse Large B-Cell Lymph… | Phase 3 | Terminated | 1418 | Nagoya Daini Red Cross Hospital; Hematology & Oncology • Chiba University Hospital; Hematology • Kyushu University Hospital; Hematology, Oncology & Cardiovascular medicine ほか 18 施設 | 2011-07-26 – 2018-01-31 |
| [NCT01332968](https://clinicaltrials.gov/study/NCT01332968) | A Study of Obinutuzumab (RO5072759) Plus Chemotherapy in Comparison With Rituximab Plus Chemotherapy Followed by Obinutuzumab or Rituximab Maintenance… | Phase 3 | Completed | 1401 | Aichi Cancer Center Hospital; Hematology and Cell Therapy • Japanese Red Cross Aichi Medical Center Nagoya Daini Hospital; Hematology & Oncology • Nagoya City University Hospital; Hematology and Oncology ほか 21 施設 | 2011-07-06 – 2021-07-30 |
| [NCT00063999](https://clinicaltrials.gov/study/NCT00063999) | Doxorubicin Hydrochloride, Cisplatin, and Paclitaxel or Carboplatin and Paclitaxel in Treating Patients With Stage III-IV or Recurrent Endometrial Can… | Phase 3 | Completed | 1381 | Tohoku University School of Medicine • Kure National Hospital • Hokkaido University Hospital ほか 12 施設 | 2003-08-25 – 2021-01-05 |
| [NCT01712490](https://clinicaltrials.gov/study/NCT01712490) | A Frontline Therapy Trial in Participants With Advanced Classical Hodgkin Lymphoma | Phase 3 | Completed | 1334 | Higashiku • Minamiku • Shōwamachi ほか 6 施設 | 2012-11-09 – 2026-02-02 |
| [NCT06312176](https://clinicaltrials.gov/study/NCT06312176) | A Study of Sacituzumab Tirumotecan (MK-2870) as a Single Agent and in Combination With Pembrolizumab (MK-3475) Versus Treatment of Physician's Choice… | Phase 3 | Active Not Recruiting | 1320 | Nagoya City University Hospital ( Site 2474) • National Cancer Center Hospital East ( Site 2463) • Hokkaido University Hospital ( Site 2460) ほか 21 施設 | 2024-04-14 – 2032-06-11 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 66 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-doxorubicin-1 -->

## 日本市販情報

件数と状態はクイック概要と下表のとおりです。主要な承認を掲載します。

<!-- review:begin jp-lic-20261201s-doxorubicin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本の承認 9 件のうち 9 件が有効な承認で、現在市販されています。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-doxorubicin-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 621983301 | ドキソルビシン塩酸塩注射用５０ｍｇ「ＮＫ」 | 有効 |
| 621983201 | ドキソルビシン塩酸塩注射用１０ｍｇ「ＮＫ」 | 有効 |
| 621995301 | ドキソルビシン塩酸塩注射液１０ｍｇ「サンド」 ５ｍＬ | 有効 |
| 621995401 | ドキソルビシン塩酸塩注射液５０ｍｇ「サンド」 ２５ｍＬ | 有効 |
| 620003675 | アドリアシン注用１０ １０ｍｇ | 有効 |

上表はデータ上の 9 件のうち 5 件です。

<!-- licenses:end -->

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 従来型細胞毒性薬（アントラサイクリン系、トポイソメラーゼII阻害薬） |
| 骨髄抑制リスク | 高（好中球減少・血小板減少・貧血・白血球減少が関連疾患として示唆される） |
| 催吐性分類 | 中〜高（一般的なアントラサイクリン系の分類に基づく） |
| モニタリング項目 | CBC（分画含む）、肝機能（ビリルビン含む）、心機能（心エコー等、累積投与量の管理）、腎機能 |
| 取り扱い防護 | 細胞毒性薬取り扱い規程に従った防護が必要 |

詳細は添付文書の警告および注意事項を参照してください。

<!-- review:begin jp-lf-20261225-doxorubicin-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Doxorubicin のデータには医薬品コードが 9 件あり、うち有効が 9 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 注射用５０ｍｇ「ＮＫ」 | 1 |
| 規格・剤形 | 注用１０ １０ｍｇ（選） | 1 |
| 規格・剤形 | 注射用１０ｍｇ「ＮＫ」 | 1 |
| 規格・剤形 | 注用１０ １０ｍｇ | 1 |
| 規格・剤形 | 注用５０ ５０ｍｇ | 1 |
| 規格・剤形 | 注射液１０ｍｇ「サンド」 ５ｍＬ | 1 |
| 規格・剤形 | 注用５０ ５０ｍｇ（選） | 1 |
| 規格・剤形 | 注射液５０ｍｇ「サンド」 ２５ｍＬ | 1 |
| 規格・剤形 | ほか 1 種類 | 1 |
| 単剤／配合剤 | 単剤 | 9 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 9 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-doxorubicin-1 -->

## 安全性に関する考慮事項

- **禁忌に関連する疾患（添付文書の記載ではありません）**：肝不全・肝疾患、血小板減少症、好中球減少症、無顆粒球症、白血球減少、貧血、心疾患・心筋症・うっ血性心不全、心伝導障害、高ビリルビン血症（ギルバート症候群を含む）、感染症（真菌感染症を含む）、G6PD 欠損症など。
- **薬物相互作用**（照会結果 100 件中の主なもの）：
  - 重大（Major）：ドラセトロン、シサプリド、パパベリン（QT 延長など心血管系のリスクに注意）
  - 中等度（Moderate）：オンダンセトロン、グラニセトロン、パロノセトロン、アプレピタント、ロラピタント、デキサメタゾン、クラリスロマイシン、レボフロキサシン、ファモチジンなど

添付文書に基づく警告・禁忌の情報は、今回のデータでは取得できていません。必ず添付文書を確認してください。

## 結論と次のステップ

**決定：Proceed with Guardrails**

**理由：**
- ユーイング肉腫では完了した Phase 3 RCT が複数あり（エビデンスレベル L1）、ドキソルビシンは標準レジメンの中核です。すでに日本の承認適応症にも含まれています。
- ただし、添付文書に基づく安全性情報は未確認です。試験の多くは多剤併用であり、ドキソルビシン単独の寄与は分離できません。

**進める場合に必要なもの：**
- PMDA の添付文書（警告・禁忌）の取得と確認（安全性スクリーニングの必須条件）
- DrugBank からの作用機序データの補完
- 日本で使用可能な現行製剤（市販中の承認）の確認
- 心毒性（累積投与量）と骨髄抑制のモニタリング計画
- 併用薬（特に QT 延長リスクのある制吐薬など）との相互作用の確認

---

**参考：その他の予測適応症（上位 10 件の概要）**

| 順位 | 予測疾患 | エビデンスレベル | 推奨 |
|------|---------|----------------|------|
| 1 | ユーイング肉腫 | L1 | Proceed with Guardrails |
| 2 | 高分化型胎児型肺腺癌 | L5 | Hold |
| 3 | 原発性肺リンパ腫 | L4 | Research Question |
| 4 | 肺芽腫（胸膜肺芽腫を含む） | L3 | Proceed with Guardrails |
| 5 | 慢性骨髄性白血病（BCR-ABL1 陽性） | L4 | Research Question |
| 6 | 単球性白血病 | L5 | Hold |
| 7 | 膣の胚芽型（ぶどう状）胎児型横紋筋肉腫 | L4 | Research Question |
| 8 | 傍髄膜胎児型横紋筋肉腫 | L3 | Research Question |
| 9 | 横紋筋肉腫 | L2 | Proceed with Guardrails |
| 10 | 神経節芽腫 | L4 | Research Question |

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Oxderys (doxorubicin hydrochloride) prescribing information, Avyxa Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f280fb2e-5070-46e1-a4ed-ba191359cedd) |
| 2026-12-01 | 「日本の承認 9 件のうち 9 件が有効な承認で、現在市販されています。」→件数と状態はクイック概要と下表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 9 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 12 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：アドリアシン、ドキシル

**販売名（規格別）**：アドリアシン注用10 10mg、アドリアシン注用50 50mg、ドキソルビシン塩酸塩注射液10mg 5mL、ドキソルビシン塩酸塩注射液50mg 25mL、ドキソルビシン塩酸塩注射用10mg、ドキソルビシン塩酸塩注射用50mg
<!-- brand-names:end -->

