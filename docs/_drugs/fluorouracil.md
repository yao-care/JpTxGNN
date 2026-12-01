---
layout: default
title: Fluorouracil
parent: モデル予測のみ
nav_order: 137
evidence_level: L5
indication_count: 10
monitor_inn: "Fluorouracil"
predicted_indications: ["botryoid-type embryonal rhabdomyosarcoma of the vagina", "rhabdomyosarcoma (disease)", "parameningeal embryonal rhabdomyosarcoma", "embryonal extrahepatic bile duct rhabdomyosarcoma", "prostate embryonal rhabdomyosarcoma", "extrahepatic bile duct rhabdomyosarcoma", "liver sarcoma", "sickle cell-hemoglobin d disease syndrome", "sickle cell-beta-thalassemia disease syndrome", "hereditary persistence of fetal hemoglobin-sickle cell disease syndrome"]
last_modified_at: 2026-11-24
description: "Fluorouracil：予測新適応症は膣のブドウ状型胚性横紋筋肉腫 (botryoid-type embryonal rhabdomyosarcoma of the vagin…（エビデンスレベル L5）。既存適応症：胃癌、肝癌、結腸・直腸癌、乳癌、膵癌、子宮頸癌、子宮体癌、卵巣癌、食道癌、肺癌、頭頸部癌、有棘細胞癌、基底細胞癌"
---

# Fluorouracil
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

## フルオロウラシル：各種固形癌から膣のブドウ状型胚性横紋筋肉腫へ
{: .text-alpha }

## 一言要約

フルオロウラシルは代謝拮抗薬タイプの抗悪性腫瘍薬で、元々胃癌、結腸・直腸癌、乳癌など多くの固形癌の治療に使用されてきました。
TxGNN モデルは**胚性横紋筋肉腫（膣のブドウ状型）(botryoid-type embryonal rhabdomyosarcoma of the vagina)** に有効である可能性を予測していますが、この疾患に直接関連する臨床試験や文献はありません。
隣接する**横紋筋肉腫**については、間接的な文献 4 編（古い総説と症例報告が中心）があるのみで、エビデンスは限定的です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 胃癌、肝癌、結腸・直腸癌、乳癌、膵癌、子宮頸癌、子宮体癌、卵巣癌、食道癌、肺癌、頭頸部癌、有棘細胞癌、基底細胞癌 |
| 予測新規適応症 | 膣のブドウ状型胚性横紋筋肉腫 (botryoid-type embryonal rhabdomyosarcoma of the vagina) |
| TxGNN 予測スコア | 0.9975 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 4 件／全 4 件） |
| 承認番号数 | 4 件（有効 4 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Fluorouracil の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「フルオロウラシルはヌクレオシド代謝阻害薬であり、デオキシリボ核酸（DNA）の合成を阻害し、またより低い程度ではあるがリボ核酸（RNA）の生成を阻害する。これらの作用は急速に増殖する細胞に影響を及ぼし、細胞死をもたらす可能性がある。フルオロウラシルは3つの主要な活性代謝物、すなわち5-フルオロ-2′-デオキシウリジン-5′-一リン酸（FdUMP）、5-フルオロウリジン-5′三リン酸（FUTP）及び5-フルオロ-2′-デオキシウリジン-5′-三リン酸（FdUTP）に変換される。」英語原文："Fluorouracil is a nucleoside metabolic inhibitor that interferes with the synthesis of deoxyribonucleic acid (DNA) and to a lesser extent inhibits the formation of ribonucleic acid (RNA); these affect rapidly growing cells and may lead to cell death. Fluorouracil is converted to three main active metabolites: 5-fluoro-2′-deoxyuridine-5′-monophosphate (FdUMP), 5-fluorouridine-5′triphosphate (FUTP) and 5-fluoro-2′-deoxyuridine-5′-triphosphate (FdUTP)."（[DailyMed: Favlyxa (fluorouracil) prescribing information, Avyxa Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1daf714b-704c-4bcc-b6e0-6f0eb2bfe66b)、版 2026-10-23、参照日 2026-11-19）。既知の情報によると、フルオロウラシルはチミジル酸合成酵素を阻害し、RNA/DNA に取り込まれる代謝拮抗薬であり、増殖の速い腫瘍細胞に作用すると考えられます。

横紋筋肉腫は増殖の速い肉腫であるため、この作用が理論上は有効に働く可能性があります。ただし、標準的な横紋筋肉腫の治療レジメンは 5-FU を中心としていません。したがって、この予測はモデルによる仮説の段階にとどまります。

同じ上位予測群には、横紋筋肉腫の他の亜型（傍髄膜性、肝外胆管、前立腺）や肝肉腫、鎌状赤血球症関連疾患も含まれています。これらもすべて予測のみ、または間接的な支持にとどまります。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

予測上位の疾患に直接対応する文献はありません。以下は、隣接する「横紋筋肉腫（疾患）」（予測順位 2）に対して検索された文献です。

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [3884137](https://pubmed.ncbi.nlm.nih.gov/3884137/) | 1985 | Review | Cancer | 小児肉腫（横紋筋肉腫を含む）における補助化学療法の価値を整理した総説 |
| [6277228](https://pubmed.ncbi.nlm.nih.gov/6277228/) | 1981 | Review | Ann Acad Med Singapore | 化学療法で治癒可能な進行癌の総説。横紋筋肉腫など小児癌を含む |
| [42483493](https://pubmed.ncbi.nlm.nih.gov/42483493/) | 2026 | Case series | Case Rep Oncol Med | 若年成人の舌横紋筋肉腫症例。シスプラチン＋5-FU は疾患進行となり、第 3 選択で奏効 |
| [3951398](https://pubmed.ncbi.nlm.nih.gov/3951398/) | 1986 | Cohort | Med Pediatr Oncol | 小児の未分化鼻咽頭癌の治療成績（横紋筋肉腫への直接的な知見ではない） |

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622412501 | フルオロウラシル注２５０ｍｇ「トーワ」 | 有効 |
| 622412601 | フルオロウラシル注１０００ｍｇ「トーワ」 １，０００ｍｇ | 有効 |

上表はデータ上の 4 件のうち 2 件です。

<!-- licenses:end -->

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 従来型細胞毒性薬（フルオロピリミジン系の代謝拮抗薬） |
| 骨髄抑制リスク | 中等度（知識グラフ上で好中球減少、血小板減少、白血球減少、無顆粒球症が禁忌関連疾患として挙がっている） |
| 催吐性分類 | 低〜中等度 |
| モニタリング項目 | CBC（分画含む）、肝腎機能、電解質、下痢・口内炎などの消化管毒性 |
| 取り扱い防護 | 細胞毒性薬取り扱い規程に従う必要あり |

詳細は添付文書の警告および注意事項を参照してください。

## 安全性に関する考慮事項

添付文書由来の警告・禁忌の情報は、今回のデータには含まれていません。以下は知識グラフ（PrimeKG）上の禁忌関連情報と相互作用情報です。

- **禁忌関連疾患（知識グラフ由来、添付文書の記載ではありません）**：腎疾患、肝疾患、胆嚢疾患、血小板減少症、好中球減少症、無顆粒球症、白血球減少症、下痢性疾患、活動性消化性潰瘍、咽頭炎、口内炎、ジヒドロピリミジン脱水素酵素（DPD）欠損症
- **薬物相互作用**：100 件が検出されました。主なものは次のとおりです。
  - 中等度：メトロニダゾール、チニダゾール
  - 軽度：シメチジン、レボフロキサシン
  - その他の多数の薬剤は重症度が不明です。

詳細は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測上位の疾患には直接の臨床試験や文献がなく、エビデンスはモデル予測のみ（L5）です。隣接する横紋筋肉腫でも、支持するのは古い総説と症例報告だけです。なお、添付文書の安全性情報は未取得です。

<!-- review:begin jp-lic-20261201s-fluorouracil-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「なお、日本では販売されており、4件の承認はいずれも有効です。ただし、」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-fluorouracil-1 -->

**進める場合に必要なもの：**
- PMDA 添付文書の警告・禁忌の取得と解析（必須）
- 作用機序（MOA）データの補完
- 横紋筋肉腫に対する 5-FU の前臨床・臨床データの体系的な調査
- 現行の標準レジメン（ビンクリスチン、アクチノマイシン D、シクロホスファミドなど）に対する上乗せ価値の評価
- DPD 欠損症の検査など、特定集団の安全性モニタリング計画
- 日本での販売状況の確認

<!-- review:begin jp-lic-20261106-fluorouracil-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「日本での販売状況（取り消し後の供給状況）の確認」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-fluorouracil-1 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「取り消し後の供給状況」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Favlyxa (fluorouracil) prescribing information, Avyxa Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1daf714b-704c-4bcc-b6e0-6f0eb2bfe66b) |
| 2026-12-01 | 「なお、日本では販売されており、4件の承認はいずれも有効です。ただし、」→なお、 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：5−FU

**販売名（規格別）**：フルオロウラシル注1000mg 1,000mg、フルオロウラシル注250mg
<!-- brand-names:end -->

