---
layout: default
title: Duloxetine
parent: モデル予測のみ
nav_order: 104
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-01
description: "Duloxetine：予測新適応症は乳児良性発作性斜頸 (Benign Paroxysmal Torticollis of Infancy)（エビデンスレベル L5）。既存適応症：うつ病・うつ状態、糖尿病性神経障害・線維筋痛症・慢性腰痛症・変形性関節症に伴う疼痛"
monitor_inn: "Duloxetine"
predicted_indications: ["benign paroxysmal torticollis of infancy", "agoraphobia", "obsessive-compulsive disorder", "histrionic personality disorder (disease)", "schizoid personality disorder", "paranoid personality disorder", "schizotypal personality disorder", "Ohdo syndrome and variants", "ligneous conjunctivitis", "blepharophimosis - intellectual disability syndrome, Ohdo type"]
---

# Duloxetine
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **10** 件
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

## デュロキセチン：抗うつ薬（SNRI）から乳児良性発作性斜頸へ
{: .text-alpha }

## 一言要約

デュロキセチンは、セロトニン・ノルアドレナリン再取り込み阻害薬（SNRI）に分類される抗うつ薬です。
TxGNN モデルは**乳児良性発作性斜頸 (Benign Paroxysmal Torticollis of Infancy)** に有効である可能性を予測しています。ただし、この予測を裏付ける**臨床試験・文献は 0 件**で、モデル予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | うつ病・うつ状態、糖尿病性神経障害・線維筋痛症・慢性腰痛症・変形性関節症に伴う疼痛 |
| 予測新規適応症 | 乳児良性発作性斜頸 (Benign Paroxysmal Torticollis of Infancy) |
| TxGNN 予測スコア | 0.9985 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 20 件以上） |
| 承認番号数 | 20 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201o-duloxetine-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／抗うつ薬、セロトニン・ノルアドレナリン再取り込み阻害薬」でした。訂正：添付文書（サインバルタカプセル20mg）の効能・効果は「うつ病・うつ状態、糖尿病性神経障害・線維筋痛症・慢性腰痛症・変形性関節症に伴う疼痛」です。「抗うつ薬、セロトニン・ノルアドレナリン再取り込み阻害薬」は効能・効果ではなく薬効分類の名称（KEGG の薬効分類）です（2026-12-01 確認）。出典：[添付文書（効能または効果）：サインバルタカプセル20mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00058451）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00058451)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-duloxetine-1 -->

## この予測が妥当である理由

米国 FDA が承認した Duloxetine の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「ヒトにおけるデュロキセチンの抗うつ作用、中枢性疼痛抑制作用及び抗不安作用の正確な機序は不明であるが、これらの作用はCNSにおけるセロトニン作動性及びノルアドレナリン作動性活性の増強に関連すると考えられている。」英語原文："Although the exact mechanisms of the antidepressant, central pain inhibitory and anxiolytic actions of duloxetine in humans are unknown, these actions are believed to be related to its potentiation of serotonergic and noradrenergic activity in the CNS."（[DailyMed: Duloxetine Delayed-Release (duloxetine hydrochloride) prescribing information, Golden State Medical Supply, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=00628e5e-4c5b-2573-e063-6294a90a0e3b)、版 2026-08-20、参照日 2026-11-19）。既知の情報によると、デュロキセチンはセロトニンとノルアドレナリンの再取り込みを阻害する SNRI で、抗うつ薬としての有効性が確立されています。

この疾患が片頭痛関連の病態（片頭痛等価症）である場合に限り、モノアミン系への作用が理論上関与し得ます。ただしこの関連づけは推測の域を出ません。対象は乳児で、支持する臨床データもありません。そのため、機序的な妥当性は低〜限定的と評価します。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

## 日本市販情報

件数と状態はクイック概要と下表のとおりです。主なものは以下のとおりです。

<!-- review:begin jp-lic-20261201s-duloxetine-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では販売されており、有効な承認が 20 件あります。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-duloxetine-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 671978201 | サインバルタカプセル２０ｍｇ（選） | 有効 |
| 622850101 | デュロキセチンカプセル２０ｍｇ「ＫＭＰ」 | 有効 |
| 622856001 | デュロキセチンカプセル３０ｍｇ「三笠」 | 有効 |
| 622851901 | デュロキセチン錠２０ｍｇ「トーワ」 | 有効 |
| 622859801 | デュロキセチンカプセル３０ｍｇ「サワイ」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

## 安全性に関する考慮事項

- **薬物相互作用**：100 件の相互作用情報があります。重大（Major）とされたものは以下のとおりです。
  - ブプロピオン
  - ロルカセリン
  - ジエチルプロピオン
  - ドラセトロン
  - デクスフェンフルラミン
  
  中等度（Moderate）にはアスピリン、モルヒネ、エピネフリン、シメチジンなどがあります。
- **知識グラフ上の禁忌関連疾患**（添付文書の記載ではありません）：高血圧、起立性低血圧、てんかん、双極性障害、肝疾患、閉塞隅角緑内障、セロトニン症候群、抗利尿ホルモン不適合分泌症候群、血液凝固障害、物質乱用・依存など。

添付文書上の警告・禁忌は、今回取得できていません。詳細は添付文書を参照してください。

## 参考：その他の予測候補

上位 10 件の予測のうち、実際のエビデンスがあるのは次の 2 件です。

| 疾患 | スコア | エビデンスレベル | 概要 |
|------|--------|----------------|------|
| 強迫性障害 (OCD) | 0.9984 | L5（Proceed with Guardrails） | 完了した第 4 相試験 [NCT00464698](https://clinicaltrials.gov/study/NCT00464698)（n=20）と、治療抵抗性 OCD への増強療法の二重盲検 RCT [27811556](https://pubmed.ncbi.nlm.nih.gov/27811556/) があります。いずれも小規模です。 |
| 広場恐怖症 | 0.9984 | L5（Research Question） | パニック障害・全般性不安障害の研究による間接的な支持のみです。 |

残る 7 件は、乳児良性発作性斜頸を含めてすべて L5 で、支持する臨床データはありません。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 乳児良性発作性斜頸については、臨床試験も文献もなく、モデル予測のみの L5 です。

<!-- review:begin jp-lic-20261106-duloxetine-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「乳児良性発作性斜頸については、臨床試験も文献もなく、モデル予測のみの L5 です。／対象が乳児であることや、日本で現在有効な承認がないことも、進めにくい要因です。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-duloxetine-1 -->

**進める場合に必要なもの：**
- 添付文書の警告・禁忌情報の取得と安全性スクリーニング
- 詳細な作用機序データの補充
- 本疾患と片頭痛関連病態の関係、および乳児への適用可否の文献調査
- 優先度を再検討する場合は、エビデンスのある強迫性障害を候補として評価する

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「対象が乳児であることや、日本で現在有効な承認がないことも、進めにくい要因です」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Duloxetine Delayed-Release (duloxetine hydrochloride) prescribing information, Golden State Medical Supply, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=00628e5e-4c5b-2573-e063-6294a90a0e3b) |
| 2026-12-01 | 「日本では販売されており、有効な承認が 20 件あります。」→件数と状態はクイック概要と下表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：抗うつ薬、セロトニン・ノルアドレナリン再取り込み阻害薬→うつ病・うつ状態、糖尿病性神経障害・線維筋痛症・慢性腰痛症・変形性関節症に伴う疼… | 訂正 | [添付文書（効能または効果）：サインバルタカプセル20mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00058451）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00058451)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：抗うつ薬、セロトニン・ノルアドレナリン再取り込み阻害薬→うつ病・うつ状態、糖尿病性神経障害・線維筋痛症・慢性腰痛症・変形性関節症に伴う疼… | 訂正 | [添付文書（効能または効果）：サインバルタカプセル20mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00058451）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00058451)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：サインバルタ

**販売名（規格別）**：サインバルタカプセル20mg、サインバルタカプセル30mg、デュロキセチンOD錠20mg、デュロキセチンOD錠30mg、デュロキセチンカプセル20mg、デュロキセチンカプセル30mg、デュロキセチン塩酸塩20mgカプセル、デュロキセチン塩酸塩30mgカプセル、デュロキセチン錠20mg、デュロキセチン錠30mg
<!-- brand-names:end -->

