---
layout: default
title: Safinamide
parent: モデル予測のみ
nav_order: 274
evidence_level: L5
indication_count: 3
monitor_inn: "Safinamide"
predicted_indications: ["Rasmussen subacute encephalitis", "myelitis", "PLA2G6-associated neurodegeneration"]
last_modified_at: 2026-11-24
description: "Safinamide：予測新適応症はラスムッセン亜急性脳炎 (Rasmussen subacute encephalitis)（エビデンスレベル L5）。既存適応症：パーキンソン病（承認適応症の記載データはなし）"
---

# Safinamide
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

## サフィナミド：パーキンソン病からラスムッセン亜急性脳炎へ
{: .text-alpha }

## 一言要約

サフィナミドは MAO-B 阻害作用をもつ薬で、元々パーキンソン病およびその関連症候群の治療に使用されていました。
TxGNN モデルは**ラスムッセン亜急性脳炎 (Rasmussen subacute encephalitis)** に有効である可能性を予測していますが、
現時点で支持する**臨床試験は 0 件、文献も 0 編**で、モデル予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | パーキンソン病（承認適応症の記載データはなし） |
| 予測新規適応症 | ラスムッセン亜急性脳炎 (Rasmussen subacute encephalitis) |
| TxGNN 予測スコア | 0.9963 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 1 件／全 1 件） |
| 承認番号数 | 1 件（有効 1 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Safinamide の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「XADAGOがPDにおいて治療効果を発揮する正確な機序は不明である。XADAGOはモノアミン酸化酵素B（MAO-B）の阻害剤である。MAO-B活性の阻害は、ドパミンの異化を遮断することにより、脳内のドパミン濃度の上昇及びそれに続くドパミン作動性活性の増加をもたらすと考えられている。」英語原文："The precise mechanism by which XADAGO exerts its therapeutic effects in PD is unknown. XADAGO is an inhibitor of monoamine oxidase B (MAO-B). Inhibition of MAO-B activity, by blocking the catabolism of dopamine, is thought to result in an increase in dopamine levels and a subsequent increase in dopaminergic activity in the brain."（[DailyMed: Xadago (safinamide mesylate) prescribing information, MDD US Operations LLC, a subsidiary of Supernus Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c4d65f28-983f-42b4-bb23-023ae0fe81b2)、版 2026-10-05、参照日 2026-11-19）。ただし、サフィナミドは可逆的 MAO-B 阻害薬であり、電位依存性ナトリウムチャネルの遮断とグルタミン酸放出の調節作用も知られています。これらの作用は、神経の過興奮や興奮毒性を抑える可能性が理論上あります。

ラスムッセン脳炎は、てんかん発作と進行性の神経障害を特徴とする疾患です。パーキンソン病は神経変性疾患であり、病態は異なりますが、神経の過興奮の抑制という点で理論的な接点はあります。

ただし、ラスムッセン脳炎の主な病態は T 細胞が関与する自己免疫性の炎症です。この機序に対するサフィナミドの有効性を示す臨床データも前臨床データもなく、この関連は TxGNN の予測に基づく仮説にとどまります。

### 他の予測候補（参考）

| 順位 | 予測適応症 | TxGNN スコア | エビデンスレベル | 備考 |
|------|-----------|-------------|----------------|------|
| 2 | 脊髄炎 (myelitis) | 0.9946 | L5 | ナトリウムチャネル遮断などによる神経保護の理論的可能性のみ。支持データなし |
| 3 | PLA2G6 関連神経変性症 | 0.9922 | L5 | パーキンソン症状への対症的な効果は理論上あり得るが、疾患修飾効果の根拠はなし |

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622696101 | エクフィナ錠５０ｍｇ | 有効 |

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-safinamide-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Safinamide のデータには医薬品コードが 1 件あり、うち有効が 1 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠５０ｍｇ | 1 |
| 単剤／配合剤 | 単剤 | 1 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 1 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-safinamide-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：相互作用データベースで 100 件が登録されています。主なものは以下のとおりです。
  - **重大 (Major)**：ブプロピオン
  - **中等度 (Moderate)**：
    - 血糖降下薬（インスリン製剤、グリメピリド、ナテグリニド、レパグリニド、エンパグリフロジンなど）
    - 交感神経刺激薬・食欲抑制薬（フェンテルミン、ジエチルプロピオン、イソメテプテン）
    - その他（メトクロプラミド、ロスバスタチン）

詳細な警告・禁忌については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 予測スコアは高いものの、臨床試験も文献もなく、エビデンスはモデル予測のみ (L5) です。
- 作用機序と、ラスムッセン脳炎の自己免疫性炎症という主病態との間にも明確なつながりがありません。
- 添付文書の警告・禁忌情報が未取得で、安全性評価を進められない状態です。

<!-- review:begin jp-lic-20261106-safinamide-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「添付文書の警告・禁忌情報が未取得で、安全性評価を進められない状態です。／日本では承認が整理されており、現在は市販されていません。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-safinamide-1 -->

**進める場合に必要なもの：**
- 添付文書（PMDA）から警告・禁忌を取得し、安全性評価を行う
- DrugBank から詳細な作用機序 (MOA) データを取得する
- ラスムッセン脳炎に対する前臨床研究（てんかんモデル、神経炎症モデルなど）や症例報告の調査
- 疾患の主病態（自己免疫性炎症）との機序的整合性の再評価
- 上位 3 候補（ラスムッセン脳炎、脊髄炎、PLA2G6 関連神経変性症）の優先順位づけ。実現性の面では、パーキンソン症状を伴う PLA2G6 関連神経変性症を先に検討する余地があります。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本では承認が整理されており、現在は市販されていません」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Xadago (safinamide mesylate) prescribing information, MDD US Operations LLC, a subsidiary of Supernus Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c4d65f28-983f-42b4-bb23-023ae0fe81b2) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 1 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：エクフィナ

**販売名（規格別）**：エクフィナ錠50mg
<!-- brand-names:end -->

