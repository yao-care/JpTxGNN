---
layout: default
title: Menatetrenone
parent: モデル予測のみ
nav_order: 201
evidence_level: L5
indication_count: 10
monitor_inn: "Menatetrenone"
predicted_indications: ["lipoma of the conjunctiva", "bronchial adenomas/carcinoids childhood", "chondroid hamartoma", "ductal or ductular proliferation", "non-seminomatous lesion", "tumor of testis and paratestis", "benign neoplasm of tongue", "thyroglossal duct cyst", "mesenchymoma", "cystic neoplasm"]
last_modified_at: 2026-11-24
description: "Menatetrenone：予測新適応症は結膜脂肪腫 (lipoma of the conjunctiva)（エビデンスレベル L5）。既存適応症：骨粗鬆症"
---

# Menatetrenone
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

## メナテトレノン：骨粗鬆症から結膜脂肪腫へ
{: .text-alpha }

## 一言要約

メナテトレノン（ビタミン K2）は、元々止血薬・骨粗鬆症治療薬として使用されていました。
TxGNN モデルは**結膜脂肪腫 (lipoma of the conjunctiva)** に有効である可能性を予測していますが、
現在、関連する臨床試験や文献は **0 件**で、モデル予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 骨粗鬆症 |
| 予測新規適応症 | 結膜脂肪腫 (lipoma of the conjunctiva) |
| TxGNN 予測スコア | 0.9991 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 8 件／全 10 件） |
| 承認番号数 | 10 件（有効 8 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

現在、詳細な作用機序データはありません。既知の情報によると、メナテトレノンはビタミン K2 製剤で、γ-グルタミルカルボキシラーゼの補酵素として働き、ビタミン K 依存性タンパク質（オステオカルシンなど）の活性化に関与します。これが骨粗鬆症での使用の背景です。

結膜脂肪腫は結膜に生じる良性の脂肪組織腫瘍で、骨粗鬆症とは疾患領域が大きく異なります。両者を結ぶ確立した機序は見当たらず、この関連は TxGNN によるモデル予測にとどまります。ビタミン K2 には一部のがん種で増殖抑制やアポトーシス誘導を示す前臨床報告がありますが、結膜脂肪腫への適用を裏付けるものではありません。

なお、同時に予測された他の候補（小児の気管支腺腫/カルチノイド、軟骨様過誤腫、精巣腫瘍など）も、スコアは 0.9990 前後と高い一方、いずれも臨床試験・文献はなく、機序的な裏付けもありません。スコアが高くても、実際の有効性を示すものではない点に注意が必要です。

<!-- review:begin jp-lt-20261225-menatetrenone-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Menatetrenone を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT00548509](https://clinicaltrials.gov/study/NCT00548509) | The Effect of Vitamin K2 on Bone Turnover | Phase 4 | Completed | 131 | Kumagaya-shi • Hachioji-shi • Setagaya-Ku ほか 1 施設 | 2002-02-01 – 2013-01 |
| [NCT00165633](https://clinicaltrials.gov/study/NCT00165633) | A Phase II/III Clinical Study on Inhibitory Effects of E0167 on Recurrence of Hepatocellular Carcinoma | Phase 2/3 | Terminated | 540 | Fukuoka • Kurume • Naka ほか 22 施設 | 2004-03 – 2007-03 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 2 件のうち 2 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-menatetrenone-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 621804203 | メナテトレノンカプセル１５ｍｇ「ＣＨ」 | 薬価削除（2026-09-30、後継コード 622958100） |
| 670407141 | グラケーカプセル１５ｍｇ（選） | 有効 |
| 620005573 | メナテトレノンカプセル１５ｍｇ「科研」 | 薬価削除（2026-09-30、後継コード 622958100） |
| 620008109 | メナテトレノンカプセル１５ｍｇ「トーワ」 | 有効 |
| 622958100 | メナテトレノン１５ｍｇカプセル | 有効 |

上表はデータ上の 10 件のうち 5 件です。

<!-- licenses:end -->

上記を含む承認には有効なものと薬価基準から削除済みのものがあります（件数はクイック概要を参照）。

<!-- review:begin jp-lic-20261117-menatetrenone-1 -->

> **確認による訂正（2026-11-17）**：元の記載は「上記を含む 7 件の承認はすべて有効です。」でした。訂正：医薬品マスター（薬価基準収載品目）の 2026-11-12 全件ファイルでは、次の承認が経過措置期間満了などにより薬価基準から削除されています（621804203（廃止年月日 2026-09-30、後継コード 622958100）、620005573（廃止年月日 2026-09-30、後継コード 622958100））。薬価基準からの削除は承認の取消しを意味するものではなく、承認状況はこのデータでは確認できません。出典：[医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx)。

<!-- review:end jp-lic-20261117-menatetrenone-1 -->

<!-- review:begin jp-lf-20261225-menatetrenone-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Menatetrenone のデータには医薬品コードが 10 件あり、うち有効が 8 件、薬価基準から削除済みが 2 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | カプセル１５ｍｇ（選） | 1 |
| 規格・剤形 | カプセル１５ｍｇ「トーワ」 | 1 |
| 規格・剤形 | カプセル | 1 |
| 規格・剤形 | カプセル１５ｍｇ | 1 |
| 規格・剤形 | カプセル１５ｍｇ「ＹＤ」 | 1 |
| 規格・剤形 | カプセル５ｍｇ | 1 |
| 規格・剤形 | シロップ０．２％ | 1 |
| 規格・剤形 | 注１０ｍｇ | 1 |
| 単剤／配合剤 | 単剤 | 8 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 8 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-menatetrenone-1 -->

## 安全性に関する考慮事項

安全性情報については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測スコアは高いものの、臨床試験・文献が一件もなく、機序的な裏付けもないため、エビデンスレベルは L5（モデル予測のみ）です。

<!-- review:begin jp-lic-20261106-menatetrenone-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「予測スコアは高いものの、臨床試験・文献が一件もなく、機序的な裏付けもないため、エビデンスレベルは L5（モデル予測のみ）です。また、日本では現在有効な承認がなく、添付文書に基づく安全性評価もできていません。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-menatetrenone-1 -->

**進める場合に必要なもの：**
- 添付文書（PMDA）の警告・禁忌情報の取得と安全性スクリーニング
- 詳細な薬物作用機序データ（MOA）の取得（DrugBank など）
- 結膜脂肪腫との機序的関連を示す前臨床研究や文献の調査
- 投与経路の適合性評価（現在の国内製剤は経口剤（カプセル、シロップ）と静注で、結膜局所への適用の可否が未確認）
- 現在の市販状況の確認

<!-- review:begin jp-lic-20261106-menatetrenone-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「現在の市販状況（承認整理の経緯）の確認」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-menatetrenone-2 -->

<!-- review:begin jp-lic-20261124b-menatetrenone-1 -->

> **確認による訂正（2026-11-24）**：元の記載は「（現在は経口カプセルのみで、」でした。訂正：医薬品マスター（薬価基準収載品目）には、カプセル（グラケーカプセル１５ｍｇ、ケイツーカプセル５ｍｇなど）のほか、シロップ（ケイツーシロップ０．２％）と静注（ケイツーＮ静注１０ｍｇ）も収載されています。出典：[医薬品マスター（全件ファイル y_ALL20261112.zip）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261124b-menatetrenone-1 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「また、日本では現在有効な承認がなく、添付文書に基づく安全性評価もできていません」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「承認整理の経緯」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-17 | 訂正：承認の件数・状態を医薬品マスターの最新収載状況に合わせました | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx) |
| 2026-11-24 | 訂正：メナテトレノンの国内製剤は経口カプセルだけではない | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター（全件ファイル y_ALL20261112.zip）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 8 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 2 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：グラケー、ケイツー

**販売名（規格別）**：グラケーカプセル15mg、ケイツーN静注10mg、メナテトレノン15mgカプセル、メナテトレノンカプセル15mg
<!-- brand-names:end -->

