---
layout: default
title: Istradefylline
parent: モデル予測のみ
nav_order: 167
evidence_level: L5
indication_count: 1
monitor_inn: "Istradefylline"
predicted_indications: ["Rasmussen subacute encephalitis"]
last_modified_at: 2026-12-08
description: "Istradefylline：予測新適応症はラスムッセン亜急性脳炎 (Rasmussen subacute encephalitis)（エビデンスレベル L5）。既存適応症：パーキンソン病（および関連するパーキンソニズム症候群）"
---

# Istradefylline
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

## イストラデフィリン：パーキンソン病から ラスムッセン亜急性脳炎 へ
{: .text-alpha }

## 一言要約

イストラデフィリンは選択的アデノシン A2A 受容体拮抗薬で、元々パーキンソン病およびその関連症候群の治療に用いられていました。
TxGNN モデルは **ラスムッセン亜急性脳炎 (Rasmussen subacute encephalitis)** に有効である可能性を予測していますが、現時点で裏付けとなる臨床試験・文献は **0 件**で、モデル予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | パーキンソン病（および関連するパーキンソニズム症候群） |
| 予測新規適応症 | ラスムッセン亜急性脳炎 (Rasmussen subacute encephalitis) |
| TxGNN 予測スコア | 0.9902 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 6 件／全 6 件） |
| 承認番号数 | 6 件（有効 6 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

現在、詳細な作用機序データは取得できていません。ただし、イストラデフィリンは選択的アデノシン A2A 受容体拮抗薬として知られています。A2A シグナルは神経炎症やグルタミン酸性の神経興奮性を調節するため、理論的には、ラスムッセン脳炎で見られる T 細胞介在性の炎症過程やてんかん原性過程と関連する可能性があります。

ただし、この関連性は推測の域を出ません。パーキンソン病とラスムッセン脳炎は病態が大きく異なり、既存適応症との機序的な近さも現時点では評価できていません。この適応症を支持する臨床的・文献的な根拠はなく、TxGNN のスコア (0.9902) が唯一の根拠です。

<!-- review:begin jp-lt-20261225-istradefylline-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Istradefylline を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT00955526](https://clinicaltrials.gov/study/NCT00955526) | Study of KW-6002 (Istradefylline) for the Treatment of Parkinson's Disease in Patients Taking Levodopa | Phase 3 | Completed | 373 | Tokyo | 2009-07 – 2011-02 |
| [NCT00957203](https://clinicaltrials.gov/study/NCT00957203) | Long-Term Safety Study of KW-6002 (Istradefylline) in Parkinson's Disease Patients | Phase 3 | Completed | 308 | Tokyo | 2009-10 – 2012-03 |
| [NCT00455507](https://clinicaltrials.gov/study/NCT00455507) | A Phase 2b Study of Istradefylline (KW-6002) for the Treatment of Parkinson's Disease in Patients Taking Levodopa | Phase 2 | Completed | 363 | Tokyo | 2007-03 – 2008-08 |
| [NCT00199355](https://clinicaltrials.gov/study/NCT00199355) | A Study of Istradefylline (KW-6002) for the Treatment of Parkinson's Disease in Patients Taking Levodopa | Phase 2 | Completed | 75 | Tokyo | 2005-04 – 2006-03 |
| [NCT00250393](https://clinicaltrials.gov/study/NCT00250393) | A Study of Istradefylline (KW-6002) for the Treatment of Parkinson's Disease | Phase 2 | Completed | 64 | Tokyo | 2005-11 – 2006-10 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 5 件のうち 5 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-istradefylline-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622245801 | ノウリアスト錠２０ｍｇ | 有効 |

上表はデータ上の 6 件のうち 1 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-istradefylline-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Istradefylline のデータには医薬品コードが 6 件あり、うち有効が 6 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠２０ｍｇ | 1 |
| 規格・剤形 | 錠２０ｍｇ「オーハラ」 | 1 |
| 規格・剤形 | 錠２０ｍｇ「ケミファ」 | 1 |
| 規格・剤形 | 錠２０ｍｇ「トーワ」 | 1 |
| 規格・剤形 | 錠２０ｍｇ「サワイ」 | 1 |
| 規格・剤形 | 錠２０ｍｇ「アメル」 | 1 |
| 単剤／配合剤 | 単剤 | 6 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 6 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-istradefylline-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：76 件の相互作用が検出されています。主なものは次のとおりです。
  - **Major（重大）**：クラリスロマイシン、コビシスタット、ルマカフトル
  - **Moderate（中等度）**：ロペラミド、アプレピタント、デキサメタゾン、シメチジン、ミコナゾール、ナルデメジン、リファキシミン、アピキサバン、ベトリキサバン、ルスツロンボパグ、チカグレロル、アルテスネート、フェキソフェナジン
  - 上記のほか Minor（軽微）な相互作用もあります。

  Major に該当する薬剤には CYP3A4 を阻害または誘導するものが多く含まれるため、併用時は特に注意が必要です。

警告・禁忌については、添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測を支える臨床試験も文献もなく、エビデンスはモデル予測のみ (L5) です。

<!-- review:begin jp-lic-20261106-istradefylline-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「予測を支える臨床試験も文献もなく、エビデンスはモデル予測のみ (L5) です。作用機序データと添付文書の警告・禁忌も未確認で、日本の承認も取消済みのため、現段階で先に進める根拠はありません。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-istradefylline-1 -->

**進める場合に必要なもの：**
- 添付文書（PMDA）の警告・禁忌の取得と解析（安全性スクリーニングに必須）
- 作用機序 (MOA) データの補完（DrugBank など）
- A2A 拮抗とラスムッセン脳炎の病態（神経炎症・てんかん）を結ぶ前臨床・機序研究の調査
- 関連する臨床試験・文献の再検索

<!-- review:begin jp-lic-20261106-istradefylline-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「関連する臨床試験・文献の再検索／日本での承認取消の経緯の確認と、剤形・投与経路の適合性評価」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-istradefylline-2 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「作用機序データと添付文書の警告・禁忌も未確認で、日本の承認も取消済みのため、現段階で先に進める根拠はありません」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「日本での承認取消の経緯の確認と、剤形・投与経路の適合性評価」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-12 | 表：622245801 は「取消済み」ではなく有効 | プログラム生成の承認情報表に置き換え（元の対応：訂正） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 6 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 5 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ノウリアスト

**販売名（規格別）**：ノウリアスト錠20mg
<!-- brand-names:end -->

