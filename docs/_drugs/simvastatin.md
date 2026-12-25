---
layout: default
title: Simvastatin
parent: モデル予測のみ
nav_order: 282
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-08
monitor_inn: "Simvastatin"
predicted_indications: ["brain stem infarction", "cholesterol-ester transfer protein deficiency", "HIV infectious disease", "ABri amyloidosis", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
description: "Simvastatin：予測新適応症はBrain stem infarction（エビデンスレベル L5）。薬価基準の品目：24 件以上"
---

# Simvastatin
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

## Simvastatin: Brain stem infarction
{: .text-alpha }

## 一言要約

シンバスタチンは HMG-CoA 還元酵素阻害薬（スタチン）で、元々は高脂血症や家族性高コレステロール血症の治療に使用されていました。
ただしこれは既存適応症と重なる疾患です。
現在、**8 件の臨床試験**と **17 編の文献**がこの方向性を支持しています。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 高脂血症、家族性高コレステロール血症 |
| 予測新規適応症 | Brain stem infarction |
| TxGNN 予測スコア | 0.9941 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 18 件以上） |
| 承認番号数 | 24 件以上 |
| 推奨決定 | Proceed with Guardrails |

<!-- review:begin jp-lic-20261201n-simvastatin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（リポバス錠5）の効能又は効果は「高脂血症、家族性高コレステロール血症」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：リポバス錠5 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00048540、2026年9月 改訂（第7版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00048540)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-simvastatin-1 -->

## この予測が妥当である理由

米国 FDA が承認した Simvastatin の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「シンバスタチンはプロドラッグであり、投与後に活性型のβ-ヒドロキシ酸体であるシンバスタチン酸に加水分解される。シンバスタチン酸及びその代謝物は、コレステロールの前駆体であるメバロン酸へのHMG-CoAの変換を触媒する律速酵素であるHMG-CoA還元酵素の阻害剤である。」英語原文："Simvastatin is a prodrug and is hydrolyzed to its active β-hydroxyacid form, simvastatin acid, after administration. Simvastatin acid and its metabolites are inhibitors of HMG-CoA reductase, the rate-limiting enzyme that converts HMG-CoA to mevalonate, a precursor of cholesterol."（[DailyMed: Zocor (simvastatin) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8f55d5de-5a4f-4a39-8c84-c53976dd6af9)、版 2025-03-28、参照日 2026-11-19）。既知の情報によると、シンバスタチンは HMG-CoA 還元酵素阻害薬に分類され、肝臓でのコレステロール合成を抑え、LDL 受容体の発現を高めて LDL コレステロールを下げます。

そのため今回の予測は、新しい疾患への展開というより、既存適応症をモデルが再現したものと考えるのが妥当です。

臨床試験では、シンバスタチンが基礎治療または比較対照として使われた試験が中心で、シンバスタチン単独の有効性を直接検証した試験は限られます。

## 臨床試験エビデンス

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT00552097](https://clinicaltrials.gov/study/NCT00552097) | Phase 3 | 完了 | 720 | ヘテロ接合型家族性高コレステロール血症で、高用量シンバスタチンへのエゼチミブ併用と単独を比較（ENHANCE 試験） |
| [NCT00129402](https://clinicaltrials.gov/study/NCT00129402) | Phase 3 | 完了 | 248 | 10〜17 歳のヘテロ接合型患者で、エゼチミブ＋シンバスタチンとシンバスタチン単独を比較 |
| [NCT00654446](https://clinicaltrials.gov/study/NCT00654446) | Phase 3 | 完了 | 442 | ロスバスタチンとシンバスタチンの腎への影響を比較 |
| [NCT03884452](https://clinicaltrials.gov/study/NCT03884452) | Phase 3 | 完了 | 50 | ホモ接合型で、アトルバスタチンまたはシンバスタチンへのエゼチミブ追加の有効性と安全性 |
| [NCT03885921](https://clinicaltrials.gov/study/NCT03885921) | Phase 3 | 完了 | 44 | 上記の長期延長試験（最長 24 か月の安全性と忍容性） |
| [NCT01709500](https://clinicaltrials.gov/study/NCT01709500) | Phase 3 | 完了 | 249 | ヘテロ接合型でのアリロクマブ（脂質低下療法の背景にスタチン） |
| [NCT03510884](https://clinicaltrials.gov/study/NCT03510884) | Phase 3 | 完了 | 153 | 小児・思春期ヘテロ接合型でのアリロクマブ |
| [NCT03510715](https://clinicaltrials.gov/study/NCT03510715) | Phase 3 | 完了 | 18 | 小児・思春期ホモ接合型でのアリロクマブ |
| [NCT01890967](https://clinicaltrials.gov/study/NCT01890967) | Phase 2 | 完了 | 527 | 原発性高コレステロール血症での LY3015014 の用量設定試験 |

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [31696945](https://pubmed.ncbi.nlm.nih.gov/31696945/) | 2019 | メタ解析 | Cochrane Database Syst Rev | 家族性高コレステロール血症の小児に対するスタチンの評価 |
| [28685504](https://pubmed.ncbi.nlm.nih.gov/28685504/) | 2017 | メタ解析 | Cochrane Database Syst Rev | 同上（2017 年版） |
| [20614444](https://pubmed.ncbi.nlm.nih.gov/20614444/) | 2010 | メタ解析 | Cochrane Database Syst Rev | 同上（2010 年版） |
| [18376000](https://pubmed.ncbi.nlm.nih.gov/18376000/) | 2008 | 臨床試験 | N Engl J Med | 家族性高コレステロール血症で、シンバスタチン単独とエゼチミブ併用を比較（ENHANCE 試験） |
| [41824590](https://pubmed.ncbi.nlm.nih.gov/41824590/) | 2026 | ガイドライン | J Am Coll Cardiol | 2026 年版 ACC/AHA 脂質異常症管理ガイドライン |
| [41824552](https://pubmed.ncbi.nlm.nih.gov/41824552/) | 2026 | ガイドライン | Circulation | 同ガイドライン（同時掲載） |
| [12908847](https://pubmed.ncbi.nlm.nih.gov/12908847/) | 2003 | レビュー | Drug Saf | 家族性高コレステロール血症におけるシンバスタチンの利益とリスク |
| [15794711](https://pubmed.ncbi.nlm.nih.gov/15794711/) | 2005 | レビュー | Expert Opin Drug Saf | 同上の利益とリスクの再評価 |
| [9666952](https://pubmed.ncbi.nlm.nih.gov/9666952/) | 1998 | コホート | QJM | 重症ヘテロ接合型で、アトルバスタチンとシンバスタチン併用療法を比較 |
| [35629051](https://pubmed.ncbi.nlm.nih.gov/35629051/) | 2022 | 横断研究 | J Clin Med | シンバスタチン 10 mg を投与された小児患者の細胞性免疫への影響 |

<!-- review:begin jp-lt-20261225-simvastatin-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Simvastatin を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT02735707](https://clinicaltrials.gov/study/NCT02735707) | Randomized, Embedded, Multifactorial Adaptive Platform Trial for Community- Acquired Pneumonia | Phase 3 | Recruiting | 20000 | St Marianna University School of Medicine • Yokohama City University Hospital • St. Marianna University Yokohama City Seibu Hospital ほか 7 施設 | 2016-04-11 – 2029-02 |
| [NCT00114504](https://clinicaltrials.gov/study/NCT00114504) | Detection of Plaque Inflammation by Positron Emission Tomography (PET)-Effects of Simvastatin on Plaque Inflammation | N/A | Completed | 43 | Kurume University Hospital | 2004-09 – 2009-04 |
| [NCT00716846](https://clinicaltrials.gov/study/NCT00716846) | Effects of Statins on the Pharmacokinetics for Midazolam in Healthy Volunteers | N/A | Completed | 11 | Hamamatsu University School of Medicine | 2006-06 – 2008-08 |
| [NCT05580250](https://clinicaltrials.gov/study/NCT05580250) | A Study of LY3526318 in Healthy Male Japanese Participants | Phase 1 | Withdrawn | 0 | Souseikai Fukuoka Mirai Hospital | 2022-11 – 2022-12 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 4 件のうち 4 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-simvastatin-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 610462015 | リポバス錠１０ １０ｍｇ | 有効 |
| 610462016 | リポバス錠２０ ２０ｍｇ | 有効 |
| 612180263 | リポバス錠５ ５ｍｇ | 有効 |
| 621635202 | シンバスタチン錠１０ｍｇ「オーハラ」 | 薬価削除（2026-09-30、後継コード 622315500） |
| 622052801 | シンバスタチン錠２０ｍｇ「ＳＷ」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-simvastatin-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Simvastatin のデータには医薬品コードが 24 件あり、うち有効が 18 件、薬価基準から削除済みが 6 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠 | 2 |
| 規格・剤形 | 錠２０ｍｇ「ＹＤ」 | 1 |
| 規格・剤形 | 錠１０ｍｇ「あすか」 | 1 |
| 規格・剤形 | 錠１０ｍｇ「ＳＷ」 | 1 |
| 規格・剤形 | 錠１０ １０ｍｇ | 1 |
| 規格・剤形 | 錠２０ｍｇ「ＳＷ」 | 1 |
| 規格・剤形 | 錠２０ ２０ｍｇ | 1 |
| 規格・剤形 | 錠５ｍｇ「ＶＴＲＳ」 | 1 |
| 規格・剤形 | ほか 9 種類 | 9 |
| 単剤／配合剤 | 単剤 | 18 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 18 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-simvastatin-1 -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連疾患**（添付文書の記載ではなく、予測モデルの知識グラフに基づく）：肝疾患、膵炎、横紋筋融解症、ミオパチー、糖尿病、痛風、血小板減少症など
- **薬物相互作用**（計 100 件中の主なもの）：
  - 重大（Major）：アミオダロン、アムロジピン、フェノフィブラート
  - 中等度（Moderate）：パクリタキセル、ニフェジピン、オメプラゾール、エタノールなど
  - HIV 治療薬のプロテアーゼ阻害薬は CYP3A4 を阻害するため、横紋筋融解症のリスクに注意が必要です。

警告および禁忌の詳細は、添付文書を参照してください。

## 結論と次のステップ

**決定：Proceed with Guardrails**

**理由：**
家族性高コレステロール血症に対しては、完了した Phase 3 試験が複数あり、Cochrane レビューも存在します。ただし、この疾患は既存適応症と重なるため、真の新規適応症ではありません。他の予測疾患（脳幹梗塞、HIV 感染症など）は、エビデンスが乏しいか薬物相互作用の検討が中心で、保留（Hold）または研究課題の段階です。

**進める場合に必要なもの：**
- 日本の販売状況の確認（現行の承認製剤の有無を確認する）
- 添付文書の警告・禁忌の取得と解析
- 詳細な作用機序データの補充
- 既存適応症と重ならない疾患への展開を狙う場合は、新規適応症の候補の再選定
- 相互作用（特に CYP3A4 阻害薬）と筋障害のモニタリング計画

<!-- review:begin jp-lic-20261106-simvastatin-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「日本の販売状況の確認（取消済みのため、現行の承認製剤の有無を確認する）」でした。削除：医薬品マスター（薬価基準収載品目）の収載情報と一致しない記載でした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-simvastatin-1 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「取消済みのため」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Zocor (simvastatin) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8f55d5de-5a4f-4a39-8c84-c53976dd6af9) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→高脂血症、家族性高コレステロール血症… | 訂正 | [添付文書（効能又は効果）：リポバス錠5 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00048540、2026年9月 改訂（第7版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00048540)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 18 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 4 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：リポバス

**販売名（規格別）**：シンバスタチン10mg錠、シンバスタチン20mg錠、シンバスタチン5mg錠、シンバスタチン錠10mg、シンバスタチン錠20mg、シンバスタチン錠5mg、リポバス錠10 10mg、リポバス錠20 20mg、リポバス錠5 5mg
<!-- brand-names:end -->

