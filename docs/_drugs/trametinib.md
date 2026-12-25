---
layout: default
title: Trametinib
parent: モデル予測のみ
nav_order: 319
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Trametinib：予測新適応症は脈絡膜欠損症 (Choroideremia)（エビデンスレベル L5）。既存適応症：転移性悪性黒色腫"
monitor_inn: "Trametinib"
predicted_indications: ["choroideremia"]
---

# Trametinib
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

## トラメチニブ：転移性悪性黒色腫から脈絡膜欠損症 (Choroideremia) へ
{: .text-alpha }

## 一言要約

トラメチニブは MEK1/2 を阻害する分子標的薬で、元々は転移性悪性黒色腫の治療に使用されていました。
TxGNN モデルは**脈絡膜欠損症 (Choroideremia)** に有効である可能性を予測していますが、現時点で**臨床試験は 0 件、文献も 0 編**です。
この予測はモデル由来のシグナルのみで、実際の研究による裏付けはありません。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 転移性悪性黒色腫 |
| 予測新規適応症 | 脈絡膜欠損症 (Choroideremia) |
| TxGNN 予測スコア | 0.9931 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 3 件／全 3 件） |
| 承認番号数 | 3 件（有効 3 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

トラメチニブは MEK1 (MAP2K1) と MEK2 (MAP2K2) を阻害するアロステリック阻害薬です。MAPK シグナル経路を遮断することで、BRAF V600 変異陽性の悪性黒色腫などで抗腫瘍効果を示します。

一方、脈絡膜欠損症は CHM/REP1 の機能喪失で起こる X 連鎖性の網膜変性疾患です。既存適応症の黒色腫とは病態が大きく異なり、MEK 阻害との機序的なつながりも確立していません。したがって、この予測は機序に基づく仮説ではなく、**予測のみのシグナル**と位置づけるのが妥当です。

なお、同じ予測リストの 2 位以降は、黒色腫の亜型（非皮膚黒色腫、結節型黒色腫、表在拡大型黒色腫など）が中心です。これらは MAPK 経路との関連が明確で、観察研究や症例報告も一部あります。再利用の優先度を考えるなら、脈絡膜欠損症よりこれらのほうが現実的な検討対象です。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

<!-- review:begin jp-lt-20261225-trametinib-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Trametinib を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT03975829](https://clinicaltrials.gov/study/NCT03975829) | Pediatric Long-Term Follow-up and Rollover Study | Phase 4 | Active Not Recruiting | 163 | Novartis Investigative Site | 2019-11-04 – 2026-11-24 |
| [NCT03340506](https://clinicaltrials.gov/study/NCT03340506) | Dabrafenib and/or Trametinib Rollover Study | Phase 4 | Recruiting | 100 | Novartis Investigative Site | 2018-01-26 – 2032-12-28 |
| [NCT01682083](https://clinicaltrials.gov/study/NCT01682083) | Dabrafenib With Trametinib in the Adjuvant Treatment of High-risk BRAF V600 Mutation-positive Melanoma (COMBI-AD). | Phase 3 | Completed | 870 | Novartis Investigative Site | 2013-01-08 – 2023-07-31 |
| [NCT02967692](https://clinicaltrials.gov/study/NCT02967692) | A Study of the Anti-PD1 Antibody PDR001, in Combination With Dabrafenib and Trametinib in Advanced Melanoma | Phase 3 | Terminated | 568 | Kyushu University Hospital • Kyoto University Hospital • Osaka International Cancer Institute ほか 2 施設 | 2017-02-17 – 2024-08-21 |
| [NCT03551626](https://clinicaltrials.gov/study/NCT03551626) | Study of Dabrafenib+Trametinib in the Adjuvant Treatment of Stage III BRAF V600+ Melanoma After Complete Resection to Evaluate the Impact on Pyrexia R… | Phase 3 | Completed | 552 | Novartis Investigative Site | 2018-08-29 – 2021-09-16 |
| [NCT03899155](https://clinicaltrials.gov/study/NCT03899155) | Pan Tumor Rollover Study | Phase 2 | Recruiting | 1500 | Local Institution - 0242 • Chiba Cancer Center • National Cancer Center Hospital East ほか 20 施設 | 2019-08-09 – 2029-08-25 |
| [NCT05786924](https://clinicaltrials.gov/study/NCT05786924) | Phase 1/2 Trial of S241656 in Selected RAS/MAPK Mutation- Positive Malignancies | Phase 1/2 | Recruiting | 623 | Kindai University Hospital • National Cancer Center Hospital East • Kanagawa Cancer Center ほか 2 施設 | 2023-04-18 – 2028-06 |
| [NCT02034110](https://clinicaltrials.gov/study/NCT02034110) | Efficacy and Safety of the Combination Therapy of Dabrafenib and Trametinib in Subjects With BRAF V600E- Mutated Rare Cancers | Phase 2 | Completed | 206 | Novartis Investigative Site | 2014-03-12 – 2021-12-10 |
| [NCT01336634](https://clinicaltrials.gov/study/NCT01336634) | Study of Selective BRAF Kinase Inhibitor Dabrafenib Monotherapy Twice Daily and in Combination With Dabrafenib Twice Daily and Trametinib Once Daily i… | Phase 2 | Completed | 177 | Novartis Investigative Site | 2011-08-05 – 2021-01-07 |
| [NCT01750918](https://clinicaltrials.gov/study/NCT01750918) | BRAF/MEK/EGFR Inhibitor Combination Study in Colorectal Cancer (CRC) | Phase 1/2 | Completed | 166 | Novartis Investigative Site | 2012-12-19 – 2020-06-18 |
| [NCT02684058](https://clinicaltrials.gov/study/NCT02684058) | Study of Efficacy and Safety of Dabrafenib in Combination With Trametinib in Pediatric Patients With BRAF V600 Mutation Positive LGG or Relapsed or Re… | Phase 2 | Completed | 151 | Novartis Investigative Site | 2017-12-28 – 2023-04-28 |
| [NCT07468071](https://clinicaltrials.gov/study/NCT07468071) | Rollover Study for Participants Who Have Been Treated With and Are Continuing to Benefit From Opnurasib as a Single Agent or in Combination With Other… | Phase 1/2 | Active Not Recruiting | 25 | Novartis Investigative Site | 2026-06-08 – 2029-09-11 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 16 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-trametinib-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622485201 | メキニスト錠２ｍｇ | 有効 |
| 622485101 | メキニスト錠０．５ｍｇ | 有効 |
| 622974701 | メキニスト小児用ドライシロップ４．７ｍｇ | 有効 |

<!-- licenses:end -->

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 分子標的薬（MEK 阻害薬） |
| 骨髄抑制リスク | 低（従来型細胞毒性薬と比べて低い） |
| 催吐性分類 | 低 |
| モニタリング項目 | CBC、肝機能、心機能（LVEF）、皮膚症状、眼科的評価（網膜障害など） |
| 取り扱い防護 | 添付文書および施設の取り扱い規程を参照してください |

上記は一般的な薬剤分類に基づく目安です。個別の数値は添付文書で確認してください。**MEK 阻害薬は漿液性網膜症や網膜静脈閉塞などの眼障害を起こすことが知られています**。網膜変性疾患である脈絡膜欠損症への適用では、特に重要な安全性上の論点になります。

<!-- review:begin jp-lf-20261225-trametinib-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Trametinib のデータには医薬品コードが 3 件あり、うち有効が 3 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠２ｍｇ | 1 |
| 規格・剤形 | 錠０．５ｍｇ | 1 |
| 規格・剤形 | シロップ４．７ｍｇ | 1 |
| 単剤／配合剤 | 単剤 | 3 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 3 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-trametinib-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：17 件の相互作用情報のうち、15 件が中等度 (Moderate) です。
  - 併用される抗腫瘍薬：ダブラフェニブ、エンコラフェニブ、ブリガチニブ、ギルテリチニブ、ミドスタウリン、エルダフィチニブ、イデラリシブ、ツカチニブ
  - ホルモン関連薬：アパルタミド、エンザルタミド、エラゴリクス
  - その他：ホスタマチニブ、イサブコナゾニウム、ラスミジタン、サレサイクリン

  残りの 2 件は MEK1/MEK2 に対する標的情報で、相互作用ではありません。

警告・禁忌の詳細については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
脈絡膜欠損症については、臨床試験も文献もなく、機序的な根拠も乏しいため、モデル予測のみの段階です（L5）。さらに MEK 阻害薬には眼障害のリスクがあり、網膜変性疾患への適用には慎重な検討が必要です。

**進める場合に必要なもの：**
- CHM/REP1 欠損と MAPK 経路を結びつける前臨床データ（細胞・動物モデル）
- 網膜への影響を含む眼科的安全性の評価
- 日本の添付文書に基づく警告・禁忌の確認
- 優先度の高い黒色腫亜型（非皮膚黒色腫など）を並行して検討すること

<!-- review:begin jp-lic-20261106-trametinib-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「日本では承認が整理済みのため、現在の供給・承認状況の確認／優先度の高い黒色腫亜型（非皮膚黒色腫など）を並行して検討すること」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-trametinib-1 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本では承認が整理済みのため、現在の供給・承認状況の確認」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 3 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 12 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：メキニスト

**販売名（規格別）**：メキニスト小児用ドライシロップ4.7mg、メキニスト錠0.5mg、メキニスト錠2mg
<!-- brand-names:end -->

