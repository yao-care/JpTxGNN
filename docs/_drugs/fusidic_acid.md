---
layout: default
title: Fusidic Acid
parent: モデル予測のみ
nav_order: 162
evidence_level: L5
indication_count: 10
monitor_inn: "Fusidic acid"
predicted_indications: ["exposure keratitis", "non-human animal disease", "otitis externa", "postinfectious vasculitis", "post-bacterial disorder", "post-infectious syndrome", "infective urethral stricture", "Chagas cardiomyopathy", "infection-related hemolytic uremic syndrome", "parasitic eyelid infestation"]
last_modified_at: 2026-12-01
description: "Fusidic Acid：予測新適応症は露出性角膜炎 (exposure keratitis)（エビデンスレベル L5）。薬価基準の品目：1 件（現在収載 1 件）"
---

# Fusidic Acid
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **10** 件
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

## フシジン酸：細菌のタンパク質合成阻害薬 → 露出性角膜炎 (exposure keratitis)
{: .text-alpha }

## 一言要約

フシジン酸は、細菌の伸長因子 G (EF-G) を阻害してタンパク質合成を止める抗菌薬で、主にグラム陽性菌に作用します。
TxGNN モデルは**露出性角膜炎 (exposure keratitis)** に有効である可能性を予測していますが、この疾患を直接検討した臨床試験や文献はなく、裏付けはモデル予測のみです。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 感性ブドウ球菌による表在性皮膚感染症、深在性皮膚感染症、慢性膿皮症、外傷・熱傷及び手術創等の二次感染 |
| 予測新規適応症 | 露出性角膜炎 (exposure keratitis) |
| TxGNN 予測スコア | 0.9995 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 1 件／全 1 件） |
| 承認番号数 | 1 件（有効 1 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-fusidic_acid-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（フシジンレオ軟膏2％）の効能又は効果は「感性ブドウ球菌による表在性皮膚感染症、深在性皮膚感染症、慢性膿皮症、外傷・熱傷及び手術創等の二次感染」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：フシジンレオ軟膏2％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00054831、2024年7月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00054831)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-fusidic_acid-1 -->

## この予測が妥当である理由

ChEMBL（EMBL-EBI）に登録されている Fusidic Acid の作用機序（非公式訳）：「伸長因子G阻害薬」。英語原文："Elongation factor G inhibitor"（[ChEMBL CHEMBL374975 (fusidic acid): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL374975)、CC BY-SA 3.0、参照日 2026-11-19）。ただし、フシジン酸は細菌の伸長因子 G を阻害してタンパク質合成を妨げる抗菌薬として知られており、黄色ブドウ球菌などのグラム陽性菌に活性があります。

露出性角膜炎は、まぶたが十分に閉じず角膜が乾燥して起こる疾患で、本質は乾燥による障害です。そのため、フシジン酸が効く可能性があるのは、角膜が傷んだ後に細菌の二次感染が加わった場合に限られると考えられます。この疾患そのものへの有効性を示す直接の根拠はありません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

予測疾患を直接扱った文献はありません。以下は眼の感染症に関する関連報告で、フシジン酸の治療効果を検証したものではありません。

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [31246677](https://pubmed.ncbi.nlm.nih.gov/31246677/) | 2019 | Case series | Cornea | Tsukamurella 属による眼感染症の症例集積。臨床像、危険因子、治療、転帰を検討 |

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620007752 | フシジンレオ軟膏２％ ２０ｍｇ | 有効 |

<!-- licenses:end -->

## 安全性に関する考慮事項

安全性情報については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
露出性角膜炎を直接検討した臨床試験や文献がなく、根拠は TxGNN の予測のみです（L5）。この疾患は主に乾燥性の障害であり、抗菌作用との機序的な結びつきも限定的です。

**進める場合に必要なもの：**
- 露出性角膜炎に伴う細菌性角膜炎に対するフシジン酸の有効性を検討した臨床研究または前臨床データ
- 詳細な作用機序データ（MOA）
- 添付文書の警告・禁忌の確認（眼科用途での安全性を含む）
- 眼科用剤形（点眼剤など）の利用可否の確認

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を ChEMBL データベースの抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え（2026-11-20 改訂、旧版は記録に保存） | [ChEMBL CHEMBL374975 (fusidic acid): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL374975) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→感性ブドウ球菌による表在性皮膚感染症、深在性皮膚感染症、慢性膿皮症、外傷・熱傷及び手術創等… | 訂正 | [添付文書（効能又は効果）：フシジンレオ軟膏2％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00054831、2024年7月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00054831)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：フシジンレオ

**販売名（規格別）**：フシジンレオ軟膏2% 20mg
<!-- brand-names:end -->

