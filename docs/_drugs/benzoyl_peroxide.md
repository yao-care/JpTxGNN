---
layout: default
title: Benzoyl Peroxide
parent: モデル予測のみ
nav_order: 52
evidence_level: L5
indication_count: 4
monitor_inn: "Benzoyl peroxide"
predicted_indications: ["vulvar inverted follicular keratosis", "2-hydroxyethyl methacrylate sensitization", "acrodermatitis chronica atrophicans", "acne keloid"]
last_modified_at: 2026-12-01
description: "Benzoyl Peroxide：予測新適応症は外陰逆性毛包性角化症 (vulvar inverted follicular keratosis)（エビデンスレベル L5）。薬価基準の品目：3 件（現在収載 3 件）"
---

# Benzoyl Peroxide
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

## ベンゾイルパーオキサイド：外用の角質溶解・抗菌・面皰溶解薬 → 外陰逆性毛包性角化症 (vulvar inverted follicular keratosis)
{: .text-alpha }

## 一言要約

ベンゾイルパーオキサイドは、角質溶解作用・抗菌作用・面皰溶解作用をもつ外用薬で、日本ではゲルやローションとして流通しています。
TxGNN モデルは**外陰逆性毛包性角化症 (vulvar inverted follicular keratosis)** に有効である可能性を予測していますが、この疾患を直接検討した臨床試験や文献は、現時点ではありません。
エビデンスはモデル予測のみ（L5）です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 尋常性ざ瘡 |
| 予測新規適応症 | 外陰逆性毛包性角化症 (vulvar inverted follicular keratosis) |
| TxGNN 予測スコア | 0.9992 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 3 件／全 3 件） |
| 承認番号数 | 3 件（有効 3 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-benzoyl_peroxide-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（ベピオゲル2.5％）の効能又は効果は「尋常性ざ瘡」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ベピオゲル2.5％ 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00070680、2026年5月 改訂（第5版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00070680)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-benzoyl_peroxide-1 -->

## この予測が妥当である理由

米国 FDA が承認した Benzoyl Peroxide の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「過酸化ベンゾイルは殺菌作用及び角質溶解作用を有する酸化剤であるが、酒さの治療における正確な作用機序は不明である。」英語原文："Benzoyl peroxide is an oxidizing agent with bactericidal and keratolytic effects but the precise mechanism of action in the treatment of rosacea is unknown."（[DailyMed: Epsolay (benzoyl peroxide) prescribing information, Mayne Pharma Commercial LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=641981e6-460b-44dd-8146-306c47e5367c)、版 2025-08-11、参照日 2026-11-19）。ベンゾイルパーオキサイドは角質溶解作用、抗菌作用、面皰溶解作用を併せもつことが知られており、毛包の角化に影響しうると考えられます。

逆性毛包性角化症は毛包に関連した角化性病変であるため、毛包角化への作用という点で機序的な接点が想定されます。ただし、この関連は推測の域を出ず、TxGNN の予測のみに基づいています。臨床的・文献的な裏付けはありません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

<!-- review:begin jp-lt-20261225-benzoyl_peroxide-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Benzoyl Peroxide を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT01428466](https://clinicaltrials.gov/study/NCT01428466) | Japanese Phase 1 Study of GSK2585823 | Phase 1 | Completed | 20 | GSK Investigational Site | 2010-11-18 – 2011-02-15 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 1 件のうち 1 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-benzoyl_peroxide-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622403601 | ベピオゲル２．５％ | 有効 |
| 622987801 | ベピオウォッシュゲル５％ | 有効 |
| 622940901 | ベピオローション２．５％ | 有効 |

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-benzoyl_peroxide-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Benzoyl Peroxide のデータには医薬品コードが 3 件あり、うち有効が 3 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | ゲル２．５％ | 1 |
| 規格・剤形 | ゲル５％ | 1 |
| 規格・剤形 | ローション２．５％ | 1 |
| 単剤／配合剤 | 単剤 | 3 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 3 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-benzoyl_peroxide-1 -->

## 安全性に関する考慮事項

安全性情報については添付文書を参照してください。薬物相互作用の登録情報も確認できませんでした。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測スコアは高いものの、外陰逆性毛包性角化症を直接検討した臨床試験・文献がなく、エビデンスはモデル予測のみ（L5）です。添付文書の安全性情報も未確認のため、現段階では保留が妥当です。

**進める場合に必要なもの：**
- 外陰逆性毛包性角化症に対する症例報告・観察研究などの文献調査
- 添付文書（PMDA）の警告・禁忌・相互作用情報の取得と確認
- 作用機序データの補充と、本疾患の病態との機序的関連の検討
- 外陰部など粘膜に近い部位への外用の安全性（刺激性・感作性）評価

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Epsolay (benzoyl peroxide) prescribing information, Mayne Pharma Commercial LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=641981e6-460b-44dd-8146-306c47e5367c) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→尋常性ざ瘡… | 訂正 | [添付文書（効能又は効果）：ベピオゲル2.5％ 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00070680、2026年5月 改訂（第5版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00070680)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 3 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 1 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ベピオ、ベピオウォッシュ、ベピオローション

**販売名（規格別）**：ベピオウォッシュゲル5%、ベピオゲル2.5%、ベピオローション2.5%

**配合剤（この成分を含む）**：エピデュオゲル
<!-- brand-names:end -->

