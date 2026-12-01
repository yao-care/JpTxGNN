---
layout: default
title: Gemcitabine
parent: モデル予測のみ
nav_order: 165
evidence_level: L5
indication_count: 8
monitor_inn: "gemcitabine"
predicted_indications: ["rectum mucinous adenocarcinoma", "colon mucinous adenocarcinoma", "villoglandular endometrial endometrioid adenocarcinoma", "endometrial mixed adenocarcinoma", "endometrial mucinous adenocarcinoma", "cervical mucinous adenocarcinoma", "gallbladder mucinous adenocarcinoma", "mucin-rich endometrial endometrioid adenocarcinoma"]
last_modified_at: 2026-12-01
description: "Gemcitabine：予測新適応症は直腸粘液腺癌 (rectum mucinous adenocarcinoma)（エビデンスレベル L5）。薬価基準の品目：14 件（現在収載 10 件）"
---

# Gemcitabine
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **8** 件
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

## ゲムシタビン：ヌクレオシド系代謝拮抗薬 → 直腸粘液腺癌 (rectum mucinous adenocarcinoma)
{: .text-alpha }

## 一言要約

ゲムシタビンは、DNA 合成を阻害するヌクレオシドアナログ系の抗悪性腫瘍薬（代謝拮抗薬）です。
TxGNN モデルは**直腸粘液腺癌 (rectum mucinous adenocarcinoma)** に有効である可能性を予測しています。
ただし、この疾患を直接検討した臨床試験と文献は、今回まとめたデータには **0 件**で、現時点の裏付けはモデル予測のみです。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 非小細胞肺癌／膵癌／胆道癌／尿路上皮癌／手術不能又は再発乳癌／がん化学療法後に増悪した卵巣癌／再発又は難治性の悪性リンパ腫／局所進行上咽頭癌における化学放射線療法の導入療法、再発又は遠隔転移を有する上咽頭癌（一部製剤） |
| 予測新規適応症 | 直腸粘液腺癌 (rectum mucinous adenocarcinoma) |
| TxGNN 予測スコア | 0.9977 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 10 件／全 14 件） |
| 承認番号数 | 14 件（有効 10 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-gemcitabine-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（ゲムシタビン点滴静注用200mg「タカタ」）の効能又は効果は「非小細胞肺癌／膵癌／胆道癌／尿路上皮癌／手術不能又は再発乳癌／がん化学療法後に増悪した卵巣癌／再発又は難治性の悪性リンパ腫／局所進行上咽頭癌における化学放射線療法の導入療法、再発又は遠隔転移を有する上咽頭癌（一部製剤）」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ゲムシタビン点滴静注用200mg「タカタ」 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00071740、2026年8月 改訂（効能変更、用法変更、用量変更）（第7版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00071740)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-gemcitabine-1 -->

## この予測が妥当である理由

米国 FDA が承認した Gemcitabine の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「ゲムシタビンはDNA合成期にある細胞を死滅させ、G1/S期境界を通過する細胞の進行を阻止する。ゲムシタビンはヌクレオシドキナーゼにより二リン酸（dFdCDP）及び三リン酸（dFdCTP）ヌクレオシドに代謝される。」英語原文："Gemcitabine kills cells undergoing DNA synthesis and blocks the progression of cells through the G1/S-phase boundary. Gemcitabine is metabolized by nucleoside kinases to diphosphate (dFdCDP) and triphosphate (dFdCTP) nucleosides."（[DailyMed: Avgemsi (gemcitabine) prescribing information, Avyxa Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e11eeff7-bcaf-4bf1-8da8-88138e01af84)、版 2026-07-27、参照日 2026-11-19）。ゲムシタビンは、DNA 合成を阻害するヌクレオシドアナログ系の代謝拮抗薬に分類されます。リボヌクレオチドレダクターゼの阻害を含め、増殖の盛んな細胞に作用する細胞傷害性の機序が知られています。

直腸の粘液腺癌は、増殖する腺癌細胞から成る消化管腫瘍です。DNA 合成を標的とする薬剤が作用する可能性は、機序の面からは考えられます。

ただし、この妥当性はあくまで機序上の推測です。直腸粘液腺癌でゲムシタビンの有効性を示した臨床試験や文献は、今回のデータにはありません。粘液性腫瘍の組織学的な特性が薬剤感受性にどう影響するかも、現時点では不明です。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

## 日本市販情報

国内では、以下を含む複数のゲムシタビン単剤製剤に承認番号があり、市販中です。

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 640454012 | ジェムザール注射用１ｇ | 薬価削除（2026-03-31） |
| 640454013 | ジェムザール注射用２００ｍｇ | 薬価削除（2026-03-31） |
| 622202501 | ゲムシタビン点滴静注液１ｇ／２５ｍＬ「サンド」 | 有効 |
| 621973501 | ゲムシタビン点滴静注用１ｇ「ヤクルト」 | 有効 |
| 622487801 | ゲムシタビン点滴静注液１ｇ／２５ｍＬ「ＮＫ」 | 有効 |

上表はデータ上の 14 件のうち 5 件です。

<!-- licenses:end -->

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 従来型細胞毒性薬（ヌクレオシドアナログ系代謝拮抗薬） |
| 骨髄抑制リスク | 中〜高（白血球減少、血小板減少、貧血に注意） |
| 催吐性分類 | 低〜中 |
| モニタリング項目 | CBC（分画含む）、肝機能、腎機能、呼吸器症状（間質性肺疾患の徴候） |
| 取り扱い防護 | 細胞毒性薬取り扱い規程に従った防護措置が必要 |

詳細は添付文書の警告および注意事項を参照してください。

## 安全性に関する考慮事項

- **薬物相互作用**：今回の検索では 100 件の相互作用が見つかりました。重要度が判定されている主なものは次のとおりです。
  - ナルトレキソン（中等度）
  - レボフロキサシン（軽度）
  - 他の多くは重要度が不明のため、併用薬ごとの確認が必要です。

警告・禁忌の詳細は、添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 直腸粘液腺癌を直接検討した臨床試験・文献がなく、根拠は TxGNN の予測スコアと機序上の推測にとどまります（エビデンスレベル L5）。
- 現段階で開発や適応拡大の判断に進むには根拠が不足しています。

**進める場合に必要なもの：**
- 直腸粘液腺癌に対するゲムシタビンの前臨床研究や、後ろ向き研究を含む臨床データの収集
- 粘液性腺癌における薬剤感受性（粘液産生が薬物到達性に及ぼす影響など）の検討
- PMDA 添付文書の警告・禁忌の取得と解析
- 詳細な作用機序（MOA）データの補完
- 併用療法を想定した場合の安全性とモニタリング計画の策定

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Avgemsi (gemcitabine) prescribing information, Avyxa Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e11eeff7-bcaf-4bf1-8da8-88138e01af84) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→非小細胞肺癌／膵癌／胆道癌／尿路上皮癌／手術不能又は再発乳癌／がん化学療法後に増悪した卵巣… | 訂正 | [添付文書（効能又は効果）：ゲムシタビン点滴静注用200mg「タカタ」 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00071740、2026年8月 改訂（効能変更、用法変更、用量変更）（第7版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00071740)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ジェムザール

**販売名（規格別）**：ゲムシタビン塩酸塩1g25mL注射液、ゲムシタビン塩酸塩200mg5mL注射液、ゲムシタビン点滴静注液1g/25mL、ゲムシタビン点滴静注液200mg/5mL、ゲムシタビン点滴静注用1g、ゲムシタビン点滴静注用200mg、ジェムザール注射用1g、ジェムザール注射用200mg
<!-- brand-names:end -->

