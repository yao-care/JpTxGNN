---
layout: default
title: Glimepiride
parent: モデル予測のみ
nav_order: 149
evidence_level: L5
indication_count: 9
monitor_inn: "Glimepiride"
predicted_indications: ["focal stiff limb syndrome", "classic stiff person syndrome", "opsismodysplasia", "thiamine-responsive dysfunction syndrome", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy", "idiopathic localized lipodystrophy", "pancreatic agenesis"]
last_modified_at: 2026-11-24
description: "Glimepiride：予測新適応症はfocal stiff limb syndrome（局所性スティフ・リム症候群）（エビデンスレベル L5）。既存適応症：2 型糖尿病（糖尿病治療薬、血糖降下薬、スルホニル尿素受容体作動薬）"
---

# Glimepiride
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

## グリメピリド：2型糖尿病から focal stiff limb syndrome へ
{: .text-alpha }

## 一言要約

グリメピリドはスルホニル尿素系の血糖降下薬で、元々 2 型糖尿病の治療に使用されています。
TxGNN モデルは **focal stiff limb syndrome（局所性スティフ・リム症候群）** に有効である可能性を予測していますが、この疾患を直接検討した臨床試験・文献は**ありません**。エビデンスはモデル予測のみ（L5）です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 2 型糖尿病（糖尿病治療薬、血糖降下薬、スルホニル尿素受容体作動薬） |
| 予測新規適応症 | focal stiff limb syndrome（局所性スティフ・リム症候群） |
| TxGNN 予測スコア | 0.9975 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 20 件以上） |
| 承認番号数 | 20 件以上 |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Glimepiride の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「グリメピリドは主に膵β細胞からのインスリン分泌を刺激することにより血糖を低下させる。スルホニルウレア系薬剤は膵β細胞の細胞膜にあるスルホニルウレア受容体に結合し、ATP感受性カリウムチャネルを閉鎖させることにより、インスリン分泌を刺激する。」英語原文："Glimepiride primarily lowers blood glucose by stimulating the release of insulin from pancreatic beta cells. Sulfonylureas bind to the sulfonylurea receptor in the pancreatic beta-cell plasma membrane, leading to closure of the ATP-sensitive potassium channel, thereby stimulating the release of insulin."（[DailyMed: Glimepiride 3 Mg (glimepiride) prescribing information, Lifsa Drugs LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=51157849-7990-4a8b-ae50-eda1baf93cfa)、版 2024-08-20、参照日 2026-11-19）。既知の情報によると、グリメピリドは膵β細胞の KATP チャネルを閉鎖してインスリン分泌を促進するスルホニル尿素系薬剤で、2 型糖尿病での使用が確立されています。

focal stiff limb syndrome は、GABA 作動性・グリシン作動性の神経伝達の障害（自己免疫が関与）を背景とする稀な神経疾患です。グリメピリドとの機序的な関連は確立されておらず、この予測は TxGNN モデルの出力に基づくものにとどまります。

同じスコア帯には、classic stiff person syndrome（0.9975）も挙がっています。この疾患は抗 GAD65 自己免疫を背景に糖尿病を合併しやすく、モデルが抗糖尿病薬と関連づけた可能性があります。ただし、神経症状に対する効果を支持する直接的な根拠はありません。

その他の予測候補（opsismodysplasia、thiamine-responsive dysfunction syndrome、各種局所性リポジストロフィー、pancreatic agenesis）も、いずれも臨床試験・文献による裏付けはなく、機序的な関連は推測の域を出ません。特に pancreatic agenesis ではβ細胞が存在しないため、グリメピリドの作用機序は成立しません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

予測第 1 位の疾患について、関連する文献はありません。

<!-- review:begin jp-lt-20261225-glimepiride-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Glimepiride を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT01123980](https://clinicaltrials.gov/study/NCT01123980) | Comparison of the Blood Sugar Lowering Effect of Biphasic Insulin Aspart 30 and Insulin Glargine Both Combined With Metformin and Glimepiride in Chine… | Phase 4 | Completed | 521 | Novo Nordisk Investigational Site | 2010-05 – 2011-06 |
| [NCT02528019](https://clinicaltrials.gov/study/NCT02528019) | Metabolic and Cardiovascular Effects of Dipeptidyl Peptidase-4 (DPP-4) or Sodium-glucose Co-transporter Type 2 (SGLT2) Inhibitors | Phase 4 | Unknown | 100 | Kurume University Hospital | 2015-08 – 2018-08 |
| [NCT02312063](https://clinicaltrials.gov/study/NCT02312063) | Dietary Impacts on Glucose-lowering Effects of Sitagliptin in Type 2 Diabetes | Phase 4 | Completed | 48 | Saiseikai Noe Hospital Osaka • Kansai Electric Power Hospital | 2015-02 – 2016-05 |
| [NCT02649465](https://clinicaltrials.gov/study/NCT02649465) | SGLT2 Inhibitor Versus Sulfonylurea on Type 2 Diabetes With NAFLD | Phase 4 | Completed | 40 | Kanazawa University Graduate School of Medical Sciences | 2015-11-11 – 2021-06-30 |
| [NCT02301806](https://clinicaltrials.gov/study/NCT02301806) | Effects of Sitaglpitin on Endothelial Function During the OGTT in T2DM | Phase 4 | Unknown | 30 | Dokkyo Medical University • Mibu | 2015-01 – 2017-07 |
| [NCT01243424](https://clinicaltrials.gov/study/NCT01243424) | CAROLINA: Cardiovascular Outcome Study of Linagliptin Versus Glimepiride in Patients With Type 2 Diabetes | Phase 3 | Completed | 6103 | Daishinkai Medical Corporation Ookuma Hospital • Chibanishi General Hospital • New Tokyo Heart Clinic ほか 11 施設 | 2010-11-11 – 2018-08-21 |
| [NCT01087502](https://clinicaltrials.gov/study/NCT01087502) | Safety and Efficacy of Linagliptin in Type-2-diabetes Mellitus Patients With Moderate to Severe Renal Impairment | Phase 3 | Completed | 241 | 1218.64.81005 Boehringer Ingelheim Investigational Site • 1218.64.81006 Boehringer Ingelheim Investigational Site • 1218.64.81001 Boehringer Ingelheim Investigational Site ほか 5 施設 | 2010-03 |
| [NCT00924573](https://clinicaltrials.gov/study/NCT00924573) | Comparative Study of HOE490 O (Glimepiride and Metformin) Compared With Placebo on Top of Glimepiride | Phase 3 | Completed | 189 | Sanofi-Aventis Administrative Office | 2009-05 – 2010-03 |
| [NCT01585792](https://clinicaltrials.gov/study/NCT01585792) | Double Blind Comparative Study of TAK-875 | Phase 3 | Completed | 80 | Fukuoka • Sumida-ku | 2012-05 – 2012-12 |
| [NCT01183104](https://clinicaltrials.gov/study/NCT01183104) | START-J: SiTAgliptin in eldeRly Trial in Japan | N/A | Completed | 305 | Japan Association for Diabetes Education and Care | 2010-08 – 2015-01 |
| [NCT00722631](https://clinicaltrials.gov/study/NCT00722631) | Anti-Inflammatory Effects of Pioglitazone | N/A | Completed | 70 | Kurume University Hospital | 2007-05 – 2012-04 |
| [NCT01819402](https://clinicaltrials.gov/study/NCT01819402) | Pioglitazone Decreases Visceral Fat Metabolism | N/A | Unknown | 60 | Kurume University | 2012-03 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 12 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-glimepiride-1 -->

## 日本市販情報

日本では単一成分製剤として多数の承認があります。件数と状態はクイック概要と下表のとおりです。

<!-- review:begin jp-lic-20261201s-glimepiride-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では単一成分製剤として多数の承認があり、いずれも有効な承認です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-glimepiride-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 670443003 | アマリール３ｍｇ錠（選） | 有効 |
| 671982701 | アマリール０．５ｍｇ錠（選） | 有効 |
| 622985901 | グリメピリド錠３ｍｇ「ＮＣ」 | 有効 |
| 622631401 | グリメピリド錠０．５ｍｇ「フェルゼン」 | 有効 |
| 622127301 | グリメピリド錠０．５ｍｇ「サンド」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

承認番号は少なくとも 20 件ありますが、この一覧は一部である可能性があります。

<!-- review:begin jp-lf-20261225-glimepiride-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Glimepiride のデータには医薬品コードが 20 件あり、うち有効が 20 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠 | 2 |
| 規格・剤形 | 錠（選） | 2 |
| 規格・剤形 | 錠１ｍｇ「ケミファ」 | 1 |
| 規格・剤形 | 錠３ｍｇ「ＮＣ」 | 1 |
| 規格・剤形 | 錠０．５ｍｇ「フェルゼン」 | 1 |
| 規格・剤形 | 錠０．５ｍｇ「サンド」 | 1 |
| 規格・剤形 | 錠３ｍｇ「ＹＤ」 | 1 |
| 規格・剤形 | 錠０．５ｍｇ「ＪＧ」 | 1 |
| 規格・剤形 | ほか 10 種類 | 10 |
| 単剤／配合剤 | 単剤 | 20 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 20 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-glimepiride-1 -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連**（添付文書の記載ではなく、知識グラフに記録された関係）：腎疾患、肝疾患、胆嚢疾患、うっ血性心不全、下垂体機能低下症（成長ホルモン欠損症、低ゴナドトロピン性性腺機能低下症、Kallmann 症候群、Sheehan 症候群などを含む）、胸腺疾患、骨粗鬆症（閉経後骨粗鬆症を含む）、感染症。
- **薬物相互作用**（DDInter、全 100 件中の一部）：
  - 中等度：フェニレフリン、アセブトロール、アセタゾラミド、ファモチジン、ラニチジン、アシトレチン、ホルモテロール、プソイドエフェドリン、ケトロラク、エピネフリン、イブプロフェン、エチニルエストラジオール、ヒドロコルチゾン、アルブグルチド、サルブタモール、エタノール、ニタゾキサニド、ヒドロクロロチアジド
  - 軽度：ヒドロコルチゾン（外用）、アロメタゾン（外用）

警告・禁忌の詳細は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測疾患を直接検討した臨床試験・文献がなく、機序的な裏付けも乏しいため、エビデンスはモデル予測のみ（L5）です。さらに、スルホニル尿素系薬剤を神経疾患の治療に用いる根拠も示されていません。

**進める場合に必要なもの：**
- 詳細な作用機序データ（MOA）の取得と、GABA/グリシン作動性機構との関連の検討
- 添付文書（PMDA）に基づく警告・禁忌の確認
- 前臨床研究または症例報告など、対象疾患を直接扱うエビデンスの収集
- 低血糖リスクを含む、非糖尿病患者での安全性評価

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Glimepiride 3 Mg (glimepiride) prescribing information, Lifsa Drugs LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=51157849-7990-4a8b-ae50-eda1baf93cfa) |
| 2026-12-01 | 「日本では単一成分製剤として多数の承認があり、いずれも有効な承認です。」→日本では単一成分製剤として多数の承認があります。件数と状態はクイック概要と下表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 20 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 12 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：アマリール

**販売名（規格別）**：アマリール0.5mg錠、アマリール1mg錠、アマリール3mg錠、グリメピリド0.5mg口腔内崩壊錠、グリメピリド0.5mg錠、グリメピリド1mg口腔内崩壊錠、グリメピリド1mg錠、グリメピリド3mg口腔内崩壊錠、グリメピリド3mg錠、グリメピリドOD錠0.5mg、グリメピリドOD錠1mg、グリメピリドOD錠3mg、グリメピリド錠0.5mg、グリメピリド錠1mg、グリメピリド錠3mg
<!-- brand-names:end -->

