---
layout: default
title: Rizatriptan
parent: モデル予測のみ
nav_order: 270
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-01
monitor_inn: "rizatriptan"
predicted_indications: ["atrophoderma vermiculata"]
description: "Rizatriptan：予測新適応症はAtrophoderma vermiculata（エビデンスレベル L5）。薬価基準の品目：7 件（現在収載 6 件）"
---

# Rizatriptan
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **1** 件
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

## Rizatriptan: Atrophoderma vermiculata
{: .text-alpha }

## 一言要約

リザトリプタンは、元々片頭痛の急性期治療に使われていた抗片頭痛薬（セロトニン受容体作動薬）です。
現在、この疾患に特化した臨床試験の登録はなく、片頭痛全般に関する **20 編の文献**が間接的な裏付けとなっているにとどまります。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 片頭痛 |
| 予測新規適応症 | Atrophoderma vermiculata |
| TxGNN 予測スコア | 0.9919 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 6 件／全 7 件） |
| 承認番号数 | 7 件（有効 6 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-rizatriptan-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（マクサルト錠10mg）の効能又は効果は「片頭痛」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：マクサルト錠10mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00049747、2024年7月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00049747)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-rizatriptan-1 -->

## この予測が妥当である理由

米国 FDA が承認した Rizatriptan の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「リザトリプタンはヒトクローン化5-HT 1B/1D 受容体に高い親和性で結合する。リザトリプタンは、頭蓋内血管及び三叉神経系の感覚神経に存在する5-HT 1B/1D 受容体に結合することにより、片頭痛の治療において治療効果を発揮すると推定される。」英語原文："Rizatriptan binds with high affinity to human cloned 5-HT 1B/1D receptors. Rizatriptan presumably exerts its therapeutic effects in the treatment of migraine headache by binding to 5-HT 1B/1D receptors located on intracranial blood vessels and sensory nerves of the trigeminal system."（[DailyMed: rizatriptan prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f000d96c-42a0-4aac-96ca-8cef289979ce)、版 2025-11-26、参照日 2026-11-19）。既知の情報によると、リザトリプタンは 5-HT1B/1D 受容体作動薬（トリプタン系）に分類されます。頭蓋内血管を収縮させ、三叉神経からの CGRP 放出を抑えることで、片頭痛の急性期症状を和らげると考えられています。

既存の適応症は片頭痛であり、予測された新規適応症も片頭痛の一つの亜型です。そのため、疾患領域としては近く、機序的に適用できる可能性はあります。

ただし、今回集めた文献には脳幹性前兆を伴う片頭痛に特化したものがなく、根拠は間接的です。さらに、この亜型ではトリプタンによる血管収縮が安全性上の懸念とされています。機序的な近さだけで有効性を結論づけることはできません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

いずれも片頭痛全般またはトリプタン類に関する文献で、脳幹性前兆を伴う片頭痛に直接言及したものはありません。

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [11687054](https://pubmed.ncbi.nlm.nih.gov/11687054/) | 2001 | メタ解析 | Cochrane Database Syst Rev | 急性片頭痛に対するリザトリプタンの有効性評価 |
| [17636717](https://pubmed.ncbi.nlm.nih.gov/17636717/) | 2007 | メタ解析 | Cochrane Database Syst Rev | 上記レビューの取り下げ版（根拠としての扱いに注意） |
| [25916333](https://pubmed.ncbi.nlm.nih.gov/25916333/) | 2015 | メタ解析 | J Headache Pain | 前兆を伴う片頭痛で、フロバトリプタンとリザトリプタンなどを比較 |
| [24867845](https://pubmed.ncbi.nlm.nih.gov/24867845/) | 2014 | メタ解析 | Neurol Sci | 性別ごとのトリプタン効果を、フロバトリプタンと他のトリプタンで比較 |
| [25600718](https://pubmed.ncbi.nlm.nih.gov/25600718/) | 2015 | レビュー | Headache | 米国頭痛学会による急性期片頭痛治療薬のエビデンス評価 |
| [16336021](https://pubmed.ncbi.nlm.nih.gov/16336021/) | 2005 | レビュー | PharmacoEconomics | 10 mg は、スマトリプタン 50 mg などより速い疼痛緩和を示した。費用対効果も評価 |
| [22211870](https://pubmed.ncbi.nlm.nih.gov/22211870/) | 2012 | レビュー | Headache | 救急などの場面でのトリプタン、DHE、マグネシウムによる救援療法 |
| [27910087](https://pubmed.ncbi.nlm.nih.gov/27910087/) | 2017 | レビュー | Headache | 月経関連片頭痛の治療選択肢 |
| [17718700](https://pubmed.ncbi.nlm.nih.gov/17718700/) | 2007 | 観察研究 | Eur J Neurol | 片麻痺性片頭痛 76 例でトリプタンの反応は良好（平均 6.9/10）。脳梗塞や心臓発作は報告なし |
| [15209688](https://pubmed.ncbi.nlm.nih.gov/15209688/) | 2004 | プラセボ対照試験 | Headache | 片頭痛発作の早期にリザトリプタンを投与した場合の有効性評価 |

## 日本市販情報

以下は過去の承認です。

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620000419 | マクサルト錠１０ｍｇ | 有効 |
| 620000420 | マクサルトＲＰＤ錠１０ｍｇ | 有効 |
| 622563203 | リザトリプタンＯＤ錠１０ｍｇ「ＶＴＲＳ」 | 有効 |
| 622545001 | リザトリプタンＯＤ錠１０ｍｇ「トーワ」 | 有効 |
| 622541301 | リザトリプタンＯＤ錠１０ｍｇ「ＴＣＫ」 | 有効 |

上表はデータ上の 7 件のうち 5 件です。

<!-- licenses:end -->

## 安全性に関する考慮事項

- **禁忌に関連する疾患（知識グラフ上の情報）**：添付文書の記載ではなく、TxGNN の知識グラフにある薬物と疾患の禁忌関係です。
  - 高血圧
  - 肝疾患、胆嚢疾患
  - 脳卒中、脳血管障害、脳梗塞
  - 心筋梗塞、冠動脈血栓症、心筋虚血、冠動脈疾患、異型狭心症（プリンツメタル狭心症）
  - 末梢血管疾患、間欠性跛行、末梢動脈疾患
  - 慢性腎臓病、慢性腎不全、末期腎不全
  - ヘモグロビン異常症
  - 家族性または孤発性の片麻痺性片頭痛
- **薬物相互作用**：80 件の相互作用が登録されています。重要度が高い（Major）主なものは次のとおりです。
  - 5-HT3 受容体拮抗薬：ドラセトロン、パロノセトロン、オンダンセトロン、グラニセトロン
  - 食欲抑制薬・セロトニン作動薬：ロルカセリン、デクスフェンフルラミン、フェンフルラミン、シブトラミン
  - モルヒネ（通常およびリポソーム製剤）は中等度です。

脳幹性前兆を伴う片頭痛では、トリプタンによる血管収縮が特に問題になります。脳血管系のリスクを慎重に評価する必要があります。詳細は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 脳幹性前兆を伴う片頭痛に直接関わる臨床試験も文献もなく、根拠は片頭痛全般への間接的なものにとどまります（エビデンスレベル L4）。
- トリプタンによる血管収縮は、この亜型で安全性上の懸念とされています。

**進める場合に必要なもの：**
- 添付文書の警告・禁忌情報の取得（PMDA。現状では安全性スクリーニングに進めない重大なデータ欠落）
- 詳細な作用機序データ（MOA）の補完（DrugBank）
- 脳幹性前兆を伴う片頭痛に特化した臨床データの収集、または試験の設計
- 脳血管系リスクに関する安全性評価と、対象患者の選定基準

<!-- review:begin jp-lic-20261106-rizatriptan-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「脳血管系リスクに関する安全性評価と、対象患者の選定基準／現在有効な日本の承認がないため、再承認または供給体制の確認」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-rizatriptan-1 -->

なお、2 番目の予測である萎縮性虫喰状皮膚症 (Atrophoderma Vermiculata) は、スコアは 0.9919 でしたが、臨床試験も文献もなく、機序的な関連も見いだせませんでした（L5、Hold）。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「現在有効な日本の承認がないため、再承認または供給体制の確認」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: rizatriptan prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f000d96c-42a0-4aac-96ca-8cef289979ce) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→片頭痛… | 訂正 | [添付文書（効能又は効果）：マクサルト錠10mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00049747、2024年7月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00049747)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：マクサルト、マクサルトRPD

**販売名（規格別）**：マクサルトRPD錠10mg、マクサルト錠10mg、リザトリプタンOD錠10mg、リザトリプタン安息香酸塩10mg口腔内崩壊錠
<!-- brand-names:end -->

