---
layout: default
title: Flutamide
parent: モデル予測のみ
nav_order: 158
evidence_level: L5
indication_count: 8
monitor_inn: "Flutamide"
predicted_indications: ["fibroma of prostate", "Brenner tumor", "benign reproductive system neoplasm", "prostate leiomyoma", "benign prostate phyllodes tumor", "HIV infectious disease", "feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection"]
last_modified_at: 2026-12-01
description: "Flutamide：予測新適応症は前立腺線維腫 (fibroma of prostate)（エビデンスレベル L5）。薬価基準の品目：4 件（現在収載 3 件）"
---

# Flutamide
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

## フルタミド：抗悪性腫瘍薬・アンドロゲン受容体拮抗薬 → 前立腺線維腫 (fibroma of prostate)
{: .text-alpha }

## 一言要約

フルタミドはアンドロゲン受容体拮抗薬に分類される抗悪性腫瘍薬です。
TxGNN モデルは**前立腺線維腫 (fibroma of prostate)** に有効である可能性を予測しています。
ただし、この疾患を直接検討した臨床試験や文献は **0 件**で、現時点の根拠はモデル予測のみです。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 前立腺癌 |
| 予測新規適応症 | 前立腺線維腫 (fibroma of prostate) |
| TxGNN 予測スコア | 0.9998 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 3 件／全 4 件） |
| 承認番号数 | 4 件（有効 3 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-flutamide-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（オダイン錠125mg）の効能又は効果は「前立腺癌」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：オダイン錠125mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00055372、2021年10月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00055372)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-flutamide-1 -->

## この予測が妥当である理由

ChEMBL（EMBL-EBI）に登録されている Flutamide の作用機序（非公式訳）：「アンドロゲン受容体拮抗薬」。英語原文："Androgen Receptor antagonist"（[ChEMBL CHEMBL806 (flutamide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL806)、CC BY-SA 3.0、参照日 2026-11-19）。既知の情報では、フルタミドはアンドロゲン受容体を競合的に阻害する薬剤です。

前立腺の間質組織はアンドロゲンの影響を受けるため、受容体遮断が間質由来の増殖性病変に作用する可能性は考えられます。これは機序面からの推測にすぎません。この疾患での有効性を示す臨床データや文献は、今回のデータには含まれていません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

<!-- review:begin jp-lt-20261225-flutamide-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Flutamide を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT02918968](https://clinicaltrials.gov/study/NCT02918968) | Study on Enzalutamide and Flutamide in Patients With Castration Resistant Prostate Cancer | Phase 4 | Completed | 206 | Site JP00024 • Site JP00025 • Site JP00038 ほか 44 施設 | 2016-11-02 – 2020-03-27 |
| [NCT02346578](https://clinicaltrials.gov/study/NCT02346578) | Comparative Study of Alternative Antiandrogen (AA) Therapy and Early Initiating of Enzalutamide for Castration-resistant Prostate Cancer (CRPC) After… | Phase 2 | Completed | 104 | Osaka City University Graduate School of Medicine | 2014-12 – 2019-01-22 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 2 件のうち 2 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-flutamide-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 670006876 | オダイン錠１２５ｍｇ（選） | 有効 |
| 622742500 | フルタミド１２５ｍｇ錠 | 薬価削除（2026-03-31） |
| 620006876 | オダイン錠１２５ｍｇ | 有効 |
| 621484705 | フルタミド錠１２５ｍｇ「ＶＴＲＳ」 | 有効 |

<!-- licenses:end -->

いずれも経口の単剤です。

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | ホルモン療法薬（抗アンドロゲン薬）。従来型の細胞毒性薬ではありません |
| 骨髄抑制リスク | 低（このデータには骨髄抑制に関する記載がなく、一般的な薬理分類に基づく見立てです） |
| 催吐性分類 | 低（薬物カテゴリに基づく見立て） |
| モニタリング項目 | 肝機能を中心に、血液検査を含めて添付文書に従ってください |
| 取り扱い防護 | 添付文書の警告および注意事項を参照してください |

<!-- review:begin jp-lf-20261225-flutamide-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Flutamide のデータには医薬品コードが 4 件あり、うち有効が 3 件、薬価基準から削除済みが 1 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠１２５ｍｇ（選） | 1 |
| 規格・剤形 | 錠１２５ｍｇ | 1 |
| 規格・剤形 | 錠１２５ｍｇ「ＶＴＲＳ」 | 1 |
| 単剤／配合剤 | 単剤 | 3 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 3 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-flutamide-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：データ上、相互作用の候補は 100 件です。主な内容は次のとおりです。
  - **Major**：ドラセトロン、シサプリド
  - **Moderate**：ファモチジン、ロペラミド、クラリスロマイシン、レボフロキサシン、オンダンセトロン、パロノセトロン、ナルトレキソン、オベチコール酸、各種下剤（ビサコジル、ラクチトール、ラクツロース、ポリエチレングリコール、硫酸ナトリウムなど）
  - **Minor**：メトロニダゾール

警告・禁忌などの添付文書情報は、このデータに含まれていません。添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 予測疾患を直接検討した臨床試験・文献がなく、根拠はモデル予測（L5）のみです。
- 添付文書の警告・禁忌情報も未取得で、安全性評価に進める段階ではありません。

**進める場合に必要なもの：**
- 前立腺線維腫に関する症例報告、病理学的研究、前臨床研究などの文献調査
- 詳細な作用機序データ（MOA）の取得
- 医薬品医療機器総合機構（PMDA）の添付文書から、警告・禁忌・副作用情報を取得
- 上記で支持的な知見が得られた場合に、病態の妥当性と対象集団を再評価

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を ChEMBL データベースの抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え（2026-11-20 改訂、旧版は記録に保存） | [ChEMBL CHEMBL806 (flutamide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL806) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→前立腺癌… | 訂正 | [添付文書（効能又は効果）：オダイン錠125mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00055372、2021年10月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00055372)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 3 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 2 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：オダイン

**販売名（規格別）**：オダイン錠125mg、フルタミド125mg錠、フルタミド錠125mg
<!-- brand-names:end -->

