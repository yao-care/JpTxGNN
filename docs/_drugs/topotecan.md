---
layout: default
title: Topotecan
parent: モデル予測のみ
nav_order: 364
evidence_level: L5
indication_count: 2
monitor_inn: "Topotecan"
predicted_indications: ["female breast carcinoma", "adult germ cell tumor"]
last_modified_at: 2026-12-01
description: "Topotecan：予測新適応症は女性乳癌 (female breast carcinoma)（エビデンスレベル L5）。薬価基準の品目：2 件（現在収載 2 件）"
---

# Topotecan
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

## トポテカン：トポイソメラーゼ I 阻害薬 → 女性乳癌 (female breast carcinoma)
{: .text-alpha }

## 一言要約

トポテカンはトポイソメラーゼ I を阻害する細胞毒性の抗腫瘍薬です。
TxGNN モデルは**女性乳癌 (female breast carcinoma)** に有効である可能性を予測しています。
関連する臨床試験は **3 件**、文献は **20 編**ですが、乳癌そのものを直接検討した研究は早期のものが中心で、エビデンスは限定的です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 小細胞肺癌／がん化学療法後に増悪した卵巣癌／小児悪性固形腫瘍／進行又は再発の子宮頸癌 |
| 予測新規適応症 | 女性乳癌 (female breast carcinoma) |
| TxGNN 予測スコア | 0.9992 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 2 件／全 2 件） |
| 承認番号数 | 2 件（有効 2 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-topotecan-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（ハイカムチン注射用1.1mg）の効能又は効果は「小細胞肺癌／がん化学療法後に増悪した卵巣癌／小児悪性固形腫瘍／進行又は再発の子宮頸癌」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ハイカムチン注射用1.1mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00053055、2023年5月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00053055)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-topotecan-1 -->

## この予測が妥当である理由

米国 FDA が承認した Topotecan の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「トポイソメラーゼIは、可逆的な一本鎖切断を誘導することによりDNAのねじれひずみを解消する。トポテカンはトポイソメラーゼI-DNA複合体に結合し、これらの一本鎖切断の再結合を阻害する。トポテカンの細胞傷害作用は、DNA合成中に複製酵素がトポテカン、トポイソメラーゼI及びDNAにより形成される三者複合体と相互作用する際に生じる二本鎖DNA損傷によるものと考えられている。」英語原文："Topoisomerase I relieves torsional strain in DNA by inducing reversible single-strand breaks. Topotecan binds to the topoisomerase I-DNA complex and prevents re-ligation of these single-strand breaks. The cytotoxicity of topotecan is thought to be due to double-strand DNA damage produced during DNA synthesis, when replication enzymes interact with the ternary complex formed by topotecan, topoisomerase I, and DNA."（[DailyMed: Hycamtin (topotecan) prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b23b46f5-c276-47f5-8bbd-940680b3f579)、版 2023-09-18、参照日 2026-11-19）。ただし、トポテカンはトポイソメラーゼ I 阻害薬として知られ、DNA 鎖切断を誘導して増殖の速い腫瘍細胞を傷害する細胞毒性薬です。

この作用は乳癌にも機序的に適用できる可能性があります。特に MYC 駆動型やトリプルネガティブ乳癌では、トポイソメラーゼ I 阻害が合成致死を誘導することを示す前臨床研究（PMID 37987734）があります。

一方、臨床面の手がかりは早期試験に限られます。持続点滴での検討では、効果の上乗せは認められませんでした（PMID 9413954）。

## 臨床試験エビデンス

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT00006032](https://clinicaltrials.gov/study/NCT00006032) | Phase 2 | 中止 | 不明 | 転移性乳癌に対し、高用量トポテカン・イホスファミド/メスナ・エトポシド併用後に自家幹細胞移植を行う試験。中止されたため有効性の情報は限られる |
| [NCT02419495](https://clinicaltrials.gov/study/NCT02419495) | Phase 1 | 中止 | 221 | 進行悪性腫瘍で、セリネキソルと複数の標準化学療法・免疫療法の併用の安全性を評価。トポテカンは併用候補の一つ |
| [NCT06840886](https://clinicaltrials.gov/study/NCT06840886) | Phase 1 | 募集中 | 426 | 進行・再発固形腫瘍における PHST001 の用量漸増・拡大試験。トポテカンとの直接的な関係は間接的 |

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [9413954](https://pubmed.ncbi.nlm.nih.gov/9413954/) | 1997 | Phase 2 | Br J Cancer | 進行乳癌・非小細胞肺癌での持続点滴トポテカンは、効果の上乗せを示さなかった |
| [9425961](https://pubmed.ncbi.nlm.nih.gov/9425961/) | 1997 | Review | Semin Oncol | 進行乳癌におけるトポテカンの可能性についての総説 |
| [11455218](https://pubmed.ncbi.nlm.nih.gov/11455218/) | 2001 | 試験的研究 | Onkologie | 脳転移を有する乳癌患者での一次化学療法としてのトポテカンのパイロット研究 |
| [37987734](https://pubmed.ncbi.nlm.nih.gov/37987734/) | 2023 | In vitro | Cancer Res | MYC 駆動型癌でトポイソメラーゼ 1 阻害が R ループ蓄積を介して合成致死を誘導 |
| [10472342](https://pubmed.ncbi.nlm.nih.gov/10472342/) | 1999 | 前臨床 | Anticancer Res | 異種移植モデルでの各薬剤の感受性比較。トポテカンの乳癌への効果を検討 |
| [10930538](https://pubmed.ncbi.nlm.nih.gov/10930538/) | 2000 | 前臨床 | Biochem Pharmacol | トポテカン耐性乳癌細胞で BCRP の発現を確認 |
| [15836850](https://pubmed.ncbi.nlm.nih.gov/15836850/) | 2005 | 前臨床 | J Surg Res | MCF-7 と MDA-MB-231 乳癌細胞でのトポテカンとケルセチンの併用による細胞毒性 |

<!-- review:begin jp-lt-20261225-topotecan-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Topotecan を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT07213804](https://clinicaltrials.gov/study/NCT07213804) | A Three-Part Phase 3 Study of Sofetabart Mipitecan in Participants With Platinum-Resistant (Part A) and Platinum-Sensitive (Parts B and C) Ovarian Can… | Phase 3 | Recruiting | 1630 | Hyogo Cancer Center • National Cancer Center Hospital • National Hospital Organization Kyushu Cancer Center ほか 13 施設 | 2025-10-22 – 2031-08 |
| [NCT07218809](https://clinicaltrials.gov/study/NCT07218809) | AZD5335 vs. Mirvetuximab Soravtansine in FRα-high and AZD5335 vs. Chemotherapy in FRα-low Platinum-resistant Ovarian Cancer | Phase 3 | Recruiting | 1100 | Research Site | 2025-12-29 – 2029-12-27 |
| [NCT06161025](https://clinicaltrials.gov/study/NCT06161025) | A Study of Raludotatug Deruxtecan (R-DXd) in Subjects With Platinum-resistant, High-grade Ovarian, Primary Peritoneal, or Fallopian Tube Cancer | Phase 2/3 | Recruiting | 920 | Hyogo Cancer Center • National Cancer Center Hospital • NHO Kyushu Cancer Center ほか 11 施設 | 2024-02-27 – 2030-04-30 |
| [NCT05153239](https://clinicaltrials.gov/study/NCT05153239) | Clinical Trial of Lurbinectedin as Single-agent or in Combination With Irinotecan Versus Topotecan or Irinotecan in Patients With Relapsed Small-cell… | Phase 3 | Completed | 705 | Hirosaki University Hospital • Kyushu University Hospital • Kobe City Medical Center General Hospital ほか 11 施設 | 2022-07-22 – 2026-04-10 |
| [NCT06801834](https://clinicaltrials.gov/study/NCT06801834) | Study of Sacituzumab Govitecan Versus Standard of Care in Participants With Previously Treated Extensive Stage Small Cell Lung Cancer | Phase 3 | Recruiting | 695 | Nagoya University Hospital • National Cancer Center Hospital East • Shikoku Cancer Center ほか 17 施設 | 2025-04-04 – 2029-10 |
| [NCT06459180](https://clinicaltrials.gov/study/NCT06459180) | A Study to Compare Sacituzumab Tirumotecan (MK-2870) Monotherapy Versus Treatment of Physician's Choice as Second-line Treatment for Participants With… | Phase 3 | Active Not Recruiting | 686 | Aichi Cancer Center ( Site 5110) • National Cancer Center Hospital East ( Site 5113) • National Hospital Organization Shikoku Cancer Center ( Site 5109) ほか 16 施設 | 2024-07-24 – 2028-06-15 |
| [NCT06619236](https://clinicaltrials.gov/study/NCT06619236) | Study to Assess the Efficacy of Rina-S Compared to Treatment of Investigator's Choice in Participants With Platinum Resistant Ovarian Cancer | Phase 3 | Active Not Recruiting | 584 | Aichi Cancer Center • Kurume University Hospital • Hokkaido Cancer Center ほか 11 施設 | 2025-02-07 – 2027-10 |
| [NCT02502266](https://clinicaltrials.gov/study/NCT02502266) | Testing the Combination of Cediranib and Olaparib in Comparison to Each Drug Alone or Other Chemotherapy in Recurrent Platinum-Resistant Ovarian Cance… | Phase 2/3 | Active Not Recruiting | 582 | Ehime University Hospital • Hokkaido University Hospital • Kagoshima City Hospital ほか 4 施設 | 2016-05-03 – 2027-03-04 |
| [NCT02481830](https://clinicaltrials.gov/study/NCT02481830) | Effectiveness Study of Nivolumab Compared to Chemotherapy in Patients With Relapsed Small-cell Lung Cancer | Phase 3 | Completed | 569 | Local Institution - 0169 • Local Institution - 0159 • Local Institution - 0196 ほか 17 施設 | 2015-09-14 – 2022-08-30 |
| [NCT06203210](https://clinicaltrials.gov/study/NCT06203210) | A Study of Ifinatamab Deruxtecan Versus Treatment of Physician's Choice in Subjects With Relapsed Small Cell Lung Cancer | Phase 3 | Recruiting | 540 | National Cancer Center Hospital • Kyushu University Hospital • Kansai Medical University Hospital ほか 10 施設 | 2024-05-21 – 2029-12-01 |
| [NCT07365241](https://clinicaltrials.gov/study/NCT07365241) | A Study to Evaluate Adverse Events and Change in Disease Activity of Intravenous ABBV-706 Versus Standard of Care in Adult Participants With Relapsed/… | Phase 3 | Recruiting | 531 | Fujita Health University Hospital /ID# 279969 • Hirosaki University Hospital /ID# 279926 • Ehime University Hospital /ID# 280105 ほか 15 施設 | 2026-07-02 – 2030-09 |
| [NCT05740566](https://clinicaltrials.gov/study/NCT05740566) | Study Comparing Tarlatamab With Standard of Care Chemotherapy in Relapsed Small Cell Lung Cancer | Phase 3 | Active Not Recruiting | 509 | National Hospital Organization Nagoya Medical Center • Aichi Cancer Center • National Cancer Center Hospital East ほか 17 施設 | 2023-05-31 – 2028-11-30 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 21 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-topotecan-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620005197 | ハイカムチン注射用１．１ｍｇ | 有効 |
| 622993001 | ハイカムチン点滴静注液１ｍｇ／１ｍＬ | 有効 |

<!-- licenses:end -->

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 従来型細胞毒性薬（トポイソメラーゼ I 阻害薬） |
| 骨髄抑制リスク | 高（骨髄抑制が主要な毒性） |
| 催吐性分類 | 中等度 |
| モニタリング項目 | CBC（分画含む）、肝腎機能 |
| 取り扱い防護 | 細胞毒性薬取り扱い規程に従う必要あり |

<!-- review:begin jp-lf-20261225-topotecan-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Topotecan のデータには医薬品コードが 2 件あり、うち有効が 2 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 注射用１．１ｍｇ | 1 |
| 規格・剤形 | 注液１ｍｇ／１ｍＬ | 1 |
| 単剤／配合剤 | 単剤 | 2 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 2 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-topotecan-1 -->

## 安全性に関する考慮事項

- **注意が必要な病態**：血小板減少、好中球減少、無顆粒球症、貧血、間質性肺疾患、肺線維症、下痢、腎機能障害（これらは添付文書の記載ではなく、関連データからの情報です）。
- **薬物相互作用**（併用時に注意）：
  - 重大：デフェリプロン、サマリウム (153Sm) レキシドロナム
  - 中等度：エリグルスタット、ロラピタント、ヨウ素 (131I) ベングアン、パリフェルミン、塩化ストロンチウム (89Sr)、イブリツモマブ チウキセタン

詳細は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
乳癌を直接検討した試験は、中止された Phase 2 試験と、効果の上乗せを示さなかった小規模 Phase 2 試験にとどまります。機序的な妥当性はありますが、臨床的な裏付けは弱い状況です。

**進める場合に必要なもの：**
- 乳癌（特にトリプルネガティブや MYC 駆動型）を対象とした、適切に設計された臨床試験データ
- 詳細な作用機序データ（MOA）
- 添付文書に基づく警告・禁忌の確認
- 骨髄抑制を中心とした安全性モニタリング計画

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Hycamtin (topotecan) prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b23b46f5-c276-47f5-8bbd-940680b3f579) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→小細胞肺癌／がん化学療法後に増悪した卵巣癌／小児悪性固形腫瘍／進行又は再発の子宮頸癌… | 訂正 | [添付文書（効能又は効果）：ハイカムチン注射用1.1mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00053055、2023年5月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00053055)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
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

**商品名**：ハイカムチン

**販売名（規格別）**：ハイカムチン注射用1.1mg、ハイカムチン点滴静注液1mg/1mL
<!-- brand-names:end -->

