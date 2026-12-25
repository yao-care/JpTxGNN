---
layout: default
title: Golimumab
parent: モデル予測のみ
nav_order: 170
evidence_level: L5
indication_count: 2
monitor_inn: "Golimumab"
predicted_indications: ["hypermobility of coccyx", "Kummell disease"]
last_modified_at: 2026-12-01
description: "Golimumab：予測新適応症は尾骨過可動症 (hypermobility of coccyx)（エビデンスレベル L5）。薬価基準の品目：3 件（現在収載 3 件）"
---

# Golimumab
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

## ゴリムマブ：TNF-α阻害の生物学的製剤 → 尾骨過可動症 (hypermobility of coccyx)
{: .text-alpha }

## 一言要約

ゴリムマブは TNF-α を標的とする抗体医薬で、日本では「シンポニー」として販売されてきました。
TxGNN モデルは**尾骨過可動症 (hypermobility of coccyx)** に有効である可能性を予測していますが、この疾患を直接検討した臨床試験・文献は**0 件**で、モデル予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 既存治療で効果不十分な関節リウマチ（関節の構造的損傷の防止を含む）／中等症から重症の潰瘍性大腸炎の改善及び維持療法（既存治療で効果不十分な場合に限る） |
| 予測新規適応症 | 尾骨過可動症 (hypermobility of coccyx) |
| TxGNN 予測スコア | 0.9967 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 3 件／全 3 件） |
| 承認番号数 | 3 件（有効 3 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-golimumab-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（シンポニー皮下注50mgシリンジ）の効能又は効果は「既存治療で効果不十分な関節リウマチ（関節の構造的損傷の防止を含む）／中等症から重症の潰瘍性大腸炎の改善及び維持療法（既存治療で効果不十分な場合に限る）」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：シンポニー皮下注50mgシリンジ 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00067997、2025年12月 改訂（第8版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00067997)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-golimumab-1 -->

## この予測が妥当である理由

米国 FDA が承認した Golimumab の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「ゴリムマブは、ヒトTNFαの可溶型及び膜結合型の両方の生物活性型に結合するヒトモノクローナル抗体である。この相互作用によりTNFαのその受容体への結合が阻止され、それによってTNFα（サイトカインタンパク質）の生物学的活性が阻害される。」英語原文："Golimumab is a human monoclonal antibody that binds to both the soluble and transmembrane bioactive forms of human TNFα. This interaction prevents the binding of TNFα to its receptors, thereby inhibiting the biological activity of TNFα (a cytokine protein)."（[DailyMed: Simponi (golimumab) prescribing information, Janssen Biotech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f86cb4a7-c358-4136-ae57-b32bda9bba00)、版 2026-11-02、参照日 2026-11-19）。ゴリムマブは TNF-α を阻害する抗体医薬として知られ、炎症性の関節疾患や腸疾患で使われる薬剤です。

一方、尾骨過可動症は主に力学的・外傷性の病態であり、TNF-α 阻害との明確な機序的関連は確認されていません。この予測を支持する根拠は、現時点では TxGNN の予測のみです。既存薬との類似性評価も未実施です。

<!-- review:begin jp-lt-20261225-golimumab-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Golimumab を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT00488631](https://clinicaltrials.gov/study/NCT00488631) | An Efficacy and Safety Study of Golimumab (CNTO 148) in Participants With Moderately to Severely Active Ulcerative Colitis | Phase 3 | Completed | 1228 | Bunkyō City • Chikushinoshi • Fukuoka ほか 12 施設 | 2007-09 – 2015-02 |
| [NCT00487539](https://clinicaltrials.gov/study/NCT00487539) | An Efficacy and Safety Study of Golimumab (CNTO 148) in Participants With Moderately to Severely Active Ulcerative Colitis | Phase 2/3 | Completed | 1065 | Bunkyō City • Chikushinoshi • Fukuoka ほか 12 施設 | 2007-08 – 2010-10 |
| [NCT01863771](https://clinicaltrials.gov/study/NCT01863771) | A Safety and Effectiveness Study of Golimumab in Japanese Patients With Moderately to Severely Active Ulcerative Colitis. | Phase 3 | Completed | 144 | Abiko • Chiba • Chikushinoshi ほか 35 施設 | 2013-03-15 – 2016-01-29 |
| [NCT05242471](https://clinicaltrials.gov/study/NCT05242471) | A Study of Combination Therapy With Guselkumab and Golimumab in Participants With Moderately to Severely Active Crohn's Disease | Phase 2 | Active Not Recruiting | 703 | Asahikawa Medical University Hospital • Tokyo Medical and Dental University Hospital • Fukuoka University Chikushi Hospital ほか 50 施設 | 2022-07-22 – 2029-11-05 |
| [NCT05242484](https://clinicaltrials.gov/study/NCT05242484) | A Study of Combination Therapy With Guselkumab and Golimumab in Participants With Moderately to Severely Active Ulcerative Colitis | Phase 2 | Recruiting | 550 | Asahikawa Medical University Hospital • Tokyo Medical and Dental University Hospital • Fukuoka University Chikushi Hospital ほか 49 施設 | 2022-09-19 – 2029-03-27 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 5 件のうち 5 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-golimumab-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622675801 | シンポニー皮下注５０ｍｇオートインジェクター ０．５ｍＬ | 有効 |
| 622070002 | シンポニー皮下注５０ｍｇシリンジ ０．５ｍＬ | 有効 |

上表はデータ上の 3 件のうち 2 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-golimumab-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Golimumab のデータには医薬品コードが 3 件あり、うち有効が 3 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 注５０ｍｇオートインジェクター ０．５ｍＬ | 1 |
| 規格・剤形 | 注５０ｍｇシリンジ ０．５ｍＬ | 1 |
| 規格・剤形 | 注５０ｍｇシリンジ「Ｆ」 ０．５ｍＬ | 1 |
| 単剤／配合剤 | 単剤 | 3 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 3 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-golimumab-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：データ上、相互作用は合計 100 件が報告されています。主なものは次のとおりです。
  - 重大（Major）：ヒドロコルチゾン、トリアムシノロン、デキサメタゾン、ベタメタゾン、ブデソニド、プレドニゾン、プレドニゾロンなどの副腎皮質ステロイド。デフェリプロン、イオベングアン (I-131)、イブリツモマブ チウキセタン、トシツモマブも重大に分類されています。
  - 中等度（Moderate）：メトロニダゾール、チニダゾール、ロスバスタチン、シンバスタチン。
  - 軽度（Minor）：硫酸亜鉛、酢酸亜鉛、グルコン酸亜鉛。

警告・禁忌については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 尾骨過可動症を直接検討した臨床試験・文献がなく、機序的な裏付けも乏しいため、モデル予測のみの L5 にとどまります。

**進める場合に必要なもの：**
- 添付文書（PMDA）の警告・禁忌の取得と確認
- 詳細な作用機序データ（MOA）の補充
- 尾骨過可動症における TNF-α の関与を示す前臨床・機序研究
- 投与経路の適合性評価と、既存適応症との類似性評価

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Simponi (golimumab) prescribing information, Janssen Biotech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f86cb4a7-c358-4136-ae57-b32bda9bba00) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→既存治療で効果不十分な関節リウマチ（関節の構造的損傷の防止を含む）／中等症から重症の潰瘍性… | 訂正 | [添付文書（効能又は効果）：シンポニー皮下注50mgシリンジ 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00067997、2025年12月 改訂（第8版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00067997)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 3 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 5 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：シンポニー

**販売名（規格別）**：シンポニー皮下注50mgオートインジェクター 0.5mL、シンポニー皮下注50mgシリンジ 0.5mL
<!-- brand-names:end -->

