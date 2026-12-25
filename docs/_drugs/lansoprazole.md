---
layout: default
title: Lansoprazole
parent: モデル予測のみ
nav_order: 202
evidence_level: L5
indication_count: 1
monitor_inn: "Lansoprazole"
predicted_indications: ["duodenal obstruction"]
last_modified_at: 2026-12-08
description: "Lansoprazole：予測新適応症は十二指腸閉塞 (duodenal obstruction)（エビデンスレベル L5）。薬価基準の品目：22 件以上"
---

# Lansoprazole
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

## ランソプラゾール：プロトンポンプ阻害薬 → 十二指腸閉塞 (duodenal obstruction)
{: .text-alpha }

## 一言要約

ランソプラゾールは胃酸分泌を抑えるプロトンポンプ阻害薬です。
TxGNN モデルは**十二指腸閉塞 (duodenal obstruction)** に有効である可能性を予測していますが、現時点で関連する臨床試験と文献は **0 件**で、予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 胃潰瘍、十二指腸潰瘍、吻合部潰瘍、逆流性食道炎、Zollinger-Ellison症候群、非びらん性胃食道逆流症（15mg）、低用量アスピリン又は非ステロイド性抗炎症薬投与時における胃潰瘍又は十二指腸潰瘍の再発抑制（15mg）／ヘリコバクター・ピロリの除菌の補助 |
| 予測新規適応症 | 十二指腸閉塞 (duodenal obstruction) |
| TxGNN 予測スコア | 0.9968 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 19 件以上） |
| 承認番号数 | 22 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-lansoprazole-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（タケプロンOD錠15）の効能又は効果は「胃潰瘍、十二指腸潰瘍、吻合部潰瘍、逆流性食道炎、Zollinger-Ellison症候群、非びらん性胃食道逆流症（15mg）、低用量アスピリン又は非ステロイド性抗炎症薬投与時における胃潰瘍又は十二指腸潰瘍の再発抑制（15mg）／ヘリコバクター・ピロリの除菌の補助」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：タケプロンOD錠15 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00048642、2026年10月 改訂（第9版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00048642)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-lansoprazole-1 -->

## この予測が妥当である理由

米国 FDA が承認した Lansoprazole の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「ランソプラゾールは、胃壁細胞の分泌面における（H +, K + ）-ATPase酵素系を特異的に阻害することにより胃酸分泌を抑制する抗分泌化合物の一群である置換ベンズイミダゾール類に属する。この酵素系は壁細胞内の酸（プロトン）ポンプとみなされていることから、ランソプラゾールは酸産生の最終段階を阻害するという点で、胃酸ポンプ阻害剤として特徴づけられている。」英語原文："Lansoprazole belongs to a class of antisecretory compounds, the substituted benzimidazoles, that suppress gastric acid secretion by specific inhibition of the (H +, K + )-ATPase enzyme system at the secretory surface of the gastric parietal cell. Because this enzyme system is regarded as the acid (proton) pump within the parietal cell, lansoprazole has been characterized as a gastric acid-pump inhibitor, in that it blocks the final step of acid production."（[DailyMed: Prevacid (lansoprazole) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=71ba78cb-7e46-43eb-9425-fa130f537f84)、版 2025-07-08、参照日 2026-11-19）。ランソプラゾールはプロトンポンプ阻害薬に分類され、胃酸分泌を抑える薬剤として知られています。

酸分泌を抑えることで、閉塞部位付近に生じうる二次的な消化性粘膜障害を和らげる可能性は考えられます。ただし十二指腸閉塞は機械的な通過障害であり、酸抑制で閉塞そのものが改善するとは考えにくく、この関連性は TxGNN の予測のみに基づいています。支持する直接的な研究は今回のデータにはありません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

<!-- review:begin jp-lt-20261225-lansoprazole-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Lansoprazole を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT02679508](https://clinicaltrials.gov/study/NCT02679508) | Vonoprazan Study in Patients With Erosive Esophagitis to Evaluate Long-term Safety | Phase 4 | Completed | 208 | Tokatsu Tsujinaka Hospital • Hohnodai Hospital National Center For Global Health and Medicine • Red Cross Matsuyama Hospital ほか 33 施設 | 2016-03-20 – 2022-03-05 |
| [NCT00299845](https://clinicaltrials.gov/study/NCT00299845) | Randomized Trial for Pharmacogenomics-based Proton Pump Inhibitor Therapy in Children | Phase 4 | Withdrawn | 0 | Osaka University Hospital | – |
| [NCT01505127](https://clinicaltrials.gov/study/NCT01505127) | Efficacy of TAK-438, Amoxicillin and Clarithromycin in the First Line Eradication of H. Pylori | Phase 3 | Completed | 650 | Abiko-shi • Kashiwa-shi • Fukui-shi ほか 32 施設 | 2012-01 – 2013-06 |
| [NCT01452750](https://clinicaltrials.gov/study/NCT01452750) | Efficacy and Safety of TAK-438 for the Prevention of Recurrent Gastric or Duodenal Ulcers During Therapy of Non-steroidal Anti-inflammatory Drug (NSAI… | Phase 3 | Completed | 642 | Kasugai-shi • Nagoya • Seto-shi ほか 99 施設 | 2011-10 – 2013-06 |
| [NCT01452763](https://clinicaltrials.gov/study/NCT01452763) | Efficacy and Safety of TAK-438 for the Prevention of Recurrent Gastric or Duodenal Ulcers During Therapy of Low-dose Aspirin | Phase 3 | Completed | 621 | Komaki-shi • Seto-shi • Akita ほか 73 施設 | 2011-10 – 2013-04 |
| [NCT01459367](https://clinicaltrials.gov/study/NCT01459367) | Efficacy of TAK-438 Compared to AG-1749 (Lansoprazole) in the Maintenance Treatment of Healed Erosive Esophagitis | Phase 3 | Completed | 607 | Kashiwa-shi • Yachiyo-shi • Saijo-shi ほか 34 施設 | 2011-10 – 2013-03 |
| [NCT01452711](https://clinicaltrials.gov/study/NCT01452711) | Efficacy of TAK-438 Compared to AG-1749 (Lansoprazole) in the Treatment of Gastric Ulcer | Phase 3 | Completed | 482 | Toyota-shi • Kamagaya-shi • Kisarazu-shi ほか 61 施設 | 2011-11 – 2012-12 |
| [NCT00762359](https://clinicaltrials.gov/study/NCT00762359) | A Safety and Efficacy Study of Lansoprazole in Preventing Aspirin-Induced Gastric and Duodenal Ulcers | Phase 3 | Terminated | 461 | Matsudo-shi • Yotsukaido-shi • Imabari ほか 62 施設 | 2007-05 – 2008-11 |
| [NCT01456247](https://clinicaltrials.gov/study/NCT01456247) | Long-term Extension Study of TAK-438 for the Prevention of Recurrent Gastric or Duodenal Ulcers During Therapy of Low-dose Aspirin | Phase 3 | Completed | 439 | Komaki-shi • Seto-shi • Akita ほか 73 施設 | 2012-03 – 2013-10 |
| [NCT01452698](https://clinicaltrials.gov/study/NCT01452698) | Efficacy of TAK-438 Compared to AG-1749 (Lansoprazole) in the Treatment of Erosive Esophagitis | Phase 3 | Completed | 409 | Nagoya • Abiko-shi • Fukuoka ほか 29 施設 | 2012-08 |
| [NCT01456260](https://clinicaltrials.gov/study/NCT01456260) | Long-term Extension Study of TAK-438 for the Prevention of Recurrent Gastric or Duodenal Ulcers During Therapy of Non-steroidal Anti-inflammatory Drug… | Phase 3 | Completed | 406 | Kasugai-shi • Nagoya • Seto-shi ほか 94 施設 | 2011-09 – 2013-12 |
| [NCT01452724](https://clinicaltrials.gov/study/NCT01452724) | Efficacy and Safety of TAK-438 Compared to AG-1749 (Lansoprazole) in the Treatment of Duodenal Ulcer | Phase 3 | Completed | 372 | Toyota-shi • Kamagaya-shi • Kisarazu-shi ほか 61 施設 | 2011-10 – 2013-02 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 14 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-lansoprazole-1 -->

## 日本市販情報

日本の承認記録は一部のみの可能性があります。

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 612320550 | タケプロンカプセル３０ ３０ｍｇ | 有効 |
| 612320549 | タケプロンカプセル１５ １５ｍｇ | 有効 |
| 610462011 | タケプロンＯＤ錠３０ ３０ｍｇ | 有効 |
| 610462010 | タケプロンＯＤ錠１５ １５ｍｇ | 有効 |
| 621693101 | ランソプラゾールカプセル１５ｍｇ「サワイ」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-lansoprazole-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Lansoprazole のデータには医薬品コードが 22 件あり、うち有効が 19 件、薬価基準から削除済みが 3 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | カプセル１５ｍｇ「ＮＩＧ」 | 1 |
| 規格・剤形 | 錠１５ｍｇ「武田テバ」 | 1 |
| 規格・剤形 | カプセル３０ ３０ｍｇ | 1 |
| 規格・剤形 | 錠１５ｍｇ「ＤＫ」 | 1 |
| 規格・剤形 | 錠３０ ３０ｍｇ | 1 |
| 規格・剤形 | 錠３０ｍｇ「ケミファ」 | 1 |
| 規格・剤形 | 錠 | 1 |
| 規格・剤形 | 錠１５ｍｇ「サワイ」 | 1 |
| 規格・剤形 | ほか 11 種類 | 11 |
| 単剤／配合剤 | 単剤 | 19 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 19 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-lansoprazole-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：相互作用データベースに 100 件の登録があります。主なものとして、アカラブルチニブ、アタザナビルは **Major**（重大）に分類されています。ヒドロクロロチアジド、アトルバスタチン、フェノフィブラート、アンホテリシン B、アンピシリンなどは Moderate（中等度）です。併用薬の確認が必要です。

その他の警告・禁忌については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測スコアは高い（0.9968）ものの、十二指腸閉塞を直接検討した臨床試験や文献がなく、エビデンスはモデル予測のみ（L5）です。また、閉塞は機械的な問題であり、酸抑制との機序的なつながりも限定的です。

**進める場合に必要なもの：**
- 十二指腸閉塞に関する臨床試験・文献の調査（閉塞に伴う二次的な粘膜障害への有用性を含む）
- 詳細な作用機序データ（MOA）の補充
- 添付文書（警告・禁忌）の取得と安全性確認
- 投与経路の適合性評価

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Prevacid (lansoprazole) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=71ba78cb-7e46-43eb-9425-fa130f537f84) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→胃潰瘍、十二指腸潰瘍、吻合部潰瘍、逆流性食道炎、Zollinger-Ellison症候群、… | 訂正 | [添付文書（効能又は効果）：タケプロンOD錠15 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00048642、2026年10月 改訂（第9版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00048642)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 19 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 12 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**販売名（規格別）**：タケプロンOD錠15 15mg、タケプロンOD錠30 30mg、タケプロンカプセル15 15mg、タケプロンカプセル30 30mg、タケプロン静注用30mg、ランソプラゾール15mg腸溶カプセル、ランソプラゾール15mg腸溶性口腔内崩壊錠、ランソプラゾール30mg腸溶カプセル、ランソプラゾール30mg腸溶性口腔内崩壊錠、ランソプラゾールOD錠15mg、ランソプラゾールOD錠30mg、ランソプラゾールカプセル15mg、ランソプラゾールカプセル30mg
<!-- brand-names:end -->

