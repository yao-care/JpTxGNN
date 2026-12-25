---
layout: default
title: Silodosin
parent: モデル予測のみ
nav_order: 281
evidence_level: L5
indication_count: 6
monitor_inn: "Silodosin"
predicted_indications: ["Ambras type hypertrichosis universalis congenita", "hypertrichosis (disease)", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "familial isolated trichomegaly"]
last_modified_at: 2026-12-01
description: "Silodosin：予測新適応症はAmbras 型先天性汎発性多毛症 (Ambras type hypertrichosis universalis congenita)（エビデンスレベル L5）。既存適応症：前立腺肥大症に伴う排尿障害"
---

# Silodosin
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

## シロドシン：排尿障害から Ambras 型先天性汎発性多毛症へ
{: .text-alpha }

## 一言要約

シロドシンは選択的α1アドレナリン受容体拮抗薬で、元々排尿障害の改善に使用されていました。
TxGNN モデルは **Ambras 型先天性汎発性多毛症 (Ambras type hypertrichosis universalis congenita)** に有効である可能性を予測していますが、
今回まとめたデータには関連する臨床試験も文献もなく、**モデル予測のみ**の段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 前立腺肥大症に伴う排尿障害 |
| 予測新規適応症 | Ambras 型先天性汎発性多毛症 (Ambras type hypertrichosis universalis congenita) |
| TxGNN 予測スコア | 0.9999 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 20 件以上） |
| 承認番号数 | 21 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201o-silodosin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／排尿障害改善薬、α1アドレナリン受容体拮抗薬」でした。訂正：添付文書（ユリーフ錠2mg）の効能・効果は「前立腺肥大症に伴う排尿障害」です。「排尿障害改善薬、α1アドレナリン受容体拮抗薬」は効能・効果ではなく薬効分類の名称（KEGG の薬効分類）です（2026-12-01 確認）。出典：[添付文書（効能または効果）：ユリーフ錠2mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00065982）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00065982)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-silodosin-1 -->

## この予測が妥当である理由

米国 FDA が承認した Silodosin の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「シロドシンは、ヒトの前立腺、膀胱底部、膀胱頸部、前立腺被膜及び前立腺部尿道に存在するシナプス後α-1アドレナリン受容体の選択的拮抗薬である。これらのα-1アドレナリン受容体を遮断することにより、これらの組織の平滑筋が弛緩し、その結果、尿流が改善し、BPH症状が軽減する。」英語原文："Silodosin is a selective antagonist of post-synaptic alpha-1 adrenoreceptors, which are located in the human prostate, bladder base, bladder neck, prostatic capsule, and prostatic urethra. Blockade of these alpha-1 adrenoreceptors can cause smooth muscle in these tissues to relax, resulting in an improvement in urine flow and a reduction in BPH symptoms."（[DailyMed: silodosin prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=94bca72c-c74a-4181-8b6a-a0a2f654a0a7)、版 2026-10-30、参照日 2026-11-19）。既知の情報によると、シロドシンはα1A アドレナリン受容体を選択的に遮断する薬剤で、排尿障害の改善に用いられてきました。

一方、予測された多毛症について、α1A 遮断と毛包の調節を結びつける確立した機序はありません。多毛症はむしろ血管拡張薬の副作用として知られており、α遮断薬の作用とは異なります。今回の予測は、ネットワーク上の関連性に基づく計算上のものと考えられ、機序面での裏付けは現時点で確認できません。

上位 10 件の予測（多毛症、毛幹異常、先天奇形症候群、肺高血圧症など）のいずれにも、臨床試験・文献の裏付けはありません。血管系の疾患（持続性胎児循環症、慢性血栓塞栓性肺高血圧症）では理論上α1遮断による血管抵抗低下が考えられますが、シロドシンは尿路選択性が高く血管への作用は限定的です。また、低血圧のリスクもあり、推測の域を出ません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

<!-- review:begin jp-lt-20261225-silodosin-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Silodosin を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT01222650](https://clinicaltrials.gov/study/NCT01222650) | A Comparative Study of KSO-0400 in BPH Patients With LUTS | Phase 2 | Completed | 400 | Japan | – |
| [NCT01539265](https://clinicaltrials.gov/study/NCT01539265) | A Dose-finding Study of Silodosin in Patients With Urinary Calculi | Phase 2 | Completed | 300 | Japan | – |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 2 件のうち 2 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-silodosin-1 -->

## 日本市販情報

件数と状態はクイック概要と下表のとおりです。代表的なものを示します。

<!-- review:begin jp-lic-20261201s-silodosin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「有効な販売承認 20 件があります。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-silodosin-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620008570 | ユリーフ錠２ｍｇ | 有効 |
| 620008571 | ユリーフ錠４ｍｇ | 有効 |
| 622673801 | シロドシン錠４ｍｇ「ＹＤ」 | 有効 |
| 622683101 | シロドシン錠４ｍｇ「ニプロ」 | 有効 |
| 622790001 | シロドシン錠２ｍｇ「トーワ」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-silodosin-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Silodosin のデータには医薬品コードが 21 件あり、うち有効が 20 件、薬価基準から削除済みが 1 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠２ｍｇ「オーハラ」 | 2 |
| 規格・剤形 | 錠４ｍｇ | 2 |
| 規格・剤形 | 錠４ｍｇ「オーハラ」 | 2 |
| 規格・剤形 | 錠４ｍｇ「ケミファ」 | 1 |
| 規格・剤形 | 錠２ｍｇ「サワイ」 | 1 |
| 規格・剤形 | 錠２ｍｇ | 1 |
| 規格・剤形 | 錠４ｍｇ「杏林」 | 1 |
| 規格・剤形 | 錠４ｍｇ「ＹＤ」 | 1 |
| 規格・剤形 | ほか 9 種類 | 9 |
| 単剤／配合剤 | 単剤 | 20 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 20 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-silodosin-1 -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連疾患**（添付文書の記載ではなく、TxGNN の知識グラフに基づく）：多系統萎縮症、体位性頻脈症候群、起立性低血圧、肝不全、腎疾患、膿尿管症、術中虹彩緊張低下症候群（IFIS）
- **薬物相互作用**：99 件が確認されています。主なものは次のとおりです。
  - **Major**：クラリスロマイシン
  - **Moderate**：ブプロピオン、アプレピタント、モルヒネ、デキサメタゾン、シメチジン、ミコナゾール、クロトリマゾール、カナグリフロジン、ダパグリフロジン、エンパグリフロジン など

警告・禁忌の添付文書情報は今回のデータに含まれていないため、添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 予測スコアは高いものの、臨床試験・文献がなく（L5）、機序的な裏付けも見当たりません。
- 日本での件数と状態はクイック概要と日本市販情報の表にあります。添付文書の安全性情報は未確認です。

<!-- review:begin jp-lic-20261201s-silodosin-2 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では販売されており、有効な販売承認が 20 件あります。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-silodosin-2 -->

**進める場合に必要なもの：**
- PMDA 添付文書の警告・禁忌の取得（安全性スクリーニングに必須）
- DrugBank からの作用機序（MOA）データの補充
- α1A 遮断と毛包・多毛症との関連を示す前臨床・機序研究の探索
- 予測上位疾患（多毛症、毛髪異常）が希少遺伝性疾患であることを踏まえた、実現可能性と必要性の再評価

<!-- review:begin jp-lic-20261106-silodosin-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「予測上位疾患（多毛症、毛髪異常）が希少遺伝性疾患であることを踏まえた、実現可能性と必要性の再評価／販売承認が取消済みである点を踏まえた、供給・開発の見通しの確認」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-silodosin-1 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「販売承認が取消済みである点を踏まえた、供給・開発の見通しの確認」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: silodosin prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=94bca72c-c74a-4181-8b6a-a0a2f654a0a7) |
| 2026-12-01 | 「有効な販売承認 20 件があります。」→件数と状態はクイック概要と下表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 「- 日本では販売されており、有効な販売承認が 20 件あります。」→- 日本での件数と状態はクイック概要と日本市販情報の表にあります。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：排尿障害改善薬、α1アドレナリン受容体拮抗薬→前立腺肥大症に伴う排尿障害 | 訂正 | [添付文書（効能または効果）：ユリーフ錠2mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00065982）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00065982)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：排尿障害改善薬、α1アドレナリン受容体拮抗薬→前立腺肥大症に伴う排尿障害 | 訂正 | [添付文書（効能または効果）：ユリーフ錠2mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00065982）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00065982)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 20 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 2 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ユリーフ

**販売名（規格別）**：シロドシン2mg口腔内崩壊錠、シロドシン2mg錠、シロドシン4mg口腔内崩壊錠、シロドシン4mg錠、シロドシンOD錠2mg、シロドシンOD錠4mg、シロドシン錠2mg、シロドシン錠4mg、ユリーフOD錠2mg、ユリーフOD錠4mg、ユリーフ錠2mg、ユリーフ錠4mg
<!-- brand-names:end -->

