---
layout: default
title: Danazol
parent: モデル予測のみ
nav_order: 101
evidence_level: L5
indication_count: 9
monitor_inn: "Danazol"
predicted_indications: ["amenorrhea (disease)", "blunt duct adenosis of breast", "apocrine adenosis of breast", "breast abscess", "fat necrosis of breast", "lactation disease", "breast adenosis", "vulvovaginitis", "vulvitis"]
last_modified_at: 2026-12-01
description: "Danazol：予測新適応症は無月経 (amenorrhea (disease))（エビデンスレベル L5）。薬価基準の品目：2 件（現在収載 2 件）"
---

# Danazol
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

## Danazol: 無月経 (amenorrhea (disease))
{: .text-alpha }

## 一言要約

ダナゾールは、下垂体からの FSH/LH 分泌と卵巣のステロイド産生を抑える合成アンドロゲン系ステロイドで、日本では経口錠として市販されています。
TxGNN モデルは **無月経 (amenorrhea (disease))** を最上位の予測として示しました。
ただし、関連する臨床試験の登録は **0 件**で、文献は **20 編**です。いずれも小規模な報告やレビューが中心で、無月経の誘導は「治療対象の疾患」というより薬理作用の結果と考えられます。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 子宮内膜症／乳腺症 |
| 予測新規適応症 | 無月経 (amenorrhea (disease)) |
| TxGNN 予測スコア | 1.0000 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 2 件／全 2 件） |
| 承認番号数 | 2 件（有効 2 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-danazol-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（ボンゾール錠100mg）の効能又は効果は「子宮内膜症／乳腺症」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ボンゾール錠100mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00044317、2025年12月 改訂（第3版 D17））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00044317)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-danazol-1 -->

## この予測が妥当である理由

米国 FDA が承認した Danazol の添付文書（Prescribing Information）の「Clinical Pharmacology」の項によると（非公式訳）、「ダナゾールは下垂体-卵巣系を抑制する。」英語原文："Danazol suppresses the pituitary-ovarian axis."（[DailyMed: danazol prescribing information, Chartwell RX, LLC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=55ad6325-16f6-4f0c-a1dc-734847052d0b)、版 2024-10-10、参照日 2026-11-19）。ただし文献上、ダナゾールは循環血中や標的組織のステロイド結合タンパク質・受容体に結合する合成ステロイドです。中枢ではゴナドトロピンを抑え、配偶子形成とステロイド産生を抑制します。さらに性腺・副腎のステロイド合成酵素にも直接作用すると報告されています。

この「下垂体-卵巣軸の抑制」により、月経が止まる（無月経）ことは薬理学的にごく自然な帰結です。実際に、月経抑制を目的とした使用が報告されています。たとえばトランスジェンダーおよびノンバイナリーの人々を対象とした後ろ向きコホート研究があります。

一方で、無月経の誘導は副作用や薬理作用として現れる面が強く、無月経という疾患を治す薬として確立した根拠はありません。安全性（男性化作用など）とのバランスを評価する必要があります。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [39051650](https://pubmed.ncbi.nlm.nih.gov/39051650/) | 2024 | Cohort | Women's Health (London) | 月経抑制を目的としたダナゾール使用の多施設後ろ向きコホート。無月経の誘導と、可逆的なアンドロゲン性の副作用（体毛の色素沈着、声の変化など）が論点 |
| [2523321](https://pubmed.ncbi.nlm.nih.gov/2523321/) | 1989 | RCT | Fertility and Sterility | ゲストリノンとダナゾール 600 mg/日の無作為化比較（39 例、6か月）。1か月で無月経に至らない場合は増量 |
| [36434439](https://pubmed.ncbi.nlm.nih.gov/36434439/) | 2023 | Meta-analysis | Archives of Gynecology and Obstetrics | ゲストリノンの安全性・有効性のメタ解析。無月経を誘導する抗エストロゲン薬としての位置づけを論じる（ダナゾール自体の解析ではない） |
| [2404115](https://pubmed.ncbi.nlm.nih.gov/2404115/) | 1990 | Review | Journal of Reproductive Medicine | ダナゾールの多様な生物学的作用。ゴナドトロピン抑制、ステロイド合成抑制、免疫調節作用を整理 |
| [21701432](https://pubmed.ncbi.nlm.nih.gov/21701432/) | 2011 | Review | Menopause | 異常子宮出血の薬物療法のレビュー。病因・出血量・妊孕性温存の希望などに応じた薬剤選択を解説 |
| [1533675](https://pubmed.ncbi.nlm.nih.gov/1533675/) | 1992 | Review | J R Army Med Corps | 無月経の治療的誘導に関するレビュー。経口避妊薬の連続投与や GnRH アナログなどの手段を比較 |
| [16280355](https://pubmed.ncbi.nlm.nih.gov/16280355/) | 2006 | Review | Human Reproduction Update | 卵巣機能の抑制状態（無月経・閉経）で病変が退縮することを踏まえた、臨床医向けの管理の最新知見 |
| [2140996](https://pubmed.ncbi.nlm.nih.gov/2140996/) | 1990 | 二重盲検無作為化試験 | Fertility and Sterility | ナファレリンとダナゾール 600 mg/日の 6 か月比較（82 例）。いずれも病変の有意な退縮を示した |

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 610407430 | ボンゾール錠２００ｍｇ | 有効 |
| 610407429 | ボンゾール錠１００ｍｇ | 有効 |

<!-- licenses:end -->

上表の品目は単剤です。

<!-- review:begin jp-lic-20261201s-danazol-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「いずれも単剤で、現在有効な承認です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-danazol-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：相互作用は合計 100 件が報告されています。主なものは次のとおりです。
  - **Major**：シサプリド
  - **Moderate**：血糖降下薬（アカルボース、グリメピリド、グリピジド、グリブリド、クロルプロパミド、アセトヘキサミド）、SGLT2 阻害薬（カナグリフロジン、ダパグリフロジン、エンパグリフロジン、エルツグリフロジン）、GLP-1 作動薬・DPP-4 阻害薬（アルビグルチド、デュラグルチド、エキセナチド、アログリプチン）、インスリン製剤、ブデソニド（全身・経鼻）、エリグルスタット
- 警告・禁忌については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 月経抑制の使用を示す観察研究（コホート）はありますが、臨床試験の登録がありません。
- 無月経は治療対象というより薬理作用の結果であり、疾患としての適応を裏付ける前向き試験もありません。
- 現段階では「研究課題」の位置づけが妥当です。

**進める場合に必要なもの：**
- 添付文書（警告・禁忌・使用上の注意）の確認と整理
- 詳細な作用機序データ（MOA）の補完
- 無月経・月経抑制を目的とした用量、投与期間、有効性を評価する前向き試験の設計
- 男性化作用、肝機能、脂質代謝、血栓リスクなどの安全性モニタリング計画
- 併用薬（特に Major の相互作用であるシサプリド、血糖降下薬）に対する管理方針の策定

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: danazol prescribing information, Chartwell RX, LLC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=55ad6325-16f6-4f0c-a1dc-734847052d0b) |
| 2026-12-01 | 「いずれも単剤で、現在有効な承認です。」→上表の品目は単剤です。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→子宮内膜症／乳腺症… | 訂正 | [添付文書（効能又は効果）：ボンゾール錠100mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00044317、2025年12月 改訂（第3版 D17））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00044317)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ボンゾール

**販売名（規格別）**：ボンゾール錠100mg、ボンゾール錠200mg
<!-- brand-names:end -->

