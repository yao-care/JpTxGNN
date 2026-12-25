---
layout: default
title: Montelukast
parent: 中エビデンスレベル
nav_order: 214
evidence_level: L3
indication_count: 2
last_modified_at: 2026-12-01
monitor_inn: "Montelukast"
predicted_indications: ["bronchitis", "atopic eczema"]
description: "Montelukast：予測新適応症は気管支炎 (bronchitis)（エビデンスレベル L3）。薬価基準の品目：21 件以上"
---

# Montelukast
{: .fs-9 }

エビデンスレベル: **L3** | 予測適応症: **2** 件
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

## Montelukast: 気管支炎 (bronchitis)
{: .text-alpha }

## 一言要約

モンテルカストはロイコトリエン受容体拮抗薬で、日本では気管支喘息とアレルギー性鼻炎の治療に使われてきました。
TxGNN モデルは**気管支炎 (Bronchitis)** に有効である可能性を予測しており、**17 件の臨床試験**と **20 編の文献**が関連しています。ただし、試験の多くは対象が気管支炎ではなく**細気管支炎**や**閉塞性細気管支炎**で、効果の結果も一致していません。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 気管支喘息／アレルギー性鼻炎（錠剤） |
| 予測新規適応症 | 気管支炎 (bronchitis) |
| TxGNN 予測スコア | 0.9995 |
| エビデンスレベル | L3 |
| 日本市販状況 | 販売中（有効な承認 16 件以上） |
| 承認番号数 | 21 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-montelukast-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（シングレア細粒4mg、モンテルカスト錠5mg「KM」）の効能又は効果は「気管支喘息／アレルギー性鼻炎（錠剤）」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：シングレア細粒4mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00053562、2023年4月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00053562)；[添付文書（効能又は効果）：モンテルカスト錠5mg「KM」 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00066329、2024年5月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00066329)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-montelukast-1 -->

## この予測が妥当である理由

米国 FDA が承認した Montelukast の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「システイニルロイコトリエン（LTC 4、LTD 4、LTE 4）はアラキドン酸代謝産物であり、肥満細胞及び好酸球を含む様々な細胞から放出される。これらのエイコサノイドはシステイニルロイコトリエン（CysLT）受容体に結合する。[…] モンテルカストは経口活性を有する化合物であり、CysLT 1受容体に（プロスタノイド受容体、コリン受容体又はβアドレナリン受容体等の、他の薬理学的に重要な気道受容体よりも優先的に）高い親和性及び選択性で結合する。」英語原文："The cysteinyl leukotrienes (LTC 4, LTD 4, LTE 4 ) are products of arachidonic acid metabolism and are released from various cells, including mast cells and eosinophils. These eicosanoids bind to cysteinyl leukotriene (CysLT) receptors. […] Montelukast is an orally active compound that binds with high affinity and selectivity to the CysLT 1 receptor (in preference to other pharmacologically important airway receptors, such as the prostanoid, cholinergic, or β-adrenergic receptor)."（[DailyMed: Singulair (montelukast sodium) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=482dcc92-b47f-4ea6-854a-f5ac2aea7842)、版 2025-04-30、参照日 2026-11-19）。既知の情報によると、モンテルカストはシステイニルロイコトリエン1型 (CysLT1) 受容体を選択的に遮断します。これにより、ロイコトリエン性の気管支収縮、粘液分泌、好酸球浸潤を抑えると考えられます。この機序は、すでに承認されている喘息への効果の根拠でもあります。

気管支喘息と気管支炎は、どちらも下気道の炎症性疾患です。CysLT1 の遮断でウイルス感染後の喘鳴や気道炎症を和らげられる可能性があり、予測には機序上の整合性があります。

一方で、臨床エビデンスの中心は気管支炎そのものではありません。乳幼児の細気管支炎、造血幹細胞移植後や肺移植後の閉塞性細気管支炎、非喘息性好酸球性気管支炎が主な対象です。効果の結果は一貫していません。

## 臨床試験エビデンス

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT00076973](https://clinicaltrials.gov/study/NCT00076973) | Phase 3 | 完了 | 1125 | 3〜24 か月児の RSV 細気管支炎における呼吸器症状への 2 用量の効果をプラセボと比較する二重盲検試験（結果の記載なし） |
| [NCT00863317](https://clinicaltrials.gov/study/NCT00863317) | 該当なし | 完了 | 141 | 初回細気管支炎の乳児で、モンテルカスト連日投与が急性期の罹病期間に与える効果を検証する二重盲検プラセボ対照試験 |
| [NCT01370187](https://clinicaltrials.gov/study/NCT01370187) | 該当なし | 完了 | 146 | 3〜12 か月児の急性細気管支炎と、その後のウイルス性喘鳴に対する効果を評価 |
| [NCT00524693](https://clinicaltrials.gov/study/NCT00524693) | 該当なし | 完了 | 51 | 急性 RSV 細気管支炎で、臨床経過とサイトカインプロファイルへの影響を二重盲検プラセボ対照で評価 |
| [NCT00394069](https://clinicaltrials.gov/study/NCT00394069) | Phase 2 | 完了 | 14 | 3〜6 か月の細気管支炎児で、顆粒剤を連日投与したときの予備的な安全性・血漿中濃度を評価 |
| [NCT04613180](https://clinicaltrials.gov/study/NCT04613180) | Phase 4 | 不明 | 100 | 小児の再発性閉塞性気管支炎の治療・予防におけるモンテルカストの有効性を評価 |
| [NCT01121016](https://clinicaltrials.gov/study/NCT01121016) | Phase 4 | 不明 | 63 | 非喘息性好酸球性気管支炎で、吸入ブデソニドへのモンテルカスト上乗せが咳と気道好酸球増多に与える効果を検証 |
| [NCT00656058](https://clinicaltrials.gov/study/NCT00656058) | Phase 2 | 完了 | 25 | 幹細胞移植後の閉塞性細気管支炎に対するモンテルカストの多施設 Phase 2 試験 |
| [NCT01307462](https://clinicaltrials.gov/study/NCT01307462) | Phase 2 | 完了 | 36 | 移植後の閉塞性細気管支炎に対するフルチカゾン、アジスロマイシン、モンテルカスト併用 (FAM) の効果を検証 |
| [NCT01211509](https://clinicaltrials.gov/study/NCT01211509) | Phase 4 | 完了 | 30 | 肺移植後の閉塞性細気管支炎症候群 (BOS) の進行抑制を検証する二重盲検プラセボ対照試験 |

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [24118637](https://pubmed.ncbi.nlm.nih.gov/24118637/) | 2014 | メタアナリシス | Pediatr Allergy Immunol | 細気管支炎後の喘鳴の予防に対するモンテルカストの有効性を系統的に評価 |
| [25773054](https://pubmed.ncbi.nlm.nih.gov/25773054/) | 2015 | システマティックレビュー | Cochrane Database Syst Rev | 乳幼児の細気管支炎に対するロイコトリエン阻害薬のレビュー。ロイコトリエン経路は病態に関与するとされる |
| [25563311](https://pubmed.ncbi.nlm.nih.gov/25563311/) | 2015 | 臨床研究 | Chin Med J | 非喘息性好酸球性気管支炎で、ブデソニドへのモンテルカスト上乗せが気道炎症、咳、QOL に与える効果を評価 |
| [38504551](https://pubmed.ncbi.nlm.nih.gov/38504551/) | 2024 | Review | Ther Adv Respir Dis | 肺移植・造血幹細胞移植後の閉塞性細気管支炎症候群に対するモンテルカストの治療可能性と機序を総説 |
| [29704475](https://pubmed.ncbi.nlm.nih.gov/29704475/) | 2018 | 専門家パネル報告 | Chest | 小児の急性ウイルス性細気管支炎後の慢性咳嗽に対する介入（喘息治療薬を含む）を系統的に検討 |
| [38485149](https://pubmed.ncbi.nlm.nih.gov/38485149/) | 2024 | ガイドライン (Review) | Eur Respir J | ERS/EBMT による成人の肺慢性 GVHD の治療ガイドライン |
| [40926299](https://pubmed.ncbi.nlm.nih.gov/40926299/) | 2025 | コンセンサス | Br J Haematol | 台湾における肺慢性 GVHD（特に BOS）の診断・管理に関する合意声明 |
| [40702225](https://pubmed.ncbi.nlm.nih.gov/40702225/) | 2025 | 基礎・総説 | Lung | 好酸球性気管支炎の咳過敏性に肥満細胞が関与する可能性を論じる |
| [28545478](https://pubmed.ncbi.nlm.nih.gov/28545478/) | 2017 | 動物実験 | J Cardiothorac Surg | ラットの移植関連閉塞性細気管支炎における LTB4 とモンテルカストの役割を検討 |
| [14766663](https://pubmed.ncbi.nlm.nih.gov/14766663/) | 2004 | コメンタリー | Am J Respir Crit Care Med | RSV 細気管支炎におけるモンテルカストについての論評 |

<!-- review:begin jp-lt-20261225-montelukast-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Montelukast を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT05405166](https://clinicaltrials.gov/study/NCT05405166) | SC Versus IV Isatuximab in Combination With Pomalidomide and Dexamethasone in RRMM | Phase 3 | Active Not Recruiting | 531 | Investigational Site Number : 3920001 • Investigational Site Number : 3920007 • Investigational Site Number : 3920005 ほか 7 施設 | 2022-06-23 – 2027-10-22 |
| [NCT04270409](https://clinicaltrials.gov/study/NCT04270409) | Isatuximab in Combination With Lenalidomide and Dexamethasone in High-risk Smoldering Multiple Myeloma | Phase 3 | Active Not Recruiting | 337 | Investigational Site Number :3920002 • Investigational Site Number :3920006 • Investigational Site Number :3920008 ほか 4 施設 | 2020-06-16 – 2033-10-21 |
| [NCT01951898](https://clinicaltrials.gov/study/NCT01951898) | Effects of Montelukast on Airway Regulatory T Cells in Asthma | Phase 2/3 | Unknown | 15 | Kurume University School of Medicine | 2012-06 – 2015-05 |
| [NCT01437735](https://clinicaltrials.gov/study/NCT01437735) | Dose Finding Study for QAW039 in Asthma | Phase 2 | Completed | 1043 | Novartis Investigative Site | 2011-08 – 2013-11 |
| [NCT01147744](https://clinicaltrials.gov/study/NCT01147744) | Dose Ranging Study Evaluating the Efficacy and Safety of GSK2190915 Administered Once Daily | Phase 2 | Completed | 700 | GSK Investigational Site | 2010-06-28 – 2011-10-06 |
| [NCT05704049](https://clinicaltrials.gov/study/NCT05704049) | A Study to Investigate Subcutaneous Isatuximab in Combination With Carfilzomib and Dexamethasone in Adult Participants With Relapsed and/or Refractory… | Phase 2 | Active Not Recruiting | 118 | Investigational Site Number : 3920001 • Investigational Site Number : 3920002 | 2023-04-05 – 2028-05-12 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 6 件のうち 6 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-montelukast-1 -->

## 日本市販情報

件数と状態はクイック概要と下表のとおりです。以下は主な承認です。

<!-- review:begin jp-lic-20261201s-montelukast-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本のモンテルカストの承認 20 件は、いずれも有効です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-montelukast-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620005823 | シングレア細粒４ｍｇ | 有効 |
| 622531901 | モンテルカスト錠１０ｍｇ「ＳＮ」 | 有効 |
| 622539901 | モンテルカスト細粒４ｍｇ「タカタ」 | 有効 |
| 622511101 | モンテルカスト錠１０ｍｇ「ＤＳＥＰ」 | 薬価削除（2026-09-30、後継コード 622616800） |
| 622544601 | モンテルカストＯＤ錠５ｍｇ「トーワ」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-montelukast-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Montelukast のデータには医薬品コードが 21 件あり、うち有効が 16 件、薬価基準から削除済みが 5 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠１０ｍｇ「トーワ」 | 2 |
| 規格・剤形 | 錠 | 2 |
| 規格・剤形 | 錠１０ｍｇ「ＳＮ」 | 1 |
| 規格・剤形 | 細粒４ｍｇ「タカタ」 | 1 |
| 規格・剤形 | 錠５ｍｇ「ＳＮ」 | 1 |
| 規格・剤形 | 錠１０ｍｇ「ＪＧ」 | 1 |
| 規格・剤形 | 細粒４ｍｇ「サワイ」 | 1 |
| 規格・剤形 | 錠５ｍｇ「トーワ」 | 1 |
| 規格・剤形 | ほか 6 種類 | 6 |
| 単剤／配合剤 | 単剤 | 16 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 16 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-montelukast-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：相互作用の検索結果は 100 件でした。中等度の相互作用として、デキサメタゾン、メトロニダゾール、ミコナゾール、ナテグリニド、ニチシノン、トログリタゾンが挙げられています。
- **知識グラフ上の禁忌関連疾患**：不安障害、神経症、気分変調症、不安、好酸球増多症候群、皮膚血管炎が挙げられています。これは添付文書の記載ではなく、予測の根拠でもありません。
- **神経精神系の有害事象**：文献では、米国 FDA が 2020 年に精神面の副作用について boxed warning を出したことが言及されています。系統的レビューやコホート研究で、神経精神系の有害事象が検討されています。
- 警告・禁忌の添付文書記載は取得できていないため、添付文書で確認してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 気管支炎そのものを対象とした試験は少なく、エビデンスの中心は細気管支炎や移植後の閉塞性細気管支炎で、効果の結果も一致していません。
- 添付文書の警告・禁忌が確認できていません。

<!-- review:begin jp-lic-20261201s-montelukast-2 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では有効な承認が 20 件あり、添付文書の警告・禁忌も確認できていません。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-montelukast-2 -->

**進める場合に必要なもの：**
- 気管支炎（急性・慢性・好酸球性など病型を明確にしたもの）を対象とした RCT の追加、または既存試験の結果の精査
- PMDA 添付文書の警告・禁忌・神経精神系リスクの確認
- 日本での承認状況と供給状況の確認
- 詳細な作用機序データの補完
- 参考として、同じ薬物の予測のうち、気管支喘息（L1）とアトピー性湿疹（L2）はエビデンスが強いため、優先度の再検討が考えられます。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Singulair (montelukast sodium) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=482dcc92-b47f-4ea6-854a-f5ac2aea7842) |
| 2026-12-01 | 「日本のモンテルカストの承認 20 件は、いずれも有効です。」→件数と状態はクイック概要と下表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 「- 日本では有効な承認が 20 件あり、添付文書の警告・禁忌も確認できていま…」→- 添付文書の警告・禁忌が確認できていません。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→気管支喘息／アレルギー性鼻炎（錠剤）… | 訂正 | [添付文書（効能又は効果）：シングレア細粒4mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00053562、2023年4月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00053562)；[添付文書（効能又は効果）：モンテルカスト錠5mg「KM」 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00066329、2024年5月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00066329)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 16 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 6 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：キプレス、シングレア

**販売名（規格別）**：キプレスOD錠10mg、キプレスチュアブル錠5mg、キプレス細粒4mg、キプレス錠10mg、キプレス錠5mg、シングレアOD錠10mg、シングレアチュアブル錠5mg、シングレア細粒4mg、シングレア錠10mg、シングレア錠5mg、モンテルカストOD錠10mg、モンテルカストOD錠5mg、モンテルカストチュアブル錠5mg、モンテルカストナトリウム10mg口腔内崩壊錠、モンテルカストナトリウム10mg錠、モンテルカストナトリウム4mg細粒、モンテルカストナトリウム5mgチュアブル錠、モンテルカストナトリウム5mg錠、モンテルカスト細粒4mg、モンテルカスト錠10mg、モンテルカスト錠5mg
<!-- brand-names:end -->

