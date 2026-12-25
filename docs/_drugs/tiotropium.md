---
layout: default
title: Tiotropium
parent: モデル予測のみ
nav_order: 308
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-01
monitor_inn: "Tiotropium"
predicted_indications: ["respiratory malformation", "Rienhoff syndrome", "hyperlucent lung", "tracheal stenosis"]
description: "Tiotropium：予測新適応症はRespiratory malformation（エビデンスレベル L5）。薬価基準の品目：3 件（現在収載 3 件）"
---

# Tiotropium
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **4** 件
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

## Tiotropium: Respiratory malformation
{: .text-alpha }

## 一言要約

チオトロピウムは長時間作用型の抗コリン薬（吸入）で、元々気管支炎、喘息、肺気腫などの治療に使用されていました。
ただし、この適応症は既存の適応症と重なっており、新規の再利用というより既知の効果の確認にあたります。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 慢性閉塞性肺疾患（慢性気管支炎、肺気腫）、気管支喘息の気道閉塞性障害に基づく諸症状の緩解（1.25μgレスピマットは気管支喘息のみ） |
| 予測新規適応症 | Respiratory malformation |
| TxGNN 予測スコア | 0.9995 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 3 件／全 3 件） |
| 承認番号数 | 3 件（有効 3 件） |
| 推奨決定 | Proceed with Guardrails |

<!-- review:begin jp-lic-20261201n-tiotropium-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（スピリーバ1.25μgレスピマット60吸入）の効能又は効果は「慢性閉塞性肺疾患（慢性気管支炎、肺気腫）、気管支喘息の気道閉塞性障害に基づく諸症状の緩解（1.25μgレスピマットは気管支喘息のみ）」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：スピリーバ1.25μgレスピマット60吸入 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00066476、2026年10月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00066476)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-tiotropium-1 -->

## この予測が妥当である理由

米国 FDA が承認した Tiotropium の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「チオトロピウムは長時間作用型の抗ムスカリン薬であり、しばしば抗コリン薬とも呼ばれる。チオトロピウムはムスカリン受容体のサブタイプM 1～M 5に対して同程度の親和性を有する。気道においては、平滑筋のM 3受容体を阻害することにより薬理作用を示し、気管支拡張をもたらす。」英語原文："Tiotropium is a long-acting, antimuscarinic agent, which is often referred to as an anticholinergic. It has similar affinity to the subtypes of muscarinic receptors, M 1 to M 5. In the airways, it exhibits pharmacological effects through inhibition of M 3 -receptors at the smooth muscle leading to bronchodilation."（[DailyMed: Spiriva Handihaler (tiotropium bromide) prescribing information, Boehringer Ingelheim Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=820839ef-e53d-47e8-a3b9-d911ff92e6a9)、版 2025-11-10、参照日 2026-11-19）。一般的な薬理学の知見では、チオトロピウムは長時間作用型ムスカリン拮抗薬（LAMA）です。気道平滑筋の M3 受容体を遮断して持続的な気管支拡張をもたらし、コリン作動性の気管支収縮tone を弱めます。文献でも、M3 受容体からの解離が遅く、1 日 1 回の投与が可能であることが報告されています。

既存適応症（気管支炎、喘息、肺気腫）はいずれも気道閉塞を伴う疾患で、閉塞性肺疾患と病態が大きく重なります。そのため機序的には自然な適用です。

なお、今回の予測は既存適応症の範囲内にあるため、真の意味での新規再利用シグナルではありません。

## 臨床試験エビデンス

閉塞性肺疾患について、関連性の高い試験を示します（最大 10 件）。

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT01431274](https://clinicaltrials.gov/study/NCT01431274) | Phase 3 | 完了 | 2624 | COPD に対する、チオトロピウム＋オロダテロール配合剤の 52 週間の有効性・安全性を単剤と比較 |
| [NCT00240435](https://clinicaltrials.gov/study/NCT00240435) | Phase 3 | 完了 | 491 | COPD でレスピマット 2 用量をプラセボおよびイプラトロピウムと比較（気管支拡張効果と安全性） |
| [NCT00877383](https://clinicaltrials.gov/study/NCT00877383) | Phase 3 | 完了 | 1142 | 中等症〜重症 COPD でインダカテロール併用とチオトロピウム単独を 12 週間比較 |
| [NCT00157235](https://clinicaltrials.gov/study/NCT00157235) | Phase 3 | 完了 | 234 | 呼吸リハビリ中の COPD 患者で運動耐容能への影響をプラセボと比較 |
| [NCT00144326](https://clinicaltrials.gov/study/NCT00144326) | Phase 3 | 完了 | 250 | COPD で 12 週間、日常の身体活動量への影響をプラセボと比較 |
| [NCT02172443](https://clinicaltrials.gov/study/NCT02172443) | Phase 3 | 完了 | 50 | COPD でチオトロピウムカプセルとイプラトロピウム MDI を比較（小規模） |
| [NCT01316380](https://clinicaltrials.gov/study/NCT01316380) | Phase 3 | 完了 | 465 | 軽症持続型喘息で 12 週間、プラセボと比較 |
| [NCT00772538](https://clinicaltrials.gov/study/NCT00772538) | Phase 3 | 完了 | 459 | 重症持続型喘息で、通常治療への上乗せとして 48 週間プラセボと比較 |
| [NCT04780984](https://clinicaltrials.gov/study/NCT04780984) | Phase 2 | 完了 | 116 | COPD での吸入液の用量設定、薬力学・相対バイオアベイラビリティ・安全性の検討 |
| [NCT04999930](https://clinicaltrials.gov/study/NCT04999930) | 該当なし | 完了 | 100 | COPD でレスピマットのスペーサー（エアロチャンバー）使用の有無による有効性・満足度の比較 |

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [28877027](https://pubmed.ncbi.nlm.nih.gov/28877027/) | 2017 | RCT | N Engl J Med | 軽症〜中等症 COPD でのチオトロピウム長期使用による肺機能改善と低下抑制を検証 |
| [29779416](https://pubmed.ncbi.nlm.nih.gov/29779416/) | 2018 | RCT | Am J Respir Crit Care Med | 長期トリプル療法からインダカテロール/グリコピロニウムへの de-escalation を検討（SUNSET 試験） |
| [16844726](https://pubmed.ncbi.nlm.nih.gov/16844726/) | 2006 | Meta-analysis | Thorax | 安定期 COPD に対するチオトロピウムの有効性を臨床イベント、症状、肺機能、有害事象から評価 |
| [25046211](https://pubmed.ncbi.nlm.nih.gov/25046211/) | 2014 | Systematic review | Cochrane Database Syst Rev | COPD でチオトロピウムとプラセボを比較（ソフトミスト吸入器の新規試験を含む更新） |
| [32727455](https://pubmed.ncbi.nlm.nih.gov/32727455/) | 2020 | Review | Respir Res | COPD におけるチオトロピウムの臨床開発のレビュー。LAMA 単剤が GOLD B・C・D 群の初期治療として推奨 |
| [12010082](https://pubmed.ncbi.nlm.nih.gov/12010082/) | 2002 | Review | Drugs | M1/M2/M3 受容体拮抗薬で、M3 からの解離が遅く 1 日 1 回投与が可能。COPD で肺機能を改善 |
| [31119643](https://pubmed.ncbi.nlm.nih.gov/31119643/) | 2019 | Review | Drugs | チオトロピウム/オロダテロール配合剤の COPD 維持療法に関するレビュー |
| [23728670](https://pubmed.ncbi.nlm.nih.gov/23728670/) | 2013 | Systematic review | Cochrane Database Syst Rev | COPD で吸入ステロイド/LABA 配合剤とチオトロピウムの相対的な効果と害を比較 |
| [21672999](https://pubmed.ncbi.nlm.nih.gov/21672999/) | 2011 | Meta-analysis | BMJ | COPD でチオトロピウムのミスト吸入器長期使用と死亡リスクの関連を検討 |
| [32274526](https://pubmed.ncbi.nlm.nih.gov/32274526/) | 2020 | Meta-analysis | Eur J Clin Pharmacol | COPD でチオトロピウム使用と心血管系有害事象リスクの関連を RCT のメタ解析で検討 |

<!-- review:begin jp-lt-20261225-tiotropium-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Tiotropium を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT01762800](https://clinicaltrials.gov/study/NCT01762800) | Evaluating the Control of COPD Symptoms in Patients Treated With Tiotropium Bromide 18mcg Once Daily Alone, ADOAIR 50/250mcg Twice Daily Alone or ADOA… | Phase 4 | Completed | 407 | GSK Investigational Site | 2013-02 – 2015-09 |
| [NCT01751113](https://clinicaltrials.gov/study/NCT01751113) | A 3 Way Cross-over Study Evaluating the Effects of ADOAIR Twice Daily Plus Tiotropium Bromide Once Daily Compared With the Individual Treatments of Ja… | Phase 4 | Completed | 53 | GSK Investigational Site | 2013-02 – 2013-11 |
| [NCT02296138](https://clinicaltrials.gov/study/NCT02296138) | Comparing the Efficacy of Tiotropium + Olodaterol (5/5 µg) Fixed Dose Combination (FDC) Over Tiotropium 5µg in Reducing Moderate to Severe Exacerbatio… | Phase 3 | Completed | 7903 | 1237.19.81072 Boehringer Ingelheim Investigational Site • 1237.19.81070 Boehringer Ingelheim Investigational Site • 1237.19.81073 Boehringer Ingelheim Investigational Site ほか 121 施設 | 2015-01-13 – 2017-03-29 |
| [NCT00144339](https://clinicaltrials.gov/study/NCT00144339) | Evaluation of the Long- Term Effects of Spiriva on Lung Function in COPD Patients | Phase 3 | Completed | 5993 | 205.235.1706 Juntendo University Hospital • 205.235.1705 Kameda Medical Center • 205.235.1713 Komaki City Hospital ほか 9 施設 | 2002-12 |
| [NCT01431274](https://clinicaltrials.gov/study/NCT01431274) | Tiotropium+Olodaterol Fixed Dose Combination (FDC) Versus Tiotropium and Olodaterol in Chronic Obstructive Pulmonary Disease (COPD) | Phase 3 | Completed | 2624 | 1237.5.81003 Boehringer Ingelheim Investigational Site • 1237.5.81001 Boehringer Ingelheim Investigational Site • 1237.5.81006 Boehringer Ingelheim Investigational Site ほか 42 施設 | 2011-09 – 2013-09 |
| [NCT01431287](https://clinicaltrials.gov/study/NCT01431287) | Tiotropium +Olodaterol Fixed Dose Combination (FDC) Versus Tiotropium and Olodaterol in Chronic Obstructive Pulmonary Disease (COPD) | Phase 3 | Completed | 2539 | 1237.6.81127 Boehringer Ingelheim Investigational Site • 1237.6.81123 Boehringer Ingelheim Investigational Site • 1237.6.81132 Boehringer Ingelheim Investigational Site ほか 40 施設 | 2011-09 – 2013-11 |
| [NCT01202188](https://clinicaltrials.gov/study/NCT01202188) | A Study to Assess the Efficacy, Safety and Tolerability of Once-daily (q.d.) QVA149 in Patients With Moderate to Severe Chronic Obstructive Pulmonary… | Phase 3 | Completed | 2144 | Novartis Investigative Site • Novartis Inverstigative Site | 2010-09 – 2012-03 |
| [NCT01172808](https://clinicaltrials.gov/study/NCT01172808) | Evaluation of Tiotropium 2.5 and 5 mcg Once Daily Delivered Via the Respimat® Inhaler Compared to Placebo and Salmeterol HydroFluoroAlkane (HFA) Meter… | Phase 3 | Completed | 1071 | 205.418.81018 Boehringer Ingelheim Investigational Site • 205.418.81030 Boehringer Ingelheim Investigational Site • 205.418.81001 Boehringer Ingelheim Investigational Site ほか 27 施設 | 2010-08 – 2012-11 |
| [NCT01172821](https://clinicaltrials.gov/study/NCT01172821) | Evaluation of Tiotropium 2.5 and 5 mcg Once Daily Delivered Via the Respimat® Inhaler Compared to Placebo and Salmeterol HydroFluoroAlkane (HFA) Meter… | Phase 3 | Completed | 1032 | 205.419.81085 Boehringer Ingelheim Investigational Site • 205.419.81062 Boehringer Ingelheim Investigational Site • 205.419.81073 Boehringer Ingelheim Investigational Site ほか 32 施設 | 2010-08 – 2012-11 |
| [NCT00772538](https://clinicaltrials.gov/study/NCT00772538) | Evaluation of Tiotropium 5 µg/Day Delivered Via the Respimat® Inhaler Over 48 Weeks in Patients With Severe Persistent Asthma on Top of Usual Care (St… | Phase 3 | Completed | 459 | 205.416.81007 Boehringer Ingelheim Investigational Site • 205.416.81004 Boehringer Ingelheim Investigational Site • 205.416.81006 Boehringer Ingelheim Investigational Site ほか 12 施設 | 2008-10 |
| [NCT00776984](https://clinicaltrials.gov/study/NCT00776984) | Evaluation of Tiotropium 5 µg/Day Delivered Via the Respimat® Inhaler Over 48 Weeks in Patients With Severe Persistent Asthma on Top of Usual Care (St… | Phase 3 | Completed | 453 | 205.417.81063 Boehringer Ingelheim Investigational Site • 205.417.81056 Boehringer Ingelheim Investigational Site • 205.417.81051 Boehringer Ingelheim Investigational Site ほか 13 施設 | 2008-10 |
| [NCT01340209](https://clinicaltrials.gov/study/NCT01340209) | Evaluation of Tiotropium 2.5 and 5 µg Once Daily Delivered Via the Respimat Inhaler Compared to Placebo in Patient With Moderate to Severe Persistent… | Phase 3 | Completed | 285 | 205.464.81020 Boehringer Ingelheim Investigational Site • 205.464.81031 Boehringer Ingelheim Investigational Site • 205.464.81029 Boehringer Ingelheim Investigational Site ほか 52 施設 | 2011-04 – 2013-04 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 19 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-tiotropium-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622507801 | スピリーバ１．２５μｇレスピマット６０吸入 ７５μｇ | 有効 |
| 621984201 | スピリーバ２．５μｇレスピマット６０吸入 １５０μｇ | 有効 |
| 620002421 | スピリーバ吸入用カプセル１８μｇ | 有効 |

<!-- licenses:end -->

<!-- review:begin jp-lic-20261201s-tiotropium-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「3 件の承認のうち 3 件が現在有効で、日本で販売されています。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-tiotropium-1 -->

<!-- review:begin jp-lf-20261225-tiotropium-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Tiotropium のデータには医薬品コードが 3 件あり、うち有効が 3 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 吸入 ７５μｇ | 1 |
| 規格・剤形 | 吸入 １５０μｇ | 1 |
| 規格・剤形 | カプセル１８μｇ | 1 |
| 単剤／配合剤 | 単剤 | 3 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 3 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-tiotropium-1 -->

## 安全性に関する考慮事項

- **禁忌（TxGNNモデル（ディープラーニング）が関連づけた疾患であり、添付文書の記載ではありません）**：前立腺肥大症、腎機能障害、閉塞隅角緑内障、膀胱頸部閉塞
- **薬物相互作用**：100 件の相互作用が検出されています。主なものは次のとおりです。
  - 他の抗コリン薬（Moderate）：ヒヨスチアミン、アトロピン、グリコピロニウム、クリジニウム、ジサイクロミン、トロスピウム、メペンゾラート、メスコポラミン、プロパンテリン、スコポラミンなど。抗コリン作用が重なる可能性があります。
  - その他（Moderate）：エルクサドリン、プルカロプリド、吸入ヒトインスリン（速効型）
  - シメチジン（Minor）

添付文書の警告・禁忌の詳細は、今回のデータには含まれていません。添付文書を参照してください。

## 結論と次のステップ

**決定：Proceed with Guardrails**

**理由：**
- COPD を含む閉塞性肺疾患について、完了した複数の Phase 3 RCT と、RCT・メタ解析・Cochrane レビューがあり、エビデンスは L1 に相当します。
- ただし、この適応症は既存適応症と重なる確認的な内容で、新規再利用ではありません。

<!-- review:begin jp-lic-20261106-tiotropium-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「ただし、この適応症は既存適応症と重なる確認的な内容で、新規再利用ではありません。日本での承認も取消済みで、作用機序と添付文書の安全性データも不足しています。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-tiotropium-1 -->

**進める場合に必要なもの：**
- 詳細な作用機序データ（MOA）の補完
- 日本の添付文書（警告・禁忌）の取得と確認
- 前立腺肥大症、緑内障、腎機能障害を持つ患者に対する安全性モニタリング計画

<!-- review:begin jp-lic-20261106-tiotropium-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「販売承認の取消理由の確認と、現在の供給状況の確認／前立腺肥大症、緑内障、腎機能障害を持つ患者に対する安全性モニタリング計画」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-tiotropium-2 -->

### 参考：その他の予測適応症

TxGNN のスコアはいずれも ≥ 0.99 ですが、以下は実質的な根拠が乏しい状況です。

| 予測適応症 | エビデンスレベル | 推奨 | 備考 |
|-----------|----------------|------|------|
| 慢性閉塞性肺疾患 | L1 | Proceed with Guardrails | 既存適応症の範囲内で確認的な内容 |
| 重症早期発症 COPD | L4 | Research Question | COPD のサブタイプで間接的な根拠のみ。試験なし |
| 呼吸器奇形 | L5 | Hold | 嚢胞性線維症の試験は関連が低く、機序の根拠なし |
| Rienhoff 症候群、代償性肺気腫、間質性肺気腫、過透過性肺、気管狭窄、CD8α鎖変異関連の呼吸器感染感受性 | L5 | Hold | TxGNN の予測のみで、試験・文献なし |

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本での承認も取消済みで、作用機序と添付文書の安全性データも不足しています」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「販売承認の取消理由の確認と、現在の供給状況の確認」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Spiriva Handihaler (tiotropium bromide) prescribing information, Boehringer Ingelheim Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=820839ef-e53d-47e8-a3b9-d911ff92e6a9) |
| 2026-12-01 | 「3 件の承認のうち 3 件が現在有効で、日本で販売されています。」→（削除） | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→慢性閉塞性肺疾患（慢性気管支炎、肺気腫）、気管支喘息の気道閉塞性障害に基づく諸症状の緩解（… | 訂正 | [添付文書（効能又は効果）：スピリーバ1.25μgレスピマット60吸入 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00066476、2026年10月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00066476)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 3 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 12 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：スピリーバ

**販売名（規格別）**：スピリーバ1.25μgレスピマット60吸入 75μg、スピリーバ2.5μgレスピマット60吸入 150μg、スピリーバ吸入用カプセル18μg
<!-- brand-names:end -->

