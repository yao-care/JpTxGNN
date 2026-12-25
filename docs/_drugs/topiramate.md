---
layout: default
title: Topiramate
parent: モデル予測のみ
nav_order: 315
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-01
monitor_inn: "Topiramate"
predicted_indications: ["trigeminal nerve neoplasm"]
description: "Topiramate：予測新適応症は三叉神経腫瘍 (trigeminal nerve neoplasm)（エビデンスレベル L5）。薬価基準の品目：10 件（現在収載 10 件）"
---

# Topiramate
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

## Topiramate: 三叉神経腫瘍 (trigeminal nerve neoplasm)
{: .text-alpha }

## 一言要約

トピラマートは、抗けいれん薬・抗てんかん薬・抗片頭痛薬として使われてきた薬です。
TxGNN モデルは**三叉神経腫瘍 (Trigeminal Nerve Neoplasm)** に有効である可能性を予測しています。ただし、この適応症を直接支持する臨床試験は **0 件**、文献も **0 編**で、エビデンスはモデル予測のみです。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 他の抗てんかん薬で十分な効果が認められないてんかん患者の部分発作（二次性全般化発作を含む）に対する抗てんかん薬との併用療法 |
| 予測新規適応症 | 三叉神経腫瘍 (trigeminal nerve neoplasm) |
| TxGNN 予測スコア | 0.9970 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 10 件／全 10 件） |
| 承認番号数 | 10 件（有効 10 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-topiramate-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（トピナ錠25mg）の効能又は効果は「他の抗てんかん薬で十分な効果が認められないてんかん患者の部分発作（二次性全般化発作を含む）に対する抗てんかん薬との併用療法」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：トピナ錠25mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00058829、2024年2月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00058829)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-topiramate-1 -->

## この予測が妥当である理由

米国 FDA が承認した Topiramate の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「トピラマートが抗痙攣作用及び片頭痛の予防効果を発揮する正確な機序は不明である。しかし、非臨床試験により、てんかん及び片頭痛の予防治療におけるトピラマートの有効性に寄与する可能性のある4つの特性が明らかにされている。」英語原文："The precise mechanisms by which topiramate exerts its anticonvulsant and preventive migraine effects are unknown; however, preclinical studies have revealed four properties that may contribute to topiramate's efficacy for epilepsy and the preventive treatment of migraine."（[DailyMed: Trokendi Xr (topiramate) prescribing information, Supernus Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2dc7957e-a3e5-46bb-aa66-f3250f872f5e)、版 2026-10-05、参照日 2026-11-19）。既知の情報では、トピラマートは電位依存性ナトリウムチャネル遮断、GABA-A 活性の増強、AMPA/カイニン酸受容体拮抗によって神経の過興奮を抑える抗てんかん薬です。

一方で、これらの機序から抗腫瘍作用を導く根拠は確立されていません。腫瘍生物学に基づく予測とは言えません。

この予測を腫瘍治療の根拠として扱うのは適切ではありません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

<!-- review:begin jp-lt-20261225-topiramate-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Topiramate を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT01081795](https://clinicaltrials.gov/study/NCT01081795) | A Dose-Finding Study of Topiramate (JNS019) in Participants With Migraine | Phase 2 | Completed | 387 | Bunkyō City • Chitose • Hachiōji ほか 26 施設 | 2007-04 – 2009-01 |
| [NCT01799590](https://clinicaltrials.gov/study/NCT01799590) | Continuous Treatment Study of Topiramate in Migraine Participants | Phase 2 | Completed | 296 | Chitose • Hachiōji • Isehara ほか 22 施設 | 2007-08 – 2009-11 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 2 件のうち 2 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-topiramate-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620005828 | トピナ錠１００ｍｇ | 有効 |
| 670005828 | トピナ錠１００ｍｇ（選） | 有効 |
| 670005827 | トピナ錠５０ｍｇ（選） | 有効 |
| 622529901 | トピラマート錠１００ｍｇ「アメル」 | 有効 |
| 622013901 | トピナ錠２５ｍｇ | 有効 |

上表はデータ上の 10 件のうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-topiramate-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Topiramate のデータには医薬品コードが 10 件あり、うち有効が 10 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠１００ｍｇ | 1 |
| 規格・剤形 | 錠１００ｍｇ（選） | 1 |
| 規格・剤形 | 錠５０ｍｇ（選） | 1 |
| 規格・剤形 | 錠１００ｍｇ「アメル」 | 1 |
| 規格・剤形 | 錠２５ｍｇ | 1 |
| 規格・剤形 | 錠５０ｍｇ | 1 |
| 規格・剤形 | 細粒１０％ | 1 |
| 規格・剤形 | 錠２５ｍｇ（選） | 1 |
| 規格・剤形 | ほか 2 種類 | 2 |
| 単剤／配合剤 | 単剤 | 10 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 10 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-topiramate-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：相互作用は合計 100 件が確認されています。主なものは次のとおりです。
  - 重大（Major）：メトホルミン、抗コリン薬（ヒヨスチアミン、アトロピン、スコポラミン、グリコピロニウム、クリジニウム、ジシクロミン、メペンゾラート、メチルスコポラミン、プロパンテリン、トロスピウム）
  - 中等度（Moderate）：ピオグリタゾン、モルヒネ、ドロナビノール、フェンテルミン、メトクロプラミド、グリブリド、ナビロン、フェニル酪酸 など
- **知識グラフ上の禁忌関連疾患**（添付文書の記載ではなく、TxGNN の知識グラフに基づく参考情報）：不安障害、神経症、気分変調症、腎疾患、肝疾患、胆嚢疾患、腎結石、代謝性アシドーシス、眼圧上昇、健忘性障害など

警告・禁忌の詳細については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 三叉神経腫瘍に対する臨床試験も文献もなく、根拠は TxGNN のスコアだけです。抗腫瘍作用を裏付ける機序もありません。

<!-- review:begin jp-lic-20261106-topiramate-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「抗腫瘍作用を裏付ける機序もありません。／日本では現在有効な承認がなく、すぐに進められる状況ではありません。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-topiramate-1 -->

**進める場合に必要なもの：**
- 腫瘍に対する前臨床データまたは機序データの有無の確認（現状では見当たりません）
- 添付文書の警告・禁忌の確認と、安全性評価の実施
- 作用機序データの補充
- 日本での販売・供給状況の再確認

**参考：同じ予測リスト内の他候補**
- 小規模なプラセボ対照クロスオーバー試験（3 例）とメタアナリシスがあります。優先して検討する価値があり、モニタリングを付けて慎重に進める位置づけです。
- **視覚性てんかんなどの反射てんかん群**：文献は一般的なてんかんのものが中心で、個別疾患への直接の根拠はありません。研究課題の段階です。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本では現在有効な承認がなく、すぐに進められる状況ではありません」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Trokendi Xr (topiramate) prescribing information, Supernus Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2dc7957e-a3e5-46bb-aa66-f3250f872f5e) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→他の抗てんかん薬で十分な効果が認められないてんかん患者の部分発作（二次性全般化発作を含む）… | 訂正 | [添付文書（効能又は効果）：トピナ錠25mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00058829、2024年2月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00058829)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 10 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 2 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：トピナ

**販売名（規格別）**：トピナ細粒10%、トピナ錠100mg、トピナ錠25mg、トピナ錠50mg、トピラマート錠100mg、トピラマート錠25mg、トピラマート錠50mg
<!-- brand-names:end -->

