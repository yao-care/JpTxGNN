---
layout: default
title: Loxoprofen
parent: モデル予測のみ
nav_order: 197
evidence_level: L5
indication_count: 2
monitor_inn: "Loxoprofen"
predicted_indications: ["colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachydactyly-syndactyly syndrome"]
last_modified_at: 2026-12-08
description: "Loxoprofen：予測新適応症はコロボーマ性小眼球症－根肢近位型異形成症候群 (colobomatous microphthalmia-rhizomelic dyspla…（エビデンスレベル L5）。既存適応症：関節リウマチ"
---

# Loxoprofen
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

## ロキソプロフェン：関節リウマチからコロボーマ性小眼球症-根性肢異形成症候群へ
{: .text-alpha }

## 一言要約

ロキソプロフェンは非ステロイド性抗炎症薬（NSAID）で、元々関節リウマチの治療に使用されていました。
TxGNN モデルは**コロボーマ性小眼球症－根肢近位型異形成症候群 (colobomatous microphthalmia-rhizomelic dysplasia syndrome)** に有効である可能性を予測していますが、現時点で裏付けとなる臨床試験や文献はなく、モデル予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 関節リウマチ |
| 予測新規適応症 | コロボーマ性小眼球症－根肢近位型異形成症候群 (colobomatous microphthalmia-rhizomelic dysplasia syndrome) |
| TxGNN 予測スコア | 0.9980 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 101 件以上） |
| 承認番号数 | 104 件以上 |
| 推奨決定 | Hold |

## この予測が妥当である理由

ChEMBL（EMBL-EBI）に登録されている Loxoprofen の作用機序（非公式訳）：「シクロオキシゲナーゼ阻害薬」。英語原文："Cyclooxygenase inhibitor"（[ChEMBL CHEMBL19299 (loxoprofen): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL19299)、CC BY-SA 3.0、参照日 2026-11-19）。既知の情報によると、ロキソプロフェンは活性代謝物（trans-アルコール体）を介して COX を非選択的に阻害する NSAID です。関節リウマチでは、プロスタグランジン産生を抑えることで炎症と痛みを和らげます。

一方、予測された症候群は発生過程の遺伝的異常による先天性疾患です。COX 阻害との既知の関連はなく、今回のスコアは TxGNN モデル（ディープラーニング）に由来するもので、関連する疾患間でモデルが学習した類似性を反映している可能性があり、生物学的な証拠ではありません。機序面での裏付けは現時点で確認できず、妥当性は限定的と考えます。

<!-- review:begin jp-lt-20261225-loxoprofen-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Loxoprofen を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT00994461](https://clinicaltrials.gov/study/NCT00994461) | Study Of Celecoxib In Healthy Subjects | Phase 4 | Completed | 190 | Pfizer Investigational Site | 2009-11 – 2010-04 |
| [NCT00141154](https://clinicaltrials.gov/study/NCT00141154) | Comparison Of Celecoxib 200 Mg Bid, Loxoprofen Sodium 60 Mg Tid And Placebo In Low Back Pain In Japan | Phase 3 | Completed | 1234 | Pfizer Investigational Site | 2004-10 |
| [NCT02831569](https://clinicaltrials.gov/study/NCT02831569) | Japanese IP-TN Trial | Phase 3 | Completed | 80 | Fukuwa Clinic • Tokyo-Eki Center-building Clinic • Shinjuku Res. Park Clinic, Tokyo, I.M. | 2016-07-27 – 2016-10-19 |
| [NCT00676117](https://clinicaltrials.gov/study/NCT00676117) | Drug-Drug Interaction Study of Esomeprazole (D961H) Capsule and Loxoprofen Tablet After Repeated Oral Administration in Japanese Males | Phase 1 | Completed | 30 | Research Site | 2008-04 – 2008-07 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 4 件のうち 4 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-loxoprofen-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620099701 | ロキソプロフェンＮａ錠６０ｍｇ「あすか」 | 有効 |
| 622257101 | ロキソプロフェンＮａパップ１００ｍｇ「ＪＧ」 １０ｃｍ×１４ｃｍ | 有効 |
| 622257001 | ロキソプロフェンＮａテープ１００ｍｇ「ＪＧ」 １０ｃｍ×１４ｃｍ | 有効 |
| 622237201 | ロキソプロフェンＮａテープ５０ｍｇ「トーワ」 ７ｃｍ×１０ｃｍ | 有効 |
| 620099602 | ロキソプロフェンＮａ錠６０ｍｇ「武田テバ」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

件数と状態はクイック概要と上表のとおりです。

<!-- review:begin jp-lic-20261201s-loxoprofen-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「承認 20 件のうち有効な承認があり、国内で販売されています。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-loxoprofen-1 -->

<!-- review:begin jp-lf-20261225-loxoprofen-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Loxoprofen のデータには医薬品コードが 104 件あり、うち有効が 101 件、薬価基準から削除済みが 3 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠６０ｍｇ「あすか」 | 1 |
| 規格・剤形 | パップ１００ｍｇ「ＪＧ」 １０ｃｍ×１４ｃｍ | 1 |
| 規格・剤形 | テープ１００ｍｇ「ＪＧ」 １０ｃｍ×１４ｃｍ | 1 |
| 規格・剤形 | テープ５０ｍｇ「トーワ」 ７ｃｍ×１０ｃｍ | 1 |
| 規格・剤形 | 錠６０ｍｇ「武田テバ」 | 1 |
| 規格・剤形 | テープ５０ｍｇ「久光」 ７ｃｍ×１０ｃｍ | 1 |
| 規格・剤形 | テープ１００ｍｇ「ＴＷ」 １０ｃｍ×１４ｃｍ | 1 |
| 規格・剤形 | 細粒１０％「サワイ」 | 1 |
| 規格・剤形 | ほか 88 種類 | 88 |
| 単剤／配合剤 | 単剤 | 101 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 101 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-loxoprofen-1 -->

## 結論と次のステップ

**決定：Hold**

**理由：**
予測スコアは高い（0.9980）ものの、臨床試験・文献が一件もなく、COX 阻害と対象症候群の病態との機序的な接点も見つかりません。エビデンスはモデル予測のみ（L5）のため、現段階で開発を進める根拠はありません。

**進める場合に必要なもの：**
- 詳細な薬物作用機序データ（MOA）の取得
- 添付文書に基づく警告・禁忌情報の整理（現状は未取得）
- 対象疾患の病態に関する前臨床・機序研究の確認
- 関連する臨床試験・文献の再調査
- 投与経路の適合性評価
- 参考：予測上位の他候補（変形性関節症感受性など）は、治療対象となる臨床病態として再定義できるかの検討が必要

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を ChEMBL データベースの抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え（2026-11-20 改訂、旧版は記録に保存） | [ChEMBL CHEMBL19299 (loxoprofen): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL19299) |
| 2026-12-01 | 「承認 20 件のうち有効な承認があり、国内で販売されています。」→件数と状態はクイック概要と上表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 101 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 4 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ロキソニン

**販売名（規格別）**：ロキソニンゲル1%、ロキソニンテープ100mg 10cm×14cm、ロキソニンテープ50mg 7cm×10cm、ロキソニンパップ100mg 10cm×14cm、ロキソニン細粒10%、ロキソニン錠60mg、ロキソプロフェンNaゲル1%、ロキソプロフェンNaテープ100mg 10×14cm、ロキソプロフェンNaテープ100mg 10cm×14cm、ロキソプロフェンNaテープ100mgケミファ 10cm×14cm、ロキソプロフェンNaテープ100mgタイホウ 10cm×14cm、ロキソプロフェンNaテープ50mg 7cm×10cm、ロキソプロフェンNaパップ100mg 10cm×14cm、ロキソプロフェンNaパップ100mg 10×14cm、ロキソプロフェンNaパップ100mgケミファ 10cm×14cm、ロキソプロフェンNaパップ200mg 20×14cm、ロキソプロフェンNaパップ200mg 20cm×14cm、ロキソプロフェンNa外用ポンプスプレー1%、ロキソプロフェンNa細粒10%、ロキソプロフェンNa錠60mg、ロキソプロフェンナトリウム(50mg)7cm×10cm貼付剤、ロキソプロフェンナトリウム60mg錠、ロキソプロフェンナトリウムテープ100mg 10×14、ロキソプロフェンナトリウムテープ50mg 7×10、ロキソプロフェンナトリウムテープ50mg 7×10cm、ロキソプロフェンナトリウムパップ100mg 10×14、ロキソプロフェンナトリウム錠60mg、ロキソプロフェン錠60mg
<!-- brand-names:end -->

