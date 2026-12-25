---
layout: default
title: Rasagiline
parent: モデル予測のみ
nav_order: 264
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-01
description: "Rasagiline：予測新適応症はPLA2G6 関連神経変性症 (PLA2G6-associated neurodegeneration)（エビデンスレベル L5）。既存適応症：パーキンソン病"
monitor_inn: "Rasagiline"
predicted_indications: ["PLA2G6-associated neurodegeneration", "Rasmussen subacute encephalitis", "myelitis", "paralysis agitans, juvenile, of Hunt", "transaldolase deficiency", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis"]
---

# Rasagiline
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **6** 件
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

## ラサギリン：パーキンソン病から PLA2G6 関連神経変性症へ
{: .text-alpha }

## 一言要約

ラサギリンは不可逆的 MAO-B 阻害薬で、元々パーキンソン病の治療に使用されていました。
TxGNN モデルは **PLA2G6 関連神経変性症 (PLA2G6-associated neurodegeneration)** に有効である可能性を予測しています。
ただし、現時点で関連する臨床試験と文献はなく、**モデル予測のみ**の段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | パーキンソン病 |
| 予測新規適応症 | PLA2G6 関連神経変性症 (PLA2G6-associated neurodegeneration) |
| TxGNN 予測スコア | 0.9971 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 2 件／全 2 件） |
| 承認番号数 | 2 件（有効 2 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-rasagiline-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／パーキンソン病（日本の承認適応症のテキストは、今回のデータにはありません）」でした。訂正：添付文書（アジレクト錠1mg）の効能又は効果は「パーキンソン病」です。元の記載「パーキンソン病（日本の承認適応症のテキストは、今回のデータにはありません）」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：アジレクト錠1mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00067434、2025年1月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00067434)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-rasagiline-1 -->

## この予測が妥当である理由

米国 FDA が承認した Rasagiline の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「AZILECTは、特発性パーキンソン病の治療に適応を有する選択的かつ不可逆的なMAO-B阻害薬である。推奨用量のAZILECT投与中に、漸増用量のチラミンと併用した際の血圧に対するAZILECTの影響を検討するために計画された臨床試験の結果から、健康被験者が推奨用量のAZILECTを投与されている間に大量のチラミンを摂取した場合、機能的選択性が不完全となる可能性が示されている。[…] 脳、肝臓及び腸管組織を用いたex vivo動物試験において、ラサギリンは強力かつ不可逆的なモノアミン酸化酵素B型(MAO-B)選択的阻害薬であることが示された。」英語原文："AZILECT is a selective, irreversible MAO-B inhibitor indicated for the treatment of idiopathic Parkinson’s disease. The results of a clinical trial designed to examine the effects of AZILECT on blood pressure when it is administered with increasing doses of tyramine indicates the functional selectivity can be incomplete when healthy subjects ingest large amounts of tyramine while receiving recommended doses of AZILECT. […] In ex vivo animal studies in brain, liver, and intestinal tissues, rasagiline was shown to be a potent, irreversible monoamine oxidase type B (MAO-B) selective inhibitor."（[DailyMed: Azilect (rasagiline mesylate) prescribing information, Teva Neuroscience, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a40d0e73-3f9f-4b01-979d-402c9cdaeb60)、版 2020-06-30、参照日 2026-11-19）。既知の情報によると、ラサギリンは MAO-B 阻害薬として、脳内ドパミンの分解を抑えてドパミン利用率を高め、パーキンソン病に使用されてきました。神経保護作用も提唱されています。

PLA2G6 関連神経変性症にはパーキンソニズム（PARK14）を呈する病型があります。そのため、パーキンソン病との症候の重なりが、予測の背景にあると考えられます。

ただし、この関連づけは TxGNN の予測のみに基づいています。臨床試験も文献もなく、機序的な妥当性は仮説の段階です。

### 参考：その他の上位予測

| 順位 | 予測疾患 | スコア | 機序的な見方 |
|------|---------|--------|-------------|
| 2 | Rasmussen 亜急性脳炎 | 0.9956 | 免疫介在性の脳炎で、MAO-B 阻害との明確な関連はなく、推測の域を出ません |
| 3 | 脊髄炎 | 0.9932 | 神経保護作用が理論上関連し得ますが、裏付けはありません |
| 4 | Hunt 型若年性振戦麻痺 | 0.9925 | 若年性パーキンソニズムの旧称で、既存適応症との重なりが高スコアの理由とみられます |
| 5 | トランスアルドラーゼ欠損症 | 0.9919 | ペントースリン酸経路の代謝異常で、関連性は見当たりません |
| 6 | 小脳低形成・関節拘縮を伴う脳裂周囲多小脳回症 | 0.9901 | 先天性の脳形成異常で、機序的な関連は考えにくいです |

いずれもエビデンスレベルは L5、推奨は Hold です。

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622624401 | アジレクト錠１ｍｇ | 有効 |
| 622624501 | アジレクト錠０．５ｍｇ | 有効 |

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-rasagiline-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Rasagiline のデータには医薬品コードが 2 件あり、うち有効が 2 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠１ｍｇ | 1 |
| 規格・剤形 | 錠０．５ｍｇ | 1 |
| 単剤／配合剤 | 単剤 | 2 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 2 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-rasagiline-1 -->

## 安全性に関する考慮事項

- **禁忌に関連する疾患（添付文書の記載ではありません）**：高血圧、多系統萎縮症、起立性低血圧、体位性頻脈症候群、薬剤性ジスキネジア、てんかん、双極性障害、肝疾患、胆嚢疾患、黒色腫、褐色細胞腫、副腎癌、十二指腸癌、小腸癌、心臓癌、交感神経性パラガングリオーマなど
- **薬物相互作用**（照会は完了、全 100 件。以下は一部）：
  - **Major**：ブプロピオン、モルヒネ
  - **Moderate**：エピネフリン、シメチジン、フェンテルミン、グリメピリド、クロルプロパミド、各種インスリン製剤など

上記は知識グラフと相互作用データベースに基づく情報です。警告・禁忌の詳細は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測スコアは高いものの、臨床試験も文献もなく、エビデンスは L5（モデル予測のみ）です。

<!-- review:begin jp-lic-20261106-rasagiline-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「予測スコアは高いものの、臨床試験も文献もなく、エビデンスは L5（モデル予測のみ）です。日本の承認も取消済みで、作用機序データと添付文書の安全性情報も不足しています。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-rasagiline-1 -->

**進める場合に必要なもの：**
- 添付文書（PMDA）の警告・禁忌情報の取得と解析
- DrugBank からの作用機序（MOA）データの補充
- PLA2G6 関連神経変性症に対する前臨床・機序研究や症例報告の調査
- 上記が揃った後の再評価

<!-- review:begin jp-lic-20261106-rasagiline-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「日本での承認取消の経緯の確認と、投与経路の適合性評価／上記が揃った後の再評価」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-rasagiline-2 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本の承認も取消済みで、作用機序データと添付文書の安全性情報も不足しています」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「日本での承認取消の経緯の確認と、投与経路の適合性評価」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Azilect (rasagiline mesylate) prescribing information, Teva Neuroscience, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a40d0e73-3f9f-4b01-979d-402c9cdaeb60) |
| 2026-12-01 | クイック概要「既存適応症」：パーキンソン病（日本の承認適応症のテキストは、今回のデータに→パーキンソン病… | 訂正 | [添付文書（効能又は効果）：アジレクト錠1mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00067434、2025年1月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00067434)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：パーキンソン病（日本の承認適応症のテキストは、今回のデータに→パーキンソン病 | 訂正 | [添付文書（効能又は効果）：アジレクト錠1mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00067434、2025年1月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00067434)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 2 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：アジレクト

**販売名（規格別）**：アジレクト錠0.5mg、アジレクト錠1mg
<!-- brand-names:end -->

