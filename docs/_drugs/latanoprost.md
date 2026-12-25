---
layout: default
title: Latanoprost
parent: モデル予測のみ
nav_order: 203
evidence_level: L5
indication_count: 9
monitor_inn: "Latanoprost"
predicted_indications: ["visceral calciphylaxis", "hypotrichosis simplex of the scalp", "venous thoracic outlet syndrome", "arterial thoracic outlet syndrome", "neurogenic thoracic outlet syndrome", "congenital hypotrichosis milia", "angiodysplasia of stomach", "blue toe syndrome", "lymphangiectasis"]
last_modified_at: 2026-12-01
description: "Latanoprost：予測新適応症は内臓カルシフィラキシス (visceral calciphylaxis)（エビデンスレベル L5）。薬価基準の品目：20 件以上"
---

# Latanoprost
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

## ラタノプロスト：プロスタグランジンF受容体作動薬 → 内臓カルシフィラキシス (visceral calciphylaxis)
{: .text-alpha }

## 一言要約

ラタノプロストはプロスタグランジンF受容体作動薬に分類される点眼薬で、日本で広く市販されています。
TxGNN モデルは**内臓カルシフィラキシス (visceral calciphylaxis)** に有効である可能性を予測しています。
ただし、今回まとめたデータには関連する臨床試験も文献もなく、**エビデンスはモデル予測のみ (L5)** です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 緑内障、高眼圧症 |
| 予測新規適応症 | 内臓カルシフィラキシス (visceral calciphylaxis) |
| TxGNN 予測スコア | 0.9983 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 19 件以上） |
| 承認番号数 | 20 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-latanoprost-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（ラタノプロスト点眼液0.005％「ケミファ」）の効能又は効果は「緑内障、高眼圧症」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ラタノプロスト点眼液0.005％「ケミファ」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00058610、2024年3月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00058610)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-latanoprost-1 -->

## この予測が妥当である理由

米国 FDA が承認した Latanoprost の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「ラタノプロストはプロスタグランジンF 2α類似体であり、房水流出を増加させることにより眼圧（IOP）を低下させると考えられている。動物及びヒトにおける試験から、主な作用機序はぶどう膜強膜流出の増加であることが示唆されている。」英語原文："Latanoprost is a prostaglandin F 2α analogue that is believed to reduce the intraocular pressure (IOP) by increasing the outflow of aqueous humor. Studies in animals and man suggest that the main mechanism of action is increased uveoscleral outflow."（[DailyMed: Xelpros (latanoprost) prescribing information, Sun Pharmaceutical Industries, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=34ad5cf6-4df0-4104-bddd-4c7631133ded)、版 2025-12-18、参照日 2026-11-19）。ラタノプロストはプロスタグランジンF受容体（FP受容体）を刺激する薬剤で、点眼による局所投与が前提です。

内臓カルシフィラキシスは、血管の石灰化と微小血管の血栓性閉塞を特徴とする疾患です。FP受容体作動作用との間に明確な機序的つながりは確認できません。今回の予測は、モデル内での血管関連の類似性に基づくものと考えられます。

点眼薬の全身曝露は極めて小さいため、全身性の血管疾患に対する効果を期待する根拠も乏しい状況です。現時点では仮説の段階にとどまります。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

<!-- review:begin jp-lt-20261225-latanoprost-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Latanoprost を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT05495061](https://clinicaltrials.gov/study/NCT05495061) | A Comparative Confirmatory Study of STN1012600 in Subjects With Primary Open Angle Glaucoma or Ocular Hypertension | Phase 3 | Completed | 325 | Eyecare Nagoya • Kitanagoya Eye Clinic • Takahashi Eye Clinic ほか 41 施設 | 2022-08-09 – 2023-04-18 |
| [NCT02623738](https://clinicaltrials.gov/study/NCT02623738) | A Study Assessing the Efficacy and Safety of DE-117 Ophthalmic Solution in Subjects With Primary Open Angle Glaucoma or Ocular Hypertension -AYAME Stu… | Phase 2/3 | Completed | 253 | Tokyo, Osaka | 2015-12-06 – 2017-02-10 |
| [NCT02105272](https://clinicaltrials.gov/study/NCT02105272) | Efficacy and Safety Study of OPC-1085EL Ophthalmic Solution in Subjects With Glaucoma or Ocular Hypertension | Phase 3 | Completed | 237 | Kansai Region | 2014-04 – 2015-03 |
| [NCT02822742](https://clinicaltrials.gov/study/NCT02822742) | A Study Assessing the Safety and Efficacy of DE-117 in Subjects With POAG or OH Who Are Non-/Low-responders to Latanoprost: FUJI Study | Phase 3 | Completed | 26 | Tokyo | 2016-07-02 – 2017-04-28 |
| [NCT03216902](https://clinicaltrials.gov/study/NCT03216902) | A Phase IIb Safety and Efficacy Study of DE-126 Ophthalmic Solution in Primary Open-Angle Glaucoma or Ocular Hypertension- Angel Study | Phase 2 | Completed | 241 | Murakami Karindoh Hospital • Nagasaka Eye Clinic • Sugiura Eye Clinic ほか 2 施設 | 2017-07-25 – 2018-02-27 |
| [NCT00595101](https://clinicaltrials.gov/study/NCT00595101) | A Phase 2, Dose Finding Study of PF-03187207 in Patients With Primary Open Angle Glaucoma or Ocular Hypertension. | Phase 2 | Completed | 117 | Pfizer Investigational Site | 2007-12 – 2008-06 |
| [NCT02108288](https://clinicaltrials.gov/study/NCT02108288) | Pharmacokinetic Study of OPC-1085EL Ophthalmic Solution in Healthy Male Adult Volunteers | Phase 1 | Completed | 30 | Kansai Region | 2014-04 – 2014-08 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 7 件のうち 7 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-latanoprost-1 -->

## 日本市販情報

日本では単一成分製剤として多数の製品が承認されています。主なものは以下のとおりです。

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622962100 | ラタノプロスト０．００５％１ｍＬ点眼液 | 有効 |
| 621990401 | ラタノプロスト点眼液０．００５％「ニットー」 | 有効 |
| 622017801 | ラタノプロスト点眼液０．００５％「ＮＰ」 | 有効 |
| 670224801 | キサラタン点眼液０．００５％（選） | 薬価削除（2026-03-31） |
| 621990201 | ラタノプロスト点眼液０．００５％「ケミファ」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-latanoprost-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Latanoprost のデータには医薬品コードが 20 件あり、うち有効が 19 件、薬価基準から削除済みが 1 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 液 | 1 |
| 規格・剤形 | 液０．００５％「ニットー」 | 1 |
| 規格・剤形 | 液０．００５％「ＮＰ」 | 1 |
| 規格・剤形 | 液０．００５％「ケミファ」 | 1 |
| 規格・剤形 | 液０．００５％「センジュ」 | 1 |
| 規格・剤形 | 液０．００５％「ＴＯＡ」 | 1 |
| 規格・剤形 | 液０．００５％「科研」 | 1 |
| 規格・剤形 | 液０．００５％「日点」 | 1 |
| 規格・剤形 | ほか 11 種類 | 11 |
| 単剤／配合剤 | 単剤 | 15 |
| 単剤／配合剤 | 配合剤 | 4 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 19 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-latanoprost-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：100 件の相互作用が記録されています（カルシトリオール、グリメピリド、ドキシサイクリン、アトロピン、プレドニゾンなど）。いずれも重症度は未分類です。

警告・禁忌については、添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 内臓カルシフィラキシスに対する臨床試験も文献もなく、根拠はモデル予測のみ (L5) です。
- FP受容体作動作用との機序的な関連も明確でなく、点眼薬は全身曝露が小さいため、現時点で開発を進める根拠はありません。

**進める場合に必要なもの：**
- 内臓カルシフィラキシスに直接関連する前臨床研究または機序研究（FP受容体シグナルと血管石灰化・血栓形成の関係の検証）
- 詳細な作用機序データ（MOA）の補充
- 全身投与を想定する場合の投与経路と安全性の検討
- 添付文書の警告・禁忌情報の取得と整理

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Xelpros (latanoprost) prescribing information, Sun Pharmaceutical Industries, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=34ad5cf6-4df0-4104-bddd-4c7631133ded) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→緑内障、高眼圧症… | 訂正 | [添付文書（効能又は効果）：ラタノプロスト点眼液0.005％「ケミファ」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00058610、2024年3月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00058610)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 19 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 7 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：キサラタン

**販売名（規格別）**：キサラタン点眼液0.005%、ラタノプロスト0.005%1mL点眼液、ラタノプロストPF点眼液0.005%、ラタノプロスト点眼液0.005%

**配合剤（この成分を含む）**：ザラカム配合点眼液、ラタチモ配合点眼液
<!-- brand-names:end -->

