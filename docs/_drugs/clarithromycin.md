---
layout: default
title: Clarithromycin
parent: モデル予測のみ
nav_order: 71
evidence_level: L5
indication_count: 5
monitor_inn: "Clarithromycin"
predicted_indications: ["polyclonal hyperviscosity syndrome", "hyperamylasemia", "congenital analbuminemia", "punctate epithelial keratoconjunctivitis", "blood group incompatibility"]
last_modified_at: 2026-11-24
description: "Clarithromycin：予測新適応症は多クローン性高粘稠度症候群（エビデンスレベル L5）。既存適応症：非結核性抗酸菌症、マイコバクテリウム・アビウムコンプレックス(MAC)症、ヘリコバクター・ピロリ感染症、歯周組織炎、猩紅熱、百日咳"
---

# Clarithromycin
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **5** 件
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

## クラリスロマイシン：非結核性抗酸菌症などの感染症から多クローン性高粘稠度症候群へ
{: .text-alpha }

## 一言要約

クラリスロマイシンはマクロライド系の抗生物質（タンパク質合成阻害薬）で、日本では非結核性抗酸菌症、MAC 症、ヘリコバクター・ピロリ感染症などの治療に使われています。
TxGNN モデルは**多クローン性高粘稠度症候群 (polyclonal hyperviscosity syndrome)** に有効である可能性を予測しています。ただし、この疾患を直接調べた臨床試験や文献はなく、エビデンスはモデル予測のみ（L5）です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 非結核性抗酸菌症、マイコバクテリウム・アビウムコンプレックス(MAC)症、ヘリコバクター・ピロリ感染症、歯周組織炎、猩紅熱、百日咳 |
| 予測新規適応症 | 多クローン性高粘稠度症候群 |
| TxGNN 予測スコア | 0.9935 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 18 件以上） |
| 承認番号数 | 21 件以上 |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Clarithromycin の添付文書（Prescribing Information）の「Mechanism of Action」および「Microbiology」の項によると（非公式訳）、「クラリスロマイシンはマクロライド系抗菌薬である。[…] クラリスロマイシンは感受性菌の50Sリボソームサブユニットに結合し、タンパク質合成を阻害することにより抗菌作用を示す。」英語原文："Clarithromycin is a macrolide antimicrobial drug. […] Clarithromycin exerts its antibacterial action by binding to the 50S ribosomal subunit of susceptible bacteria resulting in inhibition of protein synthesis."（[DailyMed: clarithromycin prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ba216276-b0bd-420a-9e0d-090bdfcc2460)、版 2026-11-12、参照日 2026-11-19）。既知の情報によると、クラリスロマイシンはマクロライド系抗生物質で、細菌のタンパク質合成を阻害することで抗菌作用を示します。マクロライド系には抗炎症・免疫調節作用も知られています。

しかし、多クローン性高粘稠度症候群との間に、今回まとめたデータから妥当な機序的関連を示すことはできません。TxGNN のスコアは計算上の予測にすぎず、既存適応症との関連性も現時点では未検証です。

参考として、予測上位の他の疾患についても確認しました。

- **高アミラーゼ血症 (hyperamylasemia)**（スコア 0.9935）：関連文献は 1 編のみです。マクロアミラーゼ血症を合併した *M. abscessus* 肺感染症の症例報告で、偶発的な合併にすぎず、治療効果を示すものではありません。エビデンスレベルは L5 です。
- **点状表層角膜炎 (punctate epithelial keratoconjunctivitis)**（スコア 0.9911）：マクロライドは眼瞼板腺機能不全に用いられ、間接的な機序は考えられます。マイボーム腺炎関連角結膜炎に関する 2024 年のコホート研究が 1 編ありますが、この疾患そのものを直接調べたものではないため、本レポートの基準ではエビデンスレベルを L5 とします。
- **先天性無アルブミン血症、血液型不適合**：エビデンスはなく、機序的な根拠もありません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

予測新規適応症（多クローン性高粘稠度症候群）に関する文献は、現在ありません。

<!-- review:begin jp-lt-20261225-clarithromycin-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Clarithromycin を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT01505127](https://clinicaltrials.gov/study/NCT01505127) | Efficacy of TAK-438, Amoxicillin and Clarithromycin in the First Line Eradication of H. Pylori | Phase 3 | Completed | 650 | Abiko-shi • Kashiwa-shi • Fukui-shi ほか 32 施設 | 2012-01 – 2013-06 |
| [NCT00149084](https://clinicaltrials.gov/study/NCT00149084) | Tailored Treatment of H. Pylori Infection Based Polymorphisms of CYP2C19 and 23S rRNA of H. Pylori | Phase 3 | Unknown | 296 | Hamamatsu University School of Medicine | 2003-04 |
| [NCT04630145](https://clinicaltrials.gov/study/NCT04630145) | A Study of Bedaquiline Administered as Part of a Treatment Regimen With Clarithromycin and Ethambutol in Adult Patients With Treatment-refractory Myco… | Phase 2/3 | Completed | 129 | Fukuoka University Chikushi Hospital • St. Luke's International Hospital • Fukui Prefectural Hospital ほか 44 施設 | 2021-01-08 – 2025-11-14 |
| [NCT02827942](https://clinicaltrials.gov/study/NCT02827942) | Comparison of Vonoprazan-based Dual and Triple Therapies for H. Pylori Eradication | Phase 3 | Completed | 112 | Hamamatsu University School of Medicine | 2016-07-01 – 2019-03-31 |
| [NCT00197418](https://clinicaltrials.gov/study/NCT00197418) | Second Line Therapy for the Cure of Helicobacter Pylori (H. Pylori) Infection | Phase 2/3 | Unknown | – | Hamamatsu University School of Medicine | 2003-08 |
| [NCT04070495](https://clinicaltrials.gov/study/NCT04070495) | A Drug Interaction Study of KW-6356 and Clarithromycin or Rifampicin | Phase 1 | Completed | 20 | Medical Co. LTA Sumida Hospital | 2019-08-27 – 2019-11-19 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 6 件のうち 6 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-clarithromycin-1 -->

## 日本市販情報

承認は少なくとも 20 件あり、下表の品目はいずれも単剤製剤です。このほか、ボノプラザン・アモキシシリンとの組合せ製剤（ボノサップパック４００・８００）も薬価基準に収載されています。主な承認は以下のとおりです（一覧は一部のみの可能性があります）。

<!-- review:begin jp-lic-20261201j-clarithromycin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「承認は少なくとも 20 件あり、いずれも単剤製剤です。」でした。訂正：医薬品マスター（薬価基準収載品目）の 2026-11-12 全件ファイルには、クラリスロマイシンを含む組合せ製剤ボノサップパック４００・８００（医薬品コード 622485401、622485501）が収載されており、「いずれも単剤」は日本の承認全体には当てはまりません（2026-12-01 確認）。出典：[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201j-clarithromycin-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620003932 | クラリスロマイシン錠２００ｍｇ「ＣＨ」 | 有効 |
| 620003919 | クラリスロマイシン錠５０ｍｇ小児用「ＮＰＩ」 | 有効 |
| 621752901 | クラリスロマイシン錠２００ｍｇ「トーワ」 | 有効 |
| 622909301 | クラリスロマイシン錠５０ｍｇ小児用「大正」 | 有効 |
| 621740701 | クラリスロマイシン錠小児用５０ｍｇ「ＴＣＫ」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-clarithromycin-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Clarithromycin のデータには医薬品コードが 21 件あり、うち有効が 18 件、薬価基準から削除済みが 3 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠 | 2 |
| 規格・剤形 | 錠２００ ２００ｍｇ | 1 |
| 規格・剤形 | 錠２００ｍｇ「ＣＨ」 | 1 |
| 規格・剤形 | シロップ１０％小児用「大正」 １００ｍｇ | 1 |
| 規格・剤形 | 錠５０ｍｇ小児用「ＮＰＩ」 | 1 |
| 規格・剤形 | 錠２００ｍｇ「トーワ」 | 1 |
| 規格・剤形 | 錠５０ｍｇ小児用「大正」 | 1 |
| 規格・剤形 | シロップ１０％小児用 １００ｍｇ | 1 |
| 規格・剤形 | ほか 6 種類 | 6 |
| 単剤／配合剤 | 単剤 | 18 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 18 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-clarithromycin-1 -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連**（添付文書ではなく知識グラフに記録された関係）：QT 延長症候群、torsades de pointes、心室頻拍、肝不全・肝疾患、胆汁うっ滞、ポルフィリン症、腎疾患、重症筋無力症、*Clostridium difficile* 大腸炎、骨粗鬆症・骨折、伝染性単核球症などが挙げられています。
- **薬物相互作用**：データ上 100 件の相互作用が確認されています。主なものは次のとおりです。
  - 重大 (Major)：アベマシクリブ、フェンタニル、アカラブルチニブ
  - 中等度 (Moderate)：パクリタキセル、トラマドール、ニフェジピン、アビラテロン、エチニルエストラジオールなど

詳細は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測疾患である多クローン性高粘稠度症候群を直接調べた臨床試験・文献がなく、機序的な裏付けもないため、エビデンスはモデル予測のみ（L5）です。現時点では再利用開発を進める根拠が不足しています。

**進める場合に必要なもの：**
- 多クローン性高粘稠度症候群とクラリスロマイシンの機序的関連を示す前臨床・機序研究
- 詳細な作用機序データ（MOA）の補充
- PMDA の添付文書（警告・禁忌）の取得と安全性確認
- 他の予測疾患（特に点状表層角膜炎など、間接的な機序がありうるもの）を優先候補として再評価すること

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: clarithromycin prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ba216276-b0bd-420a-9e0d-090bdfcc2460) |
| 2026-12-01 | 「承認は少なくとも 20 件あり、いずれも単剤製剤です。」→承認は少なくとも 20 件あり、下表の品目はいずれも単剤製剤です。このほか、ボノプラザン・アモキシシ | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 18 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 6 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：クラリシッド

**販売名（規格別）**：クラリシッド錠200mg、クラリシッド錠50mg小児用、クラリスドライシロップ10%小児用 100mg、クラリスロマイシン200mg錠、クラリスロマイシン50mg錠、クラリスロマイシンDS10%小児用 100mg、クラリスロマイシンDS小児用10% 100mg、クラリスロマイシンドライシロップ10%小児用 100mg、クラリスロマイシン錠200mg、クラリスロマイシン錠50mg小児用、クラリスロマイシン錠小児用50mg、クラリス錠200 200mg、クラリス錠50小児用 50mg
<!-- brand-names:end -->

