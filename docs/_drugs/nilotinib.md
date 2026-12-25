---
layout: default
title: Nilotinib
parent: モデル予測のみ
nav_order: 222
evidence_level: L5
indication_count: 1
monitor_inn: "Nilotinib"
predicted_indications: ["dermatofibrosarcoma protuberans"]
last_modified_at: 2026-11-24
description: "Nilotinib：予測新適応症は隆起性皮膚線維肉腫 (Dermatofibrosarcoma protuberans)（エビデンスレベル L5）。既存適応症：慢性骨髄性白血病（BCR-ABL1 陽性）"
---

# Nilotinib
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

## ニロチニブ：慢性骨髄性白血病から隆起性皮膚線維肉腫へ
{: .text-alpha }

## 一言要約

ニロチニブは BCR-ABL1 陽性の慢性骨髄性白血病の治療に使用されてきた薬です。
TxGNN モデルは**隆起性皮膚線維肉腫 (Dermatofibrosarcoma protuberans)** に有効である可能性を予測しています。
ただし現時点で裏付けとなるのは **1 編の総説文献**のみで、臨床試験の登録はありません。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 慢性骨髄性白血病（BCR-ABL1 陽性） |
| 予測新規適応症 | 隆起性皮膚線維肉腫 (Dermatofibrosarcoma protuberans) |
| TxGNN 予測スコア | 0.9931 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 5 件／全 5 件） |
| 承認番号数 | 5 件（有効 5 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Nilotinib の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「ニロチニブはBCR-ABLキナーゼの阻害剤である。ニロチニブはABLタンパク質のキナーゼドメインの不活性型コンホメーションに結合し、これを安定化させる。in vitroにおいて、ニロチニブはマウス白血病細胞株及びPh+ CML患者由来のヒト細胞株のBCR-ABLを介した増殖を阻害した。」英語原文："Nilotinib is an inhibitor of the BCR-ABL kinase. Nilotinib binds to and stabilizes the inactive conformation of the kinase domain of ABL protein. In vitro, nilotinib inhibited BCR-ABL mediated proliferation of murine leukemic cell lines and human cell lines derived from patients with Ph+ CML."（[DailyMed: Cavhanza (nilotinib) prescribing information, Cycle Pharmaceuticals Ltd](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=98b197ea-bca4-427e-8737-97f70a3262bc)、版 2026-07-20、参照日 2026-11-19）。ただし、ニロチニブは BCR-ABL に加えて PDGFR や KIT も阻害するチロシンキナーゼ阻害薬として知られており、慢性骨髄性白血病での有効性が確認されています。

隆起性皮膚線維肉腫は、COL1A1-PDGFB 融合遺伝子により PDGFR-β が恒常的に活性化されることで発生します。ニロチニブが PDGFR を阻害するのであれば、この異常なシグナル伝達を遮断できる可能性があります。この考え方は、今回収集された PDGFR 阻害薬に関する総説（Roskoski, 2018）の内容とも一致します。

ただし、この関連性は機序からの推論であり、ニロチニブ自体を隆起性皮膚線維肉腫に用いた臨床データは今回のデータには含まれていません。

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [29408302](https://pubmed.ncbi.nlm.nih.gov/29408302/) | 2018 | Review | Pharmacological research | 低分子 PDGFR 阻害薬の腫瘍性疾患への役割を整理した総説。PDGF/PDGFR シグナルが腫瘍増殖に関わることを解説 |

<!-- review:begin jp-lt-20261225-nilotinib-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Nilotinib を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT04877522](https://clinicaltrials.gov/study/NCT04877522) | Asciminib Roll-over Study | Phase 4 | Recruiting | 347 | Novartis Investigative Site | 2022-08-30 – 2030-08-30 |
| [NCT01043874](https://clinicaltrials.gov/study/NCT01043874) | Study to Evaluate Nilotinib in Chronic Myelogenous Leukemia (CML) Patients With SubOptimal Response | Phase 4 | Completed | 45 | Novartis Investigative Site | 2009-12 – 2014-01 |
| [NCT00471497](https://clinicaltrials.gov/study/NCT00471497) | A Study of Imatinib Versus Nilotinib in Adult Patients With Newly Diagnosed Philadelphia Chromosome Positive (Ph+) Chronic Myelogenous Leukemia in Chr… | Phase 3 | Completed | 846 | Novartis Investigative Site | 2007-07-31 – 2019-08-21 |
| [NCT00785785](https://clinicaltrials.gov/study/NCT00785785) | A Study of Nilotinib Versus Imatinib in GIST Patients | Phase 3 | Completed | 644 | Novartis Investigative Site | 2009-03 – 2014-10 |
| [NCT04971226](https://clinicaltrials.gov/study/NCT04971226) | A Study of Oral Asciminib Versus Other TKIs in Adult Patients With Newly Diagnosed Ph+ CML-CP | Phase 3 | Active Not Recruiting | 405 | Novartis Investigative Site | 2021-10-06 – 2031-01-18 |
| [NCT00519090](https://clinicaltrials.gov/study/NCT00519090) | Nilotinib vs Imatinib in Adult Patients With Philadelphia (Ph+) Chronic Myelogenous Leukemia in Chronic Phase (CML-CP) | Phase 3 | Terminated | 6 | Novartis Investigative Site | 2007-10 – 2008-10 |
| [NCT01784068](https://clinicaltrials.gov/study/NCT01784068) | Nilotinib Treatment-free Remission Study in CML (Chronic Myeloid Leukemia) Patients | Phase 2 | Completed | 215 | Novartis Investigative Site | 2013-03-19 – 2025-01-23 |
| [NCT01698905](https://clinicaltrials.gov/study/NCT01698905) | Treatment-free Remission After Achieving Sustained MR4.5 on Nilotinib (ENESTop) | Phase 2 | Completed | 163 | Novartis Investigative Site | 2012-12-20 – 2025-01-29 |
| [NCT01844765](https://clinicaltrials.gov/study/NCT01844765) | Open Label, Phase II Study to Evaluate Efficacy and Safety of Oral Nilotinib in Philadelphia Positive (Ph+) Chronic Myelogenous Leukemia (CML) Pediatr… | Phase 2 | Completed | 59 | Novartis Investigative Site | 2013-08-20 – 2020-08-28 |
| [NCT00384228](https://clinicaltrials.gov/study/NCT00384228) | A Phase l/ll Study of AMN107 in Adult Patients With Glivec-intolerant CML or Relapsed-refractory Ph+ALL | Phase 1/2 | Completed | 42 | Novartis Investigative Site | 2005-05 |
| [NCT01279473](https://clinicaltrials.gov/study/NCT01279473) | Study to Evaluate Nilotinib in Adult Patients With Imatinib-resistant or Imatinib-intolerant Chronic Myelogenous Leukemia (CML), or Relapse/Refractory… | Phase 1/2 | Completed | 42 | Novartis Investigative Site | 2005-08 |
| [NCT01863745](https://clinicaltrials.gov/study/NCT01863745) | Nilotinib Roll-over Protocol for Patients in Novartis-sponsored Nilotinib Study and Benefiting From Nilotinib Treatment | Phase 2 | Completed | 15 | Novartis Investigative Site | 2013-06-25 – 2023-10-02 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 13 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-nilotinib-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622585501 | タシグナカプセル５０ｍｇ | 有効 |

上表はデータ上の 5 件のうち 1 件です。

<!-- licenses:end -->

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 分子標的薬（チロシンキナーゼ阻害薬） |
| 骨髄抑制リスク | 添付文書の警告および注意事項を参照してください。なお、関連する疾患として好中球減少、血小板減少、貧血が禁忌関連情報に挙げられています |
| 催吐性分類 | 添付文書の警告および注意事項を参照してください |
| モニタリング項目 | CBC、肝機能、血糖、電解質（カリウム、カルシウム、リン）、心電図（QT 間隔） |
| 取り扱い防護 | 添付文書の警告および注意事項を参照してください |

<!-- review:begin jp-lf-20261225-nilotinib-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Nilotinib のデータには医薬品コードが 5 件あり、うち有効が 5 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | カプセル５０ｍｇ | 1 |
| 規格・剤形 | カプセル２００ｍｇ | 1 |
| 規格・剤形 | カプセル１５０ｍｇ | 1 |
| 規格・剤形 | カプセル１５０ｍｇ「サワイ」 | 1 |
| 規格・剤形 | カプセル２００ｍｇ「サワイ」 | 1 |
| 単剤／配合剤 | 単剤 | 5 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 5 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-nilotinib-1 -->

## 安全性に関する考慮事項

- **注意が必要な基礎疾患（知識グラフ上の禁忌関連情報）**：添付文書の記載ではなく、知識グラフに基づく情報です。
  - 心血管系：QT 延長症候群（先天性を含む）、トルサード・ド・ポワント、高血圧
  - 肝胆膵：肝疾患、胆嚢疾患、高ビリルビン血症（ジルベール症候群を含む）、膵炎
  - 血液：血小板減少症、好中球減少症、無顆粒球症、貧血
  - 代謝・電解質：高血糖、糖尿病（糖尿病性ケトアシドーシスを含む）、カリウム欠乏、高カルシウム血症、腎石灰化症、リン代謝異常、低リン血症
- **薬物相互作用**：100 件の相互作用が検出されています（うち主要なものを記載）。
  - 重大 (Major)：デキサメタゾン、クラリスロマイシン、ピコスルファート、ポリエチレングリコール（電解質配合）
  - 中等度 (Moderate)：ファモチジン、ラニチジン、ラベプラゾール、オメプラゾール、シメチジン、ヒドロコルチゾン、ピオグリタゾン、ロペラミド、ブプロピオン、アプレピタント、サキサグリプチンなど

禁忌および警告の正式な内容については、添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
TxGNN の予測スコアは高いものの、裏付けは PDGFR 阻害薬に関する総説 1 編のみで、臨床試験もありません。現段階では研究課題として保留するのが妥当です。

<!-- review:begin jp-lic-20261106-nilotinib-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「また、日本での承認は取り消されており、添付文書ベースの安全性情報も確認できていません。現段階では研究課題として保留するのが妥当です。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-nilotinib-1 -->

**進める場合に必要なもの：**
- PMDA 添付文書の警告・禁忌情報の取得（安全性スクリーニングに必須）
- 詳細な作用機序データ（MOA）の確認（DrugBank など）
- 隆起性皮膚線維肉腫に対するニロチニブの前臨床・臨床データの調査（症例報告、第 2 相試験など）
- 既存の PDGFR 阻害薬（イマチニブなど）との比較評価
- QT 延長や代謝系リスクを考慮した安全性モニタリング計画

<!-- review:begin jp-lic-20261106-nilotinib-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「QT 延長や代謝系リスクを考慮した安全性モニタリング計画／日本での承認取り消しの経緯の確認と、再導入の可能性の検討」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-nilotinib-2 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「また、日本での承認は取り消されており、添付文書ベースの安全性情報も確認できていません」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「日本での承認取り消しの経緯の確認と、再導入の可能性の検討」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Cavhanza (nilotinib) prescribing information, Cycle Pharmaceuticals Ltd](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=98b197ea-bca4-427e-8737-97f70a3262bc) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 5 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 12 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：タシグナ

**販売名（規格別）**：タシグナカプセル150mg、タシグナカプセル200mg、タシグナカプセル50mg
<!-- brand-names:end -->

