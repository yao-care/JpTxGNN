---
layout: default
title: Ascorbic Acid
parent: モデル予測のみ
nav_order: 30
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Ascorbic Acid：予測新適応症は非症候性食道奇形 (Non-syndromic esophageal malformation)（エビデンスレベル L5）。既存適応症：アスコルビン酸欠乏症、壊血病"
monitor_inn: "Ascorbic acid"
predicted_indications: ["non-syndromic esophageal malformation", "esophageal disease", "congenital prothrombin deficiency", "injury", "biotin metabolic disease", "segmental odontomaxillary dysplasia", "perinatal disease", "florid cemento-osseous dysplasia", "disease by subcellular system affected"]
---

# Ascorbic Acid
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

## アスコルビン酸：アスコルビン酸欠乏症・壊血病から非症候性食道奇形へ
{: .text-alpha }

## 一言要約

アスコルビン酸（ビタミン C）は、元々アスコルビン酸欠乏症と壊血病の治療に使われてきた薬です。
TxGNN モデルは**非症候性食道奇形 (non-syndromic esophageal malformation)** に有効である可能性を高いスコアで予測しています。
ただし、この予測を裏付ける**臨床試験は 0 件、文献も 0 編**で、現時点ではモデル予測のみです。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | アスコルビン酸欠乏症、壊血病 |
| 予測新規適応症 | 非症候性食道奇形 (Non-syndromic esophageal malformation) |
| TxGNN 予測スコア | 0.9996 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 3 件／全 3 件） |
| 承認番号数 | 3 件（有効 3 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Ascorbic Acid の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「壊血病（ビタミンCの重度欠乏により生じる疾患）の症状および徴候の治療におけるアスコルビン酸の正確な作用機序は不明であるが、壊血病患者へのアスコルビン酸の投与により、体内のアスコルビン酸プールが回復すると考えられている。」英語原文："The exact mechanism of action of ascorbic acid for the treatment of symptoms and signs of scurvy (a disorder caused by severe deficiency in vitamin C) is unknown; however, administration of ascorbic acid in patients with scurvy is thought to restore the body pool of ascorbic acid."（[DailyMed: ascorbic acid prescribing information, Zydus Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f0b683f8-189b-4a3f-9ffe-f91df6d798b6)、版 2026-09-03、参照日 2026-11-19）。アスコルビン酸は必須ビタミンで、コラーゲン合成に関わる水酸化酵素の補因子として働き、抗酸化物質でもあります。欠乏症である壊血病に対する有効性は確立しています。

一方、非症候性食道奇形は、食道が先天的に構造異常を起こす疾患です。アスコルビン酸との機序的な接点は見当たりません。栄養素の補充や抗酸化作用で、胎生期に決まる構造異常を是正できるとは考えにくいです。

高いスコアはTxGNN モデル（深層学習）による予測にすぎません。臨床的・機序的な裏付けは確認できず、妥当性は低いと評価します。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620721001 | シーピー配合顆粒 | 有効 |
| 620720901 | シナール配合顆粒 | 有効 |

上表はデータ上の 3 件のうち 2 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-ascorbic_acid-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Ascorbic Acid のデータには医薬品コードが 3 件あり、うち有効が 3 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 顆粒 | 2 |
| 規格・剤形 | 錠 | 1 |
| 単剤／配合剤 | 配合剤 | 3 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 3 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-ascorbic_acid-1 -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連疾患**（添付文書の記載ではありません）：高血圧、てんかん、腎疾患、肝疾患、胆嚢疾患、消化性潰瘍、関節リウマチ、全身性エリテマトーデス、多発性硬化症、糖尿病、糖尿病性ケトアシドーシス、無尿、高カルシウム血症、腎石灰化症、血液凝固疾患、鎌状赤血球症、原発性高シュウ酸尿症、遺伝性ヘモクロマトーシスなど。
- **薬物相互作用**：データ上は 25 件あります。重要度が中等度とされるのは次の薬剤です。
  - アンフェタミン、デキストロアンフェタミン、リスデキサンフェタミン、メタンフェタミン、ベンズフェタミン
  - 水酸化アルミニウム
  - ボルテゾミブ
  - デフェロキサミン

  パクリタキセル、シスプラチン、ドキソルビシン、エチニルエストラジオールなどは軽微とされています。

添付文書に基づく警告・禁忌は確認できていないため、必ず添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 予測スコアは非常に高い一方、臨床試験も文献もなく（L5）、機序的な妥当性も見出せません。
- 日本での件数と状態はクイック概要と日本市販情報の表にあります。なお、今回の予測はTxGNNモデル（深層学習）による研究上の参考情報であり、臨床での有効性を示すものではありません。

<!-- review:begin jp-lic-20261201s-ascorbic_acid-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では有効な承認が3件中3件あり、販売されています。ただし、」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-ascorbic_acid-1 -->

**進める場合に必要なもの：**
- 添付文書に基づく警告・禁忌などの安全性情報（PMDA）
- 詳細な作用機序データ（DrugBank）と、食道奇形との機序的な関連の検証
- 前臨床または疫学レベルの裏付けとなるエビデンス

**参考：他の予測候補**
この候補より裏付けが厚いものがあります。
- 「損傷 (injury)」：Phase 2 の臨床試験が複数あります（敗血症性急性肺損傷など）。
- 「食道疾患」：文献は多いものの、ラットの逆流モデルで発がん促進が示唆されるなど、安全性上の懸念があります。

優先的に検討するなら、これらの候補のほうが現実的です。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: ascorbic acid prescribing information, Zydus Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f0b683f8-189b-4a3f-9ffe-f91df6d798b6) |
| 2026-12-01 | 「- 日本では有効な承認が3件中3件あり、販売されています。ただし、」→- 日本での件数と状態はクイック概要と日本市販情報の表にあります。なお、 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 3 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**配合剤（この成分を含む）**：シナール配合錠、シナール配合顆粒、シーピー配合顆粒
<!-- brand-names:end -->

