---
layout: default
title: Azathioprine
parent: モデル予測のみ
nav_order: 35
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
description: "Azathioprine：予測新適応症はコロボーマ性小眼球症-根幹肢異形成症候群 (colobomatous microphthalmia-rhizomelic dysplasi…（エビデンスレベル L5）。既存適応症：臓器移植における拒絶反応、ステロイド依存性のクローン病・潰瘍性大腸炎、顕微鏡的多発血管炎、多発血管炎性肉芽腫症、全身性エリテマトーデス…"
monitor_inn: "Azathioprine"
predicted_indications: ["colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachydactyly-syndactyly syndrome", "WHIM syndrome", "granulomatous disease, chronic, autosomal recessive, 5", "osteoarthritis", "granulomatous disease with defect in neutrophil chemotaxis", "acromesomelic dysplasia, Hunter-Thompson type"]
---

# Azathioprine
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

## アザチオプリン：臓器移植・自己免疫疾患から コロボーマ性小眼球症-根幹肢異形成症候群へ
{: .text-alpha }

## 一言要約

アザチオプリンは免疫抑制薬（核酸合成阻害薬）で、元々は臓器移植の拒絶反応や、クローン病・潰瘍性大腸炎・血管炎・全身性エリテマトーデスなどの自己免疫疾患の治療に使用されていました。
TxGNN モデルは**コロボーマ性小眼球症-根幹肢異形成症候群 (colobomatous microphthalmia-rhizomelic dysplasia syndrome)** に有効である可能性を予測しています。ただし、この疾患に関する**臨床試験は 0 件、文献も 0 編**で、予測を裏付ける実際の研究はありません。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 臓器移植における拒絶反応、ステロイド依存性のクローン病・潰瘍性大腸炎、顕微鏡的多発血管炎、多発血管炎性肉芽腫症、全身性エリテマトーデス、自己免疫性肝炎 ほか |
| 予測新規適応症 | コロボーマ性小眼球症-根幹肢異形成症候群 (colobomatous microphthalmia-rhizomelic dysplasia syndrome) |
| TxGNN 予測スコア | 1.0000 |
| エビデンスレベル | L5（モデル予測のみ） |
| 日本市販状況 | 販売中（有効な承認 3 件／全 3 件） |
| 承認番号数 | 3 件（有効 3 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

ChEMBL（EMBL-EBI）に登録されている Azathioprine の作用機序（非公式訳）：「アミドホスホリボシルトランスフェラーゼ阻害薬；DNA阻害薬」。英語原文："Amidophosphoribosyltransferase inhibitor; DNA inhibitor"（[ChEMBL CHEMBL1542 (azathioprine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1542)、CC BY-SA 3.0、参照日 2026-11-19）。既知の情報によると、アザチオプリンは 6-メルカプトプリンを経てチオグアニンヌクレオチドに変換され、プリン合成を阻害して免疫細胞の増殖を抑える免疫抑制薬です。臓器移植や自己免疫疾患では、この作用が有効性の根拠になっています。

一方、この予測疾患は眼と骨格に生じる先天性の発生異常で、免疫が関与する機序は知られていません。そのため、アザチオプリンのプリン合成阻害や免疫抑制がこの疾患を標的にするという妥当な機序的関連は見出せませんでした。このスコアは TxGNN モデル（深層学習）が出したもので、モデルが学習した関連疾患間の類似性を反映している可能性があり、生物学的な証拠ではありません。臨床的にも機序的にも裏付けがありません。スコアが高くても、妥当性が支持されたとは言えません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

<!-- review:begin jp-lic-20261106-azathioprine-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「3 件の承認はいずれも失効しており、現在有効な単剤・配合剤の承認はありません。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-azathioprine-1 -->

<!-- review:begin jp-lt-20261225-azathioprine-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Azathioprine を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT02994927](https://clinicaltrials.gov/study/NCT02994927) | A Phase 3 Clinical Trial of CCX168 (Avacopan) in Patients With ANCA-Associated Vasculitis | Phase 3 | Completed | 331 | Clinical Trial Site | 2017-03-15 – 2019-11-01 |
| [NCT01697267](https://clinicaltrials.gov/study/NCT01697267) | Rituximab Vasculitis Maintenance Study | Phase 3 | Completed | 188 | Okayama University • Chiba University • Kitano Hospital ほか 4 施設 | 2013-04 – 2019-11-21 |
| [NCT04660539](https://clinicaltrials.gov/study/NCT04660539) | A Study to Evaluate the Safety and Efficacy of Satralizumab in Participants With Neuromyelitis Optica Spectrum Disorder (NMOSD) | Phase 3 | Completed | 119 | Kyushu University Hospital • Tohoku University Hospital • Niigata University Medical & Dental Hospital ほか 4 施設 | 2021-03-02 – 2024-05-28 |
| [NCT02332356](https://clinicaltrials.gov/study/NCT02332356) | Therapeutic Optimization Study Based on MR Enterocolonography in Patients With Crohn's Disease | Phase 3 | Unknown | 100 | Gastroenterology and Hepatology, Tokyo Medical and Dental UNIV | 2014-09 – 2024-03 |
| [NCT02939573](https://clinicaltrials.gov/study/NCT02939573) | A Randomized Multicenter Study for Isolated Skin Vasculitis | Phase 2 | Recruiting | 90 | Tohoku Medical and Pharmaceutical University Hospital | 2017-01-01 – 2028-12-31 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 5 件のうち 5 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-azathioprine-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620006560 | イムラン錠５０ｍｇ | 有効 |
| 613990075 | アザチオプリン錠 ５０ｍｇ | 有効 |
| 620004279 | アザニン錠５０ｍｇ | 有効 |

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-azathioprine-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Azathioprine のデータには医薬品コードが 3 件あり、うち有効が 3 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠５０ｍｇ | 2 |
| 規格・剤形 | 錠 ５０ｍｇ | 1 |
| 単剤／配合剤 | 単剤 | 3 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 3 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-azathioprine-1 -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連疾患**（添付文書の記載ではなく、TxGNN ナレッジグラフの薬物-疾患関係に基づく）：膵炎、血小板減少症、貧血（大球性貧血を含む）、腎機能障害、感染症（真菌感染症、皮膚糸状菌症を含む）、リンパ腫（原発性中枢神経系リンパ腫、リンパ肉腫、肝脾T細胞リンパ腫を含む）、肝静脈血栓症、バッド・キアリ症候群
- **薬物相互作用**（100 件を検出。主なもの）：
  - 中等度：メサラジン、バルサラジド、オルサラジン、スルファサラジン
  - 軽度：酢酸亜鉛、グルコン酸亜鉛、硫酸亜鉛

警告・禁忌の詳細は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 予測疾患に関する臨床試験・文献が一切なく、機序的にも免疫抑制との関連が見出せないため、モデル予測のみの L5 です。
- 骨髄抑制や感染リスクを伴う薬を、根拠なく先天性疾患に使う利点は見込めません。

**進める場合に必要なもの：**
- 疾患の病態と、アザチオプリンの作用（プリン合成阻害・T 細胞抑制）との機序的関連を示す前臨床データ
- 詳細な作用機序データ（MOA）の補充
- 添付文書（警告・禁忌）の取得による安全性評価

<!-- review:begin jp-lic-20261106-azathioprine-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「添付文書（警告・禁忌）の取得による安全性評価／日本での承認が全て失効している点の確認」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-azathioprine-2 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「3 件の承認はいずれも失効しており、現在有効な単剤・配合剤の承認はありません」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「日本での承認が全て失効している点の確認」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を ChEMBL データベースの抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え（2026-11-20 改訂、旧版は記録に保存） | [ChEMBL CHEMBL1542 (azathioprine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1542) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 3 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 5 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：アザニン、イムラン

**販売名（規格別）**：アザチオプリン錠 50mg、アザニン錠50mg、イムラン錠50mg
<!-- brand-names:end -->

