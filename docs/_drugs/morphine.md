---
layout: default
title: Morphine
parent: モデル予測のみ
nav_order: 243
evidence_level: L5
indication_count: 10
monitor_inn: "Morphine"
predicted_indications: ["myofascial pain syndrome", "manic bipolar affective disorder", "Tourette syndrome", "restless legs syndrome", "attention deficit hyperactivity disorder, inattentive type", "migraine disorder", "trichotillomania", "methemoglobinemia", "migraine with brainstem aura", "specific developmental disorder"]
last_modified_at: 2026-12-01
description: "Morphine：予測新適応症は筋筋膜性疼痛症候群 (myofascial pain syndrome)（エビデンスレベル L5）。薬価基準の品目：34 件以上"
---

# Morphine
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

## モルヒネ：麻薬性鎮痛薬・オピオイド受容体作動薬 → 筋筋膜性疼痛症候群 (myofascial pain syndrome)
{: .text-alpha }

## 一言要約

モルヒネは、強いオピオイド受容体作動薬（麻薬性鎮痛薬）として使われてきた薬です。
TxGNN モデルは**筋筋膜性疼痛症候群 (myofascial pain syndrome)** に有効である可能性を予測しています。ただし、この疾患を直接の対象とした臨床試験の登録はなく、このデータ範囲では、直接検証した研究も確認できませんでした。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 内服・坐剤：激しい疼痛を伴う各種癌における鎮痛／注射：激しい疼痛時における鎮痛・鎮静、激しい咳嗽発作における鎮咳、激しい下痢症状の改善及び手術後等の腸管蠕動運動の抑制、麻酔前投薬・麻酔の補助、中等度から高度の疼痛を伴う各種癌における鎮痛 |
| 予測新規適応症 | 筋筋膜性疼痛症候群 (myofascial pain syndrome) |
| TxGNN 予測スコア | 0.9975 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 32 件以上） |
| 承認番号数 | 34 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-morphine-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（MSコンチン錠10mg、モルヒネ塩酸塩注射液10mg「シオノギ」、アンペック坐剤10mg）の効能又は効果は「内服・坐剤：激しい疼痛を伴う各種癌における鎮痛／注射：激しい疼痛時における鎮痛・鎮静、激しい咳嗽発作における鎮咳、激しい下痢症状の改善及び手術後等の腸管蠕動運動の抑制、麻酔前投薬・麻酔の補助、中等度から高度の疼痛を伴う各種癌における鎮痛」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：MSコンチン錠10mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00002419、2024年11月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00002419)；[添付文書（効能又は効果）：モルヒネ塩酸塩注射液10mg「シオノギ」 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00056427、2024年11月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00056427)；[添付文書（効能又は効果）：アンペック坐剤10mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00045314、2024年11月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00045314)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-morphine-1 -->

## この予測が妥当である理由

米国 FDA が承認した Morphine の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「モルヒネは完全オピオイド作動薬であり、μオピオイド受容体に比較的選択的であるが、高用量では他のオピオイド受容体にも結合し得る。モルヒネの主な治療作用は鎮痛である。すべての完全オピオイド作動薬と同様に、モルヒネの鎮痛作用には天井効果はない。」英語原文："Morphine is a full opioid agonist and is relatively selective for the mu-opioid receptor, although it can bind to other opioid receptors at higher doses. The principal therapeutic action of morphine is analgesia. Like all full opioid agonists, there is no ceiling effect for analgesia with morphine."（[DailyMed: Ms Contin (morphine sulfate) prescribing information, Rhodes Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c354b3bf-86c0-4bb8-8b1f-be2164942698)、版 2026-08-14、参照日 2026-11-19）。一般に、モルヒネは μ オピオイド受容体を刺激して痛みの伝達を抑える薬です。この作用により、筋筋膜性疼痛の症状を一時的に和らげる可能性は考えられます。

ただし、モルヒネはトリガーポイント（筋肉の痛みの発生点）という病態そのものには作用しません。集計された文献も、構造化ストレッチ運動と麻薬使用に関する後ろ向きコホート研究、手術時の筋膜浸潤麻酔にモルヒネを併用した試験、側頭下顎関節症など近縁の痛みを扱う総説が中心です。筋筋膜性疼痛症候群そのものにモルヒネを用いた直接的な研究は見当たらず、証拠は間接的です。そのため、エビデンスレベルは L5（モデル予測が中心）と判定しました。

## 文献エビデンス

筋筋膜性疼痛症候群に対するモルヒネの有効性を直接検証した研究は含まれていません。以下は関連性のある周辺領域の文献です。

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [41664327](https://pubmed.ncbi.nlm.nih.gov/41664327/) | 2026 | RCT | Asian Spine J | 胸腰椎固定術での筋膜浸潤に、デクスメデトミジン＋モルヒネとロピバカイン単独を比較した二重盲検試験（手術後疼痛の文脈） |
| [39793344](https://pubmed.ncbi.nlm.nih.gov/39793344/) | 2025 | RCT | Eur J Obstet Gynecol Reprod Biol | 筋筋膜性骨盤痛へのボツリヌス毒素注射後の疼痛に対する陰部神経ブロックの検討（モルヒネは対象外） |
| [17870625](https://pubmed.ncbi.nlm.nih.gov/17870625/) | 2008 | RCT | Eur J Pain | 開胸術後痛で、硬膜外ブピバカイン・モルヒネと肋間神経凍結鎮痛を比較 |
| [35066974](https://pubmed.ncbi.nlm.nih.gov/35066974/) | 2022 | コホート | Pain Pract | 構造化ストレッチ運動が筋筋膜痛の改善と麻薬使用に及ぼす影響 |
| [21419546](https://pubmed.ncbi.nlm.nih.gov/21419546/) | 2011 | Review | J Oral Maxillofac Surg | 側頭下顎関節症の長期管理におけるオピオイド使用の位置づけ |
| [16713811](https://pubmed.ncbi.nlm.nih.gov/16713811/) | 2006 | Review | J Oral Maxillofac Surg | 側頭下顎関節痛への関節洗浄後に、関節内モルヒネを併用する方法 |
| [16967674](https://pubmed.ncbi.nlm.nih.gov/16967674/) | 2006 | Review | J Calif Dent Assoc | 口腔顔面痛の鑑別診断における薬剤の使い方 |

<!-- review:begin jp-lt-20261225-morphine-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Morphine を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT01309386](https://clinicaltrials.gov/study/NCT01309386) | A Safety and Efficacy Study of Oral Tapentadol Extended-Release in Japanese Participants | Phase 3 | Completed | 100 | Chiba • Hamamatsu • Ibaraki ほか 19 施設 | 2010-08 – 2012-01 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 1 件のうち 1 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-morphine-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 628505102 | モルヒネ塩酸塩注射液２００ｍｇ「シオノギ」 ４％５ｍＬ | 有効 |
| 628513501 | モルヒネ塩酸塩注射液２００ｍｇ「テルモ」 ４％５ｍＬ | 有効 |
| 628504000 | モルヒネ塩酸塩注射液１０ｍｇ「第一三共」 １％１ｍＬ | 有効 |
| 620009255 | モルヒネ塩酸塩錠１０ｍｇ「ＤＳＰ」 | 有効 |
| 610453130 | モルペス細粒２％ | 薬価削除（2026-03-31） |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

## 細胞毒性

モルヒネは抗腫瘍薬ではないため、該当しません。

<!-- review:begin jp-lf-20261225-morphine-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Morphine のデータには医薬品コードが 34 件あり、うち有効が 32 件、薬価基準から削除済みが 2 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 注射液２００ｍｇ「シオノギ」 ４％５ｍＬ | 1 |
| 規格・剤形 | 注射液２００ｍｇ「テルモ」 ４％５ｍＬ | 1 |
| 規格・剤形 | 注射液１０ｍｇ「第一三共」 １％１ｍＬ | 1 |
| 規格・剤形 | 注射液１０ｍｇ「シオノギ」 １％１ｍＬ | 1 |
| 規格・剤形 | 注１００ｍｇシリンジ「テルモ」 １％１０ｍＬ | 1 |
| 規格・剤形 | 注射液 １％５ｍＬ | 1 |
| 規格・剤形 | 注射液１０ｍｇ「タケダ」 １％１ｍＬ | 1 |
| 規格・剤形 | 注射液５０ｍｇ「シオノギ」 １％５ｍＬ | 1 |
| 規格・剤形 | ほか 22 種類 | 22 |
| 単剤／配合剤 | 単剤 | 32 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 32 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-morphine-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：相互作用データベースでは 100 件が確認されました。重大（Major）なものには、フェンタニル、ジヒドロコデイン、コデイン、トラマドール、ブタルビタール、エタノール、アルプラゾラムなどがあります。いずれも中枢神経・呼吸抑制の増強が主な懸念です。
- **併用注意（中等度）**：クロルフェニラミン、ニフェジピン、セチリジン、メトホルミンなどがあります。

添付文書に基づく警告・禁忌については、添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
筋筋膜性疼痛症候群を直接の対象とした臨床試験や文献がなく、エビデンスはモデル予測と周辺領域の間接的な情報にとどまります。モルヒネはトリガーポイントの病態に作用せず、依存や呼吸抑制などのリスクもあるため、現時点では進めるべきではありません。

**進める場合に必要なもの：**
- 筋筋膜性疼痛症候群を対象とした、モルヒネの有効性を直接評価する臨床研究
- 詳細な作用機序データ
- 添付文書に基づく警告・禁忌の整理
- 依存、用量漸増、呼吸抑制を含む安全性管理計画

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Ms Contin (morphine sulfate) prescribing information, Rhodes Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c354b3bf-86c0-4bb8-8b1f-be2164942698) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→内服・坐剤：激しい疼痛を伴う各種癌における鎮痛／注射：激しい疼痛時における鎮痛・鎮静、激し… | 訂正 | [添付文書（効能又は効果）：MSコンチン錠10mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00002419、2024年11月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00002419)；[添付文書（効能又は効果）：モルヒネ塩酸塩注射液10mg「シオノギ」 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00056427、2024年11月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00056427)；[添付文書（効能又は効果）：アンペック坐剤10mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00045314、2024年11月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00045314)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 32 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 1 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：アンペック、オプソ、パシーフ、モルペス

**販売名（規格別）**：モルヒネ塩酸塩水和物、モルヒネ塩酸塩水和物原末、モルヒネ塩酸塩注100mgシリンジ 1%10mL、モルヒネ塩酸塩注射液 1%1mL、モルヒネ塩酸塩注射液 1%5mL、モルヒネ塩酸塩注射液 4%5mL、モルヒネ塩酸塩注射液10mg 1%1mL、モルヒネ塩酸塩注射液200mg 4%5mL、モルヒネ塩酸塩注射液50mg 1%5mL、モルヒネ塩酸塩錠 10mg、モルヒネ塩酸塩錠10mg、モルヒネ硫酸塩水和物徐放細粒分包10mg、モルヒネ硫酸塩水和物徐放細粒分包30mg、モルペス細粒2%、モルペス細粒6%
<!-- brand-names:end -->

