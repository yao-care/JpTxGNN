---
layout: default
title: Ethosuximide
parent: モデル予測のみ
nav_order: 123
evidence_level: L5
indication_count: 1
monitor_inn: "Ethosuximide"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis"]
last_modified_at: 2026-11-24
description: "Ethosuximide：予測新適応症は腎性抗利尿ホルモン不適合分泌症候群 (Nephrogenic Syndrome of Inappropriate Antidiuresis)（エビデンスレベル L5）。既存適応症：欠神てんかん"
---

# Ethosuximide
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

## エトスクシミド：欠神てんかんから腎性抗利尿ホルモン不適合分泌症候群へ
{: .text-alpha }

## 一言要約

エトスクシミドは T 型カルシウムチャネル阻害薬で、元々欠神てんかんの治療に使用されていました。
TxGNN モデルは**腎性抗利尿ホルモン不適合分泌症候群 (Nephrogenic Syndrome of Inappropriate Antidiuresis)** に有効である可能性を予測していますが、関連する臨床試験・文献は**どちらも 0 件**で、モデル予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 欠神てんかん |
| 予測新規適応症 | 腎性抗利尿ホルモン不適合分泌症候群 (Nephrogenic Syndrome of Inappropriate Antidiuresis) |
| TxGNN 予測スコア | 0.9991 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 2 件／全 2 件） |
| 承認番号数 | 2 件（有効 2 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

エトスクシミドは T 型カルシウムチャネルを阻害し、欠神てんかんの治療に用いられてきました。米国 FDA が承認した Ethosuximide の添付文書（Prescribing Information）の「Clinical Pharmacology」の項によると（非公式訳）、「エトスクシミドは、欠神（小発作）発作によくみられる意識消失に伴う、発作性の毎秒3サイクルの棘徐波活動を抑制する。てんかん様発作の頻度は、運動皮質の抑制及び痙攣誘発刺激に対する中枢神経系の閾値の上昇によると考えられる機序により減少する。」英語原文："Ethosuximide suppresses the paroxysmal three cycle per second spike and wave activity associated with lapses of consciousness which is common in absence (petit mal) seizures. The frequency of epileptiform attacks is reduced, apparently by depression of the motor cortex and elevation of the threshold of the central nervous system to convulsive stimuli."（[DailyMed: Zarontin (ethosuximide) prescribing information, Parke-Davis Div of Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0e008f33-70a1-4bc6-b3a0-d45214418ab6)、版 2026-05-25、参照日 2026-11-19）。

腎性抗利尿ホルモン不適合分泌症候群は、バソプレシン V2 受容体 (AVPR2) の機能獲得型変異、まれに GNAS の変異により、腎集合管で受容体シグナルが持続的に活性化して起こります。

T 型カルシウムチャネル阻害から V2 受容体経路へつながる確立した機序は見つかっていません。そのため、高い予測スコア (0.9991) にもかかわらず、現時点でこの予測を裏付ける生物学的根拠は確認できません。既存適応症との類似性についても、評価は未実施です。

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620006918 | ザロンチンシロップ５％ | 有効 |

上表はデータ上の 2 件のうち 1 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-ethosuximide-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Ethosuximide のデータには医薬品コードが 2 件あり、うち有効が 2 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | シロップ５％ | 1 |
| 規格・剤形 | 散５０％ | 1 |
| 単剤／配合剤 | 単剤 | 2 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 2 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-ethosuximide-1 -->

## 安全性に関する考慮事項

- **禁忌（知識グラフ上の禁忌関連疾患）**：添付文書の記載ではなく、TxGNN 知識グラフの薬物－疾患禁忌情報に基づきます。
  - 血液・免疫系：血液疾患、好中球減少症、無顆粒球症、全身性エリテマトーデス（小児期発症を含む）
  - 臓器障害：腎疾患、肝疾患、胆嚢疾患、膿尿管症
  - 代謝：急性間欠性ポルフィリン症
  - 精神系：不安障害、神経症性障害、気分変調性障害
- **薬物相互作用**：92 件が報告されています。代表例（いずれも中等度）は次のとおりです。
  - 中枢抑制作用の増強が懸念される薬剤：モルヒネ、オピウム、エタノール、プロメタジン、クロルフェニラミン
  - 制吐薬・関連薬：アプレピタント、メトクロプラミド、ドロナビノール、ナビロン
  - 抗マラリア薬：クロロキン、メフロキン、ヒドロキシクロロキン
  - 葉酸関連：葉酸、ロイコボリン、レボロイコボリン
  - その他：コビシスタット、デフェラシロクス、ホスタマチニブ、シブトラミン

添付文書の警告・禁忌の情報は、今回取得できていません。詳細は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測スコアは高いものの、臨床試験・文献が一切なく、機序的な裏付けも確認できません。

<!-- review:begin jp-lic-20261106-ethosuximide-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「予測スコアは高いものの、臨床試験・文献が一切なく、機序的な裏付けも確認できません。日本では承認が失効しており、現時点でこの方向性を進める根拠は不十分です。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-ethosuximide-1 -->

**進める場合に必要なもの：**
- 添付文書（PMDA）の警告・禁忌情報の取得（安全性スクリーニングの前提）
- 詳細な作用機序データ（MOA）の補充
- T 型カルシウムチャネル阻害と AVPR2/GNAS 経路の関連を示す前臨床・機序研究の探索
- 既存適応症との類似性評価と、投与経路の適合性評価
- 腎疾患・血液疾患などの禁忌関連疾患を考慮した、対象集団の安全性評価

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本では承認が失効しており、現時点でこの方向性を進める根拠は不十分です」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-12 | 表：620006918 は「失効」ではなく有効 | プログラム生成の承認情報表に置き換え（元の対応：訂正） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Zarontin (ethosuximide) prescribing information, Parke-Davis Div of Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0e008f33-70a1-4bc6-b3a0-d45214418ab6) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 2 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ザロンチン

**販売名（規格別）**：ザロンチンシロップ5%
<!-- brand-names:end -->

