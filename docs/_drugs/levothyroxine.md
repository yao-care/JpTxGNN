---
layout: default
title: Levothyroxine
parent: モデル予測のみ
nav_order: 186
evidence_level: L5
indication_count: 4
monitor_inn: "Levothyroxine"
predicted_indications: ["renal hypodysplasia/aplasia", "bilateral renal agenesis", "Potter sequence", "Carney complex"]
last_modified_at: 2026-12-01
description: "Levothyroxine：予測新適応症は腎低形成/無形成 (renal hypodysplasia/aplasia)（エビデンスレベル L5）。既存適応症：粘液水腫、クレチン病、甲状腺機能低下症（原発性及び下垂体性）、甲状腺腫"
---

# Levothyroxine
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **4** 件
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

## レボチロキシン：甲状腺機能低下症から腎低形成/無形成へ
{: .text-alpha }

## 一言要約

レボチロキシンは甲状腺ホルモン補充薬で、日本では甲状腺機能低下症の治療に使われています。
TxGNN モデルは**腎低形成/無形成 (renal hypodysplasia/aplasia)** に有効である可能性を予測していますが、
現在、この方向性を支持する**臨床試験は 0 件、文献は 0 編**で、モデル予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 粘液水腫、クレチン病、甲状腺機能低下症（原発性及び下垂体性）、甲状腺腫（静注液は粘液水腫性昏睡、経口製剤による治療が適さない甲状腺機能低下症） |
| 予測新規適応症 | 腎低形成/無形成 (renal hypodysplasia/aplasia) |
| TxGNN 予測スコア | 0.9967 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 14 件／全 14 件） |
| 承認番号数 | 14 件（有効 14 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201o-levothyroxine-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／甲状腺ホルモン補充薬（甲状腺機能低下症）」でした。訂正：添付文書（チラーヂンS錠12.5μg、チラーヂンS静注液200μg）の効能・効果は「粘液水腫、クレチン病、甲状腺機能低下症（原発性及び下垂体性）、甲状腺腫（静注液は粘液水腫性昏睡、経口製剤による治療が適さない甲状腺機能低下症）」です。「甲状腺ホルモン補充薬（甲状腺機能低下症）」は効能・効果ではなく薬効分類の名称（KEGG の薬効分類）です（2026-12-01 確認）。出典：[添付文書（効能または効果）：チラーヂンS錠12.5μg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00060631）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00060631)；[添付文書（効能または効果）：チラーヂンS静注液200μg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00068744）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00068744)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-levothyroxine-1 -->

その他の予測候補（いずれも L5、臨床試験・文献なし、Hold）：

| 順位 | 予測疾患 | TxGNN 予測スコア |
|------|---------|----------------|
| 2 | 両側腎無形成 (bilateral renal agenesis) | 0.9960 |
| 3 | ポッター系列 (Potter sequence) | 0.9933 |
| 4 | カーニー複合 (Carney complex) | 0.9918 |

## この予測が妥当である理由

米国 FDA が承認した Levothyroxine の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「甲状腺ホルモンは、DNA転写及びタンパク質合成の制御を通じてその生理作用を発揮する。トリヨードチロニン（T3）及びL-チロキシン（T4）は細胞核内に拡散し、DNAに結合している甲状腺受容体タンパク質に結合する。」英語原文："Thyroid hormones exert their physiologic actions through control of DNA transcription and protein synthesis. Triiodothyronine (T3) and L-thyroxine (T4) diffuse into the cell nucleus and bind to thyroid receptor proteins attached to DNA."（[DailyMed: Levoxyl (levothyroxine sodium) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=758588c3-c63e-491b-0aa2-4f50d80cb174)、版 2026-11-06、参照日 2026-11-19）。既知の情報によると、レボチロキシンは甲状腺ホルモン（T4）の補充薬で、甲状腺機能低下症での有効性が確立しています。甲状腺ホルモンは正常な成長や臓器発達を支える役割を持ちます。

しかし、腎低形成/無形成は先天的な構造発達異常であり、レボチロキシンがこれを治療できるという確立した機序はありません。今回の関連付けは TxGNN モデル（深層学習）の予測のみに依拠しており、そのスコアはモデルが関連する疾患間で学習した類似性を反映している可能性があるにとどまり、生物学的な根拠ではありません。機序的な妥当性は現時点で裏付けられていません。

上位候補の他の疾患についても同様です。両側腎無形成は臓器そのものが欠損しており、ホルモン補充では構造を回復できません。ポッター系列は腎不全や腎無形成に伴う羊水過少が原因で、レボチロキシンは根本原因に作用しません。カーニー複合は内分泌腫瘍を伴い、甲状腺との緩やかな関連はあるものの、原因である PKA シグナル異常を標的とせず、有効性を示す根拠もありません。

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620515902 | チラーヂンＳ錠５０μｇ | 有効 |
| 612430006 | レボチロキシンナトリウム５０μｇ錠 | 有効 |
| 610444168 | レボチロキシンナトリウム錠 １００μｇ | 有効 |
| 622169701 | チラーヂンＳ錠７５μｇ | 有効 |
| 620516002 | チラーヂンＳ錠２５μｇ | 有効 |

上表はデータ上の 14 件のうち 5 件です。

<!-- licenses:end -->

承認には、上表の錠剤のほか散剤（チラーヂンＳ散 0.01％）や静注液（チラーヂンＳ静注液 200μg 1mL）も含まれます。

## 安全性に関する考慮事項

- **薬物相互作用**（100 件中、主なもの）：
  - 糖尿病治療薬（アカルボース、メトホルミン、ピオグリタゾン、アログリプチン、カナグリフロジン、ダパグリフロジン、エンパグリフロジン、クロルプロパミド、アルビグルチド、デュラグルチド）：中等度
  - 制酸薬・胃酸分泌抑制薬（オメプラゾール、ラベプラゾール、デクスランソプラゾール）：中等度。シメチジンは軽度
  - カルシウム製剤・マグネシウム製剤（リン酸カルシウム、酢酸カルシウム、酸化マグネシウム）：中等度
  - 交感神経刺激薬（エピネフリン、イソメプテン、ジエチルプロピオン）：中等度
- **ナレッジグラフ上の禁忌関係**（添付文書の記載ではありません）：高血圧、下垂体機能低下症、成長ホルモン欠損症、性腺機能低下症、骨粗鬆症、糖尿病、糖尿病性ケトアシドーシス、冠動脈疾患、心筋梗塞、胸腺疾患などが記録されています。

警告・禁忌の詳細は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測された 4 疾患のいずれにも臨床試験や文献がなく、エビデンスは L5（モデル予測のみ）です。また、腎の先天的構造異常に対してレボチロキシンが作用する機序は想定しにくい状況です。

**進める場合に必要なもの：**
- 添付文書（PMDA）の警告・禁忌情報の取得と整理
- 詳細な作用機序データ（MOA）の取得
- 腎低形成/無形成に対する前臨床研究や機序研究による裏付け
- 甲状腺ホルモンと腎発達の関連を示す文献調査
- 投与経路や対象集団の適合性評価

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書の抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Levoxyl (levothyroxine sodium) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=758588c3-c63e-491b-0aa2-4f50d80cb174) |
| 2026-12-01 | クイック概要「既存適応症」：甲状腺ホルモン補充薬（甲状腺機能低下症）→粘液水腫、クレチン病、甲状腺機能低下症（原発性及び下垂体性）、甲状腺腫（静注液は… | 訂正 | [添付文書（効能または効果）：チラーヂンS錠12.5μg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00060631）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00060631)；[添付文書（効能または効果）：チラーヂンS静注液200μg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00068744）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00068744)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：甲状腺ホルモン補充薬（甲状腺機能低下症）→粘液水腫、クレチン病、甲状腺機能低下症（原発性及び下垂体性）、甲状腺腫 | 訂正 | [添付文書（効能または効果）：チラーヂンS錠12.5μg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00060631）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00060631)；[添付文書（効能または効果）：チラーヂンS静注液200μg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00068744）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00068744)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：チラーヂン

**販売名（規格別）**：チラーヂンS散0.01%、チラーヂンS錠100μg、チラーヂンS錠12.5μg、チラーヂンS錠25μg、チラーヂンS錠50μg、チラーヂンS錠75μg、チラーヂンS静注液200μg 1mL、レボチロキシンNa錠25μg、レボチロキシンNa錠50μg、レボチロキシンナトリウム25μg錠、レボチロキシンナトリウム50μg錠、レボチロキシンナトリウム錠 100μg、レボチロキシンナトリウム錠 12.5μg、レボチロキシンナトリウム錠 75μg
<!-- brand-names:end -->

