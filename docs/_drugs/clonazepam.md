---
layout: default
title: Clonazepam
parent: 中エビデンスレベル
nav_order: 92
evidence_level: L3
indication_count: 3
monitor_inn: "Clonazepam"
predicted_indications: ["restless legs syndrome", "insomnia (disease)", "trigeminal nerve neoplasm"]
last_modified_at: 2026-12-01
description: "Clonazepam：予測新適応症はむずむず脚症候群 (restless legs syndrome)（エビデンスレベル L3）。薬価基準の品目：10 件（現在収載 10 件）"
---

# Clonazepam
{: .fs-9 }

エビデンスレベル: **L3** | 予測適応症: **3** 件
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

## クロナゼパム：ベンゾジアゼピン系薬（GABA-A 受容体の抑制増強） → むずむず脚症候群 (restless legs syndrome)
{: .text-alpha }

## 一言要約

クロナゼパムは日本で「ランドセン」「リボトリール」などの商品名で流通しているベンゾジアゼピン系薬です。
TxGNN モデルは **むずむず脚症候群 (restless legs syndrome)** に有効である可能性を予測しており、予測スコアは 0.9965 でした。
この疾患を直接扱った文献が複数ありますが、臨床試験の登録はなく、エビデンスは中程度（L3）にとどまります。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 小型（運動）発作［ミオクロニー発作、失立（無動）発作、点頭てんかん（幼児けい縮発作、BNSけいれん等）］／精神運動発作／自律神経発作 |
| 予測新規適応症 | むずむず脚症候群 (restless legs syndrome) |
| TxGNN 予測スコア | 0.9965 |
| エビデンスレベル | L3 |
| 日本市販状況 | 販売中（有効な承認 10 件／全 10 件） |
| 承認番号数 | 10 件（有効 10 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-clonazepam-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（リボトリール錠0.5mg）の効能又は効果は「小型（運動）発作［ミオクロニー発作、失立（無動）発作、点頭てんかん（幼児けい縮発作、BNSけいれん等）］／精神運動発作／自律神経発作」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：リボトリール錠0.5mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00051573、2023年3月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00051573)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-clonazepam-1 -->

## この予測が妥当である理由

米国 FDA が承認した Clonazepam の添付文書（Prescribing Information）の「Clinical Pharmacology」の項によると（非公式訳）、「クロナゼパムが抗てんかん作用および抗パニック作用を示す正確な機序は不明であるが、中枢神経系における主要な抑制性神経伝達物質であるγ-アミノ酪酸（GABA）の作用を増強する能力に関連していると考えられている。」英語原文："The precise mechanism by which clonazepam exerts its antiseizure and antipanic effects is unknown, although it is believed to be related to its ability to enhance the activity of gamma aminobutyric acid (GABA), the major inhibitory neurotransmitter in the central nervous system."（[DailyMed: Klonopin (clonazepam) prescribing information, H2-Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cfa0d79a-843c-4b88-95a1-e9511d649ca1)、版 2025-12-01、参照日 2026-11-19）。ただし、クロナゼパムはベンゾジアゼピン系薬として GABA-A 受容体を介した抑制性神経伝達を増強することが知られています。これにより、感覚運動系の覚醒を抑え、睡眠の分断を減らす可能性があります。

むずむず脚症候群は、夜間の下肢不快感と動かしたい衝動により入眠や睡眠維持が妨げられる疾患です。そのため、睡眠を誘導・維持するベンゾジアゼピン系薬は、機序的に症状緩和に寄与し得ると考えられます。実際に文献では、クロナゼパムが本症の治療に使われてきたことが報告されています。

ただし、系統的レビューが示す裏付けは限定的です。最新のガイドラインも、クロナゼパムを第一選択薬より優先する立場をとっていません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [39324694](https://pubmed.ncbi.nlm.nih.gov/39324694/) | 2025 | ガイドライン（メタ解析に基づく） | J Clin Sleep Med | 米国睡眠医学会による、成人および小児のむずむず脚症候群・周期性四肢運動障害の治療に関する臨床診療ガイドライン |
| [28319266](https://pubmed.ncbi.nlm.nih.gov/28319266/) | 2017 | Meta-analysis（Cochrane レビュー） | Cochrane Database Syst Rev | ベンゾジアゼピン系薬（特にクロナゼパム）はむずむず脚症候群の症状に使われるが、有効性の根拠は限定的 |
| [38708125](https://pubmed.ncbi.nlm.nih.gov/38708125/) | 2024 | Review | Tremor Other Hyperkinet Mov | 成人のむずむず脚症候群と睡眠中の周期性四肢運動に対するクロナゼパムを含むベンゾジアゼピン系薬の歴史的概観。患者の約 25% がベンゾジアゼピン系薬を使用 |
| [36692194](https://pubmed.ncbi.nlm.nih.gov/36692194/) | 2023 | 系統的レビュー・メタ解析 | J Clin Sleep Med | むずむず脚症候群の周期性四肢運動に対し、どの薬剤カテゴリーが有効かを検討 |
| [18925578](https://pubmed.ncbi.nlm.nih.gov/18925578/) | 2008 | Review | Mov Disord | 国際運動障害学会タスクフォースによる、むずむず脚症候群治療薬のエビデンスレビュー |
| [11313161](https://pubmed.ncbi.nlm.nih.gov/11313161/) | 2001 | プラセボ対照試験 | Eur Neuropsychopharmacol | クロナゼパム 1 mg の睡眠・覚醒の質に対する急性効果を睡眠検査室で評価 |
| [6380197](https://pubmed.ncbi.nlm.nih.gov/6380197/) | 1984 | ランダム化二重盲検クロスオーバー試験（6 例） | Acta Neurol Scand | プラセボと比較し、睡眠の主観的質と下肢の異常感覚が有意に改善。長期効果は要確認 |
| [24363103](https://pubmed.ncbi.nlm.nih.gov/24363103/) | 2014 | Review | Neurotherapeutics | むずむず脚症候群の治療の変遷と薬剤クラスの概説 |
| [26874840](https://pubmed.ncbi.nlm.nih.gov/26874840/) | 2016 | Review | Curr Treat Options Neurol | 難治性むずむず脚症候群の治療選択肢 |
| [3510520](https://pubmed.ncbi.nlm.nih.gov/3510520/) | 1986 | Review | Am Fam Physician | むずむず脚症候群の臨床像と治療の概説 |

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620003652 | リボトリール細粒０．１％ | 有効 |
| 620003653 | リボトリール細粒０．５％ | 有効 |
| 620003654 | リボトリール錠０．５ｍｇ | 有効 |
| 620003655 | リボトリール錠１ｍｇ | 有効 |
| 620003656 | リボトリール錠２ｍｇ | 有効 |

上表はデータ上の 10 件のうち 5 件です。

<!-- licenses:end -->

## 安全性に関する考慮事項

- **薬物相互作用**：データ上、100 件の相互作用が記録されています。主なものは次のとおりです。
  - 重大（Major）：モルヒネ、モルヒネ（リポソーム製剤）
  - 中等度（Moderate）：ブプロピオン、アプレピタント、オメプラゾール、シメチジン、クラリスロマイシン、ドロナビノール、メトクロプラミド、ナビロン、アヘン、シブトラミン、テドグルチド
  - 軽微（Minor）：酸化マグネシウム、水酸化アルミニウム、炭酸カルシウムなどの制酸薬

その他の警告・禁忌については、添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- むずむず脚症候群を直接扱った文献はありますが、系統的レビューは裏付けを限定的とし、ガイドラインも第一選択薬としては推奨していません。
- 関連する臨床試験の登録がなく、添付文書に基づく安全性情報も未整備です。

**進める場合に必要なもの：**
- 添付文書（PMDA）の警告・禁忌の取得と解析
- 詳細な作用機序データ（MOA）の補充
- 既存の第一選択薬との比較、またはその併用を評価する臨床試験の設計
- 依存性や長期使用に関するリスク評価と、特定集団（高齢者など）の安全性モニタリング計画

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Klonopin (clonazepam) prescribing information, H2-Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cfa0d79a-843c-4b88-95a1-e9511d649ca1) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→小型（運動）発作［ミオクロニー発作、失立（無動）発作、点頭てんかん（幼児けい縮発作、BNS… | 訂正 | [添付文書（効能又は効果）：リボトリール錠0.5mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00051573、2023年3月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00051573)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ランドセン、リボトリール

**販売名（規格別）**：ランドセン細粒0.1%、ランドセン細粒0.5%、ランドセン錠0.5mg、ランドセン錠1mg、ランドセン錠2mg、リボトリール細粒0.1%、リボトリール細粒0.5%、リボトリール錠0.5mg、リボトリール錠1mg、リボトリール錠2mg
<!-- brand-names:end -->

