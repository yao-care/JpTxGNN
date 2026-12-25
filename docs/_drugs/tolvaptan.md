---
layout: default
title: Tolvaptan
parent: モデル予測のみ
nav_order: 314
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-08
monitor_inn: "tolvaptan"
predicted_indications: ["renal-hepatic-pancreatic dysplasia", "karyomegalic interstitial nephritis", "thoracic malformation", "Joubert syndrome with renal defect", "adult familial nephronophthisis-spastic quadriparesia syndrome", "Ambras type hypertrichosis universalis congenita", "hypertrichosis (disease)", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature"]
description: "Tolvaptan：予測新適応症はRenal-hepatic-pancreatic dysplasia（エビデンスレベル L5）。薬価基準の品目：28 件以上"
---

# Tolvaptan
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **9** 件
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

## Tolvaptan: Renal-hepatic-pancreatic dysplasia
{: .text-alpha }

## 一言要約

トルバプタンはバソプレシン V2 受容体拮抗薬で、日本では元々抗利尿ホルモン不適合分泌症候群（SIADH）に関連する適応で使用されていました。
TxGNN モデルは**多発性嚢胞腎 3 型（多発性嚢胞肝を伴う場合を含む）**に有効である可能性を予測しており、この方向性を支持する文献が **19 編**あります（うち 2 編は大規模 RCT：TEMPO 3:4 関連と後期 ADPKD 試験）。登録された臨床試験はありません。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | ループ利尿薬等の他の利尿薬で効果不十分な心不全及び肝硬変における体液貯留／抗利尿ホルモン不適合分泌症候群（SIADH）における低ナトリウム血症の改善／常染色体優性多発性のう胞腎の進行抑制（製剤により異なる） |
| 予測新規適応症 | Renal-hepatic-pancreatic dysplasia |
| TxGNN 予測スコア | 0.9998 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 28 件以上） |
| 承認番号数 | 28 件以上 |
| 推奨決定 | Proceed with Guardrails |

<!-- review:begin jp-lic-20261201n-tolvaptan-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（サムスカOD錠7.5mg）の効能又は効果は「ループ利尿薬等の他の利尿薬で効果不十分な心不全及び肝硬変における体液貯留／抗利尿ホルモン不適合分泌症候群（SIADH）における低ナトリウム血症の改善／常染色体優性多発性のう胞腎の進行抑制（製剤により異なる）」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：サムスカOD錠7.5mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00069388、2025年12月 改訂（再審査結果）（第6版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00069388)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-tolvaptan-1 -->

## この予測が妥当である理由

米国 FDA が承認した Tolvaptan の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「トルバプタンは選択的バソプレシンV2受容体拮抗薬であり、V2受容体に対する親和性は天然のアルギニンバソプレシン(AVP)の1.8倍である。トルバプタンのV2受容体に対する親和性は、V1a受容体に対する親和性の29倍である。」英語原文："Tolvaptan is a selective vasopressin V 2 -receptor antagonist with an affinity for the V 2 -receptor that is 1.8 times that of native arginine vasopressin (AVP). Tolvaptan affinity for the V 2 -receptor is 29 times that for the V 1a -receptor."（[DailyMed: Jynarque (tolvaptan) prescribing information, Otsuka America Pharmaceutical, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3febc0a1-9e5a-4ce0-843d-210f21d862c4)、版 2026-09-30、参照日 2026-11-19）。ただし、既知の情報によると、トルバプタンは集合管細胞のバソプレシン V2 受容体を遮断し、細胞内 cAMP を低下させます。これにより嚢胞液の分泌と嚢胞の増大が抑えられると考えられています。

既存適応症（SIADH）は V2 受容体を介した水代謝の異常です。多発性嚢胞腎でも、同じ V2 受容体–cAMP 経路が嚢胞形成を促します。そのため機序的に適用可能です。

ただし注意点があります。第 3 相 RCT（TEMPO 3:4、REPRISE）の対象は主に PKD1/PKD2 型の ADPKD 全般です。今回予測された PKD3 型（GANAB 関連）に特化した試験ではありません。そのため、エビデンスは外挿であり、L2 と保守的に評価しています。

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [23121377](https://pubmed.ncbi.nlm.nih.gov/23121377/) | 2012 | RCT | N Engl J Med | ADPKD 患者でのトルバプタン（V2 受容体拮抗薬が嚢胞増大と腎機能低下を抑制するという前臨床知見に基づく試験） |
| [29105594](https://pubmed.ncbi.nlm.nih.gov/29105594/) | 2017 | RCT | N Engl J Med | 後期 ADPKD でのトルバプタンの有効性と安全性。早期試験では腎容積増大と eGFR 低下を抑制した一方、肝酵素・ビリルビン上昇が増加 |
| [39356039](https://pubmed.ncbi.nlm.nih.gov/39356039/) | 2024 | Meta-analysis | Cochrane Database Syst Rev | ADPKD の進行抑制を目的とした介入のシステマティックレビュー |
| [41771281](https://pubmed.ncbi.nlm.nih.gov/41771281/) | 2026 | Review | Lancet | ADPKD の総説。トルバプタンは疾患修飾療法として強いエビデンスがあり、腎不全高リスク群での早期使用を支持 |
| [40126492](https://pubmed.ncbi.nlm.nih.gov/40126492/) | 2025 | Review | JAMA | ADPKD の総説（最も頻度の高い遺伝性腎疾患） |
| [35487607](https://pubmed.ncbi.nlm.nih.gov/35487607/) | 2022 | Review | Clin Liver Dis | 多発性嚢胞腎／肝疾患。ADPKD でのトルバプタンは腎機能低下と嚢胞増大を遅らせうる |
| [40844441](https://pubmed.ncbi.nlm.nih.gov/40844441/) | 2025 | Review | Am J Kidney Dis | ADPKD のコアカリキュラム。リスクに応じた疾患修飾療法を推奨 |
| [40268755](https://pubmed.ncbi.nlm.nih.gov/40268755/) | 2025 | Review | Renal Failure | ADPKD の遺伝学・臨床の最新動向 |
| [40726372](https://pubmed.ncbi.nlm.nih.gov/40726372/) | 2025 | Review | Curr Opin Nephrol Hypertens | トルバプタン以降の新規治療。トルバプタンは病勢進行を標的とする FDA 承認の唯一の治療 |
| [32392574](https://pubmed.ncbi.nlm.nih.gov/32392574/) | 2021 | 研究 | Pediatr Res | 急速進行する青年・若年成人の ADPKD でのトルバプタン使用 |

<!-- review:begin jp-lt-20261225-tolvaptan-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Tolvaptan を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT01439009](https://clinicaltrials.gov/study/NCT01439009) | Effect of Tolvaptan on Mid- to Long-term Prognosis of Heart Failure Patients | Phase 4 | Completed | 100 | Chube Region • Chushikoku Region • Hokkaido Region ほか 5 施設 | 2011-09 – 2014-03 |
| [NCT00428948](https://clinicaltrials.gov/study/NCT00428948) | Tolvaptan Phase 3 Efficacy and Safety Study in Autosomal Dominant Polycystic Kidney Disease (ADPKD) | Phase 3 | Completed | 1445 | Fujita Health University Hospital • Hokkaido University Hospital • Tokai University Hospital ほか 27 施設 | 2007-01 – 2012-01 |
| [NCT03772041](https://clinicaltrials.gov/study/NCT03772041) | Efficacy and Safety Trial of OPC-61815 Injection Compared With Tolvaptan 15-mg Tablet in Patients With Congestive Heart Failure | Phase 3 | Completed | 294 | Saiseikai Kumamoto Hospital | 2019-01-16 – 2020-07-29 |
| [NCT01280721](https://clinicaltrials.gov/study/NCT01280721) | A Study to Investigate the Long-term Safety and Efficacy of Tolvaptan in Patients With Autosomal Dominant Polycystic Kidney Disease (ADPKD) [Extension… | Phase 3 | Completed | 135 | Chubu Region • Chugoku Region • Hokkaido Region ほか 4 施設 | 2010-11 – 2014-08 |
| [NCT00462670](https://clinicaltrials.gov/study/NCT00462670) | A Double-blind, Placebo-controlled Study of OPC-41061 in the Treatment of Cardiac Edema (Congestive Heart Failure) | Phase 3 | Completed | 110 | Chubu Region • Chugoku Region • Hokkaido Region ほか 5 施設 | 2007-04 – 2008-10 |
| [NCT03255226](https://clinicaltrials.gov/study/NCT03255226) | Efficacy, Safety, Pharmacokinetics, and Pharmacodynamics Study of Tolvaptan in Pediatric Congestive Heart Failure (CHF) Patients With Volume Overload | Phase 3 | Completed | 60 | Kanto Region | 2018-03-07 – 2021-07-15 |
| [NCT00544869](https://clinicaltrials.gov/study/NCT00544869) | A Study of OPC-41061 in Subjects With Cardiac-induced Edema (Congestive Heart Failure) | Phase 3 | Completed | 52 | Chubu Region • Hokkaido Region • Kanto Region ほか 3 施設 | 2007-10 – 2009-02 |
| [NCT00525265](https://clinicaltrials.gov/study/NCT00525265) | A Clinical Pharmacological Study of OPC-41061 in the Treatment of Cardiac Edema (Congestive Heart Failure) | Phase 3 | Completed | 20 | Kanto Region • Kyushu Region | 2007-09 – 2009-01 |
| [NCT03048747](https://clinicaltrials.gov/study/NCT03048747) | A Multicenter Trial to Investigate the Efficacy and Safety of Tolvaptan in Patients With Hyponatremia in SIADH | Phase 3 | Completed | 16 | Chubu Region • Chugoku Region • Kanto Region ほか 3 施設 | 2017-03-02 – 2019-03-19 |
| [NCT02331680](https://clinicaltrials.gov/study/NCT02331680) | A Trial to Investigate the Efficacy and Safety of Orally Administered Tolvaptan (OPC-41061) in Patients With Chronic Renal Failure Undergoing Hemodial… | Phase 2 | Completed | 124 | Kanto • Kinki • Kyushu ほか 1 施設 | 2014-12 – 2016-05 |
| [NCT00234104](https://clinicaltrials.gov/study/NCT00234104) | A Dose-finding Study of OPC-41061 in Treatment of Cardiac Edema (Congestive Heart Failure) | Phase 2 | Completed | 122 | Otsuka Pharmaceutical Co., Ltd. | 2004-08 – 2006-01 |
| [NCT02729662](https://clinicaltrials.gov/study/NCT02729662) | Efficacy of Tolvaptan on ADPKD Patients | N/A | Unknown | 118 | Kyorin University Hospital | 2016-10-01 – 2021-09-30 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 13 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-tolvaptan-1 -->

## 日本市販情報

主な承認は以下のとおりです。

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622694301 | サムスカＯＤ錠７．５ｍｇ | 有効 |
| 622694401 | サムスカＯＤ錠１５ｍｇ | 有効 |
| 622537701 | サムスカ顆粒１％ | 有効 |
| 622925901 | トルバプタン顆粒１％「サワイ」 | 有効 |
| 622913201 | トルバプタン顆粒１％「トーワ」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-tolvaptan-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Tolvaptan のデータには医薬品コードが 28 件あり、うち有効が 28 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠７．５ｍｇ「オーツカ」 | 1 |
| 規格・剤形 | 錠３．７５ｍｇ「ニプロ」 | 1 |
| 規格・剤形 | 顆粒１％「サワイ」 | 1 |
| 規格・剤形 | 錠１５ｍｇ「オーツカ」 | 1 |
| 規格・剤形 | 錠７．５ｍｇ（選） | 1 |
| 規格・剤形 | 錠１５ｍｇ「ニプロ」 | 1 |
| 規格・剤形 | 錠７．５ｍｇ「ＴＥ」 | 1 |
| 規格・剤形 | 錠７．５ｍｇ「ニプロ」 | 1 |
| 規格・剤形 | ほか 20 種類 | 20 |
| 単剤／配合剤 | 単剤 | 28 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 28 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-tolvaptan-1 -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連疾患**（添付文書の記載ではありません）：肝不全、肝硬変、物質乱用・依存、活動性消化性潰瘍、脱髄疾患
- **薬物相互作用**（合計 100 件の相互作用が検出されました。主なもの）：
  - **重大（Major）**：クラリスロマイシン
  - **中等度（Moderate）**：アプレピタント、デキサメタゾン、エンパグリフロジン、ロペラミド、ミコナゾール、ナルトレキソン、リファキシミン、各種カリウム製剤（クエン酸カリウム、塩化カリウムなど）
- **肝障害リスク**：上記の ADPKD 試験で、トルバプタンにより肝酵素・ビリルビン上昇が増加したと報告されています。肝機能のモニタリングが重要です。

添付文書の警告・禁忌の詳細は今回のデータに含まれていないため、PMDA の添付文書で確認してください。

## 結論と次のステップ

**決定：Proceed with Guardrails**

**理由：**
ADPKD に対しては大規模な第 3 相 RCT があり、トルバプタンの有効性は確立しています。一方、今回予測された PKD3 型（GANAB 関連）に特化した試験はありません。また、肝障害リスクが知られているため、条件付きで進めることを推奨します。

<!-- review:begin jp-lic-20261106-tolvaptan-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「一方、今回予測された PKD3 型（GANAB 関連）に特化した試験はなく、日本の有効な承認も現在ありません。」でした。削除：承認・収載の件数または状態の記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-tolvaptan-1 -->

**進める場合に必要なもの：**
- PMDA 添付文書の警告・禁忌の取得と解析（現在は未取得で、安全性評価の前提となるブロッキング項目）
- 詳細な作用機序データ（DrugBank からの取得）
- PKD3 型（GANAB 関連）患者での有効性を示す、またはサブグループ解析可能なデータ
- 肝機能の定期モニタリング計画と、併用禁忌・注意薬（特にクラリスロマイシンなど CYP3A 阻害薬）の管理方針

## 補足：その他の予測適応症

次位以降の予測は、エビデンスが乏しいため、いずれも Hold です。

| 順位 | 予測適応症 | エビデンスレベル | 推奨 | 備考 |
|------|-----------|----------------|------|------|
| 2 | 腎・肝・膵異形成 | L5 | Hold | 線毛病であり V2/cAMP 経路との理論的関連はあるが、予測のみ |
| 3 | 巨核性間質性腎炎 | L5 | Hold | 機序的関連が明確でない |
| 4 | 胸郭奇形 | L4 | Hold | 新生児の心不全に伴う乳び胸の症例報告のみ。基礎の奇形には作用しない |
| 5 | 腎欠損を伴う Joubert 症候群 | L4 | Hold | 腎線毛病の総説のみで、トルバプタンの臨床データなし |
| 6 | 成人型家族性ネフロン癆–痙性四肢麻痺症候群 | L5 | Hold | 神経症状には効果が期待できない |
| 7〜10 | 多毛症関連、歯・歯周奇形症候群、Dandy-Walker 奇形を主徴とする症候群 | L5 | Hold | 妥当な機序的関連が確認できない |

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「なく、日本の有効な承認も現在」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Jynarque (tolvaptan) prescribing information, Otsuka America Pharmaceutical, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3febc0a1-9e5a-4ce0-843d-210f21d862c4) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→ループ利尿薬等の他の利尿薬で効果不十分な心不全及び肝硬変における体液貯留／抗利尿ホルモン不… | 訂正 | [添付文書（効能又は効果）：サムスカOD錠7.5mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00069388、2025年12月 改訂（再審査結果）（第6版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00069388)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 28 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 12 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：サムスカ

**販売名（規格別）**：サムスカOD錠15mg、サムスカOD錠7.5mg、サムスカ顆粒1%、トルバプタンOD錠15mg、トルバプタンOD錠3.75mg、トルバプタンOD錠7.5mg、トルバプタン顆粒1%
<!-- brand-names:end -->

