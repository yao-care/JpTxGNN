---
layout: default
title: Methylprednisolone
parent: モデル予測のみ
nav_order: 206
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-01
monitor_inn: "Methylprednisolone"
predicted_indications: ["alopecia mucinosa", "telogen effluvium", "Quinquaud's folliculitis decalvans", "alopecia antibody deficiency", "hereditary hypotrichosis with recurrent skin vesicles", "alopecia-intellectual disability-hypergonadotropic hypogonadism syndrome", "atrichia with papular lesions", "alopecia universalis onychodystrophy vitiligo"]
description: "Methylprednisolone：予測新適応症はムチン沈着性脱毛症 (alopecia mucinosa)（エビデンスレベル L5）。薬価基準の品目：9 件（現在収載 9 件）"
---

# Methylprednisolone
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

## Methylprednisolone: ムチン沈着性脱毛症 (alopecia mucinosa)
{: .text-alpha }

## 一言要約

メチルプレドニゾロンは、抗炎症作用と免疫抑制作用を持つ合成グルココルチコイドで、日本では注射剤、経口剤、外用剤として市販されています。
TxGNN モデルは**ムチン沈着性脱毛症 (alopecia mucinosa)** に有効である可能性を予測しています。ただし、現時点で関連する臨床試験や文献は見つかっておらず、エビデンスはモデル予測のみ（L5）です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 内服：内分泌疾患、膠原病、アレルギー性疾患、血液疾患などの副腎皮質ホルモン適応疾患／注射（コハク酸エステル）：急性循環不全、腎臓移植に伴う免疫反応の抑制、急性脊髄損傷における神経機能障害の改善、ネフローゼ症候群、多発性硬化症の急性増悪、治療抵抗性のリウマチ性疾患、川崎病の急性期、気管支喘息など |
| 予測新規適応症 | ムチン沈着性脱毛症 (alopecia mucinosa) |
| TxGNN 予測スコア | 0.9999 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 9 件／全 9 件） |
| 承認番号数 | 9 件（有効 9 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-methylprednisolone-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（メドロール錠2mg、ソル・メドロール静注用40mg）の効能又は効果は「内服：内分泌疾患、膠原病、アレルギー性疾患、血液疾患などの副腎皮質ホルモン適応疾患／注射（コハク酸エステル）：急性循環不全、腎臓移植に伴う免疫反応の抑制、急性脊髄損傷における神経機能障害の改善、ネフローゼ症候群、多発性硬化症の急性増悪、治療抵抗性のリウマチ性疾患、川崎病の急性期、気管支喘息など」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：メドロール錠2mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00053639、2026年3月 改訂（第5版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00053639)；[添付文書（効能又は効果）：ソル・メドロール静注用40mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00055581、2026年3月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00055581)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-methylprednisolone-1 -->

## この予測が妥当である理由

米国 FDA が承認した Methylprednisolone の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「天然に存在する糖質コルチコイド（ヒドロコルチゾン及びコルチゾン）は、塩類貯留作用も有しており、副腎皮質機能不全状態における補充療法に用いられる。それらの合成類似体は、主として多くの器官系の疾患における強力な抗炎症作用を目的として用いられる。」英語原文："Naturally occurring glucocorticoids (hydrocortisone and cortisone), which also have salt-retaining properties, are used as replacement therapy in adrenocortical deficiency states. Their synthetic analogs are primarily used for their potent anti-inflammatory effects in disorders of many organ systems."（[DailyMed: methylprednisolone prescribing information, American Health Packaging](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=97256c7e-5694-4148-926f-594b9d5c34f4)、版 2026-07-01、参照日 2026-11-19）。一般にグルココルチコイドは、炎症性サイトカインの産生を抑え、リンパ球などの免疫細胞の活動を抑制する薬剤群です。

ムチン沈着性脱毛症は、毛包にムチンが沈着し、炎症を伴う疾患です。そのため、グルココルチコイドの抗炎症作用が炎症反応を和らげる可能性は、機序的には考えられます。ただし、これは推論の域を出ません。この疾患に対する臨床データは今回の調査では確認できず、根拠はモデルの予測のみです。

## 臨床試験・文献エビデンス

本予測疾患について、現在、関連する臨床試験の登録および関連する文献はありません。そのため、エビデンスレベルは L5 と判定しました。

<!-- review:begin jp-lt-20261225-methylprednisolone-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Methylprednisolone を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT03817853](https://clinicaltrials.gov/study/NCT03817853) | An Open-Label, Single Arm Study of Obinutuzumab Short Duration Infusion in Patients With Previously Untreated Advanced Follicular Lymphoma | Phase 4 | Completed | 114 | Chiba Cancer Center • Hokkaido University Hospital • Kobe City Medical Center General Hospital ほか 3 施設 | 2019-02-26 – 2023-01-25 |
| [NCT00627731](https://clinicaltrials.gov/study/NCT00627731) | Oral Glucocorticosteroid in the Treatment of Severe Asthma Exacerbation in Hospitalized Patients | Phase 4 | Completed | 50 | Hamamatsu University School of Medicine | 2007-06 – 2009-10 |
| [NCT06717347](https://clinicaltrials.gov/study/NCT06717347) | A Study to Evaluate Zilovertamab Vedotin (MK-2140) Combination With Rituximab Plus Cyclophosphamide, Doxorubicin, and Prednisone (R-CHP) Versus Rituxi… | Phase 3 | Recruiting | 1046 | Nagoya University Hospital ( Site 3309) • National Cancer Center Hospital East ( Site 3303) • National Hospital Organization Shikoku Cancer Center ( Site 3321) ほか 17 施設 | 2025-01-27 – 2032-03-29 |
| [NCT05405166](https://clinicaltrials.gov/study/NCT05405166) | SC Versus IV Isatuximab in Combination With Pomalidomide and Dexamethasone in RRMM | Phase 3 | Active Not Recruiting | 531 | Investigational Site Number : 3920001 • Investigational Site Number : 3920007 • Investigational Site Number : 3920005 ほか 7 施設 | 2022-06-23 – 2027-10-22 |
| [NCT04270409](https://clinicaltrials.gov/study/NCT04270409) | Isatuximab in Combination With Lenalidomide and Dexamethasone in High-risk Smoldering Multiple Myeloma | Phase 3 | Active Not Recruiting | 337 | Investigational Site Number :3920002 • Investigational Site Number :3920006 • Investigational Site Number :3920008 ほか 4 施設 | 2020-06-16 – 2033-10-21 |
| [NCT05627557](https://clinicaltrials.gov/study/NCT05627557) | A Study to Evaluate the Efficacy and Safety of Obinutuzumab Versus MMF in Participants With Childhood Onset Idiopathic Nephrotic Syndrome | Phase 3 | Completed | 85 | Tokyo Metropolitan Children's Medical Center • Kobe University Hospital • Shiga University Of Medical Science Hospital ほか 4 施設 | 2023-03-29 – 2026-08-27 |
| [NCT04074187](https://clinicaltrials.gov/study/NCT04074187) | A Trial of Caplacizumab in Japanese Patients With Acquired Thrombotic Thrombocytopenic Purpura (aTTP) | Phase 2/3 | Completed | 21 | Investigational Site Number 3920009 • Investigational Site Number 3920014 • Investigational Site Number 3920007 ほか 9 施設 | 2019-10-21 – 2021-05-19 |
| [NCT05704049](https://clinicaltrials.gov/study/NCT05704049) | A Study to Investigate Subcutaneous Isatuximab in Combination With Carfilzomib and Dexamethasone in Adult Participants With Relapsed and/or Refractory… | Phase 2 | Active Not Recruiting | 118 | Investigational Site Number : 3920001 • Investigational Site Number : 3920002 | 2023-04-05 – 2028-05-12 |
| [NCT00367497](https://clinicaltrials.gov/study/NCT00367497) | Safety and Efficacy Study of Salvage Chemotherapy (R-ESHAP) to Treat Relapsed and Refractory Aggressive Non-Hodgkin's Lymphoma | Phase 2 | Terminated | 5 | Keio University School of Medicine | 2005-08 – 2007-11 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 9 件のうち 9 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-methylprednisolone-1 -->

## 日本市販情報

件数と状態はクイック概要と下表のとおりです。主な製品は次のとおりです。

<!-- review:begin jp-lic-20261201s-methylprednisolone-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では 9 件の承認がすべて有効で、市販中です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-methylprednisolone-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620007358 | ソル・メドロール静注用５００ｍｇ （溶解液付） | 有効 |
| 620007357 | ソル・メドロール静注用１２５ｍｇ （溶解液付） | 有効 |
| 620007356 | ソル・メドロール静注用４０ｍｇ （溶解液付） | 有効 |
| 620005125 | メドロール錠２ｍｇ | 有効 |
| 620007382 | デポ・メドロール水懸注４０ｍｇ １ｍＬ | 有効 |

上表はデータ上の 9 件のうち 5 件です。

<!-- licenses:end -->

局所投与が想定される疾患のため、軟膏や局所注射剤などの剤形が既に存在する点は、今後の検討で有利になり得ます。ただし、投与経路の適合性はまだ評価されていません。

<!-- review:begin jp-lf-20261225-methylprednisolone-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Methylprednisolone のデータには医薬品コードが 9 件あり、うち有効が 9 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 注用５００ｍｇ （溶解液付） | 1 |
| 規格・剤形 | 注用４０ｍｇ （溶解液付） | 1 |
| 規格・剤形 | 錠２ｍｇ | 1 |
| 規格・剤形 | 注４０ｍｇ １ｍＬ | 1 |
| 規格・剤形 | 軟膏 | 1 |
| 規格・剤形 | 注用１２５ｍｇ （溶解液付） | 1 |
| 規格・剤形 | 注用１０００ｍｇ １ｇ（溶解液付） | 1 |
| 規格・剤形 | 注２０ｍｇ １ｍＬ | 1 |
| 規格・剤形 | ほか 1 種類 | 1 |
| 単剤／配合剤 | 単剤 | 9 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 9 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-methylprednisolone-1 -->

## 安全性に関する考慮事項

**薬物相互作用**（今回のデータでは 100 件を確認。主なものは以下のとおり）

- **Major**：ブプロピオン、クラリスロマイシン
- **Moderate**：
  - 血糖降下薬（メトホルミン、ピオグリタゾン、アカルボース、SGLT2 阻害薬、DPP-4 阻害薬、GLP-1 受容体作動薬など）。ステロイドによる血糖上昇で、効果が弱まる可能性があります。
  - アムホテリシン B、アプレピタント、アセチルサリチル酸、ビサコジルなど

全身投与では、高血糖、高血圧、感染症などへの注意が一般に必要です。具体的な警告や禁忌については、添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 予測の根拠は TxGNN モデルのスコアのみで、この疾患を直接検討した臨床試験や文献がありません。
- 現段階では、開発や適応拡大の判断に進める材料が不足しています。

**進める場合に必要なもの：**
- ムチン沈着性脱毛症に対するグルココルチコイド使用の症例報告や治療成績の文献調査
- 詳細な作用機序データの補充
- 添付文書の警告・禁忌情報の取得と、局所投与を含む投与経路の適合性評価
- 小規模な探索的研究の可否の検討

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: methylprednisolone prescribing information, American Health Packaging](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=97256c7e-5694-4148-926f-594b9d5c34f4) |
| 2026-12-01 | 「日本では 9 件の承認がすべて有効で、市販中です。」→件数と状態はクイック概要と下表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→内服：内分泌疾患、膠原病、アレルギー性疾患、血液疾患などの副腎皮質ホルモン適応疾患／注射（… | 訂正 | [添付文書（効能又は効果）：メドロール錠2mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00053639、2026年3月 改訂（第5版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00053639)；[添付文書（効能又は効果）：ソル・メドロール静注用40mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00055581、2026年3月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00055581)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 9 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 9 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：デポ・メドロール水懸、メドロール

**販売名（規格別）**：デポ・メドロール水懸注20mg 1mL、デポ・メドロール水懸注40mg 1mL、メドロール錠2mg、メドロール錠4mg

**配合剤（この成分を含む）**：ネオメドロールEE軟膏
<!-- brand-names:end -->

