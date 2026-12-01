---
layout: default
title: Epinastine
parent: モデル予測のみ
nav_order: 114
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Epinastine：予測新適応症は酒さ性結膜炎 (Rosacea Conjunctivitis)（エビデンスレベル L5）。既存適応症：気管支喘息、アレルギー性鼻炎、尋常性乾癬"
monitor_inn: "Epinastine"
predicted_indications: ["rosacea conjunctivitis", "allergic urticaria"]
---

# Epinastine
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

## エピナスチン：気管支喘息・アレルギー性鼻炎・尋常性乾癬から rosacea conjunctivitis（酒さ性結膜炎）へ
{: .text-alpha }

## 一言要約

エピナスチンは H1 受容体拮抗薬（抗アレルギー薬）で、元々気管支喘息、アレルギー性鼻炎、尋常性乾癬の治療に使用されていました。
TxGNN モデルは**酒さ性結膜炎 (Rosacea Conjunctivitis)** に有効である可能性を予測していますが、この適応症を直接支持する臨床試験や文献は現時点でなく、エビデンスはモデル予測のみ（L5）です。
なお、2 番目の予測候補である**アレルギー性蕁麻疹 (Allergic Urticaria)** には、10 編の文献（レビュー、ヒスタミン誘発膨疹・紅斑試験など）があります。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 気管支喘息、アレルギー性鼻炎、尋常性乾癬 |
| 予測新規適応症 | 酒さ性結膜炎 (Rosacea Conjunctivitis) |
| TxGNN 予測スコア | 0.9957 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 70 件以上） |
| 承認番号数 | 71 件以上 |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Epinastine の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「エピナスチンは局所で作用する直接的なH 1 -受容体拮抗薬であり、肥満細胞からのヒスタミン遊離の阻害薬である。エピナスチンはヒスタミンH 1 -受容体に選択的であり、ヒスタミンH 2 -受容体に対しても親和性を有する。」英語原文："Epinastine is a topically active, direct H 1 -receptor antagonist and an inhibitor of the release of histamine from the mast cell. Epinastine is selective for the histamine H 1 -receptor and has affinity for the histamine H 2 -receptor."（[DailyMed: epinastine hydrochloride prescribing information, Somerset Therapeutics, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0d4ee45c-e58f-4b7c-b389-898f5c27f54d)、版 2025-03-22、参照日 2026-11-19）。既知の情報によると、エピナスチンは H1 受容体拮抗作用を持つ第二世代の抗アレルギー薬で、肥満細胞の安定化作用も併せ持つとされています。ヒスタミンが関与する眼表面の炎症を和らげる可能性があります。

既存適応症（喘息、アレルギー性鼻炎、乾癬）はいずれも免疫・炎症が関わる疾患で、ヒスタミン関連の炎症経路という点で酒さ性結膜炎と部分的に重なります。

ただし、酒さ性結膜炎は主にマイボーム腺機能不全と炎症が原因とされ、ヒスタミン経路だけでは説明しきれません。この予測を裏付ける臨床・文献エビデンスは、TxGNN の予測以外にありません。

## 文献エビデンス

酒さ性結膜炎に直接関連する文献はありません。以下は、2 番目の予測候補であるアレルギー性蕁麻疹に関する文献です（参考情報）。

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [10442525](https://pubmed.ncbi.nlm.nih.gov/10442525/) | 1999 | RCT | Allergy | 健常男性で、エピナスチンを含む 6 種の抗ヒスタミン薬のヒスタミン誘発膨疹・紅斑反応の 24 時間抑制効果をプラセボと比較 |
| [15510239](https://pubmed.ncbi.nlm.nih.gov/15510239/) | 2004 | Review | Drugs of Today | エピナスチンのアトピー性疾患（アレルギー性鼻炎、結膜炎、喘息など）への使用の総説 |
| [12845334](https://pubmed.ncbi.nlm.nih.gov/12845334/) | 2000 | Review | Drugs of Today | 抗ヒスタミン作用に加え、抗ロイコトリエン、抗 PAF 作用や肥満細胞からのメディエーター遊離抑制を持つことを整理 |
| [11829715](https://pubmed.ncbi.nlm.nih.gov/11829715/) | 2002 | Review | Expert Opin Investig Drugs | アレルギー性鼻炎、喘息、結膜炎、慢性特発性蕁麻疹に共通するヒスタミン関連機序と抗ヒスタミン薬の開発状況 |
| [10876807](https://pubmed.ncbi.nlm.nih.gov/10876807/) | 2000 | Review | Nihon Yakurigaku Zasshi | セチリジンの薬理・臨床特性。膨疹抑制の比較対象としてエピナスチンに言及 |
| [29723372](https://pubmed.ncbi.nlm.nih.gov/29723372/) | 2018 | Cohort | An Bras Dermatol | ブラジルで販売されている主な H1 抗ヒスタミン薬のヒスタミン膨疹・紅斑抑制効果の比較 |
| [19558008](https://pubmed.ncbi.nlm.nih.gov/19558008/) | 2009 | Cohort | Ann Allergy Asthma Immunol | 第一世代と第二世代の抗ヒスタミン薬による、ヒスタミン・アレルゲン誘発皮膚反応の抑制比較 |
| [18597008](https://pubmed.ncbi.nlm.nih.gov/18597008/) | 2008 | Cohort | Methods Find Exp Clin Pharmacol | 1,742 例の大規模調査で、H1 抗ヒスタミン薬の鎮静作用を疾患別に解析 |
| [34387278](https://pubmed.ncbi.nlm.nih.gov/34387278/) | 2021 | In vitro | Curr Opin Allergy Clin Immunol | ドライアイ治療に用いられる眼科用・全身用薬の受容体親和性の評価 |
| [18524543](https://pubmed.ncbi.nlm.nih.gov/18524543/) | 2008 | 未分類 | J Dermatol Sci | 抗ヒスタミン薬が樹状細胞と CD4+ T 細胞のブドウ球菌エンテロトキシン B への反応に与える調節作用 |

## 日本市販情報

件数と状態はクイック概要と下表のとおりです。

<!-- review:begin jp-lic-20261201s-epinastine-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では現在、有効な承認が 20 件あり、販売されています。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-epinastine-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 614490030 | アレジオン錠２０ ２０ｍｇ | 有効 |
| 674490030 | アレジオン錠２０ ２０ｍｇ（選） | 薬価削除（2026-03-31） |
| 622695901 | アレジオンＬＸ点眼液０．１％ | 有効 |
| 622129602 | エピナスチン塩酸塩錠１０ｍｇ「イワキ」 | 有効 |
| 622861001 | エピナスチン塩酸塩点眼液０．０５％「わかもと」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

## 安全性に関する考慮事項

安全性情報については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 酒さ性結膜炎については、TxGNN の予測以外に臨床試験も文献もなく、エビデンスは L5 にとどまります。酒さ性結膜炎の主因はマイボーム腺機能不全と炎症で、ヒスタミン経路だけでは機序を説明しきれません。
- 添付文書の警告・禁忌情報は未取得のため、安全性の確認は完了していません。

<!-- review:begin jp-lic-20261201s-epinastine-2 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では有効な承認が 20 件あり販売されていますが、添付文書の警告・禁忌情報は未取得のため、安全性の確認は完了していません。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-epinastine-2 -->

**進める場合に必要なもの：**
- 添付文書（PMDA）の警告・禁忌情報の取得と安全性スクリーニング（現状の最優先課題）
- 詳細な作用機序データ（MOA）の補充（DrugBank など）
- 酒さ性結膜炎に関する前臨床・臨床研究の網羅的な文献調査
- 点眼剤形の入手可能性の確認
- 代替候補のアレルギー性蕁麻疹は、L3（推奨：Research Question）として別途検討可能。ただし根拠は主にヒスタミン誘発皮膚反応モデルとレビューで、蕁麻疹患者での試験はありません。

<!-- review:begin jp-lic-20261201j-epinastine-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「点眼剤形の再承認・入手可能性の確認」でした。訂正：医薬品マスター（薬価基準収載品目）の 2026-11-12 全件ファイルでは現在も有効な収載品目があるため、「再承認」を前提とした部分を除きました（2026-12-01 確認）。確認事項そのものは残しています。件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201j-epinastine-1 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: epinastine hydrochloride prescribing information, Somerset Therapeutics, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0d4ee45c-e58f-4b7c-b389-898f5c27f54d) |
| 2026-12-01 | 「日本では現在、有効な承認が 20 件あり、販売されています。」→件数と状態はクイック概要と下表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 「- 日本では有効な承認が 20 件あり販売されていますが、添付文書の警告・禁…」→- 添付文書の警告・禁忌情報は未取得のため、安全性の確認は完了していません。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 「- 点眼剤形の再承認・入手可能性の確認」→- 点眼剤形の入手可能性の確認 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：アレジオン、アレジオンLX

**販売名（規格別）**：アレジオンLX点眼液0.1%、アレジオン点眼液0.05%、アレジオン眼瞼クリーム0.5%、アレジオン錠10 10mg、アレジオン錠20 20mg、エピナスチン塩酸塩10mg錠、エピナスチン塩酸塩20mg錠、エピナスチン塩酸塩LX点眼液0.1%、エピナスチン塩酸塩内用液0.2%、エピナスチン塩酸塩点眼液0.05%、エピナスチン塩酸塩錠10mg、エピナスチン塩酸塩錠20mg
<!-- brand-names:end -->

