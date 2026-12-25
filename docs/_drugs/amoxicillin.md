---
layout: default
title: Amoxicillin
parent: モデル予測のみ
nav_order: 25
evidence_level: L5
indication_count: 8
monitor_inn: "Amoxicillin"
predicted_indications: ["polyclonal hyperviscosity syndrome", "hyperamylasemia", "congenital analbuminemia", "blood group incompatibility", "premalignant hematological system disease", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy", "septicemic plague"]
last_modified_at: 2026-11-24
description: "Amoxicillin：予測新適応症はポリクローナル高粘稠度症候群 (polyclonal hyperviscosity syndrome)（エビデンスレベル L5）。既存適応症：淋菌感染症、梅毒、歯周組織炎、猩紅熱、ヘリコバクター・ピロリ感染症"
---

# Amoxicillin
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **8** 件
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

## アモキシシリン：細菌感染症から多クローン性高粘稠度症候群へ
{: .text-alpha }

## 一言要約

アモキシシリンはβ-ラクタム系の抗生物質（細胞壁合成阻害薬）で、日本では淋菌感染症、梅毒、歯周組織炎、猩紅熱、ヘリコバクター・ピロリ感染症などの治療に使用されています。
TxGNN モデルは**ポリクローナル高粘稠度症候群 (polyclonal hyperviscosity syndrome)** に有効である可能性を予測していますが、この疾患を直接検討した臨床試験・文献はなく、**モデル予測のみ**の段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 淋菌感染症、梅毒、歯周組織炎、猩紅熱、ヘリコバクター・ピロリ感染症 |
| 予測新規適応症 | ポリクローナル高粘稠度症候群 (polyclonal hyperviscosity syndrome) |
| TxGNN 予測スコア | 0.9963 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 14 件／全 16 件） |
| 承認番号数 | 16 件（有効 14 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Amoxicillin の添付文書（Prescribing Information）の「Mechanism of Action」および「Microbiology」の項によると（非公式訳）、「アモキシシリンは抗菌薬である。[…] アモキシシリンは、活発な増殖期にある感受性菌に対してペニシリンと同様の殺菌作用を示す。細胞壁生合成を阻害することにより作用し、細菌を死滅させる。」英語原文："Amoxicillin is an antibacterial drug. […] Amoxicillin is similar to penicillin in its bactericidal action against susceptible bacteria during the stage of active multiplication. It acts through the inhibition of cell wall biosynthesis that leads to the death of the bacteria."（[DailyMed: amoxicillin prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=98e9274c-c02e-44d9-8cc5-17536ef03a77)、版 2026-11-13、参照日 2026-11-19）。既知の情報によると、アモキシシリンはβ-ラクタム系抗生物質で、細菌の細胞壁合成を阻害して抗菌作用を示します。

一方、多クローン性高粘稠度症候群は、免疫グロブリンが過剰に増えることで血液の粘度が上がる病態です。細菌感染が原因ではないため、アモキシシリンの抗菌作用との機序的な接点は見当たりません。この予測のスコアはTxGNNモデル(ディープラーニング)によるもので、関連する疾患間でモデルが学習した類似性を反映している可能性があり、生物学的な根拠ではありません。臨床的・文献的な裏付けもありません。

なお、今回のデータでは他の予測候補（モノクローナル ガンマグロブリン血症、敗血症性ペストなど）にも文献や試験が見られますが、いずれも本疾患とは別の疾患に関するもので、本疾患の根拠にはなりません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

<!-- review:begin jp-lt-20261225-amoxicillin-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Amoxicillin を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT02735707](https://clinicaltrials.gov/study/NCT02735707) | Randomized, Embedded, Multifactorial Adaptive Platform Trial for Community- Acquired Pneumonia | Phase 3 | Recruiting | 20000 | St Marianna University School of Medicine • Yokohama City University Hospital • St. Marianna University Yokohama City Seibu Hospital ほか 7 施設 | 2016-04-11 – 2029-02 |
| [NCT01505127](https://clinicaltrials.gov/study/NCT01505127) | Efficacy of TAK-438, Amoxicillin and Clarithromycin in the First Line Eradication of H. Pylori | Phase 3 | Completed | 650 | Abiko-shi • Kashiwa-shi • Fukui-shi ほか 32 施設 | 2012-01 – 2013-06 |
| [NCT00149084](https://clinicaltrials.gov/study/NCT00149084) | Tailored Treatment of H. Pylori Infection Based Polymorphisms of CYP2C19 and 23S rRNA of H. Pylori | Phase 3 | Unknown | 296 | Hamamatsu University School of Medicine | 2003-04 |
| [NCT02827942](https://clinicaltrials.gov/study/NCT02827942) | Comparison of Vonoprazan-based Dual and Triple Therapies for H. Pylori Eradication | Phase 3 | Completed | 112 | Hamamatsu University School of Medicine | 2016-07-01 – 2019-03-31 |
| [NCT01934231](https://clinicaltrials.gov/study/NCT01934231) | Study to Assess the Efficacy and Safety of Potassium Clavulanate/Amoxicillin in Children With Acute Bacterial Rhinosinusitis | Phase 3 | Completed | 27 | GSK Investigational Site | 2013-08-30 – 2013-11-07 |
| [NCT00197418](https://clinicaltrials.gov/study/NCT00197418) | Second Line Therapy for the Cure of Helicobacter Pylori (H. Pylori) Infection | Phase 2/3 | Unknown | – | Hamamatsu University School of Medicine | 2003-08 |
| [NCT07913347](https://clinicaltrials.gov/study/NCT07913347) | Safety, Dosage, and Microbiome Engraftment Study of MGT-006 for Ulcerative Colitis (ROOT Study) | Phase 1/2 | Recruiting | 54 | Fukuoka University Hospital • Sapporo Medical University Hospital • Kawasaki Medical School Hospital ほか 6 施設 | 2026-07-09 – 2028-09-30 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 7 件のうち 7 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-amoxicillin-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 616130132 | サワシリン錠２５０ ２５０ｍｇ | 有効 |
| 620006920 | サワシリン細粒１０％ １００ｍｇ | 有効 |
| 622066602 | アモキシシリン細粒１０％「ＴＣＫ」 １００ｍｇ | 有効 |
| 621073001 | ワイドシリン細粒２０％ ２００ｍｇ | 有効 |
| 622066502 | アモキシシリンカプセル１２５ｍｇ「ＴＣＫ」 | 有効 |

上表はデータ上の 16 件のうち 5 件です。

<!-- licenses:end -->

本ページのデータ上の承認は単剤で、有効なものと薬価基準から削除済みのものがあります（件数はクイック概要を参照）。このほか、クラブラン酸との配合剤（オーグメンチン配合錠、クラバモックス小児用配合ドライシロップ）や、ボノプラザン等との組合せ製剤（ボノサップパック、ボノピオンパック）も薬価基準に収載されています。

<!-- review:begin jp-lic-20261117-amoxicillin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「承認は合計 15 件で、すべて単剤、有効な承認です。」でした。訂正：医薬品マスター（薬価基準収載品目）の 2026-11-12 全件ファイルでは、次の承認が経過措置期間満了などにより薬価基準から削除されています（622899900（廃止年月日 2026-03-31）、622745300（廃止年月日 2026-03-31））。薬価基準からの削除は承認の取消しを意味するものではなく、承認状況はこのデータでは確認できません。また同ファイルにはアモキシシリンを含む配合剤（オーグメンチン配合錠 621116201・621116301、クラバモックス小児用配合ドライシロップ 621709001）と組合せ製剤（ボノサップパック 622485401・622485501、ボノピオンパック 622485601）が収載されており、「単剤のみ」は日本の承認全体には当てはまらないため改めました（2026-12-01 確認）。出典：[医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx)。

<!-- review:end jp-lic-20261117-amoxicillin-1 -->

<!-- review:begin jp-lf-20261225-amoxicillin-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Amoxicillin のデータには医薬品コードが 16 件あり、うち有効が 14 件、薬価基準から削除済みが 2 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 細粒１０％ １００ｍｇ | 2 |
| 規格・剤形 | 錠２５０ ２５０ｍｇ | 1 |
| 規格・剤形 | 細粒１０％「ＴＣＫ」 １００ｍｇ | 1 |
| 規格・剤形 | 細粒２０％ ２００ｍｇ | 1 |
| 規格・剤形 | カプセル１２５ｍｇ「ＴＣＫ」 | 1 |
| 規格・剤形 | 細粒２０％「ＴＣＫ」 ２００ｍｇ | 1 |
| 規格・剤形 | カプセル１２５ｍｇ「トーワ」 | 1 |
| 規格・剤形 | カプセル１２５ｍｇ「日医工」 | 1 |
| 規格・剤形 | ほか 5 種類 | 5 |
| 単剤／配合剤 | 単剤 | 14 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 14 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-amoxicillin-1 -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連疾患**（添付文書の記載ではなく、知識グラフの関係です）：QT延長症候群、トルサード・ド・ポワンツ、心室頻拍、肝不全・肝疾患・胆汁うっ滞、ポルフィリン症、腎疾患、クロストリジオイデス・ディフィシル大腸炎、重症筋無力症、骨粗鬆症・骨折、伝染性単核球症など。
- **薬物相互作用**（全 100 件中の一部）：
  - 重大（Major）：メトトレキサート、コレラ生ワクチン（Vibrio cholerae CVD 103-HgR 株）
  - 中等度（Moderate）：ドキシサイクリン、ミノサイクリン、エチニルエストラジオール、エストラジオール、ミコフェノール酸モフェチル、エンテカビルなど
  - 軽微（Minor）：アロプリノール、アジスロマイシン、クラリスロマイシン、エリスロマイシンなど

詳細は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
本疾患を直接検討した臨床試験・文献はなく、機序的な根拠もないため、モデル予測のみ（L5）の段階です。現時点で開発を進める根拠はありません。

**進める場合に必要なもの：**
- 添付文書（PMDA）の警告・禁忌情報の取得
- 詳細な作用機序データ（DrugBank）の確認
- 本疾患との機序的関連を示す前臨床データ、または臨床的な報告の収集

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-12-01 | 「承認は合計 15 件で、すべて単剤、有効な承認です。」→本ページのデータ上の承認は単剤で、有効なものと薬価基準から削除済みのものがあります（件数はクイック概 | 訂正（2026-12-01 改訂、旧版は記録に保存） | [医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: amoxicillin prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=98e9274c-c02e-44d9-8cc5-17536ef03a77) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 14 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 7 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：サワシリン、ワイドシリン

**販売名（規格別）**：アモキシシリン125mgカプセル、アモキシシリン250mgカプセル、アモキシシリンカプセル125mg、アモキシシリンカプセル250mg、アモキシシリン細粒10% 100mg、アモキシシリン細粒20% 200mg、サワシリンカプセル125 125mg、サワシリンカプセル250 250mg、サワシリン細粒10% 100mg、サワシリン錠250 250mg、ワイドシリン細粒20% 200mg
<!-- brand-names:end -->

