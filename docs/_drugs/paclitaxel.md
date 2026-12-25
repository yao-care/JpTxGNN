---
layout: default
title: Paclitaxel
parent: モデル予測のみ
nav_order: 234
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-01
monitor_inn: "Paclitaxel"
predicted_indications: ["parameningeal embryonal rhabdomyosarcoma", "botryoid-type embryonal rhabdomyosarcoma of the vagina"]
description: "Paclitaxel：予測新適応症はParameningeal embryonal rhabdomyosarcoma（エビデンスレベル L5）。薬価基準の品目：13 件（現在収載 7 件）"
---

# Paclitaxel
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

## Paclitaxel: Parameningeal embryonal rhabdomyosarcoma
{: .text-alpha }

## 一言要約

パクリタキセルは微小管の脱重合を阻害する抗悪性腫瘍薬で、日本では乳癌、胃癌、非小細胞肺癌、卵巣癌などの治療に使われてきました。
この予測を支持するものとして、データに **40 件超の臨床試験**と **20 編弱の文献**があり、完了した Phase 3 試験も含まれています。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 卵巣癌、非小細胞肺癌、乳癌、胃癌、子宮体癌、再発又は遠隔転移を有する頭頸部癌・食道癌、血管肉腫、進行又は再発の子宮頸癌、再発又は難治性の胚細胞腫瘍／アルブミン懸濁型（アブラキサン）：乳癌、胃癌、非小細胞肺癌、治癒切除不能な膵癌 |
| 予測新規適応症 | Parameningeal embryonal rhabdomyosarcoma |
| TxGNN 予測スコア | 0.9973 |
| エビデンスレベル | L5（完了した Phase 3 試験が複数あるため。ただし後述のとおり、パクリタキセルを併用する試験が中心） |
| 日本市販状況 | 販売中（有効な承認 7 件／全 13 件） |
| 承認番号数 | 13 件（有効 7 件） |
| 推奨決定 | Proceed with Guardrails |

<!-- review:begin jp-lic-20261201n-paclitaxel-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（タキソール注射液30mg、アブラキサン点滴静注用100mg）の効能又は効果は「卵巣癌、非小細胞肺癌、乳癌、胃癌、子宮体癌、再発又は遠隔転移を有する頭頸部癌・食道癌、血管肉腫、進行又は再発の子宮頸癌、再発又は難治性の胚細胞腫瘍／アルブミン懸濁型（アブラキサン）：乳癌、胃癌、非小細胞肺癌、治癒切除不能な膵癌」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：タキソール注射液30mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00051602、2026年9月 改訂（第8版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00051602)；[添付文書（効能又は効果）：アブラキサン点滴静注用100mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00058810、2026年6月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00058810)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-paclitaxel-1 -->

## この予測が妥当である理由

米国 FDA が承認した Paclitaxel の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「パクリタキセル（アルブミン懸濁型）注射用懸濁液は微小管阻害薬であり、チューブリン二量体からの微小管の重合を促進し、脱重合を阻止することにより微小管を安定化させる。この安定化により、間期及び有糸分裂期の細胞機能に不可欠な微小管ネットワークの正常な動的再構成が阻害される。」英語原文："Paclitaxel protein-bound particles for injectable suspension (albumin-bound) is a microtubule inhibitor that promotes the assembly of microtubules from tubulin dimers and stabilizes microtubules by preventing depolymerization. This stability results in the inhibition of the normal dynamic reorganization of the microtubule network that is essential for vital interphase and mitotic cellular functions."（[DailyMed: Paclitaxel Protein-Bound Particles For Injectable Suspension (Albumin-Bound) (paclitaxel) prescribing information, NorthStar Rx LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e9d5093-fbfc-470a-8520-811c46a8870c)、版 2025-09-17、参照日 2026-11-19）。既知の情報によると、パクリタキセルはタキサン系の微小管脱重合阻害薬です。微小管を安定化させて有糸分裂を停止させ、増殖の速い腫瘍細胞をアポトーシスに導きます。

作用が内分泌シグナルに依存しないため、ホルモン受容体陰性例、ホルモン抵抗性例、トリプルネガティブ乳癌でも基本となる化学療法薬として使われています。

予測リストの他の疾患（ER 陰性、ER 陽性、ホルモン抵抗性乳癌など）も、同じ機序で説明できます。一方、両側乳癌、乳頭癌、横紋筋肉腫は、症例報告か予測のみで裏付けが弱い状況です。

## 臨床試験エビデンス

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT00006459](https://clinicaltrials.gov/study/NCT00006459) | Phase 3 | 完了 | 不明 | 切除不能・再発・転移乳癌でパクリタキセルにゲムシタビンを追加する効果を比較 |
| [NCT00667251](https://clinicaltrials.gov/study/NCT00667251) | Phase 3 | 完了 | 652 | HER2 陽性転移乳癌の一次治療で、タキサン + ラパチニブとタキサン + トラスツズマブを比較 |
| [NCT00553358](https://clinicaltrials.gov/study/NCT00553358) | Phase 3 | 完了 | 455 | HER2 陽性乳癌の術前療法で、パクリタキセル併用下にラパチニブ、トラスツズマブ、両剤併用を比較 |
| [NCT01822314](https://clinicaltrials.gov/study/NCT01822314) | Phase 3 | 完了 | 632 | HER2 陰性の高リスク乳癌の術前療法で、nab-パクリタキセルと溶媒型パクリタキセルを比較 |
| [NCT00513292](https://clinicaltrials.gov/study/NCT00513292) | Phase 3 | 完了 | 280 | HER2 陽性の手術可能乳癌で、FEC とパクリタキセル + トラスツズマブの術前投与順序を比較 |
| [NCT00075270](https://clinicaltrials.gov/study/NCT00075270) | Phase 3 | 完了 | 580 | 進行・転移乳癌の一次治療で、ラパチニブ + パクリタキセルとパクリタキセル単独を比較 |
| [NCT00431080](https://clinicaltrials.gov/study/NCT00431080) | Phase 3 | 完了 | 478 | リンパ節陽性乳癌の術後補助療法で、ドセタキセルとパクリタキセルを比較 |
| [NCT00006120](https://clinicaltrials.gov/study/NCT00006120) | Phase 2 | 不明 | 記載なし | 転移乳癌で、ドセタキセルまたはパクリタキセルの 2 つのスケジュールを比較 |
| [NCT00003539](https://clinicaltrials.gov/study/NCT00003539) | Phase 2 | 完了 | 50 | 転移乳癌で、毎週 1 時間投与のパクリタキセル + トラスツズマブの有効性を検討 |
| [NCT00002826](https://clinicaltrials.gov/study/NCT00002826) | Phase 2 | 完了 | 36 | 転移乳癌で、PSC 833 による多剤耐性の修飾効果をパクリタキセルとの併用で検討 |

※ 多くの試験は、パクリタキセルが基本治療として組み込まれ、併用薬や投与順序を検証する設計です。パクリタキセル単独の有効性を直接示すものではありません。

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [10791395](https://pubmed.ncbi.nlm.nih.gov/10791395/) | 2000 | Review | Lancet | タキサン（パクリタキセル、ドセタキセル）は進行乳癌、肺癌、卵巣癌の根拠に基づく治療成分であり、リンパ節陽性の早期乳癌の術後補助療法にも承認 |
| [9282422](https://pubmed.ncbi.nlm.nih.gov/9282422/) | 1997 | Review | Drug and therapeutics bulletin | 乳癌・卵巣癌におけるパクリタキセルとドセタキセルの位置づけを整理 |
| [11147586](https://pubmed.ncbi.nlm.nih.gov/11147586/) | 2000 | Cohort | Cancer | 転移乳癌でドキソルビシンとパクリタキセルを併用する Phase II 試験。術後補助アントラサイクリン歴の影響を検討 |
| [11745249](https://pubmed.ncbi.nlm.nih.gov/11745249/) | 2001 | Cohort | Cancer | 炎症性乳癌の集学的治療でのパクリタキセルの役割を検討 |
| [24823476](https://pubmed.ncbi.nlm.nih.gov/24823476/) | 2014 | その他 | Nature Communications | TEKT4 の遺伝子変異がパクリタキセルへの耐性に関与することを報告 |
| [9296218](https://pubmed.ncbi.nlm.nih.gov/9296218/) | 1997 | その他 | Annals of Oncology | 進行乳癌でのパクリタキセルとシクロホスファミドの用量設定試験 |
| [39317691](https://pubmed.ncbi.nlm.nih.gov/39317691/) | 2024 | その他 | Chemical Biology & Drug Design | 乳癌でのパクリタキセル併用の可能性と生体内バイオマーカーの探索 |
| [20665703](https://pubmed.ncbi.nlm.nih.gov/20665703/) | 2011 | In vitro | Journal of Cellular Physiology | ZD6474 が乳癌細胞でパクリタキセルの抗増殖・アポトーシス作用を増強 |

※ 予測順位 1 位に紐づく文献に RCT はなく、レビューとコホート研究が中心です。

<!-- review:begin jp-lt-20261225-paclitaxel-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Paclitaxel を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT00798954](https://clinicaltrials.gov/study/NCT00798954) | Treatment of Bifurcation Lesions by SINGLE STENT and KISSing Balloon Trial | Phase 4 | Completed | 800 | Higashi Cardiovascular Clinic • Vulnerable Plaque Society • Toyohashi Heart Center ほか 14 施設 | 2007-06 – 2010-03 |
| [NCT01358877](https://clinicaltrials.gov/study/NCT01358877) | A Study of Pertuzumab in Addition to Chemotherapy and Trastuzumab as Adjuvant Therapy in Participants With Human Epidermal Growth Receptor 2 (HER2)-Po… | Phase 3 | Completed | 4804 | Aichi Cancer Center Hospital, Breast Oncology • Chiba Cancer Center • National Cancer Center Hospital East ほか 22 施設 | 2011-11-08 – 2024-11-28 |
| [NCT02477826](https://clinicaltrials.gov/study/NCT02477826) | An Investigational Immuno-therapy Trial of Nivolumab, or Nivolumab Plus Ipilimumab, or Nivolumab Plus Platinum-doublet Chemotherapy, Compared to Plati… | Phase 3 | Completed | 2747 | Local Institution - 0153 • Local Institution - 0152 • Local Institution - 0260 ほか 32 施設 | 2015-08-05 – 2024-10-25 |
| [NCT06966700](https://clinicaltrials.gov/study/NCT06966700) | A Clinical Study of Sacituzumab Tirumotecan (Sac-TMT, MK-2870) in People With Breast Cancer (MK-2870-032) | Phase 3 | Recruiting | 2400 | Nagoya City University Hospital ( Site 2310) • National Hospital Organization Shikoku Cancer Center ( Site 2319) • National Hospital Organization Hokkaido Cancer Center ( Site 2300) ほか 19 施設 | 2025-06-30 – 2034-12-29 |
| [NCT03498716](https://clinicaltrials.gov/study/NCT03498716) | A Study Comparing Atezolizumab (Anti PD-L1 Antibody) In Combination With Adjuvant Anthracycline/Taxane-Based Chemotherapy Versus Chemotherapy Alone In… | Phase 3 | Terminated | 2199 | Aichi Cancer Center Hospital • Chiba Cancer Center • Shikoku Cancer Center ほか 19 施設 | 2018-08-02 – 2023-08-14 |
| [NCT03737643](https://clinicaltrials.gov/study/NCT03737643) | Durvalumab Treatment in Combination With Chemotherapy and Bevacizumab, Followed by Maintenance Durvalumab, Bevacizumab and Olaparib Treatment in Advan… | Phase 3 | Active Not Recruiting | 1407 | Research Site | 2019-01-04 – 2026-12-23 |
| [NCT00063999](https://clinicaltrials.gov/study/NCT00063999) | Doxorubicin Hydrochloride, Cisplatin, and Paclitaxel or Carboplatin and Paclitaxel in Treating Patients With Stage III-IV or Recurrent Endometrial Can… | Phase 3 | Completed | 1381 | Tohoku University School of Medicine • Kure National Hospital • Hokkaido University Hospital ほか 12 施設 | 2003-08-25 – 2021-01-05 |
| [NCT03740165](https://clinicaltrials.gov/study/NCT03740165) | Study of Chemotherapy With Pembrolizumab (MK-3475) Followed by Maintenance With Olaparib (MK-7339) for the First-Line Treatment of Women With BRCA Non… | Phase 3 | Completed | 1367 | National Cancer Center Hospital East ( Site 2602) • National Hospital Organization Shikoku Cancer Center ( Site 2601) • Ehime University Hospital ( Site 2600) ほか 13 施設 | 2018-12-18 – 2026-06-16 |
| [NCT06312176](https://clinicaltrials.gov/study/NCT06312176) | A Study of Sacituzumab Tirumotecan (MK-2870) as a Single Agent and in Combination With Pembrolizumab (MK-3475) Versus Treatment of Physician's Choice… | Phase 3 | Active Not Recruiting | 1320 | Nagoya City University Hospital ( Site 2474) • National Cancer Center Hospital East ( Site 2463) • Hokkaido University Hospital ( Site 2460) ほか 21 施設 | 2024-04-14 – 2032-06-11 |
| [NCT03038100](https://clinicaltrials.gov/study/NCT03038100) | A Study of Atezolizumab Versus Placebo in Combination With Paclitaxel, Carboplatin, and Bevacizumab in Participants With Newly-Diagnosed Stage III or… | Phase 3 | Completed | 1301 | Nagoya University Hospital • National Hospital Organization Shikoku Cancer Center • Ehime University Hospital ほか 19 施設 | 2017-03-08 – 2022-08-12 |
| [NCT01285609](https://clinicaltrials.gov/study/NCT01285609) | Phase 3 Trial in Squamous Non Small Cell Lung Cancer Subjects Comparing Ipilimumab Versus Placebo in Addition to Paclitaxel and Carboplatin | Phase 3 | Completed | 1289 | Local Institution | 2011-01-16 – 2017-08-22 |
| [NCT02576574](https://clinicaltrials.gov/study/NCT02576574) | Avelumab in First-line NSCLC (JAVELIN Lung 100) | Phase 3 | Completed | 1214 | National Cancer Center Hospital East • Kurume University Hospital • NHO Hokkaido Cancer Center ほか 9 施設 | 2015-10-29 – 2024-01-29 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 200 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-paclitaxel-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620005688 | パクリタキセル注射液３０ｍｇ「サワイ」 ５ｍＬ | 薬価削除（2026-03-31） |
| 620005689 | パクリタキセル注射液１００ｍｇ「サワイ」 １６．７ｍＬ | 薬価削除（2026-03-31） |
| 620005690 | パクリタキセル注射液１５０ｍｇ「サワイ」 ２５ｍＬ | 薬価削除（2026-03-31） |
| 622259201 | パクリタキセル注射液１００ｍｇ「ＮＰ」 １６．７ｍＬ | 有効 |
| 620004170 | パクリタキセル注３０ｍｇ／５ｍＬ「ＮＫ」 | 有効 |

上表はデータ上の 13 件のうち 5 件です。

<!-- licenses:end -->

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 従来型細胞毒性薬（タキサン系、微小管脱重合阻害薬） |
| 骨髄抑制リスク | 高（知識グラフ上で好中球減少、無顆粒球症、血小板減少、貧血が禁忌関連疾患として挙がっています） |
| 催吐性分類 | 低〜中等度（一般的なタキサン系の分類による） |
| モニタリング項目 | CBC（分画含む）、肝機能、腎機能、末梢神経症状、過敏反応 |
| 取り扱い防護 | 細胞毒性薬取り扱い規程に従った防護が必要 |

<!-- review:begin jp-lf-20261225-paclitaxel-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Paclitaxel のデータには医薬品コードが 13 件あり、うち有効が 7 件、薬価基準から削除済みが 6 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 注射液１００ｍｇ １６．７ｍＬ | 1 |
| 規格・剤形 | 注射液１００ｍｇ「ＮＰ」 １６．７ｍＬ | 1 |
| 規格・剤形 | 注射液３０ｍｇ ５ｍＬ | 1 |
| 規格・剤形 | 注射液３０ｍｇ「ＮＰ」 ５ｍＬ | 1 |
| 規格・剤形 | 注３０ｍｇ／５ｍＬ「ＮＫ」 | 1 |
| 規格・剤形 | 注１００ｍｇ／１６．７ｍＬ「ＮＫ」 | 1 |
| 規格・剤形 | 注用１００ｍｇ | 1 |
| 単剤／配合剤 | 単剤 | 7 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 7 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-paclitaxel-1 -->

## 安全性に関する考慮事項

- **禁忌・慎重投与が示唆される疾患（知識グラフ上の情報、添付文書の記載ではありません）**：好中球減少、無顆粒球症、血小板減少、貧血、肝疾患、腎疾患、末梢神経障害、心筋梗塞、喘息、糖尿病、高ビリルビン血症（ギルバート症候群を含む）など
- **薬物相互作用**（併用の確認が必要）：
  - 中等度：アプレピタント、シメチジン、クラリスロマイシン、クロトリマゾール、デキサメタゾン、エリグルスタット、メトロニダゾール、ミコナゾール、ロラピタント、ロスバスタチン、シンバスタチン、チニダゾール、トログリタゾン
  - 軽度：アスコルビン酸、レボフロキサシン
  - 相互作用の総件数は 100 件で、上記は取得した一覧の一部です

添付文書の警告・禁忌の詳細については、PMDA の添付文書を参照してください。

## 結論と次のステップ

**決定：Proceed with Guardrails**

**理由：**
女性乳癌はすでに日本で承認されている適応症であり、完了した Phase 3 試験が複数あるため、エビデンスは十分です。ただし、これらの多くはパクリタキセルを併用基盤とする試験です。

<!-- review:begin jp-lic-20261106-paclitaxel-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「ただし、これらの多くはパクリタキセルを併用基盤とする試験です。また、日本での有効な承認は現在ありません。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-paclitaxel-2 -->

**進める場合に必要なもの：**
- PMDA の添付文書から警告・禁忌を取得し、安全性スクリーニングを行うこと
- 作用機序（MOA）データの補完（DrugBank などから）
- 有効な販売承認の有無の確認
- 骨髄抑制、末梢神経障害、過敏反応に対するモニタリング計画
- 相互作用が中等度の併用薬（CYP 関連薬など）の管理方針

<!-- review:begin jp-lic-20261031-paclitaxel-1 -->

> **確認による訂正（2026-10-31）**：元の記載は「有効な販売承認の有無の確認（現状は整理済みのみ）」でした。削除：医薬品マスター（薬価基準収載品目）の収載情報と一致しない記載でした（2026-10-31）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261031-paclitaxel-1 -->

**他の予測疾患の扱い（参考）：**
- ER 陰性乳癌、ER 陽性乳癌、ホルモン抵抗性乳癌：Proceed with Guardrails
- 両側乳癌、乳房遺伝子発現プロファイル別乳癌：Research Question
- Ehrlich 腫瘍（マウス）、乳頭癌：Hold（前臨床または症例報告のみ）
- 傍髄膜胎児型横紋筋肉腫、膣ぶどう状胎児型横紋筋肉腫：Hold（モデル予測のみ）

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-10-31 | 削除：「現状は整理済みのみ」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「また、日本での有効な承認は現在ありません」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Paclitaxel Protein-Bound Particles For Injectable Suspension (Albumin-Bound) (paclitaxel) prescribing information, NorthStar Rx LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e9d5093-fbfc-470a-8520-811c46a8870c) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→卵巣癌、非小細胞肺癌、乳癌、胃癌、子宮体癌、再発又は遠隔転移を有する頭頸部癌・食道癌、血管… | 訂正 | [添付文書（効能又は効果）：タキソール注射液30mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00051602、2026年9月 改訂（第8版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00051602)；[添付文書（効能又は効果）：アブラキサン点滴静注用100mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00058810、2026年6月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00058810)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 7 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 12 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：タキソール

**販売名（規格別）**：タキソール注射液100mg 16.7mL、タキソール注射液30mg 5mL、パクリタキセル100mg16.7mL注射液、パクリタキセル注100mg/16.7mL、パクリタキセル注30mg/5mL、パクリタキセル注射液100mg 16.7mL、パクリタキセル注射液150mg 25mL、パクリタキセル注射液30mg 5mL、パクリタキセル点滴静注液100mg/16.7mL、パクリタキセル点滴静注液30mg/5mL
<!-- brand-names:end -->

