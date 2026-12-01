---
layout: default
title: Ceritinib
parent: モデル予測のみ
nav_order: 66
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Ceritinib：予測新適応症は歯肉線維腫症 (Fibromatosis, gingival)（エビデンスレベル L5）。既存適応症：非小細胞肺癌（肺癌）"
monitor_inn: "Ceritinib"
predicted_indications: ["fibromatosis, gingival", "fibroma of lung", "hamartoma of lung", "lung benign neoplasm", "pulmonary sulcus neoplasm", "lung germ cell tumor", "inclusion body myopathy with early-onset Paget disease with or without frontotemporal dementia", "Leukomelanoderma-infantilism-intellectual disability-hypodontia-hypotrichosis syndrome", "junctional epidermolysis bullosa"]
---

# Ceritinib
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

## セリチニブ：非小細胞肺癌から歯肉線維腫症へ
{: .text-alpha }

## 一言要約

セリチニブは ALK 阻害薬で、元々非小細胞肺癌（肺癌）の治療に使用されていました。
TxGNN モデルは**歯肉線維腫症 (Fibromatosis, gingival)** に有効である可能性を予測していますが、関連する臨床試験や文献は **0 件**で、予測のみの段階です。
なお、他の予測候補（良性肺腫瘍など）には ALK 関連の間接的な文献がありますが、いずれも直接の裏付けにはなっていません。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 非小細胞肺癌（肺癌） |
| 予測新規適応症 | 歯肉線維腫症 (Fibromatosis, gingival) |
| TxGNN 予測スコア | 0.9986 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 1 件／全 1 件） |
| 承認番号数 | 1 件（有効 1 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Ceritinib の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「セリチニブはキナーゼ阻害薬である。臨床的に意義のある濃度において生化学的アッセイまたは細胞アッセイで同定されたセリチニブの阻害標的には、ALK、インスリン様成長因子1受容体（IGF-1R）、インスリン受容体（InsR）およびROS1が含まれる。」英語原文："Ceritinib is a kinase inhibitor. Targets of ceritinib inhibition identified in either biochemical or cellular assays at clinically relevant concentrations include ALK, insulin-like growth factor 1 receptor (IGF-1R), insulin receptor (InsR), and ROS1."（[DailyMed: Zykadia (ceritinib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fff5d805-4ffd-4e8e-8e63-6f129697563e)、版 2026-10-28、参照日 2026-11-19）。既知の情報によると、セリチニブは ALK・IGF-1R・ROS1 を阻害するチロシンキナーゼ阻害薬で、ALK 陽性非小細胞肺癌での有効性が確立されています。

一方、ALK シグナルと歯肉線維腫症との間に確立された関連は見当たりません。この予測は TxGNN モデルのスコアのみに基づいており、機序的な裏付けは現時点で確認できません。

### 参考：その他の予測候補

| 順位 | 予測疾患 | スコア | エビデンスレベル | 備考 |
|------|---------|--------|----------------|------|
| 2 | 肺線維腫 | 0.9982 | L5 | 機序的関連なし |
| 3 | 肺過誤腫 | 0.9981 | L5 | ALK 阻害の関与は報告なし |
| 4 | 肺門部癌 | 0.9980 | L5 | ALK 陽性肺癌として生物学的にはあり得るが、直接のエビデンスなし |
| 5 | 良性肺腫瘍 | 0.9980 | L4 | ALK 陽性肺癌の文献はあるが、良性腫瘍には当てはまらない |
| 7 | 肺胚細胞腫瘍 | 0.9980 | L4 | 神経芽腫や膠芽腫など他の ALK 駆動腫瘍で症例・前臨床の報告あり。胚細胞腫瘍自体の裏付けはなし |

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、歯肉線維腫症に関する文献はありません。

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622697301 | ジカディア錠１５０ｍｇ | 有効 |

<!-- licenses:end -->

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 分子標的薬（ALK チロシンキナーゼ阻害薬） |
| 骨髄抑制リスク | 添付文書の警告および注意事項を参照してください |
| 催吐性分類 | 添付文書の警告および注意事項を参照してください |
| モニタリング項目 | 添付文書の警告および注意事項を参照してください（文献上は QT 延長や過敏反応の報告あり） |
| 取り扱い防護 | 添付文書の警告および注意事項を参照してください |

## 安全性に関する考慮事項

- **薬物相互作用**：100 件の相互作用が登録されています。主なものは以下のとおりです。
  - **Major**：トリアムシノロン、ブデソニド
  - **Moderate**：ファモチジン、ラニチジン、ラベプラゾール、オメプラゾール（胃酸分泌抑制薬）、デキサメタゾン、ヒドロコルチゾン、ベタメタゾン（ステロイド）、メトホルミン、ピオグリタゾン、アカルボース、アログリプチン、カナグリフロジン（血糖降下薬）、アプレピタント、ロペラミド、ビサコジル など
  - 併用薬の確認が特に重要です。

## 結論と次のステップ

**決定：Hold**

**理由：**
歯肉線維腫症に対する臨床試験も文献もなく、ALK 阻害との機序的な関連も確認できません。TxGNN の予測スコアのみで、エビデンスレベルは L5 です。

<!-- review:begin jp-lic-20261106-ceritinib-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「TxGNN の予測スコアのみで、エビデンスレベルは L5 です。さらに、日本での販売承認は取消済みです。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-ceritinib-1 -->

**進める場合に必要なもの：**
- 添付文書の警告・禁忌情報の取得と解析（PMDA）
- 詳細な作用機序データ（MOA）の補完
- 歯肉線維腫症と ALK/IGF-1R/ROS1 シグナルの関連を検討する前臨床・機序研究
- 予測候補のうち、ALK 陽性肺癌に近い疾患（肺門部癌、肺溝腫瘍など）を ALK 変異の有無で絞り込む再評価

<!-- review:begin jp-lic-20261106-ceritinib-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「日本での承認取消の経緯の確認と、投与経路の適合性評価／予測候補のうち、ALK 陽性肺癌に近い疾患（肺門部癌、肺溝腫瘍など）を ALK 変異の有無で絞り込む再評価」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-ceritinib-2 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「さらに、日本での販売承認は取消済みです」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「日本での承認取消の経緯の確認と、投与経路の適合性評価」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Zykadia (ceritinib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fff5d805-4ffd-4e8e-8e63-6f129697563e) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ジカディア

**販売名（規格別）**：ジカディア錠150mg
<!-- brand-names:end -->

