---
layout: default
title: Enzalutamide
parent: モデル予測のみ
nav_order: 131
evidence_level: L5
indication_count: 5
monitor_inn: "Enzalutamide"
predicted_indications: ["prostate leiomyoma", "Brenner tumor", "fibroma of prostate", "benign reproductive system neoplasm", "benign prostate phyllodes tumor"]
last_modified_at: 2026-12-01
description: "Enzalutamide：予測新適応症は前立腺平滑筋腫 (prostate leiomyoma)（エビデンスレベル L5）。薬価基準の品目：2 件（現在収載 2 件）"
---

# Enzalutamide
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **5** 件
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

## イクスタンジ（エンザルタミド）：アンドロゲン受容体シグナル阻害薬 → 前立腺平滑筋腫 (prostate leiomyoma)
{: .text-alpha }

## 一言要約

エンザルタミドはアンドロゲン受容体 (AR) のシグナルを阻害する薬剤です。
TxGNN モデルは **前立腺平滑筋腫 (prostate leiomyoma)** に有効である可能性を予測しています（スコア 0.9957）。
ただし、この疾患を直接検討した臨床試験・文献は現時点でなく、エビデンスはモデル予測のみです。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 去勢抵抗性前立腺癌／遠隔転移を有する前立腺癌 |
| 予測新規適応症 | 前立腺平滑筋腫 (prostate leiomyoma) |
| TxGNN 予測スコア | 0.9957 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 2 件／全 2 件） |
| 承認番号数 | 2 件（有効 2 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-enzalutamide-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（イクスタンジ錠40mg）の効能又は効果は「去勢抵抗性前立腺癌／遠隔転移を有する前立腺癌」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：イクスタンジ錠40mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00067392、2026年6月 改訂（第6版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00067392)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-enzalutamide-1 -->

## この予測が妥当である理由

エンザルタミドは AR シグナルを阻害します。米国 FDA が承認した Enzalutamide の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「エンザルタミドはアンドロゲン受容体シグナル伝達経路の異なる段階に作用するアンドロゲン受容体阻害薬である。エンザルタミドはアンドロゲンのアンドロゲン受容体への結合を競合的に阻害し、その結果、アンドロゲン受容体の核内移行及びアンドロゲン受容体とDNAとの相互作用を阻害することが示されている。」英語原文："Enzalutamide is an androgen receptor inhibitor that acts on different steps in the androgen receptor signaling pathway. Enzalutamide has been shown to competitively inhibit androgen binding to androgen receptors; and consequently, inhibits nuclear translocation of androgen receptors and their interaction with DNA."（[DailyMed: Xtandi (enzalutamide) prescribing information, Astellas Pharma US, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b129fdc9-1d8e-425c-a5a9-8a2ed36dfbdf)、版 2026-07-28、参照日 2026-11-19）。

前立腺の間質組織や平滑筋組織は AR を発現しうるため、AR 阻害が理論上これらの病変に影響する可能性があります。ただし、これは推測の域を出ません。この疾患に対する臨床試験や文献による裏付けはなく、機序的な妥当性も未検証です。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

<!-- review:begin jp-lt-20261225-enzalutamide-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Enzalutamide を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT02918968](https://clinicaltrials.gov/study/NCT02918968) | Study on Enzalutamide and Flutamide in Patients With Castration Resistant Prostate Cancer | Phase 4 | Completed | 206 | Site JP00024 • Site JP00025 • Site JP00038 ほか 44 施設 | 2016-11-02 – 2020-03-27 |
| [NCT06120491](https://clinicaltrials.gov/study/NCT06120491) | Saruparib (AZD5305) vs Placebo in Men With Metastatic Castration-Sensitive Prostate Cancer Receiving Physician's Choice New Hormonal Agents | Phase 3 | Active Not Recruiting | 1898 | Research Site | 2023-11-21 – 2031-04-30 |
| [NCT01212991](https://clinicaltrials.gov/study/NCT01212991) | A Safety and Efficacy Study of Oral MDV3100 in Chemotherapy-Naive Patients With Progressive Metastatic Prostate Cancer | Phase 3 | Completed | 1717 | Kyushu University Hospital • Yokohama City University Hospital • Tohoku University Hospital ほか 18 施設 | 2010-09-16 – 2019-02-14 |
| [NCT07711002](https://clinicaltrials.gov/study/NCT07711002) | Saruparib in Combination With Physician's Choice of ARPI in Patients With mHSPC Previously Treated With Docetaxel or 177Lu-PSMA Therapy Without Diseas… | Phase 3 | Recruiting | 1330 | Research Site | 2026-09-15 – 2033-05-27 |
| [NCT06136650](https://clinicaltrials.gov/study/NCT06136650) | A Study of Opevesostat (MK-5684) Versus Alternative Next-generation Hormonal Agent (NHA) in Metastatic Castration-resistant Prostate Cancer (mCRPC) Po… | Phase 3 | Recruiting | 1314 | Toho University Sakura Medical Center ( Site 0730) • University of Fukui Hospital ( Site 0735) • Hospital of the University of Occupational and Environmental Health, Japan ( Site 0746) ほか 27 施設 | 2023-12-18 – 2030-12-02 |
| [NCT06136624](https://clinicaltrials.gov/study/NCT06136624) | Study of Opevesostat (MK-5684) Versus Alternative NHA in mCRPC (MK-5684-003) | Phase 3 | Recruiting | 1310 | Toho University Sakura Medical Center ( Site 0906) • Ehime University Hospital ( Site 0918) • Hospital of the University of Occupational and Environmental Health, Japan ( Site 0921) ほか 27 施設 | 2023-12-31 – 2030-03-29 |
| [NCT04191096](https://clinicaltrials.gov/study/NCT04191096) | Efficacy and Safety of Pembrolizumab (MK-3475) Plus Enzalutamide Plus Androgen Deprivation Therapy (ADT) Versus Placebo Plus Enzalutamide Plus ADT in… | Phase 3 | Terminated | 1251 | Toho University Sakura Medical Center ( Site 0732) • Ehime University Hospital ( Site 0745) • Sapporo Medical University Hospital ( Site 0730) ほか 16 施設 | 2020-02-12 – 2026-04-08 |
| [NCT03834493](https://clinicaltrials.gov/study/NCT03834493) | Study of Pembrolizumab (MK-3475) Plus Enzalutamide Versus Placebo Plus Enzalutamide in Participants With Metastatic Castration-resistant Prostate Canc… | Phase 3 | Terminated | 1244 | National Cancer Center Hospital East ( Site 0702) • Toho University Sakura Medical Center ( Site 0703) • National Hospital Organization Shikoku Cancer Center ( Site 0716) ほか 22 施設 | 2019-07-28 – 2026-06-08 |
| [NCT02677896](https://clinicaltrials.gov/study/NCT02677896) | A Study of Enzalutamide Plus Androgen Deprivation Therapy (ADT) Versus Placebo Plus ADT in Patients With Metastatic Hormone Sensitive Prostate Cancer… | Phase 3 | Completed | 1150 | Site JP81003 • Site JP81001 • Site JP81013 ほか 16 施設 | 2016-03-09 – 2024-07-31 |
| [NCT03395197](https://clinicaltrials.gov/study/NCT03395197) | Talazoparib + Enzalutamide vs. Enzalutamide Monotherapy in mCRPC | Phase 3 | Active Not Recruiting | 1054 | Nagoya University Hospital • Hirosaki University School of Medicine & Hospital • National Cancer Center Hospital East ほか 20 施設 | 2017-12-18 – 2027-06-30 |
| [NCT03768063](https://clinicaltrials.gov/study/NCT03768063) | A Study in Patients Previously Enrolled in a Genentech and/or F. Hoffmann-La Roche Ltd Sponsored Atezolizumab Study | Phase 3 | Active Not Recruiting | 1000 | Nagoya University Hospital • National Hospital Organization Shikoku Cancer Center • National Hospital Organization Kyushu Medical Center ほか 8 施設 | 2019-02-28 – 2028-07-05 |
| [NCT07028853](https://clinicaltrials.gov/study/NCT07028853) | This Study Will Explore Whether a Combination of the Investigational Drug Mevrometostat (PF-06821497) and Enzalutamide Will Work Better Than Taking En… | Phase 3 | Recruiting | 1000 | Chiba cancer center • National Hospital Organization Shikoku Cancer Center • National Hospital Organization Hokkaido Cancer Center ほか 11 施設 | 2025-09-28 – 2034-12-08 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 32 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-enzalutamide-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622623001 | イクスタンジ錠４０ｍｇ | 有効 |
| 622623101 | イクスタンジ錠８０ｍｇ | 有効 |

<!-- licenses:end -->

## 細胞毒性

本剤は従来型の細胞毒性薬ではなく、AR を標的とするホルモン療法薬です。骨髄抑制・催吐性・取り扱い防護に関する具体的なデータはありません。添付文書の警告および注意事項を参照してください。

<!-- review:begin jp-lf-20261225-enzalutamide-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Enzalutamide のデータには医薬品コードが 2 件あり、うち有効が 2 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠４０ｍｇ | 1 |
| 規格・剤形 | 錠８０ｍｇ | 1 |
| 単剤／配合剤 | 単剤 | 2 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 2 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-enzalutamide-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：今回の照会では 100 件の相互作用が確認されました。主なものは次のとおりです。
  - **Major**：ブプロピオン、ドラセトロン、エリグルスタット
  - **Moderate**：ファモチジン、ラベプラゾール、オメプラゾール、ヒドロコルチゾン、デキサメタゾン、クラリスロマイシン、アプレピタント、ロペラミド、サキサグリプチン、リナグリプチン、エンパグリフロジンなど

警告・禁忌については、添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 前立腺平滑筋腫を直接検討した臨床試験・文献がなく、根拠は TxGNN の予測と推測的な機序のみ (L5) です。
- 添付文書の警告・禁忌が未確認で、安全性評価も進められません。

**進める場合に必要なもの：**
- PMDA 添付文書（警告・禁忌・使用上の注意）の取得と解析
- DrugBank からの詳細な作用機序 (MOA) データの補充
- 前立腺平滑筋腫における AR 発現と AR 依存性を示す前臨床・病理学的研究の調査
- 症例報告や観察研究を含む、この疾患に特化した文献の再検索
- 主要な相互作用（Major 該当薬）を踏まえた安全性モニタリング計画の策定

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Xtandi (enzalutamide) prescribing information, Astellas Pharma US, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b129fdc9-1d8e-425c-a5a9-8a2ed36dfbdf) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→去勢抵抗性前立腺癌／遠隔転移を有する前立腺癌… | 訂正 | [添付文書（効能又は効果）：イクスタンジ錠40mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00067392、2026年6月 改訂（第6版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00067392)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 2 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 12 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：イクスタンジ

**販売名（規格別）**：イクスタンジ錠40mg、イクスタンジ錠80mg
<!-- brand-names:end -->

