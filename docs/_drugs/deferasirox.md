---
layout: default
title: Deferasirox
parent: モデル予測のみ
nav_order: 104
evidence_level: L5
indication_count: 5
monitor_inn: "deferasirox"
predicted_indications: ["HIV infectious disease", "chronic hepatitis C virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "obsolete familial combined hyperlipidemia", "dermatofibrosarcoma protuberans"]
last_modified_at: 2026-12-01
description: "Deferasirox：予測新適応症はHIV感染症 (HIV infectious disease)（エビデンスレベル L5）。薬価基準の品目：8 件（現在収載 7 件）"
---

# Deferasirox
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

## デフェラシロクス：キレート剤 → HIV感染症 (HIV infectious disease)
{: .text-alpha }

## 一言要約

デフェラシロクスは鉄キレート作用を持つ薬剤で、日本では鉄過剰蓄積の解毒薬として使われています。
TxGNN モデルは **HIV感染症 (HIV infectious disease)** に有効である可能性を予測しています。
ただし、関連する臨床試験は登録されておらず、文献も 2 編のみで、HIV を直接検討した研究はありません。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 輸血による慢性鉄過剰症（注射用鉄キレート剤治療が不適当な場合） |
| 予測新規適応症 | HIV感染症 (HIV infectious disease) |
| TxGNN 予測スコア | 0.9940 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 7 件／全 8 件） |
| 承認番号数 | 8 件（有効 7 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-deferasirox-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（ジャドニュ顆粒分包90mg）の効能又は効果は「輸血による慢性鉄過剰症（注射用鉄キレート剤治療が不適当な場合）」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ジャドニュ顆粒分包90mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00066986、2021年9月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00066986)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-deferasirox-1 -->

## この予測が妥当である理由

米国 FDA が承認した Deferasirox の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「Exjade（デフェラシロクス）は、鉄（Fe 3+ として）に選択的な経口活性キレート剤である。鉄と2:1の比率で高い親和性をもって結合する三座配位子である。デフェラシロクスは亜鉛及び銅に対する親和性が非常に低いものの、デフェラシロクス投与後にはこれらの微量金属の血清中濃度にさまざまな程度の低下がみられる。」英語原文："Exjade (deferasirox) is an orally active chelator that is selective for iron (as Fe 3+ ). It is a tridentate ligand that binds iron with high affinity in a 2:1 ratio. Although deferasirox has very low affinity for zinc and copper there are variable decreases in the serum concentration of these trace metals after the administration of deferasirox."（[DailyMed: Exjade (deferasirox) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3495a70c-870c-4968-940e-8baea152cf85)、版 2026-01-28、参照日 2026-11-19）。デフェラシロクスは鉄キレート剤であり、体内の過剰な鉄を結合して排出を促す薬剤です。

HIV-1 の複製は、感染者の鉄の状態に影響されることが知られています。収集された in vitro 研究（2021 年）では、エンドリソソーム内の鉄が制限されると、HIV-1 Tat 蛋白の多量体化と β-カテニン発現が高まり、Tat による HIV-1 LTR の転写活性化が抑えられると報告されています。この点から、鉄キレートが HIV に影響し得るという間接的な機序の示唆はあります。

ただし、この研究はデフェラシロクス自体の抗 HIV 効果を検証したものではなく、細胞レベルの知見にとどまります。HIV を直接対象とした臨床試験や文献が確認できないため、エビデンスレベルは L5 としています。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [34550543](https://pubmed.ncbi.nlm.nih.gov/34550543/) | 2021 | In vitro | Journal of neurovirology | エンドリソソーム内の鉄の制限が、Tat による HIV-1 LTR 転写活性化を抑える可能性を示した（デフェラシロクス自体の検証ではない） |
| [16529348](https://pubmed.ncbi.nlm.nih.gov/16529348/) | 2006 | Review | Journal of the American Pharmacists Association | ラメルテオン、チプラナビル、ネパフェナク、デフェラシロクスの新薬紹介（HIV への効果に関する記載はなし） |

<!-- review:begin jp-lt-20261225-deferasirox-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Deferasirox を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT00631163](https://clinicaltrials.gov/study/NCT00631163) | Efficacy and Safety of Deferasirox in Patients With Chronic Anemia and Transfusional Hemosiderosis | Phase 2 | Completed | 102 | Novartis Investigative Site | 2007-10 – 2012-02 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 1 件のうち 1 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-deferasirox-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622868401 | デフェラシロクス顆粒分包３６０ｍｇ「サワイ」 | 有効 |
| 622573201 | ジャドニュ顆粒分包９０ｍｇ | 有効 |
| 622816001 | デフェラシロクス顆粒分包３６０ｍｇ「サンド」 | 有効 |
| 622868301 | デフェラシロクス顆粒分包９０ｍｇ「サワイ」 | 有効 |
| 622573301 | ジャドニュ顆粒分包３６０ｍｇ | 有効 |

上表はデータ上の 8 件のうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-deferasirox-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Deferasirox のデータには医薬品コードが 8 件あり、うち有効が 7 件、薬価基準から削除済みが 1 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 顆粒分包３６０ｍｇ「サワイ」 | 1 |
| 規格・剤形 | 顆粒分包９０ｍｇ | 1 |
| 規格・剤形 | 顆粒分包３６０ｍｇ「サンド」 | 1 |
| 規格・剤形 | 顆粒分包９０ｍｇ「サワイ」 | 1 |
| 規格・剤形 | 顆粒分包３６０ｍｇ | 1 |
| 規格・剤形 | 顆粒分包３６０ｍｇ（選） | 1 |
| 規格・剤形 | 顆粒分包９０ｍｇ「サンド」 | 1 |
| 単剤／配合剤 | 単剤 | 7 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 7 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-deferasirox-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：重大（Major）な相互作用として、ヒドロコルチゾン、デキサメタゾン、ベタメタゾン、トリアムシノロン、アムホテリシン B（各製剤）、メサラジン、バルサラジド、アセチルサリチル酸が報告されています。中等度（Moderate）では、ラベプラゾール、ピオグリタゾン、アロセトロン、アプレピタント、クラリスロマイシン、サキサグリプチン、水酸化アルミニウム、シサプリドなどがあります。相互作用の検索結果は計 100 件でした。

詳細な警告・禁忌は、添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
HIV を直接検討した臨床試験や文献がなく、根拠は間接的な in vitro 研究とモデル予測のみです。機序データも不足しているため、現時点では開発を進める段階ではありません。

**進める場合に必要なもの：**
- デフェラシロクスの作用機序データ（MOA）の補充
- 添付文書の警告・禁忌の確認（現在未取得）
- デフェラシロクス自体の抗 HIV 活性を調べる前臨床（in vitro）研究
- HIV 感染者における鉄代謝とキレート療法の安全性・有効性を検討する研究計画

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Exjade (deferasirox) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3495a70c-870c-4968-940e-8baea152cf85) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→輸血による慢性鉄過剰症（注射用鉄キレート剤治療が不適当な場合）… | 訂正 | [添付文書（効能又は効果）：ジャドニュ顆粒分包90mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00066986、2021年9月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00066986)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 7 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 1 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ジャドニュ

**販売名（規格別）**：ジャドニュ顆粒分包360mg、ジャドニュ顆粒分包90mg、デフェラシロクス顆粒分包360mg、デフェラシロクス顆粒分包90mg
<!-- brand-names:end -->

