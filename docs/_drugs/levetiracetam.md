---
layout: default
title: Levetiracetam
parent: モデル予測のみ
nav_order: 208
evidence_level: L5
indication_count: 1
monitor_inn: "Levetiracetam"
predicted_indications: ["beta-ketothiolase deficiency"]
last_modified_at: 2026-12-01
description: "Levetiracetam：予測新適応症はβ-ケトチオラーゼ欠損症 (beta-ketothiolase deficiency)（エビデンスレベル L5）。薬価基準の品目：20 件以上"
---

# Levetiracetam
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

## レボチラセタム：抗てんかん薬 → β-ケトチオラーゼ欠損症 (beta-ketothiolase deficiency)
{: .text-alpha }

## 一言要約

レボチラセタムは抗てんかん薬として使用されてきた薬です。
TxGNN モデルは **β-ケトチオラーゼ欠損症 (beta-ketothiolase deficiency)** に有効である可能性を予測していますが、現在この方向性を支持する臨床試験は **0 件**、文献も **0 編**です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | てんかん患者の部分発作（二次性全般化発作を含む）／他の抗てんかん薬で十分な効果が認められないてんかん患者の強直間代発作に対する抗てんかん薬との併用療法／注射は経口投与ができない場合の代替療法及びてんかん重積状態 |
| 予測新規適応症 | β-ケトチオラーゼ欠損症 (beta-ketothiolase deficiency) |
| TxGNN 予測スコア | 0.9990 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 20 件以上） |
| 承認番号数 | 20 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-levetiracetam-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（イーケプラ錠250mg、イーケプラ点滴静注500mg）の効能又は効果は「てんかん患者の部分発作（二次性全般化発作を含む）／他の抗てんかん薬で十分な効果が認められないてんかん患者の強直間代発作に対する抗てんかん薬との併用療法／注射は経口投与ができない場合の代替療法及びてんかん重積状態」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：イーケプラ錠250mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00058813、2026年3月 改訂（第6版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00058813)；[添付文書（効能又は効果）：イーケプラ点滴静注500mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00063084、2024年4月 改訂（第6版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00063084)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-levetiracetam-1 -->

## この予測が妥当である理由

米国 FDA が承認した Levetiracetam の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「レベチラセタムが抗てんかん作用を発揮する正確な機序は不明である。ラット脳組織において、レベチラセタムの飽和性かつ立体選択的な神経結合部位が報告されている。実験データから、この結合部位は小胞エキソサイトーシスの調節に関与すると考えられているシナプス小胞タンパク質SV2Aであることが示されている。」英語原文："The precise mechanism(s) by which levetiracetam exerts its antiepileptic effect is unknown. A saturable and stereoselective neuronal binding site in rat brain tissue has been described for levetiracetam. Experimental data indicate that this binding site is the synaptic vesicle protein SV2A, thought to be involved in the regulation of vesicle exocytosis."（[DailyMed: Keppra (levetiracetam) prescribing information, UCB, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c6d5784d-abf9-45fe-ac5a-d5c53bd50f7e)、版 2026-11-11、参照日 2026-11-19）。

β-ケトチオラーゼ欠損症は、イソロイシンとケトン体の代謝に関わる先天代謝異常症です。レベチラセタムとの間に既知の機序的なつながりはなく、症候性のてんかん発作に対する間接的な役割が考えられる程度です。

本予測を裏付ける臨床データや文献は、現時点で確認されていません。したがって、この予測はモデルによる仮説の段階にとどまります。

## 日本市販情報

日本では単剤の承認があり、一覧は一部のみの可能性があります（最新の件数と状態はクイック概要と日本市販情報の表にあります）。主な承認は以下のとおりです。

<!-- review:begin jp-lic-20261201p-levetiracetam-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では単剤の承認が計 20 件あり、そのうち少なくとも一部の記録が含まれています（一覧は一部のみの可能性があります）。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201p-levetiracetam-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622308401 | イーケプラ点滴静注５００ｍｇ ５ｍＬ | 有効 |
| 671997401 | イーケプラ錠２５０ｍｇ（選） | 有効 |
| 622880001 | レベチラセタム錠２５０ｍｇ「日医工」 | 有効 |
| 622863701 | レベチラセタム錠５００ｍｇ「フェルゼン」 | 有効 |
| 622880201 | レベチラセタムドライシロップ５０％「日医工」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

## 安全性に関する考慮事項

- **薬物相互作用**：100 件の相互作用が登録されています。中等度のものとして、モルヒネ（リポソーム製剤を含む）、ドロナビノール、メトクロプラミド、ナビロン、アヘン、シブトラミンが挙げられます。カルシトリオール、パントプラゾール、グリメピリド、メトホルミンなどは、重症度が不明です。

その他の安全性情報（警告・禁忌）については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測スコアは高いものの、臨床試験も文献もなく、機序的な裏付けもないため、エビデンスはモデル予測のみ（L5）です。

**進める場合に必要なもの：**
- 詳細な薬物作用機序データ（MOA）の取得
- 添付文書の警告・禁忌情報の確認
- β-ケトチオラーゼ欠損症との機序的関連を示す前臨床または臨床研究の有無の調査

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Keppra (levetiracetam) prescribing information, UCB, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c6d5784d-abf9-45fe-ac5a-d5c53bd50f7e) |
| 2026-12-01 | 「単剤の承認が計 20 件」→件数を書かず、クイック概要と表を参照 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→てんかん患者の部分発作（二次性全般化発作を含む）／他の抗てんかん薬で十分な効果が認められな… | 訂正 | [添付文書（効能又は効果）：イーケプラ錠250mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00058813、2026年3月 改訂（第6版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00058813)；[添付文書（効能又は効果）：イーケプラ点滴静注500mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00063084、2024年4月 改訂（第6版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00063084)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：イーケプラ

**販売名（規格別）**：イーケプラドライシロップ50%、イーケプラ点滴静注500mg 5mL、イーケプラ錠250mg、イーケプラ錠500mg、レベチラセタムDS50%、レベチラセタムドライシロップ50%、レベチラセタム点滴静注500mg 5mL、レベチラセタム粒状錠250mg、レベチラセタム粒状錠500mg、レベチラセタム錠250mg、レベチラセタム錠500mg
<!-- brand-names:end -->

