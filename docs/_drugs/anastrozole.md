---
layout: default
title: Anastrozole
parent: モデル予測のみ
nav_order: 35
evidence_level: L5
indication_count: 5
monitor_inn: "anastrozole"
predicted_indications: ["neuroblastoma", "vertebral anomalies and variable endocrine and T-cell dysfunction", "ganglioneuroblastoma (disease)", "retroperitoneal neoplasm", "monocytic leukemia"]
last_modified_at: 2026-12-01
description: "Anastrozole：予測新適応症は神経芽腫 (neuroblastoma)（エビデンスレベル L5）。薬価基準の品目：11 件（現在収載 11 件）"
---

# Anastrozole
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

## アナストロゾール：エストロゲン生合成阻害薬 → 神経芽腫 (neuroblastoma)
{: .text-alpha }

## 一言要約

アナストロゾールは、エストロゲン生合成を阻害する抗悪性腫瘍薬で、日本で市販されています。
TxGNN モデルは**神経芽腫 (neuroblastoma)** に有効である可能性を予測しています（スコア 0.9953）。
ただし、この予測を直接裏付ける臨床試験や文献は今回のデータにはなく、エビデンスはモデル予測のみ（L5）です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 閉経後乳癌 |
| 予測新規適応症 | 神経芽腫 (neuroblastoma) |
| TxGNN 予測スコア | 0.9953 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 11 件／全 11 件） |
| 承認番号数 | 11 件（有効 11 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-anastrozole-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（アリミデックス錠1mg）の効能又は効果は「閉経後乳癌」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：アリミデックス錠1mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00051600、2026年3月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00051600)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-anastrozole-1 -->

## この予測が妥当である理由

米国 FDA が承認した Anastrozole の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「多くの乳癌の増殖は、エストロゲンにより促進または維持される。閉経後女性では、エストロゲンは主にアロマターゼ酵素の作用により生成され、この酵素は副腎由来のアンドロゲン（主にアンドロステンジオンおよびテストステロン）をエストロンおよびエストラジオールに変換する。[…] アナストロゾールは選択的非ステロイド性アロマターゼ阻害剤である。」英語原文："The growth of many cancers of the breast is stimulated or maintained by estrogens. In postmenopausal women, estrogens are mainly derived from the action of the aromatase enzyme, which converts adrenal androgens (primarily androstenedione and testosterone) to estrone and estradiol. […] Anastrozole is a selective non-steroidal aromatase inhibitor."（[DailyMed: Arimidex (anastrozole) prescribing information, ANI Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=acbfaaa9-503c-4691-9828-76a7146ed6de)、版 2026-03-02、参照日 2026-11-19）。日本の承認情報では、アナストロゾールは「エストロゲン生合成阻害薬」に分類されています。

一方で、アロマターゼ阻害と神経芽腫の生物学との間に確立した関連は、今回のデータでは確認できません。神経芽腫は神経堤由来の小児に多い腫瘍で、エストロゲンシグナルへの依存性は示されていません。この予測は、高いモデルスコアのみに基づく仮説の段階です。

既存の剤形は経口錠で、投与経路の適合性はまだ評価されていません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620003507 | アリミデックス錠１ｍｇ | 有効 |
| 622211201 | アナストロゾール錠１ｍｇ「ＮＰ」 | 有効 |
| 622218301 | アナストロゾール錠１ｍｇ「サワイ」 | 有効 |
| 622671101 | アナストロゾール錠１ｍｇ「ＤＳＥＰ」 | 有効 |
| 622208701 | アナストロゾール錠１ｍｇ「ＮＫ」 | 有効 |

上表はデータ上の 11 件のうち 5 件です。

<!-- licenses:end -->

承認はすべて単剤で、経口の錠剤です。承認は他に 6 件あり、上の表は一部のみです。

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | ホルモン療法薬（エストロゲン生合成阻害薬）。従来型の細胞毒性薬ではありません |
| 骨髄抑制リスク | 添付文書の警告および注意事項を参照してください |
| 催吐性分類 | 添付文書の警告および注意事項を参照してください |
| モニタリング項目 | 添付文書の警告および注意事項を参照してください |
| 取り扱い防護 | 添付文書の警告および注意事項を参照してください |

## 安全性に関する考慮事項

- **薬物相互作用**：相互作用の候補が 100 件記録されています。例として、ブプロピオン、オメプラゾール、メトホルミン、プレドニゾン、シンバスタチン、アセチルサリチル酸などがあります。重症度の分類は未確定（Unknown）のため、個別に確認が必要です。

警告および禁忌の情報については、添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
神経芽腫に対する予測はモデルスコアのみに基づいており、直接の臨床試験も文献もありません。機序的な裏付けも乏しいため、現時点では次の段階に進めるべきではありません。

**進める場合に必要なもの：**
- 神経芽腫とアロマターゼ阻害・エストロゲンシグナルとの関連を示す前臨床データ（細胞株・動物モデルなど）
- 神経芽腫を直接対象とした臨床試験または文献の調査
- 詳細な作用機序データ（MOA）の取得
- 添付文書（PMDA）の警告・禁忌の取得と、安全性評価
- 小児患者への適用を想定した安全性・投与量の検討

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Arimidex (anastrozole) prescribing information, ANI Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=acbfaaa9-503c-4691-9828-76a7146ed6de) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→閉経後乳癌… | 訂正 | [添付文書（効能又は効果）：アリミデックス錠1mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00051600、2026年3月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00051600)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：アリミデックス

**販売名（規格別）**：アナストロゾール1mg錠、アナストロゾール錠1mg、アリミデックス錠1mg
<!-- brand-names:end -->

