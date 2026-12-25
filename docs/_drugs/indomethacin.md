---
layout: default
title: Indomethacin
parent: モデル予測のみ
nav_order: 162
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-01
description: "Indomethacin：予測新適応症は短指症候群 (Brachydactyly-Syndactyly Syndrome)（エビデンスレベル L5）。既存適応症：関節リウマチ、変形性関節症などの消炎・鎮痛、手術後の炎症及び腫脹の緩解、未熟児の動脈管開存症（静注用）"
monitor_inn: "Indomethacin"
predicted_indications: ["brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "acromesomelic dysplasia, Hunter-Thompson type", "WHIM syndrome", "brachyolmia-amelogenesis imperfecta syndrome", "brachyolmia", "myosclerosis", "juvenile idiopathic arthritis", "rheumatoid factor-positive polyarticular juvenile idiopathic arthritis", "rheumatoid nodulosis"]
---

# Indomethacin
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **10** 件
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

## インドメタシン：関節リウマチ・痛風発作から合指趾症を伴う短指症候群 (Brachydactyly-Syndactyly Syndrome) へ
{: .text-alpha }

## 一言要約

インドメタシンは COX 阻害作用を持つ非ステロイド性抗炎症薬で、元々は関節リウマチや痛風発作の鎮痛・抗炎症・解熱に使われていました。
TxGNN モデルは、先天性の肢形成異常である**短指症候群 (Brachydactyly-Syndactyly Syndrome)** に有効である可能性を予測しています。ただし、この予測を支持する**臨床試験は 0 件、文献も 0 編**で、モデル予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 坐剤：関節リウマチ、変形性関節症の消炎・鎮痛、手術後の炎症及び腫脹の緩解／パップ剤：変形性関節症、肩関節周囲炎、腱・腱鞘炎、筋肉痛、外傷後の腫脹・疼痛などの鎮痛・消炎／静注用：未熟児の動脈管開存症（保存療法が無効の場合） |
| 予測新規適応症 | 短指症候群 (Brachydactyly-Syndactyly Syndrome) |
| TxGNN 予測スコア | 0.9997 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 46 件／全 48 件） |
| 承認番号数 | 48 件（有効 46 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201o-indomethacin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／関節リウマチ、痛風発作（鎮痛薬・抗炎症薬・解熱薬）」でした。訂正：添付文書（インテバン坐剤25、アコニップパップ70mg、インダシン静注用1mg）の効能・効果は「坐剤：関節リウマチ、変形性関節症の消炎・鎮痛、手術後の炎症及び腫脹の緩解／パップ剤：変形性関節症、肩関節周囲炎、腱・腱鞘炎、筋肉痛、外傷後の腫脹・疼痛などの鎮痛・消炎／静注用：未熟児の動脈管開存症（保存療法が無効の場合）」です。「関節リウマチ、痛風発作（鎮痛薬・抗炎症薬・解熱薬）」は効能・効果の一部しか載せていないか、薬効分類名を含んでいます（2026-12-01 確認）。インドメタシンカプセル25mg（統一名収載品、YJ 1145001M1013）は薬価基準に収載されていますが、添付文書は KEGG MEDICUS にも PMDA 医療用医薬品 情報検索にも掲載がないため（2026-12-01 確認）、要約に含めていません。出典：[添付文書（効能または効果）：インテバン坐剤25（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00006660）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00006660)；[添付文書（効能または効果）：アコニップパップ70mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00055606）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00055606)；[添付文書（効能または効果）：インダシン静注用1mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00050597）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00050597)；[PMDA 医療用医薬品 情報検索（一般名・販売名「インドメタシン」、17 件：坐剤・外用剤・パップ剤・静注用・インドメタシン ファルネシルのみで、インドメタシンカプセルの添付文書なし）](https://www.pmda.go.jp/PmdaSearch/iyakuSearch/)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-indomethacin-1 -->

## この予測が妥当である理由

米国 FDA が承認した Indomethacin の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「インドメタシンは鎮痛作用、抗炎症作用及び解熱作用を有する。INDOCINの作用機序は、他のNSAIDsと同様に完全には解明されていないが、シクロオキシゲナーゼ（COX-1及びCOX-2）の阻害が関与している。」英語原文："Indomethacin has analgesic, anti-inflammatory, and antipyretic properties. The mechanism of action of INDOCIN, like that of other NSAIDs, is not completely understood but involves inhibition of cyclooxygenase (COX-1 and COX-2)."（[DailyMed: Indocin (indomethacin) prescribing information, Zyla Life Sciences US LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=73878376-1d24-423b-9f37-3666e83c95da)、版 2024-12-16、参照日 2026-11-19）。既知の情報では、インドメタシンは COX-1/COX-2 を非選択的に阻害してプロスタグランジン合成を抑え、炎症・疼痛・発熱を和らげる薬です。

一方、予測された短指症候群は、発生過程の遺伝的異常による先天性の肢形成異常です。炎症性疾患の症状緩和を主とする既存適応症とは病態が大きく異なります。COX 阻害と、この疾患の原因となる発生・骨形成の経路との間に、確立した関連は見当たりません。

このため、今回の予測スコアは TxGNN モデル（ディープラーニング）によるもので、関連する疾患間でモデルが学習した類似性を反映している可能性があり、生物学的な根拠ではありません。上位 7 位までの予測は、いずれも遺伝性の骨格・発生異常や希少疾患です。同様に、機序上の根拠は確認できません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

## 日本市販情報

承認には有効なものと薬価基準から削除済みのものがあり（件数はクイック概要を参照）、現在日本で市販されています。主な承認は以下のとおりです。

<!-- review:begin jp-lic-20261117-indomethacin-1 -->

> **確認による訂正（2026-11-17）**：元の記載は「承認 15 件のうち 15 件が有効で、現在日本で市販されています。」でした。訂正：医薬品マスター（薬価基準収載品目）の 2026-11-12 全件ファイルでは、次の承認が経過措置期間満了などにより薬価基準から削除されています（621293403（廃止年月日 2026-03-31）、620639002（廃止年月日 2026-03-31））。薬価基準からの削除は承認の取消しを意味するものではなく、承認状況はこのデータでは確認できません。出典：[医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx)。

<!-- review:end jp-lic-20261117-indomethacin-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 611140098 | インドメタシンカプセル ２５ｍｇ | 有効 |
| 620078653 | インドメタシン坐剤５０「ＮＰ」 ５０ｍｇ | 有効 |
| 620078542 | インドメタシン坐剤２５ｍｇ「ＪＧ」 | 有効 |
| 621293403 | インドメタシンパップ７０ｍｇ「ＢＭＤ」 １０ｃｍ×１４ｃｍ | 薬価削除（2026-03-31） |
| 620007603 | インドメタシンパップ７０ｍｇ「日医工」 １０ｃｍ×１４ｃｍ | 有効 |

上表はデータ上の 48 件のうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-indomethacin-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Indomethacin のデータには医薬品コードが 48 件あり、うち有効が 46 件、薬価基準から削除済みが 2 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | パップ７０ｍｇ １０ｃｍ×１４ｃｍ | 7 |
| 規格・剤形 | パップ７０ｍｇ １０ｃｍ×１４ｃｍ（類） | 7 |
| 規格・剤形 | クリーム１％ | 2 |
| 規格・剤形 | クリーム１％（類） | 2 |
| 規格・剤形 | 坐剤５０「ＮＰ」 ５０ｍｇ | 1 |
| 規格・剤形 | パップ７０ｍｇ「ＹＤ」 １０ｃｍ×１４ｃｍ | 1 |
| 規格・剤形 | 坐剤２５ｍｇ「ＪＧ」 | 1 |
| 規格・剤形 | 坐剤 ５０ｍｇ | 1 |
| 規格・剤形 | ほか 18 種類 | 18 |
| 単剤／配合剤 | 単剤 | 46 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 46 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-indomethacin-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：100 件の相互作用が報告されています。中等度の主なものは次のとおりです。
  - アセチルサリチル酸（アスピリン）
  - ステロイド（ヒドロコルチゾン、デキサメタゾン、ベタメタゾン、トリアムシノロン、ブデソニド）
  - メトホルミン
  - スルホニル尿素薬（グリメピリド、クロルプロパミド）
  - メサラジン、バルサラジド
  - アプレピタント
  - カリウム製剤（クエン酸カリウム、炭酸水素カリウム）
  - 腸管洗浄剤・下剤
  - ファモチジン、ラニチジン、シメチジンなどは軽度の相互作用です。
- **知識グラフ上の禁忌関連疾患**（添付文書の記載ではありません）：
  - 消化器：胃潰瘍、十二指腸潰瘍、活動性消化性潰瘍、潰瘍性大腸炎、炎症性腸疾患、壊死性腸炎
  - 心血管：高血圧、心筋梗塞、冠動脈血栓症、心疾患・心血管疾患
  - 腎・肝・胆：腎疾患、肝疾患、胆嚢疾患
  - 血液：血小板減少症、血液凝固障害、ヘモグロビン異常症
  - 呼吸器：喘息（内因性・アレルギー性を含む）
  - 神経・精神：てんかん、不安障害、神経症、気分変調症、脳内出血
  - その他：食道運動異常、感染症

添付文書の警告・禁忌の内容は今回のデータに含まれていません。詳細は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 予測される短指症候群は遺伝性の発生異常で、COX 阻害による機序的な裏付けも、臨床試験・文献もなく、モデル予測のみ（L5）です。
- 日本では有効な承認があり（件数はクイック概要を参照）、市販されています。

<!-- review:begin jp-lic-20261117-indomethacin-2 -->

> **確認による訂正（2026-11-17）**：元の記載は「日本では承認 15 件のうち 15 件が有効で、市販されています。」でした。訂正：医薬品マスター（薬価基準収載品目）の 2026-11-12 全件ファイルでは、次の承認が経過措置期間満了などにより薬価基準から削除されています（621293403（廃止年月日 2026-03-31）、620639002（廃止年月日 2026-03-31））。薬価基準からの削除は承認の取消しを意味するものではなく、承認状況はこのデータでは確認できません。出典：[医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx)。

<!-- review:end jp-lic-20261117-indomethacin-2 -->

**参考：** 同じ薬物に対する別の予測として、若年性特発性関節炎（スコア 0.9984）があります。小児 30 例の二重盲検クロスオーバー試験（1978 年）と複数のレビューがあり、評価は L2 相当（Proceed with Guardrails）です。ただし、これは既存の NSAID 適応の延長であり、新規性は限定的です。また、エビデンスが古いことと評価が未完了であることから、さらなる検証が必要です。

**進める場合に必要なもの：**
- 添付文書の警告・禁忌の取得と、安全性スクリーニングの実施
- 詳細な作用機序データ（MOA）の補充
- 短指症候群の病態に関する前臨床研究など、機序的根拠の探索
- 小児用量、消化管・腎・肝のモニタリング、相互作用の確認を含む安全性計画（他の適応症の検討に進む場合）
- 製剤・供給面の確認

<!-- review:begin jp-lic-20261106-indomethacin-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「現在市販中の製剤がないため、製剤・供給面の確認」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-indomethacin-1 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「現在市販中の製剤がないため」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-17 | 訂正：承認の件数・状態を医薬品マスターの最新収載状況に合わせました | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx) |
| 2026-11-17 | 訂正：承認の件数・状態を医薬品マスターの最新収載状況に合わせました | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Indocin (indomethacin) prescribing information, Zyla Life Sciences US LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=73878376-1d24-423b-9f37-3666e83c95da) |
| 2026-12-01 | クイック概要「既存適応症」：関節リウマチ、痛風発作（鎮痛薬・抗炎症薬・解熱薬）→坐剤：関節リウマチ、変形性関節症の消炎・鎮痛、手術後の炎症及び腫脹の緩解／パップ… | 訂正（2026-12-01 改訂、旧版は記録に保存） | [添付文書（効能または効果）：インテバン坐剤25（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00006660）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00006660)；[添付文書（効能または効果）：アコニップパップ70mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00055606）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00055606)；[添付文書（効能または効果）：インダシン静注用1mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00050597）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00050597)；[PMDA 医療用医薬品 情報検索（一般名・販売名「インドメタシン」、17 件：坐剤・外用剤・パップ剤・静注用・インドメタシン ファルネシルのみで、インドメタシンカプセルの添付文書なし）](https://www.pmda.go.jp/PmdaSearch/iyakuSearch/)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：関節リウマチ、痛風発作（鎮痛薬・抗炎症薬・解熱薬）→関節リウマチ、変形性関節症などの消炎・鎮痛、手術後の炎症及び腫脹の緩解、未熟児の… | 訂正（2026-12-01 改訂、旧版は記録に保存） | [添付文書（効能または効果）：インテバン坐剤25（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00006660）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00006660)；[添付文書（効能または効果）：アコニップパップ70mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00055606）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00055606)；[添付文書（効能または効果）：インダシン静注用1mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00050597）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00050597)；[PMDA 医療用医薬品 情報検索（一般名・販売名「インドメタシン」、17 件：坐剤・外用剤・パップ剤・静注用・インドメタシン ファルネシルのみで、インドメタシンカプセルの添付文書なし）](https://www.pmda.go.jp/PmdaSearch/iyakuSearch/)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 46 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：アコニップ、イドメシン、インサイド、インテナース、インテバン、カトレップ、ハップスター、ラクティオン

**販売名（規格別）**：インダシン静注用1mg、インドメタシンカプセル 25mg、インドメタシンパップ70mg 10cm×14cm、インドメタシン坐剤 12.5mg、インドメタシン坐剤 25mg、インドメタシン坐剤 50mg、インドメタシン坐剤12.5mg、インドメタシン坐剤25mg、インドメタシン坐剤25 25mg、インドメタシン坐剤50mg、インドメタシン坐剤50 50mg
<!-- brand-names:end -->

