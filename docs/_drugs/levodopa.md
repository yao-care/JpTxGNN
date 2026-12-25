---
layout: default
title: Levodopa
parent: モデル予測のみ
nav_order: 211
evidence_level: L5
indication_count: 1
monitor_inn: "Levodopa"
predicted_indications: ["Rasmussen subacute encephalitis"]
last_modified_at: 2026-12-01
description: "Levodopa：予測新適応症はラスムッセン亜急性脳炎 (Rasmussen subacute encephalitis)（エビデンスレベル L5）。薬価基準の品目：7 件（現在収載 6 件）"
---

# Levodopa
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

## レボドパ：ドパミン前駆体 → ラスムッセン亜急性脳炎 (Rasmussen subacute encephalitis)
{: .text-alpha }

## 一言要約

レボドパはドパミンの前駆体で、ドパミン作動性の経路に作用する薬剤です。
TxGNN モデルは**ラスムッセン亜急性脳炎 (Rasmussen subacute encephalitis)** に有効である可能性を予測していますが、現時点で関連する臨床試験や文献はなく、**モデル予測のみ**の段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | パーキンソン病、パーキンソン症候群 |
| 予測新規適応症 | ラスムッセン亜急性脳炎 (Rasmussen subacute encephalitis) |
| TxGNN 予測スコア | 0.9906 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 6 件／全 7 件） |
| 承認番号数 | 7 件（有効 6 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-levodopa-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（ドパストンカプセル250mg、ドパストン静注25mg）の効能又は効果は「パーキンソン病、パーキンソン症候群」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ドパストンカプセル250mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00056045、2023年11月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00056045)；[添付文書（効能又は効果）：ドパストン静注25mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00056046、2026年4月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00056046)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-levodopa-1 -->

## この予測が妥当である理由

米国 FDA が承認した Levodopa の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「ドパミンの代謝前駆物質であるレボドパは、血液脳関門を通過し、脳内でドパミンに変換されると推定されている。これが、レボドパがパーキンソン病の症状を軽減する機序であると考えられている。」英語原文："Levodopa, the metabolic precursor of dopamine, crosses the blood-brain barrier and presumably is converted to dopamine in the brain. This is thought to be the mechanism whereby levodopa relieves symptoms of Parkinson's disease."（[DailyMed: Inbrija (levodopa) prescribing information, Merz Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=077c0f39-a3a2-4b2b-a184-09131889dcfb)、版 2026-07-20、参照日 2026-11-19）。レボドパはドパミン前駆体として脳内でドパミンに変換され、ドパミン作動性の経路に作用する薬剤として知られています。

一方、ラスムッセン脳炎は、片側大脳皮質の炎症と難治性てんかんを特徴とする免疫介在性の慢性局所性脳炎です。レボドパのドパミン作動性の作用と、この疾患の病態との間に、確立された機序的なつながりは認められていません。

TxGNN の予測スコア 0.9906 は計算上の予測値にすぎず、機序面の裏付けは今後の検討課題です。薬剤との類似性についても評価は未実施です。

<!-- review:begin jp-lt-20261225-levodopa-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Levodopa を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT05435729](https://clinicaltrials.gov/study/NCT05435729) | A Pharmacodynamics and Safety Study of DSP-9632P in Patients With Levodopa-Induced Dyskinesia in Parkinson's Disease | Phase 1 | Completed | 7 | Nippon Medical School Hospital | 2022-05-31 – 2022-12-02 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 1 件のうち 1 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-levodopa-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620123801 | マドパー配合錠 | 薬価削除（2026-03-31） |
| 622375801 | スタレボ配合錠Ｌ１００ | 有効 |
| 622375701 | スタレボ配合錠Ｌ５０ | 有効 |
| 622953701 | マドパー配合錠Ｌ５０ | 有効 |
| 620123803 | マドパー配合錠Ｌ１００ | 有効 |

上表はデータ上の 7 件のうち 5 件です。

<!-- licenses:end -->

これらはいずれも配合錠の承認であり、レボドパ単剤の承認状況を示すものではありません。

<!-- review:begin jp-lf-20261225-levodopa-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Levodopa のデータには医薬品コードが 7 件あり、うち有効が 6 件、薬価基準から削除済みが 1 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠Ｌ１００ | 2 |
| 規格・剤形 | 錠Ｌ５０ | 2 |
| 規格・剤形 | 錠 | 2 |
| 単剤／配合剤 | 配合剤 | 6 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 6 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-levodopa-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**（今回編集したデータで 100 件を確認、以下は主なもの）：
  - 中等度：エピネフリン、エフェドリン、ブプロピオン、メトロニダゾール、ピリドキシン、メトクロプラミド、抗コリン薬（アトロピン、ヒヨスチアミン、グリコピロニウム、ジシクロミン、メスコポラミン、クリジニウム、メペンゾラート）、鉄
  - 軽度：制酸薬（水酸化アルミニウム、炭酸カルシウム、マグネシウム塩類、マガルドラート）

上記以外の警告・禁忌については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- ラスムッセン亜急性脳炎に関する臨床試験・文献が一件もなく、エビデンスはモデル予測のみ（L5）です。
- レボドパのドパミン作動性の作用と、免疫介在性の脳炎という病態との間に、確立された機序的関連が見当たりません。

**進める場合に必要なもの：**
- 詳細な作用機序データ（MOA）の補充
- ラスムッセン脳炎に対する前臨床研究や症例報告の調査
- 添付文書（PMDA）に基づく警告・禁忌の確認と安全性評価
- 投与経路の適合性の確認

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Inbrija (levodopa) prescribing information, Merz Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=077c0f39-a3a2-4b2b-a184-09131889dcfb) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→パーキンソン病、パーキンソン症候群… | 訂正 | [添付文書（効能又は効果）：ドパストンカプセル250mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00056045、2023年11月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00056045)；[添付文書（効能又は効果）：ドパストン静注25mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00056046、2026年4月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00056046)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 6 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 1 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**配合剤（この成分を含む）**：カルコーパ配合錠L100、カルコーパ配合錠L250、スタレボ配合錠L100、スタレボ配合錠L50、ドパコール配合錠L100、ドパコール配合錠L250、ドパコール配合錠L50、ネオドパストン配合錠L100、ネオドパストン配合錠L250、マドパー配合錠、マドパー配合錠L100、マドパー配合錠L50、メネシット配合錠100、メネシット配合錠250、レボドパ・カルビドパL100錠
<!-- brand-names:end -->

