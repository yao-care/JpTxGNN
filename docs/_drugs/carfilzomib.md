---
layout: default
title: Carfilzomib
parent: モデル予測のみ
nav_order: 61
evidence_level: L5
indication_count: 5
monitor_inn: "Carfilzomib"
predicted_indications: ["CMM7", "pediatric leptomeningeal melanoma", "epithelioid cell uveal melanoma", "vulvar melanoma (disease)", "melanoma"]
last_modified_at: 2026-11-24
description: "Carfilzomib：予測新適応症はCMM7（エビデンスレベル L5）。既存適応症：形質細胞性骨髄腫（多発性骨髄腫）"
---

# Carfilzomib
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

## カルフィルゾミブ：多発性骨髄腫から CMM7 へ
{: .text-alpha }

## 一言要約

カルフィルゾミブは不可逆的プロテアソーム阻害薬で、元々形質細胞性骨髄腫（多発性骨髄腫）の治療に使用されていました。
TxGNN モデルは **CMM7** に有効である可能性を予測しています（スコア上位 5 件には各種メラノーマも含まれます）。
ただし、臨床試験は **0 件**、文献は予測上位のうちメラノーマで **4 編**（いずれも in vitro／計算研究）のみで、現時点ではモデル予測の段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 形質細胞性骨髄腫（多発性骨髄腫） |
| 予測新規適応症 | CMM7 |
| TxGNN 予測スコア | 0.9937 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 2 件／全 2 件） |
| 承認番号数 | 2 件（有効 2 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Carfilzomib の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「カルフィルゾミブはテトラペプチドエポキシケトン系プロテアソーム阻害薬であり、26Sプロテアソーム内のタンパク質分解コア粒子である20SプロテアソームのN末端スレオニン含有活性部位に不可逆的に結合する。カルフィルゾミブは、in vitroにおいて固形腫瘍細胞及び血液腫瘍細胞に対して増殖抑制作用及びアポトーシス促進作用を示した。」英語原文："Carfilzomib is a tetrapeptide epoxyketone proteasome inhibitor that irreversibly binds to the N-terminal threonine-containing active sites of the 20S proteasome, the proteolytic core particle within the 26S proteasome. Carfilzomib had antiproliferative and proapoptotic activities in vitro in solid and hematologic tumor cells."（[DailyMed: Kyprolis (carfilzomib) prescribing information, Onyx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ea66eb30-e665-4693-99a1-a9d3b4bbe2d6)、版 2025-06-18、参照日 2026-11-19）。既知の情報によると、カルフィルゾミブは不可逆的プロテアソーム阻害薬であり、多発性骨髄腫での使用が知られています。プロテアソーム阻害は腫瘍細胞の生存経路を妨げるため、他の腫瘍にも理論上は適用可能です。

ただし、CMM7 に対して機序的な関連を裏付ける具体的な根拠は、今回のデータにはありません。高い予測スコアはモデル上の予測にとどまります。

参考として、予測上位には次の疾患も挙がっています。

| 順位 | 疾患 | スコア | エビデンスレベル |
|------|------|--------|----------------|
| 2 | 小児軟髄膜メラノーマ | 0.9930 | L5 |
| 3 | 類上皮細胞型ぶどう膜メラノーマ | 0.9923 | L5 |
| 4 | 外陰部メラノーマ | 0.9919 | L5 |
| 5 | メラノーマ | 0.9903 | L4 |

メラノーマ全般については、ボルテゾミブとの併用で B16-F1 メラノーマ細胞のアポトーシスが増強されたという前臨床報告があり、プロテアソーム阻害が腫瘍細胞の生存を妨げる可能性が示唆されます。ただし、臨床試験はありません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

CMM7 に関する文献はありません。以下は、予測第 5 位のメラノーマに関する文献です（いずれも前臨床または計算研究）。

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [33671902](https://pubmed.ncbi.nlm.nih.gov/33671902/) | 2021 | In vitro | Biology | カルフィルゾミブとボルテゾミブの併用が B16-F1 メラノーマ細胞でカスパーゼ活性化を伴うアポトーシスを増強 |
| [36134605](https://pubmed.ncbi.nlm.nih.gov/36134605/) | 2023 | In vitro（計算） | J Biomol Struct Dyn | 複数のがん種を対象とした、キナーゼ標的に対するドッキングと動的シミュレーションによる再利用研究 |
| [31540997](https://pubmed.ncbi.nlm.nih.gov/31540997/) | 2019 | In vitro | Mol Cancer Res | ZFAND2A（AIRAP）がメラノーマの細胞生存を調節し、E3 リガーゼ cIAP2 が関与 |
| [27016342](https://pubmed.ncbi.nlm.nih.gov/27016342/) | 2016 | In vitro | Matrix Biol | ボルテゾミブやカルフィルゾミブが NF-κB 経路を介してヘパラナーゼ発現を誘導し、腫瘍の悪性化に関与する可能性 |

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622509601 | カイプロリス点滴静注用４０ｍｇ | 有効 |
| 622509501 | カイプロリス点滴静注用１０ｍｇ | 有効 |

<!-- licenses:end -->

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 分子標的薬（プロテアソーム阻害薬） |

骨髄抑制リスク、催吐性、モニタリング項目、取り扱い防護については、添付文書の警告および注意事項を参照してください。

## 安全性に関する考慮事項

- **薬物相互作用**：相互作用が 100 件登録されており、以下は主なものです（今回取得した 20 件中）。
  - **Major**：オキサンドロロン、オキシメトロン、スタノゾロール、デフェリプロン、サマリウム（153Sm）レキシドロナム、人血液凝固因子製剤（遺伝子組換え第 VIII 因子、第 VIIa 因子、ヒト第 X 因子、フォン・ヴィレブランド因子）、アミノカプロン酸、アバトロンボパグ、ヒト C1 エステラーゼ阻害薬、コネスタットアルファ
  - **Moderate**：メトロニダゾール、ナルトレキソン、ロスバスタチン、シンバスタチン、チニダゾール、パリフェルミン、塩化ストロンチウム Sr-89

警告・禁忌については、添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測上位の疾患（CMM7、各種メラノーマ）には臨床試験がなく、文献も前臨床・計算研究のみです。CMM7 に至っては機序的根拠もないため、現時点では評価を進める根拠が不十分です。

<!-- review:begin jp-lic-20261106-carfilzomib-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「CMM7 に至っては機序的根拠もないため、現時点では評価を進める根拠が不十分です。さらに、日本の販売承認はすでに取り消されており、添付文書の安全性情報も確認できていません。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-carfilzomib-1 -->

**進める場合に必要なもの：**
- 添付文書（PMDA）の警告・禁忌情報の取得（安全性評価に必須）
- DrugBank から詳細な作用機序（MOA）データを取得
- CMM7 の疾患定義の確認と、機序的関連性の検証
- メラノーマ（特にぶどう膜型など亜型）での追加の前臨床試験（in vivo など）

<!-- review:begin jp-lic-20261106-carfilzomib-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「メラノーマ（特にぶどう膜型など亜型）での追加の前臨床試験（in vivo など）／日本での販売承認取り消しの経緯の確認（他剤形・他社での提供状況を含む）」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-carfilzomib-2 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「さらに、日本の販売承認はすでに取り消されており、添付文書の安全性情報も確認できていません」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「日本での販売承認取り消しの経緯の確認（他剤形・他社での提供状況を含む」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Kyprolis (carfilzomib) prescribing information, Onyx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ea66eb30-e665-4693-99a1-a9d3b4bbe2d6) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：カイプロリス

**販売名（規格別）**：カイプロリス点滴静注用10mg、カイプロリス点滴静注用40mg
<!-- brand-names:end -->

