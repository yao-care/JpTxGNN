---
layout: default
title: Dexamethasone
parent: モデル予測のみ
nav_order: 90
evidence_level: L5
indication_count: 9
monitor_inn: "Dexamethasone"
predicted_indications: ["alopecia mucinosa", "telogen effluvium", "Quinquaud's folliculitis decalvans", "alopecia antibody deficiency", "hereditary hypotrichosis with recurrent skin vesicles", "alopecia-intellectual disability-hypergonadotropic hypogonadism syndrome", "atrichia with papular lesions", "alopecia universalis onychodystrophy vitiligo", "prolapse of lacrimal gland"]
last_modified_at: 2026-12-01
description: "Dexamethasone：予測新適応症は毛包性ムチン沈着症 (alopecia mucinosa)（エビデンスレベル L5）。薬価基準の品目：35 件以上"
---

# Dexamethasone
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **9** 件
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

## Dexamethasone: 毛包性ムチン沈着症 (alopecia mucinosa)
{: .text-alpha }

## 一言要約

デキサメタゾンは抗炎症作用を持つグルココルチコイド受容体作動薬で、日本では複数の剤形が市販されています。
TxGNN モデルは**毛包性ムチン沈着症 (alopecia mucinosa)** に有効である可能性を予測しています。
ただし、この疾患を直接検討した臨床試験・文献は **0 件**で、エビデンスは予測のみです。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 内服・注射：内分泌疾患、リウマチ疾患、膠原病、腎疾患、心疾患、アレルギー性疾患、血液疾患などの副腎皮質ホルモン適応疾患（レナデックス錠は多発性骨髄腫）／外用：湿疹・皮膚炎群、皮膚そう痒症、虫さされ、乾癬など／点眼：外眼部および前眼部の炎症性疾患の対症療法 |
| 予測新規適応症 | 毛包性ムチン沈着症 (alopecia mucinosa) |
| TxGNN 予測スコア | 0.9999 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 34 件以上） |
| 承認番号数 | 35 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-dexamethasone-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（デカドロン錠0.5mg、レナデックス錠2mg、デキサート注射液1.65mg 等）の効能又は効果は「内服・注射：内分泌疾患、リウマチ疾患、膠原病、腎疾患、心疾患、アレルギー性疾患、血液疾患などの副腎皮質ホルモン適応疾患（レナデックス錠は多発性骨髄腫）／外用：湿疹・皮膚炎群、皮膚そう痒症、虫さされ、乾癬など／点眼：外眼部および前眼部の炎症性疾患の対症療法」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：デカドロン錠0.5mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00062800、2026年4月 改訂（第5版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00062800)；[添付文書（効能又は効果）：レナデックス錠2mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00069302、2026年3月 改訂（第7版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00069302)；[添付文書（効能又は効果）：デキサート注射液1.65mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00057155、2026年4月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00057155)；[添付文書（効能又は効果）：オイラゾンクリーム0.05％ 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00052687、2024年5月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00052687)；[添付文書（効能又は効果）：サンテゾーン点眼液（0.02％） 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00070791、2023年2月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00070791)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-dexamethasone-1 -->

## この予測が妥当である理由

米国 FDA が承認した Dexamethasone の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「デキサメタゾンは、抗炎症作用を有し、鉱質コルチコイド作用の弱い副腎皮質ステロイドである。多発性骨髄腫における正確な作用機序は不明である。デキサメタゾンは多発性骨髄腫細胞のアポトーシスを誘導する。」英語原文："Dexamethasone is a corticosteroid with anti-inflammatory effects and low mineralocorticoid activity. The precise mechanism of action in multiple myeloma is unknown. Dexamethasone induces apoptosis of multiple myeloma cells."（[DailyMed: Hemady (dexamethasone) prescribing information, Edenbridge Pharmaceuticals LLC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6b9cf32c-6d60-4853-bbfd-2304ffc2c129)、版 2026-01-09、参照日 2026-11-19）。既知の情報によると、デキサメタゾンはグルココルチコイド受容体作動薬に分類され、強い抗炎症作用・免疫抑制作用を持つ薬剤です。

毛包性ムチン沈着症は、毛包周囲に炎症性細胞浸潤を伴う疾患です。グルココルチコイドの抗炎症作用がこの浸潤に働く可能性は、機序的には考えられます。

ただしこの推論は TxGNN の予測と一般的な薬理学的考察に基づくものです。この疾患でのデキサメタゾンの有効性を示す実際の研究データは確認できていません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

<!-- review:begin jp-lt-20261225-dexamethasone-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Dexamethasone を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT03416374](https://clinicaltrials.gov/study/NCT03416374) | A Study to Evaluate the Efficacy and Safety of Ixazomib in Combination With Lenalidomide and Dexamethasone in Patients With Relapsed and/or Refractory… | Phase 4 | Completed | 45 | Kameda Medical Center • The Jikei University Kashiwa Hospital • Ogaki Municipal Hospital ほか 20 施設 | 2018-02-18 – 2021-05-28 |
| [NCT02441894](https://clinicaltrials.gov/study/NCT02441894) | Combination of Cabazitaxel With Prednisolone With Primary Prophylaxis With PEG-G-CSF in Treatment of Patients With Prostate Cancer | Phase 4 | Completed | 21 | Investigational Site Number 392004 • Investigational Site Number 392008 • Investigational Site Number 392007 ほか 5 施設 | 2015-04 – 2016-11 |
| [NCT02735707](https://clinicaltrials.gov/study/NCT02735707) | Randomized, Embedded, Multifactorial Adaptive Platform Trial for Community- Acquired Pneumonia | Phase 3 | Recruiting | 20000 | St Marianna University School of Medicine • Yokohama City University Hospital • St. Marianna University Yokohama City Seibu Hospital ほか 7 施設 | 2016-04-11 – 2029-02 |
| [NCT05552222](https://clinicaltrials.gov/study/NCT05552222) | A Study of Teclistamab in Combination With Daratumumab and Lenalidomide (Tec-DR) and Talquetamab in Combination With Daratumumab and Lenalidomide (Tal… | Phase 3 | Recruiting | 1590 | Juntendo University Hospital • Chiba Cancer Center • Kameda Medical Center ほか 18 施設 | 2022-10-25 – 2033-10-28 |
| [NCT06136650](https://clinicaltrials.gov/study/NCT06136650) | A Study of Opevesostat (MK-5684) Versus Alternative Next-generation Hormonal Agent (NHA) in Metastatic Castration-resistant Prostate Cancer (mCRPC) Po… | Phase 3 | Recruiting | 1314 | Toho University Sakura Medical Center ( Site 0730) • University of Fukui Hospital ( Site 0735) • Hospital of the University of Occupational and Environmental Health, Japan ( Site 0746) ほか 27 施設 | 2023-12-18 – 2030-12-02 |
| [NCT06136624](https://clinicaltrials.gov/study/NCT06136624) | Study of Opevesostat (MK-5684) Versus Alternative NHA in mCRPC (MK-5684-003) | Phase 3 | Recruiting | 1310 | Toho University Sakura Medical Center ( Site 0906) • Ehime University Hospital ( Site 0918) • Hospital of the University of Occupational and Environmental Health, Japan ( Site 0921) ほか 27 施設 | 2023-12-31 – 2030-03-29 |
| [NCT05623020](https://clinicaltrials.gov/study/NCT05623020) | A Study to Learn About the Effects of the Combination of Elranatamab, Daratumumab and Lenalidomide Compared With Daratumumab, Bortezomib, Lenalidomide… | Phase 3 | Recruiting | 1060 | University of Fukui Hospital • Gunma University Hospital • Iwate Medical University Hospital ほか 7 施設 | 2022-11-10 – 2033-10-03 |
| [NCT03834506](https://clinicaltrials.gov/study/NCT03834506) | Study of Pembrolizumab (MK-3475) Plus Docetaxel Versus Placebo Plus Docetaxel in Chemotherapy-naïve Metastatic Castration-resistant Prostate Cancer (m… | Phase 3 | Completed | 1030 | National Cancer Center Hospital East ( Site 0702) • Toho University Sakura Medical Center ( Site 0703) • National Hospital Organization Shikoku Cancer Center ( Site 0716) ほか 17 施設 | 2019-05-02 – 2023-07-18 |
| [NCT04640168](https://clinicaltrials.gov/study/NCT04640168) | Adaptive COVID-19 Treatment Trial 4 (ACTT-4) | Phase 3 | Completed | 1010 | Tokyo Medical and Dental University - Medical Hospital - Department of Respiratory Medicine • National Center for Global Health and Medicine Hospital - Disease Control and Prevention Center | 2020-12-02 – 2021-06-18 |
| [NCT07665450](https://clinicaltrials.gov/study/NCT07665450) | A Study of Ramantamig Plus Daratumumab Versus Daratumumab, Bortezomib, Lenalidomide, and Dexamethasone (DVRd) or Daratumumab, Lenalidomide, and Dexame… | Phase 3 | Recruiting | 1000 | Chiba Cancer Center • Kameda Medical Center • National Hospital Organization Mito Medical Center ほか 3 施設 | 2026-09-09 – 2035-02-02 |
| [NCT07903272](https://clinicaltrials.gov/study/NCT07903272) | A Trial Comparing Ramantamig and Daratumumab (Ramantamig-D) Versus Daratumumab, Bortezomib, Lenalidomide, and Dexamethasone in Participants With Newly… | Phase 3 | Recruiting | 1000 | University Hospital Kyoto Prefectural University of Medicine • Japanese Red Cross Medical Center • The Cancer Institute Hospital of JFCR ほか 2 施設 | 2026-12-21 – 2037-01-11 |
| [NCT04975997](https://clinicaltrials.gov/study/NCT04975997) | Open-label Study Comparing Iberdomide, Daratumumab and Dexamethasone (IberDd) Versus Daratumumab, Bortezomib, and Dexamethasone (DVd) in Participants… | Phase 3 | Active Not Recruiting | 939 | Local Institution - 900 • Local Institution - 917 • Local Institution - 919 ほか 18 施設 | 2022-06-23 – 2032-06-25 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 118 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-dexamethasone-1 -->

## 日本市販情報

日本では内服・注射・点眼・外用など複数の剤形の品目があります。件数と状態はクイック概要と下表のとおりです。主な承認は以下のとおりです。

<!-- review:begin jp-lic-20261201s-dexamethasone-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では有効な承認が 20 件あり、内服・注射・点眼・外用など複数の剤形があります。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-dexamethasone-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622359901 | デカドロン錠４ｍｇ | 有効 |
| 620525001 | デカドロン注射液１．６５ｍｇ ０．５ｍＬ | 有効 |
| 661310074 | サンテゾーン点眼液（０．１％） | 有効 |
| 622777700 | デキサメタゾンプロピオン酸エステル０．１％クリーム | 有効 |
| 620004793 | オイラゾンクリーム０．１％ | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-dexamethasone-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Dexamethasone のデータには医薬品コードが 35 件あり、うち有効が 34 件、薬価基準から削除済みが 1 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠４ｍｇ | 2 |
| 規格・剤形 | クリーム | 2 |
| 規格・剤形 | 注射液１．６５ｍｇ ０．５ｍＬ | 2 |
| 規格・剤形 | 液 | 1 |
| 規格・剤形 | クリーム０．１％（選） | 1 |
| 規格・剤形 | 液０．０５％「ニットー」 | 1 |
| 規格・剤形 | 軟膏 | 1 |
| 規格・剤形 | 液（０．１％） | 1 |
| 規格・剤形 | ほか 23 種類 | 23 |
| 単剤／配合剤 | 単剤 | 34 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 34 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-dexamethasone-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：相互作用の登録は 100 件で、重要度「Major」のものには次があります。
  - フェンタニル
  - アダリムマブ
  - 「Moderate」にはパクリタキセル、ジドブジン、イブプロフェン、ニフェジピンなどが含まれます。

併用薬がある場合は個別の確認が必要です。そのほかの警告・禁忌については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 予測スコアは高いものの、この疾患を直接検討した臨床試験・文献がなく、エビデンスレベルは L5 にとどまります。
- 作用機序データも不足しており、現時点で開発を進める根拠は不十分です。

**進める場合に必要なもの：**
- 毛包性ムチン沈着症に対するグルココルチコイドの症例報告・観察研究の系統的な文献調査
- 詳細な作用機序（MOA）データの補完
- 添付文書の警告・禁忌の確認と安全性評価
- 投与経路（外用または全身）の適合性の検討
- 小規模な探索的臨床試験の計画

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Hemady (dexamethasone) prescribing information, Edenbridge Pharmaceuticals LLC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6b9cf32c-6d60-4853-bbfd-2304ffc2c129) |
| 2026-12-01 | 「日本では有効な承認が 20 件あり、内服・注射・点眼・外用など複数の剤形があ…」→日本では内服・注射・点眼・外用など複数の剤形の品目があります。件数と状態はクイック概要と下表のと… | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→内服・注射：内分泌疾患、リウマチ疾患、膠原病、腎疾患、心疾患、アレルギー性疾患、血液疾患な… | 訂正 | [添付文書（効能又は効果）：デカドロン錠0.5mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00062800、2026年4月 改訂（第5版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00062800)；[添付文書（効能又は効果）：レナデックス錠2mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00069302、2026年3月 改訂（第7版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00069302)；[添付文書（効能又は効果）：デキサート注射液1.65mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00057155、2026年4月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00057155)；[添付文書（効能又は効果）：オイラゾンクリーム0.05％ 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00052687、2024年5月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00052687)；[添付文書（効能又は効果）：サンテゾーン点眼液（0.02％） 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00070791、2023年2月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00070791)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 34 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 12 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：D・E・X、アフタゾロン、オイラゾン、サンテゾーン、デカドロン、ビジュアリン、メサデルム、メサデルムローション、レナデックス

**販売名（規格別）**：D・E・X点眼液0.02%、D・E・X点眼液0.05%、D・E・X点眼液0.1%、アフタゾロン口腔用軟膏0.1%、オイラゾンクリーム0.05%、オイラゾンクリーム0.1%、サンテゾーン0.05%眼軟膏、サンテゾーン点眼液(0.02%)、サンテゾーン点眼液(0.1%)、デカドロン注射液1.65mg 0.5mL、デカドロン注射液3.3mg 1mL、デカドロン注射液6.6mg 2mL、デカドロン錠0.5mg、デカドロン錠4mg、デキサメタゾン0.1%クリーム、デキサメタゾン0.1%ローション、デキサメタゾン0.1%軟膏、デキサメタゾンエリキシル0.01%、デキサメタゾンクリーム0.1%、デキサメタゾンプロピオン酸エステル0.1%クリーム、デキサメタゾンプロピオン酸エステル0.1%ローション、デキサメタゾンプロピオン酸エステル0.1%軟膏、デキサメタゾンプロピオン酸エステルクリーム0.1%、デキサメタゾンプロピオン酸エステルローション0.1%、デキサメタゾンプロピオン酸エステル軟膏0.1%、デキサメタゾンメタスルホ安息香酸エステルNa0.02%1点眼液、デキサメタゾンメタスルホ安息香酸エステルNa0.05%1点眼液、デキサメタゾンローション0.1%、デキサメタゾン口腔用軟膏0.1%、デキサメタゾン口腔用軟膏0.1%(1/3顎)、デキサメタゾン口腔用軟膏0.1%(1顎)、デキサメタゾン口腔用軟膏0.1%(2/3顎)、デキサメタゾン眼軟膏0.1%、デキサメタゾン軟膏0.1%、デキサメタゾン軟膏口腔用0.1%、ビジュアリン点眼液0.02%、ビジュアリン点眼液0.05%、ビジュアリン眼科耳鼻科用液0.1%、メサデルムクリーム0.1%、メサデルムローション0.1%、メサデルム軟膏0.1%
<!-- brand-names:end -->

