---
layout: default
title: Spironolactone
parent: モデル予測のみ
nav_order: 286
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-01
monitor_inn: "Spironolactone"
predicted_indications: ["hypotrichosis simplex of the scalp", "congenital hypotrichosis milia"]
description: "Spironolactone：予測新適応症はHypotrichosis simplex of the scalp（エビデンスレベル L5）。薬価基準の品目：14 件（現在収載 11 件）"
---

# Spironolactone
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

## Spironolactone: Hypotrichosis simplex of the scalp
{: .text-alpha }

## 一言要約

スピロノラクトンはアルドステロン拮抗薬で、元々高血圧症と原発性アルドステロン症の治療に使用されていました。

> 補足：TxGNN の予測順位 1 位は「頭皮の単純性乏毛症 (hypotrichosis simplex of the scalp)」（スコア 0.9926）ですが、臨床試験・文献が一切なく、モデル予測のみです。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 高血圧症（本態性、腎性等）／心性浮腫（うっ血性心不全）、腎性浮腫、肝性浮腫、特発性浮腫、悪性腫瘍に伴う浮腫および腹水、栄養失調性浮腫／原発性アルドステロン症の診断および症状の改善 |
| 予測新規適応症 | Hypotrichosis simplex of the scalp |
| TxGNN 予測スコア | 0.9926 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 11 件／全 14 件） |
| 承認番号数 | 14 件（有効 11 件） |
| 推奨決定 | Proceed with Guardrails |

<!-- review:begin jp-lic-20261201n-spironolactone-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（アルダクトンA細粒10％）の効能又は効果は「高血圧症（本態性、腎性等）／心性浮腫（うっ血性心不全）、腎性浮腫、肝性浮腫、特発性浮腫、悪性腫瘍に伴う浮腫および腹水、栄養失調性浮腫／原発性アルドステロン症の診断および症状の改善」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：アルダクトンA細粒10％ 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00053638、2025年3月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00053638)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-spironolactone-1 -->

## この予測が妥当である理由

米国 FDA が承認した Spironolactone の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「スピロノラクトン及びその活性代謝物はアルドステロンの特異的な薬理学的拮抗薬であり、主に腎遠位曲尿細管のアルドステロン依存性ナトリウム-カリウム交換部位において受容体に競合的に結合することにより作用する。スピロノラクトンはナトリウム及び水の排泄量を増加させる一方、カリウムは保持される。」英語原文："Spironolactone and its active metabolites are specific pharmacologic antagonists of aldosterone, acting primarily through competitive binding of receptors at the aldosterone-dependent sodium-potassium exchange site in the distal convoluted renal tubule. Spironolactone causes increased amounts of sodium and water to be excreted, while potassium is retained."（[DailyMed: Aldactone (spironolactone) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0fed2822-3a03-4b64-9857-c682fcd462bc)、版 2025-11-28、参照日 2026-11-19）。既知の情報によると、スピロノラクトンはアルドステロン（ミネラルコルチコイド）受容体拮抗薬に分類され、高血圧症と原発性アルドステロン症での有効性が確立されています。

加えて、スピロノラクトンには抗アンドロゲン作用があります。アンドロゲン受容体を遮断し、アンドロゲン合成も弱く抑制するため、アンドロゲン依存性の毛包ミニチュア化を抑える可能性があります。

頭皮の単純性乏毛症などの先天性毛髪疾患は、機序上の根拠も実データもなく、予測のみです。

## 臨床試験エビデンス

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT00175617](https://clinicaltrials.gov/study/NCT00175617) | Phase 2 | 完了 | 40 | 女性型脱毛症で、抗アンドロゲン薬スピロノラクトンと外用ミノキシジルの有効性を比較（無作為化試験） |
| [NCT02483195](https://clinicaltrials.gov/study/NCT02483195) | Phase 4 | 取下げ | 0 | 閉経後女性の男性型脱毛症で、フィナステリド・スピロノラクトン 200mg・外用ミノキシジルを比較する計画。登録 0 名のため成果なし |

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [36923692](https://pubmed.ncbi.nlm.nih.gov/36923692/) | 2023 | Meta-analysis | Clin Cosmet Investig Dermatol | 男性型脱毛症に対する経口・外用スピロノラクトンの有効性と安全性のシステマティックレビュー |
| [38852607](https://pubmed.ncbi.nlm.nih.gov/38852607/) | 2024 | Meta-analysis | J Cosmet Laser Ther | 男性型脱毛症の経口・外用・手技的治療の有効性を 141 件の研究で検討 |
| [27225981](https://pubmed.ncbi.nlm.nih.gov/27225981/) | 2016 | Meta-analysis | Cochrane Database Syst Rev | 女性型脱毛症に対する各種介入のシステマティックレビュー |
| [41714473](https://pubmed.ncbi.nlm.nih.gov/41714473/) | 2026 | Review | Am J Clin Dermatol | 女性の男性型脱毛症の病態、評価、治療のナラティブレビュー |
| [37823040](https://pubmed.ncbi.nlm.nih.gov/37823040/) | 2023 | Review | JAAD Int | 男性型脱毛症の最新知見 |
| [39893632](https://pubmed.ncbi.nlm.nih.gov/39893632/) | 2025 | Review | Expert Opin Drug Metab Toxicol | 脱毛症治療薬の有効性・安全性・忍容性の包括的レビュー |
| [35038224](https://pubmed.ncbi.nlm.nih.gov/35038224/) | 2022 | 未分類 | Dermatol Ther | 皮膚科領域でのスピロノラクトンの利用（ざ瘡など） |
| [11488711](https://pubmed.ncbi.nlm.nih.gov/11488711/) | 2001 | 症例報告 | Australas J Dermatol | 男性型脱毛症に対するスピロノラクトン使用中の薬剤性肝炎の 1 例 |

<!-- review:begin jp-lt-20261225-spironolactone-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Spironolactone を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT01198496](https://clinicaltrials.gov/study/NCT01198496) | Recurrent Stroke Prevention Clinical Outcome Study | Phase 4 | Unknown | 5000 | Jichi Medical Univercity | 2010-10 – 2019-12 |
| [NCT01687699](https://clinicaltrials.gov/study/NCT01687699) | Effects of Spironolactone on Cardio- and Cerebrovascular Morbidity and Mortality in Hemodialysis Patients | Phase 4 | Completed | 157 | Shibukawa Clinic | 2008-04 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 2 件のうち 2 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-spironolactone-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620004915 | アルダクトンＡ錠２５ｍｇ | 有効 |
| 612130039 | アルダクトンＡ錠５０ｍｇ | 有効 |
| 620266305 | スピロノラクトン錠２５ｍｇ「ＣＨ」 | 有効 |
| 620266132 | スピロノラクトン錠２５ｍｇ「日医工」 | 有効 |
| 620266148 | スピロノラクトン錠２５ｍｇ「杏林」 | 薬価削除（2026-09-30、後継コード 622315800） |

上表はデータ上の 14 件のうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-spironolactone-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Spironolactone のデータには医薬品コードが 14 件あり、うち有効が 11 件、薬価基準から削除済みが 3 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠５０ｍｇ | 1 |
| 規格・剤形 | 錠２５ｍｇ「ＣＨ」 | 1 |
| 規格・剤形 | 錠２５ｍｇ「ＴＣＫ」 | 1 |
| 規格・剤形 | 錠２５ｍｇ「日医工」 | 1 |
| 規格・剤形 | 錠 | 1 |
| 規格・剤形 | 細粒１０％ | 1 |
| 規格・剤形 | 錠２５ｍｇ「ツルハラ」 | 1 |
| 規格・剤形 | 錠２５ｍｇ「トーワ」 | 1 |
| 規格・剤形 | ほか 3 種類 | 3 |
| 単剤／配合剤 | 単剤 | 11 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 11 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-spironolactone-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：100 件の相互作用が登録されています。主なものは以下の通りです。
  - 重大（Major）：ロペラミド
  - 中等度（Moderate）：メトホルミン、ヒドロコルチゾン、デキサメタゾン、ベタメタゾン、トリアムシノロン、ブデソニド、モルヒネ、ブプロピオン、SGLT2 阻害薬（カナグリフロジン、ダパグリフロジン、エンパグリフロジン、エルツグリフロジン）、エキセナチド

## 結論と次のステップ

**決定：Proceed with Guardrails**

**理由：**
ただし、Phase 3 の確証試験がありません。

<!-- review:begin jp-lic-20261106-spironolactone-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「ただし、Phase 3 の確証試験がなく、日本では有効な承認が現在ありません。」でした。削除：承認・収載の件数または状態の記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-spironolactone-1 -->

その他の予測候補（頭皮の単純性乏毛症、先天性乏毛症・稗粒腫、びまん性円形脱毛症、悪性高血圧性腎疾患、Braddock 症候群など）は、実データがないか間接的なものに限られるため、**Hold** が妥当です。

**進める場合に必要なもの：**
- 添付文書の警告・禁忌の取得と確認（現在データなし。安全性スクリーニングの前提条件）
- 詳細な薬物作用機序（MOA）データの補充
- 日本での承認状況の確認（新規適応の申請の要否）
- 対象集団（主に女性）、投与量、腎機能・カリウム値のモニタリング計画の策定

<!-- review:begin jp-lic-20261201j-spironolactone-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「（現在の有効な承認の有無、再承認や新規申請の要否）」でした。訂正：医薬品マスター（薬価基準収載品目）の 2026-11-12 全件ファイルでは現在も有効な収載品目があるため、「再承認」を前提とした部分を除きました（2026-12-01 確認）。確認事項そのものは残しています。件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201j-spironolactone-1 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「なく、日本では有効な承認が現在」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-17 | 表：620266148 は有効ではなく薬価基準から削除済み | プログラム生成の承認情報表に置き換え（元の対応：訂正） | [医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Aldactone (spironolactone) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0fed2822-3a03-4b64-9857-c682fcd462bc) |
| 2026-12-01 | 「（現在の有効な承認の有無、再承認や新規申請の要否）」→（新規適応の申請の要否） | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→高血圧症（本態性、腎性等）／心性浮腫（うっ血性心不全）、腎性浮腫、肝性浮腫、特発性浮腫、悪… | 訂正 | [添付文書（効能又は効果）：アルダクトンA細粒10％ 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00053638、2025年3月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00053638)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 11 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 2 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：アルダクトン、アルダクトンA

**販売名（規格別）**：アルダクトンA細粒10%、アルダクトンA錠25mg、アルダクトンA錠50mg、スピロノラクトン25mg錠、スピロノラクトン錠25mg、スピロノラクトン錠50mg
<!-- brand-names:end -->

