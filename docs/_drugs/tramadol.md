---
layout: default
title: Tramadol
parent: モデル予測のみ
nav_order: 318
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-01
monitor_inn: "Tramadol"
predicted_indications: ["acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome", "myosclerosis", "brachyolmia", "pseudoachondroplasia", "juvenile idiopathic arthritis", "juvenile arthritis due to defect in LACC1", "rheumatoid nodulosis", "rheumatoid factor-positive polyarticular juvenile idiopathic arthritis"]
description: "Tramadol：予測新適応症は先端中節骨異形成症 Hunter-Thompson 型 (acromesomelic dysplasia, Hunter-Thompson type)（エビデンスレベル L5）。薬価基準の品目：11 件（現在収載 11 件）"
---

# Tramadol
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **9** 件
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

## Tramadol: 先端中節骨異形成症 Hunter-Thompson 型 (acromesomelic dysplasia, Hunter-Thompson type)
{: .text-alpha }

## 一言要約

トラマドールは、元々変形性関節症などの関節疾患に伴う痛みの治療に位置づけられている薬です。
TxGNN モデルは **先端中節骨異形成症 Hunter-Thompson 型 (acromesomelic dysplasia, Hunter-Thompson type)** に有効である可能性を予測していますが、この予測を支持する臨床試験や文献はありません。
エビデンスはモデル予測のみ（L5）で、機序面でも支持されないため、現時点では保留が妥当です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 非オピオイド鎮痛剤で治療困難な、疼痛を伴う各種癌及び慢性疼痛における鎮痛 |
| 予測新規適応症 | 先端中節骨異形成症 Hunter-Thompson 型 (acromesomelic dysplasia, Hunter-Thompson type) |
| TxGNN 予測スコア | 0.9999 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 11 件／全 11 件） |
| 承認番号数 | 11 件（有効 11 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-tramadol-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（トラマールOD錠25mg）の効能又は効果は「非オピオイド鎮痛剤で治療困難な、疼痛を伴う各種癌及び慢性疼痛における鎮痛」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：トラマールOD錠25mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00063379、2024年6月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00063379)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-tramadol-1 -->

## この予測が妥当である理由

米国 FDA が承認した Tramadol の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「トラマドール塩酸塩徐放性カプセルは、オピオイド作動薬であり、ノルエピネフリン及びセロトニンの再取り込み阻害薬であるトラマドールを含有する。その作用様式は完全には解明されていないが、動物試験から、少なくとも2つの相補的な機序、すなわち未変化体及び代謝物M1のμオピオイド受容体への結合、並びにノルエピネフリン及びセロトニンの再取り込みの弱い阻害が該当すると考えられる。」英語原文："Tramadol Hydrochloride Extended-Release Capsules contain tramadol, an opioid agonist, and an inhibitor of reuptake of norepinephrine and serotonin. Although its mode of action is not completely understood, from animal tests, at least two complementary mechanisms appear applicable: binding of parent and M1 metabolite to mu-opioid receptors and weak inhibition of reuptake of norepinephrine and serotonin."（[DailyMed: Tramadol Hydrochloride Extended-Release (tramadol hydrochloride) prescribing information, Trigen Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c0bc7218-3fd0-4646-96f4-25355fc84aa9)、版 2026-01-23、参照日 2026-11-19）。既知の情報では、トラマドールはμオピオイド受容体作動作用とセロトニン・ノルアドレナリン再取り込み阻害作用を併せ持つ鎮痛薬です。

一方、Hunter-Thompson 型の先端中節骨異形成症は、CDMP1/GDF5 シグナルの異常が原因の遺伝性骨格異形成症です。トラマドールの鎮痛作用はこの経路に関与せず、機序的な結びつきは見いだせません。

高スコアは、TxGNNモデル（ディープラーニング）が学習した関連疾患間の類似性を反映している可能性があり、生物学的な根拠ではありません。この予測は機序面から支持されません。上位の他の予測（短躯性骨疾患、筋硬化症、若年性特発性関節炎など）も同様で、せいぜい対症的な鎮痛にとどまり、疾患を修飾する根拠はありません。

## 文献エビデンス

予測新規適応症（先端中節骨異形成症 Hunter-Thompson 型）に関する文献は、現在ありません。

<!-- review:begin jp-lt-20261225-tramadol-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Tramadol を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT02528253](https://clinicaltrials.gov/study/NCT02528253) | A Phase 3 Study of Tanezumab for Chronic Low Back Pain | Phase 3 | Completed | 1832 | Aichi Medical University Hospital • Nagoya University Hospital • Chiba University Hospital ほか 37 施設 | 2015-08-18 – 2018-12-20 |
| [NCT00737048](https://clinicaltrials.gov/study/NCT00737048) | A Comparative Study of JNS013 in Participants With Post-Tooth-Extraction Pain | Phase 3 | Completed | 328 | Isehara • Kitakyushu • Kumamoto ほか 8 施設 | 2008-03 – 2008-09 |
| [NCT00736853](https://clinicaltrials.gov/study/NCT00736853) | An Efficacy and Safety Study of Acetaminophen Plus Tramadol Hydrochloride (JNS013) in Participants With Chronic Pain | Phase 3 | Completed | 321 | Aichi • Amagasaki • Chiba ほか 17 施設 | 2008-06 – 2009-01 |
| [NCT00736957](https://clinicaltrials.gov/study/NCT00736957) | A Long-term Efficacy and Safety Study of Tramadol Hydrochloride Plus Acetaminophen (JNS013) in Japanese Participants With Chronic Pain | Phase 3 | Completed | 219 | Chikushi • Chūō • Fukui ほか 22 施設 | 2008-05 – 2009-11 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 4 件のうち 4 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-tramadol-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622914201 | トラマドール塩酸塩ＯＤ錠５０ｍｇ「ＫＯ」 | 有効 |
| 672366101 | トラマールＯＤ錠２５ｍｇ（選） | 有効 |
| 622366201 | トラマールＯＤ錠５０ｍｇ | 有効 |
| 672366201 | トラマールＯＤ錠５０ｍｇ（選） | 有効 |
| 622914101 | トラマドール塩酸塩ＯＤ錠２５ｍｇ「ＫＯ」 | 有効 |

上表はデータ上の 11 件のうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-tramadol-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Tramadol のデータには医薬品コードが 11 件あり、うち有効が 11 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠５０ｍｇ | 2 |
| 規格・剤形 | 錠２５ｍｇ | 2 |
| 規格・剤形 | 錠１００ｍｇ | 2 |
| 規格・剤形 | 錠５０ｍｇ「ＫＯ」 | 1 |
| 規格・剤形 | 錠２５ｍｇ（選） | 1 |
| 規格・剤形 | 錠５０ｍｇ（選） | 1 |
| 規格・剤形 | 錠２５ｍｇ「ＫＯ」 | 1 |
| 規格・剤形 | 錠１５０ｍｇ | 1 |
| 単剤／配合剤 | 単剤 | 11 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 11 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-tramadol-1 -->

## 安全性に関する考慮事項

- **禁忌（疾患の関連情報）**：ナレッジグラフ上、次の疾患との禁忌関係が示されています。これは添付文書の記載ではありません。
  - 高血圧
  - 肝不全、肝疾患、肝硬変
  - てんかん
  - 不安障害
  - 糖尿病性ケトアシドーシス
  - 物質乱用・依存、離脱症候群
  - 呼吸不全
  - アセトアミノフェン中毒
  - セロトニン症候群
  - 特発性頭蓋内圧亢進症
  - アルコール離脱
  - ウェルニッケ・コルサコフ症候群
  - 中枢神経感染症
- **薬物相互作用**：100 件が確認されており、主要（Major）なものには次の薬剤が含まれます。
  - アルビモパン
  - ブプロピオン
  - シサプリド
  - デクスフェンフルラミン
  - ジエチルプロピオン
  - ドラセトロン
  - ドロナビノール
  - エフェドリン
  - フェンフルラミン

  中等度（Moderate）には、アトロピン、シメチジン、クラリスロマイシン、ファモチジンなどがあります。

詳細な警告・禁忌は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 臨床試験・文献がなく、モデル予測のみ（L5）です。
- トラマドールの作用機序は、予測された遺伝性骨格異形成症の病態と関連しません。なお、日本での件数と状態はクイック概要と日本市販情報の表にあります。

<!-- review:begin jp-lic-20261201s-tramadol-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「なお、日本では販売されており、11件の承認すべてが有効です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-tramadol-1 -->

**進める場合に必要なもの：**
- 詳細な作用機序データ（MOA）の補完
- 添付文書の警告・禁忌の取得と確認
- 予測疾患に対する機序的根拠、または前臨床・臨床データの提示
- 対症的な鎮痛用途を検討する場合は、その用途に絞った別評価（骨・関節疾患での疼痛管理）

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Tramadol Hydrochloride Extended-Release (tramadol hydrochloride) prescribing information, Trigen Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c0bc7218-3fd0-4646-96f4-25355fc84aa9) |
| 2026-12-01 | 「なお、日本では販売されており、11件の承認すべてが有効です。」→なお、日本での件数と状態はクイック概要と日本市販情報の表にあります。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→非オピオイド鎮痛剤で治療困難な、疼痛を伴う各種癌及び慢性疼痛における鎮痛… | 訂正 | [添付文書（効能又は効果）：トラマールOD錠25mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00063379、2024年6月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00063379)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 11 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 4 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：トラマール

**販売名（規格別）**：トラマドール塩酸塩OD錠25mg、トラマドール塩酸塩OD錠50mg、トラマールOD錠25mg、トラマールOD錠50mg

**配合剤（この成分を含む）**：トアラセット配合錠、トラマドール塩酸塩・アセトアミノフェン錠、トラムセット、トラムセット配合錠
<!-- brand-names:end -->

