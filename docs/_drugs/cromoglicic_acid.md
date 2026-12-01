---
layout: default
title: Cromoglicic Acid
parent: モデル予測のみ
nav_order: 81
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-01
description: "Cromoglicic Acid：予測新適応症は潰瘍性直腸S状結腸炎 (Ulcerative Proctosigmoiditis)（エビデンスレベル L5）。既存適応症：気管支喘息、アレルギー性鼻炎、アレルギー性結膜炎、肥満細胞症など（日本の承認適応症テキストはデータなし）"
monitor_inn: "Cromoglicic acid"
predicted_indications: ["ulcerative proctosigmoiditis", "nocardiosis", "rosacea conjunctivitis", "cap polyposis", "cutaneous photosensitivity-lethal colitis syndrome", "undetermined colitis", "pneumocystosis", "osteoarthritis", "allergic urticaria", "neonatal inflammatory skin and bowel disease"]
---

# Cromoglicic Acid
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

## クロモグリク酸：アレルギー性疾患から潰瘍性直腸S状結腸炎へ
{: .text-alpha }

## 一言要約

クロモグリク酸は肥満細胞安定化薬で、元々は気管支喘息、アレルギー性鼻炎、アレルギー性結膜炎、肥満細胞症などの治療に使用されていました。
TxGNN モデルは**潰瘍性直腸S状結腸炎 (Ulcerative Proctosigmoiditis)** に有効である可能性を予測していますが、
現在、この予測を直接支持する臨床試験や文献は**ありません**（モデル予測のみ）。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 気管支喘息、アレルギー性鼻炎、アレルギー性結膜炎、肥満細胞症など（日本の承認適応症テキストはデータなし） |
| 予測新規適応症 | 潰瘍性直腸S状結腸炎 (Ulcerative Proctosigmoiditis) |
| TxGNN 予測スコア | 0.9999 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 11 件／全 12 件） |
| 承認番号数 | 12 件（有効 11 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Cromoglicic Acid の添付文書（Prescribing Information）の「Clinical Pharmacology」の項によると（非公式訳）、「in vitroおよびin vivoの動物試験において、クロモグリク酸ナトリウムは感作肥満細胞からのメディエーター遊離を抑制することが示されている。クロモグリク酸ナトリウムは、肥満細胞からのヒスタミンおよびロイコトリエン（SRS-A）の遊離を抑制することにより作用する。」英語原文："In vitro and in vivo animal studies have shown that cromolyn sodium inhibits the release of mediators from sensitized mast cells. Cromolyn sodium acts by inhibiting the release of histamine and leukotrienes (SRS-A) from the mast cell."（[DailyMed: Gastrocrom (cromolyn sodium) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=00623958-a8fe-47d1-a0d2-0aa4e2f7966e)、版 2024-06-26、参照日 2026-12-01）。既知の情報によると、クロモグリク酸は肥満細胞安定化薬であり、肥満細胞からのヒスタミンなどの化学伝達物質の放出を抑えることで、アレルギー性疾患での有効性が知られています。

潰瘍性大腸炎では、腸粘膜の炎症に肥満細胞の活性化が関与している可能性が指摘されており、機序的に適用可能である可能性があります。ただし、これは間接的な推測にとどまり、この適応症を直接支持する臨床データは今回提供されていません。

なお、予測上位10疾患のうち、アレルギー性蕁麻疹は既存のアレルギー適応症と機序が最も近く、研究課題として注目に値します（エビデンスレベル L4、臨床試験・文献なし）。一方、ノカルジア症やニューモシスチス症などの感染症は、機序的な裏付けがありません。これらのスコアはTxGNNモデル（深層学習）によるもので、モデルが学習した関連疾患間の類似性を反映している可能性があり、生物学的なエビデンスではありません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

潰瘍性直腸S状結腸炎に関する文献は、現在ありません。

## 日本市販情報

本ページのデータ上の承認は、点眼液2%（100 mg/5 mL）の単剤だけです。承認適応症のテキストはデータがありません。

<!-- review:begin jp-lic-20261106-cromoglicic_acid-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「すべて承認整理済みで、現在市販中の製品はありません。いずれも点眼液2%（100 mg/5 mL）の単剤です。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。なお、医薬品マスター（薬価基準収載品目）には、点眼液のほか吸入液（インタール吸入液１％、クロモグリク酸Ｎａ吸入液１％「サワイ」）も収載されています（本ページのデータには含まれていません；2026-11-24 確認）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-cromoglicic_acid-1 -->

<!-- review:begin jp-lic-20261106-cromoglicic_acid-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「※上記は主要5件で、ほかに7件の整理済み承認があります（合計12件）。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-cromoglicic_acid-2 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 621719301 | クロモグリク酸Ｎａ・ＰＦ点眼液２％「日点」 １００ｍｇ５ｍＬ | 有効 |
| 621229301 | クロモグリク酸Ｎａ点眼液２％「トーワ」 １００ｍｇ５ｍＬ | 薬価削除（2026-03-31） |
| 620216401 | クロモグリク酸Ｎａ点眼液２％「センジュ」 １００ｍｇ５ｍＬ | 有効 |
| 620215402 | クロモグリク酸Ｎａ点眼液２％「タカタ」 １００ｍｇ５ｍＬ | 有効 |
| 620215501 | クロモグリク酸Ｎａ点眼液２％「ＴＳ」 １００ｍｇ５ｍＬ | 有効 |

上表はデータ上の 12 件のうち 5 件です。

<!-- licenses:end -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連疾患**（添付文書の記載ではありません）：肝不全、腎疾患、膿尿管症、肝疾患、胆嚢疾患、鼻腔ポリープ
- **薬物相互作用**：100件の相互作用が検出されました。重要度が分類されているものでは、吸入インスリン（速効型）が「中等度」です。そのほか、テオフィリン、フルコナゾール、エリスロマイシン、トラマドール、メトプロロールなど多数が「不明」と分類されています。

詳細な警告・禁忌については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測スコアは高い（0.9999）ものの、臨床試験も文献もなく、モデル予測のみに基づくエビデンスレベル L5 です。

<!-- review:begin jp-lic-20261106-cromoglicic_acid-3 -->

> **確認による訂正（2026-11-06）**：元の記載は「予測スコアは高い（0.9999）ものの、臨床試験も文献もなく、モデル予測のみに基づくエビデンスレベル L5 です。日本では現在市販中の製品もなく、添付文書の警告・禁忌データも未取得のため、現時点では先に進められません。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-cromoglicic_acid-3 -->

**進める場合に必要なもの：**
- 添付文書（PMDA）の警告・禁忌の取得と解析（安全性スクリーニングの前提条件）
- 詳細な薬物作用機序データ（DrugBank など）
- 潰瘍性大腸炎における肥満細胞安定化薬の前臨床・臨床文献の調査
- 投与経路の適合性の評価（現在の日本の製剤は点眼液と吸入液で、腸管への投与には別の剤形が必要）
- 機序的に妥当性の高いアレルギー性蕁麻疹など、他の候補の優先的な検討

<!-- review:begin jp-lic-20261124b-cromoglicic_acid-2 -->

> **確認による訂正（2026-11-24）**：元の記載は「（現在の日本の製剤は点眼液のみで、」でした。訂正：医薬品マスター（薬価基準収載品目）には、点眼液のほか吸入液（インタール吸入液１％など）も収載されています。いずれも腸管への投与には使えない剤形です。出典：[医薬品マスター（全件ファイル y_ALL20261112.zip）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261124b-cromoglicic_acid-2 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「すべて承認整理済みで、現在市販中の製品はありません」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「※上記は主要5件で、ほかに7件の整理済み承認があります（合計12件」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「日本では現在市販中の製品もなく、添付文書の警告・禁忌データも未取得のため、現時点では先に進められません」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-24 | 訂正：日本の製剤は「点眼液のみ」ではない（吸入液もある） | 訂正 | [医薬品マスター（全件ファイル y_ALL20261112.zip）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Gastrocrom (cromolyn sodium) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=00623958-a8fe-47d1-a0d2-0aa4e2f7966e) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**販売名（規格別）**：クロモグリク酸Na・PF点眼液2% 100mg5mL、クロモグリク酸Na吸入液1% 2mL、クロモグリク酸Na点眼液2% 100mg5mL
<!-- brand-names:end -->

