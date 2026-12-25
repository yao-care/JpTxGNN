---
layout: default
title: Febuxostat
parent: 中エビデンスレベル
nav_order: 129
evidence_level: L4
indication_count: 3
monitor_inn: "Febuxostat"
predicted_indications: ["hypouricemia, renal", "hypoxanthine guanine phosphoribosyltransferase partial deficiency", "Lesch-Nyhan syndrome"]
last_modified_at: 2026-11-24
description: "Febuxostat：予測新適応症は腎性低尿酸血症 (hypouricemia, renal)（エビデンスレベル L4）。既存適応症：痛風"
---

# Febuxostat
{: .fs-9 }

エビデンスレベル: **L4** | 予測適応症: **3** 件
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

## フェブキソスタット：痛風から腎性低尿酸血症へ
{: .text-alpha }

## 一言要約

フェブキソスタットは非プリン型のキサンチンオキシダーゼ阻害薬で、元々痛風（高尿酸血症）の治療に使用されていました。
TxGNN モデルは**腎性低尿酸血症 (hypouricemia, renal)** に有効である可能性を予測していますが、尿酸がすでに低い疾患であるため機序的な裏付けは乏しく、現在は **1 件の臨床試験**（関連性は低い）と **2 編の文献**があるのみです。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 痛風 |
| 予測新規適応症 | 腎性低尿酸血症 (hypouricemia, renal) |
| TxGNN 予測スコア | 0.9999 |
| エビデンスレベル | L4 |
| 日本市販状況 | 販売中（有効な承認 20 件以上） |
| 承認番号数 | 20 件以上 |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Febuxostat の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「キサンチンオキシダーゼ阻害薬であるULORICは、血清尿酸値を低下させることにより治療効果を発揮する。ULORICは治療濃度において、プリン及びピリミジンの合成及び代謝に関与する他の酵素を阻害しないと考えられる。」英語原文："ULORIC, a xanthine oxidase inhibitor, achieves its therapeutic effect by decreasing serum uric acid. ULORIC is not expected to inhibit other enzymes involved in purine and pyrimidine synthesis and metabolism at therapeutic concentrations."（[DailyMed: Uloric (febuxostat) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=54de10ef-fe5f-4930-b91d-6bbb04c664bd)、版 2025-12-24、参照日 2026-11-19）。既知の情報によると、フェブキソスタットは尿酸生合成抑制薬（キサンチンオキシダーゼ阻害薬）に分類され、痛風での有効性が確立しています。

ただし、腎性低尿酸血症は URAT1 や GLUT9 などの尿酸トランスポーターの異常により、血清尿酸値がもともと低い疾患です。尿酸をさらに下げる薬は、機序的には治療上の意味がありません。

唯一の手がかりは、腎性低尿酸血症に合併しやすい運動後急性腎障害（EIAKI）です。URAT1 変異を持つ 16 歳のサッカー選手で、予防策として本薬が使われた症例報告があります。これは仮説的な位置づけにとどまり、一般的な使用を支持するものではありません。

## 臨床試験エビデンス

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT04398251](https://clinicaltrials.gov/study/NCT04398251) | Phase 4 | 不明 | 100 | 高尿酸血症を伴う結石患者で、尿酸コントロールが結石再発と腎機能に与える影響を検討。腎性低尿酸血症との直接の関連は確認できない |

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [36754409](https://pubmed.ncbi.nlm.nih.gov/36754409/) | 2023 | 症例報告（分類上は Review） | Internal Medicine | URAT1 変異を伴う家族性腎性低尿酸血症のサッカー選手で、再発する運動後急性腎障害の予防にフェブキソスタットの使用を検討 |
| [31650389](https://pubmed.ncbi.nlm.nih.gov/31650389/) | 2020 | Review | Clinical Rheumatology | 低尿酸血症（血清尿酸 2 mg/dL 未満）の病因と臨床対応をまとめた総説 |

<!-- review:begin jp-lt-20261225-febuxostat-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Febuxostat を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT06834230](https://clinicaltrials.gov/study/NCT06834230) | Effect of Dotinurad in Hyperuricemia With Hypertension | Phase 4 | Recruiting | 360 | Saga University | 2025-03-28 – 2030-03-31 |
| [NCT02279342](https://clinicaltrials.gov/study/NCT02279342) | the Effect of Febuxostat on Coronary Plaque Volume in Patients With Chronic Stable Angina and Hyperuricemia | Phase 4 | Terminated | 1 | Yokohama City University Medical Center | 2014-10 – 2017-03-31 |
| [NCT03372200](https://clinicaltrials.gov/study/NCT03372200) | Febuxostat-Controlled, Double-Blind, Comparative Study of FYU-981 in Hyperuricemia With or Without Gout | Phase 3 | Completed | 203 | Mochida Investigational sites | 2018-01-09 – 2018-07-05 |
| [NCT02317861](https://clinicaltrials.gov/study/NCT02317861) | A PD/Safety Study of RDEA3170 in Combination With Febuxostat for Treating Gout or Asymptomatic Hyperuricemia Patients | Phase 1/2 | Completed | 110 | Research Site | 2014-12 – 2015-06 |
| [NCT01984749](https://clinicaltrials.gov/study/NCT01984749) | Febuxostat for Cerebral and caRdiorenovascular Events prEvEntion stuDy | N/A | Unknown | 1000 | Hiramitsu Heart Clinic • Ogawa-naika Clinic • Shakaiiryohoｊin Koｊunkai Daido Hospital ほか 136 施設 | 2013-11 |
| [NCT07170475](https://clinicaltrials.gov/study/NCT07170475) | A Phase Ib Trial of Combined Febuxostat and Inosine Therapy in Patients With Parkinson's Disease | Phase 1 | Recruiting | 24 | Fujita Health University | 2025-06-27 – 2026-07-31 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 6 件のうち 6 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-febuxostat-1 -->

## 日本市販情報

件数と状態はクイック概要と下表のとおりです。

<!-- review:begin jp-lic-20261201s-febuxostat-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「現在、日本国内で有効な承認が20件あり、販売されています。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-febuxostat-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622908001 | フェブキソスタット錠２０ｍｇ「ＤＳＥＰ」 | 有効 |
| 622912601 | フェブキソスタット錠４０ｍｇ「杏林」 | 有効 |
| 672057201 | フェブリク錠１０ｍｇ（選） | 有効 |
| 622913301 | フェブキソスタット錠１０ｍｇ「トーワ」 | 有効 |
| 672057401 | フェブリク錠４０ｍｇ（選） | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-febuxostat-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Febuxostat のデータには医薬品コードが 20 件あり、うち有効が 20 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠 | 2 |
| 規格・剤形 | 錠２０ｍｇ「ＤＳＥＰ」 | 1 |
| 規格・剤形 | 錠４０ｍｇ「杏林」 | 1 |
| 規格・剤形 | 錠４０ｍｇ「ニプロ」 | 1 |
| 規格・剤形 | 錠１０ｍｇ（選） | 1 |
| 規格・剤形 | 錠１０ｍｇ「トーワ」 | 1 |
| 規格・剤形 | 錠４０ｍｇ「ＮＰＩ」 | 1 |
| 規格・剤形 | 錠２０ｍｇ「ＡＦＰ」 | 1 |
| 規格・剤形 | ほか 11 種類 | 11 |
| 単剤／配合剤 | 単剤 | 20 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 20 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-febuxostat-1 -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連疾患**：脳卒中、脳血管障害、脳梗塞、心筋梗塞、冠動脈血栓症、ヘモグロビン異常症（添付文書の記載ではなく、モデルの知識グラフに基づく情報）。心血管系リスクには特に注意が必要です。
- **薬物相互作用**（22 件中、主なもの）：
  - 重大（Major）：メルカプトプリン、アザチオプリン、レフルノミド、テリフルノミド
  - 中等度（Moderate）：テオフィリン類（テオフィリン、アミノフィリン、ジプロフィリン、オキストリフィリン）、メトトレキサート、チオグアニン、クロファラビン、エピルビシン、トラベクテジン、アスパラギナーゼ製剤、インターフェロン ベータ製剤 など

## 結論と次のステップ

**決定：Hold**

**理由：**
- 腎性低尿酸血症は尿酸がもともと低い疾患であり、尿酸を下げる本薬には機序的な根拠がありません。エビデンスも症例レベルの報告と関連性の低い試験 1 件にとどまります。

<!-- review:begin jp-lic-20261106-febuxostat-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「エビデンスも症例レベルの報告と関連性の低い試験 1 件にとどまります。／日本では現在有効な承認がなく、添付文書の警告・禁忌情報も未取得のため、安全性評価を進められません。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-febuxostat-1 -->

**進める場合に必要なもの：**
- PMDA の添付文書（警告・禁忌）の取得と安全性スクリーニング
- 作用機序データの補完（DrugBank など）
- EIAKI 予防という限定的な仮説を検証する臨床研究の設計（尿酸の過度な低下や心血管リスクの評価を含む）
- 参考：同じ予測リストの Lesch-Nyhan 症候群や部分的 HPRT 欠損症は、尿酸産生抑制という点で機序的に整合しており、優先的な検討候補になり得ます。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本では現在有効な承認がなく、添付文書の警告・禁忌情報も未取得のため、安全性評価を進められません」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Uloric (febuxostat) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=54de10ef-fe5f-4930-b91d-6bbb04c664bd) |
| 2026-12-01 | 「現在、日本国内で有効な承認が20件あり、販売されています。」→件数と状態はクイック概要と下表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 20 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 6 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：フェブリク

**販売名（規格別）**：フェブキソスタット10mg口腔内崩壊錠、フェブキソスタット10mg錠、フェブキソスタット20mg口腔内崩壊錠、フェブキソスタット20mg錠、フェブキソスタットOD錠10mg、フェブキソスタットOD錠20mg、フェブキソスタットOD錠40mg、フェブキソスタット錠10mg、フェブキソスタット錠20mg、フェブキソスタット錠40mg、フェブリク錠10mg、フェブリク錠20mg、フェブリク錠40mg
<!-- brand-names:end -->

