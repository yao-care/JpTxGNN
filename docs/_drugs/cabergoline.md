---
layout: default
title: Cabergoline
parent: モデル予測のみ
nav_order: 70
evidence_level: L5
indication_count: 4
monitor_inn: "Cabergoline"
predicted_indications: ["progeria-short stature-pigmented nevi syndrome", "pituitary cancer", "cerebral palsy, spastic quadriplegic", "glaucoma"]
last_modified_at: 2026-12-01
description: "Cabergoline：予測新適応症は早老症・低身長・色素性母斑症候群 (progeria-short stature-pigmented nevi syndrome)（エビデンスレベル L5）。薬価基準の品目：4 件（現在収載 4 件）"
---

# Cabergoline
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **4** 件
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

## カベルゴリン：ドパミンD2受容体作動薬 → 早老症・低身長・色素性母斑症候群 (progeria-short stature-pigmented nevi syndrome)
{: .text-alpha }

## 一言要約

カベルゴリンは、ドパミンD2受容体に作用する麦角系の作動薬で、日本ではカバサール錠として販売されています。
TxGNN モデルは **早老症・低身長・色素性母斑症候群 (progeria-short stature-pigmented nevi syndrome)** に有効である可能性を予測しています。
ただし、この疾患を直接調べた臨床試験と文献は **0 件**で、エビデンスはモデル予測のみです。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | パーキンソン病／乳汁漏出症／高プロラクチン血性排卵障害／高プロラクチン血性下垂体腺腫（外科的処置を必要としない場合に限る）／産褥性乳汁分泌抑制／生殖補助医療に伴う卵巣過剰刺激症候群の発症抑制（錠0.25mg） |
| 予測新規適応症 | 早老症・低身長・色素性母斑症候群 (progeria-short stature-pigmented nevi syndrome) |
| TxGNN 予測スコア | 0.9906 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 4 件／全 4 件） |
| 承認番号数 | 4 件（有効 4 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-cabergoline-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（カバサール錠0.25mg）の効能又は効果は「パーキンソン病／乳汁漏出症／高プロラクチン血性排卵障害／高プロラクチン血性下垂体腺腫（外科的処置を必要としない場合に限る）／産褥性乳汁分泌抑制／生殖補助医療に伴う卵巣過剰刺激症候群の発症抑制（錠0.25mg）」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：カバサール錠0.25mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00045692、2023年7月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00045692)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-cabergoline-1 -->

## この予測が妥当かどうか

米国 FDA が承認した Cabergoline の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「カベルゴリンは麦角誘導体であり、D2受容体に高い親和性を有するドパミン受容体作動薬である。in vitro試験の結果から、カベルゴリンはラット下垂体プロラクチン産生細胞によるプロラクチン分泌に対して直接的な抑制作用を示すことが示されている。」英語原文："Cabergoline is an ergot derivative and dopamine receptor agonist with a high affinity for D2 receptors. Results of in vitro studies demonstrate that cabergoline exerts a direct inhibitory effect on the secretion of prolactin by rat pituitary lactotrophs."（[DailyMed: cabergoline prescribing information, Mylan Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e497366b-a124-4d7f-bd45-a883c392d4bb)、版 2026-06-30、参照日 2026-11-19）。カベルゴリンはドパミンD2受容体作動薬に分類され、D2受容体を介してホルモン分泌を抑える薬です。

今回の予測疾患とD2受容体作動作用を結びつける機序は、現時点で見いだせていません。この疾患に対する臨床試験や文献による裏付けもないため、予測の妥当性は確認できていません。スコアは高い値ですが、実際の研究で支持されたものではありません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

<!-- review:begin jp-lt-20261225-cabergoline-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Cabergoline を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT01794793](https://clinicaltrials.gov/study/NCT01794793) | Study to Allow Access to Pasireotide for Patients Benefiting From Pasireotide Treatment in Novartis-sponsored Studies | Phase 4 | Completed | 337 | Recordati Investigative Site | 2013-06-10 – 2023-07-25 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 1 件のうち 1 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-cabergoline-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 610432023 | カバサール錠０．２５ｍｇ | 有効 |
| 610432024 | カバサール錠１．０ｍｇ １ｍｇ | 有効 |

上表はデータ上の 4 件のうち 2 件です。

<!-- licenses:end -->

日本では「カバサール錠」(0.25 mg、1.0 mg の経口錠) として販売されています。医薬品コードと品目は上表のとおりです。

<!-- review:begin jp-lic-20261124b-cabergoline-1 -->

> **確認による訂正（2026-11-24）**：元の記載は「承認番号と承認の詳細は、別途提示される許諾情報を参照してください。」でした。訂正：品目の一覧は本ページの表（医薬品マスターのデータからプログラムで作成）に掲載しています。表の番号は医薬品マスターの医薬品コードで、承認番号ではありません。出典：[医薬品マスター（全件ファイル y_ALL20261112.zip）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261124b-cabergoline-1 -->

<!-- review:begin jp-lf-20261225-cabergoline-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Cabergoline のデータには医薬品コードが 4 件あり、うち有効が 4 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠１．０ｍｇ １ｍｇ | 1 |
| 規格・剤形 | 錠０．２５ｍｇ | 1 |
| 規格・剤形 | 錠０．２５ｍｇ「サワイ」 | 1 |
| 規格・剤形 | 錠１．０ｍｇ「サワイ」 １ｍｇ | 1 |
| 単剤／配合剤 | 単剤 | 4 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 4 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-cabergoline-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：データ上は計 60 件の相互作用が登録されています。重要度の高いものは次のとおりです。
  - 重大 (Major)：ロルカセリン、クラリスロマイシン
  - 中等度 (Moderate)：メトクロプラミド
- 上記以外の相互作用は、重要度が不明の薬剤が大半です。

その他の安全性情報については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- この疾患を直接調べた試験や文献がなく、機序的な根拠も見いだせないため、エビデンスはモデル予測のみ (L5) です。現時点では開発や適応拡大の検討に進める根拠がありません。

**進める場合に必要なもの：**
- 予測疾患とD2受容体作動作用の関連を示す機序研究や前臨床データ
- 詳細な作用機序データ (MOA) の補充
- 添付文書の警告と禁忌の確認 (現時点では未取得)
- 当該疾患の患者を対象とした症例報告や小規模な探索的研究の有無の調査

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: cabergoline prescribing information, Mylan Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e497366b-a124-4d7f-bd45-a883c392d4bb) |
| 2026-11-24 | 訂正：品目一覧は「別途提示」ではなく本ページの表に掲載 | 訂正 | [医薬品マスター（全件ファイル y_ALL20261112.zip）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→パーキンソン病／乳汁漏出症／高プロラクチン血性排卵障害／高プロラクチン血性下垂体腺腫（外科… | 訂正 | [添付文書（効能又は効果）：カバサール錠0.25mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00045692、2023年7月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00045692)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 4 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 1 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：カバサール

**販売名（規格別）**：カバサール錠0.25mg、カバサール錠1.0mg 1mg
<!-- brand-names:end -->

