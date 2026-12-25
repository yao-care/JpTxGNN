---
layout: default
title: Carfilzomib
parent: モデル予測のみ
nav_order: 61
evidence_level: L5
indication_count: 5
monitor_inn: "Carfilzomib"
predicted_indications: ["CMM7", "pediatric leptomeningeal melanoma", "epithelioid cell uveal melanoma", "vulvar melanoma (disease)", "melanoma"]
last_modified_at: 2026-11-24
description: "Carfilzomib：予測新適応症はCMM7（エビデンスレベル L5）。既存適応症：形質細胞性骨髄腫（多発性骨髄腫）"
---

# Carfilzomib
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **5** 件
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

## カルフィルゾミブ：多発性骨髄腫から CMM7 へ
{: .text-alpha }

## 一言要約

カルフィルゾミブは不可逆的プロテアソーム阻害薬で、元々形質細胞性骨髄腫（多発性骨髄腫）の治療に使用されていました。
TxGNN モデルは **CMM7** に有効である可能性を予測しています（スコア上位 5 件には各種メラノーマも含まれます）。
ただし、臨床試験は **0 件**、文献は予測上位のうちメラノーマで **4 編**（いずれも in vitro／計算研究）のみで、現時点ではモデル予測の段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 形質細胞性骨髄腫（多発性骨髄腫） |
| 予測新規適応症 | CMM7 |
| TxGNN 予測スコア | 0.9937 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 2 件／全 2 件） |
| 承認番号数 | 2 件（有効 2 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Carfilzomib の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「カルフィルゾミブはテトラペプチドエポキシケトン系プロテアソーム阻害薬であり、26Sプロテアソーム内のタンパク質分解コア粒子である20SプロテアソームのN末端スレオニン含有活性部位に不可逆的に結合する。カルフィルゾミブは、in vitroにおいて固形腫瘍細胞及び血液腫瘍細胞に対して増殖抑制作用及びアポトーシス促進作用を示した。」英語原文："Carfilzomib is a tetrapeptide epoxyketone proteasome inhibitor that irreversibly binds to the N-terminal threonine-containing active sites of the 20S proteasome, the proteolytic core particle within the 26S proteasome. Carfilzomib had antiproliferative and proapoptotic activities in vitro in solid and hematologic tumor cells."（[DailyMed: Kyprolis (carfilzomib) prescribing information, Onyx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ea66eb30-e665-4693-99a1-a9d3b4bbe2d6)、版 2025-06-18、参照日 2026-11-19）。既知の情報によると、カルフィルゾミブは不可逆的プロテアソーム阻害薬であり、多発性骨髄腫での使用が知られています。プロテアソーム阻害は腫瘍細胞の生存経路を妨げるため、他の腫瘍にも理論上は適用可能です。

ただし、CMM7 に対して機序的な関連を裏付ける具体的な根拠は、今回のデータにはありません。高い予測スコアはモデル上の予測にとどまります。

参考として、予測上位には次の疾患も挙がっています。

| 順位 | 疾患 | スコア | エビデンスレベル |
|------|------|--------|----------------|
| 2 | 小児軟髄膜メラノーマ | 0.9930 | L5 |
| 3 | 類上皮細胞型ぶどう膜メラノーマ | 0.9923 | L5 |
| 4 | 外陰部メラノーマ | 0.9919 | L5 |
| 5 | メラノーマ | 0.9903 | L4 |

メラノーマ全般については、ボルテゾミブとの併用で B16-F1 メラノーマ細胞のアポトーシスが増強されたという前臨床報告があり、プロテアソーム阻害が腫瘍細胞の生存を妨げる可能性が示唆されます。ただし、臨床試験はありません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

CMM7 に関する文献はありません。以下は、予測第 5 位のメラノーマに関する文献です（いずれも前臨床または計算研究）。

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [33671902](https://pubmed.ncbi.nlm.nih.gov/33671902/) | 2021 | In vitro | Biology | カルフィルゾミブとボルテゾミブの併用が B16-F1 メラノーマ細胞でカスパーゼ活性化を伴うアポトーシスを増強 |
| [36134605](https://pubmed.ncbi.nlm.nih.gov/36134605/) | 2023 | In vitro（計算） | J Biomol Struct Dyn | 複数のがん種を対象とした、キナーゼ標的に対するドッキングと動的シミュレーションによる再利用研究 |
| [31540997](https://pubmed.ncbi.nlm.nih.gov/31540997/) | 2019 | In vitro | Mol Cancer Res | ZFAND2A（AIRAP）がメラノーマの細胞生存を調節し、E3 リガーゼ cIAP2 が関与 |
| [27016342](https://pubmed.ncbi.nlm.nih.gov/27016342/) | 2016 | In vitro | Matrix Biol | ボルテゾミブやカルフィルゾミブが NF-κB 経路を介してヘパラナーゼ発現を誘導し、腫瘍の悪性化に関与する可能性 |

<!-- review:begin jp-lt-20261225-carfilzomib-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Carfilzomib を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT03416374](https://clinicaltrials.gov/study/NCT03416374) | A Study to Evaluate the Efficacy and Safety of Ixazomib in Combination With Lenalidomide and Dexamethasone in Patients With Relapsed and/or Refractory… | Phase 4 | Completed | 45 | Kameda Medical Center • The Jikei University Kashiwa Hospital • Ogaki Municipal Hospital ほか 20 施設 | 2018-02-18 – 2021-05-28 |
| [NCT01818752](https://clinicaltrials.gov/study/NCT01818752) | Phase 3 Study of Carfilzomib, Melphalan, Prednisone vs Bortezomib, Melphalan, Prednisone in Newly Diagnosed Multiple Myeloma | Phase 3 | Completed | 955 | Nagoya City University Hospital • Toyohashi Municipal Hospital • Kyushu University Hospital ほか 13 施設 | 2013-07-08 – 2016-11-04 |
| [NCT01568866](https://clinicaltrials.gov/study/NCT01568866) | Phase 3 Study With Carfilzomib and Dexamethasone Versus Bortezomib and Dexamethasone for Relapsed Multiple Myeloma Patients | Phase 3 | Completed | 929 | Nagoya City University Hospital • Toyohashi Municipal Hospital • National Hospital Organization Kyushu Cancer Center ほか 21 施設 | 2012-06-20 – 2018-02-05 |
| [NCT07222761](https://clinicaltrials.gov/study/NCT07222761) | A Study to Compare Linvoseltamab Monotherapy and Linvoseltamab + Carfilzomib Combination Therapy With Standard-of-Care Combination Regimens in Adult P… | Phase 3 | Recruiting | 915 | Nagoya City University Hospital • Gunma University Hospital • Sapporo City General Hospital ほか 4 施設 | 2026-01-02 – 2034-08-23 |
| [NCT05572515](https://clinicaltrials.gov/study/NCT05572515) | A Study Comparing Teclistamab Monotherapy Versus Pomalidomide, Bortezomib, Dexamethasone (PVd) or Carfilzomib, Dexamethasone (Kd) in Participants With… | Phase 3 | Active Not Recruiting | 614 | Institute of Science Tokyo Hospital • Chiba Cancer Center • Ogaki Municipal Hospital ほか 18 施設 | 2023-03-29 – 2031-08-31 |
| [NCT05552976](https://clinicaltrials.gov/study/NCT05552976) | A Study to Evaluate Mezigdomide in Combination With Carfilzomib and Dexamethasone (MeziKD) Versus Carfilzomib and Dexamethasone (Kd) in Participants W… | Phase 3 | Active Not Recruiting | 606 | Local Institution - 0269 • Local Institution - 0214 • Local Institution - 0210 ほか 19 施設 | 2023-01-10 – 2029-07-25 |
| [NCT06152575](https://clinicaltrials.gov/study/NCT06152575) | MagnetisMM-32: A Study to Learn About the Study Medicine Called Elranatamab in People With Multiple Myeloma (MM) That Has Come Back After Taking Other… | Phase 3 | Recruiting | 542 | Toyohashi Municipal Hospital • Ehime Prefectural Central Hospital • Gunma University Hospital ほか 11 施設 | 2024-02-08 – 2027-12-30 |
| [NCT07728188](https://clinicaltrials.gov/study/NCT07728188) | A Study to Evaluate Adverse Events and Change in Disease Activity With Injected Etentamig Plus Oral Pomalidomide Versus Standard Therapies in Adults W… | Phase 3 | Recruiting | 520 | University Hospital Kyoto Prefectural University of Medicine /ID# 283236 • Miyagi Cancer Center /ID# 283367 • Tokyo Metropolitan Komagome Hospital /ID# 283370 ほか 1 施設 | 2026-10-20 – 2033-02 |
| [NCT07391657](https://clinicaltrials.gov/study/NCT07391657) | A Study Comparing AZD0120, a Dual-targeted CAR-T Against B-cell Maturation Antigen (BCMA) and CD19, Versus Standard Regimens in Participants With Rela… | Phase 3 | Recruiting | 508 | Research Site | 2026-02-23 – 2030-07-29 |
| [NCT02412878](https://clinicaltrials.gov/study/NCT02412878) | Once-weekly Versus Twice-weekly Carfilzomib in Combination With Dexamethasone in Adults With Relapsed and Refractory Multiple Myeloma | Phase 3 | Completed | 478 | Research Site | 2015-09-09 – 2019-01-07 |
| [NCT03158688](https://clinicaltrials.gov/study/NCT03158688) | Study of Carfilzomib, Daratumumab and Dexamethasone for Patients With Relapsed and/or Refractory Multiple Myeloma. | Phase 3 | Completed | 466 | Nagoya City University Hospital • Toyohashi Municipal Hospital • Tesshokai Kameda General Hospital ほか 14 施設 | 2017-06-13 – 2022-04-15 |
| [NCT03859427](https://clinicaltrials.gov/study/NCT03859427) | A Study Comparing Once-weekly vs Twice-weekly Carfilzomib in Combination With Lenalidomide and Dexamethasone in Subjects With Relapsed or Refractory M… | Phase 3 | Completed | 454 | Nagoya City University Hospital • Toyohashi Municipal Hospital • Tesshokai Kameda General Hospital ほか 18 施設 | 2019-05-08 – 2023-03-31 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 26 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-carfilzomib-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622509601 | カイプロリス点滴静注用４０ｍｇ | 有効 |
| 622509501 | カイプロリス点滴静注用１０ｍｇ | 有効 |

<!-- licenses:end -->

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 分子標的薬（プロテアソーム阻害薬） |

骨髄抑制リスク、催吐性、モニタリング項目、取り扱い防護については、添付文書の警告および注意事項を参照してください。

<!-- review:begin jp-lf-20261225-carfilzomib-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Carfilzomib のデータには医薬品コードが 2 件あり、うち有効が 2 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 注用４０ｍｇ | 1 |
| 規格・剤形 | 注用１０ｍｇ | 1 |
| 単剤／配合剤 | 単剤 | 2 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 2 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-carfilzomib-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：相互作用が 100 件登録されており、以下は主なものです（今回取得した 20 件中）。
  - **Major**：オキサンドロロン、オキシメトロン、スタノゾロール、デフェリプロン、サマリウム（153Sm）レキシドロナム、人血液凝固因子製剤（遺伝子組換え第 VIII 因子、第 VIIa 因子、ヒト第 X 因子、フォン・ヴィレブランド因子）、アミノカプロン酸、アバトロンボパグ、ヒト C1 エステラーゼ阻害薬、コネスタットアルファ
  - **Moderate**：メトロニダゾール、ナルトレキソン、ロスバスタチン、シンバスタチン、チニダゾール、パリフェルミン、塩化ストロンチウム Sr-89

警告・禁忌については、添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測上位の疾患（CMM7、各種メラノーマ）には臨床試験がなく、文献も前臨床・計算研究のみです。CMM7 に至っては機序的根拠もないため、現時点では評価を進める根拠が不十分です。

<!-- review:begin jp-lic-20261106-carfilzomib-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「CMM7 に至っては機序的根拠もないため、現時点では評価を進める根拠が不十分です。さらに、日本の販売承認はすでに取り消されており、添付文書の安全性情報も確認できていません。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-carfilzomib-1 -->

**進める場合に必要なもの：**
- 添付文書（PMDA）の警告・禁忌情報の取得（安全性評価に必須）
- DrugBank から詳細な作用機序（MOA）データを取得
- CMM7 の疾患定義の確認と、機序的関連性の検証
- メラノーマ（特にぶどう膜型など亜型）での追加の前臨床試験（in vivo など）

<!-- review:begin jp-lic-20261106-carfilzomib-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「メラノーマ（特にぶどう膜型など亜型）での追加の前臨床試験（in vivo など）／日本での販売承認取り消しの経緯の確認（他剤形・他社での提供状況を含む）」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-carfilzomib-2 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「さらに、日本の販売承認はすでに取り消されており、添付文書の安全性情報も確認できていません」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「日本での販売承認取り消しの経緯の確認（他剤形・他社での提供状況を含む」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Kyprolis (carfilzomib) prescribing information, Onyx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ea66eb30-e665-4693-99a1-a9d3b4bbe2d6) |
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

**商品名**：カイプロリス

**販売名（規格別）**：カイプロリス点滴静注用10mg、カイプロリス点滴静注用40mg
<!-- brand-names:end -->

