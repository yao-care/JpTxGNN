---
layout: default
title: Erythromycin
parent: モデル予測のみ
nav_order: 117
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-01
description: "Erythromycin：予測新適応症は点状表層角結膜炎 (Punctate Epithelial Keratoconjunctivitis)（エビデンスレベル L5）。既存適応症：本剤感性菌による皮膚感染症、肺炎、尿道炎、淋菌感染症、梅毒、中耳炎、ジフテリア、百日咳など"
monitor_inn: "Erythromycin"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "exposure keratitis", "lymphogranuloma venereum", "necrotizing ulcerative gingivitis"]
---

# Erythromycin
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **4** 件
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

## エリスロマイシン：感染症から点状表層角結膜炎へ
{: .text-alpha }

## 一言要約

エリスロマイシンはマクロライド系の抗生物質で、元々は淋菌感染症、梅毒、百日咳、ジフテリアなどの細菌感染症の治療に使用されていました。
TxGNN モデルは**点状表層角結膜炎 (Punctate Epithelial Keratoconjunctivitis)** に有効である可能性を予測していますが、裏付けとなるのは **1 編の文献（レビュー）**のみで、臨床試験の登録はありません。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 本剤感性菌による表在性・深在性皮膚感染症、扁桃炎、肺炎、腎盂腎炎、尿道炎、淋菌感染症、梅毒、子宮内感染、中耳炎、猩紅熱、ジフテリア、百日咳など（錠剤はほかに軟性下疳、破傷風など） |
| 予測新規適応症 | 点状表層角結膜炎 (Punctate Epithelial Keratoconjunctivitis) |
| TxGNN 予測スコア | 0.9989 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 7 件／全 7 件） |
| 承認番号数 | 7 件（有効 7 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201o-erythromycin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／抗生物質（タンパク質合成阻害薬）：淋菌感染症、軟性下疳、梅毒、性病性リンパ肉芽腫、猩紅熱、ジフテリア、百日咳、破傷風、ガス壊疽、アメーバ赤痢」でした。訂正：添付文書（エリスロシン錠100mg、エリスロシンドライシロップ10％、エリスロシン点滴静注用500mg）の効能・効果は「本剤感性菌による表在性・深在性皮膚感染症、扁桃炎、肺炎、腎盂腎炎、尿道炎、淋菌感染症、梅毒、子宮内感染、中耳炎、猩紅熱、ジフテリア、百日咳など（錠剤はほかに軟性下疳、破傷風など）」です。「抗生物質（タンパク質合成阻害薬）：淋菌感染症、軟性下疳、梅毒、性病性リンパ肉芽腫、猩紅熱、ジフテリア、百日咳、破傷風、ガス壊疽、アメーバ赤痢」は効能・効果ではなく薬効分類の名称（KEGG の薬効分類）です（2026-12-01 確認）。出典：[添付文書（効能または効果）：エリスロシン錠100mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00049486）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00049486)；[添付文書（効能または効果）：エリスロシンドライシロップ10％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00068356）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00068356)；[添付文書（効能または効果）：エリスロシン点滴静注用500mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00057097）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00057097)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-erythromycin-1 -->

## この予測が妥当である理由

米国 FDA が承認した Erythromycin の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「エリスロマイシンは感受性菌の50Sリボソームサブユニットに結合してタンパク質合成を阻害することにより作用する。核酸合成には影響を及ぼさない。」英語原文："Erythromycin acts by inhibition of protein synthesis by binding 50S ribosomal subunits of susceptible organisms. It does not affect nucleic acid synthesis."（[DailyMed: Ery-Tab (erythromycin) prescribing information, Arbor Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fda44eb6-7901-4b80-ba0b-216f6cacf3fd)、版 2018-12-04、参照日 2026-11-19）。既知の情報によると、エリスロマイシンはマクロライド系抗生物質で、細菌の 50S リボソームサブユニットに結合してタンパク質合成を阻害します。

予測された疾患は、小児の慢性眼瞼角結膜炎などブドウ球菌が関与する眼表面の炎症と関連します。エリスロマイシンには抗菌作用に加えて抗炎症作用があるとされ、こうした炎症の抑制に役立つ可能性があります。

ただし、この機序は推測であり、直接検証した研究はありません。支持材料は 1 編のレビューのみです。

### 参考：その他の予測候補

| 順位 | 予測疾患 | スコア | エビデンスレベル | 補足 |
|------|---------|--------|----------------|------|
| 3 | 兎眼性角膜炎 | 0.9950 | L5 | 提供された文献はエリスロマイシンの評価を行っていない |
| 4 | 性病性リンパ肉芽腫 | 0.9905 | L4 | 既存適応症と一致。文献はレビュー中心で、試験なし |
| 5 | 壊死性潰瘍性歯肉炎 | 0.9900 | L5 | 古い臨床報告と歯科用抗菌薬のレビューのみ |

性病性リンパ肉芽腫は既に日本の既存適応症に含まれるため、新規適応症というより既存適応の再確認に近い位置づけです。

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [11495307](https://pubmed.ncbi.nlm.nih.gov/11495307/) | 2001 | Review | Journal of Pediatric Ophthalmology and Strabismus | 小児の慢性眼瞼角結膜炎の病歴、症状、臨床徴候、治療を論じたレビュー |

<!-- review:begin jp-lt-20261225-erythromycin-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Erythromycin を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT05579366](https://clinicaltrials.gov/study/NCT05579366) | Rinatabart Sesutecan (Rina-S, PRO1184, GEN1184) for Advanced Solid Tumors (GCT1184-01/ PRO1184-001) | Phase 1/2 | Recruiting | 952 | Fukushima Medical University Hospital • Gunma Prefectural Cancer Center • Sapporo Medical University Hospital ほか 6 施設 | 2022-12-07 – 2029-03 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 1 件のうち 1 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-erythromycin-1 -->

## 日本市販情報

件数と状態はクイック概要と下表のとおりです。

<!-- review:begin jp-lic-20261201s-erythromycin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では販売されており、7 件の承認のうち 7 件が有効です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-erythromycin-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620004463 | エリスロマイシン錠２００ｍｇ「サワイ」 | 有効 |
| 620000020 | エリスロシン錠１００ｍｇ | 有効 |
| 620000021 | エリスロシン錠２００ｍｇ | 有効 |

上表はデータ上の 7 件のうち 3 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-erythromycin-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Erythromycin のデータには医薬品コードが 7 件あり、うち有効が 7 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠２００ｍｇ「サワイ」 | 1 |
| 規格・剤形 | 注用５００ｍｇ | 1 |
| 規格・剤形 | 錠１００ｍｇ | 1 |
| 規格・剤形 | 錠２００ｍｇ | 1 |
| 規格・剤形 | 顆粒２０％ ２００ｍｇ | 1 |
| 規格・剤形 | シロップ１０％ １００ｍｇ | 1 |
| 規格・剤形 | シロップＷ２０％ ２００ｍｇ | 1 |
| 単剤／配合剤 | 単剤 | 7 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 7 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-erythromycin-1 -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連疾患**（添付文書の記載ではありません）：QT延長症候群（先天性を含む）、torsades de pointes、ポルフィリン症、腎疾患、肝疾患、胆嚢疾患、血液疾患、剥脱性皮膚炎、クロストリジウム・ディフィシル大腸炎、重症筋無力症、神経筋接合部疾患、葉酸欠乏性貧血、聴覚障害など。
- **薬物相互作用**（DDInter、100 件中、主なもの）：
  - **Major**：ロペラミド、クラリスロマイシン
  - **Moderate**：ファモチジン、シメチジン、ヒドロコルチゾン、デキサメタゾン、ベタメタゾン、ブデソニド、トリアムシノロン、ピオグリタゾン、クロルプロパミド、アロセトロン、アプレピタントなど

警告・禁忌の詳細は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測スコアは高いものの、臨床試験がなく、文献も 1 編のレビューのみで、機序も推測にとどまります。また、添付文書の安全性情報も確認できていません。

**進める場合に必要なもの：**
- PMDA の添付文書（警告・禁忌）の取得と安全性スクリーニング
- 詳細な作用機序データ（MOA）の補充（DrugBank など）
- 点状表層角結膜炎に対するエリスロマイシン（特に点眼・眼軟膏）の有効性を評価した臨床研究の調査
- 眼科用剤形の入手可能性と投与経路の適合性の確認
- QT延長リスクや主要な相互作用を含む患者集団別の安全性モニタリング計画の策定

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Ery-Tab (erythromycin) prescribing information, Arbor Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fda44eb6-7901-4b80-ba0b-216f6cacf3fd) |
| 2026-12-01 | 「日本では販売されており、7 件の承認のうち 7 件が有効です。」→件数と状態はクイック概要と下表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：抗生物質（タンパク質合成阻害薬）：淋菌感染症、軟性下疳、梅毒、性病性リンパ肉芽腫…→本剤感性菌による表在性・深在性皮膚感染症、扁桃炎、肺炎、腎盂腎炎、尿道炎、淋菌感… | 訂正 | [添付文書（効能または効果）：エリスロシン錠100mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00049486）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00049486)；[添付文書（効能または効果）：エリスロシンドライシロップ10％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00068356）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00068356)；[添付文書（効能または効果）：エリスロシン点滴静注用500mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00057097）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00057097)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：抗生物質（タンパク質合成阻害薬）：淋菌感染症、軟性下疳、梅毒、性病性リンパ肉芽腫…→本剤感性菌による皮膚感染症、肺炎、尿道炎、淋菌感染症、梅毒、中耳炎、ジフテリア、… | 訂正 | [添付文書（効能または効果）：エリスロシン錠100mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00049486）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00049486)；[添付文書（効能または効果）：エリスロシンドライシロップ10％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00068356）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00068356)；[添付文書（効能または効果）：エリスロシン点滴静注用500mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00057097）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00057097)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 7 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 1 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**販売名（規格別）**：エリスロシンW顆粒20% 200mg、エリスロシンドライシロップ10% 100mg、エリスロシンドライシロップW20% 200mg、エリスロシン点滴静注用500mg、エリスロシン錠100mg、エリスロシン錠200mg、エリスロマイシン錠200mg
<!-- brand-names:end -->

