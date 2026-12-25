---
layout: default
title: Imipenem
parent: モデル予測のみ
nav_order: 185
evidence_level: L5
indication_count: 9
monitor_inn: "Imipenem"
predicted_indications: ["diffuse scleroderma", "paratyphoid fever", "salmonellosis", "sinusitis", "chronic rhinosinusitis", "typhoid fever", "chronic ethmoidal sinusitis", "paranasal sinus neoplasm (disease)", "eosinophilia-myalgia syndrome"]
last_modified_at: 2026-12-01
description: "Imipenem：予測新適応症はびまん性強皮症 (diffuse scleroderma)（エビデンスレベル L5）。薬価基準の品目：2 件（現在収載 2 件）"
---

# Imipenem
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

## Imipenem: びまん性強皮症 (diffuse scleroderma)
{: .text-alpha }

## 一言要約

イミペネムはカルバペネム系の注射用抗菌薬で、日本では「チエナム」として市販されています。
TxGNN モデルは**びまん性強皮症 (diffuse scleroderma)** に有効である可能性を予測していますが、この疾患を直接検討した臨床試験・文献は**ありません**。
現時点ではモデル予測のみで、エビデンスレベルは L5 です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 感性菌による敗血症、感染性心内膜炎、外傷・熱傷及び手術創等の二次感染、骨髄炎、関節炎、急性気管支炎、肺炎、肺膿瘍、膿胸、慢性呼吸器病変の二次感染、膀胱炎、腎盂腎炎、前立腺炎、腹膜炎、胆嚢炎、胆管炎、肝膿瘍、子宮内感染、子宮付属器炎、角膜炎、眼内炎など |
| 予測新規適応症 | びまん性強皮症 (diffuse scleroderma) |
| TxGNN 予測スコア | 0.9999 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 2 件／全 2 件） |
| 承認番号数 | 2 件（有効 2 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-imipenem-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（チエクール点滴用0.5g）の効能又は効果は「感性菌による敗血症、感染性心内膜炎、外傷・熱傷及び手術創等の二次感染、骨髄炎、関節炎、急性気管支炎、肺炎、肺膿瘍、膿胸、慢性呼吸器病変の二次感染、膀胱炎、腎盂腎炎、前立腺炎、腹膜炎、胆嚢炎、胆管炎、肝膿瘍、子宮内感染、子宮付属器炎、角膜炎、眼内炎など」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：チエクール点滴用0.5g（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00070258、2023年12月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00070258)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-imipenem-1 -->

## この予測が妥当である理由

ChEMBL（EMBL-EBI）に登録されている Imipenem の作用機序（非公式訳）：「細菌のペニシリン結合タンパク質阻害薬」。英語原文："Bacterial penicillin-binding protein inhibitor"（[ChEMBL CHEMBL43708 (imipenem): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL43708)、CC BY-SA 3.0、参照日 2026-11-19）。既知の情報によると、イミペネムはペニシリン結合タンパク質に結合して細菌の細胞壁合成を阻害するカルバペネム系抗菌薬です。

びまん性強皮症は、線維化と免疫異常を特徴とする自己免疫性の疾患です。イミペネムには、抗線維化作用や免疫調節作用など、強皮症に関連する既知の作用がありません。そのため、機序面から今回の予測を裏付ける根拠は見つかっていません。

TxGNN のスコアは高い値を示していますが、裏付けとなる研究や生物学的な説明がなく、現時点では根拠の乏しい予測と位置づけるのが妥当です。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

<!-- review:begin jp-lt-20261225-imipenem-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Imipenem を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT05887908](https://clinicaltrials.gov/study/NCT05887908) | Efficacy and Safety of Cefepime/Nacubactam or Aztreonam/Nacubactam Compared to Imipenem/Cilastatin in Subjects With Complicated Urinary Tract Infectio… | Phase 3 | Completed | 614 | Meiji Research Site | 2023-05-23 – 2024-11-26 |
| [NCT03293485](https://clinicaltrials.gov/study/NCT03293485) | Efficacy and Safety of Imipenem+Cilastatin/Relebactam (MK-7655A) in Japanese Participants With Complicated Intra-abdominal Infection or Complicated Ur… | Phase 3 | Completed | 83 | Nagoya Ekisaikai Hospital ( Site 1724) • Toyota Memorial Hospital ( Site 1708) • Medical Corporation Chiyukai Fukuoka Shin Mizumaki Hospital ( Site 1710) ほか 26 施設 | 2017-10-04 – 2018-09-14 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 2 件のうち 2 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-imipenem-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620007365 | チエナム点滴静注用０．５ｇ ５００ｍｇ | 有効 |

上表はデータ上の 2 件のうち 1 件です。

<!-- licenses:end -->

<!-- review:begin jp-lic-20261201s-imipenem-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「市販状況：有効な承認が 2 件あり、市販中です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-imipenem-1 -->

<!-- review:begin jp-lf-20261225-imipenem-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Imipenem のデータには医薬品コードが 2 件あり、うち有効が 2 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 注用０．５ｇ ５００ｍｇ | 1 |
| 単剤／配合剤 | 単剤 | 2 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 2 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-imipenem-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**（15 件が登録されています。主なもの）：
  - 重大（Major）：ブプロピオン、イオヘキソール、イオパミドール
  - 中等度（Moderate）：ワルファリン、ジクマロール、テオフィリン系薬剤（アミノフィリン、ジフィリン、オキストリフィリン、テオフィリン）、シクロスポリン、ミコフェノール酸、エチニルエストラジオール、ペメトレキセド、リンデン、ポリエチレングリコール（電解質配合）

警告・禁忌など、その他の安全性情報については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- びまん性強皮症を直接検討した臨床試験・文献がなく、機序的にも関連性が確認できないため、モデル予測のみの段階です。
- 現時点で開発や臨床応用を進める根拠はありません。

**進める場合に必要なもの：**
- 強皮症の線維化・免疫病態とイミペネムを結びつける機序的根拠（前臨床研究など）
- 詳細な作用機序（MOA）データの取得
- 添付文書（PMDA）の警告・禁忌情報の確認
- 強皮症患者での安全性評価（腎機能への配慮や、免疫抑制薬との併用時の相互作用を含む）

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を ChEMBL データベースの抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え（2026-11-20 改訂、旧版は記録に保存） | [ChEMBL CHEMBL43708 (imipenem): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL43708) |
| 2026-12-01 | 「市販状況：有効な承認が 2 件あり、市販中です。」→（削除） | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→感性菌による敗血症、感染性心内膜炎、外傷・熱傷及び手術創等の二次感染、骨髄炎、関節炎、急性… | 訂正 | [添付文書（効能又は効果）：チエクール点滴用0.5g（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00070258、2023年12月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00070258)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 2 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 2 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：チエナム

**販売名（規格別）**：チエナム点滴静注用0.5g 500mg
<!-- brand-names:end -->

