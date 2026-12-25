---
layout: default
title: Pravastatin
parent: 中エビデンスレベル
nav_order: 252
evidence_level: L4
indication_count: 6
last_modified_at: 2026-12-01
monitor_inn: "Pravastatin"
predicted_indications: ["HIV infectious disease", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "hypoalphalipoproteinemia", "cholesterol-ester transfer protein deficiency"]
description: "Pravastatin：予測新適応症はHIV感染症 (HIV infectious disease)（エビデンスレベル L4）。薬価基準の品目：20 件以上"
---

# Pravastatin
{: .fs-9 }

エビデンスレベル: **L4** | 予測適応症: **6** 件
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

## Pravastatin: HIV感染症 (HIV infectious disease)
{: .text-alpha }

## 一言要約

プラバスタチンは HMG-CoA 還元酵素を阻害する脂質低下薬です。
TxGNN モデルは **HIV感染症 (HIV infectious disease)** に有効である可能性を予測しています。
本レポート用に集めたデータには **12 件の臨床試験**と **20 編の文献**がありますが、そのほとんどは HIV 患者の脂質異常症を扱った研究です。HIV 感染そのものの転帰を直接評価した研究はなく、エビデンスレベルは **L4** です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 高脂血症／家族性高コレステロール血症 |
| 予測新規適応症 | HIV感染症 (HIV infectious disease) |
| TxGNN 予測スコア | 0.9974 |
| エビデンスレベル | L4 |
| 日本市販状況 | 販売中（有効な承認 18 件以上） |
| 承認番号数 | 20 件以上 |
| 推奨決定 | Proceed with Guardrails |

<!-- review:begin jp-lic-20261201n-pravastatin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（メバロチン細粒0.5％）の効能又は効果は「高脂血症／家族性高コレステロール血症」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：メバロチン細粒0.5％ 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00047960、2023年7月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00047960)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-pravastatin-1 -->

## この予測が妥当である理由

米国 FDA が承認した Pravastatin の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「プラバスタチンは、コレステロールの前駆体であるメバロン酸へのHMG-CoAの変換を触媒する律速酵素であるHMG-CoA還元酵素の可逆的阻害剤である。」英語原文："Pravastatin is a reversible inhibitor of HMG-CoA reductase, the rate-limiting enzyme that converts HMG-CoA to mevalonate, a precursor of cholesterol."（[DailyMed: pravastatin sodium prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=be592e98-8a17-4c18-99b8-0f3a67000e2d)、版 2026-10-23、参照日 2026-11-19）。既知の情報では、プラバスタチンは HMG-CoA 還元酵素阻害薬（スタチン）に属する脂質低下薬です。

抗ウイルス作用が直接の根拠になるとは考えにくく、関連は代謝面・心血管面にあると見られます。HIV 患者では、プロテアーゼ阻害薬などの抗レトロウイルス療法に伴う脂質異常症がよく見られます。慢性的な免疫活性化や血管内皮機能障害により、心血管リスクも高まります。プラバスタチンは LDL コレステロールを下げ、炎症や内皮機能障害を和らげる可能性があります。

プラバスタチンは CYP3A4 による代謝が少なく、抗レトロウイルス薬との相互作用が比較的起こりにくい点も利点です。したがって、この予測が示す価値は「HIV 感染そのものの治療」というより、「HIV 患者の脂質異常症と心血管リスクの管理」にあると考えられます。

## 臨床試験エビデンス

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT00006412](https://clinicaltrials.gov/study/NCT00006412) | Phase 3 | 完了 | 630 | 脂質異常を伴う HIV 感染者でフェノフィブラートとプラバスタチンの有効性・安全性を比較 |
| [NCT00227500](https://clinicaltrials.gov/study/NCT00227500) | Phase 4 | 完了 | 40 | プロテアーゼ阻害薬使用中の高コレステロール HIV 患者でプラバスタチンとプラセボを比較する二重盲検試験 |
| [NCT00221754](https://clinicaltrials.gov/study/NCT00221754) | Phase 2 | 完了 | 21 | 高活性抗レトロウイルス療法中の高コレステロール HIV 患者におけるプラバスタチンの二重盲検試験 |
| [NCT00117494](https://clinicaltrials.gov/study/NCT00117494) | Phase 4 | 完了 | 86 | 抗レトロウイルス療法中の脂質異常症 HIV 患者でロスバスタチンとプラバスタチンを比較 |
| [NCT00843661](https://clinicaltrials.gov/study/NCT00843661) | Phase 4 | 不明 | 60 | プロテアーゼ阻害薬使用中の HIV 患者でエゼチミブ＋フェノフィブラートとプラバスタチン単剤を比較 |
| [NCT02841774](https://clinicaltrials.gov/study/NCT02841774) | Phase 2 | 完了 | 10 | 冠動脈疾患を有する HIV 感染者でプラバスタチン 40 mg と高用量ロスバスタチンを比較 |
| [NCT00630734](https://clinicaltrials.gov/study/NCT00630734) | Phase 4 | 完了 | 32 | ダルナビル/リトナビルとプラバスタチンの薬物動態相互作用と SLCO1B1 多型の影響 |
| [NCT00665717](https://clinicaltrials.gov/study/NCT00665717) | Phase 1 | 完了 | 24 | 健康成人でラルテグラビルがプラバスタチンの薬物動態に与える影響 |
| [NCT00000941](https://clinicaltrials.gov/study/NCT00000941) | Phase 1 | 完了 | 56 | プロテアーゼ阻害薬と脂質低下薬（プラバスタチンを含む）の薬物動態相互作用 |
| [NCT00039663](https://clinicaltrials.gov/study/NCT00039663) | Phase 1 | 完了 | 75 | HIV 患者における血管内皮機能障害の危険因子を調べる研究 |

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [16603852](https://pubmed.ncbi.nlm.nih.gov/16603852/) | 2006 | RCT | AIDS | プロテアーゼ阻害薬使用中の高コレステロール HIV 感染男性で、プラバスタチンが体組成と心血管リスクマーカーに与える影響をプラセボ対照で評価 |
| [25907504](https://pubmed.ncbi.nlm.nih.gov/25907504/) | 2015 | メタアナリシス | Am J Cardiol | HIV 感染者におけるスタチン療法の有用性を系統的にレビュー |
| [18991624](https://pubmed.ncbi.nlm.nih.gov/18991624/) | 2008 | 無作為化試験 | Curr HIV Res | プロテアーゼ阻害薬使用中の HIV 患者の高コレステロール血症で、ロスバスタチン・プラバスタチン・アトルバスタチンを比較 |
| [28252528](https://pubmed.ncbi.nlm.nih.gov/28252528/) | 2017 | 臨床研究 | AIDS | ピタバスタチンとプラバスタチンが、HIV における免疫活性化と動脈炎症のマーカーに与える影響を比較 |
| [26148680](https://pubmed.ncbi.nlm.nih.gov/26148680/) | 2015 | 無作為化クロスオーバー試験 | BMC Res Notes | HIV 感染者の脂質プロファイルに対する、プラバスタチン 40 mg・植物ステロール・併用の効果 |
| [30174281](https://pubmed.ncbi.nlm.nih.gov/30174281/) | 2018 | コホート（RCT の二次解析） | EBioMedicine | プロテオミクスで、HIV におけるスタチンの心血管経路への作用を評価 |
| [22770622](https://pubmed.ncbi.nlm.nih.gov/22770622/) | 2012 | Review | Expert Opin Pharmacother | HIV 関連脂質異常症に対するスタチンの安全性と有効性を整理 |
| [28364370](https://pubmed.ncbi.nlm.nih.gov/28364370/) | 2017 | 推奨文書 | Am J Cardiovasc Drugs | スタチンと HIV 治療薬の薬物相互作用の管理方法を提示 |
| [23703578](https://pubmed.ncbi.nlm.nih.gov/23703578/) | 2013 | Review | Clin Pharmacokinet | スタチンと抗ウイルス用プロテアーゼ阻害薬の薬物相互作用を整理 |
| [32240298](https://pubmed.ncbi.nlm.nih.gov/32240298/) | 2020 | 実臨床の報告 | J Antimicrob Chemother | 抗レトロウイルス薬とスタチンの薬物相互作用を実臨床でどう管理しているか |

<!-- review:begin jp-lt-20261225-pravastatin-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Pravastatin を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT00688922](https://clinicaltrials.gov/study/NCT00688922) | Pravastatin for Acute Myocardial Infarction With Minimally to Mildly Increased Levels of Serum Cholesterol Study | Phase 4 | Unknown | 400 | Kansai Rosai Hospital • Higashi-Osaka City General Hospital • Kawachi General Hospital ほか 6 施設 | 2008-07 – 2011-06 |
| [NCT00549926](https://clinicaltrials.gov/study/NCT00549926) | Yokohama Assessment of Fluvastatin, Pravastatin, Pitavastatin and Atorvastatin in Acute Coronary Syndrome (Yokohama-ACS) | Phase 4 | Completed | 200 | Yokohama City University Medical Center | 2007-10 – 2010-02 |
| [NCT01325818](https://clinicaltrials.gov/study/NCT01325818) | The Effects of Pravastatin and Rosuvastatin on Coronary Plaques in Patients With Stable Angina Pectoris | Phase 4 | Unknown | 150 | Yokohama City University Medical Center | 2011-03 – 2016-02 |
| [NCT00221104](https://clinicaltrials.gov/study/NCT00221104) | Japan Statin Treatment Against Recurrent Stroke (J-STARS) | Phase 3 | Completed | 1578 | Hiroshima University | 2004-03-01 |
| [NCT01173939](https://clinicaltrials.gov/study/NCT01173939) | Primary Prevention of Major Adverse Cardiac Events (MACE) With Standard and Intensive Statin Treatment in Patients With Diabetes: Survival and Cardiov… | N/A | Terminated | 10000 | Hiramitsu Heart Clinic • Medical Dock&Clinic • Matsuno Medical Clinic ほか 306 施設 | 2010-07 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 5 件のうち 5 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-pravastatin-1 -->

## 日本市販情報

件数と状態はクイック概要と下表のとおりです。主な承認は次のとおりです。

<!-- review:begin jp-lic-20261201s-pravastatin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では現在、有効な承認が 20 件あり、市販中です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-pravastatin-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 612180265 | メバロチン錠１０ １０ｍｇ | 有効 |
| 670454085 | メバロチン錠５ ５ｍｇ（選） | 薬価削除（2026-03-31） |
| 621528501 | プラバスタチンナトリウム錠１０ｍｇ「ＹＤ」 | 有効 |
| 620002800 | プラバスタチンナトリウム錠５ｍｇ「ツルハラ」 | 有効 |
| 620000160 | メバレクト錠１０ｍｇ | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-pravastatin-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Pravastatin のデータには医薬品コードが 20 件あり、うち有効が 18 件、薬価基準から削除済みが 2 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠５ｍｇ「ＮＳ」 | 1 |
| 規格・剤形 | 錠１０ｍｇ「ＹＤ」 | 1 |
| 規格・剤形 | 錠１０ １０ｍｇ | 1 |
| 規格・剤形 | 錠５ｍｇ「ツルハラ」 | 1 |
| 規格・剤形 | 錠１０ｍｇ「ケミファ」 | 1 |
| 規格・剤形 | 錠１０ｍｇ「Ｍｅ」 | 1 |
| 規格・剤形 | 錠５ｍｇ「Ｍｅ」 | 1 |
| 規格・剤形 | 錠１０ｍｇ「ツルハラ」 | 1 |
| 規格・剤形 | ほか 10 種類 | 10 |
| 単剤／配合剤 | 単剤 | 18 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 18 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-pravastatin-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：
  - 相互作用データベースには 100 件の登録があります。中等度のものは、メトロニダゾール、クラリスロマイシン、エルクサドリン、ナルトレキソン、ペクチン、ロスバスタチン、シンバスタチン、チニダゾールです。
  - HIV 治療との併用では、プロテアーゼ阻害薬（ダルナビル/リトナビルなど）が OATP1B1 などの輸送体を介してプラバスタチンの血中濃度を変えることがあります。試験や文献でもこの点が繰り返し検討されています。
  - 併用時は筋障害（ミオパチー、横紋筋融解症）に注意が必要です。

警告や禁忌の詳細は、添付文書を参照してください。

## 結論と次のステップ

**決定：Proceed with Guardrails**

**理由：**
- HIV 患者の脂質異常症でプラバスタチンを評価した、完了済みの無作為化試験が複数あります。
- 一方で、HIV 感染そのものの転帰を直接評価した研究はなく、エビデンスレベルは L4 にとどまります。

**進める場合に必要なもの：**
- 詳細な作用機序データ（MOA）の補充
- 添付文書の警告・禁忌の確認と整理
- 抗レトロウイルス薬、特にプロテアーゼ阻害薬との併用時の相互作用管理計画
- HIV 感染そのものの転帰（ウイルス量、免疫活性化など）を評価するエンドポイントの設定

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: pravastatin sodium prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=be592e98-8a17-4c18-99b8-0f3a67000e2d) |
| 2026-12-01 | 「日本では現在、有効な承認が 20 件あり、市販中です。」→件数と状態はクイック概要と下表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→高脂血症／家族性高コレステロール血症… | 訂正 | [添付文書（効能又は効果）：メバロチン細粒0.5％ 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00047960、2023年7月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00047960)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 18 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 5 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：メバレクト、メバロチン

**販売名（規格別）**：プラバスタチンNa錠10mg、プラバスタチンNa錠5mg、プラバスタチンナトリウム10mg錠、プラバスタチンナトリウム5mg錠、プラバスタチンナトリウム錠10mg、プラバスタチンナトリウム錠5mg、メバレクト錠10mg、メバレクト錠5mg、メバロチン細粒0.5%、メバロチン細粒1%、メバロチン錠10 10mg、メバロチン錠5 5mg
<!-- brand-names:end -->

