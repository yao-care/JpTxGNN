---
layout: default
title: Etanercept
parent: モデル予測のみ
nav_order: 141
evidence_level: L5
indication_count: 3
monitor_inn: "Etanercept"
predicted_indications: ["hypermobility of coccyx", "Kummell disease", "vertebral disease"]
last_modified_at: 2026-12-01
description: "Etanercept：予測新適応症は尾骨過可動性 (hypermobility of coccyx)（エビデンスレベル L5）。薬価基準の品目：20 件以上"
---

# Etanercept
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

## エタネルセプト：TNF阻害薬（可溶性TNF受容体融合タンパク質）→ 尾骨過可動性 (hypermobility of coccyx)
{: .text-alpha }

## 一言要約

エタネルセプトは、TNF（腫瘍壊死因子）を阻害する可溶性受容体融合タンパク質で、日本で市販されています。
TxGNN モデルは**尾骨過可動性 (hypermobility of coccyx)** に有効である可能性を予測しています。
ただし、この疾患を直接検討した臨床試験・文献は**0 件**で、現時点の根拠はモデル予測のみです。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 既存治療で効果不十分な関節リウマチ（関節の構造的損傷の防止を含む）／多関節に活動性を有する若年性特発性関節炎 |
| 予測新規適応症 | 尾骨過可動性 (hypermobility of coccyx) |
| TxGNN 予測スコア | 0.9963 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 20 件以上） |
| 承認番号数 | 20 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-etanercept-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（エンブレル皮下注用10mg）の効能又は効果は「既存治療で効果不十分な関節リウマチ（関節の構造的損傷の防止を含む）／多関節に活動性を有する若年性特発性関節炎」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：エンブレル皮下注用10mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00056972、2026年4月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00056972)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-etanercept-1 -->

## この予測が妥当である理由

米国 FDA が承認した Etanercept の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「TNFは天然に存在するサイトカインであり、正常な炎症反応及び免疫反応に関与する。TNFはRA、多関節型JIA、PsA及びASの炎症過程並びにその結果生じる関節病変において重要な役割を果たす。[…] エタネルセプトはp75 TNF受容体の二量体可溶型であり、TNF分子と結合することができる。」英語原文："TNF is a naturally occurring cytokine that is involved in normal inflammatory and immune responses. It plays an important role in the inflammatory processes of RA, polyarticular JIA, PsA, and AS and the resulting joint pathology. […] Etanercept is a dimeric soluble form of the p75 TNF receptor that can bind TNF molecules."（[DailyMed: Enbrel (etanercept) prescribing information, Immunex Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a002b40c-097d-47a5-957f-7a7b1807af7f)、版 2026-05-11、参照日 2026-11-19）。既知の情報では、エタネルセプトは TNF を捕捉して炎症シグナルを抑える生物学的製剤です。この働きは、TNF が関与する炎症性疾患で有効性が確立されています。

一方、尾骨過可動性は主に力学的・外傷性の病態で、TNF 主導の炎症性疾患とは言えません。そのため、今回の予測に対して明確な機序上の関連は確認できませんでした。現時点の根拠は TxGNN の予測のみです。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

<!-- review:begin jp-lt-20261225-etanercept-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Etanercept を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT02115750](https://clinicaltrials.gov/study/NCT02115750) | Comparison of CHS-0214 to Enbrel (Etanercept) in Patients With Rheumatoid Arthritis (RA) | Phase 3 | Completed | 647 | Nagoya University Hospital • Inoue Hospital • Hiroshima Clinic ほか 37 施設 | 2014-05 – 2016-05 |
| [NCT00445770](https://clinicaltrials.gov/study/NCT00445770) | Study Evaluating the Efficacy and Safety of Etanercept and Methotrexate in Japanese Subjects With Rheumatoid Arthritis | Phase 3 | Completed | 550 | Pfizer Investigational Site | 2006-07 – 2010-07 |
| [NCT02308163](https://clinicaltrials.gov/study/NCT02308163) | A Study to Evaluate Safety and Efficacy of ASP015K in Patients With Rheumatoid Arthritis (RA) Who Had an Inadequate Response to DMARDs | Phase 3 | Completed | 509 | JP00037 • JP00109 • JP00130 ほか 129 施設 | 2014-08-08 – 2017-11-22 |
| [NCT02471144](https://clinicaltrials.gov/study/NCT02471144) | Pediatric Study in Children and Adolescents With Severe Plaque Psoriasis | Phase 3 | Completed | 162 | Novartis Investigative Site | 2015-09-29 – 2023-03-30 |
| [NCT00484237](https://clinicaltrials.gov/study/NCT00484237) | A Study Evaluating 10 mg and 25 mg Doses of Etanercept in Patients With Rheumatoid Arthritis | Phase 3 | Completed | 80 | Goshogawara • Choseigun • Yotsukaidō ほか 10 施設 | 2007-04 – 2007-12 |
| [NCT00418717](https://clinicaltrials.gov/study/NCT00418717) | Open Label, Dose-Regimen Study Evaluating Etanercept 50 mg Once-Weekly In Japanese Subjects With RA | Phase 3 | Completed | 42 | Nunoya-cho Goshogawara • Kokubu, Kurume • Inomachi Takasaki ほか 9 施設 | 2007-02 – 2007-12 |
| [NCT03792841](https://clinicaltrials.gov/study/NCT03792841) | Safety, Tolerability, Pharmacokinetics, and Efficacy of Acapatamab in Subjects With mCRPC | Phase 1 | Terminated | 212 | National Cancer Center Hospital East • Yokohama City University Medical Center | 2019-02-05 – 2023-06-29 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 7 件のうち 7 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-etanercept-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620002479 | エンブレル皮下注用２５ｍｇ | 有効 |
| 620007231 | エンブレル皮下注２５ｍｇシリンジ０．５ｍＬ | 有効 |
| 621934101 | エンブレル皮下注用１０ｍｇ | 有効 |
| 622003901 | エンブレル皮下注５０ｍｇシリンジ１．０ｍＬ １ｍＬ | 有効 |
| 622242701 | エンブレル皮下注５０ｍｇペン１．０ｍＬ １ｍＬ | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

日本では市販中です。各製品の承認適応症（添付文書の効能又は効果）はクイック概要に記載しています。製品ごとの品目は上表のとおりです。

<!-- review:begin jp-lic-20261124b-etanercept-1 -->

> **確認による訂正（2026-11-24）**：元の記載は「製品ごとの承認情報は、別途プログラムが提示する承認一覧を参照してください。」でした。訂正：製品ごとの品目は本ページの表（医薬品マスターのデータからプログラムで作成）に掲載しています。出典：[医薬品マスター（全件ファイル y_ALL20261112.zip）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261124b-etanercept-1 -->

<!-- review:begin jp-lic-20261201n-etanercept-3 -->

> **確認による訂正（2026-12-01）**：元の記載は「このレポートの元データには、各製品の承認適応症の記載がありません。」でした。訂正：本薬の添付文書には効能又は効果があり、クイック概要の既存適応症に記載しました（jp-lic-20261201n-etanercept-1）。「このレポートの元データには、各製品の承認適応症の記載がありません。」は本サイトのデータに適応症の欄がないことを前提にした記述でした（2026-12-01 確認）。出典：[添付文書（効能又は効果）：エンブレル皮下注用10mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00056972、2026年4月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00056972)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-etanercept-3 -->

<!-- review:begin jp-lf-20261225-etanercept-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Etanercept のデータには医薬品コードが 20 件あり、うち有効が 20 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 注２５ｍｇシリンジ０．５ｍＬ「日医工」 | 1 |
| 規格・剤形 | 注用１０ｍｇ | 1 |
| 規格・剤形 | 注５０ｍｇペン１．０ｍＬ １ｍＬ | 1 |
| 規格・剤形 | 注５０ｍｇシリンジ１．０ｍＬＭＡ １ｍＬ | 1 |
| 規格・剤形 | 注２５ｍｇペン０．５ｍＬ「ＭＡ」 | 1 |
| 規格・剤形 | 注２５ｍｇシリンジ０．５ｍＬ「ＴＹ」 | 1 |
| 規格・剤形 | 注２５ｍｇシリンジ０．５ｍＬ「ＭＡ」 | 1 |
| 規格・剤形 | 注５０ｍｇペン１．０ｍＬ「日医工」 １ｍＬ | 1 |
| 規格・剤形 | ほか 12 種類 | 12 |
| 単剤／配合剤 | 単剤 | 20 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 20 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-etanercept-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：データ上、相互作用は 100 件が報告されています。主なものは次のとおりです。
  - 重大（Major）：副腎皮質ステロイド（ヒドロコルチゾン、プレドニゾン、プレドニゾロン、デキサメタゾン、ベタメタゾン、トリアムシノロン、ブデソニド）、デフェリプロン、放射性医薬品（イオベングアン I-131、イブリツモマブ チウキセタン、トシツモマブ）
  - 中等度（Moderate）：メトロニダゾール、チニダゾール、ロスバスタチン、シンバスタチン
  - 軽微（Minor）：亜鉛製剤（硫酸亜鉛、酢酸亜鉛、グルコン酸亜鉛）

警告・禁忌については、添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
この疾患を直接検討した臨床試験・文献がなく、機序上の関連も確認できません。エビデンスレベルは L5 で、モデル予測のみが根拠です。

**進める場合に必要なもの：**
- 尾骨過可動性に対する TNF 阻害の機序的な妥当性の検討
- 詳細な作用機序データ（MOA）の補充
- 添付文書（警告・禁忌）の取得と安全性スクリーニング
- この疾患を直接対象とした前臨床研究または臨床研究の有無の調査

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Enbrel (etanercept) prescribing information, Immunex Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a002b40c-097d-47a5-957f-7a7b1807af7f) |
| 2026-11-24 | 訂正：品目一覧は「別途提示」ではなく本ページの表に掲載 | 訂正 | [医薬品マスター（全件ファイル y_ALL20261112.zip）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→既存治療で効果不十分な関節リウマチ（関節の構造的損傷の防止を含む）／多関節に活動性を有する… | 訂正 | [添付文書（効能又は効果）：エンブレル皮下注用10mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00056972、2026年4月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00056972)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 正文：「このレポートの元データには、各製品の承認適応症の記載がありま」→「各製品の承認適応症（添付文書の効能又は効果）はクイック概要に」 | 訂正 | [添付文書（効能又は効果）：エンブレル皮下注用10mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00056972、2026年4月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00056972)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 20 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 7 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：エンブレル

**販売名（規格別）**：エタネルセプトBS皮下注10mgシリンジ1.0mLTY 1mL、エタネルセプトBS皮下注10mgシリンジ1.0mL日医工 1mL、エタネルセプトBS皮下注25mgシリンジ0.5mL、エタネルセプトBS皮下注25mgペン0.5mL、エタネルセプトBS皮下注50mgシリンジ1.0mLMA 1mL、エタネルセプトBS皮下注50mgシリンジ1.0mLTY 1mL、エタネルセプトBS皮下注50mgシリンジ1.0mL日医工 1mL、エタネルセプトBS皮下注50mgペン1.0mL 1mL、エタネルセプトBS皮下注用10mg、エタネルセプトBS皮下注用25mg、エンブレル皮下注25mgクリックワイズ用0.5mL、エンブレル皮下注25mgシリンジ0.5mL、エンブレル皮下注25mgペン0.5mL、エンブレル皮下注50mgクリックワイズ用1.0mL 1mL、エンブレル皮下注50mgシリンジ1.0mL 1mL、エンブレル皮下注50mgペン1.0mL 1mL、エンブレル皮下注用10mg、エンブレル皮下注用25mg
<!-- brand-names:end -->

