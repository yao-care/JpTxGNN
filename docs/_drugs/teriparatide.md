---
layout: default
title: Teriparatide
parent: モデル予測のみ
nav_order: 302
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Teriparatide：予測新適応症は十二指腸潰瘍 (duodenal ulcer)（エビデンスレベル L5）。既存適応症：骨粗鬆症（閉経後骨粗鬆症を含む）"
monitor_inn: "Teriparatide"
predicted_indications: ["duodenal ulcer (disease)", "non-syndromic esophageal malformation", "duodenal obstruction", "duodenogastric reflux", "esophageal disease", "Worth syndrome", "autosomal dominant neovascular inflammatory vitreoretinopathy", "succinyl-CoA:3-ketoacid CoA transferase deficiency", "amenorrhea (disease)"]
---

# Teriparatide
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

## テリパラチド:骨粗鬆症から十二指腸潰瘍 (duodenal ulcer)へ
{: .text-alpha }

## 一言要約

テリパラチド（ヒト PTH 1-34）は、元々骨折リスクの高い骨粗鬆症（閉経後骨粗鬆症を含む）の治療に使われてきた薬です。
TxGNN モデルは**十二指腸潰瘍 (duodenal ulcer)** に有効である可能性を予測しています（スコア 0.9986）。
ただし、この適応症を支持する臨床試験と文献はいずれも **0 件**で、現時点ではモデル予測のみです。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 骨粗鬆症（閉経後骨粗鬆症を含む） |
| 予測新規適応症 | 十二指腸潰瘍 (duodenal ulcer) |
| TxGNN 予測スコア | 0.9986 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 8 件／全 8 件） |
| 承認番号数 | 8 件（有効 8 件） |
| 推奨決定 | Hold |

※既存適応症は、今回集めたデータでは承認書の適応症テキストが空だったため、データベース上の適応症情報に基づいています。なお、予測スコアはTxGNNモデル(深層学習)によるもので、関連する疾患間でモデルが学習した類似性を反映している可能性があり、生物学的な証拠ではありません。

## この予測が妥当である理由

テリパラチドは副甲状腺ホルモン受容体 1 型（PTH1R）を活性化し、骨芽細胞を介した骨形成を促します。薬理データ上の標的は PTH1R と PTH2R です。骨と**カルシウム代謝**の調節に関わる作用が中心で、骨粗鬆症での有効性はこの作用で説明できます。

一方、十二指腸潰瘍は粘膜の防御因子と攻撃因子のバランスが崩れる疾患です。PTH1R を介した骨のアナボリック作用と、十二指腸粘膜の治癒をつなぐ確立した機序はありません。

そのため、**この予測は機序面で支持されていません**。TxGNN のスコアは高いものの、モデル上の関連性にとどまり、臨床的・機序的な裏付けは確認できていません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

<!-- review:begin jp-lt-20261225-teriparatide-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Teriparatide を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT02156960](https://clinicaltrials.gov/study/NCT02156960) | Changes of Bone Metabolic Markers and Bone Mineral Density After Denosumab and/or Teriparatide Treatment in Japanese Osteoporotic Patients | Phase 4 | Unknown | 100 | Yukio Nakamura | 2014-05 – 2022-11 |
| [NCT01430104](https://clinicaltrials.gov/study/NCT01430104) | A Study of Teriparatide in Japanese Osteoporosis Patients | Phase 4 | Completed | 30 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2011-08 – 2011-12 |
| [NCT00433160](https://clinicaltrials.gov/study/NCT00433160) | Phase 3 Clinical Trial of Teriparatide in Japan | Phase 3 | Completed | 207 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2007-01 – 2009-09 |
| [NCT01473589](https://clinicaltrials.gov/study/NCT01473589) | Effect of Teriparatide on Hip Fracture Healing | Phase 3 | Completed | 122 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2012-02 – 2013-12 |
| [NCT00191867](https://clinicaltrials.gov/study/NCT00191867) | Clinical Trial of Teriparatide in Japan | Phase 2 | Completed | 160 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Monday-Friday from 9:00 AM to 5:00 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician | 2005-02 – 2006-03 |
| [NCT03702140](https://clinicaltrials.gov/study/NCT03702140) | Examination How the Administration Period of Teriparatide Affects Bone Metabolism and Bone Mineral Density Prior to Denosumab Therapy | Phase 2 | Unknown | 90 | Yukio Nakamura | 2018-10-09 – 2025-10-08 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 6 件のうち 6 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-teriparatide-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622007102 | フォルテオ皮下注キット６００μｇ | 有効 |
| 622699001 | テリボン皮下注２８．２μｇオートインジェクター | 有効 |
| 630011001 | フォルテオ皮下注キット６００μｇ ２０μｇ１回分 | 有効 |
| 622293101 | テリボン皮下注用５６．５μｇ （溶解液付） | 有効 |
| 622112301 | テリボン皮下注用５６．５μｇ | 有効 |

上表はデータ上の 8 件のうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-teriparatide-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Teriparatide のデータには医薬品コードが 8 件あり、うち有効が 8 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 注キット６００μｇ | 1 |
| 規格・剤形 | 注２８．２μｇオートインジェクター | 1 |
| 規格・剤形 | 注キット６００μｇ ２０μｇ１回分 | 1 |
| 規格・剤形 | 注用５６．５μｇ （溶解液付） | 1 |
| 規格・剤形 | 注用５６．５μｇ | 1 |
| 規格・剤形 | 注用１００旭化成 １００酢酸テリパラチド単位 | 1 |
| 規格・剤形 | 注キット６００μｇ「モチダ」 | 1 |
| 規格・剤形 | 注キット６００μｇ「モチダ」 ２０μｇ１回分 | 1 |
| 単剤／配合剤 | 単剤 | 8 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 8 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-teriparatide-1 -->

## 安全性に関する考慮事項

- **禁忌・慎重投与が想定される疾患**（知識グラフ上の薬物-疾患禁忌関係。添付文書の記載ではありません）：
  低血圧性疾患、高カルシウム血症、腎石灰化症、リン代謝異常、骨肉腫、骨パジェット病、若年性パジェット病、骨軟化症、くる病、尿路結石症、腎性骨異栄養症、線維性骨炎、副甲状腺機能亢進症
- **薬物相互作用**（全 8 件のうち相互作用相手が明確な 6 件）：
  - 中等度：カルシトリオール（外用）、カルシポトリオール（外用）、ジゴキシン、ジギトキシン
  - 軽度：ヒドロクロロチアジド、フロセミド

警告・禁忌の正式な内容は添付文書で確認してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 十二指腸潰瘍に対する臨床試験・文献がなく、PTH1R 作用との機序的なつながりも見つかりません。エビデンスは L5（モデル予測のみ）で、現時点では開発や検討を進める根拠がありません。

<!-- review:begin jp-lic-20261106-teriparatide-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「エビデンスは L5（モデル予測のみ）で、現時点では開発や検討を進める根拠がありません。／日本では現在有効な承認がなく、市販状況の面でも制約があります。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-teriparatide-1 -->

**進める場合に必要なもの：**
- 十二指腸粘膜に対する PTH 経路の関与を示す前臨床・機序研究
- 添付文書の警告・禁忌情報の取得と、安全性スクリーニングの実施
- 詳細な作用機序データの整備
- 剤形（皮下注射製剤）と消化器疾患での投与経路の適合性評価
- 製品の入手可否の確認

**参考（同じ予測リスト内のより有望な候補）：**
こちらは観察コホート、症例集積、メタアナリシスなど約 20 編の文献があり（RCT はなし）、エビデンスレベルは L3、判定は Proceed with Guardrails でした。
検討を進めるなら、こちらの方向性を優先する方が妥当です。その場合の条件は次のとおりです。
- 妊娠中は除外する
- 授乳状況を確認する
- 相互作用を確認する
- 製品の入手可否を確認する

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本では現在有効な承認がなく、市販状況の面でも制約があります」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 8 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 6 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：テリボン、フォルテオ

**販売名（規格別）**：テリボン皮下注28.2μgオートインジェクター、テリボン皮下注用56.5μg、テリボン皮下注用56.5μg (溶解液付)、フォルテオ皮下注キット600μg、フォルテオ皮下注キット600μg 20μg1回分
<!-- brand-names:end -->

