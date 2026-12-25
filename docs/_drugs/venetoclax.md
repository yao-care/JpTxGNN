---
layout: default
title: Venetoclax
parent: モデル予測のみ
nav_order: 333
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-01
monitor_inn: "Venetoclax"
predicted_indications: ["Hodgkins lymphoma", "chronic myelogenous leukemia, BCR-ABL1 positive", "Ewing sarcoma", "follicular lymphoma", "metastatic neoplasm", "malignant spiradenoma"]
description: "Venetoclax：予測新適応症はHodgkins lymphoma（エビデンスレベル L5）。薬価基準の品目：3 件（現在収載 3 件）"
---

# Venetoclax
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **6** 件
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

## Venetoclax: Hodgkins lymphoma
{: .text-alpha }

## 一言要約

ただし、この疾患に直接対応する臨床試験は **0 件**、文献は **1 編**（B 細胞受容体の構造と機能に関する基礎的な解析で、ベネトクラクスは検証されていません）にとどまり、エビデンスは限定的です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 慢性リンパ性白血病（小リンパ球性リンパ腫を含む）／再発又は難治性のマントル細胞リンパ腫／急性骨髄性白血病 |
| 予測新規適応症 | Hodgkins lymphoma |
| TxGNN 予測スコア | 0.9951 |
| エビデンスレベル | L5（前臨床・機序レベルの情報のみ） |
| 日本市販状況 | 販売中（有効な承認 3 件／全 3 件） |
| 承認番号数 | 3 件（有効 3 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-venetoclax-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（ベネクレクスタ錠10mg）の効能又は効果は「慢性リンパ性白血病（小リンパ球性リンパ腫を含む）／再発又は難治性のマントル細胞リンパ腫／急性骨髄性白血病」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ベネクレクスタ錠10mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00068275、2026年7月 改訂（第11版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00068275)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-venetoclax-1 -->

## この予測が妥当である理由

現在、詳細な作用機序データは取得できていません。ただし、ベネトクラクスは BCL-2 を選択的に阻害する薬剤として知られています。BCL-2 はミトコンドリア経路のアポトーシスを抑える生存タンパク質で、CLL/SLL 細胞はこれに強く依存しています。BCL-2 を阻害すれば、がん細胞のアポトーシスが回復すると考えられます。

既存適応症の急性リンパ性白血病とリヒター症候群は、いずれもリンパ系腫瘍です。CLL/SLL もリンパ系腫瘍で、BCL-2 依存性という共通の生物学的基盤があります。そのため、機序の面では新規適応症として自然な候補です。

一方、今回提示された唯一の文献は、腫瘍 B 細胞受容体の構造と機能を扱った解析です。CLL の生物学的理解には役立ちますが、ベネトクラクスの効果を直接検証したものではありません。機序上の裏付けは間接的です。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [35158929](https://pubmed.ncbi.nlm.nih.gov/35158929/) | 2022 | In vitro（基礎研究） | Cancers | CLL の腫瘍 B 細胞受容体 (BCR) の構造と機能の解析。未変異 IGHV（胚中心前由来、予後不良）と変異 IGHV（胚中心後由来、予後良好）の 2 つの主要サブセットを整理している。ベネトクラクスは検証対象外で、間接的な背景情報にとどまる |

<!-- review:begin jp-lt-20261225-venetoclax-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Venetoclax を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT03768063](https://clinicaltrials.gov/study/NCT03768063) | A Study in Patients Previously Enrolled in a Genentech and/or F. Hoffmann-La Roche Ltd Sponsored Atezolizumab Study | Phase 3 | Active Not Recruiting | 1000 | Nagoya University Hospital • National Hospital Organization Shikoku Cancer Center • National Hospital Organization Kyushu Medical Center ほか 8 施設 | 2019-02-28 – 2028-07-05 |
| [NCT05947851](https://clinicaltrials.gov/study/NCT05947851) | A Study of Nemtabrutinib Plus Venetoclax vs Venetoclax + Rituximab (VR) in Second-line (2L) + Relapsed/Refractory (R/R) Chronic Lymphocytic Leukemia/S… | Phase 3 | Recruiting | 735 | Hokkaido University Hospital ( Site 3000) • Kochi Medical School Hospital ( Site 3007) • Kindai University Hospital ( Site 3005) ほか 6 施設 | 2023-08-08 – 2035-07-01 |
| [NCT06073821](https://clinicaltrials.gov/study/NCT06073821) | Study of Sonrotoclax (BGB-11417) Plus Zanubrutinib (BGB-3111) Compared With Venetoclax Plus Obinutuzumab in Participants With Chronic Lymphocytic Leuk… | Phase 3 | Active Not Recruiting | 652 | Aichi Cancer Center Hospital Clinical Oncology • Chiba Cancer Center • Nho Shikoku Cancer Center ほか 16 施設 | 2023-11-11 – 2032-12 |
| [NCT04965493](https://clinicaltrials.gov/study/NCT04965493) | A Trial of Pirtobrutinib (LOXO-305) Plus Venetoclax and Rituximab (PVR) Versus Venetoclax and Rituximab (VR) in Previously Treated Chronic Lymphocytic… | Phase 3 | Active Not Recruiting | 600 | Tokyo Medical and Dental University Hospital • National Cancer Center Hospital East • University of Yamanashi Hospital ほか 7 施設 | 2021-09-20 – 2027-10 |
| [NCT06852222](https://clinicaltrials.gov/study/NCT06852222) | A Study of Bleximenib, Venetoclax and Azacitidine For Treatment of Participants With Newly Diagnosed Acute Myeloid Leukemia (AML) | Phase 3 | Recruiting | 600 | Tokyo Metropolitan Cancer and Infectious Diseases Center Komagome Hospital • Kyushu University Hospital • Fukushima Medical University Hospital ほか 14 施設 | 2025-06-04 – 2029-08-15 |
| [NCT04401748](https://clinicaltrials.gov/study/NCT04401748) | Study Of Venetoclax Tablet With Intravenous or Subcutaneous Azacitidine to Assess Change in Disease Activity In Adult Participants With Newly Diagnose… | Phase 3 | Active Not Recruiting | 531 | Nagoya University Hospital /ID# 221566 • University of Fukui Hospital /ID# 221568 • Kyushu University Hospital /ID# 223473 ほか 13 施設 | 2020-09-10 – 2027-07 |
| [NCT04161885](https://clinicaltrials.gov/study/NCT04161885) | A Study Evaluating Safety and Efficacy of Venetoclax in Combination With Azacitidine Versus Standard of Care After Allogeneic Stem Cell Transplantatio… | Phase 3 | Terminated | 465 | Anjou Kousei Hospital /ID# 215857 • Japanese Red Cross Aichi Medical Center Nagoya Daiichi Hospital /ID# 215679 • University of Fukui Hospital /ID# 253383 ほか 23 施設 | 2020-02-26 – 2025-09-23 |
| [NCT02993523](https://clinicaltrials.gov/study/NCT02993523) | A Study of Venetoclax in Combination With Azacitidine Versus Azacitidine in Treatment Naïve Participants With Acute Myeloid Leukemia Who Are Ineligibl… | Phase 3 | Active Not Recruiting | 443 | Aichi Cancer Center Hospital /ID# 200824 • University of Fukui Hospital /ID# 167432 • National Hospital Organization Kyushu Cancer Center /ID# 201111 ほか 16 施設 | 2017-02-02 – 2026-06-15 |
| [NCT02755597](https://clinicaltrials.gov/study/NCT02755597) | A Study Evaluating Venetoclax (ABT-199) in Multiple Myeloma Subjects Who Are Receiving Bortezomib and Dexamethasone as Standard Therapy | Phase 3 | Completed | 291 | Nagoya City University Hospital /ID# 150943 • Kyushu University Hospital /ID# 150896 • Ogaki Municipal Hospital /ID# 150783 ほか 16 施設 | 2016-07-11 – 2022-08-15 |
| [NCT03539744](https://clinicaltrials.gov/study/NCT03539744) | A Study Designed to Evaluate the Safety and Efficacy of Venetoclax Plus Dexamethasone (VenDex) Compared With Pomalidomide Plus Dexamethasone (PomDex)… | Phase 3 | Active Not Recruiting | 265 | Nagoya City University Hospital /ID# 170880 • The Jikei University Kashiwa Hospital /ID# 223031 • Kyushu University Hospital /ID# 171117 ほか 15 施設 | 2018-10-22 – 2027-11 |
| [NCT04778397](https://clinicaltrials.gov/study/NCT04778397) | Study of Magrolimab in Combination With Azacitidine Versus Physician's Choice of Venetoclax in Combination With Azacitidine or Intensive Chemotherapy… | Phase 3 | Terminated | 258 | Hyogo Prefectural Amagasaki General Medical Center • Chiba Aoba Municipal Hospital • University of Yamanashi Hospital ほか 20 施設 | 2021-07-01 – 2024-03-25 |
| [NCT06846671](https://clinicaltrials.gov/study/NCT06846671) | A Study of Tacabrutideg (BGB-16673) Compared to Investigator's Choice in Participants With Chronic Lymphocytic Leukemia or Small Lymphocytic Lymphoma… | Phase 3 | Recruiting | 250 | Aichi Cancer Center Hospital Clinical Oncology • Chiba Cancer Center • Nho Shikoku Cancer Center ほか 16 施設 | 2025-04-10 – 2030-02-14 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 33 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-venetoclax-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622696301 | ベネクレクスタ錠５０ｍｇ | 有効 |
| 622696201 | ベネクレクスタ錠１０ｍｇ | 有効 |
| 622696401 | ベネクレクスタ錠１００ｍｇ | 有効 |

<!-- licenses:end -->

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 分子標的薬（BCL-2 阻害薬、BH3 ミメティクス） |
| 骨髄抑制リスク | 中等度以上（提示された文献では、腫瘍崩壊症候群と骨髄抑制が最も多く認められる有害事象とされている） |
| 催吐性分類 | 低〜中等度（薬剤分類に基づく目安。添付文書で要確認） |
| モニタリング項目 | CBC（好中球・血小板を含む）、腎機能、電解質、尿酸・LDH（腫瘍崩壊症候群の監視） |
| 取り扱い防護 | 細胞毒性薬の取り扱い規程に準じた対応の要否を、添付文書および施設の規程で確認してください |

<!-- review:begin jp-lf-20261225-venetoclax-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Venetoclax のデータには医薬品コードが 3 件あり、うち有効が 3 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠５０ｍｇ | 1 |
| 規格・剤形 | 錠１０ｍｇ | 1 |
| 規格・剤形 | 錠１００ｍｇ | 1 |
| 単剤／配合剤 | 単剤 | 3 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 3 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-venetoclax-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：相互作用データベースで 100 件が確認されています。そのうち「Major」に分類された主なものは次のとおりです（20 件を抜粋した範囲）。
  - アプレピタント
  - デキサメタゾン
  - クラリスロマイシン
  - エリグルスタット
  - ロラピタント
  - フィダキソマイシン
  - コビシスタット
  - デフェリプロン
  - サマリウム（153Sm）レキシドロナム
  - 「Moderate」「Minor」に分類されるものとして、ロペラミド、シメチジン、ミコナゾール、リファキシミンなどがあります。
  - CYP3A 阻害薬との併用では用量調整が必要になる場合があるため、併用薬の確認が必須です。

警告・禁忌などの添付文書情報は、本レポートでは取得できていません。添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
この予測疾患に直接対応する臨床試験がなく、文献も BCR の基礎解析 1 編のみで、エビデンスは L4 にとどまります。また、日本の添付文書の警告・禁忌が未確認で、安全性スクリーニングに進めない状態です。

なお、同じ薬剤の他の予測候補では、より強いエビデンスが確認されています。
- **骨髄性白血病（AML）**：L1 で、Phase 3 試験を含む多数の試験があります。
- **慢性骨髄性白血病（BCR-ABL1 陽性）**および**濾胞性リンパ腫**：L2 です。
- **CLL 全般**：間接的な支持として、再発・難治性 CLL を対象とした Phase 3 試験 MURANO（PMID 40009494）の最終解析があります。ベネトクラクス＋リツキシマブがベンダムスチン＋リツキシマブより無増悪生存期間・全生存期間で優れていたと報告されています。

優先順位を検討する際は、これらの候補を先に評価するのが現実的です。

**進める場合に必要なもの：**
- 日本の添付文書（警告・禁忌・用法用量）の取得と確認
- 詳細な作用機序データの補充
- IGHV 未変異/変異などの CLL/SLL サブタイプ別のベネトクラクスのデータ収集
- CYP3A 関連の併用薬管理と、腫瘍崩壊症候群に対するモニタリング計画の策定

<!-- review:begin jp-lic-20261106-venetoclax-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「日本での承認整理の経緯と現在の供給・承認状況の確認／CYP3A 関連の併用薬管理と、腫瘍崩壊症候群に対するモニタリング計画の策定」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-venetoclax-1 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本での承認整理の経緯と現在の供給・承認状況の確認」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→慢性リンパ性白血病（小リンパ球性リンパ腫を含む）／再発又は難治性のマントル細胞リンパ腫／急… | 訂正 | [添付文書（効能又は効果）：ベネクレクスタ錠10mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00068275、2026年7月 改訂（第11版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00068275)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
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

**商品名**：ベネクレクスタ

**販売名（規格別）**：ベネクレクスタ錠100mg、ベネクレクスタ錠10mg、ベネクレクスタ錠50mg
<!-- brand-names:end -->

