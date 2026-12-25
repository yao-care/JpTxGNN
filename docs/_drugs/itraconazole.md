---
layout: default
title: Itraconazole
parent: モデル予測のみ
nav_order: 169
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-01
description: "Itraconazole：予測新適応症はニューモシスチス症 (pneumocystosis)（エビデンスレベル L5）。既存適応症：内臓真菌症、深在性皮膚真菌症、表在性皮膚真菌症（白癬、カンジダ症、癜風など）、爪白癬"
monitor_inn: "Itraconazole"
predicted_indications: ["pneumocystosis"]
---

# Itraconazole
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **1** 件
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

## イトラコナゾール：深在性・表在性真菌症からニューモシスチス症へ
{: .text-alpha }

## 一言要約

イトラコナゾールは、エルゴステロール合成を阻害する抗真菌薬で、元々スポロトリコーシス、白癬、カンジダ症などの真菌感染症に使用されていました。
TxGNN モデルは**ニューモシスチス症 (pneumocystosis)** に有効である可能性を予測していますが、この疾患に対する臨床試験はなく、文献も一般的な予防・移植感染症のレビューが中心で、イトラコナゾール固有のデータではありません。
機序面でも根拠が弱く、現時点ではモデル予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 内臓真菌症（真菌血症、呼吸器・消化器・尿路真菌症、真菌髄膜炎）、深在性皮膚真菌症（スポロトリコーシス、クロモミコーシス）、表在性皮膚真菌症（白癬、カンジダ症、癜風、マラセチア毛包炎）、爪白癬 |
| 予測新規適応症 | ニューモシスチス症 (pneumocystosis) |
| TxGNN 予測スコア | 0.9934 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 7 件／全 9 件） |
| 承認番号数 | 9 件（有効 7 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201o-itraconazole-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／抗真菌薬（エルゴステロール合成阻害薬）：スポロトリコーシス、クロモミコーシス、白癬、カンジダ症、慢性皮膚粘膜カンジダ症、癜風、爪白癬、ブラストミセス症、ヒストプラスマ症」でした。訂正：添付文書（イトリゾールカプセル50、イトラコナゾール錠50mg「日医工」）の効能・効果は「内臓真菌症（真菌血症、呼吸器・消化器・尿路真菌症、真菌髄膜炎）、深在性皮膚真菌症（スポロトリコーシス、クロモミコーシス）、表在性皮膚真菌症（白癬、カンジダ症、癜風、マラセチア毛包炎）、爪白癬」です。「抗真菌薬（エルゴステロール合成阻害薬）：スポロトリコーシス、クロモミコーシス、白癬、カンジダ症、慢性皮膚粘膜カンジダ症、癜風、爪白癬、ブラストミセス症、ヒストプラスマ症」は効能・効果ではなく薬効分類の名称（KEGG の薬効分類）です（2026-12-01 確認）。出典：[添付文書（効能または効果）：イトリゾールカプセル50（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00001445）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00001445)；[添付文書（効能または効果）：イトラコナゾール錠50mg「日医工」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00061237）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00061237)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-itraconazole-1 -->

## この予測が妥当である理由

米国 FDA が承認した Itraconazole の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「in vitro試験において、イトラコナゾールは、真菌細胞膜の必須構成成分であるエルゴステロールのチトクロムP450依存性の合成を阻害することが示されている。」英語原文："In vitro studies have demonstrated that itraconazole inhibits the cytochrome P450-dependent synthesis of ergosterol, which is a vital component of fungal cell membranes."（[DailyMed: Sporanox (itraconazole) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a4d555fa-787c-40fb-bb7d-b0d4f7318fd0)、版 2026-07-13、参照日 2026-11-19）。既知の情報によると、イトラコナゾールは真菌の CYP51（ラノステロール 14α-脱メチル化酵素）を阻害してエルゴステロール合成を妨げるトリアゾール系抗真菌薬です。既存適応症である各種真菌症では、この機序で有効性が示されています。

一方、ニューモシスチス（Pneumocystis jirovecii）は細胞膜のエルゴステロール含有量が非常に少ないため、この機序がそのまま当てはまるとは考えにくく、機序的な裏付けは弱いと言えます。

したがって、本予測はモデルによるスコアに依存しており、機序や既存適応症との関連から強く支持されるものではありません。

## 臨床試験エビデンス

現在、ニューモシスチス症に関する臨床試験の登録はありません。

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [8016481](https://pubmed.ncbi.nlm.nih.gov/8016481/) | 1993 | Review | Seminars in respiratory infections | 肺移植後の感染症の予防・診断・治療の概説 |
| [2121456](https://pubmed.ncbi.nlm.nih.gov/2121456/) | 1990 | Review | Drugs | ニューモシスチスなど全身性原虫感染症の治療と予防のまとめ |
| [21418688](https://pubmed.ncbi.nlm.nih.gov/21418688/) | 2010 | Review | BMJ Clinical Evidence | HIV 患者における日和見感染症の一次・二次予防 |
| [15250025](https://pubmed.ncbi.nlm.nih.gov/15250025/) | 2004 | Review | Clin Infect Dis | 発熱性好中球減少症の抗菌薬予防。ST 合剤がニューモシスチス肺炎予防に有効 |
| [8397916](https://pubmed.ncbi.nlm.nih.gov/8397916/) | 1993 | Review | Current clinical topics in infectious diseases | 骨髄移植患者の感染症予防と治療 |
| [21973267](https://pubmed.ncbi.nlm.nih.gov/21973267/) | 2011 | Review | Clin Pharmacokinet | 抗真菌薬などの肺上皮被覆液への移行性 |
| [11737382](https://pubmed.ncbi.nlm.nih.gov/11737382/) | 2001 | 第III相 RCT（ランダム化二重盲検試験） | HIV Medicine | HIV 感染患者でのイトラコナゾールによる深在性真菌感染の予防（ニューモシスチス症に特化した結果は抄録上確認できず） |
| [8187612](https://pubmed.ncbi.nlm.nih.gov/8187612/) | 1994 | Case series | Dtsch Med Wochenschr | AIDS における播種性ヒストプラスマ症（当初ニューモシスチス肺炎を疑い ST 合剤を投与） |

上記文献は主に一般的な予防・移植感染症のレビューで、イトラコナゾールがニューモシスチス症に有効であることを直接示すものはありません。

<!-- review:begin jp-lt-20261225-itraconazole-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Itraconazole を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT05579366](https://clinicaltrials.gov/study/NCT05579366) | Rinatabart Sesutecan (Rina-S, PRO1184, GEN1184) for Advanced Solid Tumors (GCT1184-01/ PRO1184-001) | Phase 1/2 | Recruiting | 952 | Fukushima Medical University Hospital • Gunma Prefectural Cancer Center • Sapporo Medical University Hospital ほか 6 施設 | 2022-12-07 – 2029-03 |
| [NCT05384626](https://clinicaltrials.gov/study/NCT05384626) | A Study of Neladalkib (NVL-655) in Patients With Advanced NSCLC and Other Solid Tumors Harboring ALK Rearrangement or Activating ALK Mutation (ALKOVE-… | Phase 1/2 | Recruiting | 840 | Kanagawa Cancer Center • Okayama University Hospital • Kindai University Hospital ほか 4 施設 | 2022-06-09 – 2028-01 |
| [NCT00585195](https://clinicaltrials.gov/study/NCT00585195) | A Study Of Oral PF-02341066, A C-Met/Hepatocyte Growth Factor Tyrosine Kinase Inhibitor, In Patients With Advanced Cancer | Phase 1 | Completed | 596 | Aichi cancer center central hospital • Hyogo Cancer Center • Kindai University Hospital | 2006-04-19 – 2022-01-19 |
| [NCT06400472](https://clinicaltrials.gov/study/NCT06400472) | A Study of Sofe-M in Participants With Selected Advanced Solid Tumors | Phase 1 | Recruiting | 575 | Shizuoka Cancer Center • National Cancer Center Hospital • Cancer Institute Hospital of JFCR | 2024-05-20 – 2029-06 |
| [NCT03460977](https://clinicaltrials.gov/study/NCT03460977) | A Study of Mevrometostat for Treatment of Relapsed/Refractory SCLC, Castration Resistant Prostate Cancer, and Follicular Lymphoma | Phase 1 | Recruiting | 453 | National Cancer Center Hospital East | 2018-04-17 – 2029-07-07 |
| [NCT06084481](https://clinicaltrials.gov/study/NCT06084481) | Study to Assess Adverse Events and Change in Disease Activity in Adult Participants With Select Advanced Solid Tumor Indications Receiving Intravenous… | Phase 1 | Recruiting | 325 | NHO Nagoya Medical Center /ID# 261001 • Aichi Cancer Center Hospital /ID# 256679 • National Cancer Center Hospital East /ID# 258934 ほか 4 施設 | 2023-11-09 – 2027-09 |
| [NCT02675452](https://clinicaltrials.gov/study/NCT02675452) | AMG 176 First in Human Trial in Participants With Relapsed or Refractory Multiple Myeloma and Participants With Relapsed or Refractory Acute Myeloid L… | Phase 1 | Terminated | 141 | National Hospital Organization Nagoya Medical Center • National Cancer Center Hospital East • National Hospital Organization Kyushu Cancer Center ほか 2 施設 | 2016-06-13 – 2024-05-27 |
| [NCT02875223](https://clinicaltrials.gov/study/NCT02875223) | A Safety and Efficacy Study of CC-90011 in Participants With Relapsed and/or Refractory Solid Tumors and Non-Hodgkin's Lymphomas | Phase 1 | Terminated | 75 | Local Institution - 501 • Local Institution - 502 • Local Institution - 500 | 2016-08-31 – 2024-03-25 |
| [NCT04619251](https://clinicaltrials.gov/study/NCT04619251) | A Study in Healthy Japanese Men to Test How Different Doses of BI 1323495 Are Tolerated and How Itraconazole Influences the Amount of BI 1323495 in th… | Phase 1 | Completed | 74 | SOUSEIKAI Sumida Hospital | 2020-11-13 – 2021-08-03 |
| [NCT03383692](https://clinicaltrials.gov/study/NCT03383692) | Study of DS-8201a for Participants With Advanced Solid Malignant Tumors | Phase 1 | Completed | 40 | Hokkaido Cancer Center • Hokkaido University Hospital • Kobe University Hospital ほか 4 施設 | 2018-01-12 – 2023-09-11 |
| [NCT02370615](https://clinicaltrials.gov/study/NCT02370615) | Drug-Drug Interaction Study Between TAK-272 and Itraconazole, Digoxin or Midazolam | Phase 1 | Completed | 34 | Osaka | 2015-02 – 2015-04 |
| [NCT06837142](https://clinicaltrials.gov/study/NCT06837142) | A Drug-drug Interaction Study With TS-172 in Healthy Adult Male Subjects | Phase 1 | Completed | 30 | Taisho Pharmaceutical Co., Ltd selected site | 2025-03-11 – 2025-04-30 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 13 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-itraconazole-1 -->

## 日本市販情報

現在、日本の承認には有効なものと薬価基準から削除済みのものがあります（件数はクイック概要を参照）。

<!-- review:begin jp-lic-20261117-itraconazole-1 -->

> **確認による訂正（2026-11-17）**：元の記載は「現在、日本で承認9件のうち9件が有効です。」でした。訂正：医薬品マスター（薬価基準収載品目）の 2026-11-12 全件ファイルでは、次の承認が経過措置期間満了などにより薬価基準から削除されています（622747700（廃止年月日 2026-03-31）、622747400（廃止年月日 2026-03-31））。薬価基準からの削除は承認の取消しを意味するものではなく、承認状況はこのデータでは確認できません。出典：[医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx)。

<!-- review:end jp-lic-20261117-itraconazole-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 616290177 | イトリゾールカプセル５０ ５０ｍｇ | 有効 |
| 676290177 | イトリゾールカプセル５０ ５０ｍｇ（選） | 有効 |
| 621746701 | イトラコナゾール錠１００ｍｇ「日医工」 | 有効 |
| 620007914 | イトラコナゾール錠５０ｍｇ「科研」 | 有効 |
| 621629201 | イトラコナゾールカプセル５０ｍｇ「ＳＷ」 | 有効 |

上表はデータ上の 9 件のうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-itraconazole-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Itraconazole のデータには医薬品コードが 9 件あり、うち有効が 7 件、薬価基準から削除済みが 2 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠１００ｍｇ「日医工」 | 1 |
| 規格・剤形 | 液１％「ＶＴＲＳ」 | 1 |
| 規格・剤形 | カプセル５０ ５０ｍｇ | 1 |
| 規格・剤形 | カプセル５０ ５０ｍｇ（選） | 1 |
| 規格・剤形 | 錠５０ｍｇ「科研」 | 1 |
| 規格・剤形 | カプセル５０ｍｇ「ＳＷ」 | 1 |
| 規格・剤形 | 錠５０ｍｇ「日医工」 | 1 |
| 単剤／配合剤 | 単剤 | 7 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 7 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-itraconazole-1 -->

## 安全性に関する考慮事項

- **禁忌に関する知識グラフ上の情報**（添付文書の記載ではなく、TxGNN の知識グラフに基づく）：QT延長症候群、torsades de pointes、うっ血性心不全・心筋症などの心疾患、肝疾患・薬剤性肝障害、腎機能障害、末梢神経障害、慢性閉塞性肺疾患などが挙げられています。特に心機能と肝機能への配慮が必要です。
- **薬物相互作用**（全 100 件中、主なもの）：
  - 重大（Major）：ロペラミド、トリアムシノロン、ブデソニド
  - 中等度（Moderate）：ファモチジン、ラニチジン、ラベプラゾール、オメプラゾール、シメチジン、ヒドロコルチゾン、デキサメタゾン、ベタメタゾン、アロセトロン、アプレピタント
  - 軽微（Minor）：メトホルミン、ピオグリタゾン、アムホテリシン B、クロルプロパミド

  胃酸分泌抑制薬による吸収低下や、CYP3A4 を介したステロイド・各種薬剤の血中濃度上昇に注意が必要です。

## 結論と次のステップ

**決定：Hold**

**理由：**
ニューモシスチス症に対する臨床試験はなく、文献もイトラコナゾール固有の根拠に乏しい（エビデンスレベル L5）。さらに、ニューモシスチスはエルゴステロールが乏しく、機序的な裏付けも弱いため、現時点で開発を進める根拠は不十分です。

<!-- review:begin jp-lic-20261106-itraconazole-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「さらに、ニューモシスチスはエルゴステロールが乏しく、機序的な裏付けも弱いため、現時点で開発を進める根拠は不十分です。また、日本では現在有効な承認がありません。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-itraconazole-1 -->

**進める場合に必要なもの：**
- 添付文書の警告・禁忌情報の入手と解析（現時点で未取得）
- 詳細な作用機序データ（MOA）の補完
- ニューモシスチスに対するイトラコナゾールの in vitro・動物モデルでの活性データ
- 既存の標準治療・予防薬（ST 合剤など）に対する位置づけの検討

**参考：他の予測適応症について**
今回の候補の中では、**ペニシリウム症（タラロミセス・マルネッフェイ感染症）**が最も有望です（エビデンスレベル L3、Proceed with Guardrails）。HIV 患者での軽症例や維持・二次予防での使用を支持する観察研究とレビューがあります。進める場合は、抗レトロウイルス薬との CYP3A4 相互作用、血中濃度、肝機能のモニタリングが必要です。クリプトコックス髄膜炎（L3）は CNS 移行性が限られ、主に地固めや維持療法での位置づけにとどまります。なお、ハンセン病は細菌性疾患で機序が成立せず、予測は誤対応の可能性が高いと考えられます。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「また、日本では現在有効な承認がありません」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-17 | 訂正：承認の件数・状態を医薬品マスターの最新収載状況に合わせました | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Sporanox (itraconazole) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a4d555fa-787c-40fb-bb7d-b0d4f7318fd0) |
| 2026-12-01 | クイック概要「既存適応症」：抗真菌薬（エルゴステロール合成阻害薬）：スポロトリコーシス、クロモミコーシス、白…→内臓真菌症（真菌血症、呼吸器・消化器・尿路真菌症、真菌髄膜炎）、深在性皮膚真菌症… | 訂正 | [添付文書（効能または効果）：イトリゾールカプセル50（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00001445）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00001445)；[添付文書（効能または効果）：イトラコナゾール錠50mg「日医工」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00061237）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00061237)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：抗真菌薬（エルゴステロール合成阻害薬）：スポロトリコーシス、クロモミコーシス、白…→内臓真菌症、深在性皮膚真菌症、表在性皮膚真菌症（白癬、カンジダ症、癜風など）、爪… | 訂正 | [添付文書（効能または効果）：イトリゾールカプセル50（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00001445）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00001445)；[添付文書（効能または効果）：イトラコナゾール錠50mg「日医工」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00061237）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00061237)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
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

**商品名**：イトリゾール

**販売名（規格別）**：イトラコナゾール50mgカプセル、イトラコナゾール50mg錠、イトラコナゾールカプセル50mg、イトラコナゾール内用液1%、イトラコナゾール錠100mg、イトラコナゾール錠50mg、イトリゾールカプセル50 50mg
<!-- brand-names:end -->

