---
layout: default
title: Metoprolol
parent: モデル予測のみ
nav_order: 235
evidence_level: L5
indication_count: 6
monitor_inn: "Metoprolol"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "Braddock syndrome", "chronic pulmonary heart disease", "trichotillomania"]
last_modified_at: 2026-12-01
description: "Metoprolol：予測新適応症は悪性高血圧性腎疾患 (malignant hypertensive renal disease)（エビデンスレベル L5）。薬価基準の品目：16 件（現在収載 13 件）"
---

# Metoprolol
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **6** 件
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

## メトプロロール：β1遮断薬 → 悪性高血圧性腎疾患 (malignant hypertensive renal disease)
{: .text-alpha }

## 一言要約

メトプロロールはβ1選択的遮断薬で、日本では複数の製品が市販されています。
TxGNN モデルは**悪性高血圧性腎疾患 (malignant hypertensive renal disease)** に有効である可能性を予測していますが、現在、この疾患を直接検討した臨床試験と文献はありません。エビデンスはモデル予測のみです。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 狭心症／頻脈性不整脈／本態性高血圧症（軽症〜中等症） |
| 予測新規適応症 | 悪性高血圧性腎疾患 (malignant hypertensive renal disease) |
| TxGNN 予測スコア | 0.9991 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 13 件／全 16 件） |
| 承認番号数 | 16 件（有効 13 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-metoprolol-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（ロプレソール錠20mg）の効能又は効果は「狭心症／頻脈性不整脈／本態性高血圧症（軽症〜中等症）」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ロプレソール錠20mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00003843、2026年1月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00003843)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-metoprolol-1 -->

## この予測が妥当である理由

米国 FDA が承認した Metoprolol の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「メトプロロールはβ 1選択性（心臓選択性）のアドレナリン受容体遮断薬である。ただし、この選択的作用は絶対的なものではなく、高い血漿中濃度では、メトプロロールは主に気管支及び血管の筋組織に存在するβ 2アドレナリン受容体も阻害する。」英語原文："Metoprolol is a beta 1 -selective (cardioselective) adrenergic receptor blocking agent. This preferential effect is not absolute, however, and at higher plasma concentrations, metoprolol also inhibits beta 2 -adrenoreceptors, chiefly located in the bronchial and vascular musculature."（[DailyMed: Toprol Xl (metoprolol succinate) prescribing information, Melinta Therapeutics, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=496ddfaa-7c9c-4888-b747-a210249b367a)、版 2026-03-03、参照日 2026-11-19）。既知の情報によると、メトプロロールはβ1選択的遮断薬で、心拍数と交感神経活動を抑えて血圧を下げ、レニン分泌も抑制します。

腎障害を伴う重症高血圧では血圧とレニン-アンジオテンシン系の制御が重要であり、機序的には適用可能である可能性があります。ただし、これは機序からの推測にとどまり、この疾患での有効性を示す研究は提示されていません。また、悪性高血圧では静注薬を含む迅速な降圧が必要になることが多く、経口β遮断薬の位置づけは不明です。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

<!-- review:begin jp-lt-20261225-metoprolol-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Metoprolol を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT00198614](https://clinicaltrials.gov/study/NCT00198614) | Carvedilol Versus Metoprolol for the Prevention of Atrial Fibrillation After Off-Pump Coronary Bypass Surgery | N/A | Completed | 650 | National Cardiovascular Center | 2005-01 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 1 件のうち 1 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-metoprolol-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 612140128 | セロケン錠２０ｍｇ | 有効 |
| 612140328 | ロプレソール錠４０ｍｇ | 有効 |
| 612140327 | ロプレソール錠２０ｍｇ | 有効 |
| 621366706 | メトプロロール酒石酸塩錠４０ｍｇ「トーワ」 | 有効 |
| 621965402 | メトプロロール酒石酸塩錠２０ｍｇ「サワイ」 | 有効 |

上表はデータ上の 16 件のうち 5 件です。

<!-- licenses:end -->

上表以外にも承認があり、有効なものと薬価基準から削除済みのものがあります（件数はクイック概要を参照）。

<!-- review:begin jp-lic-20261117-metoprolol-1 -->

> **確認による訂正（2026-11-17）**：元の記載は「リストの他にも有効な承認があり、合計 14 件がすべて有効です（上記は主要な 5 件）。」でした。訂正：医薬品マスター（薬価基準収載品目）の 2026-11-12 全件ファイルでは、次の承認が経過措置期間満了などにより薬価基準から削除されています（672140328（廃止年月日 2026-03-31）、672140128（廃止年月日 2026-03-31）、672140327（廃止年月日 2026-03-31））。薬価基準からの削除は承認の取消しを意味するものではなく、承認状況はこのデータでは確認できません。出典：[医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx)。

<!-- review:end jp-lic-20261117-metoprolol-1 -->

<!-- review:begin jp-lf-20261225-metoprolol-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Metoprolol のデータには医薬品コードが 16 件あり、うち有効が 13 件、薬価基準から削除済みが 3 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠２０ｍｇ | 2 |
| 規格・剤形 | 錠 | 2 |
| 規格・剤形 | 錠１２０ｍｇ | 2 |
| 規格・剤形 | 錠４０ｍｇ「トーワ」 | 1 |
| 規格・剤形 | 錠４０ｍｇ | 1 |
| 規格・剤形 | 錠２０ｍｇ「サワイ」 | 1 |
| 規格・剤形 | 錠２０ｍｇ「ＮＩＧ」 | 1 |
| 規格・剤形 | 錠２０ｍｇ「トーワ」 | 1 |
| 規格・剤形 | ほか 2 種類 | 2 |
| 単剤／配合剤 | 単剤 | 13 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 13 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-metoprolol-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：主に中等度の相互作用が報告されています。例としてエピネフリン、ヒドロコルチゾン、ブプロピオン、モルヒネ、アトロピン、デキサメタゾン、シメチジン、カナグリフロジン、ダパグリフロジン、クロルプロパミドがあります。アセチルサリチル酸と酸化マグネシウムは軽微です。

添付文書の警告・禁忌の情報は、今回まとめたデータには含まれていません。詳細は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 悪性高血圧性腎疾患を直接検討した臨床試験・文献がなく、根拠は TxGNN のモデル予測のみ（L5）のためです。

**進める場合に必要なもの：**
- 添付文書（PMDA）の警告・禁忌情報の取得
- 詳細な作用機序データ（MOA）の補充
- 悪性高血圧性腎疾患におけるβ遮断薬の有効性を検討した臨床・非臨床研究の調査
- 他の降圧薬と比較した位置づけの整理

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-17 | 訂正：承認の件数・状態を医薬品マスターの最新収載状況に合わせました | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Toprol Xl (metoprolol succinate) prescribing information, Melinta Therapeutics, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=496ddfaa-7c9c-4888-b747-a210249b367a) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→狭心症／頻脈性不整脈／本態性高血圧症（軽症〜中等症）… | 訂正 | [添付文書（効能又は効果）：ロプレソール錠20mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00003843、2026年1月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00003843)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 13 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 1 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：セロケン、ロプレソール

**販売名（規格別）**：セロケン錠20mg、メトプロロール酒石酸塩20mg錠、メトプロロール酒石酸塩40mg錠、メトプロロール酒石酸塩錠20mg、メトプロロール酒石酸塩錠40mg、ロプレソール錠20mg、ロプレソール錠40mg
<!-- brand-names:end -->

