---
layout: default
title: Loperamide
parent: モデル予測のみ
nav_order: 191
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-01
description: "Loperamide：予測新適応症は急性伝染性結膜炎 (Acute Contagious Conjunctivitis)（エビデンスレベル L5）。既存適応症：下痢症（小児用細粒は急性下痢症）"
monitor_inn: "Loperamide"
predicted_indications: ["acute contagious conjunctivitis", "amebic dysentery", "conjunctivitis", "gastroduodenitis", "pseudomembranous conjunctivitis", "parasitic conjunctivitis", "chronic follicular conjunctivitis", "conjunctival folliculosis", "serous conjunctivitis except viral", "Angelucci syndrome"]
---

# Loperamide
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

## ロペラミド：止瀉薬（オピオイド受容体作動薬）から急性伝染性結膜炎へ
{: .text-alpha }

## 一言要約

ロペラミドは末梢性のオピオイド受容体作動薬で、元々は止瀉薬・蠕動抑制薬として使用されていました。
TxGNN モデルは**急性伝染性結膜炎 (Acute Contagious Conjunctivitis)** に有効である可能性を予測していますが、この予測を支持する臨床試験・文献は**ありません**。機序的な裏付けも確認できず、現時点ではモデル予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 下痢症（小児用細粒は急性下痢症） |
| 予測新規適応症 | 急性伝染性結膜炎 (Acute Contagious Conjunctivitis) |
| TxGNN 予測スコア | 0.9997 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 9 件／全 10 件） |
| 承認番号数 | 10 件（有効 9 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201o-loperamide-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／止瀉薬、蠕動抑制薬、オピオイド受容体作動薬」でした。訂正：添付文書（ロペミンカプセル1mg、ロペミン小児用細粒0.05％）の効能・効果は「下痢症（小児用細粒は急性下痢症）」です。「止瀉薬、蠕動抑制薬、オピオイド受容体作動薬」は効能・効果ではなく薬効分類の名称（KEGG の薬効分類）です（2026-12-01 確認）。出典：[添付文書（効能または効果）：ロペミンカプセル1mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00051670）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00051670)；[添付文書（効能または効果）：ロペミン小児用細粒0.05％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00051669）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00051669)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-loperamide-1 -->

## この予測が妥当である理由

米国 FDA が承認した Loperamide の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「in vitro試験及び動物試験において、ロペラミド塩酸塩カプセルは腸管運動を抑制し、腸管を通過する水及び電解質の移動に影響を及ぼすことにより作用することが示されている。ロペラミドは腸管壁のオピオイド受容体に結合する。」英語原文："In vitro and animal studies show that loperamide hydrochloride capsules act by slowing intestinal motility and by affecting water and electrolyte movement through the bowel. Loperamide binds to the opiate receptor in the gut wall."（[DailyMed: loperamide hydrochloride prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=74b9893a-18c3-4117-85c2-edab8e7b3b3b)、版 2026-07-09、参照日 2026-11-19）。ロペラミドは末梢性μオピオイド受容体作動薬として消化管の蠕動を抑え、下痢症状を和らげる薬です。

一方、急性伝染性結膜炎は眼の感染性炎症であり、腸管運動を標的とするロペラミドの作用とは結びつきません。眼への作用も、抗菌・抗ウイルス・抗寄生虫活性も知られていません。このスコアは TxGNN モデル（ディープラーニング）によるもので、モデルが学習した関連疾患間の類似性を反映している可能性があり、生物学的な根拠ではありません。

同様に、予測上位 10 件のうち結膜炎関連の 7 件（結膜炎、偽膜性結膜炎、結膜濾胞症、非ウイルス性漿液性結膜炎、寄生虫性結膜炎、慢性濾胞性結膜炎、Angelucci 症候群）も、いずれも機序的な裏付けがありません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

予測第 1 位の急性伝染性結膜炎に関する文献はありません。参考として、予測第 2 位（アメーバ赤痢）と第 4 位（胃十二指腸炎）で得られた文献を示します。いずれも有効性を支持するものではありません。

<!-- review:begin jp-lic-20261106-loperamide-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「日本では現在、販売中の承認はなく、8 件すべてが取消済みです。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-loperamide-1 -->

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [3893119](https://pubmed.ncbi.nlm.nih.gov/3893119/) | 1985 | Review | Am J Med | 急性下痢の非輸液療法のレビュー。経口補液が基本で、各種薬剤が症状を軽減しうる（アメーバ赤痢予測に関連） |
| [17241255](https://pubmed.ncbi.nlm.nih.gov/17241255/) | 2007 | Case series | J Travel Med | ロペラミド多用後に劇症アメーバ性大腸炎（中毒性巨大結腸）を来した症例。蠕動抑制薬の関与が示唆される |
| [41924411](https://pubmed.ncbi.nlm.nih.gov/41924411/) | 2026 | Case series | Cureus | 化学療法後の重度消化管炎症でロペラミドにより呼吸抑制が生じた症例。粘膜障害時に全身曝露が増える可能性 |

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 621370110 | ロペラミド塩酸塩細粒小児用０．０５％「ＮＩＧ」 | 有効 |
| 670003665 | ロペミンカプセル１ｍｇ（選） | 有効 |
| 610461100 | ロペラミド塩酸塩１ｍｇカプセル | 有効 |
| 620425137 | ロペラミド塩酸塩カプセル１ｍｇ「ＮＩＧ」 | 有効 |
| 622311700 | ロペラミド塩酸塩１ｍｇ錠 | 薬価削除（2026-03-31） |

上表はデータ上の 10 件のうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-loperamide-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Loperamide のデータには医薬品コードが 10 件あり、うち有効が 9 件、薬価基準から削除済みが 1 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 細粒小児用０．０５％「ＮＩＧ」 | 1 |
| 規格・剤形 | カプセル１ｍｇ（選） | 1 |
| 規格・剤形 | カプセル | 1 |
| 規格・剤形 | カプセル１ｍｇ「ＮＩＧ」 | 1 |
| 規格・剤形 | カプセル１ｍｇ | 1 |
| 規格・剤形 | カプセル１ｍｇ「サワイ」 | 1 |
| 規格・剤形 | 錠１ｍｇ「あすか」 | 1 |
| 規格・剤形 | 細粒０．１％ | 1 |
| 規格・剤形 | ほか 1 種類 | 1 |
| 単剤／配合剤 | 単剤 | 9 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 9 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-loperamide-1 -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連疾患**（添付文書の記載ではありません）：肝疾患、胆嚢疾患、麻痺性イレウス、腸閉塞、家族性内臓ミオパチー、赤痢、下痢性疾患、感染性下痢症、腸管感染症
- **薬物相互作用**（合計 100 件、Major の主なもの）：アビラテロン、ラニチジン、ホスアンプレナビル、ゲムフィブロジル。Moderate には、コデイン、ジヒドロコデイン、トラマドール、エタノール、抗ヒスタミン薬（クロルフェニラミン、セチリジンなど）が含まれます。オピオイドや中枢抑制薬との併用には特に注意が必要です。
- **文献上の安全性シグナル**：感染性腸炎（アメーバ性大腸炎）での中毒性巨大結腸の悪化、重度の消化管炎症時の呼吸抑制が報告されています。

日本の添付文書の警告・禁忌は今回のデータに含まれていないため、添付文書で確認してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 急性伝染性結膜炎に対する臨床試験・文献はなく、機序的な関連も見いだせないため、モデル予測のみの L5 です。

<!-- review:begin jp-lic-20261106-loperamide-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「急性伝染性結膜炎に対する臨床試験・文献はなく、機序的な関連も見いだせないため、モデル予測のみの L5 です。／日本では販売中の承認がなく、安全性情報も不足しています。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-loperamide-2 -->

**進める場合に必要なもの：**
- 詳細な作用機序データ（MOA）の取得
- 日本の添付文書（警告・禁忌）の取得と安全性評価
- 眼への投与経路の適合性の検討（現状は未評価）
- 結膜炎に対する前臨床での機序検証（ロペラミドの眼局所作用を示す根拠）
- 予測精度の再確認。消化管関連の候補（アメーバ赤痢、胃十二指腸炎）は、現在の文献ではむしろ安全性上の懸念を示しています。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本では現在、販売中の承認はなく、8 件すべてが取消済みです」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「日本では販売中の承認がなく、安全性情報も不足しています」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: loperamide hydrochloride prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=74b9893a-18c3-4117-85c2-edab8e7b3b3b) |
| 2026-12-01 | クイック概要「既存適応症」：止瀉薬、蠕動抑制薬、オピオイド受容体作動薬→下痢症（小児用細粒は急性下痢症） | 訂正 | [添付文書（効能または効果）：ロペミンカプセル1mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00051670）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00051670)；[添付文書（効能または効果）：ロペミン小児用細粒0.05％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00051669）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00051669)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：止瀉薬、蠕動抑制薬、オピオイド受容体作動薬→下痢症（小児用細粒は急性下痢症） | 訂正 | [添付文書（効能または効果）：ロペミンカプセル1mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00051670）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00051670)；[添付文書（効能または効果）：ロペミン小児用細粒0.05％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00051669）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00051669)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 9 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ロペミン

**販売名（規格別）**：ロペミンカプセル1mg、ロペラミド塩酸塩1mgカプセル、ロペラミド塩酸塩1mg錠、ロペラミド塩酸塩カプセル1mg、ロペラミド塩酸塩細粒小児用0.05%、ロペラミド塩酸塩錠1mg
<!-- brand-names:end -->

