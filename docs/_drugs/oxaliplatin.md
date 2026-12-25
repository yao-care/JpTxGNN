---
layout: default
title: Oxaliplatin
parent: 中エビデンスレベル
nav_order: 230
evidence_level: L3
indication_count: 4
monitor_inn: "Oxaliplatin"
predicted_indications: ["malignant pleural mesothelioma", "malignant epithelioid mesothelioma", "sarcomatoid mesothelioma", "malignant visceral pleura tumor"]
last_modified_at: 2026-12-01
description: "Oxaliplatin：予測新適応症は悪性胸膜中皮腫 (malignant pleural mesothelioma)（エビデンスレベル L3）。薬価基準の品目：26 件（現在収載 24 件）"
---

# Oxaliplatin
{: .fs-9 }

エビデンスレベル: **L3** | 予測適応症: **4** 件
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

## Oxaliplatin: 悪性胸膜中皮腫 (malignant pleural mesothelioma)
{: .text-alpha }

## 一言要約

オキサリプラチンは白金系の抗がん剤で、元々は結腸癌（転移性）の治療に使用されていました。
TxGNN モデルは**悪性胸膜中皮腫 (Malignant Pleural Mesothelioma)** に有効である可能性を予測しており、
現在 **3 件の臨床試験**（うち直接関連が高いのは 2 件）と **20 編の文献**がこの方向性に関連しています。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 治癒切除不能な進行・再発の結腸・直腸癌／結腸癌における術後補助療法／治癒切除不能な膵癌／胃癌／小腸癌 |
| 予測新規適応症 | 悪性胸膜中皮腫 (malignant pleural mesothelioma) |
| TxGNN 予測スコア | 0.9968 |
| エビデンスレベル | L3 |
| 日本市販状況 | 販売中（有効な承認 24 件／全 26 件） |
| 承認番号数 | 26 件（有効 24 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-oxaliplatin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（エルプラット点滴静注液50mg）の効能又は効果は「治癒切除不能な進行・再発の結腸・直腸癌／結腸癌における術後補助療法／治癒切除不能な膵癌／胃癌／小腸癌」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：エルプラット点滴静注液50mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00061271、2025年9月 改訂（第6版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00061271)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-oxaliplatin-1 -->

※エビデンスレベルは、判定ルールに基づき L3 としました。完了した RCT はなく、第 II 相の単群試験と観察研究・レビューが中心です。データ上のスコアリングは L2 ですが、完了した Phase 2/3 の RCT は確認できないため、より保守的に判定しています。

## この予測が妥当である理由

米国 FDA が承認した Oxaliplatin の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「オキサリプラチンは生理的溶液中で、不安定なオキサラート配位子の置換により、非酵素的に活性誘導体へと変換される。モノアクオDACH白金及びジアクオDACH白金を含む数種の一過性の反応性分子種が生成され、これらは高分子と共有結合する。」英語原文："Oxaliplatin undergoes nonenzymatic conversion in physiologic solutions to active derivatives via displacement of the labile oxalate ligand. Several transient reactive species are formed, including monoaquo and diaquo DACH platinum, which covalently bind with macromolecules."（[DailyMed: oxaliplatin prescribing information, Gland Pharma Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a6f89dc3-a594-4b5b-8728-272e20c1ecb5)、版 2026-08-24、参照日 2026-11-19）。既知の情報によると、オキサリプラチンは第三世代の白金系抗がん剤で、DNA 付加体と架橋を形成し、複製と転写を阻害してアポトーシスを誘導します。

結腸癌と中皮腫は組織型こそ異なりますが、どちらも白金系薬剤を含む化学療法に反応しうる腫瘍です。中皮腫は白金感受性があるとされ、オキサリプラチンをゲムシタビン、ラルチトレキセド、ビノレルビンなどと併用した第 II 相試験で活性が報告されています。

ただし、第 III 相試験やランダム化試験のデータはなく、ラルチトレキセド併用の二次治療で奏効が得られなかった報告（PMID 15893013）もあります。有効性は併用レジメンや治療ラインによって異なる可能性があります。

## 臨床試験エビデンス

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT00859469](https://clinicaltrials.gov/study/NCT00859469) | Phase 2 | 完了 | 29 | 悪性胸膜・腹膜中皮腫の一次・二次治療におけるオキサリプラチン＋ゲムシタビンの奏効率を評価 |
| [NCT00996385](https://clinicaltrials.gov/study/NCT00996385) | Phase 2 | 不明 | 29 | 前治療のある胸膜・腹膜中皮腫でボルテゾミブ＋オキサリプラチンを評価（最大 6 サイクル） |
| [NCT07532902](https://clinicaltrials.gov/study/NCT07532902) | Phase 1 | 募集中 | 60 | MTAP 欠失固形がんで BMS-986504 を標準治療と併用。オキサリプラチンは背景治療の可能性があり、間接的な証拠 |

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [12525529](https://pubmed.ncbi.nlm.nih.gov/12525529/) | 2003 | 第 II 相試験 | J Clin Oncol | ラルチトレキセド＋オキサリプラチンが悪性中皮腫で活性のあるレジメンであることを報告（70 例） |
| [14609447](https://pubmed.ncbi.nlm.nih.gov/14609447/) | 2003 | Cohort | Clin Lung Cancer | ゲムシタビン＋オキサリプラチンの多施設第 II 相試験（25 例） |
| [15639727](https://pubmed.ncbi.nlm.nih.gov/15639727/) | 2005 | Cohort | Lung Cancer | ビノレルビン＋オキサリプラチンの一次治療における第 II 相試験 |
| [19091133](https://pubmed.ncbi.nlm.nih.gov/19091133/) | 2008 | Cohort | J Occup Med Toxicol | ペメトレキセド既治療例でのゲムシタビン＋オキサリプラチンの観察研究 |
| [15893013](https://pubmed.ncbi.nlm.nih.gov/15893013/) | 2005 | 第 II 相試験 | Lung Cancer | ラルチトレキセド＋オキサリプラチンの二次治療では客観的奏効なし（14 例） |
| [11989592](https://pubmed.ncbi.nlm.nih.gov/11989592/) | 2001 | Cohort | Tumori | 切除不能な胸膜中皮腫でのオキサリプラチン＋ラルチトレキセドのパイロット試験 |
| [12610498](https://pubmed.ncbi.nlm.nih.gov/12610498/) | 2003 | Review | Br J Cancer | 中皮腫化学療法のレビュー。奏率 30% 超は従来の細胞毒性薬では稀 |
| [15261443](https://pubmed.ncbi.nlm.nih.gov/15261443/) | 2004 | Review | Lung Cancer | 中皮腫化学療法の第 II～III 相試験のレビュー |
| [31455014](https://pubmed.ncbi.nlm.nih.gov/31455014/) | 2019 | 基礎研究 | Int J Mol Sci | オキサリプラチンなどが免疫チェックポイント発現に与える影響を検討 |
| [10936465](https://pubmed.ncbi.nlm.nih.gov/10936465/) | 2000 | Review | Crit Rev Oncol Hematol | オキサリプラチンの臨床活性のレビュー |

<!-- review:begin jp-lt-20261225-oxaliplatin-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Oxaliplatin を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT07431281](https://clinicaltrials.gov/study/NCT07431281) | Sonesitatug Vedotin in Combination With Capecitabine With or Without Rilvegostomig in Participants With Advanced or Metastatic Gastric, Gastroesophage… | Phase 3 | Recruiting | 2130 | Research Site | 2026-02-03 – 2031-10-27 |
| [NCT02872116](https://clinicaltrials.gov/study/NCT02872116) | Efficacy Study of Nivolumab Plus Ipilimumab or Nivolumab Plus Chemotherapy Against Chemotherapy in Stomach Cancer or Stomach/Esophagus Junction Cancer | Phase 3 | Completed | 2031 | Local Institution - 0130 • Local Institution - 0128 • Local Institution - 0125 ほか 7 施設 | 2016-10-12 – 2024-06-06 |
| [NCT03675737](https://clinicaltrials.gov/study/NCT03675737) | Pembrolizumab (MK-3475) Plus Chemotherapy Versus Placebo Plus Chemotherapy in Participants Gastric or Gastroesophageal Junction (GEJ) Adenocarcinoma (… | Phase 3 | Completed | 1579 | Aichi Cancer Center Hospital ( Site 2619) • National Cancer Center Hospital East ( Site 2617) • Hyogo Cancer Center ( Site 2604) ほか 17 施設 | 2018-11-08 – 2025-03-03 |
| [NCT05568095](https://clinicaltrials.gov/study/NCT05568095) | A Clinical Trial of a New Combination Treatment, Domvanalimab and Zimberelimab, Plus Chemotherapy, for People With an Upper Gastrointestinal Tract Can… | Phase 3 | Completed | 1040 | Research Site | 2022-11-21 – 2026-08-28 |
| [NCT03221426](https://clinicaltrials.gov/study/NCT03221426) | Study of Pembrolizumab (MK-3475) Plus Chemotherapy Versus Placebo Plus Chemotherapy in Participants With Gastric or Gastroesophageal Junction (GEJ) Ad… | Phase 3 | Completed | 1007 | Aichi Cancer Center Hospital ( Site 0165) • National Cancer Center Hospital East ( Site 0178) • National Hospital Organization Shikoku Cancer Center ( Site 0186) ほか 27 施設 | 2017-10-09 – 2025-04-23 |
| [NCT06662786](https://clinicaltrials.gov/study/NCT06662786) | A Study of Amivantamab and mFOLFOX6 or FOLFIRI Versus Cetuximab and mFOLFOX6 or FOLFIRI as First-line Treatment in Participants With KRAS/NRAS and BRA… | Phase 3 | Recruiting | 1000 | Chiba Cancer Center • National Cancer Center Hospital • National Cancer Center Hospital East ほか 6 施設 | 2024-10-18 – 2032-01-20 |
| [NCT03777657](https://clinicaltrials.gov/study/NCT03777657) | Tislelizumab in Combination With Chemotherapy as First-Line Treatment in Adults With Inoperable, Locally Advanced or Metastatic Gastric, or Gastroesop… | Phase 3 | Completed | 997 | Chiba Cancer Center • Tesshokai Kameda General Hospital • Nho Shikoku Cancer Center ほか 20 施設 | 2018-12-13 – 2024-08-27 |
| [NCT05152147](https://clinicaltrials.gov/study/NCT05152147) | A Study of Zanidatamab in Combination With Chemotherapy Plus or Minus Tislelizumab in Patients With HER2-positive Advanced or Metastatic Gastric and E… | Phase 3 | Active Not Recruiting | 920 | Chiba Cancer Center • National Cancer Center Hospital East • Gifu University Hospital ほか 19 施設 | 2021-12-02 – 2027-09-30 |
| [NCT07490301](https://clinicaltrials.gov/study/NCT07490301) | A Study to Assess Intravenous (IV) Telisotuzumab Adizutecan in Combination With Fluorouracil, Folinic Acid, and Oxaliplatin (FOLFOX) Compared to Stand… | Phase 2/3 | Recruiting | 900 | The Cancer Institute Hospital Of Japanese Foundation for Cancer Research /ID# 280140 | 2026-04-30 – 2031-06 |
| [NCT04662710](https://clinicaltrials.gov/study/NCT04662710) | Efficacy and Safety of Lenvatinib (E7080/MK-7902) Plus Pembrolizumab (MK-3475) Plus Chemotherapy in Participants With Advanced/Metastatic Gastroesopha… | Phase 3 | Completed | 895 | Aichi Cancer Center Hospital ( Site 2603) • National Cancer Center Hospital East ( Site 2601) • National Hospital Organization Shikoku Cancer Center ( Site 2610) ほか 13 施設 | 2020-12-30 – 2026-03-30 |
| [NCT04949256](https://clinicaltrials.gov/study/NCT04949256) | Efficacy and Safety of Pembrolizumab (MK-3475) Plus Lenvatinib (E7080/MK-7902) Plus Chemotherapy in Participants With Metastatic Esophageal Carcinoma… | Phase 3 | Terminated | 863 | Aichi Cancer Center Hospital ( Site 9006) • Chiba Cancer Center ( Site 9023) • National Cancer Center Hospital East ( Site 9002) ほか 24 施設 | 2021-07-28 – 2026-05-20 |
| [NCT04607421](https://clinicaltrials.gov/study/NCT04607421) | A Study of Encorafenib Plus Cetuximab With or Without Chemotherapy in People With Previously Untreated Metastatic Colorectal Cancer | Phase 3 | Active Not Recruiting | 841 | Chiba cancer center • National Cancer Center Hospital East • Hokkaido University Hospital ほか 16 施設 | 2020-12-21 – 2027-07-29 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 94 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-oxaliplatin-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 621932301 | エルプラット点滴静注液１００ｍｇ ２０ｍＬ | 有効 |
| 671932301 | エルプラット点滴静注液１００ｍｇ ２０ｍＬ（選） | 薬価削除（2026-03-31） |
| 672189401 | エルプラット点滴静注液２００ｍｇ ４０ｍＬ（選） | 有効 |
| 621932201 | エルプラット点滴静注液５０ｍｇ １０ｍＬ | 有効 |
| 622189401 | エルプラット点滴静注液２００ｍｇ ４０ｍＬ | 有効 |

上表はデータ上の 26 件のうち 5 件です。

<!-- licenses:end -->

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 従来型細胞毒性薬（白金系アルキル化様薬） |
| 骨髄抑制リスク | 中等度（一般的な白金系薬剤の特性に基づく） |
| 催吐性分類 | 中等度 |
| モニタリング項目 | CBC（分画含む）、肝腎機能、電解質、末梢神経症状 |
| 取り扱い防護 | 細胞毒性薬取り扱い規程に従う必要あり |

詳細は添付文書の警告および注意事項を参照してください。

<!-- review:begin jp-lf-20261225-oxaliplatin-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Oxaliplatin のデータには医薬品コードが 26 件あり、うち有効が 24 件、薬価基準から削除済みが 2 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 注射液 | 2 |
| 規格・剤形 | 注液１００ｍｇ ２０ｍＬ | 1 |
| 規格・剤形 | 注液２００ｍｇ ４０ｍＬ（選） | 1 |
| 規格・剤形 | 注液５０ｍｇ １０ｍＬ | 1 |
| 規格・剤形 | 注液２００ｍｇ ４０ｍＬ | 1 |
| 規格・剤形 | 注液５０ｍｇ「ＤＳＥＰ」 １０ｍＬ | 1 |
| 規格・剤形 | 注液１００ｍｇ「ＤＳＥＰ」 ２０ｍＬ | 1 |
| 規格・剤形 | 注５０ｍｇ「トーワ」 １０ｍＬ | 1 |
| 規格・剤形 | ほか 15 種類 | 15 |
| 単剤／配合剤 | 単剤 | 24 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 24 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-oxaliplatin-1 -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連疾患**（添付文書の記載ではありません）：腎疾患、肝疾患、胆嚢疾患、末梢神経系疾患・末梢神経障害、間質性肺疾患、肺線維症
- **薬物相互作用**：100 件の相互作用が登録されています。
  - **Major**：ドラセトロン
  - **Moderate**：パロノセトロン、ファモチジン、アムホテリシン B、ロペラミド、メサラジン、バルサラジド、メトロニダゾール、クラリスロマイシン、バンコマイシン、カナマイシン、レボフロキサシン、ナルトレキソン、各種下剤（ビサコジル、ラクツロースなど）

添付文書の警告・禁忌は今回のデータに含まれていないため、必ず添付文書を確認してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 中皮腫に対する第 II 相試験や観察研究は複数ありますが、完了したランダム化比較試験や第 III 相試験はなく、既存の標準治療と比べた優位性は示されていません。

<!-- review:begin jp-lic-20261106-oxaliplatin-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「中皮腫に対する第 II 相試験や観察研究は複数ありますが、完了したランダム化比較試験や第 III 相試験はなく、既存の標準治療と比べた優位性は示されていません。／日本ではすべての承認が取消となっており、添付文書の警告・禁忌データも未確認のため、安全性評価に進める状態ではありません。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-oxaliplatin-1 -->

**進める場合に必要なもの：**
- 添付文書（PMDA）の警告・禁忌情報の取得
- 作用機序（MOA）データの補充（DrugBank など）
- 現在の標準治療（ペメトレキセド＋白金製剤など）と比較した位置づけの整理
- 比較試験または大規模な後ろ向き研究によるエビデンス補強
- 日本での供給状況・承認状況の再確認

なお、組織型別の予測（類上皮型中皮腫、肉腫型中皮腫、悪性臓側胸膜腫瘍）は、組織型特異的なデータが乏しく（腹膜腔内化学療法の報告が中心）、現時点では研究課題または保留の段階です。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本ではすべての承認が取消となっており、添付文書の警告・禁忌データも未確認のため、安全性評価に進める状態ではありません」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-17 | 表：671932301 は有効ではなく薬価基準から削除済み | プログラム生成の承認情報表に置き換え（元の対応：訂正） | [医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: oxaliplatin prescribing information, Gland Pharma Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a6f89dc3-a594-4b5b-8728-272e20c1ecb5) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→治癒切除不能な進行・再発の結腸・直腸癌／結腸癌における術後補助療法／治癒切除不能な膵癌／胃… | 訂正 | [添付文書（効能又は効果）：エルプラット点滴静注液50mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00061271、2025年9月 改訂（第6版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00061271)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 24 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 12 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：エルプラット

**販売名（規格別）**：エルプラット点滴静注液100mg 20mL、エルプラット点滴静注液200mg 40mL、エルプラット点滴静注液50mg 10mL
<!-- brand-names:end -->

