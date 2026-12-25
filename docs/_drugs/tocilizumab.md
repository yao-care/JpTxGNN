---
layout: default
title: Tocilizumab
parent: 高エビデンスレベル
nav_order: 310
evidence_level: L2
indication_count: 5
last_modified_at: 2026-11-24
description: "Tocilizumab：予測新適応症は強直性脊椎炎 (Ankylosing Spondylitis)（エビデンスレベル L2）。既存適応症：関節リウマチ、若年性特発性関節炎、側頭動脈炎、キャッスルマン病など（日本の承認適応症テキストは未登録）"
monitor_inn: "Tocilizumab"
predicted_indications: ["ankylosing spondylitis", "hypermobility of coccyx", "inflammatory spondylopathy", "Kummell disease", "vertebral disease"]
---

# Tocilizumab
{: .fs-9 }

エビデンスレベル: **L2** | 予測適応症: **5** 件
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

## トシリズマブ：関節リウマチ・関節炎から強直性脊椎炎へ
{: .text-alpha }

## 一言要約

トシリズマブは IL-6 受容体を標的とする抗体医薬で、元々関節リウマチ、若年性特発性関節炎、側頭動脈炎、キャッスルマン病などの治療に使用されていました。
TxGNN モデルは**強直性脊椎炎 (Ankylosing Spondylitis)** に有効である可能性を予測していますが、専用の Phase 3 試験 2 件はいずれも早期に終了しており、有効性は確認されていません。
このデータでは、最上位の予測に対して **4 件の臨床試験**と **17 編の文献**が紐づいています。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 関節リウマチ、若年性特発性関節炎、側頭動脈炎、キャッスルマン病など（日本の承認適応症テキストは未登録） |
| 予測新規適応症 | 強直性脊椎炎 (Ankylosing Spondylitis) |
| TxGNN 予測スコア | 0.9999 |
| エビデンスレベル | L2 |
| 日本市販状況 | 販売中（有効な承認 13 件／全 13 件） |
| 承認番号数 | 13 件（有効 13 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Tocilizumab の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「トシリズマブ製剤は可溶性及び膜結合型IL-6受容体（sIL-6R及びmIL-6R）の両方に結合し、これらの受容体を介したIL-6介在性シグナル伝達を阻害することが示されている。IL-6は、T細胞及びB細胞、リンパ球、単球並びに線維芽細胞を含む様々な種類の細胞により産生される多面的な炎症性サイトカインである。」英語原文："Tocilizumab products bind to both soluble and membrane-bound IL-6 receptors (sIL-6R and mIL-6R), and have been shown to inhibit IL-6-mediated signaling through these receptors. IL-6 is a pleiotropic pro-inflammatory cytokine produced by a variety of cell types including T- and B-cells, lymphocytes, monocytes and fibroblasts."（[DailyMed: Avtozma (tocilizumab) prescribing information, CELLTRION USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=581c288f-8015-40ef-a4c3-683c96db193d)、版 2026-10-20、参照日 2026-11-19）。既知の情報によると、トシリズマブは IL-6 受容体のシグナルを遮断するヒト化モノクローナル抗体です。IL-6 は体軸性脊椎関節炎の炎症に関与するサイトカインと考えられており、関節リウマチなど既存の適応症と共通する炎症経路を持ちます。

強直性脊椎炎は関節リウマチと同じ慢性炎症性リウマチ性疾患で、機序の面では適用可能性があります。ただし、専用の Phase 3 試験（BUILDER-1/2）では症状改善効果が明確には示されませんでした。そのため、機序上の根拠は臨床的に確認されていません。

## 臨床試験エビデンス

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT01209689](https://clinicaltrials.gov/study/NCT01209689) | Phase 3 | 中止 | 113 | TNF 阻害薬で効果不十分な強直性脊椎炎に対するトシリズマブ vs プラセボ（8 mg/kg、4 mg/kg、24 週） |
| [NCT01209702](https://clinicaltrials.gov/study/NCT01209702) | Phase 3 | 中止 | 306 | NSAIDs で効果不十分、TNF 阻害薬未使用の強直性脊椎炎に対するトシリズマブ vs プラセボ |
| [NCT01965132](https://clinicaltrials.gov/study/NCT01965132) | N/A | 募集中 | 10000 | 韓国の生物学的製剤レジストリ。関節リウマチ、強直性脊椎炎、乾癬性関節炎の安全性を観察（トシリズマブ特異的ではない） |
| [NCT07138898](https://clinicaltrials.gov/study/NCT07138898) | Phase 2 | 募集中 | 80 | 肩関節置換術前後の免疫抑制薬休薬管理（周辺的な安全性情報のみ） |

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [23765873](https://pubmed.ncbi.nlm.nih.gov/23765873/) | 2014 | RCT | Annals of the Rheumatic Diseases | BUILDER-1/2 試験による、強直性脊椎炎に対するトシリズマブの短期症状改善効果と安全性の評価 |
| [26986130](https://pubmed.ncbi.nlm.nih.gov/26986130/) | 2016 | Meta-analysis | Medicine | 強直性脊椎炎に対する生物学的製剤のネットワークメタ解析 |
| [36260501](https://pubmed.ncbi.nlm.nih.gov/36260501/) | 2022 | Systematic review | RMD Open | 免疫介在性炎症性疾患における IL-6 経路阻害の有効性・安全性に関する系統的文献レビュー |
| [22452603](https://pubmed.ncbi.nlm.nih.gov/22452603/) | 2012 | Review | Inflammation & Allergy Drug Targets | 強直性脊椎炎における IL-6 拮抗の短報レビュー |
| [22450391](https://pubmed.ncbi.nlm.nih.gov/22450391/) | 2012 | Review | Current Opinion in Rheumatology | TNF 阻害薬抵抗性の強直性脊椎炎に対する代替治療 |
| [25488787](https://pubmed.ncbi.nlm.nih.gov/25488787/) | 2014 | Review | Best Practice & Research Clinical Rheumatology | TNF-α 阻害を超えた脊椎関節炎の治療 |
| [33981717](https://pubmed.ncbi.nlm.nih.gov/33981717/) | 2021 | Case series | Frontiers in Medicine | 強直性脊椎炎に合併した AA アミロイドーシスをトシリズマブで治療した 2 例 |
| [31852268](https://pubmed.ncbi.nlm.nih.gov/31852268/) | 2020 | Review | Expert Review of Clinical Immunology | 炎症性関節炎における生物学的製剤と非生物学的製剤の感染リスク比較 |
| [39963138](https://pubmed.ncbi.nlm.nih.gov/39963138/) | 2025 | Review | Frontiers in Immunology | 生物学的製剤使用中の自己免疫性関節炎患者における結核リスク管理 |

<!-- review:begin jp-lt-20261225-tocilizumab-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Tocilizumab を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT01120366](https://clinicaltrials.gov/study/NCT01120366) | Success of Tocilizumab in RA Patients With Remission Induction and Sustained Efficacy After Discontinuation | Phase 4 | Completed | 233 | Hokkaido Medical Center for Rheumatic Diseases Hospital • Utazu Hama Clinic • Graduate School of Medical and Dental Sciences, Tokyo Medical and Dental University ほか 27 施設 | 2009-10 – 2014-12 |
| [NCT02735707](https://clinicaltrials.gov/study/NCT02735707) | Randomized, Embedded, Multifactorial Adaptive Platform Trial for Community- Acquired Pneumonia | Phase 3 | Recruiting | 20000 | St Marianna University School of Medicine • Yokohama City University Hospital • St. Marianna University Yokohama City Seibu Hospital ほか 7 施設 | 2016-04-11 – 2029-02 |
| [NCT05090410](https://clinicaltrials.gov/study/NCT05090410) | Efficacy and Safety of Selective JAK 1 Inhibitor Filgotinib in Active Rheumatoid Arthritis Patients With Inadequate Response to Methotrexate | Phase 3 | Unknown | 400 | Nagasaki University Hospital | 2021-03-03 – 2023-12-31 |
| [NCT07570173](https://clinicaltrials.gov/study/NCT07570173) | A Clinical Trial of MK-1045 in People With B-cell Acute Lymphoblastic Leukemia (MK-1045-005) | Phase 2/3 | Recruiting | 340 | Tokyo Metropolitan Komagome Hospital ( Site 2106) • Toranomon Hospital ( Site 2101) | 2026-05-18 – 2033-10-18 |
| [NCT02453256](https://clinicaltrials.gov/study/NCT02453256) | A Study of the Efficacy and Safety of Tocilizumab in Participants With Systemic Sclerosis (SSc) | Phase 3 | Completed | 212 | Gunma University Hospital • Sapporo Medical University Hospital • Hokkaido University Hospital ほか 8 施設 | 2015-11-20 – 2019-02-04 |
| [NCT05171647](https://clinicaltrials.gov/study/NCT05171647) | A Study Evaluating Efficacy and Safety of Mosunetuzumab in Combination With Polatuzumab Vedotin Compared to Rituximab in Combination With Gemcitabine… | Phase 3 | Active Not Recruiting | 208 | Kyushu University Hospital • Hokkaido University Hospital • Tohoku University Hospital ほか 3 施設 | 2022-04-25 – 2027-02-28 |
| [NCT07335562](https://clinicaltrials.gov/study/NCT07335562) | A Study to Compare the Efficacy and Safety of BMS-986353 (Zolacabtagene- Autoleucel / Zola-cel), CD19-CAR T Cells, Versus Standard of Care in Particip… | Phase 3 | Not Yet Recruiting | 92 | Local Institution - 0026 • Local Institution - 0132 • Local Institution - 0137 ほか 4 施設 | 2027-02-03 – 2030-11-11 |
| [NCT05609630](https://clinicaltrials.gov/study/NCT05609630) | Study of Oral Upadacitinib and Subcutaneous/Intravenous Tocilizumab to Evaluate Change in Disease Activity, Adverse Events and How Drug Moves Through… | Phase 3 | Recruiting | 90 | Hyogo Prefectural Kobe Children'S Hospital - Minatojima /ID# 251649 • St Marianna University School Of Medicine /ID# 251623 • Niigata University Medical and Dental Hospital /ID# 251538 ほか 2 施設 | 2023-10-02 – 2029-06 |
| [NCT04088396](https://clinicaltrials.gov/study/NCT04088396) | A Study of Baricitinib (LY3009104) in Participants From 1 Year to Less Than 18 Years Old With Systemic Juvenile Idiopathic Arthritis (sJIA) | Phase 3 | Completed | 75 | Institute of Science Tokyo Hospital • Chiba Children's Hospital • Kagoshima University Hospital ほか 4 施設 | 2020-02-12 – 2026-10-27 |
| [NCT07929051](https://clinicaltrials.gov/study/NCT07929051) | A Study to Test Obrixtamig Treatment in People With Different Types of Advanced Cancer Who Took Part in a Previous Study With Obrixtamig | Phase 3 | Not Yet Recruiting | 68 | Saitama Medical University International Medical Center • National Cancer Center Hospital | 2027-04-04 – 2028-07-03 |
| [NCT00380601](https://clinicaltrials.gov/study/NCT00380601) | PhaseⅢOpen-label Study of MRA for Rheumatoid Arthritis(RA) | Phase 3 | Completed | 20 | Chugoku region • Chukyo region • Hokkaido region ほか 7 施設 | 2006-05 – 2009-02 |
| [NCT03193190](https://clinicaltrials.gov/study/NCT03193190) | A Study of Multiple Immunotherapy-Based Treatment Combinations in Participants With Metastatic Pancreatic Ductal Adenocarcinoma (Morpheus-Pancreatic C… | Phase 1/2 | Completed | 341 | National Cancer Center Hospital East • Kanagawa Cancer Center • National Cancer Center Hospital | 2017-07-05 – 2025-02-27 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 15 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-tocilizumab-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622242201 | アクテムラ皮下注１６２ｍｇシリンジ ０．９ｍＬ | 有効 |
| 622242301 | アクテムラ皮下注１６２ｍｇオートインジェクター ０．９ｍＬ | 有効 |
| 620006805 | アクテムラ点滴静注用４００ｍｇ ２０ｍＬ | 有効 |
| 620006184 | アクテムラ点滴静注用２００ｍｇ １０ｍＬ | 有効 |
| 629936701 | トシリズマブＢＳ点滴静注２００ｍｇ「ＣＴ」 １０ｍＬ | 有効 |

上表はデータ上の 13 件のうち 5 件です。

<!-- licenses:end -->

このほか、アクテムラ点滴静注用８０ｍｇ（620006804）、トシリズマブＢＳ点滴静注４００ｍｇ「ＣＴ」（629936801）、同８０ｍｇ「ＣＴ」（629936601）の品目もあります。

<!-- review:begin jp-lic-20261112-tocilizumab-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「同８０ｍｇ「ＣＴ」（629936601）も取消済みです。」でした。訂正：医薬品マスター（薬価基準収載品目）では、アクテムラ点滴静注用８０ｍｇ（620006804）、トシリズマブＢＳ点滴静注４００ｍｇ「ＣＴ」（629936801）、同８０ｍｇ「ＣＴ」（629936601）は有効です（2026-11-05 のデータ）。 2026-12-01 更新：件数・状態を書き込んだ記載を除き、最新の件数と状態はクイック概要と日本市販情報の表に記載しています。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261112-tocilizumab-1 -->

<!-- review:begin jp-lf-20261225-tocilizumab-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Tocilizumab のデータには医薬品コードが 13 件あり、うち有効が 13 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 注１６２ｍｇシリンジ ０．９ｍＬ | 1 |
| 規格・剤形 | 注２００ｍｇ「ＣＴ」 １０ｍＬ | 1 |
| 規格・剤形 | 注４００ｍｇ「ＣＴ」 ２０ｍＬ | 1 |
| 規格・剤形 | 注用８０ｍｇ ４ｍＬ | 1 |
| 規格・剤形 | 注用４００ｍｇ ２０ｍＬ | 1 |
| 規格・剤形 | 注用２００ｍｇ １０ｍＬ | 1 |
| 規格・剤形 | 注１６２ｍｇオートインジェクター ０．９ｍＬ | 1 |
| 規格・剤形 | 注８０ｍｇ「ＣＴ」 ４ｍＬ | 1 |
| 規格・剤形 | ほか 5 種類 | 5 |
| 単剤／配合剤 | 単剤 | 13 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 13 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-tocilizumab-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：100 件の相互作用が登録されています。主なものは次のとおりです。
  - **Major**：デフェリプロン
  - **Moderate**：ワルファリン、アピキサバン、リバーロキサバン、ジクマロール、シンバスタチン、ロスバスタチン、クロロキン、ヒドロキシクロロキン、ジスルフィラム、ナルトレキソン、メトロニダゾール、チニダゾール、リドカインなど
  - **Minor**：各種亜鉛製剤（硫酸亜鉛、酢酸亜鉛、グルコン酸亜鉛、塩化亜鉛）
- **文献から示唆される留意点**：感染リスク（結核、帯状疱疹を含む）、出血傾向、肝障害、血管炎様反応、脂質への影響が報告されています。

警告および禁忌については、添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
強直性脊椎炎については、TxGNNモデル(deep learning)の予測スコアが0.9999です。このスコアは、モデルが学習した関連疾患間の類似性を反映している可能性があり、生物学的な証拠ではありません。日本での件数と状態はクイック概要と日本市販情報の表にあります。

<!-- review:begin jp-lic-20261201s-tocilizumab-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では販売中で、有効な販売承認は13件中13件です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-tocilizumab-1 -->

**進める場合に必要なもの：**
- 中止された試験（BUILDER-1/2）の中止理由と最終結果の詳細確認
- 添付文書（警告・禁忌）の取得と安全性スクリーニング
- 詳細な作用機序データ（MOA）の補充

<!-- review:begin jp-lic-20261106-tocilizumab-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「詳細な作用機序データ（MOA）の補充／日本での現行の承認・販売状況（取消の背景を含む）の確認」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-tocilizumab-1 -->

---

### 参考：他の予測適応症の状況

| 予測適応症 | エビデンスレベル | 推奨 | 備考 |
|-----------|----------------|------|------|
| 多関節型若年性特発性関節炎 | L1 | Proceed with Guardrails | 完了した Phase 3 試験が複数あり、最も根拠が強い。感染、好中球減少、肝酵素、脂質のモニタリングと小児用量の確認が必要 |
| 炎症性脊椎症 | L2 | Hold | 強直性脊椎炎の中止試験に依存 |
| リウマチ性血管炎 | L4 | Research Question | 症例報告レベル。トシリズマブ誘発性血管炎様反応の報告もあり |
| リウマトイド因子陽性多関節型若年性特発性関節炎 | L4 | Research Question | 単施設症例集積とレビューのみ |
| 脊椎関節症の感受性 | L4 | Hold | in vitro 研究のみ |
| 脊椎疾患（非特異的） | L4 | Hold | 間接的な根拠のみ |
| 尾骨過可動性、クンメル病、IL12B 欠損によるメンデル遺伝性マイコバクテリア感受性 | L5 | Hold | モデル予測のみ。機序的な根拠なし |

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本での現行の承認・販売状況（取消の背景を含む）の確認」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-12-01 | 訂正：620006804・629936801・629936601 は「取消済み」ではなく有効 | 訂正（2026-12-01 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Avtozma (tocilizumab) prescribing information, CELLTRION USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=581c288f-8015-40ef-a4c3-683c96db193d) |
| 2026-12-01 | 「日本では販売中で、有効な販売承認は13件中13件です。」→日本での件数と状態はクイック概要と日本市販情報の表にあります。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 13 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 12 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：アクテムラ

**販売名（規格別）**：アクテムラ点滴静注用200mg 10mL、アクテムラ点滴静注用400mg 20mL、アクテムラ点滴静注用80mg 4mL、アクテムラ皮下注162mgオートインジェクター 0.9mL、アクテムラ皮下注162mgシリンジ 0.9mL、トシリズマブBS点滴静注200mg 10mL、トシリズマブBS点滴静注400mg 20mL、トシリズマブBS点滴静注80mg 4mL
<!-- brand-names:end -->

