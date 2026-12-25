---
layout: default
title: Meropenem
parent: 中エビデンスレベル
nav_order: 229
evidence_level: L3
indication_count: 7
monitor_inn: "Meropenem"
predicted_indications: ["bacterial arthritis", "epiglottitis", "laryngitis", "paratyphoid fever", "Lyme disease", "gonococcal urethritis", "Ureaplasma urethritis"]
last_modified_at: 2026-12-01
description: "Meropenem：予測新適応症は細菌性関節炎 (bacterial arthritis)（エビデンスレベル L3）。薬価基準の品目：19 件（現在収載 19 件）"
---

# Meropenem
{: .fs-9 }

エビデンスレベル: **L3** | 予測適応症: **7** 件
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

## Meropenem: 細菌性関節炎 (bacterial arthritis)
{: .text-alpha }

## 一言要約

メロペネムは、細菌の細胞壁合成を阻害するカルバペネム系の注射用抗菌薬です。
TxGNN モデルは**細菌性関節炎 (bacterial arthritis)** に有効である可能性を予測しています。
関連する臨床試験の登録はなく、このデータにある 20 編の文献のうち、関節炎に直接関わるのは少数の観察研究と症例報告です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 感性菌による敗血症、皮膚感染症、骨髄炎、関節炎、扁桃炎、肺炎、肺膿瘍、膿胸、慢性呼吸器病変の二次感染、複雑性膀胱炎、腎盂腎炎、腹膜炎、胆嚢炎、胆管炎、肝膿瘍、子宮内感染、化膿性髄膜炎、眼内炎、中耳炎、副鼻腔炎、顎炎など／発熱性好中球減少症 |
| 予測新規適応症 | 細菌性関節炎 (bacterial arthritis) |
| TxGNN 予測スコア | 0.9992 |
| エビデンスレベル | L3 |
| 日本市販状況 | 販売中（有効な承認 19 件／全 19 件） |
| 承認番号数 | 19 件（有効 19 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-meropenem-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（メロペン点滴用バイアル0.25g）の効能又は効果は「感性菌による敗血症、皮膚感染症、骨髄炎、関節炎、扁桃炎、肺炎、肺膿瘍、膿胸、慢性呼吸器病変の二次感染、複雑性膀胱炎、腎盂腎炎、腹膜炎、胆嚢炎、胆管炎、肝膿瘍、子宮内感染、化膿性髄膜炎、眼内炎、中耳炎、副鼻腔炎、顎炎など／発熱性好中球減少症」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：メロペン点滴用バイアル0.25g 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00054716、2026年4月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00054716)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-meropenem-1 -->

## この予測が妥当である理由

メロペネムはペニシリン結合タンパク質（PBP）に結合し、細菌の細胞壁合成を阻害するカルバペネム系抗菌薬です。グラム陰性菌とグラム陽性菌に広く活性があります。米国 FDA が承認した Meropenem の添付文書（Prescribing Information）の「Mechanism of Action」および「Microbiology」の項によると（非公式訳）、「メロペネムは抗菌薬である。[…] メロペネムの殺菌作用は細胞壁合成の阻害によるものである。メロペネムは大部分のグラム陽性菌及びグラム陰性菌の細胞壁を透過し、標的であるペニシリン結合タンパク（PBP）に結合する。」英語原文："Meropenem is an antibacterial drug. […] The bactericidal activity of meropenem results from the inhibition of cell wall synthesis. Meropenem penetrates the cell wall of most gram-positive and gram-negative bacteria to bind penicillin-binding-protein (PBP) targets."（[DailyMed: meropenem prescribing information, Civica, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b0075b72-c3cc-f844-e053-2a95a90a417f)、版 2026-11-02、参照日 2026-11-19）。

細菌性関節炎（化膿性関節炎）の原因菌には、類鼻疽菌 (*Burkholderia pseudomallei*)、ESBL 産生肺炎桿菌、連鎖球菌などがあります。これらはメロペネムの抗菌スペクトラムと重なります。実際に、骨関節型の類鼻疽 22 例の後ろ向きレビューでは、全分離株がメロペネムに感受性でした。ESBL 産生肺炎桿菌による化膿性関節炎の症例報告では、メロペネムとアミカシンの併用に関節鏡下洗浄を加えて治療に成功しています。

ただし、これらは間接的な観察データと症例報告にとどまります。関節炎を対象とした対照試験はなく、有効性を確立する根拠にはまだなりません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [17433752](https://pubmed.ncbi.nlm.nih.gov/17433752/) | 2007 | 症例報告 | Joint Bone Spine | ESBL 産生肺炎桿菌による化膿性関節炎 2 例を、メロペネム＋アミカシンと早期の関節鏡下洗浄で治療し成功 |
| [35146367](https://pubmed.ncbi.nlm.nih.gov/35146367/) | 2021 | コホート | Le Infezioni in Medicina | 骨関節型類鼻疽の後ろ向きコホート研究。臨床像を整理 |
| [39489417](https://pubmed.ncbi.nlm.nih.gov/39489417/) | 2024 | 後ろ向きレビュー | Indian J Med Microbiol | 筋骨格系類鼻疽 22 例のうち化膿性関節炎 9 例。全分離株がメロペネムに感受性 |
| [39380073](https://pubmed.ncbi.nlm.nih.gov/39380073/) | 2024 | 症例報告 | J Med Case Rep | 化膿性関節炎を伴う播種性類鼻疽。通常の抗菌薬療法が難しかった事例 |
| [38375100](https://pubmed.ncbi.nlm.nih.gov/38375100/) | 2024 | 症例報告 | Infect Drug Resist | 豚連鎖球菌による化膿性髄膜炎に関節炎を合併した症例 |
| [38808002](https://pubmed.ncbi.nlm.nih.gov/38808002/) | 2024 | 症例報告 | Front Public Health | 豚連鎖球菌感染症は敗血症、髄膜炎、関節炎を起こしうる。髄膜炎の症例 |
| [39193962](https://pubmed.ncbi.nlm.nih.gov/39193962/) | 2024 | コホート | Clin Lab | 幼児の骨・関節感染症における病原体分布と薬剤耐性の解析 |
| [37713001](https://pubmed.ncbi.nlm.nih.gov/37713001/) | 2024 | 観察研究 | Eur J Orthop Surg Traumatol | 整形外科感染症（化膿性関節炎を含む）の抗菌薬感受性プロファイルから経験的治療を検討 |
| [33857030](https://pubmed.ncbi.nlm.nih.gov/33857030/) | 2021 | 前臨床 | J Bone Joint Surg Am | メロペネムなどの骨セメント（PMMA）中での熱安定性と溶出動態を評価 |
| [36678359](https://pubmed.ncbi.nlm.nih.gov/36678359/) | 2022 | レビュー | Pathogens | 類鼻疽に対する抗菌薬とファージ療法の比較 |

<!-- review:begin jp-lt-20261225-meropenem-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Meropenem を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT02735707](https://clinicaltrials.gov/study/NCT02735707) | Randomized, Embedded, Multifactorial Adaptive Platform Trial for Community- Acquired Pneumonia | Phase 3 | Recruiting | 20000 | St Marianna University School of Medicine • Yokohama City University Hospital • St. Marianna University Yokohama City Seibu Hospital ほか 7 施設 | 2016-04-11 – 2029-02 |
| [NCT01808092](https://clinicaltrials.gov/study/NCT01808092) | A Study Comparing Ceftazidime-Avibactam Versus Meropenem in Hospitalized Adults With Nosocomial Pneumonia | Phase 3 | Completed | 969 | Research Site | 2013-04 – 2016-01 |
| [NCT03032380](https://clinicaltrials.gov/study/NCT03032380) | Clinical Study of Cefiderocol (S-649266) for the Treatment of Nosocomial Pneumonia Caused by Gram-negative Pathogens | Phase 3 | Completed | 300 | Shionogi Research Site | 2017-10-24 – 2019-04-01 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 3 件のうち 3 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-meropenem-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620007518 | メロペン点滴用キット０．５ｇ ５００ｍｇ生理食塩液１００ｍＬ付 | 有効 |
| 620007520 | メロペン点滴用バイアル０．５ｇ ５００ｍｇ | 有効 |
| 620007519 | メロペン点滴用バイアル０．２５ｇ ２５０ｍｇ | 有効 |

上表はデータ上の 19 件のうち 3 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-meropenem-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Meropenem のデータには医薬品コードが 19 件あり、うち有効が 19 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 液１００ｍＬ付 | 1 |
| 規格・剤形 | 注用０．２５ｇ「日医工」 ２５０ｍｇ | 1 |
| 規格・剤形 | 注用０．５ｇ「日医工」 ５００ｍｇ | 1 |
| 規格・剤形 | 注バッグ０．５ｇ明治 ５００ｍｇ生食１００ｍＬ付 | 1 |
| 規格・剤形 | 注用０．２５ｇ「トーワ」 ２５０ｍｇ | 1 |
| 規格・剤形 | 注用０．５ｇ「トーワ」 ５００ｍｇ | 1 |
| 規格・剤形 | 注用０．２５ｇ「明治」 ２５０ｍｇ | 1 |
| 規格・剤形 | 注用０．５ｇ「明治」 ５００ｍｇ | 1 |
| 規格・剤形 | ほか 9 種類 | 9 |
| 単剤／配合剤 | 単剤 | 19 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 19 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-meropenem-1 -->

## 安全性に関する考慮事項

**薬物相互作用**（全 14 件。うち重要度が高いもの）：
- **Major**：ブプロピオン、イオヘキソール、イオパミドール
- **Moderate**：ピコスルファート、ポリエチレングリコール（電解質配合）、ニチシノン、硫酸ナトリウム、リンデン、エチニルエストラジオール、アルペリシブ、エンコラフェニブ、ミコフェノール酸、ペメトレキセド、テリフルノミド

警告・禁忌の詳細については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 細菌性関節炎に直接関わるのは、観察研究と症例報告にとどまります。比較試験や関連する臨床試験の登録はなく、予測を支持する根拠はまだ間接的です。
- 骨関節型類鼻疽でのメロペネム感受性や、ESBL 産生菌による症例での治療成功は、研究課題として追う価値があります。

**進める場合に必要なもの：**
- 化膿性関節炎に対するメロペネムの有効性を評価する比較試験、または前向き観察研究
- 関節腔内への薬物移行性と投与量・投与期間の検討
- 添付文書の警告・禁忌の確認と、特定集団（腎機能低下、てんかんなど）での安全性評価
- 詳細な作用機序データの補完

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: meropenem prescribing information, Civica, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b0075b72-c3cc-f844-e053-2a95a90a417f) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→感性菌による敗血症、皮膚感染症、骨髄炎、関節炎、扁桃炎、肺炎、肺膿瘍、膿胸、慢性呼吸器病変… | 訂正 | [添付文書（効能又は効果）：メロペン点滴用バイアル0.25g 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00054716、2026年4月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00054716)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 19 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 3 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：メロペン

**販売名（規格別）**：メロペン点滴用キット0.5g 500mg生理食塩液100mL付、メロペン点滴用バイアル0.25g 250mg、メロペン点滴用バイアル0.5g 500mg
<!-- brand-names:end -->

