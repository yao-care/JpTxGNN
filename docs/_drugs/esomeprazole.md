---
layout: default
title: Esomeprazole
parent: モデル予測のみ
nav_order: 138
evidence_level: L5
indication_count: 1
monitor_inn: "Esomeprazole"
predicted_indications: ["duodenal obstruction"]
last_modified_at: 2026-12-01
description: "Esomeprazole：予測新適応症は十二指腸閉塞 (duodenal obstruction)（エビデンスレベル L5）。薬価基準の品目：20 件以上"
---

# Esomeprazole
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

## エソメプラゾール：プロトンポンプ阻害薬 → 十二指腸閉塞 (duodenal obstruction)
{: .text-alpha }

## 一言要約

エソメプラゾールは胃酸分泌を抑えるプロトンポンプ阻害薬です。
TxGNN モデルは**十二指腸閉塞 (duodenal obstruction)** に有効である可能性を予測していますが、現在、関連する臨床試験や文献は見つかっていません。
この予測はモデルによるものだけで、実際の研究による裏付けはありません。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 胃潰瘍、十二指腸潰瘍、吻合部潰瘍、逆流性食道炎、非びらん性胃食道逆流症（10mg）、Zollinger-Ellison症候群、非ステロイド性抗炎症薬又は低用量アスピリン投与時における胃潰瘍又は十二指腸潰瘍の再発抑制／ヘリコバクター・ピロリの除菌の補助 |
| 予測新規適応症 | 十二指腸閉塞 (duodenal obstruction) |
| TxGNN 予測スコア | 0.9945 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 20 件以上） |
| 承認番号数 | 20 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-esomeprazole-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（ネキシウムカプセル10mg）の効能又は効果は「胃潰瘍、十二指腸潰瘍、吻合部潰瘍、逆流性食道炎、非びらん性胃食道逆流症（10mg）、Zollinger-Ellison症候群、非ステロイド性抗炎症薬又は低用量アスピリン投与時における胃潰瘍又は十二指腸潰瘍の再発抑制／ヘリコバクター・ピロリの除菌の補助」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ネキシウムカプセル10mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00059751、2026年7月 改訂（第6版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00059751)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-esomeprazole-1 -->

## この予測が妥当である理由

米国 FDA が承認した Esomeprazole の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「エソメプラゾールは置換ベンズイミダゾール系の胃酸分泌抑制化合物に属し、胃壁細胞の分泌表面においてH+/K+ ATPase酵素系を特異的に阻害することにより胃酸分泌を抑制する。エソメプラゾールは壁細胞の酸性区画においてプロトン化され、変換されて活性阻害体であるアキラルなスルフェンアミドを形成する。」英語原文："Esomeprazole belongs to a class of antisecretory compounds, the substituted benzimidazoles, that suppress gastric acid secretion by specific inhibition of the H+/K+ ATPase enzyme system at the secretory surface of the gastric parietal cell. Esomeprazole is protonated and converted in the acidic compartment of the parietal cell forming the active inhibitor, the achiral sulphenamide."（[DailyMed: Nexium (esomeprazole magnesium) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f4853677-1622-4037-688b-fdf533a11d96)、版 2025-12-19、参照日 2026-11-19）。エソメプラゾールはプロトンポンプ阻害薬に分類され、胃酸分泌を抑える薬です。

胃酸の抑制は、十二指腸潰瘍のような酸が関与する病態では役立ちます。しかし十二指腸閉塞は、腸管が物理的にふさがる病態です。酸分泌の抑制が閉塞そのものに作用する機序は確立していません。この予測は、十二指腸潰瘍に近い位置づけにあることから出た可能性が高く、機序の裏付けは乏しいと考えられます。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

## 日本市販情報

日本のデータには単一成分製剤の承認記録があります（最新の件数と状態はクイック概要と日本市販情報の表にあります）。この一覧は一部の記録のみの可能性があります。主なものは次のとおりです。

<!-- review:begin jp-lic-20261201p-esomeprazole-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本のデータでは 20 件の承認記録があり、すべて単一成分製剤です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201p-esomeprazole-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622080701 | ネキシウムカプセル１０ｍｇ | 有効 |
| 672080701 | ネキシウムカプセル１０ｍｇ（選） | 有効 |
| 672080801 | ネキシウムカプセル２０ｍｇ（選） | 有効 |
| 622624801 | ネキシウム懸濁用顆粒分包１０ｍｇ | 有効 |
| 622930001 | エソメプラゾールカプセル１０ｍｇ「ニプロ」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

## 安全性に関する考慮事項

- **禁忌に関わる疾患（参考情報）**：肝不全、骨粗鬆症、閉経後骨粗鬆症、骨折、慢性萎縮性胃炎が、添付文書以外のデータで禁忌関連として挙がっています。添付文書の記載ではないため、確認が必要です。
- **薬物相互作用**：データベース上で 100 件の相互作用が確認されています。主なものは次のとおりです。
  - 重大（Major）：アカラブルチニブ、アタザナビル
  - 中等度（Moderate）：ヒドロクロロチアジド、アムホテリシン B、アミカシン、アトルバスタチン、フェノフィブラート、ベンダムスチン、ボスチニブ、ブメタニドなど
  - 軽微（Minor）：アセチルサリチル酸、シアノコバラミン、アキシチニブ、ボルテゾミブなど

警告および禁忌の詳細は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
十二指腸閉塞に対する臨床試験や文献がなく、酸分泌抑制が機械的閉塞に作用する機序も確立していません。エビデンスはモデル予測のみ（L5）です。

**進める場合に必要なもの：**
- 十二指腸閉塞を直接対象とした研究（臨床試験・文献）の有無の確認
- 詳細な作用機序データ（MOA）の取得
- 添付文書の警告・禁忌の確認（PMDA 公開情報の取得）
- 投与経路の適合性の評価

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Nexium (esomeprazole magnesium) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f4853677-1622-4037-688b-fdf533a11d96) |
| 2026-12-01 | 「20 件の承認記録があり、すべて単一成分製剤」→件数を書かず、単一成分製剤の承認記録があると記載 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→胃潰瘍、十二指腸潰瘍、吻合部潰瘍、逆流性食道炎、非びらん性胃食道逆流症（10mg）、Zol… | 訂正 | [添付文書（効能又は効果）：ネキシウムカプセル10mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00059751、2026年7月 改訂（第6版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00059751)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ネキシウム

**販売名（規格別）**：エソメプラゾールカプセル10mg、エソメプラゾールカプセル20mg、ネキシウムカプセル10mg、ネキシウムカプセル20mg、ネキシウム懸濁用顆粒分包10mg、ネキシウム懸濁用顆粒分包20mg
<!-- brand-names:end -->

