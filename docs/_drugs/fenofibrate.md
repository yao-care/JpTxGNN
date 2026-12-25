---
layout: default
title: Fenofibrate
parent: モデル予測のみ
nav_order: 132
evidence_level: L5
indication_count: 1
monitor_inn: "Fenofibrate"
predicted_indications: ["cholesterol-ester transfer protein deficiency"]
last_modified_at: 2026-12-08
description: "Fenofibrate：予測新適応症はコレステロールエステル転送蛋白欠損症（エビデンスレベル L5）。既存適応症：高脂血症、家族性高脂血症"
---

# Fenofibrate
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

## フェノフィブラート：脂質異常症からコレステロールエステル転送蛋白欠損症へ
{: .text-alpha }

## 一言要約

フェノフィブラートは PPARα 作動薬で、日本では高脂血症・家族性高脂血症の治療に使用されています。
TxGNN モデルは**コレステロールエステル転送蛋白欠損症 (cholesterol-ester transfer protein deficiency)** に有効である可能性を予測していますが、この疾患を直接検討した臨床試験や文献はなく、動物・機序に関する文献 3 編があるのみです。エビデンスはモデル予測の段階（L5）にとどまります。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 高脂血症、家族性高脂血症 |
| 予測新規適応症 | コレステロールエステル転送蛋白欠損症 |
| TxGNN 予測スコア | 0.9961 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 12 件／全 14 件） |
| 承認番号数 | 14 件（有効 12 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Fenofibrate の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「Antaraの活性本体はフェノフィブリン酸である。動物及びヒトにおけるフェノフィブリン酸の薬理作用は、フェノフィブラートの経口投与により検討されている。臨床で認められるフェノフィブリン酸の脂質改善作用は、in vivoではトランスジェニックマウスにおいて、in vitroではヒト肝細胞培養において、PPARα受容体の活性化により説明されている。」英語原文："The active moiety of Antara is fenofibric acid. The pharmacological effects of fenofibric acid in both animals and humans have been studied through oral administration of fenofibrate. The lipid-modifying effects of fenofibric acid seen in clinical practice have been explained in vivo in transgenic mice and in vitro in human hepatocyte cultures by the activation of PPAR alpha receptor."（[DailyMed: Antara (fenofibrate) prescribing information, Lupin Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=24790a18-0291-4b88-a724-acac43b616ce)、版 2025-10-01、参照日 2026-11-19）。既知の情報によると、フェノフィブラートはペルオキシソーム増殖因子活性化受容体α（PPARα）作動薬、かつトリグリセリド合成阻害薬に分類され、脂質異常症での有効性が確立されています。

データ上の機序的な手がかりとして、PPARα の活性化は HDL コレステロールを上昇させ、リン脂質転送蛋白（PLTP）の遺伝子発現を誘導し、CETP 経路と重なる形でリポ蛋白代謝に影響すると考えられています。ただしこれは間接的な裏付けにとどまります。

CETP 欠損症は HDL コレステロールが高値となる稀な遺伝性疾患です。フェノフィブラートはさらに HDL を上げる方向に働くため、治療上の意義は明確ではありません。ヒトでの臨床的根拠は確認されていません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

いずれも動物研究で、CETP 欠損症そのものを対象にした研究ではありません。

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [20332533](https://pubmed.ncbi.nlm.nih.gov/20332533/) | 2010 | 動物研究 | J Cardiovasc Pharmacol Ther | ヒト ApoB100/CETP トランスジェニックマウスで、CETP 阻害薬と PPARα 作動薬（フェノフィブラート）の脂質プロファイルへの影響を検討 |
| [11342537](https://pubmed.ncbi.nlm.nih.gov/11342537/) | 2001 | 動物研究 | J Biol Chem | フェノフィブラート投与マウスで PLTP 遺伝子の誘導により HDL が大型化 |
| [30271349](https://pubmed.ncbi.nlm.nih.gov/30271349/) | 2018 | 動物研究 | Front Physiol | HDL 値と糞中コレステロール排泄・コレステロール引き抜き能の相関がなく、HDL の機能性が重要であることを示唆 |

<!-- review:begin jp-lt-20261225-fenofibrate-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Fenofibrate を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT02984982](https://clinicaltrials.gov/study/NCT02984982) | Evaluation of Effect of Alirocumab on Coronary Atheroma Volume in Japanese Patients Hospitalized for Acute Coronary Syndrome With Hypercholesterolemia | Phase 4 | Completed | 206 | Investigational Site Number 392026 • Investigational Site Number 392022 • Investigational Site Number 392032 ほか 36 施設 | 2016-11-15 – 2018-07-27 |
| [NCT06623539](https://clinicaltrials.gov/study/NCT06623539) | Efficacy and Safety of Pemafibrate for Nonalcoholic Fatty Liver Disease | Phase 2 | Unknown | 360 | Yokohama city university | 2020-12-23 – 2026-03 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 2 件のうち 2 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-fenofibrate-1 -->

## 日本市販情報

フェノフィブラート単剤の品目があります。件数と状態はクイック概要と下表のとおりです。

<!-- review:begin jp-lic-20261201s-fenofibrate-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「フェノフィブラート単剤の承認が 12 件あります。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-fenofibrate-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622090701 | リピディル錠５３．３ｍｇ | 有効 |
| 622096801 | トライコア錠５３．３ｍｇ | 有効 |
| 622090801 | リピディル錠８０ｍｇ | 有効 |
| 622096901 | トライコア錠８０ｍｇ | 有効 |
| 622590601 | フェノフィブラート錠８０ｍｇ「武田テバ」 | 有効 |

上表はデータ上の 14 件のうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-fenofibrate-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Fenofibrate のデータには医薬品コードが 14 件あり、うち有効が 12 件、薬価基準から削除済みが 2 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠５３．３ｍｇ | 2 |
| 規格・剤形 | 錠８０ｍｇ（選） | 2 |
| 規格・剤形 | 錠８０ｍｇ | 2 |
| 規格・剤形 | 錠５３．３ｍｇ（選） | 2 |
| 規格・剤形 | 錠８０ｍｇ「武田テバ」 | 1 |
| 規格・剤形 | 錠５３．３ｍｇ「武田テバ」 | 1 |
| 規格・剤形 | 錠５３．３ｍｇ「ＴＳＰ」 | 1 |
| 規格・剤形 | 錠８０ｍｇ「ＴＳＰ」 | 1 |
| 単剤／配合剤 | 単剤 | 12 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 12 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-fenofibrate-1 -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連（添付文書の記載ではありません）**：肝不全・肝疾患、膵炎、胆嚢疾患・胆石症、ミオパチー・横紋筋融解症、腎機能障害、血小板減少・白血球減少・好中球減少などの血液疾患が、知識グラフ上で禁忌の関係として記録されています。
- **薬物相互作用**：データ上 100 件が検出されています。中等度として、スルホニル尿素系薬（アセトヘキサミド、クロルプロパミド、グリメピリド、グリピジド、グリブリド）、各種インスリン製剤、エソメプラゾール、ケノデオキシコール酸などが挙げられます。血糖降下薬との併用では血糖管理に注意が必要です。

警告・禁忌の正式な内容については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測スコアは高いものの、CETP 欠損症そのものを直接検討した臨床試験・文献はなく、動物・機序研究による間接的な示唆のみです。また CETP 欠損症では HDL がすでに高値であり、HDL をさらに上げるフェノフィブラートの治療上の利点は不明です。

**進める場合に必要なもの：**
- 添付文書（PMDA）の警告・禁忌の取得と確認
- 詳細な作用機序データ（DrugBank 等）の補充
- CETP 欠損症における治療上の必要性と目標アウトカムの整理
- ヒトでの症例報告や観察研究などの直接的エビデンスの探索

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Antara (fenofibrate) prescribing information, Lupin Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=24790a18-0291-4b88-a724-acac43b616ce) |
| 2026-12-01 | 「フェノフィブラート単剤の承認が 12 件あります。」→フェノフィブラート単剤の品目があります。件数と状態はクイック概要と下表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 12 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 2 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：トライコア、リピディル

**販売名（規格別）**：トライコア錠53.3mg、トライコア錠80mg、フェノフィブラート53.3mg錠、フェノフィブラート80mg錠、フェノフィブラート錠53.3mg、フェノフィブラート錠80mg、リピディル錠53.3mg、リピディル錠80mg
<!-- brand-names:end -->

