---
layout: default
title: Codeine
parent: モデル予測のみ
nav_order: 78
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-01
monitor_inn: "Codeine"
predicted_indications: ["nasal cavity disease", "trigeminal autonomic cephalalgia", "allergic urticaria"]
description: "Codeine：予測新適応症は鼻腔疾患 (nasal cavity disease)（エビデンスレベル L5）。薬価基準の品目：20 件以上"
---

# Codeine
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **3** 件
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

## Codeine: 鼻腔疾患 (nasal cavity disease)
{: .text-alpha }

## 一言要約

コデインはオピオイド受容体作動薬で、元々は麻薬性鎮痛薬・鎮咳薬として使用されていました。
TxGNN モデルは**鼻腔疾患 (nasal cavity disease)** に有効である可能性を予測していますが、裏付けとなる臨床試験はなく、文献は **1 編**（オピオイド関連の鼻石症例報告）のみで、治療効果を示すものではありません。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 各種呼吸器疾患における鎮咳・鎮静／疼痛時における鎮痛／激しい下痢症状の改善 |
| 予測新規適応症 | 鼻腔疾患 (nasal cavity disease) |
| TxGNN 予測スコア | 0.9993 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 19 件以上） |
| 承認番号数 | 20 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-codeine-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（コデインリン酸塩散1％「シオエ」）の効能又は効果は「各種呼吸器疾患における鎮咳・鎮静／疼痛時における鎮痛／激しい下痢症状の改善」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：コデインリン酸塩散1％「シオエ」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00052767、2023年1月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00052767)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-codeine-1 -->

## この予測が妥当である理由

米国 FDA が承認した Codeine の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「コデインリン酸塩ではなくコデイン硫酸塩は、μオピオイド受容体に比較的選択的なオピオイド作動薬であるが、その親和性はモルヒネよりもはるかに弱い。コデインの鎮痛作用はモルヒネへの変換によるものと推測されているが、鎮痛作用の正確な機序は依然として不明である。」英語原文："Codeine sulfate is an opioid agonist relatively selective for the mu-opioid receptor, but with a much weaker affinity than morphine. The analgesic properties of codeine have been speculated to come from its conversion to morphine, although the exact mechanism of analgesic action remains unknown."（[DailyMed: codeine sulfate prescribing information, Lannett Company, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5819bdf7-300e-45b8-8f3a-447b53656293)、版 2026-01-16、参照日 2026-11-19）。既知の情報によると、コデインはμオピオイド受容体作動薬で、中枢性の鎮咳作用と鎮痛作用を持つ薬剤です。

鼻腔疾患との機序的な関連は明確ではありません。コデインに鼻の病態に対する確立された治療的役割はなく、今回取得できた唯一の文献は、コデインとアヘンの混合物が鼻内異物となって鼻石を形成した症例報告です。これは有効性の根拠ではなく、予測の妥当性を支持するものとは言えません。

したがって、この予測は TxGNN のモデル出力に基づく仮説の段階にとどまります。

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [17315836](https://pubmed.ncbi.nlm.nih.gov/17315836/) | 2007 | 症例集積 | Ear, Nose, & Throat Journal | コデインとアヘンの固形混合物が鼻内異物となり、鼻石を形成した症例。治療効果を示すものではない |

## 日本市販情報

主なものは以下のとおりです。

<!-- review:begin jp-lic-20261106-codeine-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「日本で現在有効な承認はなく、20 件すべてが失効・取消です。主なものは以下のとおりです。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-codeine-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620005841 | コデインリン酸塩錠５ｍｇ「シオエ」 | 有効 |
| 620392435 | コデインリン酸塩散１％「ホエイ」 | 有効 |
| 628505804 | コデインリン酸塩錠２０ｍｇ「タケダ」 | 有効 |
| 628506500 | コデインリン酸塩散１０％「第一三共」 | 有効 |
| 620392534 | ジヒドロコデインリン酸塩散１％「ホエイ」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

## 安全性に関する考慮事項

- **禁忌に関連する疾患（知識グラフ上の情報）**：添付文書の記載ではなく、知識グラフ上で禁忌とされる疾患として、高血圧、肝不全、てんかん、慢性閉塞性肺疾患（COPD）、てんかん、不安障害、ポルフィリン症、腎疾患、膵炎、肝疾患、胆嚢疾患、血小板減少症、甲状腺機能低下症、消化性潰瘍、炎症性腸疾患、精神病性障害、胃炎などが挙げられています。
- **薬物相互作用**：DDI データベースで 100 件の相互作用が確認されています。主なものは以下のとおりです。
  - **重大 (Major)**：アルビモパン、ブプロピオン
  - **中等度 (Moderate)**：アトロピン、シメチジン、デキサメタゾン、ロペラミド、グリコピロニウム、グラニセトロン、ドラセトロンなど

添付文書に基づく警告・禁忌は今回のデータに含まれていないため、添付文書の確認が必要です。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 予測スコアは高いものの、臨床試験はなく、文献も治療効果を示さない症例報告 1 編のみで、機序的な根拠も乏しい状況です。

<!-- review:begin jp-lic-20261106-codeine-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「予測スコアは高いものの、臨床試験はなく、文献も治療効果を示さない症例報告 1 編のみで、機序的な根拠も乏しい状況です。／日本では有効な承認がなく、添付文書の安全性情報も確認できていません。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-codeine-2 -->

**進める場合に必要なもの：**
- PMDA 添付文書の警告・禁忌の取得と確認
- 詳細な作用機序データ（MOA）の補完
- 鼻腔疾患に対するコデインの有効性を示す前臨床または臨床データの探索
- 鼻腔疾患のどの病態を対象とするかの明確化

### 参考：他の予測候補

アレルギー性蕁麻疹や寒冷蕁麻疹では、コデインは治療薬ではなく肥満細胞の脱顆粒を起こす誘発物質として扱われており、再利用には不適切です。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本で現在有効な承認はなく、20 件すべてが失効・取消です」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「日本では有効な承認がなく、添付文書の安全性情報も確認できていません」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: codeine sulfate prescribing information, Lannett Company, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5819bdf7-300e-45b8-8f3a-447b53656293) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→各種呼吸器疾患における鎮咳・鎮静／疼痛時における鎮痛／激しい下痢症状の改善… | 訂正 | [添付文書（効能又は効果）：コデインリン酸塩散1％「シオエ」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00052767、2023年1月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00052767)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**販売名（規格別）**：コデインリン酸塩散1%、コデインリン酸塩散1%〈ハチ〉、コデインリン酸塩散10%、コデインリン酸塩水和物、コデインリン酸塩水和物原末、コデインリン酸塩錠 20mg、コデインリン酸塩錠 5mg、コデインリン酸塩錠20mg、コデインリン酸塩錠5mg
<!-- brand-names:end -->

