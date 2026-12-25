---
layout: default
title: Tofogliflozin
parent: モデル予測のみ
nav_order: 313
evidence_level: L5
indication_count: 8
monitor_inn: "Tofogliflozin"
predicted_indications: ["opsismodysplasia", "thiamine-responsive dysfunction syndrome", "classic stiff person syndrome", "focal stiff limb syndrome", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy", "idiopathic localized lipodystrophy"]
last_modified_at: 2026-11-24
description: "Tofogliflozin：予測新適応症はオプシスモディスプラジア (Opsismodysplasia)（エビデンスレベル L5）。既存適応症：2型糖尿病"
---

# Tofogliflozin
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **8** 件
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

## トホグリフロジン：2型糖尿病からオプシスモディスプラジアへ
{: .text-alpha }

## 一言要約

トホグリフロジンは SGLT2 阻害薬で、元々2型糖尿病の治療に使用されていました。
TxGNN モデルは**オプシスモディスプラジア (Opsismodysplasia)** に有効である可能性を予測していますが、
現在、関連する臨床試験・文献は**ともに 0 件**で、モデル予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 2型糖尿病 |
| 予測新規適応症 | オプシスモディスプラジア (Opsismodysplasia) |
| TxGNN 予測スコア | 0.9946 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 1 件／全 1 件） |
| 承認番号数 | 1 件（有効 1 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

トホグリフロジンは、腎臓の近位尿細管でグルコース再吸収を担う SGLT2 (SLC5A2) を阻害し、尿中へのグルコース排泄を促して血糖を下げる薬です。SGLT1 (SLC5A1) にも作用することが示されています。日本では2型糖尿病の治療薬として単剤または他の血糖降下薬との併用で承認されています。

<!-- review:begin jp-lic-20261201j-tofogliflozin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「承認されていました。」でした。訂正：医薬品マスター（薬価基準収載品目）の 2026-11-12 全件ファイルでは現在も有効な収載品目があるため、過去形を現在形に改めました（2026-12-01 確認）。件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201j-tofogliflozin-1 -->

一方、オプシスモディスプラジアは INPPL1 遺伝子の変異により SHIP2 シグナル伝達が障害される骨異形成症です。SGLT2 阻害による腎でのグルコース再吸収抑制との間に、既知の機序的なつながりはありません。この予測のスコアは TxGNN モデル(ディープラーニング)によるもので、関連する疾患間でモデルが学習した類似性を反映している可能性があり、生物学的な根拠ではありません。臨床・文献による裏付けもありません。

なお、現在、詳細な作用機序データ（original_moa）は整備されていません。上記は薬理学的な標的情報に基づく記述です。

<!-- review:begin jp-lt-20261225-tofogliflozin-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Tofogliflozin を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT02201004](https://clinicaltrials.gov/study/NCT02201004) | TOFO Insulin Combination Trial | Phase 4 | Completed | 211 | Investigational Site Number 392-028 • Investigational Site Number 392-007 • Investigational Site Number 392-026 ほか 27 施設 | 2014-06 – 2016-10 |
| [NCT02537834](https://clinicaltrials.gov/study/NCT02537834) | Tofogliflozin GLP-1 Analogue Combination Trial | Phase 4 | Completed | 65 | Atsuta-ku • Minato-ku • Kisarazu ほか 8 施設 | 2015-08 – 2017-10 |
| [NCT02649465](https://clinicaltrials.gov/study/NCT02649465) | SGLT2 Inhibitor Versus Sulfonylurea on Type 2 Diabetes With NAFLD | Phase 4 | Completed | 40 | Kanazawa University Graduate School of Medical Sciences | 2015-11-11 – 2021-06-30 |
| [NCT05469659](https://clinicaltrials.gov/study/NCT05469659) | Effect of Tofogliflozin on UACR Compared to Metformin Hydrochloride in Diabetic Kidney Disease (TRUTH-DKD) | Phase 2 | Unknown | 120 | Shinshu University | 2021-09-22 – 2026-10-30 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 4 件のうち 4 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-tofogliflozin-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622336801 | デベルザ錠２０ｍｇ | 有効 |

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-tofogliflozin-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Tofogliflozin のデータには医薬品コードが 1 件あり、うち有効が 1 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠２０ｍｇ | 1 |
| 単剤／配合剤 | 単剤 | 1 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 1 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-tofogliflozin-1 -->

## 安全性に関する考慮事項

**薬物相互作用（薬理学的標的情報）**
- SGLT1 (SLC5A1) および SGLT2 (SLC5A2) が標的として登録されています。相互作用の重症度レベルは示されていません。

その他の警告・禁忌については、添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 予測スコアは高い（0.9946）ものの、臨床試験・文献が一件もなく、機序的な関連も見いだせません。
- 現時点で再利用を進める根拠は不足しています。

<!-- review:begin jp-lic-20261031-tofogliflozin-1 -->

> **確認による訂正（2026-10-31）**：元の記載は「さらに日本での承認は取消のみで、現時点で再利用を進める根拠は不足しています。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-10-31）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261031-tofogliflozin-1 -->

**進める場合に必要なもの：**
- PMDA の添付文書に基づく警告・禁忌情報の取得（安全性スクリーニングの前提）
- 詳細な作用機序データの補充（DrugBank など）
- SGLT2 阻害と INPPL1/SHIP2 経路との関連を検討する前臨床研究
- 他の予測候補（スティッフパーソン症候群、限局性リポジストロフィー等）も、いずれも L5 で同様に裏付けがないため、より機序的に妥当な候補の再選定

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-10-31 | 削除：「さらに日本での承認は取消のみで」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-12-01 | 「承認されていました。」→承認されています。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 1 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 4 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：デベルザ

**販売名（規格別）**：デベルザ錠20mg
<!-- brand-names:end -->

