---
layout: default
title: Flecainide
parent: モデル予測のみ
nav_order: 135
evidence_level: L5
indication_count: 9
monitor_inn: "Flecainide"
predicted_indications: ["stroke disorder", "sick sinus syndrome 2, autosomal dominant", "ABri amyloidosis", "sarcoglycanopathy", "Wildervanck syndrome", "macrocephaly, dysmorphic facies, and psychomotor retardation", "duodenal obstruction", "cerebrovascular disorder", "nephrogenic syndrome of inappropriate antidiuresis"]
last_modified_at: 2026-12-01
description: "Flecainide：予測新適応症は脳卒中 (stroke disorder)（エビデンスレベル L5）。薬価基準の品目：12 件（現在収載 10 件）"
---

# Flecainide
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

## Flecainide: 脳卒中 (stroke disorder)
{: .text-alpha }

## 一言要約

フレカイニドはクラス 1C のナトリウムチャネル遮断薬で、日本では抗不整脈薬として使用されています。
TxGNN モデルは**脳卒中 (stroke disorder)** に有効である可能性を予測していますが、脳卒中そのものを直接検討した研究はなく、エビデンスレベルは **L5**（モデル予測のみ）です。
心房細動での洞調律維持を介した間接的な関連を扱う臨床試験 1 件と文献が見つかっているにとどまります。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 内服：他の抗不整脈薬が使用できないか無効の場合の頻脈性不整脈（発作性心房細動・粗動、心室性；小児は発作性上室性を含む）／注射：緊急治療を要する頻脈性不整脈 |
| 予測新規適応症 | 脳卒中 (stroke disorder) |
| TxGNN 予測スコア | 0.9991 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 10 件／全 12 件） |
| 承認番号数 | 12 件（有効 10 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-flecainide-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（タンボコール錠50mg、タンボコール静注50mg）の効能又は効果は「内服：他の抗不整脈薬が使用できないか無効の場合の頻脈性不整脈（発作性心房細動・粗動、心室性；小児は発作性上室性を含む）／注射：緊急治療を要する頻脈性不整脈」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：タンボコール錠50mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00070174、2021年12月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00070174)；[添付文書（効能又は効果）：タンボコール静注50mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00055029、2023年5月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00055029)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-flecainide-1 -->

## この予測が妥当である理由

米国 FDA が承認した Flecainide の添付文書（Prescribing Information）の「Clinical Pharmacology」の項によると（非公式訳）、「フレカイニドは局所麻酔作用を有し、膜安定化作用を有する（クラス1）抗不整脈薬群に属する。フレカイニドはIC群抗不整脈薬に特徴的な電気生理学的作用を有する。電気生理学 ヒトにおいて、フレカイニドは心臓のすべての部位において用量依存的な心内伝導の低下をもたらし、その作用はヒス-プルキンエ系（H-V伝導）で最も大きい。」英語原文："Flecainide has local anesthetic activity and belongs to the membrane stabilizing (Class 1) group of antiarrhythmic agents; it has electrophysiologic effects characteristic of the IC class of antiarrhythmics. Electrophysiology In man, flecainide produces a dose-related decrease in intracardiac conduction in all parts of the heart with the greatest effect on the His-Purkinje system (H-V conduction)."（[DailyMed: flecainide acetate prescribing information, Amneal Pharmaceuticals of New York LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ee9595d5-08a1-4529-9215-ddc3c7f929c4)、版 2026-06-11、参照日 2026-11-19）。既知の情報によると、フレカイニドはクラス 1C のナトリウムチャネル遮断薬で、心房細動における洞調律の維持に用いられます。

心房細動は心原性塞栓による脳卒中の主要な危険因子です。そのため、リズムコントロールを通じて脳卒中リスクが間接的に下がる可能性は考えられます。ただし、フレカイニドに直接的な神経保護作用や脳卒中治療の機序はありません。

また、構造的心疾患や虚血性心疾患のある患者では使用が制限されます。脳卒中患者は血管系の合併症を持つことが多く、適用できる集団は限られると考えられます。

## 臨床試験エビデンス

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT05213104](https://clinicaltrials.gov/study/NCT05213104) | Phase 3 | 実施中（募集終了） | 186 | 卵円孔開存 (PFO) 閉鎖術後の心房性不整脈・頻拍リスクをフレカイニドで低下させられるかを検討。評価項目は脳卒中ではなく不整脈で、結果は未報告 |

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [38702961](https://pubmed.ncbi.nlm.nih.gov/38702961/) | 2024 | RCT | Europace | EAST-AFNET 4 試験における、早期リズムコントロールとしての Na チャネル遮断薬（フレカイニド等）の長期安全性と有効性 |
| [37109225](https://pubmed.ncbi.nlm.nih.gov/37109225/) | 2023 | RCT（パイロット） | J Clin Med | 特発性心室期外収縮に対するカルベジロールとフレカイニドの比較 |
| [25430048](https://pubmed.ncbi.nlm.nih.gov/25430048/) | 2014 | Review | BMJ Clin Evid | 急性発症の心房細動は脳卒中・心不全のリスクを高める。治療選択肢の整理 |
| [19265095](https://pubmed.ncbi.nlm.nih.gov/19265095/) | 2009 | Review | Chest | 心房細動の急性期管理（レートコントロールとリズムコントロール） |
| [38551548](https://pubmed.ncbi.nlm.nih.gov/38551548/) | 2024 | Cohort | JACC Clin Electrophysiol | 非虚血性心筋症で ICD 装着例における、クラス 1C 薬による心室期外収縮の抑制 |
| [35114252](https://pubmed.ncbi.nlm.nih.gov/35114252/) | 2022 | 基礎研究 | J Mol Cell Cardiol | 心房の Na チャネルの生物物理学的性質により、フレカイニドが心房で有効性を高める機序 |

いずれも心房性・心室性不整脈を扱うもので、フレカイニドの脳卒中に対する効果を直接検証した研究ではありません。

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 612120303 | タンボコール錠５０ｍｇ | 有効 |
| 612120304 | タンボコール錠１００ｍｇ | 有効 |
| 622694101 | フレカイニド酢酸塩錠５０ｍｇ「ＴＥ」 | 薬価削除（2026-03-31） |
| 622644101 | フレカイニド酢酸塩錠５０ｍｇ「ＫＯ」 | 有効 |
| 622633003 | フレカイニド酢酸塩錠５０ｍｇ「ＶＴＲＳ」 | 有効 |

上表はデータ上の 12 件のうち 5 件です。

<!-- licenses:end -->

データには細粒、錠剤、静注剤の品目があります。件数と状態はクイック概要と上表のとおりです。

<!-- review:begin jp-lic-20261201s-flecainide-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「承認は全 12 件で、細粒、錠剤、静注剤があります。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-flecainide-1 -->

<!-- review:begin jp-lf-20261225-flecainide-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Flecainide のデータには医薬品コードが 12 件あり、うち有効が 10 件、薬価基準から削除済みが 2 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 細粒１０％ | 1 |
| 規格・剤形 | 錠５０ｍｇ「ＶＴＲＳ」 | 1 |
| 規格・剤形 | 錠１００ｍｇ | 1 |
| 規格・剤形 | 錠５０ｍｇ | 1 |
| 規格・剤形 | 錠５０ｍｇ「ＫＯ」 | 1 |
| 規格・剤形 | 錠５０ｍｇ（選） | 1 |
| 規格・剤形 | 錠１００ｍｇ（選） | 1 |
| 規格・剤形 | 錠１００ｍｇ「ＶＴＲＳ」 | 1 |
| 規格・剤形 | ほか 2 種類 | 2 |
| 単剤／配合剤 | 単剤 | 10 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 10 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-flecainide-1 -->

## 安全性に関する考慮事項

- **禁忌が示唆される病態**：腎疾患、肝疾患、胆嚢疾患、低カリウム状態、心筋梗塞、冠動脈血栓症、房室ブロック、洞不全症候群などが、禁忌に関連する病態として挙げられています。これは添付文書の記載ではないため、実際の禁忌は添付文書で確認が必要です。
- **薬物相互作用**（全 100 件中の主なもの）：
  - 重大 (Major)：ドラセトロン、エリグルスタット
  - 中等度 (Moderate)：クラリスロマイシン、レボフロキサシン、シメチジン、ファモチジン、ブプロピオン、ロルカセリンなど

## 結論と次のステップ

**決定：Hold**

**理由：**
- 脳卒中を直接検討した研究はなく、関連する試験・文献は心房性不整脈のリズムコントロールを扱うものにとどまるため、エビデンスレベルは L5 です。
- 脳卒中に対する直接的な機序もなく、構造的心疾患や虚血性心疾患での使用制限が、脳卒中患者への適用の障壁になります。

**進める場合に必要なもの：**
- フレカイニドの脳卒中予防・治療効果を直接評価する臨床研究（試験や観察研究）
- NCT05213104 の結果確認（不整脈抑制が脳卒中関連の転帰に結びつくかの検討）
- 詳細な作用機序データ（MOA）
- 添付文書に基づく警告・禁忌の整理
- 対象集団の安全性評価（構造的心疾患、虚血性心疾患、腎・肝機能障害）

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: flecainide acetate prescribing information, Amneal Pharmaceuticals of New York LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ee9595d5-08a1-4529-9215-ddc3c7f929c4) |
| 2026-12-01 | 「承認は全 12 件で、細粒、錠剤、静注剤があります。」→データには細粒、錠剤、静注剤の品目があります。件数と状態はクイック概要と上表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→内服：他の抗不整脈薬が使用できないか無効の場合の頻脈性不整脈（発作性心房細動・粗動、心室性… | 訂正 | [添付文書（効能又は効果）：タンボコール錠50mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00070174、2021年12月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00070174)；[添付文書（効能又は効果）：タンボコール静注50mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00055029、2023年5月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00055029)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 10 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**販売名（規格別）**：タンボコール細粒10%、タンボコール錠100mg、タンボコール錠50mg、タンボコール静注50mg 5mL、フレカイニド酢酸塩錠100mg、フレカイニド酢酸塩錠50mg
<!-- brand-names:end -->

