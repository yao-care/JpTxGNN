---
layout: default
title: Adalimumab
parent: モデル予測のみ
nav_order: 18
evidence_level: L5
indication_count: 3
monitor_inn: "Adalimumab"
predicted_indications: ["hypermobility of coccyx", "Kummell disease", "vertebral disease"]
last_modified_at: 2026-12-01
description: "Adalimumab：予測新適応症は尾骨過可動症 (hypermobility of coccyx)（エビデンスレベル L5）。薬価基準の品目：20 件（現在収載 20 件）"
---

# Adalimumab
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **3** 件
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

## アダリムマブ：TNF-α阻害抗体医薬 → 尾骨過可動症 (hypermobility of coccyx)
{: .text-alpha }

## 一言要約

アダリムマブは、炎症性サイトカインである TNF-α を標的とする抗体医薬で、日本で市販されています。
TxGNN モデルは**尾骨過可動症 (hypermobility of coccyx)** に有効である可能性を予測しています。ただし、この予測を直接支持する臨床試験や文献は、今回まとめたデータには **ありません**。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 既存治療で効果不十分な関節リウマチ（関節の構造的損傷の防止を含む）、化膿性汗腺炎、壊疽性膿皮症、尋常性乾癬・乾癬性関節炎・膿疱性乾癬、強直性脊椎炎、X線基準を満たさない体軸性脊椎関節炎、多関節に活動性を有する若年性特発性関節炎、腸管型ベーチェット病、非感染性の中間部・後部又は汎ぶどう膜炎／中等症又は重症の活動期にあるクローン病の寛解導入及び維持療法、中等症又は重症の潰瘍性大腸炎の治療（いずれも既存治療で効果不十分な場合に限る）（製剤により効能が異なる） |
| 予測新規適応症 | 尾骨過可動症 (hypermobility of coccyx) |
| TxGNN 予測スコア | 0.9977 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 20 件／全 20 件） |
| 承認番号数 | 20 件（有効 20 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-adalimumab-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（ヒュミラ皮下注20mgシリンジ0.2mL）の効能又は効果は「既存治療で効果不十分な関節リウマチ（関節の構造的損傷の防止を含む）、化膿性汗腺炎、壊疽性膿皮症、尋常性乾癬・乾癬性関節炎・膿疱性乾癬、強直性脊椎炎、X線基準を満たさない体軸性脊椎関節炎、多関節に活動性を有する若年性特発性関節炎、腸管型ベーチェット病、非感染性の中間部・後部又は汎ぶどう膜炎／中等症又は重症の活動期にあるクローン病の寛解導入及び維持療法、中等症又は重症の潰瘍性大腸炎の治療（いずれも既存治療で効果不十分な場合に限る）（製剤により効能が異なる）」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ヒュミラ皮下注20mgシリンジ0.2mL 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00068024、2026年7月 改訂（第8版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00068024)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-adalimumab-1 -->

## この予測が妥当である理由

米国 FDA が承認した Adalimumab の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「アダリムマブ製剤はTNF-αに特異的に結合し、TNF-αと細胞表面のTNF受容体p55およびp75との相互作用を阻害する。また、アダリムマブ製剤はin vitroにおいて、補体存在下で膜型TNF発現細胞を溶解する。」英語原文："Adalimumab products bind specifically to TNF-alpha and block its interaction with the p55 and p75 cell surface TNF receptors. Adalimumab products also lyse surface TNF expressing cells in vitro in the presence of complement."（[DailyMed: Simlandi (adalimumab-ryvk) prescribing information, Teva Pharmaceuticals USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=12f609c9-2088-bb05-e063-6394a90a9ecc)、版 2026-11-11、参照日 2026-11-19）。既知の情報によると、アダリムマブは TNF-α を阻害して炎症を抑える抗体医薬です。

ただし、尾骨過可動症は主に力学的な問題（靭帯や関節の不安定性）です。TNF-α を介した炎症が主因とは言えず、TNF-α 阻害との機序的な関連は確立していません。現時点で、この予測を支える根拠は TxGNN のスコアだけです。したがって、機序面からの妥当性は十分に示せていません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

<!-- review:begin jp-lt-20261225-adalimumab-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Adalimumab を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT03505008](https://clinicaltrials.gov/study/NCT03505008) | Evaluation of the Optimal MTX Dose as an Add-on Therapy to Adalimumab for RA Patients in Japan, South Korea and Taiwan | Phase 4 | Completed | 300 | Fujita Health University Hospital • Chiba University Hospital • Hiroshima University Hospital ほか 9 施設 | 2018-04-18 – 2021-05-11 |
| [NCT01270035](https://clinicaltrials.gov/study/NCT01270035) | Efficacy and Safety of Adalimumab 80 mg Every Other Week With Methotrexate | Phase 4 | Unknown | 40 | Saitama Medical Center • Keio University Hospital | 2011-01 |
| [NCT02889796](https://clinicaltrials.gov/study/NCT02889796) | Filgotinib in Combination With Methotrexate in Adults With Moderately to Severely Active Rheumatoid Arthritis Who Have an Inadequate Response to Metho… | Phase 3 | Completed | 1759 | Chiba • Fukuoka • Hiroshima ほか 33 施設 | 2016-08-30 – 2019-06-20 |
| [NCT03104400](https://clinicaltrials.gov/study/NCT03104400) | A Study Comparing Upadacitinib (ABT-494) to Placebo and to Adalimumab in Participants With Psoriatic Arthritis Who Have an Inadequate Response to at L… | Phase 3 | Completed | 1705 | Nagoya City University Hospital /ID# 162564 • Fukuoka University Hospital /ID# 162086 • Hospital of the University of Occupational and Environmental Health /ID# 161473 ほか 3 施設 | 2017-04-27 – 2024-09-09 |
| [NCT01710358](https://clinicaltrials.gov/study/NCT01710358) | A Study in Moderate to Severe Rheumatoid Arthritis | Phase 3 | Completed | 1307 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2012-10 – 2015-09 |
| [NCT02065622](https://clinicaltrials.gov/study/NCT02065622) | Study to Evaluate the Safety and Efficacy of Two Adalimumab Dosing Regimens in Subjects With Moderate to Severe Ulcerative Colitis | Phase 3 | Completed | 952 | Yokoyama IBD Clinic /ID# 151560 • Nagoya City University Hospital /ID# 124517 • Toho University Sakura Medical Center /ID# 124497 ほか 21 施設 | 2014-03-27 – 2019-11-11 |
| [NCT03259074](https://clinicaltrials.gov/study/NCT03259074) | Effect of Secukinumab on Radiographic Progression in Ankylosing Spondylitis as Compared to GP2017 (Adalimumab Biosimilar) | Phase 3 | Completed | 859 | Novartis Investigative Site | 2017-11-30 – 2021-11-29 |
| [NCT03895203](https://clinicaltrials.gov/study/NCT03895203) | A Study to Test the Efficacy and Safety of Bimekizumab in the Treatment of Subjects With Active Psoriatic Arthritis | Phase 3 | Completed | 852 | Pa0010 20035 • Pa0010 20036 • Pa0010 20045 ほか 11 施設 | 2019-04-03 – 2022-07-11 |
| [NCT02480153](https://clinicaltrials.gov/study/NCT02480153) | A Study Of PF-06410293 (Adalimumab-Pfizer) And Adalimumab (Humira®) In Combination With Methotrexate In Subjects With Active Rheumatoid Arthritis (REF… | Phase 3 | Completed | 597 | Anjo Kosei Hospital • Inoue Hospital • National Hospital Organization Asahikawa Medical Center ほか 9 施設 | 2015-06-25 – 2017-12-06 |
| [NCT05814627](https://clinicaltrials.gov/study/NCT05814627) | Study to Assess Change in Disease Activity and Adverse Events of Oral Upadacitinib Compared to Subcutaneous Adalimumab in Adult Participants With Mode… | Phase 3 | Completed | 487 | Japan Organization of Occupational Health and Safety Chubu Rosai Hospital /ID# 252836 • Daido Clinic - Nagoya /ID# 253058 • Kashiwa Kousei General Hospital /ID# 270033 ほか 18 施設 | 2023-06-15 – 2026-07-15 |
| [NCT01695239](https://clinicaltrials.gov/study/NCT01695239) | A Study of Ixekizumab in Participants With Active Psoriatic Arthritis | Phase 3 | Completed | 417 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2012-12 – 2017-09 |
| [NCT00647491](https://clinicaltrials.gov/study/NCT00647491) | A Study of Adalimumab in Adult Japanese Subjects With Rheumatoid Arthritis | Phase 2/3 | Completed | 352 | Aichi • Chiba • Ehime ほか 22 施設 | 2004-02 – 2005-08 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 36 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-adalimumab-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622509801 | ヒュミラ皮下注８０ｍｇシリンジ０．８ｍＬ | 有効 |
| 622509701 | ヒュミラ皮下注４０ｍｇシリンジ０．４ｍＬ | 有効 |
| 622608801 | ヒュミラ皮下注４０ｍｇペン０．４ｍＬ | 有効 |
| 622608901 | ヒュミラ皮下注８０ｍｇペン０．８ｍＬ | 有効 |
| 629913601 | アダリムマブＢＳ皮下注４０ｍｇシリンジ０．８ｍＬ「第一三共」 | 有効 |

上表はデータ上の 20 件のうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-adalimumab-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Adalimumab のデータには医薬品コードが 20 件あり、うち有効が 20 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 注８０ｍｇシリンジ０．８ｍＬ「ＣＴＮＫ」 | 1 |
| 規格・剤形 | 注２０ｍｇシリンジ０．４ｍＬ「ＦＫＢ」 | 1 |
| 規格・剤形 | 注８０ｍｇシリンジ０．８ｍＬ | 1 |
| 規格・剤形 | 注２０ｍｇシリンジ０．２ｍＬ「ＭＡ」 | 1 |
| 規格・剤形 | 注４０ｍｇシリンジ０．８ｍＬ「第一三共」 | 1 |
| 規格・剤形 | 注４０ｍｇシリンジ０．８ｍＬ「ＦＫＢ」 | 1 |
| 規格・剤形 | 注４０ｍｇシリンジ０．４ｍＬ「ＭＡ」 | 1 |
| 規格・剤形 | 注４０ｍｇペン０．４ｍＬ「ＣＴＮＫ」 | 1 |
| 規格・剤形 | ほか 12 種類 | 12 |
| 単剤／配合剤 | 単剤 | 20 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 20 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-adalimumab-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**（照会結果は計 100 件。以下は確認できた主な組み合わせ）
  - **重大 (Major)**
    - 副腎皮質ステロイド（ベタメタゾン、ブデソニド、デキサメタゾン、ヒドロコルチゾン、プレドニゾロン、プレドニゾン、トリアムシノロン）
    - デフェリプロン
    - 放射性医薬品（イブリツモマブ チウキセタン、イオベングアン(I-131)、トシツモマブ）
  - **中等度 (Moderate)**
    - メトロニダゾール、チニダゾール
    - ロスバスタチン、シンバスタチン
  - **軽微 (Minor)**
    - 酢酸亜鉛、グルコン酸亜鉛、硫酸亜鉛

警告・禁忌の詳細は、添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 予測を直接支持する臨床試験・文献がなく、エビデンスは L5（モデル予測のみ）です。
- TNF-α 阻害と尾骨過可動症の間に確立した機序的関連もありません。

**進める場合に必要なもの：**
- 尾骨過可動症の病態における TNF-α 関与を示す前臨床・機序研究
- 作用機序データの補完
- 添付文書の警告・禁忌情報の整理（安全性スクリーニングの前提）
- 症例報告や観察研究など、対象疾患を直接扱う臨床的知見の収集

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Simlandi (adalimumab-ryvk) prescribing information, Teva Pharmaceuticals USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=12f609c9-2088-bb05-e063-6394a90a9ecc) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→既存治療で効果不十分な関節リウマチ（関節の構造的損傷の防止を含む）、化膿性汗腺炎、壊疽性膿… | 訂正 | [添付文書（効能又は効果）：ヒュミラ皮下注20mgシリンジ0.2mL 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00068024、2026年7月 改訂（第8版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00068024)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 20 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 12 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ヒュミラ

**販売名（規格別）**：アダリムマブBS皮下注20mgシリンジ0.2mL、アダリムマブBS皮下注20mgシリンジ0.4mL、アダリムマブBS皮下注40mgシリンジ0.4mL、アダリムマブBS皮下注40mgシリンジ0.8mL、アダリムマブBS皮下注40mgペン0.4mL、アダリムマブBS皮下注40mgペン0.8mL、アダリムマブBS皮下注80mgシリンジ0.8mL、アダリムマブBS皮下注80mgペン0.8mL、ヒュミラ皮下注20mgシリンジ0.2mL、ヒュミラ皮下注40mgシリンジ0.4mL、ヒュミラ皮下注40mgペン0.4mL、ヒュミラ皮下注80mgシリンジ0.8mL、ヒュミラ皮下注80mgペン0.8mL
<!-- brand-names:end -->

