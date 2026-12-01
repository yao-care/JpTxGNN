---
layout: default
title: Epirubicin
parent: モデル予測のみ
nav_order: 115
evidence_level: L5
indication_count: 7
last_modified_at: 2026-12-01
monitor_inn: "Epirubicin"
predicted_indications: ["primary pulmonary lymphoma", "well-differentiated fetal adenocarcinoma of the lung", "small cell lung carcinoma", "pulmonary blastoma", "lung mixed small cell and squamous cell carcinoma", "myeloid leukemia", "upper aerodigestive tract neoplasm"]
description: "Epirubicin：予測新適応症は原発性肺リンパ腫 (primary pulmonary lymphoma)（エビデンスレベル L5）。薬価基準の品目：8 件（現在収載 4 件）"
---

# Epirubicin
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **7** 件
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

## Epirubicin: 原発性肺リンパ腫 (primary pulmonary lymphoma)
{: .text-alpha }

## 一言要約

エピルビシンはトポイソメラーゼII阻害作用を持つ抗悪性腫瘍薬です。
TxGNN モデルは**原発性肺リンパ腫 (primary pulmonary lymphoma)** に有効である可能性を予測しています。
ただし、この疾患でエピルビシンを直接検証した臨床試験・文献は確認できず、エビデンスレベルは **L5（モデル予測のみ）** です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 急性白血病、悪性リンパ腫、乳癌、卵巣癌、胃癌、肝癌、尿路上皮癌（膀胱癌、腎盂・尿管腫瘍）の自覚的並びに他覚的症状の緩解／乳癌（術前・術後化学療法）に対する他の抗悪性腫瘍剤との併用療法 |
| 予測新規適応症 | 原発性肺リンパ腫 (primary pulmonary lymphoma) |
| TxGNN 予測スコア | 0.9971 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 4 件／全 8 件） |
| 承認番号数 | 8 件（有効 4 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-epirubicin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（エピルビシン塩酸塩注射用10mg「NK」）の効能又は効果は「急性白血病、悪性リンパ腫、乳癌、卵巣癌、胃癌、肝癌、尿路上皮癌（膀胱癌、腎盂・尿管腫瘍）の自覚的並びに他覚的症状の緩解／乳癌（術前・術後化学療法）に対する他の抗悪性腫瘍剤との併用療法」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：エピルビシン塩酸塩注射用10mg「NK」 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00054846、2024年7月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00054846)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-epirubicin-1 -->

## この予測が妥当である理由

米国 FDA が承認した Epirubicin の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「エピルビシンはアントラサイクリン系の細胞傷害性薬剤である。アントラサイクリン系薬剤が真核細胞内の多くの生化学的及び生物学的機能を阻害し得ることは知られているが、エピルビシンの細胞傷害作用及び/又は抗増殖作用の正確な機序は完全には解明されていない。」英語原文："Epirubicin is an anthracycline cytotoxic agent. Although it is known that anthracyclines can interfere with a number of biochemical and biological functions within eukaryotic cells, the precise mechanisms of epirubicin's cytotoxic and/or antiproliferative properties have not been completely elucidated."（[DailyMed: Ellence (epirubicin hydrochloride) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0a03c798-a652-4895-b29c-3b521a89ba42)、版 2026-07-24、参照日 2026-11-19）。エピルビシンはアントラサイクリン系の抗悪性腫瘍薬で、トポイソメラーゼIIの阻害と DNA への結合（インターカレーション）によって細胞増殖を抑えます。

リンパ腫の治療では、アントラサイクリンを含む多剤併用療法（CHOP 様レジメンなど）が広く使われています。原発性肺リンパ腫もリンパ系腫瘍であり、この機序が働く可能性は考えられます。

ただし、これは機序からの推定です。原発性肺リンパ腫でエピルビシンを直接評価した研究は見つかっていません。有効性は実証されておらず、現時点では研究課題の段階です。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

次の文献は、いずれもエピルビシンを原発性肺リンパ腫で検証したものではありません。関連領域の参考情報です。

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [7686469](https://pubmed.ncbi.nlm.nih.gov/7686469/) | 1993 | Review | Drugs | エピルビシンの薬力学・薬物動態・がん化学療法での使用に関する総説。ドキソルビシンと同等の奏効率が示されている |
| [40728626](https://pubmed.ncbi.nlm.nih.gov/40728626/) | 2025 | Cohort | Annals of hematology | びまん性大細胞型 B 細胞リンパ腫 117 例で Pola-R-CHP の有効性・安全性を後ろ向きに検討（エピルビシンは対象外） |
| [39192408](https://pubmed.ncbi.nlm.nih.gov/39192408/) | 2024 | Cohort | Zhongguo shi yan xue ye xue za zhi | リツキシマブ時代の原発性節外性びまん性大細胞型 B 細胞リンパ腫の単施設後ろ向き解析 |
| [1866500](https://pubmed.ncbi.nlm.nih.gov/1866500/) | 1991 | Case series | Revista de investigacion clinica | 肺に病変を認めた非ホジキンリンパ腫の 1 例報告 |
| [36237246](https://pubmed.ncbi.nlm.nih.gov/36237246/) | 2022 | Case series | Translational cancer research | 胸膜原発 MALT リンパ腫の誤診例の報告と文献レビュー |
| [10526668](https://pubmed.ncbi.nlm.nih.gov/10526668/) | 1999 | Cohort | The cancer journal from Scientific American | 進行期ホジキン病に対する VEBEP 療法＋放射線療法の長期成績 |

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620007224 | エピルビシン塩酸塩注射用１０ｍｇ「ＮＫ」 | 有効 |
| 621966601 | エピルビシン塩酸塩注射液５０ｍｇ／２５ｍＬ「サワイ」 | 薬価削除（2026-03-31） |
| 620008174 | エピルビシン塩酸塩注射用１０ｍｇ「サワイ」 | 薬価削除（2026-03-31） |
| 620009523 | エピルビシン塩酸塩注射液１０ｍｇ／５ｍＬ「ＮＫ」 | 有効 |
| 620008175 | エピルビシン塩酸塩注射用５０ｍｇ「サワイ」 | 薬価削除（2026-03-31） |

上表はデータ上の 8 件のうち 5 件です。

<!-- licenses:end -->

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 従来型細胞毒性薬（アントラサイクリン系、トポイソメラーゼII阻害薬） |
| 骨髄抑制リスク | 高（好中球減少などが主な用量制限毒性。詳細は添付文書を参照） |
| 催吐性分類 | 中等度 |
| モニタリング項目 | CBC（分画含む）、肝腎機能、心機能（心エコー等）。累積投与量の管理 |
| 取り扱い防護 | 細胞毒性薬の取り扱い規程に従った防護が必要 |

## 安全性に関する考慮事項

- **薬物相互作用**：相互作用データベースで 100 件の該当が確認されています。主なものは次のとおりです。
  - **Major**：シメチジン、ドラセトロン
  - **Moderate**：クラリスロマイシン、レボフロキサシン、ブプロピオン、ナルトレキソン、パロノセトロン、ミノサイクリン、ピオグリタゾンなど
  - **Minor**：メトロニダゾール

  併用薬の確認が必要です。

## 結論と次のステップ

**決定：Hold**

**理由：**
原発性肺リンパ腫でエピルビシンを直接検証した臨床試験・文献がなく、根拠は機序からの推定とモデル予測（スコア 0.9971）だけです。エビデンスレベルは L5 で、現時点では研究課題として扱います。

**進める場合に必要なもの：**
- 原発性肺リンパ腫でのエピルビシン使用に関する症例集積や後ろ向き研究の探索
- 既存のリンパ腫レジメン（アントラサイクリン併用療法）との位置づけの比較
- 詳細な作用機序データ（MOA）の補充
- 添付文書の警告・禁忌の確認と、心毒性・骨髄抑制を含む安全性モニタリング計画

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Ellence (epirubicin hydrochloride) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0a03c798-a652-4895-b29c-3b521a89ba42) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→急性白血病、悪性リンパ腫、乳癌、卵巣癌、胃癌、肝癌、尿路上皮癌（膀胱癌、腎盂・尿管腫瘍）の… | 訂正 | [添付文書（効能又は効果）：エピルビシン塩酸塩注射用10mg「NK」 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00054846、2024年7月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00054846)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**販売名（規格別）**：エピルビシン塩酸塩注射液10mg/5mL、エピルビシン塩酸塩注射液50mg/25mL、エピルビシン塩酸塩注射用10mg、エピルビシン塩酸塩注射用50mg
<!-- brand-names:end -->

