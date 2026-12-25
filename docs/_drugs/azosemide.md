---
layout: default
title: Azosemide
parent: モデル予測のみ
nav_order: 37
evidence_level: L5
indication_count: 6
monitor_inn: "azosemide"
predicted_indications: ["idiopathic copper-associated cirrhosis", "hepatopulmonary syndrome", "hepatoportal sclerosis", "early-onset familial noncirrhotic portal hypertension", "primitive portal vein thrombosis", "hepatic porphyria"]
last_modified_at: 2026-12-01
description: "Azosemide：予測新適応症は特発性銅関連肝硬変 (idiopathic copper-associated cirrhosis)（エビデンスレベル L5）。既存適応症：心性浮腫（うっ血性心不全）、腎性浮腫、肝性浮腫"
---

# Azosemide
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

## アゾセミド：利尿薬（Na-K-Cl共輸送体阻害薬）から特発性銅関連肝硬変へ
{: .text-alpha }

## 一言要約

アゾセミドはループ利尿薬で、Na-K-Cl共輸送体 (NKCC) を阻害する薬として使用されてきました。
TxGNN モデルは**特発性銅関連肝硬変 (idiopathic copper-associated cirrhosis)** に有効である可能性を予測していますが、
現時点で関連する臨床試験・文献は**ありません**。モデル予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 心性浮腫（うっ血性心不全）、腎性浮腫、肝性浮腫 |
| 予測新規適応症 | 特発性銅関連肝硬変 (idiopathic copper-associated cirrhosis) |
| TxGNN 予測スコア | 0.9941 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 9 件／全 10 件） |
| 承認番号数 | 10 件（有効 9 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201o-azosemide-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／利尿薬、Na-K-Cl共輸送体阻害薬」でした。訂正：添付文書（ダイアート錠60mg）の効能・効果は「心性浮腫（うっ血性心不全）、腎性浮腫、肝性浮腫」です。「利尿薬、Na-K-Cl共輸送体阻害薬」は効能・効果ではなく薬効分類の名称（KEGG の薬効分類）です（2026-12-01 確認）。出典：[添付文書（効能または効果）：ダイアート錠60mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00048008）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00048008)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-azosemide-1 -->

## この予測が妥当である理由

現在、詳細な作用機序データはありません。既知の情報によると、アゾセミドはループ利尿薬で、Na-K-Cl共輸送体を阻害して利尿作用を示します。

肝疾患では腹水や浮腫の管理に利尿薬が使われることがあり、体液貯留の症状緩和という点では関連が考えられます。ただし、銅関連肝硬変の原因である銅代謝・蓄積の異常に対して、NKCC 阻害が直接作用する機序は確認されていません。

したがって、この予測は機序的な裏付けが乏しく、現時点ではモデルによる関連付けにとどまります。

### 同スコアのその他の予測候補

TxGNN は以下の疾患も、ほぼ同等の高スコアで予測しています。いずれも臨床試験・文献はなく、エビデンスレベルは L5 です。

| 順位 | 疾患名 | スコア | 機序面での所見 |
|------|--------|--------|----------------|
| 2 | 肝肺症候群 | 0.9941 | 体液過剰の管理には寄与しうるが、肺内血管拡張という本態には作用しない |
| 3 | 肝門脈硬化症 | 0.9941 | 腹水の対症的緩和にとどまる |
| 4 | 早期発症家族性非肝硬変性門脈圧亢進症 | 0.9941 | 対症的な体液管理のみで、原因との関連は不明 |
| 5 | 原発性門脈血栓症 | 0.9941 | 凝固・血管の障害であり、NKCC 阻害との妥当な機序なし |
| 6 | 肝性ポルフィリン症 | 0.9921 | ヘム合成酵素の欠損が原因で無関係。スルホンアミド系利尿薬はポルフィリン症誘発の安全性懸念もあり注意が必要 |

<!-- review:begin jp-lt-20261225-azosemide-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Azosemide を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT00355667](https://clinicaltrials.gov/study/NCT00355667) | Comparison of Long- and Short-acting Diuretics in Congestive Heart Failure | Phase 4 | Completed | 320 | The Hospital of Hyogo College of Medicine | 2006-06 – 2010-08 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 1 件のうち 1 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-azosemide-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622161502 | アゾセミド錠３０ｍｇ「ＪＧ」 | 有効 |
| 610454048 | ダイアート錠６０ｍｇ | 有効 |
| 622879801 | アゾセミド錠６０ｍｇ「ＤＳＥＰ」 | 有効 |
| 612130353 | ダイアート錠３０ｍｇ | 有効 |
| 622879701 | アゾセミド錠３０ｍｇ「ＤＳＥＰ」 | 有効 |

上表はデータ上の 10 件のうち 5 件です。

<!-- licenses:end -->

日本では有効な承認と薬価基準から削除済みの承認があり（件数はクイック概要を参照）、販売されています。

<!-- review:begin jp-lic-20261117-azosemide-1 -->

> **確認による訂正（2026-11-17）**：元の記載は「主要な 5 件を記載しました。日本では 10 件の承認のうち 10 件が有効で、販売されています。」でした。訂正：医薬品マスター（薬価基準収載品目）の 2026-11-12 全件ファイルでは、次の承認が経過措置期間満了などにより薬価基準から削除されています（672130353（廃止年月日 2026-03-31））。薬価基準からの削除は承認の取消しを意味するものではなく、承認状況はこのデータでは確認できません。出典：[医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx)。

<!-- review:end jp-lic-20261117-azosemide-1 -->

<!-- review:begin jp-lf-20261225-azosemide-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Azosemide のデータには医薬品コードが 10 件あり、うち有効が 9 件、薬価基準から削除済みが 1 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠 | 2 |
| 規格・剤形 | 錠３０ｍｇ「ＪＧ」 | 1 |
| 規格・剤形 | 錠６０ｍｇ | 1 |
| 規格・剤形 | 錠６０ｍｇ「ＤＳＥＰ」 | 1 |
| 規格・剤形 | 錠６０ｍｇ（選） | 1 |
| 規格・剤形 | 錠３０ｍｇ | 1 |
| 規格・剤形 | 錠３０ｍｇ「ＤＳＥＰ」 | 1 |
| 規格・剤形 | 錠６０ｍｇ「ＪＧ」 | 1 |
| 単剤／配合剤 | 単剤 | 9 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 9 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-azosemide-1 -->

## 安全性に関する考慮事項

安全性情報については添付文書を参照してください。

なお、肝性ポルフィリン症が候補に挙がっている点については、ポルフィリン症患者でのスルホンアミド系利尿薬の使用に注意が必要となる可能性があります。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測を支持する臨床試験・文献が一切なく、機序的な関連も確認できません。なお、日本では有効な承認と薬価基準から削除済みの承認があり（件数はクイック概要を参照）、販売されています。

<!-- review:begin jp-lic-20261117-azosemide-2 -->

> **確認による訂正（2026-11-17）**：元の記載は「なお、日本では 10 件の承認のうち 10 件が有効で、販売されています。」でした。訂正：医薬品マスター（薬価基準収載品目）の 2026-11-12 全件ファイルでは、次の承認が経過措置期間満了などにより薬価基準から削除されています（672130353（廃止年月日 2026-03-31））。薬価基準からの削除は承認の取消しを意味するものではなく、承認状況はこのデータでは確認できません。出典：[医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx)。

<!-- review:end jp-lic-20261117-azosemide-2 -->

**進める場合に必要なもの：**
- 添付文書（警告・禁忌）の取得と安全性スクリーニング
- 詳細な作用機序データ（MOA）の補充
- 銅関連肝硬変に対する前臨床・機序研究の探索
- 日本での供給状況の確認
- 投与経路の適合性評価

<!-- review:begin jp-lic-20261201j-azosemide-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本での供給・再承認の可能性の確認」でした。訂正：医薬品マスター（薬価基準収載品目）の 2026-11-12 全件ファイルでは現在も有効な収載品目があるため、「再承認」を前提とした部分を除きました（2026-12-01 確認）。確認事項そのものは残しています。件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201j-azosemide-1 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-17 | 訂正：承認の件数・状態を医薬品マスターの最新収載状況に合わせました | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx) |
| 2026-11-17 | 訂正：承認の件数・状態を医薬品マスターの最新収載状況に合わせました | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx) |
| 2026-12-01 | 「- 日本での供給・再承認の可能性の確認」→- 日本での供給状況の確認 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：利尿薬、Na-K-Cl共輸送体阻害薬→心性浮腫（うっ血性心不全）、腎性浮腫、肝性浮腫 | 訂正 | [添付文書（効能または効果）：ダイアート錠60mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00048008）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00048008)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：利尿薬、Na-K-Cl共輸送体阻害薬→心性浮腫（うっ血性心不全）、腎性浮腫、肝性浮腫 | 訂正 | [添付文書（効能または効果）：ダイアート錠60mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00048008）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00048008)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 9 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 1 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ダイアート

**販売名（規格別）**：アゾセミド30mg錠、アゾセミド60mg錠、アゾセミド錠30mg、アゾセミド錠60mg、ダイアート錠30mg、ダイアート錠60mg
<!-- brand-names:end -->

