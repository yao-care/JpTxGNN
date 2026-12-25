---
layout: default
title: Leflunomide
parent: モデル予測のみ
nav_order: 204
evidence_level: L5
indication_count: 2
monitor_inn: "Leflunomide"
predicted_indications: ["brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome"]
last_modified_at: 2026-12-01
description: "Leflunomide：予測新適応症は短指症・合指症症候群 (brachydactyly-syndactyly syndrome)（エビデンスレベル L5）。薬価基準の品目：3 件（現在収載 3 件）"
---

# Leflunomide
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

## レフルノミド：DHODH阻害薬（ピリミジン合成阻害） → 短指症・合指症症候群 (brachydactyly-syndactyly syndrome)
{: .text-alpha }

## 一言要約

レフルノミドは、活性代謝物テリフルノミドを介してジヒドロオロト酸脱水素酵素（DHODH）を阻害し、増殖の速い細胞のピリミジン合成を抑える薬です。
TxGNN モデルは**短指症・合指症症候群 (brachydactyly-syndactyly syndrome)** に有効である可能性を予測していますが、関連する臨床試験・文献は現時点でなく、**モデル予測のみ（エビデンスレベル L5）**の段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 関節リウマチ |
| 予測新規適応症 | 短指症・合指症症候群 (brachydactyly-syndactyly syndrome) |
| TxGNN 予測スコア | 0.9993 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 3 件／全 3 件） |
| 承認番号数 | 3 件（有効 3 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-leflunomide-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（アラバ錠10mg）の効能又は効果は「関節リウマチ」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：アラバ錠10mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00049738、2026年9月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00049738)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-leflunomide-1 -->

## この予測が妥当である理由

現在、詳細な作用機序データ（original_moa）は登録されていません。一般的な薬理知識として、レフルノミドの活性代謝物テリフルノミドは DHODH を阻害し、ピリミジン合成を抑えることで、増殖の活発な細胞の働きを抑制します。

しかし、この作用が短指症・合指症症候群に見られる四肢パターン形成の異常にどう結びつくのかを示すデータは、今回まとめた情報の中にはありません。0.9993 というスコアはモデルによる計算上の予測であり、機序的な裏付けや臨床的根拠を示すものではありません。

また、既存薬との疾患上の類似性についても、現時点では評価が保留されています。

<!-- review:begin jp-lt-20261225-leflunomide-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Leflunomide を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT00476996](https://clinicaltrials.gov/study/NCT00476996) | A Study of Ocrelizumab Compared to Placebo in Patients With Active Rheumatoid Arthritis Who Don't Have a Response to Anti-TNF-α Therapy (SCRIPT) | Phase 3 | Terminated | 836 | Seihoku Chuoh Hospital; Department Of Rheumatology • Univ. of Occupational and Environmental Health; Rheumatology, Clinical Immunology and Medicine • National Hospital Organization Kyushu Medical Center; Rheumatology and Internal Medicine ほか 11 施設 | 2007-05-15 – 2018-05-14 |
| [NCT02373202](https://clinicaltrials.gov/study/NCT02373202) | A Study Assessing the Safety and Efficacy of Sarilumab Added to Non-MTX DMARDs or as Monotherapy in Japanese Patients With Active Rheumatoid Arthritis… | Phase 3 | Completed | 91 | Investigational Site Number 392010 • Investigational Site Number 392001 • Investigational Site Number 392070 ほか 37 施設 | 2015-02 – 2016-11 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 2 件のうち 2 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-leflunomide-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620000417 | アラバ錠２０ｍｇ | 有効 |
| 620000418 | アラバ錠１００ｍｇ | 有効 |
| 620000416 | アラバ錠１０ｍｇ | 有効 |

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-leflunomide-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Leflunomide のデータには医薬品コードが 3 件あり、うち有効が 3 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠２０ｍｇ | 1 |
| 規格・剤形 | 錠１００ｍｇ | 1 |
| 規格・剤形 | 錠１０ｍｇ | 1 |
| 単剤／配合剤 | 単剤 | 3 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 3 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-leflunomide-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：相互作用データベースに 100 件の登録があります。主なものは次のとおりです。
  - 重大（Major）：アカルボース、ヒドロコルチゾン、ピオグリタゾン、ブプロピオン、トリアムシノロン、アセチルサリチル酸、デキサメタゾン、ベタメタゾン、ブデソニド、ケノデオキシコール酸、クラリスロマイシン、ミノサイクリン、オキサンドロロン、オキシメトロン、ナルトレキソン
  - 中等度（Moderate）：メトロニダゾール、クロルプロパミド、アセトヘキサミド
  - 軽微（Minor）：硫酸亜鉛、酢酸亜鉛

上記以外の警告・禁忌については、添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
関連する臨床試験・文献がなく、機序的な説明も示されていないため、スコアが高くてもモデル予測の域を出ません。現段階で開発を進める根拠は不十分です。

**進める場合に必要なもの：**
- 添付文書（PMDA）の警告・禁忌情報の取得と解析
- 詳細な作用機序（MOA）データの補充
- DHODH 阻害と短指症・合指症症候群の病態との機序的関連を示す前臨床研究
- 本疾患を直接対象とした臨床試験または文献の調査

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→関節リウマチ… | 訂正 | [添付文書（効能又は効果）：アラバ錠10mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00049738、2026年9月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00049738)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 3 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 2 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：アラバ

**販売名（規格別）**：アラバ錠100mg、アラバ錠10mg、アラバ錠20mg
<!-- brand-names:end -->

