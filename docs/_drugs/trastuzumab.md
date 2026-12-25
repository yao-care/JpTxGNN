---
layout: default
title: Trastuzumab
parent: モデル予測のみ
nav_order: 321
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-01
monitor_inn: "Trastuzumab"
predicted_indications: ["malignant cutaneous granular cell skin tumor", "ectomesenchymoma", "human herpesvirus 8-related tumor", "middle ear neuroendocrine tumor", "kidney pelvis sarcomatoid transitional cell carcinoma", "prostatic urethra urothelial carcinoma"]
description: "Trastuzumab：予測新適応症はMalignant cutaneous granular cell skin tumor（エビデンスレベル L5）。薬価基準の品目：2 件（現在収載 2 件）"
---

# Trastuzumab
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

## Trastuzumab: Malignant cutaneous granular cell skin tumor
{: .text-alpha }

## 一言要約

トラスツズマブは抗 HER2 モノクローナル抗体で、元々 HER2 陽性乳癌の治療に使用されていました。
ただし、これは HER2 陽性かつ PR 陽性のサブグループに限られると考えられ、HER2 陰性の腫瘍には効果が期待できません。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | HER2過剰発現が確認された乳癌／HER2過剰発現が確認された治癒切除不能な進行・再発の胃癌／HER2陽性の根治切除不能な進行・再発の唾液腺癌／がん化学療法後に増悪したHER2陽性の治癒切除不能な進行・再発の結腸・直腸癌 |
| 予測新規適応症 | Malignant cutaneous granular cell skin tumor |
| TxGNN 予測スコア | 0.9948 |
| エビデンスレベル | L5（完了した Phase 3 RCT が 2 件以上：NCT01275677、NCT04629846） |
| 日本市販状況 | 販売中（有効な承認 2 件／全 2 件） |
| 承認番号数 | 2 件（有効 2 件） |
| 推奨決定 | Proceed with Guardrails |

<!-- review:begin jp-lic-20261201n-trastuzumab-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（ハーセプチン注射用60）の効能又は効果は「HER2過剰発現が確認された乳癌／HER2過剰発現が確認された治癒切除不能な進行・再発の胃癌／HER2陽性の根治切除不能な進行・再発の唾液腺癌／がん化学療法後に増悪したHER2陽性の治癒切除不能な進行・再発の結腸・直腸癌」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ハーセプチン注射用60 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00070705、2025年6月 改訂（第7版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00070705)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-trastuzumab-1 -->

> 補足：データ上のエビデンスレベル判定は L2 ですが、完了した Phase 3 試験が 2 件あるため、本レポートの判定ルールでは L1 に該当します。ただし NCT04629846 は主にペルツズマブのバイオシミラー比較試験であり、NCT01275677 は HER2 低発現乳癌が対象です。トラスツズマブそのものの PR 陽性乳癌への効果を直接示す試験とは言い切れないため、解釈には注意が必要です。

## この予測が妥当である理由

米国 FDA が承認した Trastuzumab の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「HER2(又はc-erbB2)がん原遺伝子は、上皮成長因子受容体と構造的に類似した185 kDaの膜貫通型受容体タンパク質をコードする。トラスツズマブ製剤は、in vitro試験及び動物のいずれにおいても、HER2を過剰発現するヒト腫瘍細胞の増殖を阻害することが示されている。」英語原文："The HER2 (or c-erbB2) proto-oncogene encodes a transmembrane receptor protein of 185 kDa, which is structurally related to the epidermal growth factor receptor. Trastuzumab products have been shown, in both in vitro assays and in animals, to inhibit the proliferation of human tumor cells that overexpress HER2."（[DailyMed: Ogivri (trastuzumab-dkst) prescribing information, Biocon Biologics Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b6465b44-a6dd-f99c-d009-6851cf05169c)、版 2026-06-26、参照日 2026-11-19）。既知の情報によると、トラスツズマブは HER2 の細胞外ドメインに結合するヒト化抗体です。HER2 を介した PI3K/AKT や MAPK のシグナルを阻害し、抗体依存性細胞傷害 (ADCC) も誘導します。

乳癌の約 5〜10% は ER 陽性・PR 陽性・HER2 陽性のトリプルポジティブです。このサブグループでは、HER2 経路とホルモン受容体経路の相互作用があるため、トラスツズマブに内分泌療法や CDK4/6 阻害薬を併用する治療が研究されています。そのため、機序的には PR 陽性乳癌のうち **HER2 陽性の症例**に適用できる可能性があります。

一方、PR 陽性であっても HER2 陰性の腫瘍（ルミナル A 型など）には効果が期待できません。HER2 の状態が使用の前提条件になります。

## 臨床試験エビデンス

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT01275677](https://clinicaltrials.gov/study/NCT01275677) | Phase 3 | 完了 | 3270 | HER2 低発現の浸潤性乳癌における術後化学療法へのトラスツズマブ上乗せの比較 |
| [NCT04629846](https://clinicaltrials.gov/study/NCT04629846) | Phase 3 | 完了 | 517 | HER2 陽性・ER/PR 陰性乳癌で QL1209（ペルツズマブ）とトラスツズマブ＋ドセタキセルを併用した比較 |
| [NCT00053339](https://clinicaltrials.gov/study/NCT00053339) | Phase 3 | 中止（取下げ） | 0 | ER/PR 陽性・HER2 陽性の進行乳癌でトラスツズマブ±タモキシフェンを比較する計画。登録なしのためデータなし |
| [NCT02260531](https://clinicaltrials.gov/study/NCT02260531) | Phase 2 | 完了 | 36 | 脳転移を有する乳癌でカボザンチニブ単独またはトラスツズマブ併用 |
| [NCT01750073](https://clinicaltrials.gov/study/NCT01750073) | Phase 2 | 完了 | 92 | 乳癌における術前化学療法へのトラスツズマブ上乗せの検討 |
| [NCT00134680](https://clinicaltrials.gov/study/NCT00134680) | Phase 2 | 完了 | 33 | ER/PR 陽性・HER2 陽性の転移性乳癌でレトロゾール＋トラスツズマブ |
| [NCT04334330](https://clinicaltrials.gov/study/NCT04334330) | Phase 2 | 不明 | 34 | ER/PR 陽性・HER2 陽性で脳転移を有する乳癌におけるパルボシクリブ・トラスツズマブ・ピロチニブ・フルベストラント併用 |
| [NCT04886531](https://clinicaltrials.gov/study/NCT04886531) | Phase 2 | 募集中 | 30 | ER 陽性・HER2 陽性乳癌における術前ネラチニブ＋内分泌療法＋トラスツズマブ |
| [NCT02152943](https://clinicaltrials.gov/study/NCT02152943) | Phase 1 | 完了 | 37 | ホルモン受容体陽性・HER2 陽性の進行乳癌でエベロリムス・レトロゾール・トラスツズマブ併用 |
| [NCT00194779](https://clinicaltrials.gov/study/NCT00194779) | Phase 2 | 完了 | 50 | HER2 陽性乳癌における術前化学療法（ドキソルビシン、シクロホスファミド、パクリタキセル）。トラスツズマブの関与は確認できない |

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [16236738](https://pubmed.ncbi.nlm.nih.gov/16236738/) | 2005 | RCT | N Engl J Med | 手術可能な HER2 陽性乳癌で、術後化学療法にトラスツズマブを併用した 2 試験の統合解析 |
| [32353342](https://pubmed.ncbi.nlm.nih.gov/32353342/) | 2020 | RCT | Lancet Oncol | ホルモン受容体陽性・HER2 陽性の進行乳癌で、アベマシクリブ＋トラスツズマブ（±フルベストラント）と標準化学療法＋トラスツズマブを比較（monarcHER） |
| [27179402](https://pubmed.ncbi.nlm.nih.gov/27179402/) | 2016 | RCT | Lancet Oncol | HER2 陽性乳癌の術前療法におけるペルツズマブ＋トラスツズマブの 5 年成績（NeoSphere） |
| [28945833](https://pubmed.ncbi.nlm.nih.gov/28945833/) | 2017 | RCT | Ann Oncol | HER2 陽性・HR 陰性早期乳癌で、トラスツズマブ＋ペルツズマブの 12 週間の術前療法を評価（WSG-ADAPT） |
| [41780642](https://pubmed.ncbi.nlm.nih.gov/41780642/) | 2026 | RCT | Ann Oncol | HR 陽性・HER2 低発現/超低発現の転移性乳癌におけるトラスツズマブ デルクステカンの追加解析（DESTINY-Breast06） |
| [31410192](https://pubmed.ncbi.nlm.nih.gov/31410192/) | 2019 | 解析研究 | Theranostics | ER 陽性・PR 陽性・HER2 陽性乳癌の分子特性とトラスツズマブへの反応性 |
| [21151204](https://pubmed.ncbi.nlm.nih.gov/21151204/) | 2011 | Review | Nat Rev Clin Oncol | HER2 陽性かつホルモン受容体陽性乳癌に対する、芳香族化酵素阻害薬と抗 HER2 療法の併用戦略 |
| [39631485](https://pubmed.ncbi.nlm.nih.gov/39631485/) | 2024 | Review | Pharmacol Res | 乳癌に用いる分子標的薬と細胞傷害性薬剤の総説 |
| [35640077](https://pubmed.ncbi.nlm.nih.gov/35640077/) | 2022 | ガイドライン | J Clin Oncol | 進行 HER2 陽性乳癌の全身療法に関する ASCO ガイドライン更新 |
| [17687157](https://pubmed.ncbi.nlm.nih.gov/17687157/) | 2007 | 解析研究 | J Clin Oncol | 術後トラスツズマブ試験における心毒性の経過と可逆性の検討 |

<!-- review:begin jp-lt-20261225-trastuzumab-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Trastuzumab を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT00490139](https://clinicaltrials.gov/study/NCT00490139) | ALTTO (Adjuvant Lapatinib And/Or Trastuzumab Treatment Optimisation) Study; BIG 2-06/N063D | Phase 3 | Completed | 8381 | Novartis Investigative Site | 2007-05-16 – 2021-07-01 |
| [NCT01358877](https://clinicaltrials.gov/study/NCT01358877) | A Study of Pertuzumab in Addition to Chemotherapy and Trastuzumab as Adjuvant Therapy in Participants With Human Epidermal Growth Receptor 2 (HER2)-Po… | Phase 3 | Completed | 4804 | Aichi Cancer Center Hospital, Breast Oncology • Chiba Cancer Center • National Cancer Center Hospital East ほか 22 施設 | 2011-11-08 – 2024-11-28 |
| [NCT01966471](https://clinicaltrials.gov/study/NCT01966471) | A Study of Trastuzumab Emtansine (Kadcyla) Plus Pertuzumab (Perjeta) Following Anthracyclines in Comparison With Trastuzumab (Herceptin) Plus Pertuzum… | Phase 3 | Completed | 1846 | Aichi Cancer Center Hospital, Breast Oncology • Nagoya City University Hospital; Breast Surgery • Natl Hosp Org Shikoku; Cancer Ctr, Surgery ほか 29 施設 | 2014-01-31 – 2021-06-04 |
| [NCT04784715](https://clinicaltrials.gov/study/NCT04784715) | Trastuzumab Deruxtecan (T-DXd) With or Without Pertuzumab Versus Taxane, Trastuzumab and Pertuzumab in HER2-positive Metastatic Breast Cancer (DESTINY… | Phase 3 | Active Not Recruiting | 1157 | Research Site | 2021-04-26 – 2029-12-31 |
| [NCT01120184](https://clinicaltrials.gov/study/NCT01120184) | A Study of Trastuzumab Emtansine (T-DM1) Plus Pertuzumab/Pertuzumab Placebo Versus Trastuzumab [Herceptin] Plus a Taxane in Participants With Metastat… | Phase 3 | Completed | 1095 | Aichi Cancer Center Hospital, Breast Oncology • Natl Hosp Org Shikoku; Cancer Ctr, Surgery • National Hospital Organization Kyushu Cancer Center;Breast Oncology ほか 25 施設 | 2010-07-31 – 2016-09-16 |
| [NCT07060807](https://clinicaltrials.gov/study/NCT07060807) | A Clinical Study of Patritumab Deruxtecan to Treat Breast Cancer (MK-1022-016) | Phase 3 | Recruiting | 1000 | Aichi Cancer Center ( Site 3200) • Nagoya City University Hospital ( Site 3210) • National Hospital Organization Shikoku Cancer Center ( Site 3218) ほか 17 施設 | 2025-07-21 – 2033-07-14 |
| [NCT05113251](https://clinicaltrials.gov/study/NCT05113251) | Trastuzumab Deruxtecan (T-DXd) Alone or in Sequence With THP, Versus Standard Treatment (ddAC-THP), in HER2-positive Early Breast Cancer | Phase 3 | Active Not Recruiting | 927 | Research Site | 2021-10-25 – 2027-04-30 |
| [NCT05152147](https://clinicaltrials.gov/study/NCT05152147) | A Study of Zanidatamab in Combination With Chemotherapy Plus or Minus Tislelizumab in Patients With HER2-positive Advanced or Metastatic Gastric and E… | Phase 3 | Active Not Recruiting | 920 | Chiba Cancer Center • National Cancer Center Hospital East • Gifu University Hospital ほか 19 施設 | 2021-12-02 – 2027-09-30 |
| [NCT04494425](https://clinicaltrials.gov/study/NCT04494425) | Study of Trastuzumab Deruxtecan (T-DXd) vs Investigator's Choice Chemotherapy in HER2-low, Hormone Receptor Positive, Metastatic Breast Cancer | Phase 3 | Active Not Recruiting | 866 | Research Site | 2020-07-24 – 2026-06-19 |
| [NCT06764875](https://clinicaltrials.gov/study/NCT06764875) | A Phase Ⅲ Study of Rilvegostomig in Combination With Fluoropyrimidine and Trastuzumab Deruxtecan as the First-line Treatment for HER2-positive Gastric… | Phase 3 | Recruiting | 840 | Research Site | 2025-03-01 – 2030-12-09 |
| [NCT00567190](https://clinicaltrials.gov/study/NCT00567190) | A Study to Evaluate Pertuzumab + Trastuzumab + Docetaxel vs. Placebo + Trastuzumab + Docetaxel in Previously Untreated HER2-Positive Metastatic Breast… | Phase 3 | Completed | 808 | Aichi Cancer Center Hospital, Breast Oncology • Chiba Cancer Center; Breast Surgical Oncology • National Cancer Center Hospital East; Breast and Medical Oncology ほか 25 施設 | 2008-02-12 – 2018-11-23 |
| [NCT01774786](https://clinicaltrials.gov/study/NCT01774786) | A Study of Pertuzumab in Combination With Trastuzumab and Chemotherapy in Participants With Human Epidermal Growth Factor Receptor 2 (HER2)-Positive M… | Phase 3 | Completed | 780 | Aichi Cancer Center Hospital; Clinical Oncology • Nagoya university Hospital; Gastroenterological Surgery 2 • National Cancer Center Hospital East; Gastroenterology ほか 12 施設 | 2013-06-10 – 2019-12-31 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 70 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-trastuzumab-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 629921901 | ハーセプチン注射用６０ ６０ｍｇ | 有効 |
| 629922001 | ハーセプチン注射用１５０ １５０ｍｇ | 有効 |

<!-- licenses:end -->

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 分子標的薬（抗 HER2 モノクローナル抗体） |
| 骨髄抑制リスク | 低（単剤では少ない。化学療法との併用時は併用薬の影響を受ける） |
| 催吐性分類 | 低 |
| モニタリング項目 | 心機能（左室駆出率）、CBC、肝腎機能。心毒性は文献でも報告されている |
| 取り扱い防護 | 添付文書の警告および注意事項を参照してください |

<!-- review:begin jp-lf-20261225-trastuzumab-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Trastuzumab のデータには医薬品コードが 2 件あり、うち有効が 2 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 注射用６０ ６０ｍｇ | 1 |
| 規格・剤形 | 注射用１５０ １５０ｍｇ | 1 |
| 単剤／配合剤 | 単剤 | 2 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 2 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-trastuzumab-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：相互作用データが 94 件あります。主なものは次のとおりです。
  - 重大（Major）：デフェリプロン、サマリウム（153Sm）レキシドロナム、アダリムマブ、バリシチニブ
  - 中等度（Moderate）：パクリタキセル、ワルファリン、ジクマロール、ゾルブジン、アレムツズマブ、アナキンラ、アザチオプリンなど
- **心毒性**：文献で、術後トラスツズマブ療法に伴う心毒性が報告されています。

その他の警告・禁忌については、添付文書を参照してください。

## 結論と次のステップ

**決定：Proceed with Guardrails**

**理由：**
- HER2 陽性かつ PR 陽性の乳癌では、トラスツズマブ併用の臨床試験と RCT 文献が複数あり、機序的にも妥当です。
- ただし、PR 陽性乳癌全体への一律の適応拡大ではなく、**HER2 陽性症例に限定する**必要があります。

<!-- review:begin jp-lic-20261106-trastuzumab-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「ただし、PR 陽性乳癌全体への一律の適応拡大ではなく、**HER2 陽性症例に限定する**必要があります。日本の承認も現在は取り消されています。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-trastuzumab-1 -->

**進める場合に必要なもの：**
- 添付文書の警告・禁忌の確認（現時点では未取得で、安全性評価の前提となる）
- 作用機序データの補完
- 対象を HER2 陽性（IHC 3+ または ISH 陽性）に限定する患者選択基準の設定
- 心機能モニタリング計画の策定
- 一部の試験（NCT04629846 など）は他剤が主眼であるため、トラスツズマブ自体の寄与を示すデータの精査

<!-- review:begin jp-lic-20261106-trastuzumab-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「日本での承認取消の経緯と、現在入手可能な製剤の確認／一部の試験（NCT04629846 など）は他剤が主眼であるため、トラスツズマブ自体の寄与を示すデータの精査」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-trastuzumab-2 -->

なお、予測順位 2 位以降のうち、乳癌以外の 5〜10 位（皮膚顆粒細胞腫、外胚葉間葉腫、ヒトヘルペスウイルス 8 関連腫瘍、中耳神経内分泌腫瘍、腎盂・前立腺部尿道の尿路上皮癌など）は臨床試験も文献もなく、モデル予測のみ（L5）のため **Hold** が妥当です。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本の承認も現在は取り消されています」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「日本での承認取消の経緯と、現在入手可能な製剤の確認」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Ogivri (trastuzumab-dkst) prescribing information, Biocon Biologics Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b6465b44-a6dd-f99c-d009-6851cf05169c) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→HER2過剰発現が確認された乳癌／HER2過剰発現が確認された治癒切除不能な進行・再発の胃… | 訂正 | [添付文書（効能又は効果）：ハーセプチン注射用60 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00070705、2025年6月 改訂（第7版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00070705)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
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

**商品名**：ハーセプチン

**販売名（規格別）**：ハーセプチン注射用150 150mg、ハーセプチン注射用60 60mg
<!-- brand-names:end -->

