---
layout: default
title: Clopidogrel
parent: モデル予測のみ
nav_order: 76
evidence_level: L5
indication_count: 7
monitor_inn: "Clopidogrel"
predicted_indications: ["migraine with brainstem aura", "migraine disorder", "osteoarthritis", "tendinitis", "idiopathic granulomatous myositis", "myositis fibrosa", "rheumatoid arthritis"]
last_modified_at: 2026-12-01
description: "Clopidogrel：予測新適応症は片頭痛 (Migraine Disorder)。順位 1 位は脳幹性前兆を伴う片頭痛 (Migraine with Brainstem A…（エビデンスレベル L5）。既存適応症：虚血性脳血管障害後の再発抑制、PCIが適用される虚血性心疾患、末梢動脈疾患における血栓・塞栓形成の抑制"
---

# Clopidogrel
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **7** 件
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

## クロピドグレル：脳幹性前兆を伴う片頭痛への可能性
{: .text-alpha }

## 一言要約

クロピドグレルは P2Y12 阻害薬で、元々は血小板凝集抑制（抗血栓療法）に使用されていました。
TxGNN モデルは、上位予測の一つである**片頭痛 (Migraine Disorder)** に有効である可能性を予測しており、
現在 **6 件の臨床試験**と **20 編の文献**がこの方向性に関連しています。
なお、予測順位 1 位は「脳幹性前兆を伴う片頭痛」ですが、直接的なエビデンスが乏しいため、エビデンスが最も充実している片頭痛全般（予測順位 2 位）を中心に評価しました。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 虚血性脳血管障害（心原性脳塞栓症を除く）後の再発抑制、経皮的冠動脈形成術（PCI）が適用される虚血性心疾患（急性冠症候群、安定狭心症、陳旧性心筋梗塞）、末梢動脈疾患における血栓・塞栓形成の抑制 |
| 予測新規適応症 | 脳幹性前兆を伴う片頭痛 |
| TxGNN 予測スコア | 0.9944 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 19 件以上） |
| 承認番号数 | 20 件以上 |
| 推奨決定 | Proceed with Guardrails |

<!-- review:begin jp-lic-20261201o-clopidogrel-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／抗凝固薬、血小板凝集抑制薬、P2Y12阻害薬」でした。訂正：添付文書（プラビックス錠25mg）の効能・効果は「虚血性脳血管障害（心原性脳塞栓症を除く）後の再発抑制、経皮的冠動脈形成術（PCI）が適用される虚血性心疾患（急性冠症候群、安定狭心症、陳旧性心筋梗塞）、末梢動脈疾患における血栓・塞栓形成の抑制」です。「抗凝固薬、血小板凝集抑制薬、P2Y12阻害薬」は効能・効果ではなく薬効分類の名称（KEGG の薬効分類）です（2026-12-01 確認）。出典：[添付文書（効能または効果）：プラビックス錠25mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00051398）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00051398)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-clopidogrel-1 -->

## この予測が妥当である理由

米国 FDA が承認した Clopidogrel の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「クロピドグレルは、その活性代謝物が血小板上のADP受容体P2Y 12 クラスに不可逆的に結合することにより、血小板の活性化および凝集を阻害する。」英語原文："Clopidogrel is an inhibitor of platelet activation and aggregation through the irreversible binding of its active metabolite to the P2Y 12 class of ADP receptors on platelets."（[DailyMed: Plavix (clopidogrel) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de8b0b67-eb25-4684-83b5-7ad785314227)、版 2025-05-30、参照日 2026-11-19）。既知の情報によると、クロピドグレルは P2Y12 阻害薬に分類され、血小板凝集抑制薬として有効性が確立されています。

片頭痛、特に前兆を伴う片頭痛は、右左シャント（卵円孔開存：PFO など）との関連が知られています。P2Y12 阻害による血小板活性化の抑制と、血小板由来の血管作動性物質（セロトニンなど）の放出抑制が、片頭痛の頻度を下げる可能性があります。また、シャントを介した微小塞栓の抑制も、仮説として挙げられています。

ただし、臨床結果は一貫しておらず、主に PFO を伴う患者や心房中隔欠損（ASD）閉鎖術後の集団に限られています。脳幹性前兆を伴う片頭痛については、このサブタイプを直接検証した研究はありません。

## 臨床試験エビデンス

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT02938182](https://clinicaltrials.gov/study/NCT02938182) | Phase 4 | 不明 | 50 | 右左シャントを伴う片頭痛に対するクロピドグレルの予防効果を評価 |
| [NCT00799045](https://clinicaltrials.gov/study/NCT00799045) | Phase 4 | 完了 | 220 | ASD 閉鎖術後の新規発症片頭痛に対する、アスピリンへのクロピドグレル上乗せ効果（CANOA 試験） |
| [NCT05546320](https://clinicaltrials.gov/study/NCT05546320) | Phase 2 | 完了 | 1000 | PFO を伴う片頭痛に対する抗血小板療法、抗凝固療法、標準片頭痛治療の比較（COMPETE 試験） |
| [NCT04946734](https://clinicaltrials.gov/study/NCT04946734) | Phase 3 | 活動中（募集終了） | 440 | 片頭痛に対する PFO 閉鎖術と薬物療法の比較（主な介入はデバイス） |
| [NCT00562289](https://clinicaltrials.gov/study/NCT00562289) | Phase 3 | 完了 | 664 | 脳卒中再発予防における PFO 閉鎖術と抗血栓療法の比較（片頭痛は対象外、PFO における抗血小板療法の背景情報） |
| [NCT04100135](https://clinicaltrials.gov/study/NCT04100135) | 該当なし | 中止 | 7 | 片頭痛に対する中隔閉鎖デバイスの試験（薬物介入なし、早期中止） |

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [42526943](https://pubmed.ncbi.nlm.nih.gov/42526943/) | 2026 | RCT | BMJ | PFO を伴う片頭痛に対する抗血栓療法の有効性と安全性を評価した多施設ランダム化試験 |
| [26551304](https://pubmed.ncbi.nlm.nih.gov/26551304/) | 2015 | RCT | JAMA | ASD 閉鎖術後の片頭痛に対するクロピドグレル＋アスピリンとアスピリン単独の比較（CANOA） |
| [32965476](https://pubmed.ncbi.nlm.nih.gov/32965476/) | 2021 | RCT | JAMA Cardiology | CANOA 試験の 1 年後の結果。3 か月の併用で新規片頭痛の発症が減少したが、中止後の転帰は不明だった点を検証 |
| [24836213](https://pubmed.ncbi.nlm.nih.gov/24836213/) | 2014 | RCT | Cephalalgia | 片頭痛予防としてのクロピドグレルのパイロットランダム化試験 |
| [39989443](https://pubmed.ncbi.nlm.nih.gov/39989443/) | 2025 | メタ解析 | Headache | 抗血栓薬の片頭痛予防における役割のシステマティックレビュー |
| [40144614](https://pubmed.ncbi.nlm.nih.gov/40144614/) | 2025 | メタ解析 | Indian J Thorac Cardiovasc Surg | 経カテーテル ASD 閉鎖術後の新規頭痛に関するシステマティックレビュー |
| [32848048](https://pubmed.ncbi.nlm.nih.gov/32848048/) | 2020 | コホート | J Investig Med | 既存薬で効果不十分な PFO 合併片頭痛に、クロピドグレル 75 mg/日の併用が有効である可能性 |
| [30478066](https://pubmed.ncbi.nlm.nih.gov/30478066/) | 2018 | 後ろ向き研究 | Neurology | PFO を伴う片頭痛患者へのチエノピリジン系薬剤使用の後ろ向きレビュー |
| [24770421](https://pubmed.ncbi.nlm.nih.gov/24770421/) | 2014 | 後ろ向き研究 | Cephalalgia | 右左シャントを伴う片頭痛患者における第一選択療法としてのクロピドグレルの後ろ向きレビュー |
| [16103551](https://pubmed.ncbi.nlm.nih.gov/16103551/) | 2005 | 症例集積 | Heart | 心房中隔閉鎖術後にクロピドグレルが前兆を伴う片頭痛を軽減した事例 |

<!-- review:begin jp-lt-20261225-clopidogrel-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Clopidogrel を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT00153062](https://clinicaltrials.gov/study/NCT00153062) | PRoFESS - Prevention Regimen For Effectively Avoiding Second Strokes | Phase 4 | Completed | 20332 | 9.159.2964 Boehringer Ingelheim Investigational Site • 9.159.2958 Boehringer Ingelheim Investigational Site • 9.159.2970 Boehringer Ingelheim Investigational Site ほか 37 施設 | 2003-08 |
| [NCT00661206](https://clinicaltrials.gov/study/NCT00661206) | Safety and Efficacy of Six Months Dual Antiplatelet Therapy After Drug-Eluting Stenting | Phase 4 | Unknown | 4005 | Tokai University School of Medicine • Kyoto University Hospital | 2008-09 – 2014-11 |
| [NCT02642419](https://clinicaltrials.gov/study/NCT02642419) | Atrial Fibrillation and Ischemic Events With Rivaroxaban in Patients With Stable Coronary Artery Disease Study | Phase 4 | Unknown | 2200 | Japan Cardiovascular Research Foundation | 2015-01 – 2017-12 |
| [NCT01995370](https://clinicaltrials.gov/study/NCT01995370) | Cilostazol Stroke Prevention Study for Antiplatelet Combination | Phase 4 | Completed | 1884 | Japan Cardiovascular Research Foundation | 2013-12-13 – 2018-12-07 |
| [NCT01325935](https://clinicaltrials.gov/study/NCT01325935) | Optimal Duration of DAPT Following Treatment With Endeavor (Zotarolimus-eluting Stent) in Real-world Japanese Patients | Phase 4 | Completed | 1187 | Asahi General Hospital • Kimitsu Chuo Hospital • Fukui Cardiovascular Center ほか 109 施設 | 2011-04 – 2013-12 |
| [NCT00386191](https://clinicaltrials.gov/study/NCT00386191) | Safety and Efficacy of Clopidogrel for Cerebral Infarction Treatment | Phase 4 | Completed | 1110 | Sanofi-Aventis Administrative Office | 2006-09 – 2008-12 |
| [NCT01069302](https://clinicaltrials.gov/study/NCT01069302) | Clopidogrel High Dose Evaluation for the Patient With Coronary Artery Disease in Japan | Phase 4 | Completed | 106 | Division of Cardiology, Kyoto University Hospital | 2010-02 – 2011-12 |
| [NCT01732822](https://clinicaltrials.gov/study/NCT01732822) | A Study Comparing Cardiovascular Effects of Ticagrelor and Clopidogrel in Patients With Peripheral Artery Disease | Phase 3 | Completed | 13885 | Research Site | 2012-12-04 – 2016-09-26 |
| [NCT02164864](https://clinicaltrials.gov/study/NCT02164864) | Evaluation of Dual Therapy With Dabigatran vs. Triple Therapy With Warfarin in Patients With AF That Undergo a PCI With Stenting (REDUAL-PCI) | Phase 3 | Completed | 2725 | Japanese Red Cross Nagoya Daini Hospital • Hirosaki University Hospital • Chiba University Hospital ほか 35 施設 | 2014-07-22 – 2017-06-05 |
| [NCT00821834](https://clinicaltrials.gov/study/NCT00821834) | Safety Evaluation of Clopidogrel Sulfate in Patients With Stable Angina/Old Myocardial Infarction to Whom Percutaneous Coronary Intervention is Being… | Phase 3 | Completed | 1003 | Sanofi-Aventis Administrative Office | 2008-12 – 2010-08 |
| [NCT01294462](https://clinicaltrials.gov/study/NCT01294462) | Study to Assess Safety and Efficacy of Ticagrelor (AZD6140) Versus Clopidogrel in Asian/Japanese Patients With Non-ST or ST Elevation Acute Coronary S… | Phase 3 | Completed | 801 | Research Site | 2011-02 – 2012-07 |
| [NCT00325390](https://clinicaltrials.gov/study/NCT00325390) | Efficacy and Safety in Patients With Acute Coronary Syndrome Without ST-Segment Elevation | Phase 3 | Completed | 800 | Sanofi-Aventis | 2004-07 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 16 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-clopidogrel-1 -->

## 日本市販情報

件数と状態はクイック概要と下表のとおりです。

<!-- review:begin jp-lic-20261201s-clopidogrel-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本ではクロピドグレルは市販されており、有効な承認が20件あります。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-clopidogrel-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620003469 | プラビックス錠７５ｍｇ | 有効 |
| 622435501 | クロピドグレル錠２５ｍｇ「科研」 | 有効 |
| 622435601 | クロピドグレル錠７５ｍｇ「科研」 | 有効 |
| 622641801 | クロピドグレル錠７５ｍｇ「フェルゼン」 | 有効 |
| 622420301 | クロピドグレル錠７５ｍｇ「明治」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-clopidogrel-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Clopidogrel のデータには医薬品コードが 20 件あり、うち有効が 19 件、薬価基準から削除済みが 1 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠２５ｍｇ「科研」 | 1 |
| 規格・剤形 | 錠７５ｍｇ「フェルゼン」 | 1 |
| 規格・剤形 | 錠２５ｍｇ「ケミファ」 | 1 |
| 規格・剤形 | 錠７５ｍｇ「科研」 | 1 |
| 規格・剤形 | 錠２５ｍｇ「サンド」 | 1 |
| 規格・剤形 | 錠７５ｍｇ「日新」 | 1 |
| 規格・剤形 | 錠 | 1 |
| 規格・剤形 | 錠２５ｍｇ「トーワ」 | 1 |
| 規格・剤形 | ほか 11 種類 | 11 |
| 単剤／配合剤 | 単剤 | 19 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 19 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-clopidogrel-1 -->

## 安全性に関する考慮事項

- **禁忌に関連する疾患**：急性肝不全、肝炎、血液凝固障害、外傷、血小板減少性紫斑病、活動性消化性潰瘍、頭蓋内出血（添付文書の記載ではありません）。
- **薬物相互作用（主なもの）**：
  - 重大 (Major)：ラベプラゾール、オメプラゾール、エソメプラゾール、ピオグリタゾン、ロペラミド、レパグリニド
  - 中等度 (Moderate)：アセチルサリチル酸、モルヒネ、ブプロピオン、シメチジン、クラリスロマイシン、ランソプラゾール、パントプラゾールなど
  - 軽微 (Minor)：デクスランソプラゾール、グリメピリド

  合計 100 件の相互作用が確認されています。特にプロトンポンプ阻害薬との併用（CYP2C19 を介した活性代謝物生成への影響）と、抗血小板薬・NSAIDs との併用による出血リスクに注意が必要です。

添付文書上の警告・禁忌については、添付文書を参照してください。

## 結論と次のステップ

**決定：Proceed with Guardrails**

**理由：**
- 片頭痛（特に PFO や右左シャント合併例、ASD 閉鎖術後）に対して、複数の RCT（CANOA 試験など）と Phase 2〜4 の臨床試験があり、一定のエビデンスがあります。ただし結果は一貫せず、対象集団も限定的です。
- 脳幹性前兆を伴う片頭痛（予測順位 1 位）は、直接的なエビデンスがなく研究課題の段階です。変形性関節症、腱炎、関節リウマチなど、順位 3 位以降の候補は機序的根拠が乏しく、保留が妥当です。

**進める場合に必要なもの：**
- PFO・右左シャント合併の片頭痛に絞った、十分な規模のランダム化比較試験の結果確認（NCT05546320、NCT02938182 の結果、BMJ 2026 の RCT の詳細評価）
- 詳細な作用機序データ（MOA）の補充
- 添付文書（PMDA）の警告・禁忌情報の取得と安全性スクリーニング
- 出血リスクと PPI 等との薬物相互作用に関する管理計画

<!-- review:begin jp-lic-20261106-clopidogrel-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「出血リスクと PPI 等との薬物相互作用に関する管理計画／日本での承認が全件整理済みであるため、供給・承認状況の再確認」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-clopidogrel-1 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本での承認が全件整理済みであるため、供給・承認状況の再確認」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Plavix (clopidogrel) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de8b0b67-eb25-4684-83b5-7ad785314227) |
| 2026-12-01 | 「日本ではクロピドグレルは市販されており、有効な承認が20件あります。」→件数と状態はクイック概要と下表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：抗凝固薬、血小板凝集抑制薬、P2Y12阻害薬→虚血性脳血管障害（心原性脳塞栓症を除く）後の再発抑制、経皮的冠動脈形成術（PCI… | 訂正 | [添付文書（効能または効果）：プラビックス錠25mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00051398）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00051398)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：抗凝固薬、血小板凝集抑制薬、P2Y12阻害薬→虚血性脳血管障害後の再発抑制、PCIが適用される虚血性心疾患、末梢動脈疾患におけ… | 訂正 | [添付文書（効能または効果）：プラビックス錠25mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00051398）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00051398)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 19 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 12 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：プラビックス

**販売名（規格別）**：クロピドグレル硫酸塩25mg錠、クロピドグレル錠25mg、クロピドグレル錠50mg、クロピドグレル錠75mg、プラビックス錠25mg、プラビックス錠75mg
<!-- brand-names:end -->

