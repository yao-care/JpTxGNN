---
layout: default
title: Pregabalin
parent: モデル予測のみ
nav_order: 254
evidence_level: L5
indication_count: 6
monitor_inn: "Pregabalin"
predicted_indications: ["tendinitis", "myositis fibrosa", "idiopathic granulomatous myositis", "inclusion body myositis", "migraine disorder", "migraine with brainstem aura"]
last_modified_at: 2026-12-08
description: "Pregabalin：予測新適応症は腱炎 (Tendinitis)（最上位予測）。エビデンスが最も豊富な候補は変形性関節症 (tendinitis)（エビデンスレベル L5）。薬価基準の品目：23 件以上"
---

# Pregabalin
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

## Pregabalin: 腱炎 (Tendinitis)（最上位予測）。エビデンスが最も豊富な候補は変形性関節症 (tendinitis)
{: .text-alpha }

## 一言要約

プレガバリンは、元々神経障害性疼痛と線維筋痛症の治療に使われてきた抗けいれん薬・疼痛治療薬です。
TxGNN モデルの予測順位 1 位は**腱炎 (Tendinitis)** ですが、実際の研究が最も充実しているのは**変形性関節症 (Osteoarthritis)** で、**10 件の臨床試験**と **18 編の文献**があります。腱炎自体を直接検証した臨床試験はなく、モデル予測と文献による間接的な示唆にとどまります。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 神経障害性疼痛／線維筋痛症に伴う疼痛 |
| 予測新規適応症 | 腱炎 (Tendinitis)（最上位予測）。エビデンスが最も豊富な候補は変形性関節症 (tendinitis) |
| TxGNN 予測スコア | 0.9971 |
| エビデンスレベル | L5（腱炎）／L1（変形性関節症） |
| 日本市販状況 | 販売中（有効な承認 23 件以上） |
| 承認番号数 | 23 件以上 |
| 推奨決定 | Hold（腱炎）／Proceed with Guardrails（変形性関節症、片頭痛、頭痛性疾患） |

<!-- review:begin jp-lic-20261201n-pregabalin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（リリカカプセル25mg）の効能又は効果は「神経障害性疼痛／線維筋痛症に伴う疼痛」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：リリカカプセル25mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00066754、2026年10月 改訂（第9版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00066754)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-pregabalin-1 -->

## この予測が妥当である理由

米国 FDA が承認した Pregabalin の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「プレガバリンは中枢神経系組織においてα 2 -δ部位（電位依存性カルシウムチャネルの補助サブユニット）に高い親和性で結合する。プレガバリンの作用機序は完全には解明されていないが、遺伝子改変マウス及びプレガバリンと構造的に関連する化合物（ガバペンチン等）を用いた結果から、α 2 -δサブユニットへの結合が動物におけるプレガバリンの抗侵害受容作用及び抗痙攣作用に関与している可能性が示唆されている。」英語原文："Pregabalin binds with high affinity to the alpha 2 ‑delta site (an auxiliary subunit of voltage‑gated calcium channels) in central nervous system tissues. Although the mechanism of action of pregabalin has not been fully elucidated, results with genetically modified mice and with compounds structurally related to pregabalin (such as gabapentin) suggest that binding to the alpha 2 ‑delta subunit may be involved in pregabalin’s anti‑nociceptive and antiseizure effects in animals."（[DailyMed: Lyrica Cr (pregabalin) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f280bbd8-2af2-444a-bd96-e409337ca6dd)、版 2026-03-12、参照日 2026-11-19）。ただし確立された薬理学によると、プレガバリンは電位依存性カルシウムチャネルの α2δ サブユニットに結合し、グルタミン酸、サブスタンス P、CGRP などの興奮性伝達物質の放出を抑えます。この作用が神経障害性疼痛と線維筋痛症での効果の基盤です。

腱炎については、腱手術後の周術期疼痛でのデータがあるだけで、腱炎そのものを対象にした研究はありません。

片頭痛や頭痛性疾患でも、皮質拡延性抑制の抑制や神経過興奮の低下という機序が支持されています。

## 臨床試験エビデンス

腱炎（最上位予測）には、現在、関連する臨床試験の登録はありません。

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT04532684](https://clinicaltrials.gov/study/NCT04532684) | Phase 4 | 完了 | 66 | 混合型疼痛を伴う膝変形性関節症で、デュロキセチンとプレガバリンを直接比較 |
| [NCT00442546](https://clinicaltrials.gov/study/NCT00442546) | Phase 3 | 完了 | 307 | 人工膝関節置換術後の疼痛に対するプレガバリンの多施設二重盲検プラセボ対照試験 |
| [NCT00581685](https://clinicaltrials.gov/study/NCT00581685) | Phase 3 | 完了 | 31 | 人工股関節置換術後の疼痛管理におけるプレガバリンとセレコキシブ併用 |
| [NCT05447364](https://clinicaltrials.gov/study/NCT05447364) | Phase 4 | 完了 | 82 | 人工膝関節置換術後の鎮痛で、プレガバリン 75 mg と 150 mg を比較 |
| [NCT03604354](https://clinicaltrials.gov/study/NCT03604354) | Phase 4 | 完了 | 95 | 片側人工膝関節置換術後の疼痛で、タペンタドールとプレガバリンを比較 |
| [NCT04471233](https://clinicaltrials.gov/study/NCT04471233) | NA | 完了 | 250 | 人工膝関節置換術後の疼痛における性差と、プレガバリン有無の多角的鎮痛の比較 |
| [NCT05322681](https://clinicaltrials.gov/study/NCT05322681) | NA | 不明 | 90 | 中枢性感作のない患者の術後神経障害性疼痛に対するプレガバリン |
| [NCT05254652](https://clinicaltrials.gov/study/NCT05254652) | NA | 不明 | 90 | 中枢性感作のある患者で、デュロキセチン併用下でのプレガバリンの効果 |
| [NCT07598474](https://clinicaltrials.gov/study/NCT07598474) | NA | 募集中 | 35 | グレード III 膝変形性関節症に対する、プレガバリン含有ハイドロゲルの超音波導入（外用） |
| [NCT06328062](https://clinicaltrials.gov/study/NCT06328062) | NA | 募集中 | 80 | 人工膝関節置換術後の疼痛で、ミロガバリンとプレガバリンを比較 |

参考として、他の予測適応症の主な試験は次のとおりです。

| 適応症 | 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|------|---------|--------|------|----------|---------|
| 片頭痛 | [NCT00447369](https://clinicaltrials.gov/study/NCT00447369) | Phase 3 | 中止（撤回） | 70 | バルプロ酸との比較による片頭痛予防試験。撤回のため有効性データなし |
| 頭痛性疾患 | [NCT06271486](https://clinicaltrials.gov/study/NCT06271486) | Phase 3 | 完了 | 75 | 硬膜穿刺後頭痛で、硬膜外血液パッチの代替としてプレガバリンを評価 |
| 頭痛性疾患 | [NCT03910088](https://clinicaltrials.gov/study/NCT03910088) | Phase 4 | 完了 | 30 | 帝王切開後の硬膜穿刺後頭痛で、経口プレガバリンと静注ヒドロコルチゾンを比較 |

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [42481863](https://pubmed.ncbi.nlm.nih.gov/42481863/) | 2026 | Meta-analysis | Inflammopharmacology | 膝変形性関節症の疼痛と機能に対するプレガバリンの RCT システマティックレビュー・メタ解析 |
| [35442367](https://pubmed.ncbi.nlm.nih.gov/35442367/) | 2022 | RCT | Rev Assoc Med Bras | 膝変形性関節症の疼痛で、デュロキセチンとプレガバリンを比較 |
| [23918578](https://pubmed.ncbi.nlm.nih.gov/23918578/) | 2013 | RCT | Yonsei Med J | 膝変形性関節症の疼痛に対するメロキシカムとプレガバリンの併用効果 |
| [40524845](https://pubmed.ncbi.nlm.nih.gov/40524845/) | 2025 | Cohort | Cureus | 膝変形性関節症で、ナプロキセンへの上乗せとしてプレガバリンとデュロキセチンを比較 |
| [29066930](https://pubmed.ncbi.nlm.nih.gov/29066930/) | 2017 | 臨床研究 | J Pain Res | 手の変形性関節症で、プレガバリンまたはデュロキセチンの効果を臨床・機序の両面から検討 |
| [37637787](https://pubmed.ncbi.nlm.nih.gov/37637787/) | 2023 | RCT | Iran J Child Neurol | 小児片頭痛予防で、プレガバリンとバルプロ酸を比較 |
| [26024701](https://pubmed.ncbi.nlm.nih.gov/26024701/) | 2015 | RCT | Acta Med Iran | 小児片頭痛予防で、プロプラノロールとプレガバリンを比較 |
| [28223480](https://pubmed.ncbi.nlm.nih.gov/28223480/) | 2017 | 動物研究 | PNAS | プレガバリンが皮質拡延性抑制とその皮質下への伝播を抑制 |
| [34052386](https://pubmed.ncbi.nlm.nih.gov/34052386/) | 2022 | RCT | Arthroscopy | 腱板修復術後に、経口プレガバリンが斜角筋間ブロックと同等の疼痛スコアを示した（腱炎に関連する周術期データ） |
| [32839073](https://pubmed.ncbi.nlm.nih.gov/32839073/) | 2021 | 後ろ向きコホート | J Orthop Sci | 腱板修復術後のプレガバリンの鎮痛効果とオピオイド節減効果（腱炎に関連する周術期データ） |

<!-- review:begin jp-lt-20261225-pregabalin-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Pregabalin を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT00830167](https://clinicaltrials.gov/study/NCT00830167) | Randomized, Double-Blind, Placebo-Controlled Study Of Pregabalin In Patients With Fibromyalgia | Phase 3 | Completed | 498 | Pfizer Investigational Site | 2009-03 – 2011-05 |
| [NCT00394901](https://clinicaltrials.gov/study/NCT00394901) | A 13-Week, Randomized, Double-Blind, Multicenter, Placebo-Controlled Study Of Pregabalin For Postherpetic Neuralgia | Phase 3 | Completed | 372 | Pfizer Investigational Site | 2006-09 – 2007-11 |
| [NCT00553475](https://clinicaltrials.gov/study/NCT00553475) | Randomized, Double-Blind, Multicenter, Placebo-Controlled Study Of Pregabalin For Pain Associated With Diabetic Peripheral Neuropathy | Phase 3 | Completed | 314 | Pfizer Investigational Site | 2007-10 – 2009-03 |
| [NCT00407745](https://clinicaltrials.gov/study/NCT00407745) | A 17-Week Trial To Assess Pregabalin For The Treatment Of Nerve Pain Due To Spinal Cord Injury | Phase 3 | Completed | 220 | Pfizer Investigational Site | 2007-01 – 2011-02 |
| [NCT00424372](https://clinicaltrials.gov/study/NCT00424372) | A Long-Term Study To Evaluate Safety And Efficacy Of Pregabalin For Postherpetic Neuralgia | Phase 3 | Completed | 126 | National Hospital Organization Nagoya Medical Center • Kobayashi Clinic • Okabe Hospital ほか 30 施設 | 2007-01-12 – 2008-08-19 |
| [NCT00553280](https://clinicaltrials.gov/study/NCT00553280) | A Long-Term Study To Evaluate Safety And Efficacy Of Pregabalin For Pain Associated With Diabetic Peripheral Neuropathy | Phase 3 | Completed | 123 | Pfizer Investigational Site | 2008-02 – 2010-01 |
| [NCT00830128](https://clinicaltrials.gov/study/NCT00830128) | A Long-Term Study To Evaluate Safety And Efficacy Of Pregabalin In Patients With Fibromyalgia | Phase 3 | Completed | 106 | Pfizer Investigational Site | 2009-07 – 2011-02 |
| [NCT01202227](https://clinicaltrials.gov/study/NCT01202227) | An Open-Label Long-Term Study Of Pregabalin For The Treatment Of Central Neuropathic Pain | Phase 3 | Completed | 104 | Chubu Rosai Hospital • Kimura Clinic • Nagoya Kyoritsu Clinic ほか 23 施設 | 2010-09 – 2012-03 |
| [NCT01504412](https://clinicaltrials.gov/study/NCT01504412) | Asian Phase 2 Study for Treatment of Pain Associated With Diabetic Peripheral Neuropathy | Phase 2 | Completed | 450 | Tokyo | 2012-01 – 2013-06 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 9 件のうち 9 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-pregabalin-1 -->

## 日本市販情報

主な承認は以下のとおりです。

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 621983901 | リリカカプセル１５０ｍｇ | 有効 |
| 671983701 | リリカカプセル２５ｍｇ（選） | 有効 |
| 622831601 | プレガバリンカプセル７５ｍｇ「サワイ」 | 有効 |
| 622827601 | プレガバリンカプセル１５０ｍｇ「日医工」 | 有効 |
| 622538301 | リリカＯＤ錠７５ｍｇ | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-pregabalin-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Pregabalin のデータには医薬品コードが 23 件あり、うち有効が 23 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠２５ｍｇ「ＹＤ」 | 1 |
| 規格・剤形 | 錠１５０ｍｇ「オーハラ」 | 1 |
| 規格・剤形 | カプセル７５ｍｇ「サワイ」 | 1 |
| 規格・剤形 | 錠２５ｍｇ「ＶＴＲＳ」 | 1 |
| 規格・剤形 | 錠７５ｍｇ（選） | 1 |
| 規格・剤形 | 錠７５ｍｇ | 1 |
| 規格・剤形 | 錠２５ｍｇ「ニプロ」 | 1 |
| 規格・剤形 | 錠７５ｍｇ「ＶＴＲＳ」 | 1 |
| 規格・剤形 | ほか 15 種類 | 15 |
| 単剤／配合剤 | 単剤 | 23 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 23 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-pregabalin-1 -->

## 安全性に関する考慮事項

- 不安障害、神経症、気分変調症、血小板減少症、血管性浮腫（後天性・遺伝性など）、ミオパチー・筋疾患、横紋筋融解症、家族性周期性四肢麻痺、結節性筋膜炎、腎機能障害、房室ブロックが挙げられています。
- **薬物相互作用**：相互作用は 100 件が確認されています。重要度が高い（Major）ものはモルヒネ、リポソーム化モルヒネで、中枢神経抑制の増強に注意が必要です。中等度（Moderate）にはピオグリタゾン、ロシグリタゾン、トログリタゾン、ジフェノキシン、ジフェノキシレート、ドロナビノール、ナビロン、メトクロプラミド、アヘン、シブトラミンなどがあります。

主要な警告と添付文書上の禁忌については、添付文書を参照してください。

## 結論と次のステップ

**決定：腱炎は Hold、変形性関節症・片頭痛・頭痛性疾患は Proceed with Guardrails**

**理由：**
- 最上位予測の腱炎には臨床試験がなく、周術期疼痛の間接的なデータしかないため、現時点では評価を保留します。
- 変形性関節症（Phase 3 RCT 複数とメタ解析あり）、片頭痛、頭痛性疾患（硬膜穿刺後頭痛の Phase 3 試験完了）には一定の支持があります。ただし効果は症状緩和に限られ、安全性と作用機序の文書も不完全です。

**進める場合に必要なもの：**
- 添付文書の警告・禁忌の取得（現在は欠落しており、安全性スクリーニングの前提条件です）
- DrugBank からの作用機序データの補完
- 腱炎そのものを対象とした臨床試験または観察研究の有無の確認
- 中枢神経抑制（オピオイド併用）、依存・乱用、腎機能低下例での用量調整に関する安全性モニタリング計画

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Lyrica Cr (pregabalin) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f280bbd8-2af2-444a-bd96-e409337ca6dd) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→神経障害性疼痛／線維筋痛症に伴う疼痛… | 訂正 | [添付文書（効能又は効果）：リリカカプセル25mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00066754、2026年10月 改訂（第9版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00066754)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 23 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 9 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：リリカ

**販売名（規格別）**：プレガバリン150mg口腔内崩壊錠、プレガバリン25mg口腔内崩壊錠、プレガバリン75mg口腔内崩壊錠、プレガバリンOD錠150mg、プレガバリンOD錠25mg、プレガバリンOD錠50mg、プレガバリンOD錠75mg、プレガバリンカプセル150mg、プレガバリンカプセル25mg、プレガバリンカプセル75mg、リリカOD錠150mg、リリカOD錠25mg、リリカOD錠75mg、リリカカプセル150mg、リリカカプセル25mg、リリカカプセル75mg
<!-- brand-names:end -->

