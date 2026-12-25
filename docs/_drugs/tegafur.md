---
layout: default
title: Tegafur
parent: モデル予測のみ
nav_order: 297
evidence_level: L5
indication_count: 8
monitor_inn: "Tegafur"
predicted_indications: ["cecum villous adenoma", "cecum neuroendocrine tumor G1", "lipoma of colon", "cecal disease", "colon leiomyoma", "benign neoplasm of cecum", "colonic lymphangioma", "cavernous hemangioma of colon"]
last_modified_at: 2026-12-01
description: "Tegafur：予測新適応症はCecum villous adenoma（エビデンスレベル L5）。薬価基準の品目：6 件（現在収載 6 件）"
---

# Tegafur
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **8** 件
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

## Tegafur: Cecum villous adenoma
{: .text-alpha }

## 一言要約

テガフールは経口フッ化ピリミジン系の抗がん薬（5-FU のプロドラッグ）で、元々胃癌の治療に使用されていました。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | テガフール単剤の収載品目はなく、配合剤のみ。テガフール・ギメラシル・オテラシルカリウム配合剤：胃癌、結腸・直腸癌、頭頸部癌、非小細胞肺癌、手術不能又は再発乳癌、膵癌、胆道癌など／テガフール・ウラシル配合剤：頭頸部癌、胃癌、結腸・直腸癌、肝臓癌、胆のう・胆管癌、膵臓癌、肺癌、乳癌、膀胱癌、前立腺癌、子宮頸癌 |
| 予測新規適応症 | Cecum villous adenoma |
| TxGNN 予測スコア | 0.9986 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 6 件／全 6 件） |
| 承認番号数 | 6 件（有効 6 件） |
| 推奨決定 | Proceed with Guardrails |

<!-- review:begin jp-lic-20261201n-tegafur-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（ティーエスワン配合カプセルT20、ユーエフティ配合カプセルT100）の効能又は効果は「テガフール単剤の収載品目はなく、配合剤のみ。テガフール・ギメラシル・オテラシルカリウム配合剤：胃癌、結腸・直腸癌、頭頸部癌、非小細胞肺癌、手術不能又は再発乳癌、膵癌、胆道癌など／テガフール・ウラシル配合剤：頭頸部癌、胃癌、結腸・直腸癌、肝臓癌、胆のう・胆管癌、膵臓癌、肺癌、乳癌、膀胱癌、前立腺癌、子宮頸癌」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ティーエスワン配合カプセルT20 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00057369、2025年1月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00057369)；[添付文書（効能又は効果）：ユーエフティ配合カプセルT100 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00057368、2025年1月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00057368)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-tegafur-1 -->

## この予測が妥当である理由

ChEMBL（EMBL-EBI）に登録されている Tegafur の作用機序（非公式訳）：「RNA阻害薬;チミジル酸合成酵素阻害薬;DNA阻害薬」。英語原文："RNA inhibitor; Thymidylate synthase inhibitor; DNA inhibitor"（[ChEMBL CHEMBL20883 (tegafur): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL20883)、CC BY-SA 3.0、参照日 2026-11-19）。既知の薬理情報によると、テガフールは主に CYP2A6 で活性化される経口 5-FU プロドラッグです。代謝物がチミジル酸合成酵素を阻害し、RNA/DNA にも取り込まれます。なお、この説明はテガフールの既知の薬理に基づく推定です。

胃癌と大腸腫瘍はどちらも消化管の腺癌で、5-FU 系の治療が標準的な基盤となっています。そのため、機序的に大腸腫瘍にも適用できる可能性があります。

実際に、テガフール・ウラシル配合剤（UFT）や S-1 を用いた大腸癌の術後補助化学療法の大規模試験が多数行われています。ただし、これらは配合剤による試験であり、テガフール単剤の試験ではありません。

## 臨床試験エビデンス

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT00392899](https://clinicaltrials.gov/study/NCT00392899) | Phase 3 | 完了 | 2025 | 根治切除後 Stage II 結腸癌における UFT 補助化学療法と経過観察の比較 |
| [NCT00378716](https://clinicaltrials.gov/study/NCT00378716) | Phase 3 | 完了 | 1608 | Stage II/III 結腸癌における UFT+LV と 5-FU+LV の比較 |
| [NCT00660894](https://clinicaltrials.gov/study/NCT00660894) | Phase 3 | 完了 | 1535 | Stage III 結腸癌における UFT+LV と S-1 の比較（遺伝子発現による予測因子も検討） |
| [NCT03448549](https://clinicaltrials.gov/study/NCT03448549) | Phase 3 | 不明 | 1191 | Stage III 大腸癌における SOX と XELOX の補助化学療法の比較 |
| [NCT00152230](https://clinicaltrials.gov/study/NCT00152230) | Phase 3 | 完了 | 900 | Dukes C 大腸癌における術後 UFT と手術単独の比較 (NSAS-CC) |
| [NCT00385970](https://clinicaltrials.gov/study/NCT00385970) | Phase 3 | 不明 | 380 | Stage IIB/III 大腸癌における UFT+PSK と UFT+LV の比較 |
| [NCT00209742](https://clinicaltrials.gov/study/NCT00209742) | Phase 3 | 不明 | 340 | Stage III 大腸癌における UFT+LV など 3 種の術後療法の比較 |
| [NCT00905047](https://clinicaltrials.gov/study/NCT00905047) | Phase 3 | 完了 | 89 | 進行・転移大腸癌におけるカペシタビンと UFT+フォリン酸の患者選好クロスオーバー比較 |
| [NCT01225744](https://clinicaltrials.gov/study/NCT01225744) | Phase 2 | 完了 | 47 | 転移性大腸癌の一次治療におけるセツキシマブ・イリノテカン・オキサリプラチン・UFT 併用 |
| [NCT00974389](https://clinicaltrials.gov/study/NCT00974389) | Phase 2 | 不明 | 40 | 前治療後の切除不能・再発大腸癌における S-1 + ベバシズマブ |

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [31917122](https://pubmed.ncbi.nlm.nih.gov/31917122/) | 2020 | RCT (Phase III) | Clin Colorectal Cancer | 高リスク Stage III 結腸癌で SOX と UFT/LV を比較した優越性試験 (ACTS-CC 02) |
| [33714860](https://pubmed.ncbi.nlm.nih.gov/33714860/) | 2021 | Cohort（RCT の追跡解析） | ESMO Open | ACTS-CC 02 の 5 年生存更新。SOX は DFS で UFT/LV に優越せず |
| [17952521](https://pubmed.ncbi.nlm.nih.gov/17952521/) | 2007 | Meta-analysis | Surg Today | UFT 術後補助化学療法の臨床エビデンスと作用機序。無作為化試験で生存利益を示唆 |
| [10089948](https://pubmed.ncbi.nlm.nih.gov/10089948/) | 1999 | Meta-analysis | Jpn J Clin Oncol | 根治切除後大腸癌における経口フッ化ピリミジン補助療法の個別患者データ解析 |
| [15108041](https://pubmed.ncbi.nlm.nih.gov/15108041/) | 2004 | RCT | Int J Clin Oncol | OK-432 と経口ピリミジン（HCFU、UFT）の組み合わせによる補助療法の比較 |
| [33950962](https://pubmed.ncbi.nlm.nih.gov/33950962/) | 2021 | Cohort + Meta-analysis | Medicine | 台湾の全国コホートで Stage II/III 結腸癌の UFT と 5-FU を比較 |
| [36676634](https://pubmed.ncbi.nlm.nih.gov/36676634/) | 2022 | Cohort | Medicina | Stage IIA 結腸癌に対する術後 UFT の有益性（台湾コホート） |
| [25209093](https://pubmed.ncbi.nlm.nih.gov/25209093/) | 2014 | Review | Clin Colorectal Cancer | 転移性大腸癌に対するアジア向けガイドライン適応のコンセンサス |
| [16111469](https://pubmed.ncbi.nlm.nih.gov/16111469/) | 2005 | Review | Expert Rev Anticancer Ther | 結腸癌の病期別化学療法の選択肢 |
| [11320674](https://pubmed.ncbi.nlm.nih.gov/11320674/) | 2001 | Case report | Cancer Chemother Pharmacol | 転移性結腸癌の UFT 治療中に生じた溶血性貧血の報告 |

<!-- review:begin jp-lt-20261225-tegafur-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Tegafur を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT00660894](https://clinicaltrials.gov/study/NCT00660894) | Tegafur-Uracil and Leucovorin or S-1 in Treating Patients With Stage III Colon Cancer That Has Been Completely Removed by Surgery | Phase 3 | Completed | 1535 | Tokyo Medical and Dental University | 2008-04 – 2015-07 |
| [NCT00152191](https://clinicaltrials.gov/study/NCT00152191) | A Randomized Controlled Study of Postoperative Adjuvant Therapy of Uracil-tegafur (UFT) Compared With Cyclophosphamide/Methotrexate/5-fluorouracil (CM… | Phase 3 | Completed | 1300 | National Cancer Center | 1996-10 – 2008-01 |
| [NCT00152230](https://clinicaltrials.gov/study/NCT00152230) | A Randomized Controlled Study of Postoperative Adjuvant Chemotherapy of Uracil- Tegafur (UFT) Compared With Surgery Alone (NSAS-CC) | Phase 3 | Completed | 900 | National Cancer Center Hospital East | 1996-10 – 2008-02 |
| [NCT03006705](https://clinicaltrials.gov/study/NCT03006705) | Study of Adjuvant ONO-4538 With Resected Gastric Cancer | Phase 3 | Completed | 800 | Aichi Clinical Site1 • Aichi Clinical Site2 • Chiba Clinical Site ほか 36 施設 | 2017-01-31 – 2023-03-31 |
| [NCT06109779](https://clinicaltrials.gov/study/NCT06109779) | Rilvegostomig + Chemotherapy as Adjuvant Therapy for Biliary Tract Cancer After Resection (ARTEMIDE-Biliary01) | Phase 3 | Active Not Recruiting | 760 | Research Site | 2023-12-04 – 2030-05-03 |
| [NCT00152178](https://clinicaltrials.gov/study/NCT00152178) | The Comparative Trial of UFT + TAM With CMF + TAM in Adjuvant Therapy for Breast Cancer (CUBC) | Phase 3 | Completed | 680 | Osaka Medical Center for Cancer and Cardiovascular Diseases | 1996-07 – 2008-08 |
| [NCT02746796](https://clinicaltrials.gov/study/NCT02746796) | Study of ONO-4538 in Gastric Cancer | Phase 2/3 | Completed | 680 | Aichi Clinical Site • Aomori Clinical Site • Chiba Clinical Site ほか 61 施設 | 2016-03 – 2022-11-17 |
| [NCT00152243](https://clinicaltrials.gov/study/NCT00152243) | A Randomized Controlled Study of Postoperative Adjuvant Chemotherapy of Uracil- Tegafur (UFT) Compared With Surgery Alone (NSAS-GC) | Phase 3 | Completed | 500 | Cancer Institute Hospital, Japanese Foundation for Cancer Research | 1997-06 – 2007-08 |
| [NCT00336947](https://clinicaltrials.gov/study/NCT00336947) | S-1 or Tegafur-Uracil in Treating Patients With Previously Treated Stage III or Stage IV Head and Neck Cancer | Phase 3 | Unknown | 500 | Aichi Cancer Center • Fujita Health University • Akita University Hospital ほか 45 施設 | 2006-04 |
| [NCT00687843](https://clinicaltrials.gov/study/NCT00687843) | Study of TS-1 or TS-1 + PSK for Gastric Cancer Patients | Phase 3 | Unknown | 480 | Tokyo Metropolitan Cancer and Infectious Disease Center Komagome Hospital | 2008-06 – 2016-03 |
| [NCT00385970](https://clinicaltrials.gov/study/NCT00385970) | A Phase III Trial Comparing UFT+PSK to UFT+LV in Stage IIB, III Colorectal Cancer | Phase 3 | Unknown | 380 | Osaka University Hospital | 2006-03 – 2015-04 |
| [NCT01082510](https://clinicaltrials.gov/study/NCT01082510) | Study of the Efficacy of Maintenance Therapy Using Uracil-tegafur (UFT) or Bacille Calmette-Guerin (BCG) for the Prevention of Recurrences of Superfic… | Phase 3 | Unknown | 288 | Department of Urology, Teikyo University Hospital | 2010-01 – 2019-12 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 19 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-tegafur-1 -->

## 日本市販情報

件数と状態はクイック概要と下表のとおりです。承認適応症（配合剤の添付文書の効能又は効果）はクイック概要に記載しています。

<!-- review:begin jp-lic-20261201s-tegafur-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本国内で販売されており、6件の承認すべてが有効です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-tegafur-1 -->

<!-- review:begin jp-lic-20261201n-tegafur-3 -->

> **確認による訂正（2026-12-01）**：元の記載は「承認適応症のテキストデータもありません。」でした。訂正：本薬の添付文書には効能又は効果があり、クイック概要の既存適応症に記載しました（jp-lic-20261201n-tegafur-1）。「承認適応症のテキストデータもありません。」は本サイトのデータに適応症の欄がないことを前提にした記述でした（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ティーエスワン配合カプセルT20 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00057369、2025年1月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00057369)；[添付文書（効能又は効果）：ユーエフティ配合カプセルT100 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00057368、2025年1月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00057368)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-tegafur-3 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620009353 | ティーエスワン配合顆粒Ｔ２０ ２０ｍｇ（テガフール相当量） | 有効 |
| 620009354 | ティーエスワン配合顆粒Ｔ２５ ２５ｍｇ（テガフール相当量） | 有効 |
| 621929901 | ユーエフティＥ配合顆粒Ｔ１００ １００ｍｇ（テガフール相当量） | 有効 |
| 620915001 | ユーエフティ配合カプセルＴ１００ １００ｍｇ（テガフール相当量） | 有効 |
| 621930001 | ユーエフティＥ配合顆粒Ｔ１５０ １５０ｍｇ（テガフール相当量） | 有効 |

上表はデータ上の 6 件のうち 5 件です。

<!-- licenses:end -->

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 従来型細胞毒性薬（フッ化ピリミジン系、5-FU プロドラッグ） |
| 骨髄抑制リスク | 中程度（経口フッ化ピリミジン系の一般的な特性に基づく推定。UFT は比較的毒性が軽いとされる） |
| 催吐性分類 | 低〜中程度（薬物カテゴリに基づく推定） |
| モニタリング項目 | CBC（分画含む）、肝腎機能、電解質。UFT 治療中の溶血性貧血の症例報告もあり、貧血の経過にも注意 |
| 取り扱い防護 | 細胞毒性薬取り扱い規程に従う必要あり |

詳細は添付文書の警告および注意事項を参照してください。

<!-- review:begin jp-lf-20261225-tegafur-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Tegafur のデータには医薬品コードが 6 件あり、うち有効が 6 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 顆粒Ｔ２０ ２０ｍｇ（テガフール相当量） | 1 |
| 規格・剤形 | 顆粒Ｔ２５ ２５ｍｇ（テガフール相当量） | 1 |
| 規格・剤形 | 顆粒Ｔ１００ １００ｍｇ（テガフール相当量） | 1 |
| 規格・剤形 | カプセルＴ１００ １００ｍｇ（テガフール相当量） | 1 |
| 規格・剤形 | 顆粒Ｔ１５０ １５０ｍｇ（テガフール相当量） | 1 |
| 規格・剤形 | 顆粒Ｔ２００ ２００ｍｇ（テガフール相当量） | 1 |
| 単剤／配合剤 | 配合剤 | 6 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 6 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-tegafur-1 -->

## 安全性に関する考慮事項

安全性情報については添付文書を参照してください。

## 結論と次のステップ

**決定：Proceed with Guardrails**

**理由：**
結腸直腸癌に対し、UFT や S-1 などテガフール含有レジメンの完了した Phase 3 RCT が複数あり、エビデンスレベルは L1 です。ただし、これらは配合剤での試験であり、テガフール単剤の試験ではありません。

<!-- review:begin jp-lic-20261106-tegafur-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「ただし、これらは配合剤での試験であり、テガフール単剤の試験ではありません。また、日本の承認は全て取消済みで、添付文書の安全性情報も取得できていません。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-tegafur-1 -->

**進める場合に必要なもの：**
- 添付文書の警告・禁忌の取得と、安全性スクリーニングの実施（現時点で最優先の不足データ）
- DrugBank などからの詳細な作用機序データ (MOA) の補充
- 特定集団（高齢者、腎機能低下者など）の安全性モニタリング計画

<!-- review:begin jp-lic-20261106-tegafur-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「単剤か配合剤か、既存の承認状況（取消済み）を踏まえた開発形態の整理／特定集団（高齢者、腎機能低下者など）の安全性モニタリング計画」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-tegafur-2 -->

なお、予測順位 2 位以下（盲腸の絨毛腺腫、盲腸神経内分泌腫瘍 G1、結腸脂肪腫など）は、モデル予測のみか間接的な症例報告のみで、機序的な裏付けも弱いため、現時点では Hold が妥当です。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「また、日本の承認は全て取消済みで、添付文書の安全性情報も取得できていません」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「単剤か配合剤か、既存の承認状況（取消済み）を踏まえた開発形態の整理」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を ChEMBL データベースの抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え（2026-11-20 改訂、旧版は記録に保存） | [ChEMBL CHEMBL20883 (tegafur): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL20883) |
| 2026-12-01 | 「日本国内で販売されており、6件の承認すべてが有効です。」→件数と状態はクイック概要と下表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→テガフール単剤の収載品目はなく、配合剤のみ。テガフール・ギメラシル・オテラシルカリウム配合… | 訂正 | [添付文書（効能又は効果）：ティーエスワン配合カプセルT20 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00057369、2025年1月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00057369)；[添付文書（効能又は効果）：ユーエフティ配合カプセルT100 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00057368、2025年1月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00057368)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 正文：「承認適応症のテキストデータもありません。」→「承認適応症（配合剤の添付文書の効能又は効果）はクイック概要に」 | 訂正 | [添付文書（効能又は効果）：ティーエスワン配合カプセルT20 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00057369、2025年1月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00057369)；[添付文書（効能又は効果）：ユーエフティ配合カプセルT100 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00057368、2025年1月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00057368)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 6 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 12 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**配合剤（この成分を含む）**：エスエーワン配合OD錠T20 20mg(テガフール相当量)、エスエーワン配合OD錠T25 25mg(テガフール相当量)、エスエーワン配合カプセルT20 20mg(テガフール相当量)、エスエーワン配合カプセルT25 25mg(テガフール相当量)、エスワンタイホウ配合OD錠T20 20mg(テガフール相当量)、エスワンタイホウ配合OD錠T25 25mg(テガフール相当量)、エヌケーエスワン配合OD錠T20 20mg(テガフール相当量)、エヌケーエスワン配合OD錠T25 25mg(テガフール相当量)、エヌケーエスワン配合カプセルT20 20mg(テガフール相当量)、エヌケーエスワン配合カプセルT25 25mg(テガフール相当量)、ティーエスワン配合OD錠T20 20mg(テガフール相当量)、ティーエスワン配合OD錠T20 20mg(テガフール量)、ティーエスワン配合OD錠T25 25mg(テガフール相当量)、ティーエスワン配合OD錠T25 25mg(テガフール量)、ティーエスワン配合カプセルT20 20mg(テガフール相当量)、ティーエスワン配合カプセルT20 20mg(テガフール量)、ティーエスワン配合カプセルT25 25mg(テガフール相当量)、ティーエスワン配合カプセルT25 25mg(テガフール量)、ティーエスワン配合顆粒T20 20mg(テガフール相当量)、ティーエスワン配合顆粒T25 25mg(テガフール相当量)、テガフール・ギメラシル・オテラシルカリウムT25カプセル 25、テガフール・ギメラシル・オテラシルカリウムT25口腔内崩壊錠、ユーエフティE配合顆粒T100 100mg(テガフール相当量)、ユーエフティE配合顆粒T150 150mg(テガフール相当量)、ユーエフティE配合顆粒T200 200mg(テガフール相当量)、ユーエフティ配合カプセルT100 100mg(テガフール相当量)
<!-- brand-names:end -->

