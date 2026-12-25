---
layout: default
title: Fluticasone
parent: モデル予測のみ
nav_order: 140
evidence_level: L5
indication_count: 3
monitor_inn: "Fluticasone"
predicted_indications: ["migraine disorder", "Prinzmetal angina", "migraine with brainstem aura"]
last_modified_at: 2026-12-08
description: "Fluticasone：予測新適応症は片頭痛 (Migraine Disorder)（エビデンスレベル L5）。既存適応症：アレルギー性鼻炎（プロピオン酸エステル点鼻液は血管運動性鼻炎も）"
---

# Fluticasone
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **3** 件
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

## フルチカゾン：アレルギー性鼻炎・喘息用ステロイドから片頭痛へ
{: .text-alpha }

## 一言要約

フルチカゾンは副腎皮質ステロイド（グルココルチコイド）で、日本では点鼻液や吸入剤として使われてきました（製品名からの推定。承認適応症の文言は本レポート用データに含まれていません）。
TxGNN モデルは**片頭痛 (Migraine Disorder)** に有効である可能性を予測していますが、関連する臨床試験はなく、紐づく文献は 1 編のみです。しかもその文献は有効性を支持せず、**神経精神系の有害事象**を扱ったレビューです。現時点ではモデル予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | アレルギー性鼻炎（プロピオン酸エステル点鼻液は血管運動性鼻炎も） |
| 予測新規適応症 | 片頭痛 (Migraine Disorder) |
| TxGNN 予測スコア | 0.9920 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 34 件以上） |
| 承認番号数 | 35 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201o-fluticasone-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／承認適応症の文言は未取得（製品は点鼻液・吸入剤）」でした。訂正：添付文書（アラミスト点鼻液27.5μg56噴霧用、フルチカゾン点鼻液50μg「イセイ」）の効能・効果は「アレルギー性鼻炎（プロピオン酸エステル点鼻液は血管運動性鼻炎も）」です。「承認適応症の文言は未取得（製品は点鼻液・吸入剤）」は効能・効果ではなく薬効分類の名称（KEGG の薬効分類）です（2026-12-01 確認）。出典：[添付文書（効能または効果）：アラミスト点鼻液27.5μg56噴霧用（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00067923）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00067923)；[添付文書（効能または効果）：フルチカゾン点鼻液50μg「イセイ」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00068704）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00068704)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-fluticasone-1 -->

## この予測が妥当である理由

米国 FDA が承認した Fluticasone の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「フルチカゾンプロピオン酸エステルは、抗炎症作用を有する合成3フッ素化副腎皮質ステロイドである。フルチカゾンプロピオン酸エステルは、in vitroにおいて、ヒトグルココルチコイド受容体に対し、デキサメタゾンの18倍、ベクロメタゾンプロピオン酸エステルの活性代謝物であるベクロメタゾン-17-モノプロピオネート（BMP）のほぼ2倍、ブデソニドの3倍超の結合親和性を示すことが示されている。」英語原文："Fluticasone propionate is a synthetic trifluorinated corticosteroid with anti-inflammatory activity. Fluticasone propionate has been shown in vitro to exhibit a binding affinity for the human glucocorticoid receptor that is 18 times that of dexamethasone, almost twice that of beclomethasone-17-monopropionate (BMP), the active metabolite of beclomethasone dipropionate, and over 3 times that of budesonide."（[DailyMed: Xhance (fluticasone propionate) prescribing information, Paratek Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=44fcea33-8cfa-3a5c-e063-6394a90aafb2)、版 2026-10-23、参照日 2026-11-19）。既知の情報によると、フルチカゾンは抗炎症作用をもつグルココルチコイドです。アレルギー性炎症に対する局所ステロイドとして広く使われています。

片頭痛では神経原性炎症の関与が提唱されており、グルココルチコイドの抗炎症作用が理論上は関わり得ます。ただし、これは推測の域を出ません。唯一紐づく文献は、点鼻ステロイドの神経精神系の有害事象をまとめたものです。片頭痛への有効性を示すものではなく、予測の根拠は実質的に TxGNN スコアだけです。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [18681087](https://pubmed.ncbi.nlm.nih.gov/18681087/) | 2008 | Review | Annals of Allergy, Asthma & Immunology | WHO 国際医薬品モニタリング計画の報告を用いた、点鼻ステロイド使用中の神経精神系障害のレビュー。有効性を支持する内容ではない |

<!-- review:begin jp-lt-20261225-fluticasone-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Fluticasone を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT06372496](https://clinicaltrials.gov/study/NCT06372496) | Pragmatic Open - Label Randomized Clinical Trial of FF/UMEC/VI vs Non-ellipta Usual Care ICS-LABA for Adult Participants With Uncontrolled Asthma | Phase 4 | Active Not Recruiting | 1358 | GSK Investigational Site | 2024-04-16 – 2027-06-14 |
| [NCT01762800](https://clinicaltrials.gov/study/NCT01762800) | Evaluating the Control of COPD Symptoms in Patients Treated With Tiotropium Bromide 18mcg Once Daily Alone, ADOAIR 50/250mcg Twice Daily Alone or ADOA… | Phase 4 | Completed | 407 | GSK Investigational Site | 2013-02 – 2015-09 |
| [NCT01751113](https://clinicaltrials.gov/study/NCT01751113) | A 3 Way Cross-over Study Evaluating the Effects of ADOAIR Twice Daily Plus Tiotropium Bromide Once Daily Compared With the Individual Treatments of Ja… | Phase 4 | Completed | 53 | GSK Investigational Site | 2013-02 – 2013-11 |
| [NCT01313676](https://clinicaltrials.gov/study/NCT01313676) | Study to Evaluate the Effect of Fluticasone Furoate/Vilanterol on Survival in Subjects With Chronic Obstructive Pulmonary Disease | Phase 3 | Completed | 16568 | GSK Investigational Site | 2011-01-25 – 2015-07-15 |
| [NCT02164513](https://clinicaltrials.gov/study/NCT02164513) | A Study Comparing the Efficacy, Safety and Tolerability of Fixed Dose Combination (FDC) of FF/UMEC/VI With the FDC of FF/VI and UMEC/VI; Administered… | Phase 3 | Completed | 10355 | GSK Investigational Site | 2014-06-30 – 2017-07-17 |
| [NCT02571777](https://clinicaltrials.gov/study/NCT02571777) | Study to Compare the Efficacy and Safety of QVM149 With QMF149 in Patients With Asthma | Phase 3 | Completed | 3092 | Novartis Investigative Site | 2015-12-08 – 2019-06-14 |
| [NCT02924688](https://clinicaltrials.gov/study/NCT02924688) | A Phase III Parallel Group Study, Comparing the Efficacy, Safety and Tolerability of the Fixed Dose Combination (FDC) of Fluticasone Furoate+Umeclidin… | Phase 3 | Completed | 2436 | GSK Investigational Site | 2016-10-13 – 2019-02-22 |
| [NCT02554786](https://clinicaltrials.gov/study/NCT02554786) | A Multicenter Randomized 52 Week Treatment Double-blind, Triple Dummy Parallel Group Study to Assess the Efficacy and Safety of QMF149 Compared to Mom… | Phase 3 | Completed | 2216 | Novartis Investigative Site | 2015-12-29 – 2019-06-28 |
| [NCT01086384](https://clinicaltrials.gov/study/NCT01086384) | Asthma Exacerbation Study | Phase 3 | Completed | 2020 | GSK Investigational Site | 2010-02-22 – 2011-09-15 |
| [NCT02105974](https://clinicaltrials.gov/study/NCT02105974) | Study Evaluating the Efficacy and Safety of Fluticasone Furoate/Vilanterol Inhalation Powder (FF/VI) Compared With Vilanterol Inhalation Powder (VI) i… | Phase 3 | Completed | 1621 | GSK Investigational Site | 2014-04-07 – 2015-07-08 |
| [NCT01165138](https://clinicaltrials.gov/study/NCT01165138) | Study HZA106827: Efficacy/Safety Study of Fluticasone Furoate/Vilanterol (GW642444) in Adult and Adolescent Asthmatics | Phase 3 | Completed | 612 | GSK Investigational Site | 2010-08-20 – 2011-10-19 |
| [NCT01134042](https://clinicaltrials.gov/study/NCT01134042) | Study HZA106829: Efficacy/Safety Study of Fluticasone Furoate/Vilanterol (GW642444) in Adult and Adolescent Asthmatics | Phase 3 | Completed | 587 | GSK Investigational Site | 2010-06 – 2011-10 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 26 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-fluticasone-1 -->

## 日本市販情報

件数と状態はクイック概要と下表のとおりです。主な承認は次のとおりです（承認適応症の文言は未取得）。

<!-- review:begin jp-lic-20261201s-fluticasone-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では販売されており、有効な承認が 20 件あります。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-fluticasone-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620004261 | フルナーゼ点鼻液５０μｇ５６噴霧用 ４．０８ｍｇ８ｍＬ | 薬価削除（2026-03-31） |
| 622680401 | アラミスト点鼻液２７．５μｇ１２０噴霧用 ５ｍｇ１０ｇ | 有効 |
| 621781501 | アドエア２５０ディスカス２８吸入用 ２８ブリスター | 有効 |
| 621981201 | アドエア１２５エアゾール１２０吸入用 １２．０ｇ | 有効 |
| 620009600 | フルチカゾン点鼻５０μｇ「サワイ」５６噴霧 ４．０８ｍｇ８ｍＬ | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-fluticasone-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Fluticasone のデータには医薬品コードが 35 件あり、うち有効が 34 件、薬価基準から削除済みが 1 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 噴霧 ４．０８ｍｇ８ｍＬ | 2 |
| 規格・剤形 | 吸入用 ６０ブリスター | 2 |
| 規格・剤形 | 噴霧 ２．０４ｍｇ４ｍＬ | 2 |
| 規格・剤形 | 吸入用 ２８ブリスター | 2 |
| 規格・剤形 | 吸入用 １２．０ｇ | 2 |
| 規格・剤形 | 噴霧 ４．０８ｍｇ８ｍＬ（類） | 2 |
| 規格・剤形 | 液２７．５μｇ１２０噴霧用 ５ｍｇ１０ｇ（選） | 1 |
| 規格・剤形 | 液２７．５μｇ１２０噴霧用 ５ｍｇ１０ｇ | 1 |
| 規格・剤形 | ほか 5 種類 | 5 |
| 単剤／配合剤 | 単剤 | 34 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 34 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-fluticasone-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：100 件の相互作用情報があります。主なものは次のとおりです。
  - クラリスロマイシン：**Major**
  - アプレピタント、ヒトインスリン（吸入）：Moderate
- 警告・禁忌については、添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
片頭痛については、臨床試験がなく、紐づく文献も有効性を支持していません。機序的な裏付けも推測にとどまるため、モデル予測のみの L5 段階です。

**進める場合に必要なもの：**
- 片頭痛に対するフルチカゾンの有効性を直接検討した臨床・前臨床研究
- 詳細な薬物作用機序データ（MOA）と、片頭痛病態との機序的な関連の検証
- 添付文書の警告・禁忌の確認（安全性スクリーニングの前提）
- 日本で薬価基準に収載されている製剤（クイック概要と日本市販情報の表を参照）を踏まえた、製剤・投与経路の再検討

<!-- review:begin jp-lic-20261201s-fluticasone-2 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本で販売されており有効な承認が 20 件ある点を踏まえた、製剤・投与経路の再検討」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-fluticasone-2 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Xhance (fluticasone propionate) prescribing information, Paratek Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=44fcea33-8cfa-3a5c-e063-6394a90aafb2) |
| 2026-12-01 | 「日本では販売されており、有効な承認が 20 件あります。」→件数と状態はクイック概要と下表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 「- 日本で販売されており有効な承認が 20 件ある点を踏まえた、製剤・投与経…」→- 日本で薬価基準に収載されている製剤（クイック概要と日本市販情報の表を参照）を踏まえた、製剤・… | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：承認適応症の文言は未取得（製品は点鼻液・吸入剤）→アレルギー性鼻炎（プロピオン酸エステル点鼻液は血管運動性鼻炎も） | 訂正 | [添付文書（効能または効果）：アラミスト点鼻液27.5μg56噴霧用（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00067923）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00067923)；[添付文書（効能または効果）：フルチカゾン点鼻液50μg「イセイ」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00068704）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00068704)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：承認適応症の文言は未取得（製品は点鼻液・吸入剤）→アレルギー性鼻炎（プロピオン酸エステル点鼻液は血管運動性鼻炎も） | 訂正 | [添付文書（効能または効果）：アラミスト点鼻液27.5μg56噴霧用（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00067923）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00067923)；[添付文書（効能または効果）：フルチカゾン点鼻液50μg「イセイ」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00068704）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00068704)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 34 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 12 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：アラミスト、フルナーゼ

**販売名（規格別）**：アラミスト点鼻液27.5μg120噴霧用 5mg10g、アラミスト点鼻液27.5μg56噴霧用 3mg6g、フルチカゾンフランカルボン酸エステル27.5タカタ120 5mg、フルチカゾンフランカルボン酸エステル27.5タカタ56 3mg、フルチカゾンフランカルボン酸エステル27.5トーワ120 5mg、フルチカゾンフランカルボン酸エステル27.5トーワ56 3mg、フルチカゾンフランカルボン酸エステル27.5ニットー120、フルチカゾンフランカルボン酸エステル27.5ニットー56 3mg、フルチカゾンフランカルボン酸エステル27.5杏林120 5mg、フルチカゾンフランカルボン酸エステル27.5杏林56 3mg6g、フルチカゾンフランカルボン酸エステル27.5武田テバ120、フルチカゾンフランカルボン酸エステル27.5武田テバ56 3mg、フルチカゾンプロピオン酸エステル4.08mg8mL点鼻液、フルチカゾンプロピオン酸エステル50DSP56 4.08mg8、フルチカゾンプロピオン酸エステル50JG28 2.04mg4、フルチカゾンプロピオン酸エステル50JG56 4.08mg8、フルチカゾンプロピオン酸エステル50トーワ28 2.04mg4、フルチカゾンプロピオン酸エステル50トーワ56 4.08mg8、フルチカゾンプロピオン酸エステル日本臓器112 8.16mg16、フルチカゾン点鼻25μg小児用サワイ56噴霧 2.04mg4mL、フルチカゾン点鼻25μg小児用杏林56噴霧 2.04mg4mL、フルチカゾン点鼻50μg56噴霧 4.08mg8mL、フルチカゾン点鼻50μg28噴霧 2.04mg4mL、フルチカゾン点鼻液50μg28噴霧用 2.04mg4mL、フルチカゾン点鼻液50μg56噴霧用 4.08mg8mL、フルナーゼ点鼻液50μg28噴霧用 2.04mg4mL、フルナーゼ点鼻液50μg56噴霧用 4.08mg8mL

**配合剤（この成分を含む）**：アドエア100ディスカス28吸入用 28ブリスター、アドエア100ディスカス60吸入用 60ブリスター、アドエア125エアゾール120吸入用 12.0g、アドエア250エアゾール120吸入用 12.0g、アドエア250ディスカス28吸入用 28ブリスター、アドエア250ディスカス60吸入用 60ブリスター、アドエア500ディスカス28吸入用 28ブリスター、アドエア500ディスカス60吸入用 60ブリスター、アドエア50エアゾール120吸入用 12.0g、レルベア100エリプタ14吸入用、レルベア100エリプタ30吸入用、レルベア200エリプタ14吸入用、レルベア200エリプタ30吸入用、小児用レルベア50エリプタ14吸入用、小児用レルベア50エリプタ30吸入用
<!-- brand-names:end -->

