---
layout: default
title: Fexofenadine
parent: モデル予測のみ
nav_order: 134
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-01
description: "Fexofenadine：予測新適応症は酒さ性結膜炎 (Rosacea Conjunctivitis)（エビデンスレベル L5）。既存適応症：アレルギー性鼻炎、蕁麻疹、皮膚疾患（湿疹・皮膚炎、皮膚そう痒症、アトピー性皮膚炎）に伴うそう痒"
monitor_inn: "Fexofenadine"
predicted_indications: ["rosacea conjunctivitis"]
---

# Fexofenadine
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **1** 件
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

## フェキソフェナジン：アレルギー性鼻炎・アトピー性皮膚炎から酒さ性結膜炎へ
{: .text-alpha }

## 一言要約

フェキソフェナジンは末梢選択性の H1 受容体拮抗薬で、元々アレルギー性鼻炎とアトピー性皮膚炎の治療に使用されていました。
TxGNN モデルは**酒さ性結膜炎 (Rosacea Conjunctivitis)** に有効である可能性を予測していますが、
現時点で支持する**臨床試験は 0 件、文献も 0 編**で、モデル予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | アレルギー性鼻炎、蕁麻疹、皮膚疾患（湿疹・皮膚炎、皮膚そう痒症、アトピー性皮膚炎）に伴うそう痒 |
| 予測新規適応症 | 酒さ性結膜炎 (Rosacea Conjunctivitis) |
| TxGNN 予測スコア | 0.9985 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 61 件以上） |
| 承認番号数 | 63 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201o-fexofenadine-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／アレルギー性鼻炎、アトピー性皮膚炎（抗アレルギー薬、H1 受容体拮抗薬）」でした。訂正：添付文書（アレグラ錠30mg）の効能・効果は「アレルギー性鼻炎、蕁麻疹、皮膚疾患（湿疹・皮膚炎、皮膚そう痒症、アトピー性皮膚炎）に伴うそう痒」です。「アレルギー性鼻炎、アトピー性皮膚炎（抗アレルギー薬、H1 受容体拮抗薬）」は効能・効果の一部しか載せていないか、薬効分類名を含んでいます（2026-12-01 確認）。出典：[添付文書（効能または効果）：アレグラ錠30mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00070823）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00070823)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-fexofenadine-1 -->

## この予測が妥当である理由

ChEMBL（EMBL-EBI）に登録されている Fexofenadine の作用機序（非公式訳）：「ヒスタミンH1受容体拮抗薬」。英語原文："Histamine H1 receptor antagonist"（[ChEMBL CHEMBL1200618 (fexofenadine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200618)、CC BY-SA 3.0、参照日 2026-12-01）。既知の情報によると、フェキソフェナジンは末梢選択性の H1 受容体拮抗薬で、アレルギー性鼻炎とアトピー性皮膚炎での使用実績があります。ヒスタミンが関与する眼表面の炎症を抑える可能性があるため、機序的に酒さ性結膜炎にも適用できる可能性があります。

ただし、酒さ性結膜炎の主な病態は、マイボーム腺機能不全と自然免疫の調節異常です。ヒスタミン経路の遮断だけで十分な効果が得られるかは不明です。この関連性は TxGNN の予測のみに基づいており、臨床的な裏付けはありません。

参考として、予測上位の他の疾患も、いずれもエビデンスは L5 です。

| 順位 | 予測疾患 | スコア | 妥当性のコメント |
|------|---------|--------|----------------|

<!-- review:begin jp-lt-20261225-fexofenadine-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Fexofenadine を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT02175485](https://clinicaltrials.gov/study/NCT02175485) | Evaluation of Efficacy of Dellegra in Exposure Unit | Phase 4 | Completed | 24 | Investigational Site Number 392-001 | 2014-06 – 2014-06 |
| [NCT01306721](https://clinicaltrials.gov/study/NCT01306721) | Fexofenadine HCL - Pseudoephedrine HCL Combination Versus Allegra in Patients With Seasonal Allergic Rhinitis | Phase 3 | Completed | 520 | Investigational Site Number 392002 • Investigational Site Number 392003 • Investigational Site Number 392001 | 2011-02 – 2011-04 |
| [NCT05263206](https://clinicaltrials.gov/study/NCT05263206) | Efficacy and Safety of Subcutaneous Dupilumab for the Treatment of Adult Participants With Chronic Pruritus of Unknown Origin (CPUO) (LIBERTY-CPUO-CHI… | Phase 3 | Recruiting | 284 | Investigational Site Number : 3920009 • Investigational Site Number : 3920007 • Investigational Site Number : 3920006 ほか 5 施設 | 2022-02-15 – 2027-08-25 |
| [NCT01244217](https://clinicaltrials.gov/study/NCT01244217) | Safety, Efficacy and Pharmacokinetic Study of Allegra in Pediatric Patients With Perennial Allergic Rhinitis (PAR) | Phase 2/3 | Completed | 100 | Sanofi-Aventis Investigational Site Number 392015 • Sanofi-Aventis Investigational Site Number 392012 • Sanofi-Aventis Investigational Site Number 392001 ほか 12 施設 | 2010-10 – 2011-08 |
| [NCT01244230](https://clinicaltrials.gov/study/NCT01244230) | Safety, Efficacy and Pharmacokinetic Study of Allegra in Pediatric Patients With Atopic Dermatitis (AD) | Phase 2/3 | Completed | 100 | Investigational Site Number 392012 • Investigational Site Number 392001 • Investigational Site Number 392010 ほか 10 施設 | 2010-11 – 2011-08 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 5 件のうち 5 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-fexofenadine-1 -->

## 日本市販情報

件数と状態はクイック概要と下表のとおりです。主な記録は以下のとおりです。

<!-- review:begin jp-lic-20261201s-fexofenadine-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「現在、国内で販売されており、有効な承認が 20 件あります。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-fexofenadine-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620004412 | アレグラ錠３０ｍｇ | 有効 |
| 610443040 | アレグラ錠６０ｍｇ | 有効 |
| 622233801 | フェキソフェナジン塩酸塩錠６０ｍｇ「ＹＤ」 | 有効 |
| 622275201 | フェキソフェナジン塩酸塩錠３０ｍｇ「タカタ」 | 有効 |
| 622296501 | フェキソフェナジン塩酸塩錠３０ｍｇ「サワイ」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-fexofenadine-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Fexofenadine のデータには医薬品コードが 63 件あり、うち有効が 61 件、薬価基準から削除済みが 2 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠（類） | 3 |
| 規格・剤形 | 錠３０ｍｇ「トーワ」 | 2 |
| 規格・剤形 | 錠６０ｍｇ「ＹＤ」（類） | 2 |
| 規格・剤形 | 錠３０ｍｇ「トーワ」（類） | 2 |
| 規格・剤形 | 錠６０ｍｇ「トーワ」（類） | 2 |
| 規格・剤形 | 錠６０ｍｇ「ＹＤ」 | 1 |
| 規格・剤形 | 錠３０ｍｇ | 1 |
| 規格・剤形 | 錠３０ｍｇ「タカタ」 | 1 |
| 規格・剤形 | ほか 45 種類 | 45 |
| 単剤／配合剤 | 単剤 | 56 |
| 単剤／配合剤 | 配合剤 | 5 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 61 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-fexofenadine-1 -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連疾患**（添付文書の記載ではなく、モデルの知識グラフに基づく情報）：高血圧、腎疾患、糖尿病、糖尿病性ケトアシドーシス、前立腺肥大症、冠動脈疾患、動脈硬化、閉塞隅角緑内障、甲状腺機能亢進症（バセドウ病を含む）など。
- **薬物相互作用**：100 件が確認されています。主なものは以下のとおりです。
  - 中等度：エリグルスタット、エルクサドリン、ロラピタント、水酸化マグネシウム、水酸化アルミニウム、マガルドレート、炭酸マグネシウム（制酸薬は吸収に影響する可能性があります）
  - 軽度：クラリスロマイシン、ミコナゾール、クロトリマゾール

警告・禁忌の詳細については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 臨床試験も文献もなく、予測はモデルのスコアのみに基づいています（L5）。
- 作用機序データと添付文書の安全性情報は不足しています。

<!-- review:begin jp-lic-20261201s-fexofenadine-2 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では現在販売されており、有効な承認が 20 件ありますが、作用機序データと添付文書の安全性情報は不足しています。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-fexofenadine-2 -->

**進める場合に必要なもの：**
- 作用機序（MOA）データの補充
- PMDA 添付文書の警告・禁忌情報の取得
- 酒さ性結膜炎に関する前臨床研究または文献調査
- 眼への投与経路（点眼剤など）の適合性評価
- エビデンスの観点から、既存適応症に近い「眼瞼の非感染性皮膚疾患」を優先的に検討すること

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-12-01 | 「現在、国内で販売されており、有効な承認が 20 件あります。」→件数と状態はクイック概要と下表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 「- 日本では現在販売されており、有効な承認が 20 件ありますが、作用機序デ…」→- 作用機序データと添付文書の安全性情報は不足しています。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：アレルギー性鼻炎、アトピー性皮膚炎（抗アレルギー薬、H1 受容体拮抗薬）→アレルギー性鼻炎、蕁麻疹、皮膚疾患（湿疹・皮膚炎、皮膚そう痒症、アトピー性皮膚炎… | 訂正 | [添付文書（効能または効果）：アレグラ錠30mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00070823）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00070823)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：アレルギー性鼻炎、アトピー性皮膚炎（抗アレルギー薬、H1 受容体拮抗薬）→アレルギー性鼻炎、蕁麻疹、皮膚疾患（湿疹・皮膚炎、皮膚そう痒症、アトピー性皮膚炎… | 訂正 | [添付文書（効能または効果）：アレグラ錠30mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00070823）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00070823)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 「作用機序データはありません」の記述を ChEMBL データベースの抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [ChEMBL CHEMBL1200618 (fexofenadine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200618) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 61 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 5 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：アレグラ

**販売名（規格別）**：アレグラ錠30mg、アレグラ錠60mg、フェキソフェナジン塩酸塩30mg錠、フェキソフェナジン塩酸塩60mg錠、フェキソフェナジン塩酸塩DS5%、フェキソフェナジン塩酸塩OD錠30mg、フェキソフェナジン塩酸塩OD錠60mg、フェキソフェナジン塩酸塩錠30mg、フェキソフェナジン塩酸塩錠60mg

**配合剤（この成分を含む）**：ディレグラ配合錠、プソフェキ配合錠
<!-- brand-names:end -->

