---
layout: default
title: Adapalene
parent: モデル予測のみ
nav_order: 16
evidence_level: L5
indication_count: 1
monitor_inn: "Adapalene"
predicted_indications: ["zinc, elevated plasma"]
last_modified_at: 2026-11-24
description: "Adapalene：予測新適応症は血漿亜鉛高値 (zinc, elevated plasma)（エビデンスレベル L5）。既存適応症：尋常性ざ瘡"
---

# Adapalene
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

## アダパレン：尋常性ざ瘡から血漿亜鉛高値へ
{: .text-alpha }

## 一言要約

アダパレンはレチノイン酸受容体（RAR）作動薬で、元々**尋常性ざ瘡（ニキビ）**の治療に使用されていました。
TxGNN モデルは **血漿亜鉛高値 (zinc, elevated plasma)** に有効である可能性を予測していますが、
現在、この方向性を支持する**臨床試験・文献はいずれもなく**、モデル予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 尋常性ざ瘡 |
| 予測新規適応症 | 血漿亜鉛高値 (zinc, elevated plasma) |
| TxGNN 予測スコア | 0.9951 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 14 件／全 14 件） |
| 承認番号数 | 14 件（有効 14 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Adapalene の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「アダパレンは特定のレチノイン酸核内受容体に結合するが、細胞質内の受容体タンパク質には結合しない。生化学的および薬理学的プロファイル試験により、アダパレンは細胞分化、角化および炎症過程の調節作用を有することが示されている。」英語原文："Adapalene binds to specific retinoic acid nuclear receptors but does not bind to cytosolic receptor protein. Biochemical and pharmacological profile studies have demonstrated that adapalene is a modulator of cellular differentiation, keratinization, and inflammatory processes."（[DailyMed: Differin (adapalene) prescribing information, Galderma Laboratories, L.P.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a0031324-92a6-4c11-90e2-c2818f7278ec)、版 2023-12-27、参照日 2026-11-19）。既知の情報によると、アダパレンは RAR（β/γ 選択性）作動薬で、尋常性ざ瘡の治療薬として使用されてきました。

ただし、RAR 作動作用と血漿亜鉛値の調節を結びつける確立した機序は見当たりません。ざ瘡と血漿亜鉛高値の間にも、明確な病態上の関連性は確認できません。

TxGNN のスコアは高いものの（0.9951）、ネットワークに基づく推論にすぎず、裏付けとなる臨床試験や文献はありません。現時点では仮説の段階であり、妥当性は限定的です。

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620008449 | ディフェリンゲル０．１％ | 有効 |
| 670008449 | ディフェリンゲル０．１％（選） | 有効 |
| 622594501 | アダパレンゲル０．１％「ＪＧ」 | 有効 |
| 622606401 | アダパレンクリーム０．１％「ニプロ」 | 有効 |
| 622510101 | エピデュオゲル | 有効 |

上表はデータ上の 14 件のうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lic-20261201s-adapalene-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「※ 日本国内で販売されており、14 件の承認のうち 14 件が有効です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-adapalene-1 -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連疾患**（添付文書の記載ではなく、TxGNN 知識グラフに基づく）：光感受性疾患、光突発反応、剥脱性皮膚炎、皮膚炎
- **薬物相互作用**：58 件が検出されています。主なものはパントプラゾール、ドキシサイクリン、オメプラゾール、トリアムシノロン、プレドニゾン、テトラサイクリン、ミノサイクリン、メトロニダゾールなどです。重症度は未分類です。

警告・禁忌の詳細については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 予測を支持する臨床試験や文献がなく、エビデンスはモデル予測のみ（L5）です。RAR 作動作用と血漿亜鉛高値を結ぶ機序も確認できません。

<!-- review:begin jp-lic-20261106-adapalene-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「RAR 作動作用と血漿亜鉛高値を結ぶ機序も確認できません。／日本では有効な承認が残っておらず、添付文書の警告・禁忌情報も未取得です。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-adapalene-1 -->

**進める場合に必要なもの：**
- 添付文書（PMDA）の警告・禁忌情報の取得と安全性スクリーニング
- 作用機序（MOA）データの補充（DrugBank など）
- RAR 作動作用と亜鉛代謝の関連を示す前臨床・機序研究の調査
- 外用剤である本剤の投与経路と、予測適応症（全身性の血中亜鉛異常）との適合性の確認
- 血漿亜鉛高値の疾患定義と臨床的意義の確認

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本では有効な承認が残っておらず、添付文書の警告・禁忌情報も未取得です」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Differin (adapalene) prescribing information, Galderma Laboratories, L.P.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a0031324-92a6-4c11-90e2-c2818f7278ec) |
| 2026-12-01 | 「※ 日本国内で販売されており、14 件の承認のうち 14 件が有効です。」→（削除） | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ディフェリン

**販売名（規格別）**：アダパレンクリーム0.1%、アダパレンゲル0.1%、ディフェリンゲル0.1%

**配合剤（この成分を含む）**：エピデュオゲル
<!-- brand-names:end -->

