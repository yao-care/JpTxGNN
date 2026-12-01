---
layout: default
title: Icosapent Ethyl
parent: モデル予測のみ
nav_order: 159
evidence_level: L5
indication_count: 1
monitor_inn: "Icosapent ethyl"
predicted_indications: ["hemoglobinopathy"]
last_modified_at: 2026-11-24
description: "Icosapent Ethyl：予測新適応症はヘモグロビン異常症 (hemoglobinopathy)（エビデンスレベル L5）。既存適応症：脂質異常症（高脂血症）、閉塞性動脈硬化症"
---

# Icosapent Ethyl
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

## イコサペント酸エチル：脂質異常症・閉塞性動脈硬化症から ヘモグロビン異常症 へ
{: .text-alpha }

## 一言要約

イコサペント酸エチル（Icosapent ethyl、精製 EPA エチルエステル）は、元々脂質異常症治療薬・血小板凝集抑制薬として、高脂血症と閉塞性動脈硬化症に使用されていました。
TxGNN モデルは**ヘモグロビン異常症 (hemoglobinopathy)** に有効である可能性を予測していますが、現時点で裏付けとなる臨床試験や文献は確認されておらず、**モデル予測のみ**の段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 脂質異常症（高脂血症）、閉塞性動脈硬化症 |
| 予測新規適応症 | ヘモグロビン異常症 (hemoglobinopathy) |
| TxGNN 予測スコア | 0.9909 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 19 件以上） |
| 承認番号数 | 20 件以上 |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Icosapent Ethyl の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「EPAは肝臓における超低比重リポタンパク質トリグリセリド（VLDL-TG）の合成及び/又は分泌を低下させ、循環血中のVLDL粒子からのTGクリアランスを亢進させることが試験により示唆されている。考えられる作用機序には、β酸化の亢進、アシルCoA:1,2-ジアシルグリセロールアシルトランスフェラーゼ（DGAT）の阻害、肝臓における脂肪生成の低下、及び血漿リポタンパク質リパーゼ活性の上昇が含まれる。」英語原文："Studies suggest that EPA reduces hepatic very low-density lipoprotein triglycerides (VLDL-TG) synthesis and/or secretion and enhances TG clearance from circulating VLDL particles. Potential mechanisms of action include increased β-oxidation; inhibition of acyl-CoA:1,2-diacylglycerol acyltransferase (DGAT); decreased lipogenesis in the liver; and increased plasma lipoprotein lipase activity."（[DailyMed: Icosapent (icosapent ethyl) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cc28828d-beab-45cc-a3b6-151c5fee3924)、版 2026-08-10、参照日 2026-11-19）。既知の情報によると、イコサペント酸エチルは精製 EPA エチルエステルで、抗炎症作用、血小板凝集抑制作用、中性脂肪低下作用を持つことが知られています。

鎌状赤血球症などのヘモグロビン異常症では、慢性炎症、血管内皮の活性化、血管閉塞が病態の中心にあります。EPA の抗炎症作用と血小板凝集抑制作用は、理論上これらを和らげる可能性があります。閉塞性動脈硬化症という血流障害の既存適応症とも、血管の閉塞や血小板機能という点で関連があります。

ただし、この関連性は TxGNN の予測（スコア 0.9909）と機序からの推論に基づくものです。臨床・文献による裏付けはまだありません。

## 日本市販情報

件数と状態はクイック概要と下表のとおりです。代表的なものを示します。

<!-- review:begin jp-lic-20261201s-icosapent_ethyl-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本で現在有効な承認は 20 件あります。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-icosapent_ethyl-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620815601 | イコサペント酸エチルカプセル３００ｍｇ「日医工」 | 有効 |
| 620817703 | イコサペント酸エチルカプセル３００ｍｇ「ＢＭＤ」 | 有効 |
| 620816501 | イコサペント酸エチルカプセル３００ｍｇ「サワイ」 | 有効 |
| 621315603 | イコサペント酸エチルカプセル３００ｍｇ「杏林」 | 有効 |
| 673390006 | エパデールカプセル３００ ３００ｍｇ（選） | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

## 安全性に関する考慮事項

安全性情報については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測スコアは高いものの、裏付けとなる臨床試験・文献がなく、エビデンスはモデル予測のみ（L5）です。添付文書ベースの安全性情報は未取得のため、現時点では先に進められません。

<!-- review:begin jp-lic-20261201s-icosapent_ethyl-2 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では有効な承認が 20 件ありますが、添付文書ベースの安全性情報は未取得のため、現時点では先に進められません。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-icosapent_ethyl-2 -->

**進める場合に必要なもの：**
- 添付文書（PMDA）の警告・禁忌情報の取得と安全性スクリーニング
- 詳細な薬物作用機序データ（MOA）の補充
- ヘモグロビン異常症（特に鎌状赤血球症）に関する臨床試験・文献の調査
- 剤形・投与経路の適合性の確認
- 既存薬との類似性評価と、現在入手可能な製剤の確認

<!-- review:begin jp-lic-20261106-icosapent_ethyl-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「既存薬との類似性評価と、現在入手可能な製剤（取消済み承認との関係）の確認」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-icosapent_ethyl-1 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「取消済み承認との関係」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Icosapent (icosapent ethyl) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cc28828d-beab-45cc-a3b6-151c5fee3924) |
| 2026-12-01 | 「日本で現在有効な承認は 20 件あります。」→件数と状態はクイック概要と下表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 「日本では有効な承認が 20 件ありますが、添付文書ベースの安全性情報は未取得…」→添付文書ベースの安全性情報は未取得のため、現時点では先に進められません。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：エパデール、エパデールEM、エパデールS

**販売名（規格別）**：イコサペント酸エチル300mgカプセル、イコサペント酸エチル300mg粒状カプセル、イコサペント酸エチル600mg粒状カプセル、イコサペント酸エチル900mg粒状カプセル、イコサペント酸エチルカプセル300mg、イコサペント酸エチル粒状カプセル300mg、イコサペント酸エチル粒状カプセル600mg、イコサペント酸エチル粒状カプセル900mg、エパデールEMカプセル2g、エパデールS300 300mg、エパデールS600 600mg、エパデールS900 900mg、エパデールカプセル300 300mg
<!-- brand-names:end -->

