---
layout: default
title: Candesartan
parent: 高エビデンスレベル
nav_order: 57
evidence_level: L2
indication_count: 9
monitor_inn: "Candesartan"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "pulmonary hypertension", "Prinzmetal angina", "kyphoscoliotic heart disease", "atrophoderma vermiculata", "ulerythema ophryogenesis", "benign prostatic hyperplasia (disease)", "alopecia"]
last_modified_at: 2026-12-08
description: "Candesartan：予測新適応症は片頭痛 (migraine disorder)（エビデンスレベル L2）。既存適応症：高血圧症、腎実質性高血圧症、慢性心不全（軽症〜中等症）"
---

# Candesartan
{: .fs-9 }

エビデンスレベル: **L2** | 予測適応症: **9** 件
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

## カンデサルタン：高血圧から片頭痛へ
{: .text-alpha }

## 一言要約

カンデサルタンはアンジオテンシンII受容体拮抗薬（ARB）で、元々は高血圧の治療に使用されていました。
TxGNN モデルは**片頭痛 (migraine disorder)** に有効である可能性を予測しており、現在 **4 件の臨床試験**と **20 編の文献**がこの方向性を支持しています。そのうち 2025 年に Lancet Neurology で報告された第2相ランダム化比較試験が含まれます。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 高血圧症、腎実質性高血圧症、慢性心不全（軽症〜中等症、アンジオテンシン変換酵素阻害剤の投与が適切でない場合） |
| 予測新規適応症 | 片頭痛 (migraine disorder) |
| TxGNN 予測スコア | 0.9997 |
| エビデンスレベル | L2 |
| 日本市販状況 | 販売中（有効な承認 24 件以上） |
| 承認番号数 | 25 件以上 |
| 推奨決定 | Proceed with Guardrails |

<!-- review:begin jp-lic-20261201o-candesartan-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／血圧降下薬、アンジオテンシンII受容体拮抗薬」でした。訂正：添付文書（ブロプレス錠2）の効能・効果は「高血圧症、腎実質性高血圧症、慢性心不全（軽症〜中等症、アンジオテンシン変換酵素阻害剤の投与が適切でない場合）」です。「血圧降下薬、アンジオテンシンII受容体拮抗薬」は効能・効果ではなく薬効分類の名称（KEGG の薬効分類）です（2026-12-01 確認）。出典：[添付文書（効能または効果）：ブロプレス錠2（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00045318）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00045318)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-candesartan-1 -->

※ 完了した Phase 3 RCT は確認できず、Phase 2/3 および Phase 2 の完了 RCT があるため L2 と判定しました。

## この予測が妥当である理由

米国 FDA が承認した Candesartan の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「アンジオテンシンIIは、アンジオテンシン変換酵素（ACE、キニナーゼII）により触媒される反応でアンジオテンシンIから生成される。アンジオテンシンIIはレニン-アンジオテンシン系の主要な昇圧物質であり、血管収縮、アルドステロンの合成及び放出の刺激、心臓刺激並びに腎臓におけるナトリウム再吸収等の作用を有する。[…] カンデサルタンは、血管平滑筋及び副腎等の多くの組織において、アンジオテンシンIIのAT 1受容体への結合を選択的に遮断することにより、アンジオテンシンIIの血管収縮作用及びアルドステロン分泌作用を遮断する。」英語原文："Angiotensin II is formed from angiotensin I in a reaction catalyzed by angiotensin-converting enzyme (ACE, kininase II). Angiotensin II is the principal pressor agent of the renin-angiotensin system, with effects that include vasoconstriction, stimulation of synthesis and release of aldosterone, cardiac stimulation, and renal reabsorption of sodium. […] Candesartan blocks the vasoconstrictor and aldosterone-secreting effects of angiotensin II by selectively blocking the binding of angiotensin II to the AT 1 receptor in many tissues, such as vascular smooth muscle and the adrenal gland."（[DailyMed: candesartan prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7eb297cb-ef1b-44e0-a49d-03727100579e)、版 2026-02-05、参照日 2026-11-19）。ただし薬理学的には、カンデサルタンはアンジオテンシンII 1 型（AT1）受容体を遮断し、血管収縮を抑えて血圧を下げる薬です。

アンジオテンシンII の作用は、血管収縮、酸化ストレス、三叉神経血管系の感作を介して片頭痛の病態に関与すると考えられています。AT1 受容体を遮断することで、これらの経路が抑えられる可能性があります。

血管系の調節という観点で、高血圧と片頭痛には機序的な接点があります。さらに、プラセボ対照のランダム化試験やシステマティックレビューが片頭痛予防での有用性を支持しており、予測の妥当性を裏付けています。

<!-- review:begin jp-lic-20261106-candesartan-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「現在有効な承認はなく、以下は整理済み（承認整理）の主な承認です。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-candesartan-1 -->

## 臨床試験エビデンス

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT04574713](https://clinicaltrials.gov/study/NCT04574713) | Phase 2 | 完了 | 450 | 片頭痛予防における 8 mg と 16 mg の多施設・三重盲検・プラセボ対照比較 |
| [NCT00884663](https://clinicaltrials.gov/study/NCT00884663) | Phase 2/3 | 完了 | 72 | 片頭痛予防でプロプラノロール、プラセボと比較する二重盲検クロスオーバー試験 |
| [NCT04138316](https://clinicaltrials.gov/study/NCT04138316) | N/A（観察研究） | 完了 | 85 | 予防薬 3 剤以上が無効だった片頭痛患者での反応予測因子と忍容性の検討 |
| [NCT07655440](https://clinicaltrials.gov/study/NCT07655440) | Phase 4 | 募集開始前 | 120 | 片頭痛合併の耳鳴に対する予防薬と抗 CGRP 療法の比較（カンデサルタンの位置づけは不明確） |

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [40975098](https://pubmed.ncbi.nlm.nih.gov/40975098/) | 2025 | RCT | The Lancet. Neurology | 反復性片頭痛の予防における安全性、忍容性、有効性を評価した第2相三重盲検プラセボ対照試験 |
| [37350141](https://pubmed.ncbi.nlm.nih.gov/37350141/) | 2023 | メタアナリシス | Cephalalgia | 降圧薬による反復性片頭痛予防効果のシステマティックレビュー |
| [38057728](https://pubmed.ncbi.nlm.nih.gov/38057728/) | 2023 | メタアナリシス | J Headache Pain | 慢性片頭痛に対する薬物治療のネットワークメタアナリシス |
| [39365169](https://pubmed.ncbi.nlm.nih.gov/39365169/) | 2024 | メタアナリシス | Health Technol Assess | 慢性片頭痛の予防薬の有効性と費用対効果の比較 |
| [40571531](https://pubmed.ncbi.nlm.nih.gov/40571531/) | 2025 | Review | Clin Ther | 片頭痛治療におけるカンデサルタンのスコーピングレビュー |
| [39899861](https://pubmed.ncbi.nlm.nih.gov/39899861/) | 2025 | ガイドライン | Ann Intern Med | 米国内科学会による反復性片頭痛の予防薬物療法ガイドライン |
| [38663908](https://pubmed.ncbi.nlm.nih.gov/38663908/) | 2024 | 観察研究 | Cephalalgia | 片頭痛予防におけるカンデサルタンの有効性、忍容性、反応予測因子（スペイン） |
| [32542525](https://pubmed.ncbi.nlm.nih.gov/32542525/) | 2020 | 後ろ向き研究 | J Neurol | 患者 253 例の実臨床データによる有効性と反応予測因子の検討 |
| [18759728](https://pubmed.ncbi.nlm.nih.gov/18759728/) | 2008 | Review | Med J Aust | カンデサルタンの有効性は「比較的良好だが限定的」と評価 |
| [30600979](https://pubmed.ncbi.nlm.nih.gov/30600979/) | 2019 | Review | Am Fam Physician | 片頭痛予防療法の適応と選択肢の概説 |

<!-- review:begin jp-lt-20261225-candesartan-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Candesartan を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT00139386](https://clinicaltrials.gov/study/NCT00139386) | Candesartan for Prevention of Cardiovascular Events After Cypher or Taxus Coronary Stenting (4C) Trial | Phase 4 | Completed | 1119 | Department of Cardiovascular Medicine, Graduate School of Medical Sciences, Kumamoto University | 2005-10 – 2012-04 |
| [NCT00541853](https://clinicaltrials.gov/study/NCT00541853) | CCB Safety Study in Treatment of Hypertension of ADPKD | Phase 4 | Unknown | 150 | Kyorin University School of Medicine • Department of Urology, National Hospital Organaization Chiba-East Hospital • Toranomon Hospital Kajigaya, Kidney center ほか 3 施設 | 2007-12 – 2012-11 |
| [NCT00125463](https://clinicaltrials.gov/study/NCT00125463) | Candesartan Antihypertensive Survival Evaluation in Japan (CASE-J) Trial of Cardiovascular Events in High-Risk Hypertensive Patients | Phase 3 | Unknown | 3200 | Kyoto University | 2001-09 – 2005-12 |
| [NCT02332824](https://clinicaltrials.gov/study/NCT02332824) | A Phase 2 Dose-finding Study of TAK-272 in Participants With Type 2 Diabetes Mellitus and Microalbuminuria | Phase 2 | Completed | 415 | Nagoya • Chiba • Kisarazu-shi ほか 65 施設 | 2014-10-16 – 2016-08-18 |
| [NCT00863980](https://clinicaltrials.gov/study/NCT00863980) | Effects of Telmisartan on Ischemic Cardiovascular Events in High-risk Hypertensive Patients | N/A | Terminated | 1500 | Shakaihoken Kobe Central Hospital • Akashi Municipal Hospital • Kouseikai Takeda Hospital ほか 29 施設 | 2009-04 – 2013-07 |
| [NCT00288717](https://clinicaltrials.gov/study/NCT00288717) | Effectiveness of Candesartan and Telmisartan on Morning Hypertension in Japanese Obese Patients | N/A | Unknown | 300 | Saitama Medical School Department of Renal Medicine | 2006-02 – 2007-09 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 6 件のうち 6 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-candesartan-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622876701 | カンデサルタン錠４ｍｇ「武田テバ」 | 有効 |
| 622386701 | カンデサルタン錠１２ｍｇ「ＴＣＫ」 | 有効 |
| 670432011 | ブロプレス錠２ ２ｍｇ（選） | 有効 |
| 622369801 | カンデサルタン錠８ｍｇ「ＪＧ」 | 有効 |
| 622390601 | カンデサルタン錠２ｍｇ「サワイ」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-candesartan-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Candesartan のデータには医薬品コードが 25 件あり、うち有効が 24 件、薬価基準から削除済みが 1 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠 | 3 |
| 規格・剤形 | 錠２ｍｇ「サワイ」 | 2 |
| 規格・剤形 | 錠ＨＤ「サンド」 | 1 |
| 規格・剤形 | 錠４ｍｇ「武田テバ」 | 1 |
| 規格・剤形 | 錠１２ｍｇ「ＴＣＫ」 | 1 |
| 規格・剤形 | 錠２ ２ｍｇ（選） | 1 |
| 規格・剤形 | 錠８ｍｇ「ＪＧ」 | 1 |
| 規格・剤形 | 錠１２ｍｇ「ツルハラ」 | 1 |
| 規格・剤形 | ほか 13 種類 | 13 |
| 単剤／配合剤 | 単剤 | 20 |
| 単剤／配合剤 | 配合剤 | 4 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 24 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-candesartan-1 -->

## 安全性に関する考慮事項

- **薬理学的情報**：主な標的は AT1 受容体（AGTR1）で、臨床では単独または他剤との併用で高血圧の治療に用いられます。

その他の安全性情報については添付文書を参照してください。なお、文献には ARB の妊娠中使用による胎児への影響（羊水過少、肺低形成など）の報告があり、妊娠可能な女性への適用には注意が必要です。また、降圧作用による低血圧にも留意が必要です。

## 結論と次のステップ

**決定：Proceed with Guardrails**

**理由：**
片頭痛予防について、完了した第2相のプラセボ対照 RCT（450 例）と Lancet Neurology での公表、複数のメタアナリシスがあり、エビデンスは比較的強い状況です。

<!-- review:begin jp-lic-20261106-candesartan-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「片頭痛予防について、完了した第2相のプラセボ対照 RCT（450 例）と Lancet Neurology での公表、複数のメタアナリシスがあり、エビデンスは比較的強い状況です。一方で、完了した Phase 3 試験はなく、日本では現在有効な承認がなく、添付文書の安全性情報も未確認です。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-candesartan-2 -->

**進める場合に必要なもの：**
- 添付文書の警告・禁忌情報の取得と確認（現時点では安全性スクリーニングに進めない状態です）
- 詳細な薬物作用機序データの補充
- 片頭痛を対象とした Phase 3 試験での検証
- 日本での販売・承認状況の再確認（現行品の有無と製造販売業者）
- 低血圧リスクの高い患者や妊娠可能な女性に対する安全性モニタリング計画

**その他の予測について：**
片頭痛に関連する予測（脳幹性前兆を伴う片頭痛、片頭痛の感受性）は片頭痛全般のデータからの類推であり、サブタイプ別の試験はありません（研究課題段階）。肺高血圧症は動物実験のみで臨床エビデンスがなく、プリンツメタル狭心症、脊柱後側弯性心疾患、蛇行状皮膚萎縮症、眉毛部紅斑性毛包性角化症、前立腺肥大症、脱毛症は TxGNN の予測のみ、または間接的な報告にとどまるため、現時点では保留（Hold）が妥当です。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「現在有効な承認はなく、以下は整理済み（承認整理）の主な承認です」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「一方で、完了した Phase 3 試験はなく、日本では現在有効な承認がなく、添付文書の安全性情報も未確認です」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: candesartan prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7eb297cb-ef1b-44e0-a49d-03727100579e) |
| 2026-12-01 | クイック概要「既存適応症」：血圧降下薬、アンジオテンシンII受容体拮抗薬→高血圧症、腎実質性高血圧症、慢性心不全（軽症〜中等症、アンジオテンシン変換酵素阻… | 訂正 | [添付文書（効能または効果）：ブロプレス錠2（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00045318）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00045318)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：血圧降下薬、アンジオテンシンII受容体拮抗薬→高血圧症、腎実質性高血圧症、慢性心不全（軽症〜中等症） | 訂正 | [添付文書（効能または効果）：ブロプレス錠2（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00045318）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00045318)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 24 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 6 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ブロプレス

**販売名（規格別）**：カンデサルタンOD錠12mg、カンデサルタンOD錠2mg、カンデサルタンOD錠4mg、カンデサルタンOD錠8mg、カンデサルタンシレキセチル12mg錠、カンデサルタンシレキセチル2mg口腔内崩壊錠、カンデサルタンシレキセチル2mg錠、カンデサルタンシレキセチル4mg口腔内崩壊錠、カンデサルタンシレキセチル4mg錠、カンデサルタンシレキセチル8mg口腔内崩壊錠、カンデサルタンシレキセチル8mg錠、カンデサルタン錠12mg、カンデサルタン錠2mg、カンデサルタン錠4mg、カンデサルタン錠8mg、ブロプレス錠12 12mg、ブロプレス錠2 2mg、ブロプレス錠4 4mg、ブロプレス錠8 8mg

**配合剤（この成分を含む）**：エカード配合錠HD、エカード配合錠LD、カデチア配合錠HD、カデチア配合錠LD、カムシア配合錠HD、カムシア配合錠LD、ユニシア配合錠HD、ユニシア配合錠LD
<!-- brand-names:end -->

