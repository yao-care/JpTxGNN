---
layout: default
title: Pertuzumab
parent: モデル予測のみ
nav_order: 241
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-01
monitor_inn: "Pertuzumab"
predicted_indications: ["ectomesenchymoma", "malignant cutaneous granular cell skin tumor", "human herpesvirus 8-related tumor", "middle ear neuroendocrine tumor", "prostatic urethra urothelial carcinoma", "kidney pelvis sarcomatoid transitional cell carcinoma"]
description: "Pertuzumab：予測新適応症はEctomesenchymoma（エビデンスレベル L5）。薬価基準の品目：1 件（現在収載 1 件）"
---

# Pertuzumab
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

## Pertuzumab: Ectomesenchymoma
{: .text-alpha }

## 一言要約

ペルツズマブは HER2 を標的とする抗体医薬で、元々 HER2 陽性乳癌の治療に使用されていました。
ただし、エビデンスは HER2 陽性サブセットに限られます。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | HER2陽性の乳癌／がん化学療法後に増悪したHER2陽性の治癒切除不能な進行・再発の結腸・直腸癌 |
| 予測新規適応症 | Ectomesenchymoma |
| TxGNN 予測スコア | 0.9971 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 1 件／全 1 件） |
| 承認番号数 | 1 件（有効 1 件） |
| 推奨決定 | Proceed with Guardrails |

<!-- review:begin jp-lic-20261201n-pertuzumab-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（パージェタ点滴静注420mg／14mL）の効能又は効果は「HER2陽性の乳癌／がん化学療法後に増悪したHER2陽性の治癒切除不能な進行・再発の結腸・直腸癌」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：パージェタ点滴静注420mg／14mL（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00061975、2026年9月 改訂（第5版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00061975)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-pertuzumab-1 -->

## この予測が妥当である理由

米国 FDA が承認した Pertuzumab の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「ペルツズマブは、ヒト上皮増殖因子受容体 2 型タンパク質（HER2）の細胞外二量体化ドメイン（サブドメイン II）を標的とし、それにより、EGFR、HER3 及び HER4 を含む他の HER ファミリーメンバーと HER2 とのリガンド依存性ヘテロ二量体形成を阻害する。その結果、ペルツズマブは、2 つの主要なシグナル伝達経路であるマイトジェン活性化プロテイン（MAP）キナーゼ及びホスホイノシチド 3-キナーゼ（PI3K）を介したリガンド誘導性の細胞内シグナル伝達を阻害する。」英語原文："Pertuzumab targets the extracellular dimerization domain (Subdomain II) of the human epidermal growth factor receptor 2 protein (HER2) and, thereby, blocks ligand-dependent heterodimerization of HER2 with other HER family members, including EGFR, HER3, and HER4. As a result, pertuzumab inhibits ligand-initiated intracellular signaling through two major signal pathways, mitogen-activated protein (MAP) kinase, and phosphoinositide 3-kinase (PI3K)."（[DailyMed: Perjeta (pertuzumab) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=17f85d17-ab71-4f5b-9fe3-0b8c822f69ff)、版 2026-04-30、参照日 2026-11-19）。既知の情報によると、ペルツズマブは HER2 の細胞外ドメイン II に結合し、HER3 や EGFR とのヘテロ二量体形成を妨げる抗体医薬です。これにより PI3K/AKT や MAPK のシグナルが抑制されると考えられています。

既存適応症の HER2 陽性乳癌と、予測された PR 陽性乳癌は、HER2 陽性かつホルモン受容体陽性（HR+/HER2+）の患者群で重なります。HER2 陽性乳癌の約半数にはホルモン受容体の共発現があるとされています。そのため、この患者群では HER2 阻害が機序的に適用できると考えられます。

ただし、この妥当性は **HER2 陽性サブセットに限られます**。HER2 陰性の PR 陽性乳癌には、機序的な根拠はありません。

## 臨床試験エビデンス

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT04629846](https://clinicaltrials.gov/study/NCT04629846) | Phase 3 | 完了 | 517 | HER2 陽性・ER/PR 陰性の早期または局所進行乳癌で、ペルツズマブ後続品 QL1209 と先行品を、トラスツズマブ＋ドセタキセルとの併用で比較したランダム化二重盲検試験。後続品であり、PR 陽性例は対象外のため、間接的な根拠にとどまります。 |

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [42150145](https://pubmed.ncbi.nlm.nih.gov/42150145/) | 2026 | RCT | J Clin Oncol | WSG TP-II 試験の生存解析。HR 陽性/HER2 陽性早期乳癌で、術前のトラスツズマブ＋ペルツズマブ＋内分泌療法と化学療法を比較。 |
| [37166817](https://pubmed.ncbi.nlm.nih.gov/37166817/) | 2023 | RCT | JAMA Oncol | WSG-TP-II 試験。HR 陽性/HER2 陽性早期乳癌で、内分泌療法＋二重 HER2 阻害と減量化学療法を比較。 |
| [27179402](https://pubmed.ncbi.nlm.nih.gov/27179402/) | 2016 | RCT | Lancet Oncol | NeoSphere 試験の 5 年解析。術前ペルツズマブ＋トラスツズマブ＋ドセタキセルの無増悪生存期間、無病生存期間、安全性を報告。 |
| [28945833](https://pubmed.ncbi.nlm.nih.gov/28945833/) | 2017 | RCT | Ann Oncol | WSG-ADAPT HER2+/HR- 試験の最終解析。12 週間の二重阻害（化学療法の有無）を比較。 |
| [38906970](https://pubmed.ncbi.nlm.nih.gov/38906970/) | 2024 | RCT | Br J Cancer | ペルツズマブ後続品 QL1209 と先行品の同等性を示した第 3 相試験。 |
| [27057657](https://pubmed.ncbi.nlm.nih.gov/27057657/) | 2016 | Review | Cancer Treat Rev | HR 陽性/HER2 陽性乳癌の現状と今後の展望。 |
| [40983817](https://pubmed.ncbi.nlm.nih.gov/40983817/) | 2025 | Review | Breast Cancer | HR+/HER2+ 乳癌のシグナル経路の相互作用と臨床応用。 |
| [35640077](https://pubmed.ncbi.nlm.nih.gov/35640077/) | 2022 | Review | J Clin Oncol | 進行 HER2 陽性乳癌の全身療法に関する ASCO ガイドライン更新。 |
| [40076535](https://pubmed.ncbi.nlm.nih.gov/40076535/) | 2025 | Review | Int J Mol Sci | ペルツズマブ＋トラスツズマブ＋ドセタキセルによる術後補助療法のシステマティックレビュー。 |
| [38582875](https://pubmed.ncbi.nlm.nih.gov/38582875/) | 2024 | 後ろ向き研究 | World J Surg Oncol | 中国における術前二重 HER2 阻害＋化学療法の実臨床での有効性と安全性。 |

<!-- review:begin jp-lt-20261225-pertuzumab-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Pertuzumab を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT01358877](https://clinicaltrials.gov/study/NCT01358877) | A Study of Pertuzumab in Addition to Chemotherapy and Trastuzumab as Adjuvant Therapy in Participants With Human Epidermal Growth Receptor 2 (HER2)-Po… | Phase 3 | Completed | 4804 | Aichi Cancer Center Hospital, Breast Oncology • Chiba Cancer Center • National Cancer Center Hospital East ほか 22 施設 | 2011-11-08 – 2024-11-28 |
| [NCT01966471](https://clinicaltrials.gov/study/NCT01966471) | A Study of Trastuzumab Emtansine (Kadcyla) Plus Pertuzumab (Perjeta) Following Anthracyclines in Comparison With Trastuzumab (Herceptin) Plus Pertuzum… | Phase 3 | Completed | 1846 | Aichi Cancer Center Hospital, Breast Oncology • Nagoya City University Hospital; Breast Surgery • Natl Hosp Org Shikoku; Cancer Ctr, Surgery ほか 29 施設 | 2014-01-31 – 2021-06-04 |
| [NCT04784715](https://clinicaltrials.gov/study/NCT04784715) | Trastuzumab Deruxtecan (T-DXd) With or Without Pertuzumab Versus Taxane, Trastuzumab and Pertuzumab in HER2-positive Metastatic Breast Cancer (DESTINY… | Phase 3 | Active Not Recruiting | 1157 | Research Site | 2021-04-26 – 2029-12-31 |
| [NCT01120184](https://clinicaltrials.gov/study/NCT01120184) | A Study of Trastuzumab Emtansine (T-DM1) Plus Pertuzumab/Pertuzumab Placebo Versus Trastuzumab [Herceptin] Plus a Taxane in Participants With Metastat… | Phase 3 | Completed | 1095 | Aichi Cancer Center Hospital, Breast Oncology • Natl Hosp Org Shikoku; Cancer Ctr, Surgery • National Hospital Organization Kyushu Cancer Center;Breast Oncology ほか 25 施設 | 2010-07-31 – 2016-09-16 |
| [NCT05113251](https://clinicaltrials.gov/study/NCT05113251) | Trastuzumab Deruxtecan (T-DXd) Alone or in Sequence With THP, Versus Standard Treatment (ddAC-THP), in HER2-positive Early Breast Cancer | Phase 3 | Active Not Recruiting | 927 | Research Site | 2021-10-25 – 2027-04-30 |
| [NCT00567190](https://clinicaltrials.gov/study/NCT00567190) | A Study to Evaluate Pertuzumab + Trastuzumab + Docetaxel vs. Placebo + Trastuzumab + Docetaxel in Previously Untreated HER2-Positive Metastatic Breast… | Phase 3 | Completed | 808 | Aichi Cancer Center Hospital, Breast Oncology • Chiba Cancer Center; Breast Surgical Oncology • National Cancer Center Hospital East; Breast and Medical Oncology ほか 25 施設 | 2008-02-12 – 2018-11-23 |
| [NCT01774786](https://clinicaltrials.gov/study/NCT01774786) | A Study of Pertuzumab in Combination With Trastuzumab and Chemotherapy in Participants With Human Epidermal Growth Factor Receptor 2 (HER2)-Positive M… | Phase 3 | Completed | 780 | Aichi Cancer Center Hospital; Clinical Oncology • Nagoya university Hospital; Gastroenterological Surgery 2 • National Cancer Center Hospital East; Gastroenterology ほか 12 施設 | 2013-06-10 – 2019-12-31 |
| [NCT05132582](https://clinicaltrials.gov/study/NCT05132582) | A Study of Tucatinib or Placebo With Trastuzumab and Pertuzumab for Metastatic HER2+ Breast Cancer | Phase 3 | Active Not Recruiting | 654 | Tesshokai Kameda General Hospital • National Cancer Center Hospital East • NHO Shikoku Cancer Center ほか 12 施設 | 2022-03-07 – 2027-09-28 |
| [NCT03493854](https://clinicaltrials.gov/study/NCT03493854) | A Study to Evaluate the Pharmacokinetics, Efficacy, and Safety of Subcutaneous Administration of the Fixed-Dose Combination of Pertuzumab and Trastuzu… | Phase 3 | Completed | 500 | National Hospital Organization Kyushu Cancer Center • Gifu University Hospital • Hiroshima City Hiroshima Citizens Hospital ほか 13 施設 | 2018-06-14 – 2023-06-02 |
| [NCT03726879](https://clinicaltrials.gov/study/NCT03726879) | A Study To Evaluate the Efficacy and Safety Of Atezolizumab or Placebo in Combination With Neoadjuvant Doxorubicin + Cyclophosphamide Followed By Pacl… | Phase 3 | Completed | 454 | National Hospital Organization Shikoku Cancer Center • Hiroshima City Hiroshima Citizens Hospital • Hiroshima University Hospital ほか 10 施設 | 2019-01-11 – 2023-08-24 |
| [NCT03264547](https://clinicaltrials.gov/study/NCT03264547) | A Study to Compare Eribulin Mesylate + Pertuzumab + Trastuzumab With Paclitaxel or Docetaxel + Pertuzumab + Trastuzumab | Phase 3 | Completed | 446 | Kanagawa Cancer Center • National Hospital Organization Osaka National Hospital | 2017-08-28 – 2024-12-31 |
| [NCT02514681](https://clinicaltrials.gov/study/NCT02514681) | A Phase III Trial of Pertuzumab Retreatment in Previously Pertuzumab Treated Her2-Positive Advanced Breast Cancer | Phase 3 | Completed | 226 | Aichi Cancer Center • Kumamoto University Hospital • Japan Breast Cancer Research Group | 2015-08-01 – 2022-08-10 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 17 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-pertuzumab-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622255101 | パージェタ点滴静注４２０ｍｇ／１４ｍＬ | 有効 |

<!-- licenses:end -->

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 分子標的薬（抗 HER2 モノクローナル抗体） |
| 骨髄抑制リスク | 低（単剤での骨髄抑制は主要なリスクではありません。ただし併用する化学療法の影響に注意が必要です） |
| 催吐性分類 | 低 |
| モニタリング項目 | 心機能（左室駆出率）、CBC、肝腎機能。心毒性の評価は、試験文献（TRYPHAENA、BERENICE）でも重視されています。 |
| 取り扱い防護 | 添付文書の警告および注意事項を参照してください |

<!-- review:begin jp-lf-20261225-pertuzumab-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Pertuzumab のデータには医薬品コードが 1 件あり、うち有効が 1 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 注４２０ｍｇ／１４ｍＬ | 1 |
| 単剤／配合剤 | 単剤 | 1 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 1 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-pertuzumab-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：イデラリシブとの相互作用が報告されています（重要度：中等度）。

その他の警告・禁忌については、添付文書を参照してください。

## 結論と次のステップ

**決定：Proceed with Guardrails**

**理由：**
HR 陽性/HER2 陽性の乳癌では、完了した第 3 相 RCT を含む複数のランダム化試験があり、エビデンスレベルは L1 です。ただし、これらは HER2 陽性サブセットを対象としたものであり、PR 陽性乳癌全体への外挿はできません。

**進める場合に必要なもの：**
- 対象を **HER2 陽性（確定診断済み）の PR 陽性乳癌**に限定すること
- 日本の添付文書（警告・禁忌）の取得と確認（現在は欠落しており、安全性審査の前提となります）
- 詳細な作用機序データ（MOA）の補充
- 心機能モニタリング計画の策定
- PR 陽性サブセットに特化した臨床試験データの確認（現在の試験は PR 陰性例が中心）

<!-- review:begin jp-lic-20261106-pertuzumab-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「日本での販売承認が整理済みであるため、現在の供給状況と再承認の要否の確認／心機能モニタリング計画の策定」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-pertuzumab-1 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本での販売承認が整理済みであるため、現在の供給状況と再承認の要否の確認」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Perjeta (pertuzumab) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=17f85d17-ab71-4f5b-9fe3-0b8c822f69ff) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→HER2陽性の乳癌／がん化学療法後に増悪したHER2陽性の治癒切除不能な進行・再発の結腸・… | 訂正 | [添付文書（効能又は効果）：パージェタ点滴静注420mg／14mL（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00061975、2026年9月 改訂（第5版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00061975)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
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

**商品名**：パージェタ

**販売名（規格別）**：パージェタ点滴静注420mg/14mL
<!-- brand-names:end -->

