---
layout: default
title: Fluvastatin
parent: モデル予測のみ
nav_order: 160
evidence_level: L5
indication_count: 6
monitor_inn: "Fluvastatin"
predicted_indications: ["HIV infectious disease", "cholesterol-ester transfer protein deficiency", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "fibroma of prostate"]
last_modified_at: 2026-12-01
description: "Fluvastatin：予測新適応症はHIV感染症 (HIV infectious disease)（エビデンスレベル L5）。薬価基準の品目：18 件（現在収載 12 件）"
---

# Fluvastatin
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

## フルバスタチン：HMG-CoA還元酵素阻害薬 → HIV感染症 (HIV infectious disease)
{: .text-alpha }

## 一言要約

フルバスタチンは HMG-CoA 還元酵素阻害薬（スタチン）で、脂質異常症の治療に使われている薬です。
TxGNN モデルは **HIV感染症 (HIV infectious disease)** に有効である可能性を予測しています。
ただし、この疾患そのものを直接の対象とした臨床試験の登録はなく、文献 13 編もほとんどが抗レトロウイルス療法に伴う脂質異常の管理に関するものです。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 高コレステロール血症／家族性高コレステロール血症 |
| 予測新規適応症 | HIV感染症 (HIV infectious disease) |
| TxGNN 予測スコア | 0.9988 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 12 件／全 18 件） |
| 承認番号数 | 18 件（有効 12 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-fluvastatin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（ローコール錠10mg）の効能又は効果は「高コレステロール血症／家族性高コレステロール血症」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ローコール錠10mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00049373、2024年7月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00049373)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-fluvastatin-1 -->

## この予測が妥当である理由

米国 FDA が承認した Fluvastatin の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「フルバスタチンは、コレステロールの前駆体であるメバロン酸への3-ヒドロキシ-3-メチルグルタリル補酵素A（HMG-CoA）の変換を触媒する律速酵素であるHMG-CoA還元酵素の競合阻害薬である。」英語原文："Fluvastatin is a competitive inhibitor of HMG-CoA reductase, the rate limiting enzyme that converts 3-hydroxy-3-methylglutaryl-coenzyme A (HMG-CoA) to mevalonate, a precursor of cholesterol."（[DailyMed: Fluvastatin Sodium Er (fluvastatin sodium) prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5ab4296c-87c2-4c64-b218-d620eef51310)、版 2024-01-31、参照日 2026-11-19）。フルバスタチンは HMG-CoA 還元酵素を阻害して LDL コレステロールを下げるスタチンです。スタチンには抗炎症作用や免疫調節作用があるとされ、慢性 HIV 感染で見られる炎症や免疫活性化に影響する可能性が考えられます。

また、フルバスタチンは CYP3A4 の基質ではないため、プロテアーゼ阻害薬との相互作用が比較的少ないとされています。このため HIV 患者での使用が研究されてきました。

ただし、集まった文献の大半は、抗レトロウイルス療法に伴う脂質異常症の管理や薬物相互作用を扱っています。HIV 感染そのものの治療効果を示したものではありません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

HIV 感染症そのものを対象に有効性を評価した研究は確認できませんでした。下表は、HIV 患者でのフルバスタチン使用に関する主な文献です。

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [20118492](https://pubmed.ncbi.nlm.nih.gov/20118492/) | 2010 | RCT | J Antimicrob Chemother | HIV/HCV 重複感染患者で、ペグインターフェロン＋リバビリンへのフルバスタチン上乗せ効果を評価した非盲検無作為化試験 |
| [19838098](https://pubmed.ncbi.nlm.nih.gov/19838098/) | 2010 | RCT | AIDS | プロテアーゼ阻害薬使用中の脂質異常 HIV 患者で、ロスバスタチンとプラバスタチンを比較 |
| [23703578](https://pubmed.ncbi.nlm.nih.gov/23703578/) | 2013 | Review | Clin Pharmacokinet | スタチンと抗ウイルスプロテアーゼ阻害薬の薬物相互作用を整理 |
| [12660532](https://pubmed.ncbi.nlm.nih.gov/12660532/) | 2003 | Review | AIDS | HAART 中の HIV 患者の高脂血症に対するスタチンとフィブラートの役割 |
| [33238713](https://pubmed.ncbi.nlm.nih.gov/33238713/) | 2021 | Cohort | AIDS Res Hum Retroviruses | 有効な抗レトロウイルス療法中の HIV 患者で、スタチン使用と炎症・免疫活性化マーカーの関連を検討 |
| [15293079](https://pubmed.ncbi.nlm.nih.gov/15293079/) | 2004 | Cohort | Infection | HIV 患者でフルバスタチンとプラバスタチンの脂質低下効果とインジナビルとの相互作用を比較 |
| [12351967](https://pubmed.ncbi.nlm.nih.gov/12351967/) | 2002 | Cohort | AIDS | プロテアーゼ阻害薬使用中の高脂血症 HIV 患者におけるフルバスタチンの有効性と安全性 |
| [16868453](https://pubmed.ncbi.nlm.nih.gov/16868453/) | 2006 | Cohort | AIDS | エゼチミブとフルバスタチン 80 mg/日の LDL コレステロール低下効果を比較（同程度） |
| [19215577](https://pubmed.ncbi.nlm.nih.gov/19215577/) | 2009 | Cohort | J Viral Hepat | HIV/HCV 重複感染患者で、フルバスタチンが HCV 複製に与える影響を探る予備的研究 |
| [19188342](https://pubmed.ncbi.nlm.nih.gov/19188342/) | 2009 | Animal | Nephrol Dial Transplant | HIV 関連腎症のマウスモデルで、フルバスタチンが足細胞障害を抑制 |

<!-- review:begin jp-lt-20261225-fluvastatin-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Fluvastatin を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT00549926](https://clinicaltrials.gov/study/NCT00549926) | Yokohama Assessment of Fluvastatin, Pravastatin, Pitavastatin and Atorvastatin in Acute Coronary Syndrome (Yokohama-ACS) | Phase 4 | Completed | 200 | Yokohama City University Medical Center | 2007-10 – 2010-02 |
| [NCT00407680](https://clinicaltrials.gov/study/NCT00407680) | Intensive Medical Treatment for Nephropathy Caused by Type 2 Diabetes With Hypertension | Phase 4 | Unknown | 80 | Kitasato University | 2006-10 – 2009-03 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 2 件のうち 2 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-fluvastatin-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 621964501 | フルバスタチン錠３０ｍｇ「サワイ」 | 有効 |
| 622015301 | フルバスタチン錠３０ｍｇ「ＪＧ」 | 薬価削除（2026-03-31） |
| 610470012 | ローコール錠１０ｍｇ | 有効 |
| 610470014 | ローコール錠３０ｍｇ | 有効 |
| 621935003 | フルバスタチン錠３０ｍｇ「ＮＩＧ」 | 有効 |

上表はデータ上の 18 件のうち 5 件です。

<!-- licenses:end -->

承認は経口の錠剤のみで、有効なものと薬価基準から削除済みのものがあります（件数はクイック概要を参照）。

<!-- review:begin jp-lic-20261117-fluvastatin-1 -->

> **確認による訂正（2026-11-17）**：元の記載は「18 件すべてが有効で、すべて経口の錠剤です。」でした。訂正：医薬品マスター（薬価基準収載品目）の 2026-11-12 全件ファイルでは、次の承認が経過措置期間満了などにより薬価基準から削除されています（622015301（廃止年月日 2026-03-31）、622015201（廃止年月日 2026-03-31）、622015101（廃止年月日 2026-03-31）、622892700（廃止年月日 2026-03-31）、622892600（廃止年月日 2026-03-31）、622892800（廃止年月日 2026-03-31））。薬価基準からの削除は承認の取消しを意味するものではなく、承認状況はこのデータでは確認できません。出典：[医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx)。

<!-- review:end jp-lic-20261117-fluvastatin-1 -->

<!-- review:begin jp-lf-20261225-fluvastatin-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Fluvastatin のデータには医薬品コードが 18 件あり、うち有効が 12 件、薬価基準から削除済みが 6 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠３０ｍｇ「サワイ」 | 1 |
| 規格・剤形 | 錠１０ｍｇ | 1 |
| 規格・剤形 | 錠３０ｍｇ | 1 |
| 規格・剤形 | 錠１０ｍｇ「サワイ」 | 1 |
| 規格・剤形 | 錠１０ｍｇ（選） | 1 |
| 規格・剤形 | 錠３０ｍｇ（選） | 1 |
| 規格・剤形 | 錠２０ｍｇ | 1 |
| 規格・剤形 | 錠３０ｍｇ「ＮＩＧ」 | 1 |
| 規格・剤形 | ほか 4 種類 | 4 |
| 単剤／配合剤 | 単剤 | 12 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 12 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-fluvastatin-1 -->

## 安全性に関する考慮事項

- **主要な禁忌疾患（参考）**：肝疾患、胆嚢疾患、ミオパチー、筋疾患、骨格筋疾患、家族性周期性四肢麻痺、低血圧性疾患、物質乱用・依存、横紋筋融解症、結節性筋膜炎、外傷が挙げられています。これは添付文書の記載ではなく、予測モデルが用いた禁忌関連のデータです。
- **薬物相互作用**：100 件の相互作用が確認されています。中等度のものには、アプレピタント、メトロニダゾール、オキサンドロロン、ナルトレキソン、ナテグリニド、ニチシノン、ロスバスタチン、シンバスタチン、チニダゾール、グリブリド、ペクチンがあります。レベル不明のものには、カルシトリオール、ドキシサイクリン、シメチジンなどがあります。
- HIV 患者ではプロテアーゼ阻害薬の併用が多いため、スタチンとの相互作用の確認が重要です。フルバスタチンは CYP3A4 の基質ではなく、相互作用は比較的少ないとされています。
- 添付文書の警告・禁忌の内容は今回のデータで確認できていないため、添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
HIV 感染症そのものを直接の対象とした臨床試験や文献が確認できず、エビデンスレベルは L5 です。集まった文献の多くは抗レトロウイルス療法に伴う脂質異常症の管理や薬物相互作用に関するもので、HIV 感染症への治療効果を支持するものではありません。

**進める場合に必要なもの：**
- HIV 感染そのものへの効果（ウイルス量、免疫活性化、炎症マーカーなど）を評価する臨床試験または前臨床研究
- 詳細な作用機序データ（MOA）の整理
- 添付文書の警告・禁忌の確認と、抗レトロウイルス薬との相互作用の評価

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-17 | 訂正：承認の件数・状態を医薬品マスターの最新収載状況に合わせました | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Fluvastatin Sodium Er (fluvastatin sodium) prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5ab4296c-87c2-4c64-b218-d620eef51310) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→高コレステロール血症／家族性高コレステロール血症… | 訂正 | [添付文書（効能又は効果）：ローコール錠10mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00049373、2024年7月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00049373)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 12 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 2 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ローコール

**販売名（規格別）**：フルバスタチンナトリウム10mg錠、フルバスタチンナトリウム20mg錠、フルバスタチンナトリウム30mg錠、フルバスタチン錠10mg、フルバスタチン錠20mg、フルバスタチン錠30mg、ローコール錠10mg、ローコール錠20mg、ローコール錠30mg
<!-- brand-names:end -->

