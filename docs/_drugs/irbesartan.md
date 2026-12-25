---
layout: default
title: Irbesartan
parent: モデル予測のみ
nav_order: 191
evidence_level: L5
indication_count: 3
monitor_inn: "irbesartan"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia"]
last_modified_at: 2026-12-01
description: "Irbesartan：予測新適応症は悪性高血圧性腎疾患 (malignant hypertensive renal disease)（エビデンスレベル L5）。薬価基準の品目：20 件以上"
---

# Irbesartan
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

## イルベサルタン：アンジオテンシンII受容体拮抗薬 → 悪性高血圧性腎疾患 (malignant hypertensive renal disease)
{: .text-alpha }

## 一言要約

イルベサルタンは、アンジオテンシンII受容体拮抗薬に分類される経口の血圧降下薬です。
TxGNN モデルは **悪性高血圧性腎疾患 (malignant hypertensive renal disease)** に有効である可能性を予測しています。ただし、この疾患を直接検討した臨床試験や文献は、今回まとめたデータにはなく、エビデンスはモデル予測のみです。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 高血圧症 |
| 予測新規適応症 | 悪性高血圧性腎疾患 (malignant hypertensive renal disease) |
| TxGNN 予測スコア | 0.9931 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 20 件以上） |
| 承認番号数 | 20 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-irbesartan-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（アバプロ錠50mg）の効能又は効果は「高血圧症」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：アバプロ錠50mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00061386、2026年4月 改訂（第7版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00061386)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-irbesartan-1 -->

## この予測が妥当である理由

米国 FDA が承認した Irbesartan の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「アンジオテンシンIIは、アンジオテンシン変換酵素（ACE、キニナーゼII）が触媒する反応によりアンジオテンシンIから生成される強力な血管収縮物質である。アンジオテンシンIIはレニン-アンジオテンシン系の主要な血管作動性ホルモンであり、高血圧の病態生理における重要な構成要素である。[…] イルベサルタンは、多くの組織（例えば血管平滑筋、副腎）に存在するAT 1アンジオテンシンII受容体に選択的に結合することにより、アンジオテンシンIIの血管収縮作用及びアルドステロン分泌作用を阻害する。」英語原文："Angiotensin II is a potent vasoconstrictor formed from angiotensin I in a reaction catalyzed by angiotensin-converting enzyme (ACE, kininase II). Angiotensin II is the primary vasoactive hormone of the renin-angiotensin system, and an important component in the pathophysiology of hypertension. […] Irbesartan blocks the vasoconstrictor and aldosterone-secreting effects of angiotensin II by selectively binding to the AT 1 angiotensin II receptor found in many tissues (e.g., vascular smooth muscle, adrenal gland)."（[DailyMed: Avapro (irbesartan) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7885b2a8-be4e-48ab-8113-4e6ab791eb98)、版 2026-08-24、参照日 2026-11-19）。イルベサルタンはアンジオテンシンII受容体拮抗薬のクラスに属し、AT1 受容体を遮断します。

AT1 受容体の遮断は、血圧を下げるだけでなく、アンジオテンシンIIが引き起こす糸球体や血管の障害を軽減すると考えられます。そのため、高血圧による腎障害に機序的に適用できる可能性があります。ただし、この関連は理論上の推定にとどまります。直接の臨床的・文献的な裏付けは提供されておらず、予測スコアのみが根拠です。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

<!-- review:begin jp-lt-20261225-irbesartan-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Irbesartan を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT05056727](https://clinicaltrials.gov/study/NCT05056727) | A Study to Evaluate the Effect of Sodium Zirconium Cyclosilicate on Chronic Kidney Disease (CKD) Progression in Participants With CKD and Hyperkalaemi… | Phase 3 | Terminated | 1112 | Research Site | 2021-09-30 – 2024-02-07 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 1 件のうち 1 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-irbesartan-1 -->

## 日本市販情報

日本では、イルベサルタンを有効成分とする単剤の製剤が複数承認されています。主な製品は次のとおりです（承認記録は一部のみの可能性があります）。

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622249501 | イルベタン錠２００ｍｇ | 有効 |
| 672242401 | アバプロ錠２００ｍｇ（選） | 有効 |
| 670006794 | アバプロ錠１００ｍｇ（選） | 有効 |
| 622586801 | イルベサルタン錠５０ｍｇ「ＤＳＰＢ」 | 有効 |
| 622579801 | イルベサルタン錠２００ｍｇ「トーワ」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-irbesartan-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Irbesartan のデータには医薬品コードが 20 件あり、うち有効が 20 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠２００ｍｇ | 1 |
| 規格・剤形 | 錠５０ｍｇ「ＤＳＰＢ」 | 1 |
| 規格・剤形 | 錠２００ｍｇ（選） | 1 |
| 規格・剤形 | 錠５０ｍｇ「ニプロ」 | 1 |
| 規格・剤形 | 錠２００ｍｇ「トーワ」 | 1 |
| 規格・剤形 | 錠５０ｍｇ「オーハラ」 | 1 |
| 規格・剤形 | 錠１００ｍｇ（選） | 1 |
| 規格・剤形 | 錠１００ｍｇ「ケミファ」 | 1 |
| 規格・剤形 | ほか 12 種類 | 12 |
| 単剤／配合剤 | 単剤 | 20 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 20 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-irbesartan-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：相互作用データベースでは、100 件の相互作用が登録されています。そのうち重要度が高い（Major）ものは次の 2 件です。
  - クエン酸カリウム
  - 炭酸水素カリウム

  カリウム製剤との併用では、高カリウム血症に注意が必要です。そのほかの多くは中等度（Moderate）で、副腎皮質ステロイド（ヒドロコルチゾン、デキサメタゾンなど）、SGLT2 阻害薬（カナグリフロジン、ダパグリフロジン、エンパグリフロジン）、インスリン製剤、アセチルサリチル酸、モルヒネなどが含まれます。

警告・禁忌の詳細は、添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測スコアは高い（0.9931）ものの、悪性高血圧性腎疾患を直接検討した臨床試験や文献がなく、エビデンスレベルは L5 です。また、添付文書の警告・禁忌が未取得で、安全性の確認も終わっていません。

**進める場合に必要なもの：**
- 悪性高血圧性腎疾患に関する臨床試験・文献の探索と評価
- 添付文書（PMDA）の警告・禁忌の取得と安全性スクリーニング
- 詳細な作用機序データの補充
- 既存の高血圧管理との位置づけ、および対象患者（腎機能、カリウム値など）の整理

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Avapro (irbesartan) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7885b2a8-be4e-48ab-8113-4e6ab791eb98) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→高血圧症… | 訂正 | [添付文書（効能又は効果）：アバプロ錠50mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00061386、2026年4月 改訂（第7版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00061386)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 20 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 1 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：アバプロ、イルベタン

**販売名（規格別）**：アバプロ錠100mg、アバプロ錠200mg、アバプロ錠50mg、イルベサルタン100mg錠、イルベサルタン200mg錠、イルベサルタン50mg錠、イルベサルタンOD錠100mg、イルベサルタンOD錠200mg、イルベサルタンOD錠50mg、イルベサルタン錠100mg、イルベサルタン錠200mg、イルベサルタン錠50mg、イルベタン錠100mg、イルベタン錠200mg、イルベタン錠50mg

**配合剤（この成分を含む）**：アイミクス配合錠HD、アイミクス配合錠LD、イルアミクス配合錠HD、イルアミクス配合錠LD、イルベサルタン・アムロジピンベシル酸塩HD錠、イルベサルタン・アムロジピンベシル酸塩LD錠
<!-- brand-names:end -->

