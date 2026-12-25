---
layout: default
title: Cetirizine
parent: モデル予測のみ
nav_order: 83
evidence_level: L5
indication_count: 3
monitor_inn: "Cetirizine"
predicted_indications: ["nasal cavity disease", "rosacea conjunctivitis", "recalcitrant atopic dermatitis"]
last_modified_at: 2026-12-01
description: "Cetirizine：予測新適応症は鼻腔疾患 (nasal cavity disease)（エビデンスレベル L5）。薬価基準の品目：21 件以上"
---

# Cetirizine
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

## セチリジン：抗ヒスタミン薬（H1受容体拮抗薬） → 鼻腔疾患 (nasal cavity disease)
{: .text-alpha }

## 一言要約

セチリジンは H1 受容体拮抗薬に分類される抗アレルギー薬です。
TxGNN モデルは**鼻腔疾患 (nasal cavity disease)** に有効である可能性を予測しています。
このデータには臨床試験の登録はなく、**5 編の文献**（レビュー 3 編、動物研究 2 編）がありますが、いずれもこの疾患そのものを直接検討した研究ではありません。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | アレルギー性鼻炎／蕁麻疹、湿疹・皮膚炎、痒疹、皮膚そう痒症（小児では皮膚疾患に伴うそう痒） |
| 予測新規適応症 | 鼻腔疾患 (nasal cavity disease) |
| TxGNN 予測スコア | 0.9977 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 17 件以上） |
| 承認番号数 | 21 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-cetirizine-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（ジルテックドライシロップ1.25％）の効能又は効果は「アレルギー性鼻炎／蕁麻疹、湿疹・皮膚炎、痒疹、皮膚そう痒症（小児では皮膚疾患に伴うそう痒）」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ジルテックドライシロップ1.25％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00056684、2025年1月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00056684)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-cetirizine-1 -->

## この予測が妥当である理由

米国 FDA が承認した Cetirizine の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「セチリジン塩酸塩はヒドロキシジンのヒトにおける代謝物であり、抗ヒスタミン薬である。その主な作用は末梢H 1 受容体の選択的阻害を介して発現する。セチリジン塩酸塩の抗ヒスタミン作用は、様々な動物モデルおよびヒトモデルにおいて明確に実証されている。」英語原文："Cetirizine hydrochloride, a human metabolite of hydroxyzine, is an antihistamine; its principal effects are mediated via selective inhibition of peripheral H 1 -receptors. The antihistaminic activity of cetirizine hydrochloride has been clearly documented in a variety of animal and human models."（[DailyMed: Quzyttir (cetirizine hydrochloride) prescribing information, ESTEVE PHARMACEUTICALS, S.A.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=573770f6-b76e-f6ba-e063-6294a90aa54d)、版 2026-09-22、参照日 2026-11-19）。ただし、セチリジンは H1 受容体拮抗薬であり、ヒスタミンによる鼻閉、鼻汁、かゆみを抑える作用が知られています。この点は、アレルギー性の鼻の症状と機序的に整合します。

一方、「鼻腔疾患」は非常に広い概念です。アレルギー性以外のタイプ（感染性、構造的な原因など）では、H1 遮断による効果は期待しにくいと考えられます。したがって、効果が見込めるのはヒスタミンが関与する病態に限られる可能性が高いです。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

収載した文献は、アレルギー性鼻炎などの関連病態や一般的な機序を扱うものです。「鼻腔疾患」全体を直接検討した研究ではないため、エビデンスレベルは L5 としています。

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [11291777](https://pubmed.ncbi.nlm.nih.gov/11291777/) | 2000 | Review | Allergy | H1 拮抗薬の主な作用はヒスタミン受容体への競合的拮抗で、アレルギー性鼻炎での抗アレルギー作用を概説 |
| [37970776](https://pubmed.ncbi.nlm.nih.gov/37970776/) | 2023 | Review | Vestnik otorinolaringologii | 鼻・副鼻腔の炎症性疾患に対する病態に基づく治療アプローチ |
| [35818943](https://pubmed.ncbi.nlm.nih.gov/35818943/) | 2022 | Review | Vestnik otorinolaringologii | アレルギー性鼻炎と急性呼吸器感染症を合併する患者への新世代 H1 抗ヒスタミン薬 |
| [36116201](https://pubmed.ncbi.nlm.nih.gov/36116201/) | 2022 | Animal | Phytomedicine | アレルギー性鼻炎マウスモデルでの疏風解毒カプセルによる嗅覚障害の改善（セチリジンの直接検討ではない） |
| [9301130](https://pubmed.ncbi.nlm.nih.gov/9301130/) | 1997 | Animal | Arerugi | 実験的アレルギー性鼻炎でベトタスチンを評価。セチリジンも用量依存的に同様の抑制を示した |

<!-- review:begin jp-lt-20261225-cetirizine-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Cetirizine を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT00490204](https://clinicaltrials.gov/study/NCT00490204) | Cetirizine Placebo Controlled Study For Perennial Allergic Rhinitis | Phase 3 | Completed | 239 | GSK Investigational Site | 2007-07-27 – 2007-10-03 |
| [NCT01622283](https://clinicaltrials.gov/study/NCT01622283) | Pharmacokinetic Study of Levocetirizine Oral Solution | Phase 1 | Completed | 20 | GSK Investigational Site | 2012-05-02 – 2012-06-10 |
| [NCT02447393](https://clinicaltrials.gov/study/NCT02447393) | Phase 1 Study of Levocetirizine | Phase 1 | Completed | 20 | GSK Investigational Site | 2008-03-18 – 2008-04-30 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 3 件のうち 3 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-cetirizine-1 -->

## 日本市販情報

このデータでは、承認記録は 20 件以上あり、一覧は一部のみの可能性があります。

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 670421326 | ジルテック錠５ ５ｍｇ（選） | 薬価削除（2026-03-31） |
| 620003961 | ジルテックドライシロップ１．２５％ | 有効 |
| 620005479 | セチリジン塩酸塩錠１０ｍｇ「ＭＮＰ」 | 有効 |
| 620005464 | セチリジン塩酸塩錠５ｍｇ「ＴＣＫ」 | 薬価削除（2026-09-30、後継コード 622139700） |
| 620005455 | セチリジン塩酸塩錠５ｍｇ「サワイ」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-cetirizine-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Cetirizine のデータには医薬品コードが 21 件あり、うち有効が 17 件、薬価基準から削除済みが 4 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠５ｍｇ「サワイ」 | 2 |
| 規格・剤形 | 錠 | 2 |
| 規格・剤形 | 錠１０ｍｇ「ＭＮＰ」 | 1 |
| 規格・剤形 | 錠５ｍｇ「トーワ」 | 1 |
| 規格・剤形 | 錠５ｍｇ「日医工」 | 1 |
| 規格・剤形 | シロップ１．２５％（選） | 1 |
| 規格・剤形 | 錠５ｍｇ「科研」 | 1 |
| 規格・剤形 | 錠１０ｍｇ「ツルハラ」 | 1 |
| 規格・剤形 | ほか 7 種類 | 7 |
| 単剤／配合剤 | 単剤 | 17 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 17 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-cetirizine-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：中等度の相互作用として、ブプロピオン、ドロナビノール、ロペラミド、メトクロプラミド、モルヒネ、ナビロン、アヘン、シブトラミン、ジフェノキシン、ジフェノキシレートなどが報告されています（このデータでは計 100 件）。中枢抑制作用や消化管運動への影響に注意が必要です。

その他の安全性情報については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測疾患「鼻腔疾患」を直接検討した臨床試験や文献はなく、エビデンスはモデル予測と関連病態の文献にとどまります。対象疾患が広く、非アレルギー性の病態では効果が期待しにくい点も課題です。

**進める場合に必要なもの：**
- 対象を絞った病態（例：アレルギー性鼻炎以外の具体的な鼻疾患）の定義
- その病態を直接検討した臨床試験または文献の収集
- 詳細な作用機序データ（MOA）
- 添付文書に基づく警告・禁忌情報の確認

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Quzyttir (cetirizine hydrochloride) prescribing information, ESTEVE PHARMACEUTICALS, S.A.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=573770f6-b76e-f6ba-e063-6294a90aa54d) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→アレルギー性鼻炎／蕁麻疹、湿疹・皮膚炎、痒疹、皮膚そう痒症（小児では皮膚疾患に伴うそう痒）… | 訂正 | [添付文書（効能又は効果）：ジルテックドライシロップ1.25％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00056684、2025年1月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00056684)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 17 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 3 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ジルテック

**販売名（規格別）**：ジルテックドライシロップ1.25%、ジルテック錠10 10mg、ジルテック錠5 5mg、セチリジン塩酸塩1.25%シロップ用、セチリジン塩酸塩10mg錠、セチリジン塩酸塩5mg錠、セチリジン塩酸塩DS1.25%、セチリジン塩酸塩OD錠10mg、セチリジン塩酸塩OD錠5mg、セチリジン塩酸塩錠10mg、セチリジン塩酸塩錠5mg
<!-- brand-names:end -->

