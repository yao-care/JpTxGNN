---
layout: default
title: Hydrocortisone
parent: 中エビデンスレベル
nav_order: 177
evidence_level: L3
indication_count: 9
monitor_inn: "Hydrocortisone"
predicted_indications: ["alopecia areata", "alopecia mucinosa", "telogen effluvium", "Quinquaud's folliculitis decalvans", "alopecia antibody deficiency", "hereditary hypotrichosis with recurrent skin vesicles", "alopecia-intellectual disability-hypergonadotropic hypogonadism syndrome", "atrichia with papular lesions", "alopecia universalis onychodystrophy vitiligo"]
last_modified_at: 2026-12-01
description: "Hydrocortisone：予測新適応症は円形脱毛症 (alopecia areata)（エビデンスレベル L3）。薬価基準の品目：19 件（現在収載 19 件）"
---

# Hydrocortisone
{: .fs-9 }

エビデンスレベル: **L3** | 予測適応症: **9** 件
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

## ヒドロコルチゾン：副腎皮質ステロイド（グルココルチコイド受容体作動薬） → 円形脱毛症 (alopecia areata)
{: .text-alpha }

## 一言要約

ヒドロコルチゾンはグルココルチコイド受容体に作用する副腎皮質ステロイドで、抗炎症作用と免疫抑制作用を持ちます。
TxGNN モデルは**円形脱毛症 (alopecia areata)** に有効である可能性を予測しており、本レポート用に集約したデータでは **1 件の臨床試験**と **20 編の文献**が関連しています。ただし、唯一の第3相試験ではヒドロコルチゾンは比較対照であり、有効性を直接示すものではありません。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 内服：慢性・急性副腎皮質機能不全などの内分泌疾患、関節リウマチなどのリウマチ疾患、膠原病、ネフローゼ症候群、気管支喘息などのアレルギー性疾患、重症感染症、血液疾患などの副腎皮質ホルモン適応疾患／注射：外科的ショックおよびショック様状態における救急、術中・術後のショック |
| 予測新規適応症 | 円形脱毛症 (alopecia areata) |
| TxGNN 予測スコア | 0.9997 |
| エビデンスレベル | L3 |
| 日本市販状況 | 販売中（有効な承認 19 件／全 19 件） |
| 承認番号数 | 19 件（有効 19 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-hydrocortisone-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（コートリル錠10mg、水溶性ハイドロコートン注射液100mg）の効能又は効果は「内服：慢性・急性副腎皮質機能不全などの内分泌疾患、関節リウマチなどのリウマチ疾患、膠原病、ネフローゼ症候群、気管支喘息などのアレルギー性疾患、重症感染症、血液疾患などの副腎皮質ホルモン適応疾患／注射：外科的ショックおよびショック様状態における救急、術中・術後のショック」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：コートリル錠10mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00055601、2026年3月 改訂（第5版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00055601)；[添付文書（効能又は効果）：水溶性ハイドロコートン注射液100mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00050089、2026年4月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00050089)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-hydrocortisone-1 -->

## この予測が妥当である理由

米国 FDA が承認した Hydrocortisone の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「ヒドロコルチゾンはグルココルチコイドである。副腎皮質ステロイドであるグルココルチコイドは、様々な代謝作用を引き起こす。さらに、グルココルチコイドは多様な刺激に対する生体の免疫応答を修飾する。」英語原文："Hydrocortisone is a glucocorticoid. Glucocorticoids, adrenocortical steroids, cause varied metabolic effects. In addition, they modify the body's immune responses to diverse stimuli.."（[DailyMed: Alkindi Sprinkle (hydrocortisone) prescribing information, Eton Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=26c13a5f-7119-4c6a-bf10-fda4e07d7682)、版 2026-04-21、参照日 2026-11-19）。既知の情報によると、ヒドロコルチゾンはグルココルチコイド受容体作動薬で、抗炎症作用と免疫抑制作用を持つことが知られています。

円形脱毛症は、毛包に対する T 細胞介在性の自己免疫的な攻撃により、非瘢痕性の脱毛が起こる疾患と考えられています。ステロイドの免疫抑制作用は、この炎症反応を抑える方向に働くと考えられ、機序的には適用可能性があります。

ただし、唯一の第3相 RCT ではヒドロコルチゾン 1% クリームは低力価の比較対照として用いられており、この疾患に対する有効性を示したものではありません。古い文献には皮内注射での発毛に関する症例報告がありますが、質の高い比較試験の根拠にはなりません。

## 臨床試験エビデンス

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT01453686](https://clinicaltrials.gov/study/NCT01453686) | Phase 3 | 完了 | 41 | 小児の円形脱毛症におけるクロベタゾールプロピオン酸エステル 0.05% クリームとヒドロコルチゾン 1% クリームの比較。ヒドロコルチゾンは比較対照 |

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [24226568](https://pubmed.ncbi.nlm.nih.gov/24226568/) | 2014 | RCT | JAMA Dermatology | 小児の円形脱毛症でクロベタゾール 0.05% とヒドロコルチゾン 1% を比較した無作為化試験 |
| [15692503](https://pubmed.ncbi.nlm.nih.gov/15692503/) | 2005 | Case series | J Am Acad Dermatol | 先天性円形脱毛症 4 例の経過報告。ミノキシジルや外用薬などが使用された |
| [13368875](https://pubmed.ncbi.nlm.nih.gov/13368875/) | 1956 | Case series | Medical Times | コルチゾン、ヒドロコルチゾンおよびその類縁体による円形脱毛症の治療報告 |
| [13610145](https://pubmed.ncbi.nlm.nih.gov/13610145/) | 1958 | Case series | Der Hautarzt | ヒドロコルチゾン皮内注射後の発毛に関する報告 |
| [13525930](https://pubmed.ncbi.nlm.nih.gov/13525930/) | 1958 | Review | J Med Soc New Jersey | 円形脱毛症を含む一般的な頭皮疾患の概説 |
| [24326563](https://pubmed.ncbi.nlm.nih.gov/24326563/) | 2013 | Animal | J Investig Dermatol Symp Proc | マウス円形脱毛症モデルでの副甲状腺ホルモン作動薬・拮抗薬の検討（ヒドロコルチゾンの試験ではない） |

<!-- review:begin jp-lt-20261225-hydrocortisone-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Hydrocortisone を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT02735707](https://clinicaltrials.gov/study/NCT02735707) | Randomized, Embedded, Multifactorial Adaptive Platform Trial for Community- Acquired Pneumonia | Phase 3 | Recruiting | 20000 | St Marianna University School of Medicine • Yokohama City University Hospital • St. Marianna University Yokohama City Seibu Hospital ほか 7 施設 | 2016-04-11 – 2029-02 |
| [NCT06136650](https://clinicaltrials.gov/study/NCT06136650) | A Study of Opevesostat (MK-5684) Versus Alternative Next-generation Hormonal Agent (NHA) in Metastatic Castration-resistant Prostate Cancer (mCRPC) Po… | Phase 3 | Recruiting | 1314 | Toho University Sakura Medical Center ( Site 0730) • University of Fukui Hospital ( Site 0735) • Hospital of the University of Occupational and Environmental Health, Japan ( Site 0746) ほか 27 施設 | 2023-12-18 – 2030-12-02 |
| [NCT06136624](https://clinicaltrials.gov/study/NCT06136624) | Study of Opevesostat (MK-5684) Versus Alternative NHA in mCRPC (MK-5684-003) | Phase 3 | Recruiting | 1310 | Toho University Sakura Medical Center ( Site 0906) • Ehime University Hospital ( Site 0918) • Hospital of the University of Occupational and Environmental Health, Japan ( Site 0921) ほか 27 施設 | 2023-12-31 – 2030-03-29 |
| [NCT03401398](https://clinicaltrials.gov/study/NCT03401398) | Stress Hydrocortisone In Pediatric Septic Shock | Phase 3 | Active Not Recruiting | 500 | Kobe Children's Hospital • Aichi Children's Health and Medical Center | 2019-03-11 – 2026-12-31 |
| [NCT05063994](https://clinicaltrials.gov/study/NCT05063994) | Comparison of Chronocort Versus Standard Hydrocortisone Replacement Therapy in Participants Aged 16 Years and Over With Congenital Adrenal Hyperplasia | Phase 3 | Completed | 55 | Diurnal Investigational Site in Asahi-ku • Diurnal Investigational Site in Yushima • Diurnal Investigational Site in Okura ほか 1 施設 | 2022-05-24 – 2024-02-02 |
| [NCT00131053](https://clinicaltrials.gov/study/NCT00131053) | Applying Pediatric Regimens to Younger Adult Patients With Acute Lymphoblastic Leukemia (ALL) | Phase 2 | Unknown | 120 | Department of Hematology, Nagoya University Graduate School of Medicine | 2002-09 – 2011-09 |
| [NCT03286634](https://clinicaltrials.gov/study/NCT03286634) | ASIA Down Syndrome Acute Lymphoblastic Leukemia 2016 | Phase 2 | Active Not Recruiting | 60 | Kagoshima University Hospital | 2017-04-18 – 2033-03-31 |
| [NCT06104449](https://clinicaltrials.gov/study/NCT06104449) | A Study of Opevesostat (MK-568)4 in Japanese Participants With Metastatic Castration-resistant Prostate Cancer (mCRPC) (MK-5684-005) | Phase 1 | Completed | 7 | National Cancer Center Hospital East ( Site 0001) • Toho University Sakura Medical Center ( Site 0003) • Yokohama City University Medical Center ( Site 0002) | 2023-11-14 – 2026-04-17 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 8 件のうち 8 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-hydrocortisone-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620006903 | コートリル錠１０ｍｇ | 有効 |
| 620519503 | ヒドロコルチゾンリン酸エステルＮａ静注１００ｍｇＡＦＰ ２ｍＬ | 有効 |
| 620519603 | ヒドロコルチゾンリン酸エステルＮａ静注５００ｍｇＡＦＰ １０ｍＬ | 有効 |
| 620009077 | ロコイドクリーム０．１％ | 有効 |
| 662640163 | テラ・コートリル軟膏 | 有効 |

上表はデータ上の 19 件のうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-hydrocortisone-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Hydrocortisone のデータには医薬品コードが 19 件あり、うち有効が 19 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 軟膏 | 4 |
| 規格・剤形 | 注１００ｍｇＡＦＰ ２ｍＬ | 1 |
| 規格・剤形 | クリーム０．１％ | 1 |
| 規格・剤形 | 注５００ｍｇＡＦＰ １０ｍＬ | 1 |
| 規格・剤形 | 軟膏（１顎） | 1 |
| 規格・剤形 | 錠１０ｍｇ | 1 |
| 規格・剤形 | 軟膏） | 1 |
| 規格・剤形 | 軟膏０．１％ | 1 |
| 規格・剤形 | ほか 8 種類 | 8 |
| 単剤／配合剤 | 単剤 | 15 |
| 単剤／配合剤 | 配合剤 | 4 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 19 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-hydrocortisone-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：主要なものとして、アダリムマブとの併用が「重大 (Major)」に分類されています。そのほか、ジドブジン、イソトレチノイン、アカルボース、イブプロフェン、ニフェジピン、ケトロラク、エチニルエストラジオールなど多数が「中等度 (Moderate)」、ホルモテロールとサルブタモールは「軽微 (Minor)」に分類されています（照会結果は計 100 件）。

その他の安全性情報については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 唯一の第3相 RCT ではヒドロコルチゾンは低力価の比較対照であり、円形脱毛症に対する有効性を直接示していません。そのため、エビデンスレベルは L3 にとどまり、現時点では研究課題の段階です。

**進める場合に必要なもの：**
- ヒドロコルチゾンを試験薬とした、円形脱毛症での比較試験データ
- 添付文書の警告・禁忌情報の取得と確認
- 詳細な作用機序データ（MOA）の補充
- 円形脱毛症に適した投与経路（外用・皮内注射など）と剤形の検討
- 他のステロイドや既存治療との有効性・安全性の比較

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Alkindi Sprinkle (hydrocortisone) prescribing information, Eton Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=26c13a5f-7119-4c6a-bf10-fda4e07d7682) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→内服：慢性・急性副腎皮質機能不全などの内分泌疾患、関節リウマチなどのリウマチ疾患、膠原病、… | 訂正 | [添付文書（効能又は効果）：コートリル錠10mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00055601、2026年3月 改訂（第5版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00055601)；[添付文書（効能又は効果）：水溶性ハイドロコートン注射液100mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00050089、2026年4月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00050089)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 19 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 8 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：コートリル、ロコイド

**販売名（規格別）**：コートリル錠10mg、ヒドロコルチゾンリン酸エステルNa静注100mgAFP 2mL、ヒドロコルチゾンリン酸エステルNa静注500mgAFP 10mL、ロコイドクリーム0.1%、ロコイド軟膏0.1%

**配合剤（この成分を含む）**：テラ・コートリル軟膏、テラ・コートリル軟膏(1/3顎)、テラ・コートリル軟膏(1歯)、テラ・コートリル軟膏(1顎)、テラ・コートリル軟膏(2/3顎)、ヘモポリゾン軟膏、強力ポステリザン(軟膏)、強力レスタミンコーチゾンコーワ軟膏
<!-- brand-names:end -->

