---
layout: default
title: Dutasteride
parent: モデル予測のみ
nav_order: 106
evidence_level: L5
indication_count: 10
monitor_inn: "Dutasteride"
predicted_indications: ["Ambras type hypertrichosis universalis congenita", "hypertrichosis (disease)", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "diffuse alopecia areata", "migraine with brainstem aura", "familial isolated trichomegaly"]
last_modified_at: 2026-12-01
description: "Dutasteride：予測新適応症はアンブラス型先天性全身性多毛症 (Ambras type hypertrichosis universalis congenita)（エビデンスレベル L5）。既存適応症：前立腺肥大症"
---

# Dutasteride
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **10** 件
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

## デュタステリド：前立腺肥大症からアンブラス型先天性全身性多毛症へ
{: .text-alpha }

## 一言要約

デュタステリドは 5α還元酵素阻害薬で、元々前立腺肥大症の治療に使用されていました。
TxGNN モデルは **アンブラス型先天性全身性多毛症 (Ambras type hypertrichosis universalis congenita)** に有効である可能性を予測していますが、この適応症に直接関連する臨床試験・文献はありません。
現時点のエビデンスはモデル予測のみ（**臨床試験 0 件、文献 0 編**）です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 前立腺肥大症 |
| 予測新規適応症 | アンブラス型先天性全身性多毛症 (Ambras type hypertrichosis universalis congenita) |
| TxGNN 予測スコア | 1.0000 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 19 件／全 19 件） |
| 承認番号数 | 19 件（有効 19 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201o-dutasteride-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／前立腺肥大症治療薬、抗アンドロゲン薬、5α還元酵素阻害薬」でした。訂正：添付文書（アボルブカプセル0.5mg）の効能・効果は「前立腺肥大症」です。「前立腺肥大症治療薬、抗アンドロゲン薬、5α還元酵素阻害薬」は効能・効果ではなく薬効分類の名称（KEGG の薬効分類）です（2026-12-01 確認）。出典：[添付文書（効能または効果）：アボルブカプセル0.5mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00057014）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00057014)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-dutasteride-1 -->

## この予測が妥当である理由

米国 FDA が承認した Dutasteride の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「デュタステリドはテストステロンからDHTへの変換を阻害する。DHTは前立腺の初期発達及びその後の肥大に主として関与するアンドロゲンである。テストステロンは5α還元酵素によりDHTに変換され、この酵素には1型及び2型の2つのアイソフォームが存在する。」英語原文："Dutasteride inhibits the conversion of testosterone to DHT. DHT is the androgen primarily responsible for the initial development and subsequent enlargement of the prostate gland. Testosterone is converted to DHT by the enzyme 5 alpha-reductase, which exists as 2 isoforms, type 1 and type 2."（[DailyMed: dutasteride prescribing information, Strides Pharma Science Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c78d18cf-05df-4154-b2f9-39cc374ca9e3)、版 2026-08-27、参照日 2026-11-19）。既知の情報によると、デュタステリドは 5α還元酵素（1型・2型）を阻害してジヒドロテストステロン (DHT) を低下させる薬剤で、前立腺肥大症での有効性が確立されています。

DHT の抑制は理論上、アンドロゲン依存性の毛髪成長に影響し得ます。実際、男性型脱毛症では適応外で使用されることがあります。ただし、アンブラス症候群は染色体・調節領域の遺伝的変化による先天性の毛髪成長異常です。DHT 抑制との関連を示す臨床的・機序的な根拠はなく、今回のスコアは TxGNN モデル(ディープラーニング)によるもので、モデルが学習した関連疾患間の類似性を反映している可能性があり、生物学的な根拠ではありません。機序的な妥当性は弱いと考えられます。

なお、上位 10 件の予測はいずれも直接的な臨床エビデンスを欠いています。次点の「多毛症」も、大部分が非アンドロゲン依存性であるため、根拠は限定的です。

## 文献エビデンス

予測上位の適応症（アンブラス型先天性全身性多毛症）に関する文献はありません。参考として、他の予測適応症で提示された文献は次の 1 編のみです。

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [41714473](https://pubmed.ncbi.nlm.nih.gov/41714473/) | 2026 | Review | American Journal of Clinical Dermatology | 女性の男性型脱毛症の病態、評価、治療のナラティブレビュー。予測順位 8 位の「びまん性円形脱毛症」に紐づく文献ですが、円形脱毛症は自己免疫性で非アンドロゲン依存性のため、関連性は間接的です |

<!-- review:begin jp-lt-20261225-dutasteride-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Dutasteride を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT00056407](https://clinicaltrials.gov/study/NCT00056407) | "REDUCE" - A Clinical Research Study To Reduce The Incidence Of Prostate Cancer In Men Who Are At Increased Risk | Phase 3 | Completed | 8231 | GSK Investigational Site | 2003-03 – 2009-04 |
| [NCT01231607](https://clinicaltrials.gov/study/NCT01231607) | Dutasteride Versus Placebo and Finasteride in Men With Androgenetic Alopecia | Phase 3 | Completed | 917 | GSK Investigational Site | 2010-10-28 – 2012-02-28 |
| [NCT02058368](https://clinicaltrials.gov/study/NCT02058368) | Study to Compare the Efficacy and Safety of Combination Treatment With Dutasteride and Tamsulosin With Tamsulosin Monotherapy, in Men With Moderate to… | Phase 3 | Completed | 607 | GSK Investigational Site | 2014-02-10 – 2017-03-03 |
| [NCT00368979](https://clinicaltrials.gov/study/NCT00368979) | Dutasteride (GI198745) In Benign Prostatic Hyperplasia Subjects | Phase 3 | Completed | 378 | GSK Investigational Site | 2006-02-17 – 2007-12-06 |
| [NCT01831791](https://clinicaltrials.gov/study/NCT01831791) | A Long-term Study to Determine Safety and Efficacy of Dutasteride in Male Subjects With Androgenetic Alopecia | Phase 3 | Completed | 120 | GSK Investigational Site | 2013-04-14 – 2014-07-19 |
| [NCT02578953](https://clinicaltrials.gov/study/NCT02578953) | Bioequivalence Study of Dutasteride Capsules in Healthy Japanese Male Subjects | Phase 1 | Completed | 36 | GSK Investigational Site | 2015-09-09 – 2015-12-15 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 6 件のうち 6 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-dutasteride-1 -->

## 日本市販情報

件数と状態はクイック概要と下表のとおりです。主な承認は以下のとおりです。

<!-- review:begin jp-lic-20261201s-dutasteride-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では承認 19 件のうち 19 件が有効です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-dutasteride-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 621927601 | アボルブカプセル０．５ｍｇ | 有効 |
| 671927601 | アボルブカプセル０．５ｍｇ（選） | 有効 |
| 622800101 | デュタステリドカプセル０．５ｍｇＡＶ「杏林」 | 有効 |
| 622786601 | デュタステリド錠０．５ｍｇＡＶ「ＹＤ」 | 有効 |
| 622808801 | デュタステリドカプセル０．５ｍｇＡＶ「フソー」 | 有効 |

上表はデータ上の 19 件のうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-dutasteride-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Dutasteride のデータには医薬品コードが 19 件あり、うち有効が 19 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | カプセル０．５ｍｇ | 1 |
| 規格・剤形 | カプセル０．５ｍｇＡＶ「杏林」 | 1 |
| 規格・剤形 | 錠０．５ｍｇＡＶ「ＹＤ」 | 1 |
| 規格・剤形 | カプセル０．５ｍｇＡＶ「フソー」 | 1 |
| 規格・剤形 | カプセル０．５ｍｇＡＶ「ＤＳＥＰ」 | 1 |
| 規格・剤形 | カプセル０．５ｍｇＡＶ「サワイ」 | 1 |
| 規格・剤形 | カプセル０．５ｍｇＡＶ「ＪＧ」 | 1 |
| 規格・剤形 | カプセル０．５ｍｇＡＶ「ニプロ」 | 1 |
| 規格・剤形 | ほか 11 種類 | 11 |
| 単剤／配合剤 | 単剤 | 19 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 19 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-dutasteride-1 -->

## 安全性に関する考慮事項

- **禁忌（ナレッジグラフ由来、添付文書の記載ではありません）**：多系統萎縮症、体位性頻脈症候群、起立性低血圧、肝疾患、胆嚢疾患、持続勃起症、術中虹彩緊張低下症候群
- **妊娠に関する注意**：デュタステリドは胎児の発育への影響のため妊娠中は禁忌です。先天性疾患（ダンディ・ウォーカー症候群など）を対象とする場合は特に重大な懸念となります。
- **薬物相互作用**（合計 100 件、うち主要なもの）：
  - 中等度：アプレピタント、シメチジン、クラリスロマイシン、クロトリマゾール、ミコナゾール
  - 上記以外は重症度が不明です。

警告および禁忌の詳細は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 予測スコアは非常に高いものの、裏付けとなる臨床試験や文献がなく、機序的な関連性も弱いため、現時点では評価を進める根拠が不足しています。
- 日本での件数と状態はクイック概要と日本市販情報の表にあります。

<!-- review:begin jp-lic-20261201s-dutasteride-2 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では販売されており、承認 19 件のうち 19 件が有効です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-dutasteride-2 -->

**進める場合に必要なもの：**
- 添付文書（警告・禁忌）の取得と解析
- 詳細な作用機序データ（MOA）の補充
- DHT 抑制と多毛症・毛幹異常との関連を示す前臨床・機序研究
- より機序的に妥当な予測候補（毛髪関連の適応症など）の再評価
- 妊娠・胎児への影響を踏まえた対象集団の安全性評価

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: dutasteride prescribing information, Strides Pharma Science Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c78d18cf-05df-4154-b2f9-39cc374ca9e3) |
| 2026-12-01 | 「日本では承認 19 件のうち 19 件が有効です。」→件数と状態はクイック概要と下表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 「- 日本では販売されており、承認 19 件のうち 19 件が有効です。」→- 日本での件数と状態はクイック概要と日本市販情報の表にあります。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：前立腺肥大症治療薬、抗アンドロゲン薬、5α還元酵素阻害薬→前立腺肥大症 | 訂正 | [添付文書（効能または効果）：アボルブカプセル0.5mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00057014）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00057014)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：前立腺肥大症治療薬、抗アンドロゲン薬、5α還元酵素阻害薬→前立腺肥大症 | 訂正 | [添付文書（効能または効果）：アボルブカプセル0.5mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00057014）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00057014)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 19 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 6 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：アボルブ、ザガーロ

**販売名（規格別）**：アボルブカプセル0.5mg、デュタステリド0.5mgカプセル、デュタステリドカプセル0.5mgAV、デュタステリド錠0.5mgAV
<!-- brand-names:end -->

