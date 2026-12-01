---
layout: default
title: Acarbose
parent: モデル予測のみ
nav_order: 12
evidence_level: L5
indication_count: 9
monitor_inn: "Acarbose"
predicted_indications: ["focal stiff limb syndrome", "classic stiff person syndrome", "thiamine-responsive dysfunction syndrome", "opsismodysplasia", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy", "idiopathic localized lipodystrophy", "pancreatic agenesis"]
last_modified_at: 2026-11-24
description: "Acarbose：予測新適応症はfocal stiff limb syndrome（エビデンスレベル L5）。既存適応症：糖尿病（α-グルコシダーゼ阻害薬）"
---

# Acarbose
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

## アカルボース：糖尿病から focal stiff limb syndrome へ
{: .text-alpha }

## 一言要約

アカルボースは α-グルコシダーゼ阻害薬で、元々糖尿病の治療に使用されていました。
TxGNN モデルは **focal stiff limb syndrome** に有効である可能性を予測していますが、関連する臨床試験・文献はなく、**モデル予測のみ**の段階です。
予測の機序的な裏付けも乏しく、現時点では保留が妥当です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 糖尿病（α-グルコシダーゼ阻害薬） |
| 予測新規適応症 | focal stiff limb syndrome |
| TxGNN 予測スコア | 0.9965 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 4 件／全 4 件） |
| 承認番号数 | 4 件（有効 4 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Acarbose の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「スルホニルウレア系薬剤とは異なり、アカルボース錠はインスリン分泌を促進しない。アカルボースの血糖上昇抑制作用は、膵α-アミラーゼおよび膜結合型小腸α-グルコシド加水分解酵素を競合的かつ可逆的に阻害することによる。」英語原文："In contrast to sulfonylureas, Acarbose Tablets do not enhance insulin secretion. The antihyperglycemic action of acarbose results from a competitive, reversible inhibition of pancreatic alpha-amylase and membrane-bound intestinal alpha-glucoside hydrolase enzymes."（[DailyMed: acarbose prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1ba7a072-03b0-41f2-be7a-101145bdef3a)、版 2026-08-11、参照日 2026-11-19）。既知の情報では、アカルボースは小腸の α-グルコシダーゼを阻害して炭水化物の消化・吸収を遅らせ、食後血糖の上昇を抑える薬です。

一方、focal stiff limb syndrome は神経免疫性または脊髄介在ニューロンの異常が関わる疾患です。アカルボースの作用はこの病態と結びつきません。予測は TxGNN による関連づけのみで、機序的な根拠は確認できていません。

同じ予測スコアで上位に挙がった classic stiff person syndrome についても、抗 GAD 自己免疫や GABA 作動性伝達への作用は知られていません。共通点は糖尿病の合併が多いことだけで、治療効果を支持するものではありません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

なお、他の予測候補（pancreatic agenesis）では、一般的な糖尿病、インスリン自己免疫症候群、動物モデルに関する文献が見つかっています。いずれも focal stiff limb syndrome を直接扱ったものではありません。

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 621784903 | アカルボース錠５０ｍｇ「ＮＩＧ」 | 有効 |
| 621958701 | アカルボース錠５０ｍｇ「サワイ」 | 有効 |
| 621785003 | アカルボース錠１００ｍｇ「ＮＩＧ」 | 有効 |
| 621958801 | アカルボース錠１００ｍｇ「サワイ」 | 有効 |

<!-- licenses:end -->

<!-- review:begin jp-lic-20261201s-acarbose-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「4 件の承認はいずれも有効です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-acarbose-1 -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連疾患**（添付文書ではなく TxGNN の知識グラフに基づく）：腎疾患、膿尿管症、肝疾患、胆嚢疾患、肝硬変、炎症性腸疾患、低血糖、外傷
- **薬物相互作用**：100 件の相互作用が登録されています。主なものは次のとおりです。
  - 中等度：アセタゾラミド、サルブタモール、アロエベラ葉、アルペリシブ、アンプレナビル、アリピプラゾール、アセナピン、アタザナビル、ベダキリン、ベタメタゾンなど
  - 軽度：アルビグルチド、アルクロメタゾン（外用）、リポ酸、アムシノニド、アニンジオンなど

詳細な警告・禁忌は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 臨床試験・文献がなく、エビデンスはモデル予測のみ（L5）です。
- アカルボースの作用機序と focal stiff limb syndrome の病態に妥当な接点がありません。

<!-- review:begin jp-lic-20261106-acarbose-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「アカルボースの作用機序と focal stiff limb syndrome の病態に妥当な接点がありません。／日本の販売承認も全て取消となっています。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-acarbose-1 -->

**進める場合に必要なもの：**
- 添付文書の警告・禁忌情報の取得（現時点で安全性スクリーニングに進めない状態です）
- 作用機序データの補充
- 予測疾患に対する機序的仮説の提示と、前臨床または症例レベルの裏付け
- 他の予測候補を含めた再評価。ただし、上位候補にも同様に根拠がありません。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本の販売承認も全て取消となっています」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: acarbose prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1ba7a072-03b0-41f2-be7a-101145bdef3a) |
| 2026-12-01 | 「4 件の承認はいずれも有効です。」→（削除） | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**販売名（規格別）**：アカルボース錠100mg、アカルボース錠50mg
<!-- brand-names:end -->

