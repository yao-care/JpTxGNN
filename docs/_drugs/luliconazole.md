---
layout: default
title: Luliconazole
parent: モデル予測のみ
nav_order: 198
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-01
monitor_inn: "Luliconazole"
predicted_indications: ["endothrix infectious disease", "ectothrix infectious disease"]
description: "Luliconazole：予測新適応症は毛内菌感染症 (endothrix infectious disease)（エビデンスレベル L5）。薬価基準の品目：2 件（現在収載 2 件）"
---

# Luliconazole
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

## Luliconazole: 毛内菌感染症 (endothrix infectious disease)
{: .text-alpha }

## 一言要約

ルリコナゾールは外用のアゾール系抗真菌薬です。
TxGNN モデルは**毛内菌感染症 (endothrix infectious disease)** に有効である可能性を予測していますが、現時点で関連する臨床試験も文献も見つかっておらず、エビデンスはモデル予測のみです。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 白癬（足白癬、体部白癬、股部白癬）、カンジダ症（指間びらん症、間擦疹）、癜風／爪白癬（爪外用液） |
| 予測新規適応症 | 毛内菌感染症 (endothrix infectious disease) |
| TxGNN 予測スコア | 0.9910 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 2 件／全 2 件） |
| 承認番号数 | 2 件（有効 2 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-luliconazole-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（ルリコンクリーム1％、ルコナック爪外用液5％）の効能又は効果は「白癬（足白癬、体部白癬、股部白癬）、カンジダ症（指間びらん症、間擦疹）、癜風／爪白癬（爪外用液）」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ルリコンクリーム1％ 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00061378、2024年7月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00061378)；[添付文書（効能又は効果）：ルコナック爪外用液5％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00066070、2022年10月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00066070)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-luliconazole-1 -->

## この予測が妥当である理由

米国 FDA が承認した Luliconazole の添付文書（Prescribing Information）の「Mechanism of Action」および「Microbiology」の項によると（非公式訳）、「LUZUクリーム1%はアゾール系抗真菌薬である。[…] ルリコナゾールはアゾール系に属する抗真菌薬である。皮膚糸状菌に対する正確な作用機序は不明であるが、ルリコナゾールはラノステロール脱メチル化酵素を阻害することによりエルゴステロール合成を阻害すると考えられる。」英語原文："LUZU Cream, 1% is an azole antifungal. […] Luliconazole is an antifungal that belongs to the azole class. Although the exact mechanism of action against dermatophytes is unknown, luliconazole appears to inhibit ergosterol synthesis by inhibiting the enzyme lanosterol demethylase."（[DailyMed: Luzu (luliconazole) prescribing information, Bausch Health US, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a7016010-ce43-4c09-8d21-aeb697ffed31)、版 2020-04-01、参照日 2026-11-19）。ルリコナゾールはアゾール系の抗真菌薬に分類され、皮膚糸状菌に対する外用薬として用いられています。アゾール系は一般に真菌の細胞膜合成を阻害することで抗真菌作用を示します。

毛内菌感染症は、Trichophyton tonsurans などの皮膚糸状菌が毛幹の内部で増殖する感染症です。原因菌がアゾール系薬剤に感受性を示す可能性があるため、機序的には適用可能と考えられます。

ただし、感染部位が毛包内の毛幹であるため、外用剤では薬物が十分に浸透しない可能性があります。今回のデータには、この点を裏付ける試験や文献はありません。投与経路との適合性も未評価です。

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620002498 | ルリコン液１％ | 有効 |

上表はデータ上の 2 件のうち 1 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-luliconazole-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Luliconazole のデータには医薬品コードが 2 件あり、うち有効が 2 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 液１％ | 1 |
| 規格・剤形 | 液５％ | 1 |
| 単剤／配合剤 | 単剤 | 2 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 2 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-luliconazole-1 -->

## 安全性に関する考慮事項

安全性情報については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
関連する臨床試験も文献もなく、根拠は TxGNN の予測と薬剤クラスの機序のみです。毛包内感染に対する外用剤の浸透性にも懸念があります。

**進める場合に必要なもの：**
- 毛内菌感染症に対する臨床試験または文献の収集
- 詳細な作用機序データ（MOA）の取得
- 添付文書の警告・禁忌情報の確認
- 外用剤の毛包内への浸透性と投与経路の適合性の評価

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Luzu (luliconazole) prescribing information, Bausch Health US, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a7016010-ce43-4c09-8d21-aeb697ffed31) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→白癬（足白癬、体部白癬、股部白癬）、カンジダ症（指間びらん症、間擦疹）、癜風／爪白癬（爪外… | 訂正 | [添付文書（効能又は効果）：ルリコンクリーム1％ 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00061378、2024年7月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00061378)；[添付文書（効能又は効果）：ルコナック爪外用液5％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00066070、2022年10月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00066070)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 2 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ルコナック、ルリコン

**販売名（規格別）**：ルリコナゾールクリーム1%、ルリコナゾール軟膏1%、ルリコンクリーム1%、ルリコン液1%、ルリコン軟膏1%
<!-- brand-names:end -->

