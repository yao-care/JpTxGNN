---
layout: default
title: Tamoxifen
parent: モデル予測のみ
nav_order: 295
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-01
monitor_inn: "Tamoxifen"
predicted_indications: ["mammary Paget disease", "Ehrlich tumor carcinoma", "botryoid-type embryonal rhabdomyosarcoma of the vagina"]
description: "Tamoxifen：予測新適応症はMammary Paget disease（エビデンスレベル L5）。薬価基準の品目：13 件（現在収載 13 件）"
---

# Tamoxifen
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

## Tamoxifen: Mammary Paget disease
{: .text-alpha }

## 一言要約

タモキシフェンはエストロゲン受容体調節薬で、元々乳癌の治療に使用されていました。
TxGNN モデルの最上位予測は乳房パジェット病 (Mammary Paget Disease) ですが、エビデンスが最も充実しているのは**乳腺上皮内癌 (Breast Carcinoma in Situ)** です。この疾患には **37 件の臨床試験**と **20 編の文献**があり、うち複数の Phase 3 RCT が支持しています。

> 補足：予測順位 1 位の乳房パジェット病は、臨床試験 1 件（タモキシフェンの有効性を検証したものではない）と症例報告中心の文献のみで、エビデンスレベルは L4 です。本レポートでは、エビデンスが最も強い上皮内癌を主な評価対象とし、他の予測は末尾にまとめます。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 乳癌 |
| 予測新規適応症 | Mammary Paget disease |
| TxGNN 予測スコア | 0.9969 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 13 件／全 13 件） |
| 承認番号数 | 13 件（有効 13 件） |
| 推奨決定 | Proceed with Guardrails |

<!-- review:begin jp-lic-20261201n-tamoxifen-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（ノルバデックス錠10mg）の効能又は効果は「乳癌」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ノルバデックス錠10mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00051598、2026年3月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00051598)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-tamoxifen-1 -->

## この予測が妥当である理由

米国 FDA が承認した Tamoxifen の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「タモキシフェンはエストロゲンアゴニスト／アンタゴニストである。タモキシフェンはエストロゲン受容体への結合においてエストロゲンと競合し、その結果、乳腺組織におけるエストロゲン受容体シグナル伝達依存性の増殖が低下する可能性がある。タモキシフェンは、マウスに異種移植したヒト乳癌細胞株に対して抗腫瘍活性を示した。」英語原文："Tamoxifen is an estrogen agonist/antagonist. Tamoxifen competes with estrogen for binding to the estrogen receptor, which can result in a decrease in estrogen receptor signaling-dependent growth in breast tissue. Tamoxifen has demonstrated antitumor activity against human breast cancer cell lines xenografted in mice."（[DailyMed: Soltamox (tamoxifen citrate) prescribing information, Mayne Pharma](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e6ff055-590c-41e6-9530-1fdf04cdbd02)、版 2021-11-29、参照日 2026-11-19）。既知の情報によると、タモキシフェンは抗悪性腫瘍薬に分類されるエストロゲン受容体調節薬で、ER 陽性乳癌での有効性が確立しています。

乳腺上皮内癌（DCIS など）は浸潤性乳癌の前駆病変であり、ER 陽性例ではエストロゲン刺激で増殖します。タモキシフェンは ER シグナルを遮断するため、同側・対側の再発を抑える機序的な根拠があります。

この予測はランダム化試験でも裏付けられています。NSABP B-24 や TAM-01 などが、DCIS・乳腺上皮内腫瘍での再発抑制効果を示しています。

## 臨床試験エビデンス

関連性の高い試験を 10 件選んで記載します。

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT06982313](https://clinicaltrials.gov/study/NCT06982313) | 記載なし | 完了 | 1545 | 低用量タモキシフェンの TAM-01 第 III 相試験の長期追跡と 3 試験の統合解析。DCIS・高リスク病変で乳癌イベントを 42% 減少 |
| [NCT01357772](https://clinicaltrials.gov/study/NCT01357772) | Phase 3 | 追跡中（募集終了） | 500 | 乳腺上皮内腫瘍で、低用量タモキシフェン 5 mg/日が浸潤癌・DCIS の発生を抑えるか検証（プラセボ対照） |
| [NCT00003857](https://clinicaltrials.gov/study/NCT00003857) | Phase 3 | 完了 | 636 | 低リスク DCIS でタモキシフェン単独と放射線併用を比較 |
| [NCT00072462](https://clinicaltrials.gov/study/NCT00072462) | Phase 3 | 完了 | 2980 | IBIS-II (DCIS)。術後のタモキシフェンとアナストロゾールを比較 |
| [NCT00053898](https://clinicaltrials.gov/study/NCT00053898) | Phase 3 | 完了 | 3104 | 温存術＋放射線後の DCIS で、アナストロゾールとタモキシフェンを比較 |
| [NCT04046159](https://clinicaltrials.gov/study/NCT04046159) | Phase 3 | 不明 | 810 | 低リスク ER 陽性 DCIS で、放射線と低用量タモキシフェンの非劣性を比較 |
| [NCT00952731](https://clinicaltrials.gov/study/NCT00952731) | Phase 2 | 完了 | 27 | DCIS の術前で、経皮 4-ヒドロキシタモキシフェンと経口タモキシフェンを比較 |
| [NCT02993159](https://clinicaltrials.gov/study/NCT02993159) | Phase 2 | 完了 | 100 | DCIS の術前で、経口タモキシフェンと経皮 4-ヒドロキシタモキシフェンを比較 |
| [NCT00290745](https://clinicaltrials.gov/study/NCT00290745) | Phase 1/2 | 完了 | 79 | DCIS に対するタモキシフェンまたはレトロゾールによる一次ホルモン療法 |
| [NCT06033092](https://clinicaltrials.gov/study/NCT06033092) | Phase 2 | 完了 | 110 | 高リスク者で、低用量タモキシフェンと生活習慣介入による SHBG 変化を比較 |

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [36917758](https://pubmed.ncbi.nlm.nih.gov/36917758/) | 2023 | RCT | J Clin Oncol | TAM-01 の 10 年成績。低用量タモキシフェンが乳腺上皮内腫瘍の再発を抑制（5 年時点で 52% 減少） |
| [30973790](https://pubmed.ncbi.nlm.nih.gov/30973790/) | 2019 | RCT | J Clin Oncol | 低用量タモキシフェン（5 mg/日・3 年）が局所・対側再発を抑制（プラセボ対照） |
| [9747868](https://pubmed.ncbi.nlm.nih.gov/9747868/) | 1998 | RCT | J Natl Cancer Inst | NSABP P-1。高リスク女性でのタモキシフェンによる乳癌予防 |
| [21398619](https://pubmed.ncbi.nlm.nih.gov/21398619/) | 2011 | RCT | J Natl Cancer Inst | NSABP B-17/B-24 での DCIS 温存術後の浸潤性同側再発の長期成績 |
| [25605856](https://pubmed.ncbi.nlm.nih.gov/25605856/) | 2015 | RCT | J Clin Oncol | RTOG 9804。低リスク DCIS で放射線と経過観察を比較 |
| [34406870](https://pubmed.ncbi.nlm.nih.gov/34406870/) | 2021 | RCT | J Clin Oncol | NRG/RTOG 9804 の長期報告（同側乳房再発が主要評価項目） |
| [25023044](https://pubmed.ncbi.nlm.nih.gov/25023044/) | 2014 | システマティックレビュー | Breast | DCIS 術後タモキシフェンの Cochrane レビューとメタ解析 |
| [23076938](https://pubmed.ncbi.nlm.nih.gov/23076938/) | 2012 | システマティックレビュー | Cochrane Database Syst Rev | DCIS 術後タモキシフェンの Cochrane レビュー |
| [20071685](https://pubmed.ncbi.nlm.nih.gov/20071685/) | 2010 | メタ解析 | J Natl Cancer Inst | DCIS の発生率・治療・転帰に関するシステマティックレビュー |
| [17145343](https://pubmed.ncbi.nlm.nih.gov/17145343/) | 2006 | Review | Semin Oncol | DCIS におけるタモキシフェンの位置づけ |

<!-- review:begin jp-lt-20261225-tamoxifen-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Tamoxifen を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT05161195](https://clinicaltrials.gov/study/NCT05161195) | Roll-over Study to Allow Continued Access to Ribociclib | Phase 4 | Active Not Recruiting | 134 | Novartis Investigative Site | 2022-07-07 – 2030-08-14 |
| [NCT05514054](https://clinicaltrials.gov/study/NCT05514054) | A Study of Imlunestrant Versus Standard Endocrine Therapy in Participants With Early Breast Cancer | Phase 3 | Active Not Recruiting | 8000 | Juntendo University Hospital • Chiba University Hospital • Chiba cancer center ほか 47 施設 | 2022-10-04 – 2032-03 |
| [NCT05952557](https://clinicaltrials.gov/study/NCT05952557) | An Adjuvant Endocrine-based Therapy Study of Camizestrant (AZD9833) in ER+/HER2- Early Breast Cancer (CAMBRIA-2) | Phase 3 | Active Not Recruiting | 5511 | Research Site | 2023-10-05 – 2037-05-06 |
| [NCT05774951](https://clinicaltrials.gov/study/NCT05774951) | A Study of Camizestrant in ER+/HER2- Early Breast Cancer After at Least 2 Years of Standard Adjuvant Endocrine Therapy | Phase 3 | Recruiting | 4300 | Research Site | 2023-03-31 – 2036-05-29 |
| [NCT04852887](https://clinicaltrials.gov/study/NCT04852887) | De-Escalation of Breast Radiation Trial for Hormone Sensitive, HER-2 Negative, Oncotype Recurrence Score Less Than or Equal to 18 Breast Cancer (DEBRA… | Phase 3 | Recruiting | 1670 | Ehime University Hospital • Hokkaido University Hospital • Hyogo Cancer Center ほか 9 施設 | 2021-06-23 – 2041-07 |
| [NCT00152178](https://clinicaltrials.gov/study/NCT00152178) | The Comparative Trial of UFT + TAM With CMF + TAM in Adjuvant Therapy for Breast Cancer (CUBC) | Phase 3 | Completed | 680 | Osaka Medical Center for Cancer and Cardiovascular Diseases | 1996-07 – 2008-08 |
| [NCT00232661](https://clinicaltrials.gov/study/NCT00232661) | PROACT - Pre-Operative Arimidex Compared To Tamoxifen | Phase 3 | Completed | 452 | Research Site | 2000-08 – 2007-12 |
| [NCT05306340](https://clinicaltrials.gov/study/NCT05306340) | A Study Evaluating the Efficacy and Safety of Giredestrant Plus Everolimus Compared With the Physician's Choice of Endocrine Therapy Plus Everolimus i… | Phase 3 | Active Not Recruiting | 373 | Aichi Cancer Center • Nagoya University Hospital • Chiba Cancer Center ほか 14 施設 | 2022-08-03 – 2027-06-15 |
| [NCT07190443](https://clinicaltrials.gov/study/NCT07190443) | Adjuvant Abemaciclib for Locoregional Recurrence of HR-positive, HER2-negative Breast Cancer (JCOG2313, AURA) | Phase 3 | Recruiting | 290 | Cancer Institute Hospital of JFCR | 2025-02-07 – 2035-02-06 |
| [NCT00605267](https://clinicaltrials.gov/study/NCT00605267) | Arimidex/Tamoxifen Neo Adjuvant Study in Premenopausal Patients With Breast Cancer Under Anti Hormonal Treatment | Phase 3 | Completed | 197 | Research Site | 2007-10 – 2010-12 |
| [NCT03423199](https://clinicaltrials.gov/study/NCT03423199) | PAlbociclib Plus Tamoxifen for the Treatment of Hormone Receptor-positive, HER2-negative Advanced Breast Cancer Women - Asian studY | Phase 3 | Unknown | 180 | Aichi Cancer Center Hospital • National Cancer Center Hospital East • National Hospital Organization Shikoku Cancer Center ほか 9 施設 | 2018-02-09 – 2025-09 |
| [NCT00241449](https://clinicaltrials.gov/study/NCT00241449) | A Trial Comparing the Efficacy and Tolerability of Faslodex With Nolvadex in Postmenopausal Women With Advanced Breast Cancer | Phase 3 | Completed | 51 | Research Site | 1998-11 – 2012-01 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 16 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-tamoxifen-1 -->

## 日本市販情報

主なものは以下のとおりです。

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620003594 | ノルバデックス錠２０ｍｇ | 有効 |
| 620003593 | ノルバデックス錠１０ｍｇ | 有効 |
| 622041701 | タモキシフェン錠２０ｍｇ「明治」 | 有効 |
| 622053001 | タモキシフェン錠２０ｍｇ「サワイ」 | 有効 |
| 620921905 | タモキシフェン錠２０ｍｇ「ＭＹＬ」 | 有効 |

上表はデータ上の 13 件のうち 5 件です。

<!-- licenses:end -->

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 内分泌療法薬（選択的エストロゲン受容体調節薬）。従来型の細胞毒性薬ではない |
| モニタリング項目 | 血小板・白血球数（ナレッジグラフ上、血小板減少・白血球減少が禁忌関連疾患に含まれる）、肝機能、血栓症の徴候、子宮内膜の状態 |

骨髄抑制リスク、催吐性、取り扱い防護については、添付文書の警告および注意事項を参照してください。

<!-- review:begin jp-lf-20261225-tamoxifen-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Tamoxifen のデータには医薬品コードが 13 件あり、うち有効が 13 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠 | 2 |
| 規格・剤形 | 錠２０ｍｇ（選） | 1 |
| 規格・剤形 | 錠１０ｍｇ「ＤＳＥＰ」 | 1 |
| 規格・剤形 | 錠２０ｍｇ「明治」 | 1 |
| 規格・剤形 | 錠１０ｍｇ「ＭＹＬ」 | 1 |
| 規格・剤形 | 錠２０ｍｇ「ＭＹＬ」 | 1 |
| 規格・剤形 | 錠２０ｍｇ「サワイ」 | 1 |
| 規格・剤形 | 錠１０ｍｇ | 1 |
| 規格・剤形 | ほか 4 種類 | 4 |
| 単剤／配合剤 | 単剤 | 13 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 13 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-tamoxifen-1 -->

## 安全性に関する考慮事項

- **禁忌関連疾患（ナレッジグラフ上の関連、添付文書の記載ではありません）**：血小板減少症、白血球減少症、脳卒中・脳血管障害・脳梗塞、肺塞栓症、高カルシウム血症、腎石灰化症、リン代謝異常、視覚障害・失明。
- **薬物相互作用**：100 件が確認されています。主な **Major** は、ブプロピオン、シメチジン、ロルカセリン、ドラセトロン、エリグルスタット、シサプリド、デクスフェンフルラミン、フェンフルラミンです。**Moderate** には、ファモチジン、ロペラミド、アプレピタント、デキサメタゾン、クラリスロマイシン、グラニセトロン、レボフロキサシンなどがあります。CYP2D6 関連の相互作用に特に注意が必要です。

警告・禁忌の添付文書情報は、今回のデータには含まれていません。

## 結論と次のステップ

**決定：Proceed with Guardrails**

**理由：**
乳腺上皮内癌では、TAM-01 や NSABP B-24 などの Phase 3 RCT が再発抑制を示しており、エビデンスは L1 です。

**進める場合に必要なもの：**
- 日本国内での製品入手可否の確認
- 添付文書（警告・禁忌）の入手と確認（PMDA）
- 作用機序データの補充（DrugBank）
- ER 状態の確認、血栓塞栓症・子宮内膜リスクの評価、CYP2D6 関連の相互作用レビュー
- 日本人集団での用量（5 mg/日と 20 mg/日）と投与期間の検討

<!-- review:begin jp-lic-20261106-tamoxifen-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「日本国内での製品入手可否の確認（現在は承認が整理済み）」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-tamoxifen-1 -->

## その他の予測適応症（参考）

| 順位 | 疾患 | スコア | エビデンスレベル | 推奨 | 要点 |
|------|------|--------|------------------|------|------|
| 1 | 乳房パジェット病 | 0.9969 | L5 | Research Question | 基礎に DCIS や浸潤癌があることが多く、効果は間接的。症例報告が中心 |
| 2 | 乳管内篩状乳腺腺癌 | 0.9969 | L5 | Hold | ER 陽性が多く機序は妥当。臨床・文献エビデンスなし |
| 5 | 脂腺乳癌 | 0.9967 | L5 | Hold | 極めて稀で ER 依存性は未確立。エビデンスなし |
| 6 | 浸潤性管状乳癌 | 0.9967 | L4 | Research Question | ER 陽性が多く機序は妥当。タモキシフェン単独の効果を示すデータなし |
| 7 | エーリッヒ腫瘍癌 | 0.9967 | L4 | Hold | マウスの移植腫瘍モデルで、ヒトの疾患ではない |
| 8 | ホルモン抵抗性乳癌 | 0.9967 | L3 | Research Question | 単剤ではなく、耐性を解除する併用療法での検討が必要 |
| 9 | ER 陽性乳癌 | 0.9967 | L1 | Proceed with Guardrails | 既存適応症と同じ領域。Phase 3 の証拠は豊富 |
| 10 | 膣のぶどう状胚性横紋筋肉腫 | 0.9967 | L5 | Hold | 機序的な関連なし。エビデンスなし |

予測 9 位の ER 陽性乳癌は既存の乳癌適応に近く、新規性は小さい点にご注意ください。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「現在は承認が整理済み」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Soltamox (tamoxifen citrate) prescribing information, Mayne Pharma](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e6ff055-590c-41e6-9530-1fdf04cdbd02) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→乳癌… | 訂正 | [添付文書（効能又は効果）：ノルバデックス錠10mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00051598、2026年3月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00051598)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 13 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 12 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ノルバデックス

**販売名（規格別）**：タモキシフェンクエン酸塩10mg錠、タモキシフェンクエン酸塩20mg錠、タモキシフェン錠10mg、タモキシフェン錠20mg、ノルバデックス錠10mg、ノルバデックス錠20mg
<!-- brand-names:end -->

