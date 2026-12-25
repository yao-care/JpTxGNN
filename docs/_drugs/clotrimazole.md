---
layout: default
title: Clotrimazole
parent: モデル予測のみ
nav_order: 77
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-01
monitor_inn: "Clotrimazole"
predicted_indications: ["acne (disease)", "postmenopausal atrophic vaginitis"]
description: "Clotrimazole：予測新適応症は尋常性ざ瘡 (acne (disease))（エビデンスレベル L5）。薬価基準の品目：7 件（現在収載 7 件）"
---

# Clotrimazole
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **2** 件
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

## Clotrimazole: 尋常性ざ瘡 (acne (disease))
{: .text-alpha }

## 一言要約

クロトリマゾールは、エルゴステロール合成を阻害する抗真菌薬です。
TxGNN モデルは**尋常性ざ瘡 (acne (disease))** に有効である可能性を予測していますが、この疾患を直接対象とした研究は確認されていません。
関連する臨床試験は、他剤との配合剤を用いた **1 件**（中断中）のみで、文献はありません。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 腟錠：カンジダに起因する腟炎および外陰腟炎／外用：白癬、カンジダ症、癜風の皮膚真菌症 |
| 予測新規適応症 | 尋常性ざ瘡 (acne (disease)) |
| TxGNN 予測スコア | 0.9986 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 7 件／全 7 件） |
| 承認番号数 | 7 件（有効 7 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-clotrimazole-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（クロトリマゾール腟錠100mg「F」、エンペシドクリーム1％）の効能又は効果は「腟錠：カンジダに起因する腟炎および外陰腟炎／外用：白癬、カンジダ症、癜風の皮膚真菌症」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：クロトリマゾール腟錠100mg「F」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00067870、2023年12月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00067870)；[添付文書（効能又は効果）：エンペシドクリーム1％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00057557、2023年4月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00057557)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-clotrimazole-1 -->

## この予測が妥当である理由

米国 FDA が承認した Clotrimazole の添付文書（Prescribing Information）の「Clinical Pharmacology」の項によると（非公式訳）、「クロトリマゾールは広域スペクトルの抗真菌薬であり、細胞膜の透過性を変化させることにより病原性酵母の増殖を阻害する。クロトリマゾールの作用は薬物濃度20 mcg/mLまでは静真菌的であり、より高濃度ではin vitroにおいてCandida albicansおよびその他のCandida属菌種に対して殺真菌的である可能性がある。」英語原文："Clotrimazole is a broad-spectrum antifungal agent that inhibits the growth of pathogenic yeasts by altering the permeability of cell membranes. The action of clotrimazole is fungistatic at concentrations of drug up to 20 mcg/mL and may be fungicidal in vitro against Candida albicans and other species of the genus Candida at higher concentrations."（[DailyMed: clotrimazole prescribing information, Rising Pharma Holdings, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=980736aa-751a-4642-ab85-a309435fd02f)、版 2025-03-27、参照日 2026-11-19）。既知の情報によると、クロトリマゾールは真菌の CYP51（エルゴステロール合成に関わる酵素）を阻害する抗真菌薬です。

ざ瘡では Malassezia（マラセチア）などの皮膚常在真菌が炎症に関与する可能性が議論されており、真菌の定着や局所炎症を抑えることで間接的に作用する可能性があります。ただし、ざ瘡への直接的な作用は推測の域を出ません。

また、ざ瘡を直接対象とした試験や文献は見当たらないため、この予測は現時点ではモデル予測の段階にとどまります。

## 臨床試験エビデンス

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT01244256](https://clinicaltrials.gov/study/NCT01244256) | Phase 2/3 | 中断 | 80 | ベクロメタゾン + ゲンタマイシン + クロトリマゾール配合クリームの有効性比較試験。配合剤のため、クロトリマゾール単独の効果は切り分けられない |

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620656502 | クロトリマゾールクリーム１％「イワキ」 | 有効 |
| 670656601 | エンペシドクリーム１％（選） | 有効 |
| 620656601 | エンペシドクリーム１％ | 有効 |
| 620557901 | クロトリマゾール腟錠１００ｍｇ「Ｆ」 | 有効 |

上表はデータ上の 7 件のうち 4 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-clotrimazole-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Clotrimazole のデータには医薬品コードが 7 件あり、うち有効が 7 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | クリーム１％「イワキ」 | 1 |
| 規格・剤形 | クリーム１％（選） | 1 |
| 規格・剤形 | クリーム１％ | 1 |
| 規格・剤形 | 錠１００ｍｇ「Ｆ」 | 1 |
| 規格・剤形 | 錠１００ｍｇ「Ｆ」（類） | 1 |
| 規格・剤形 | クリーム１％「イワキ」（類） | 1 |
| 規格・剤形 | クリーム１％（類） | 1 |
| 単剤／配合剤 | 単剤 | 7 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 7 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-clotrimazole-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：本報告用に集計したデータでは 100 件の相互作用が確認されています。重大（Major）なものとして、フェンタニル、アルフェンタニル、アミオダロン、ヒドロコドンなどがあります。中等度（Moderate）には、パクリタキセル、アベマシクリブ、アカラブルチニブ、ニフェジピン、アムロジピン、アピキサバン、アプレピタント、アルプラゾラム、エストラジオールなどが含まれます。CYP3A4 を介した併用薬の血中濃度変動に注意が必要です。

その他の警告・禁忌については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- ざ瘡を直接対象とした研究はなく、唯一の臨床試験も中断中の配合剤試験で、クロトリマゾール単独の効果を評価できません。エビデンスレベルは L5 で、現時点では進める根拠が不足しています。

**進める場合に必要なもの：**
- ざ瘡（特に Malassezia 関連病変）に対するクロトリマゾール単剤の前臨床・臨床データ
- 詳細な作用機序データ（MOA）の整備
- 添付文書の警告・禁忌の確認と、安全性スクリーニングの実施
- 外用での適用を想定した剤形・投与経路の適合性評価

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: clotrimazole prescribing information, Rising Pharma Holdings, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=980736aa-751a-4642-ab85-a309435fd02f) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→腟錠：カンジダに起因する腟炎および外陰腟炎／外用：白癬、カンジダ症、癜風の皮膚真菌症… | 訂正 | [添付文書（効能又は効果）：クロトリマゾール腟錠100mg「F」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00067870、2023年12月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00067870)；[添付文書（効能又は効果）：エンペシドクリーム1％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00057557、2023年4月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00057557)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 7 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：エンペシド

**販売名（規格別）**：エンペシドクリーム1%、クロトリマゾールクリーム1%、クロトリマゾール腟錠100mg
<!-- brand-names:end -->

