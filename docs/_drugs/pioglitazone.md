---
layout: default
title: Pioglitazone
parent: モデル予測のみ
nav_order: 246
evidence_level: L5
indication_count: 9
monitor_inn: "Pioglitazone"
predicted_indications: ["opsismodysplasia", "focal stiff limb syndrome", "classic stiff person syndrome", "thiamine-responsive dysfunction syndrome", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy", "idiopathic localized lipodystrophy", "pancreatic agenesis"]
last_modified_at: 2026-12-08
description: "Pioglitazone：予測新適応症はオプシスモ異形成症 (Opsismodysplasia)（エビデンスレベル L5）。既存適応症：2型糖尿病（PPARγ 作動薬）"
---

# Pioglitazone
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

## ピオグリタゾン：2型糖尿病から オプシスモ異形成症 へ
{: .text-alpha }

## 一言要約

ピオグリタゾンは PPARγ 作動薬で、元々 2 型糖尿病の治療に使用されていました。
TxGNN モデルは **オプシスモ異形成症 (Opsismodysplasia)** に有効である可能性を予測していますが、
現時点でこの予測を直接支持する臨床試験や文献はなく、**モデル予測のみ**の段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 2型糖尿病（PPARγ 作動薬） |
| 予測新規適応症 | オプシスモ異形成症 (Opsismodysplasia) |
| TxGNN 予測スコア | 0.9959 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 21 件以上） |
| 承認番号数 | 22 件以上 |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Pioglitazone の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「ACTOSはチアゾリジンジオン系薬剤であり、その作用機序はインスリンの存在に依存する。ACTOSは末梢及び肝臓におけるインスリン抵抗性を低下させ、その結果、インスリン依存性のグルコース処理を増加させ、肝糖産生を減少させる。[…] ピオグリタゾンはインスリン分泌促進薬ではない。」英語原文："ACTOS is a thiazolidinedione that depends on the presence of insulin for its mechanism of action. ACTOS decreases insulin resistance in the periphery and in the liver resulting in increased insulin-dependent glucose disposal and decreased hepatic glucose output. […] Pioglitazone is not an insulin secretagogue."（[DailyMed: Actos (pioglitazone) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d2ddc491-88a9-4063-9150-443b4fa4330c)、版 2025-03-28、参照日 2026-11-19）。既知の情報によると、ピオグリタゾンはチアゾリジン系の PPARγ 作動薬で、インスリン抵抗性を改善することで 2 型糖尿病に有効性が示されています。

オプシスモ異形成症は、INPPL1 (SHIP2) の変異によって PI3K／インスリンシグナルが影響を受ける骨異形成症です。インスリンシグナルという共通の経路を介した関連は考えられますが、あくまで推測の域を出ず、根拠は TxGNN の予測のみです。

### その他の予測候補（参考）

同じ予測リストには、次のような疾患も含まれています。いずれも臨床試験・文献による裏付けはなく、エビデンスレベルは L5、推奨は Hold です。

| 順位 | 疾患 | スコア | 機序上の見立て |
|------|------|--------|----------------|
| 2 | 限局性スティッフリム症候群 | 0.9950 | PPARγ の抗炎症作用。直接の関連は未確立 |
| 3 | 古典的スティッフパーソン症候群 | 0.9950 | 免疫調整作用による推測のみ |
| 4 | チアミン反応性機能障害症候群 | 0.9948 | インスリン感受性改善。効果の根拠なし |
| 5 | 薬剤性限局性リポジストロフィー | 0.9930 | 脂肪細胞分化の促進で理論上は妥当だが、臨床根拠なし |
| 6 | 遠心性リポジストロフィー | 0.9926 | 同上 |
| 7 | 圧迫性限局性脂肪萎縮症 | 0.9924 | 同上。機械的要因による病態 |
| 8 | 特発性限局性リポジストロフィー | 0.9919 | 同上 |
| 9 | 膵無形成 | 0.9918 | β 細胞機能が必要なため、膵組織がない病態では効果が期待しにくい |

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

第 1 位の予測（オプシスモ異形成症）に関連する文献はありません。

なお、第 9 位の膵無形成について 7 編の文献が検索されましたが、いずれも 2 型糖尿病や PPARγ 作動薬一般に関する内容で、膵無形成そのものを扱ったものではありません。参考として主なものを示します。

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [16644631](https://pubmed.ncbi.nlm.nih.gov/16644631/) | 2006 | RCT | Diabetes Care | メトホルミン不十分例の 2 型糖尿病で、ムラグリタザルとピオグリタゾンの血糖・脂質改善を比較 |
| [20859539](https://pubmed.ncbi.nlm.nih.gov/20859539/) | 2010 | Review | Vasc Health Risk Manag | 2 型糖尿病でのピオグリタゾンとアログリプチン併用療法の病態生理学的妥当性 |
| [23680744](https://pubmed.ncbi.nlm.nih.gov/23680744/) | 2013 | Review | Hosp Pract | チアゾリジン系薬の多面的作用と β 細胞機能保護 |
| [15892654](https://pubmed.ncbi.nlm.nih.gov/15892654/) | 2005 | Review | Curr Mol Med | PPARγ 作動薬の臨床的意義、インスリン抵抗性と β 細胞機能への作用 |
| [22068250](https://pubmed.ncbi.nlm.nih.gov/22068250/) | 2012 | Review | Endocr Pract | 前糖尿病におけるインスリン抵抗性と β 細胞機能障害を標的とした治療 |

<!-- review:begin jp-lt-20261225-pioglitazone-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Pioglitazone を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT00212004](https://clinicaltrials.gov/study/NCT00212004) | Pioglitazone Protects Diabetes Mellitus (DM) Patients Against Re-Infarction (PPAR Study) | Phase 4 | Terminated | 630 | National Cardiovascular Center | 2005-04 – 2018-04 |
| [NCT01472497](https://clinicaltrials.gov/study/NCT01472497) | Effects of Pioglitazone in Hypertensive Patients | Phase 4 | Completed | 16 | Tottori University Hospital | 2007-04 – 2012-03 |
| [NCT00736099](https://clinicaltrials.gov/study/NCT00736099) | Safety and Efficacy of Linagliptin (BI 1356) as Monotherapy or in Combination in Type 2 DM | Phase 3 | Completed | 2122 | 1218.40.81001 Boehringer Ingelheim Investigational Site • 1218.40.81005 Boehringer Ingelheim Investigational Site • 1218.40.81002 Boehringer Ingelheim Investigational Site ほか 2 施設 | 2008-08 |
| [NCT00641043](https://clinicaltrials.gov/study/NCT00641043) | Efficacy vs Placebo as Initial Combination Therapy With Pioglitazone | Phase 3 | Completed | 389 | 1218.15.81001 Boehringer Ingelheim Investigational Site • 1218.15.81005 Boehringer Ingelheim Investigational Site • 1218.15.81002 Boehringer Ingelheim Investigational Site ほか 2 施設 | 2008-03 |
| [NCT01026194](https://clinicaltrials.gov/study/NCT01026194) | Efficacy and Safety Study of MP-513 in Combination With Thiazolidinedione in Patients With Type 2 Diabetes | Phase 3 | Completed | 204 | Shinjukuku | 2009-12 – 2011-06 |
| [NCT01225081](https://clinicaltrials.gov/study/NCT01225081) | A Study to Assess the Efficacy and Safety of ASP1941 in Combination With Pioglitazone in Type 2 Diabetic Patients | Phase 3 | Completed | 152 | Chugoku • Chūbu • Hokkaido ほか 4 施設 | 2010-09-15 – 2012-04-28 |
| [NCT00846716](https://clinicaltrials.gov/study/NCT00846716) | Shiga Progression of Diabetes, Nephropathy and Retinopathy | N/A | Unknown | 400 | Shiga University of Medical Science | 2008-03 – 2011-11 |
| [NCT00722631](https://clinicaltrials.gov/study/NCT00722631) | Anti-Inflammatory Effects of Pioglitazone | N/A | Completed | 70 | Kurume University Hospital | 2007-05 – 2012-04 |
| [NCT01819402](https://clinicaltrials.gov/study/NCT01819402) | Pioglitazone Decreases Visceral Fat Metabolism | N/A | Unknown | 60 | Kurume University | 2012-03 |
| [NCT07444424](https://clinicaltrials.gov/study/NCT07444424) | A Study to Investigate the Effect of AZD5004 on Mitiglinide and Pioglitazone in Healthy Participants | Phase 1 | Completed | 32 | Research Site | 2026-03-13 – 2026-07-02 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 10 件のうち 10 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-pioglitazone-1 -->

## 日本市販情報

件数と状態はクイック概要と下表のとおりです。主な承認は以下のとおりです。

<!-- review:begin jp-lic-20261201s-pioglitazone-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本の承認 20 件はすべて有効で、現在販売されています。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-pioglitazone-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 610432041 | アクトス錠３０ ３０ｍｇ | 有効 |
| 610432040 | アクトス錠１５ １５ｍｇ | 有効 |
| 622053101 | ピオグリタゾン錠１５ｍｇ「サワイ」 | 有効 |
| 622055801 | ピオグリタゾン錠１５ｍｇ「トーワ」 | 有効 |
| 622164401 | ピオグリタゾン錠３０ｍｇ「ＴＳＵ」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-pioglitazone-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Pioglitazone のデータには医薬品コードが 22 件あり、うち有効が 21 件、薬価基準から削除済みが 1 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠３０ ３０ｍｇ | 2 |
| 規格・剤形 | 錠１５ｍｇ「トーワ」 | 2 |
| 規格・剤形 | 錠１５ｍｇ「ＤＳＥＰ」 | 2 |
| 規格・剤形 | 錠１５ｍｇ「日医工」 | 1 |
| 規格・剤形 | 錠１５ １５ｍｇ | 1 |
| 規格・剤形 | 錠１５ｍｇ「ＦＦＰ」 | 1 |
| 規格・剤形 | 錠１５ｍｇ「サワイ」 | 1 |
| 規格・剤形 | 錠１５ｍｇ「ＴＳＵ」 | 1 |
| 規格・剤形 | ほか 10 種類 | 10 |
| 単剤／配合剤 | 単剤 | 21 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 21 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-pioglitazone-1 -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連疾患**（添付文書ではなく知識グラフに基づく）：腎疾患、肝疾患、胆嚢疾患、うっ血性心不全、下垂体機能低下症（成長ホルモン欠損症、性腺機能低下症、Kallmann 症候群、Sheehan 症候群などを含む）、副腎皮質機能不全（Addison 病）、胸腺疾患、感染症
- **薬物相互作用**：100 件の相互作用が確認されています（DDInter 由来、20 件を確認）。主に中等度（Moderate）で、軽微（Minor）も含まれます。
  - 中等度：アセタゾラミド、ヒドロコルチゾン、ホルモテロール、サルブタモール、エピネフリン、フェニレフリン、プソイドエフェドリン、ヒドロクロロチアジド、エタノール、アビラテロン、アルペリシブ、アロエベラ葉
  - 軽微：ニフェジピン、エチニルエストラジオール、リポ酸、アミノグルテチミド、外用ステロイド各種

警告および禁忌の詳細は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測を裏付ける臨床試験も文献もなく、エビデンスはモデル予測のみ（L5）です。また、安全性の主要データ（添付文書の警告・禁忌）は未入手のため、現時点では先に進められません。

<!-- review:begin jp-lic-20261201s-pioglitazone-2 -->

> **確認による訂正（2026-12-01）**：元の記載は「また、日本では販売されており有効な承認が 20 件ありますが、安全性の主要データ（添付文書の警告・禁忌）は未入手のため、現時点では先に進められません。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-pioglitazone-2 -->

**進める場合に必要なもの：**
- PMDA 添付文書の警告・禁忌の取得（安全性スクリーニングに必須）
- 詳細な作用機序データ（MOA）の取得
- オプシスモ異形成症（INPPL1/SHIP2 経路）とピオグリタゾンの機序的関連を示す前臨床データ
- 疾患に特異的な文献・臨床試験の調査
- 剤形・投与経路の適合性の確認
- 上位候補のうち、リポジストロフィー系疾患は機序上の妥当性が比較的高いため、優先的な再評価を検討

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Actos (pioglitazone) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d2ddc491-88a9-4063-9150-443b4fa4330c) |
| 2026-12-01 | 「日本の承認 20 件はすべて有効で、現在販売されています。」→件数と状態はクイック概要と下表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 「また、日本では販売されており有効な承認が 20 件ありますが、安全性の主要デ…」→また、安全性の主要データ（添付文書の警告・禁忌）は未入手のため、現時点では先に進められません。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 21 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 10 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：アクトス

**販売名（規格別）**：アクトスOD錠15 15mg、アクトスOD錠30 30mg、アクトス錠15 15mg、アクトス錠30 30mg、ピオグリタゾンOD錠15mg、ピオグリタゾンOD錠30mg、ピオグリタゾン塩酸塩15mg口腔内崩壊錠、ピオグリタゾン塩酸塩15mg錠、ピオグリタゾン塩酸塩30mg口腔内崩壊錠、ピオグリタゾン塩酸塩30mg錠、ピオグリタゾン錠15mg、ピオグリタゾン錠30mg
<!-- brand-names:end -->

