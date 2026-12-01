---
layout: default
title: Olmesartan
parent: モデル予測のみ
nav_order: 225
evidence_level: L5
indication_count: 10
monitor_inn: "olmesartan"
predicted_indications: ["Prinzmetal angina", "hypotrichosis simplex of the scalp", "migraine disorder", "alopecia", "pulmonary hypertension", "congenital hypotrichosis milia", "diffuse alopecia areata", "migraine with brainstem aura", "kyphoscoliotic heart disease", "open-angle glaucoma"]
last_modified_at: 2026-12-01
description: "Olmesartan：予測新適応症は異型狭心症 (Prinzmetal angina)（TxGNN 最上位）／エビデンス最多：片頭痛 (migraine disorder)（エビデンスレベル L5）。既存適応症：高血圧症"
---

# Olmesartan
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

## オルメサルタン：血圧降下薬（アンジオテンシンII受容体拮抗薬）から異型狭心症へ
{: .text-alpha }

## 一言要約

オルメサルタンは、元々高血圧治療に使われるアンジオテンシンII受容体拮抗薬（ARB）です。
TxGNN モデルの予測スコア最上位は**異型狭心症 (Prinzmetal angina)** ですが、この疾患には臨床試験も文献もありません。実際の研究エビデンスが最も揃っているのは**片頭痛 (migraine disorder)** で、**3 編の文献**（メタアナリシス 1 編、コホート研究 1 編、レビュー 1 編）があります。このレポートでは、エビデンスのある片頭痛を中心に評価します。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 高血圧症 |
| 予測新規適応症 | 異型狭心症 (Prinzmetal angina)（TxGNN 最上位）／エビデンス最多：片頭痛 (migraine disorder) |
| TxGNN 予測スコア | 異型狭心症 0.9984、片頭痛 0.9964 |
| エビデンスレベル | 異型狭心症 L5、片頭痛 L3 |
| 日本市販状況 | 販売中（有効な承認 19 件以上） |
| 承認番号数 | 20 件以上 |
| 推奨決定 | 異型狭心症：Hold／片頭痛：Hold（研究課題として継続） |

<!-- review:begin jp-lic-20261201o-olmesartan-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／血圧降下薬、アンジオテンシンII受容体拮抗薬（高血圧）」でした。訂正：添付文書（オルメテックOD錠5mg）の効能・効果は「高血圧症」です。「血圧降下薬、アンジオテンシンII受容体拮抗薬（高血圧）」は効能・効果ではなく薬効分類の名称（KEGG の薬効分類）です（2026-12-01 確認）。出典：[添付文書（効能または効果）：オルメテックOD錠5mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00066720）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00066720)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-olmesartan-1 -->

## この予測が妥当である理由

米国 FDA が承認した Olmesartan の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「アンジオテンシンIIは、アンジオテンシン変換酵素（ACE、キニナーゼII）が触媒する反応によりアンジオテンシンIから生成される。アンジオテンシンIIはレニン-アンジオテンシン系の主要な昇圧物質であり、その作用には血管収縮、アルドステロンの合成および分泌の促進、心刺激ならびに腎におけるナトリウムの再吸収が含まれる。[…] オルメサルタンは、血管平滑筋のAT 1受容体へのアンジオテンシンIIの結合を選択的に阻害することにより、アンジオテンシンIIの血管収縮作用を阻害する。」英語原文："Angiotensin II is formed from angiotensin I in a reaction catalyzed by angiotensin converting enzyme (ACE, kininase II). Angiotensin II is the principal pressor agent of the renin-angiotensin system, with effects that include vasoconstriction, stimulation of synthesis and release of aldosterone, cardiac stimulation and renal reabsorption of sodium. […] Olmesartan blocks the vasoconstrictor effects of angiotensin II by selectively blocking the binding of angiotensin II to the AT 1 receptor in vascular smooth muscle."（[DailyMed: Benicar (olmesartan medoxomil) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dc3f1fd4-5578-4c5d-be7b-12e3f8f3e7df)、版 2025-09-23、参照日 2026-12-01）。既知の情報によると、オルメサルタンは AT1 受容体を遮断し、アンジオテンシンII による血管収縮を抑える ARB です。高血圧での有効性が確立されています。

**片頭痛**：アンジオテンシンIIの遮断は、脳血管の緊張や神経性炎症を調節する可能性があります。ACE 阻害薬や ARB に片頭痛予防の兆候が報告されています。ただし、報告の多くは高血圧患者が対象です。効果の一部は血圧低下によるものかもしれません。

**異型狭心症**：AT1 遮断により、冠動脈攣縮に関わる血管収縮が軽減される可能性があります。しかし理論上の推測にとどまり、臨床・文献エビデンスはありません。

予測上位には毛髪疾患（低毛症、脱毛症など）も多く含まれます。AT1 遮断との明確な機序的関連は見当たらず、このスコアは TxGNN モデル（ディープラーニング）によるもので、モデルが学習した関連疾患間の類似性を反映している可能性があり、生物学的な根拠ではありません。

## 臨床試験エビデンス

片頭痛に関連する臨床試験の登録はありません。

参考：予測順位 5 位の肺高血圧症では ARB に関する試験が 1 件ありましたが、COVID-19 患者での ACE 阻害薬/ARB 継続を調べるもので、肺高血圧症とも、オルメサルタン単独とも無関係です。

## 文献エビデンス

片頭痛（予測順位 3 位）に関する文献：

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [31515634](https://pubmed.ncbi.nlm.nih.gov/31515634/) | 2019 | メタアナリシス | Current Pain and Headache Reports | 成人の反復性片頭痛予防における ACE 阻害薬・ARB の有効性を系統的に検討し、研究の空白と今後の試験への指針を示した |
| [16618270](https://pubmed.ncbi.nlm.nih.gov/16618270/) | 2006 | コホート | Headache | 高血圧・高血圧前症を合併する患者で、オルメサルタンが片頭痛の頻度と重症度に与える影響を検討 |
| [16942482](https://pubmed.ncbi.nlm.nih.gov/16942482/) | 2006 | レビュー | Headache | オルメサルタン、片頭痛、血圧の関係を論じた論評（抄録なし） |

その他の疾患（肺高血圧症）では、ラットやマウスの前臨床研究（PMID: 18209564、16336959、17089097）で、オルメサルタンが肺血管のリモデリングや炎症シグナルを抑える結果が示されています。人での検証はありません。

## 日本市販情報

主な例を示します。

<!-- review:begin jp-lic-20261106-olmesartan-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「日本では現在、販売中の承認はありません。20 件すべてが承認整理済みです。主な例を示します。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-olmesartan-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 672454201 | オルメテックＯＤ錠４０ｍｇ（選） | 有効 |
| 622597601 | オルメサルタン錠５ｍｇ「日医工」 | 有効 |
| 622574901 | オルメサルタン錠２０ｍｇ「ＹＤ」 | 有効 |
| 622577501 | オルメサルタン錠５ｍｇ「ケミファ」 | 有効 |
| 622595201 | オルメサルタン錠４０ｍｇ「日新」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

## 安全性に関する考慮事項

- **薬物相互作用**：94 件の相互作用が登録されています。
  - **重大 (Major)**：カリウム製剤（炭酸水素カリウム、塩化カリウム）。高カリウム血症のリスクに注意が必要です。
  - **中等度 (Moderate)**：ヒドロコルチゾン、エルクサドリン、エキセナチド、各種インスリン製剤、電解質入りポリエチレングリコールなど。
- **妊娠**：ARB は胎児の腎機能障害や羊水過少のリスクがあるため、妊娠中は避けるべき薬剤です。症例報告（PMID: 41815228）でも、オルメサルタン中止後に羊水量が速やかに正常化した例が示されています。

警告・禁忌の詳細は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold（片頭痛は研究課題として継続）**

**理由：**
- TxGNN 最上位の異型狭心症は、実際の研究がなく L5 にとどまります。
- 片頭痛は文献があり L3 ですが、臨床試験がなく、報告の多くは高血圧患者対象です。血圧低下による二次的効果を否定できません。

<!-- review:begin jp-lic-20261106-olmesartan-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「血圧低下による二次的効果を否定できません。／日本では販売中の承認もありません。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-olmesartan-2 -->

**進める場合に必要なもの：**
- 片頭痛予防についてのオルメサルタン固有の臨床データ（非高血圧患者を含む RCT）
- 作用機序データの補充（DrugBank からの取得）
- 添付文書の警告・禁忌の取得と安全性評価（現状は未取得で、安全性審査を進める前に必須）
- 販売中の製剤や販売経路の確認
- 片頭痛予防として使われている他の ARB（カンデサルタンなど）や既存の予防薬との比較検討

<!-- review:begin jp-lic-20261201p-olmesartan-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「販売中の製剤や、再承認・販売経路の確認」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201p-olmesartan-1 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本では現在、販売中の承認はありません。20 件すべてが承認整理済みです」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「日本では販売中の承認もありません」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-12-01 | 「販売中の製剤や、再承認・販売経路の確認」→販売中の製剤や販売経路の確認 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：血圧降下薬、アンジオテンシンII受容体拮抗薬（高血圧）→高血圧症 | 訂正 | [添付文書（効能または効果）：オルメテックOD錠5mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00066720）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00066720)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：血圧降下薬、アンジオテンシンII受容体拮抗薬（高血圧）→高血圧症 | 訂正 | [添付文書（効能または効果）：オルメテックOD錠5mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00066720）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00066720)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Benicar (olmesartan medoxomil) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dc3f1fd4-5578-4c5d-be7b-12e3f8f3e7df) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：オルメテック

**販売名（規格別）**：オルメサルタンOD錠10mg、オルメサルタンOD錠20mg、オルメサルタンOD錠40mg、オルメサルタンOD錠5mg、オルメサルタンメドキソミル10mg口腔内崩壊錠、オルメサルタンメドキソミル10mg錠、オルメサルタンメドキソミル20mg口腔内崩壊錠、オルメサルタンメドキソミル20mg錠、オルメサルタンメドキソミル40mg口腔内崩壊錠、オルメサルタンメドキソミル40mg錠、オルメサルタンメドキソミル5mg口腔内崩壊錠、オルメサルタンメドキソミル5mg錠、オルメサルタン錠10mg、オルメサルタン錠20mg、オルメサルタン錠40mg、オルメサルタン錠5mg、オルメテックOD錠10mg、オルメテックOD錠20mg、オルメテックOD錠40mg、オルメテックOD錠5mg
<!-- brand-names:end -->

