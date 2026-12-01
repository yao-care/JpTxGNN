---
layout: default
title: Phenytoin
parent: モデル予測のみ
nav_order: 244
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-01
description: "Phenytoin：予測新適応症は三叉神経腫瘍 (Trigeminal Nerve Neoplasm)（エビデンスレベル L5）。既存適応症：てんかんのけいれん発作（強直間代発作、焦点発作）、自律神経発作、精神運動発作"
monitor_inn: "Phenytoin"
predicted_indications: ["trigeminal nerve neoplasm", "trigeminal neuralgia", "beta-ketothiolase deficiency"]
---

# Phenytoin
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

## フェニトイン：抗てんかん薬から三叉神経腫瘍へ
{: .text-alpha }

## 一言要約

フェニトインは元々、抗てんかん薬として使用されていました。
TxGNN モデルは**三叉神経腫瘍 (Trigeminal Nerve Neoplasm)** に有効である可能性を予測していますが、関連する臨床試験は **0 件**、文献は **2 編**（いずれも三叉神経痛やスタージ・ウェーバー症候群に関するもので、腫瘍に対する効果を示すものではありません）にとどまります。現時点ではモデル予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | てんかんのけいれん発作（強直間代発作、焦点発作）、自律神経発作、精神運動発作（注射剤はてんかん発作重積症などで急速にけいれん発作の抑制が必要な場合） |
| 予測新規適応症 | 三叉神経腫瘍 (Trigeminal Nerve Neoplasm) |
| TxGNN 予測スコア | 0.9999 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 13 件／全 13 件） |
| 承認番号数 | 13 件（有効 13 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201o-phenytoin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／抗てんかん薬」でした。訂正：添付文書（アレビアチン散10％、アレビアチン注250mg）の効能・効果は「てんかんのけいれん発作（強直間代発作、焦点発作）、自律神経発作、精神運動発作（注射剤はてんかん発作重積症などで急速にけいれん発作の抑制が必要な場合）」です。「抗てんかん薬」は効能・効果ではなく薬効分類の名称（KEGG の薬効分類）です（2026-12-01 確認）。出典：[添付文書（効能または効果）：アレビアチン散10％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00048977）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00048977)；[添付文書（効能または効果）：アレビアチン注250mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00049480）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00049480)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-phenytoin-1 -->

## この予測が妥当である理由

米国 FDA が承認した Phenytoin の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「フェニトインが治療効果を発揮する正確な機序は確立されていないが、膜ナトリウムチャネルの電位依存的な遮断が関与し、その結果、持続的な高頻度神経発火が減少すると考えられている。」英語原文："The precise mechanism by which phenytoin exerts its therapeutic effect has not been established but is thought to involve the voltage-dependent blockade of membrane sodium channels resulting in a reduction in sustained high-frequency neuronal discharges."（[DailyMed: Extended Phenytoin Sodium (phenytoin sodium) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=363cd347-d25e-42b9-9ce7-30642f3cb353)、版 2026-06-25、参照日 2026-11-19）。一般的な薬理知識では、フェニトインは電位依存性ナトリウムチャネルを遮断し、神経細胞の反復発火を抑える抗てんかん薬です。三叉神経痛などの神経障害性疼痛にも使われてきました。

ただし、この作用は神経の過剰興奮を抑えるもので、抗腫瘍効果を示すものではありません。今回の予測は、三叉神経に関わる疾患（三叉神経痛）との症状面での重なりを反映している可能性が高く、腫瘍そのものに対する機序的な裏付けは確認できません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [17997704](https://pubmed.ncbi.nlm.nih.gov/17997704/) | 2007 | Review | Expert Rev Neurother | 三叉神経痛の内科的・外科的治療を概説。腫瘍への効果を示すものではない |
| [9157801](https://pubmed.ncbi.nlm.nih.gov/9157801/) | 1997 | Case series | An Esp Pediatr | スタージ・ウェーバー症候群 14 例の臨床経過と治療反応の報告。三叉神経腫瘍とは直接関係しない |

## 日本市販情報

件数と状態はクイック概要と下表のとおりです。

<!-- review:begin jp-lic-20261201s-phenytoin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「国内では販売されており、13件の承認のうち13件が有効です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-phenytoin-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 610421006 | アレビアチン散１０％ | 有効 |
| 611130079 | フェニトイン散 １０％ | 有効 |
| 611130046 | フェニトイン錠 ２５ｍｇ | 有効 |
| 610421009 | アレビアチン錠２５ｍｇ | 有効 |
| 620000188 | アレビアチン注２５０ｍｇ ５％５ｍＬ | 有効 |

上表はデータ上の 13 件のうち 5 件です。

<!-- licenses:end -->

## 安全性に関する考慮事項

- **禁忌に関連する疾患**：QT延長症候群・トルサード・ド・ポワント、肝不全・肝疾患・肝性脳症、ポルフィリン症、腎疾患、血小板減少症、好中球減少症・無顆粒球症、高血糖・糖尿病（糖尿病性ケトアシドーシス含む）、全身性エリテマトーデス、低血圧、睡眠時無呼吸症候群などが挙げられています。これは添付文書の記載ではありません。
- **薬物相互作用**：100 件の相互作用が確認されています。主なものは中等度で、アカルボース、ファモチジン、ラニチジン、ドキシサイクリン、ヒドロコルチゾン、メトホルミン、ピオグリタゾン、ブプロピオン、アプレピタント、デキサメタゾン、メトロニダゾール、オメプラゾールなどです。アセチルサリチル酸は軽度です。

添付文書の警告・禁忌については、PMDA の添付文書を確認してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 三叉神経腫瘍に対しては臨床試験・直接的な文献がなく、機序的にも抗腫瘍効果を支持する根拠がありません。

<!-- review:begin jp-lic-20261106-phenytoin-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「三叉神経腫瘍に対しては臨床試験・直接的な文献がなく、機序的にも抗腫瘍効果を支持する根拠がありません。エビデンスはモデル予測のみ（L5）で、日本ではすべての承認が整理済みです。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-phenytoin-1 -->

**進める場合に必要なもの：**
- 添付文書の警告・禁忌の取得（PMDA）
- 詳細な作用機序データ（DrugBank）
- 三叉神経腫瘍に対する前臨床データまたは機序的根拠
- 参考として、同じ予測リストの中で**三叉神経痛**（L3、観察研究あり）や**反射性てんかん**（驚愕てんかん、読書てんかんなど、L4）は、既存の抗てんかん作用との関連性が高く、優先的に検討する価値があります。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「エビデンスはモデル予測のみ（L5）で、日本ではすべての承認が整理済みです」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Extended Phenytoin Sodium (phenytoin sodium) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=363cd347-d25e-42b9-9ce7-30642f3cb353) |
| 2026-12-01 | 「国内では販売されており、13件の承認のうち13件が有効です。」→件数と状態はクイック概要と下表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：抗てんかん薬→てんかんのけいれん発作（強直間代発作、焦点発作）、自律神経発作、精神運動発作（注… | 訂正 | [添付文書（効能または効果）：アレビアチン散10％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00048977）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00048977)；[添付文書（効能または効果）：アレビアチン注250mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00049480）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00049480)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：抗てんかん薬→てんかんのけいれん発作（強直間代発作、焦点発作）、自律神経発作、精神運動発作 | 訂正 | [添付文書（効能または効果）：アレビアチン散10％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00048977）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00048977)；[添付文書（効能または効果）：アレビアチン注250mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00049480）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00049480)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：アレビアチン、ヒダントール

**販売名（規格別）**：アレビアチン散10%、アレビアチン注250mg 5%5mL、アレビアチン錠100mg、アレビアチン錠25mg、フェニトイン散 10%、フェニトイン錠 100mg、フェニトイン錠 25mg

**配合剤（この成分を含む）**：ヒダントールD配合錠、ヒダントールE配合錠、ヒダントールF配合錠、複合アレビアチン配合錠
<!-- brand-names:end -->

