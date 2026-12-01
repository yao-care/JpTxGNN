---
layout: default
title: Levocetirizine
parent: モデル予測のみ
nav_order: 183
evidence_level: L5
indication_count: 3
monitor_inn: "Levocetirizine"
predicted_indications: ["rheumatoid arthritis", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachydactyly-syndactyly syndrome"]
last_modified_at: 2026-12-01
description: "Levocetirizine：予測新適応症は関節リウマチ (Rheumatoid Arthritis)（エビデンスレベル L5）。既存適応症：アレルギー性鼻炎、蕁麻疹、湿疹・皮膚炎、痒疹、皮膚そう痒症（小児は皮膚疾患に伴うそう痒）"
---

# Levocetirizine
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

## レボセチリジン：アレルギー性鼻炎から関節リウマチへ
{: .text-alpha }

## 一言要約

レボセチリジンは選択的 H1 受容体拮抗薬で、元々アレルギー性鼻炎の治療に使用されていました。
TxGNN モデルは**関節リウマチ (Rheumatoid Arthritis)** に有効である可能性を予測していますが、
現在、関連する臨床試験や文献は**確認されておらず**、モデル予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | アレルギー性鼻炎、蕁麻疹、湿疹・皮膚炎、痒疹、皮膚そう痒症（小児は皮膚疾患に伴うそう痒） |
| 予測新規適応症 | 関節リウマチ (Rheumatoid Arthritis) |
| TxGNN 予測スコア | 0.9973 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 18 件以上） |
| 承認番号数 | 20 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201o-levocetirizine-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／アレルギー性鼻炎（抗アレルギー薬、H1 受容体拮抗薬）」でした。訂正：添付文書（ザイザルシロップ0.05％）の効能・効果は「アレルギー性鼻炎、蕁麻疹、湿疹・皮膚炎、痒疹、皮膚そう痒症（小児は皮膚疾患に伴うそう痒）」です。「アレルギー性鼻炎（抗アレルギー薬、H1 受容体拮抗薬）」は効能・効果の一部しか載せていないか、薬効分類名を含んでいます（2026-12-01 確認）。出典：[添付文書（効能または効果）：ザイザルシロップ0.05％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00062678）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00062678)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-levocetirizine-1 -->

## この予測が妥当である理由

米国 FDA が承認した Levocetirizine の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「レボセチリジンは、セチリジンの活性エナンチオマーであり、抗ヒスタミン薬である。その主な作用はH 1受容体の選択的阻害を介して発現する。レボセチリジンの抗ヒスタミン活性は、様々な動物モデル及びヒトモデルにおいて確認されている。」英語原文："Levocetirizine, the active enantiomer of cetirizine, is an antihistamine; its principal effects are mediated via selective inhibition of H 1 receptors. The antihistaminic activity of levocetirizine has been documented in a variety of animal and human models."（[DailyMed: Xyzal (levocetirizine dihydrochloride) prescribing information, Chattem, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1673f7ff-0c7c-4403-86cf-c05eb1475222)、版 2025-07-22、参照日 2026-11-19）。既知の情報によると、レボセチリジンは選択的 H1 受容体拮抗薬であり、アレルギー性鼻炎での有効性が確立されています。

ヒスタミンのシグナルは、関節リウマチにおける滑膜の炎症や血管透過性に関与する可能性があり、H1 受容体の遮断が機序的に関連する可能性はあります。ただし、この関連性は推測の域を出ません。

TxGNN の予測が唯一の根拠であり、臨床試験も文献も存在しないため、妥当性の裏付けは限定的です。

なお、同じモデルが上位に挙げた他の予測（コロボーマ性小眼球症・根幹部肢異形成症候群、合指趾症を伴う短指症候群）は、H1 受容体拮抗との機序的な関連が見られず、ネットワーク上の関連に基づくものと考えられます。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

## 日本市販情報

主な承認は以下のとおりです。

<!-- review:begin jp-lic-20261106-levocetirizine-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「現在、有効な承認はなく、20 件すべてが失効・取消となっています。主な承認は以下のとおりです。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-levocetirizine-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622036701 | ザイザル錠５ｍｇ | 有効 |
| 622308201 | ザイザルシロップ０．０５％ | 有効 |
| 622813601 | レボセチリジン塩酸塩錠５ｍｇ「サワイ」 | 有効 |
| 622810001 | レボセチリジン塩酸塩錠５ｍｇ「サンド」 | 有効 |
| 622804101 | レボセチリジン塩酸塩ドライシロップ０．５％「日本臓器」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

## 安全性に関する考慮事項

- **腎疾患関連の禁忌候補**：知識グラフ上では、腎疾患、慢性腎臓病、慢性腎不全、末期腎不全、膿尿管症との関連が禁忌として示されています（添付文書の記載ではなく、モデルのデータに基づく）。
- **薬物相互作用**：100 件の相互作用が確認されています。主なものは以下のとおりです。
  - 中等度：ロペラミド、モルヒネ、フェンタニル、ジヒドロコデイン、オピウムなどのオピオイド系
  - 中等度：ブプロピオン、メトクロプラミド、プロメタジン、クロルフェニラミン、エタノール
  - 軽度：ヒアルロニダーゼ
  - 中枢抑制作用の増強が主な懸念と考えられます。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測は TxGNN のスコアのみに基づいており、臨床試験も文献もありません。現時点で次の段階へ進める根拠は不足しています。

<!-- review:begin jp-lic-20261201s-levocetirizine-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「また、日本では有効な承認が残っていません。現時点で」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-levocetirizine-1 -->

**進める場合に必要なもの：**
- 添付文書（PMDA）の警告・禁忌情報の取得と確認
- 詳細な薬物作用機序データ（MOA）の補充
- 関節リウマチにおけるヒスタミン／H1 受容体の関与を示す前臨床・文献調査
- 日本での販売・承認状況の再確認
- 腎機能低下患者に対する安全性評価計画

<!-- review:begin jp-lic-20261106-levocetirizine-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「日本での販売・承認状況の再確認（失効の理由を含む）」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-levocetirizine-2 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「現在、有効な承認はなく、20 件すべてが失効・取消となっています」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「失効の理由を含む」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Xyzal (levocetirizine dihydrochloride) prescribing information, Chattem, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1673f7ff-0c7c-4403-86cf-c05eb1475222) |
| 2026-12-01 | 「また、日本では有効な承認が残っていません。現時点で」→現時点で | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：アレルギー性鼻炎（抗アレルギー薬、H1 受容体拮抗薬）→アレルギー性鼻炎、蕁麻疹、湿疹・皮膚炎、痒疹、皮膚そう痒症（小児は皮膚疾患に伴う… | 訂正 | [添付文書（効能または効果）：ザイザルシロップ0.05％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00062678）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00062678)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：アレルギー性鼻炎（抗アレルギー薬、H1 受容体拮抗薬）→アレルギー性鼻炎、蕁麻疹、湿疹・皮膚炎、痒疹、皮膚そう痒症（小児は皮膚疾患に伴う… | 訂正 | [添付文書（効能または効果）：ザイザルシロップ0.05％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00062678）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00062678)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ザイザル

**販売名（規格別）**：ザイザルシロップ0.05%、ザイザル錠5mg、レボセチリジン塩酸塩0.05%シロップ、レボセチリジン塩酸塩2.5mg錠、レボセチリジン塩酸塩5mg口腔内崩壊錠、レボセチリジン塩酸塩5mg錠、レボセチリジン塩酸塩DS0.5%、レボセチリジン塩酸塩OD錠2.5mg、レボセチリジン塩酸塩OD錠5mg、レボセチリジン塩酸塩シロップ0.05%、レボセチリジン塩酸塩ドライシロップ0.5%、レボセチリジン塩酸塩錠2.5mg、レボセチリジン塩酸塩錠5mg
<!-- brand-names:end -->

