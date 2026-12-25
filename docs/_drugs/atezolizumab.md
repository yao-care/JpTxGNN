---
layout: default
title: Atezolizumab
parent: モデル予測のみ
nav_order: 32
evidence_level: L5
indication_count: 6
monitor_inn: "atezolizumab"
predicted_indications: ["uterine ligament adenocarcinoma", "endocervical carcinoma", "adenoid cystic carcinoma of the cervix uteri", "uterine ligament serous adenocarcinoma", "signet ring cell variant cervical mucinous adenocarcinoma", "intestinal variant cervical mucinous adenocarcinoma"]
last_modified_at: 2026-12-01
description: "Atezolizumab：予測新適応症は子宮靭帯腺癌（エビデンスレベル L5）。既存適応症：非小細胞肺癌、小細胞肺癌、肝細胞癌、乳癌などの悪性腫瘍"
---

# Atezolizumab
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

## アテゾリズマブ：移行上皮癌から子宮靭帯腺癌へ
{: .text-alpha }

## 一言要約

アテゾリズマブは抗 PD-L1 抗体で、ナレッジグラフ上では移行上皮癌（尿路上皮癌）との関係が記録されています。
TxGNN モデルは**子宮靭帯腺癌 (uterine ligament adenocarcinoma)** に有効である可能性を予測しています。
ただし、この疾患を直接検討した臨床試験や文献は **0 件**で、根拠はモデル予測のみです。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 切除不能な進行・再発の非小細胞肺癌、PD-L1陽性の非小細胞肺癌における術後補助療法、進展型小細胞肺癌、切除不能な胞巣状軟部肉腫、再発又は難治性の節外性NK／T細胞リンパ腫・鼻型、PD-L1陽性のホルモン受容体陰性かつHER2陰性の手術不能又は再発乳癌（840mg）、切除不能な肝細胞癌・切除不能な胸腺癌（1200mg） |
| 予測新規適応症 | 子宮靭帯腺癌 |
| TxGNN 予測スコア | 0.9993 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 2 件／全 2 件） |
| 承認番号数 | 2 件（有効 2 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-atezolizumab-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／ナレッジグラフ上で記録されている関係：移行上皮癌（承認適応症としては、ライセンス情報から確認できませんでした）」でした。訂正：添付文書（テセントリク点滴静注840mg）の効能又は効果は「切除不能な進行・再発の非小細胞肺癌、PD-L1陽性の非小細胞肺癌における術後補助療法、進展型小細胞肺癌、切除不能な胞巣状軟部肉腫、再発又は難治性の節外性NK／T細胞リンパ腫・鼻型、PD-L1陽性のホルモン受容体陰性かつHER2陰性の手術不能又は再発乳癌（840mg）、切除不能な肝細胞癌・切除不能な胸腺癌（1200mg）」です。元の記載「ナレッジグラフ上で記録されている関係：移行上皮癌（承認適応症としては、ライセンス情報から確認できませんでした）」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：テセントリク点滴静注840mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00068280、2026年9月 改訂（第15版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00068280)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-atezolizumab-1 -->

## この予測が妥当である理由

米国 FDA が承認した Atezolizumab の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「PD L1は腫瘍細胞および/または腫瘍浸潤免疫細胞に発現することがあり、腫瘍微小環境において抗腫瘍免疫応答の抑制に寄与しうる。PD L1がT細胞および抗原提示細胞上に存在するPD 1受容体およびB7.1受容体に結合すると、細胞傷害性T細胞の活性、T細胞の増殖およびサイトカイン産生が抑制される。[…] アテゾリズマブはPD L1に結合し、PD L1とPD 1受容体およびB7.1受容体の両方との相互作用を阻害するモノクローナル抗体である。」英語原文："PD L1 may be expressed on tumor cells and/or tumor infiltrating immune cells and can contribute to the inhibition of the anti-tumor immune response in the tumor microenvironment. Binding of PD L1 to the PD 1 and B7.1 receptors found on T cells and antigen presenting cells suppresses cytotoxic T-cell activity, T-cell proliferation and cytokine production. […] Atezolizumab is a monoclonal antibody that binds to PD L1 and blocks its interactions with both PD 1 and B7.1 receptors."（[DailyMed: Tecentriq (atezolizumab) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6fa682c9-a312-4932-9831-f286908660ee)、版 2026-10-13、参照日 2026-11-19）。アテゾリズマブは PD-L1 を阻害する抗体医薬であり、PD-L1 を発現する腫瘍で T 細胞の抗腫瘍活性を回復させる可能性があります。

移行上皮癌は、ナレッジグラフに記録された関係にすぎません。子宮靭帯腺癌は、PD-L1 を発現する腺癌という点で機序的な接点が想定できます。ただし、この疾患に対する臨床的・文献的な裏づけはなく、現時点の妥当性はモデル予測に依存しています。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

参考：同じ薬物の別の予測候補である**子宮頸部腺癌（endocervical carcinoma）**には、完了した試験が 2 件あります。
- Phase 2：アテゾリズマブとベバシズマブの併用、11 例（NCT02921269）
- Phase 1：化学放射線療法との併用、40 例（NCT03738228）

これらは本候補（子宮靭帯腺癌）を直接検討したものではないため、本候補のエビデンスには含めていません。

## 文献エビデンス

現在、関連する文献はありません。

<!-- review:begin jp-lt-20261225-atezolizumab-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Atezolizumab を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT03498716](https://clinicaltrials.gov/study/NCT03498716) | A Study Comparing Atezolizumab (Anti PD-L1 Antibody) In Combination With Adjuvant Anthracycline/Taxane-Based Chemotherapy Versus Chemotherapy Alone In… | Phase 3 | Terminated | 2199 | Aichi Cancer Center Hospital • Chiba Cancer Center • Shikoku Cancer Center ほか 19 施設 | 2018-08-02 – 2023-08-14 |
| [NCT03038100](https://clinicaltrials.gov/study/NCT03038100) | A Study of Atezolizumab Versus Placebo in Combination With Paclitaxel, Carboplatin, and Bevacizumab in Participants With Newly-Diagnosed Stage III or… | Phase 3 | Completed | 1301 | Nagoya University Hospital • National Hospital Organization Shikoku Cancer Center • Ehime University Hospital ほか 19 施設 | 2017-03-08 – 2022-08-12 |
| [NCT02486718](https://clinicaltrials.gov/study/NCT02486718) | Study to Assess Safety and Efficacy of Atezolizumab (MPDL3280A) Compared to Best Supportive Care Following Chemotherapy in Patients With Lung Cancer [… | Phase 3 | Completed | 1280 | Sendai Kousei Hospital • Aichi Cancer Center Hospital • Hyogo Cancer Center ほか 21 施設 | 2015-10-31 – 2026-08-26 |
| [NCT02008227](https://clinicaltrials.gov/study/NCT02008227) | A Study of Atezolizumab Compared With Docetaxel in Participants With Locally Advanced or Metastatic Non-Small Cell Lung Cancer Who Have Failed Platinu… | Phase 3 | Completed | 1225 | Aichi Cancer Center Hospital; Respiratory Medicine • National Cancer Center Hospital East; Thoracic Oncology • National Hospital Organization Shikoku Cancer Center; Internal Medicine ほか 13 施設 | 2014-03-11 – 2019-01-09 |
| [NCT06921785](https://clinicaltrials.gov/study/NCT06921785) | Phase III Study of Rilvegostomig in Combination With Bevacizumab With or Without Tremelimumab as First-line Treatment of Hepatocellular Carcinoma | Phase 3 | Recruiting | 1220 | Research Site | 2025-05-06 – 2030-09-30 |
| [NCT02807636](https://clinicaltrials.gov/study/NCT02807636) | Study of Atezolizumab as Monotherapy and in Combination With Platinum-Based Chemotherapy in Participants With Untreated Locally Advanced or Metastatic… | Phase 3 | Completed | 1213 | Nagoya University Hospital • Hirosaki University Hospital • National Hospital Organization Shikoku Cancer Center ほか 11 施設 | 2016-06-30 – 2024-02-12 |
| [NCT02366143](https://clinicaltrials.gov/study/NCT02366143) | A Study of Atezolizumab in Combination With Carboplatin Plus (+) Paclitaxel With or Without Bevacizumab Compared With Carboplatin+Paclitaxel+Bevacizum… | Phase 3 | Completed | 1202 | National Hospital Organization Shikoku Cancer Center • National Hospital Organization Kyushu Medical Center • NHO Kyushu Cancer Center ほか 12 施設 | 2015-03-31 – 2020-12-07 |
| [NCT02367794](https://clinicaltrials.gov/study/NCT02367794) | A Study of Atezolizumab in Combination With Carboplatin + Paclitaxel or Carboplatin + Nab-Paclitaxel Compared With Carboplatin + Nab-Paclitaxel in Par… | Phase 3 | Completed | 1021 | Aichi Cancer Center Hospital; Respiratory Medicine • Nagoya University Hospital; Respiratory Medicine • National Cancer Center Hospital East; Thoracic Oncology ほか 21 施設 | 2015-06-11 – 2021-02-17 |
| [NCT03178552](https://clinicaltrials.gov/study/NCT03178552) | A Study to Evaluate the Efficacy and Safety of Multiple Targeted Therapies as Treatments for Participants With Non-Small Cell Lung Cancer (NSCLC) | Phase 2/3 | Active Not Recruiting | 1000 | Tokyo Metropolitan Cancer and Infectious diseases Center Komagome Hospital • National Hospital Organization Kyushu Medical Center • National Hospital Organization Kyushu Cancer Center ほか 19 施設 | 2017-09-22 – 2027-06-30 |
| [NCT03768063](https://clinicaltrials.gov/study/NCT03768063) | A Study in Patients Previously Enrolled in a Genentech and/or F. Hoffmann-La Roche Ltd Sponsored Atezolizumab Study | Phase 3 | Active Not Recruiting | 1000 | Nagoya University Hospital • National Hospital Organization Shikoku Cancer Center • National Hospital Organization Kyushu Medical Center ほか 8 施設 | 2019-02-28 – 2028-07-05 |
| [NCT02302807](https://clinicaltrials.gov/study/NCT02302807) | A Study of Atezolizumab Compared With Chemotherapy in Participants With Locally Advanced or Metastatic Urothelial Bladder Cancer [IMvigor211] | Phase 3 | Completed | 931 | Nagoya University Hospital; Urology • Hirosaki University School of Medicine & Hospital; Urology • Chiba Cancer Center; Urology ほか 22 施設 | 2015-01-13 – 2018-11-08 |
| [NCT02420821](https://clinicaltrials.gov/study/NCT02420821) | A Study of Atezolizumab in Combination With Bevacizumab Versus Sunitinib in Participants With Untreated Advanced Renal Cell Carcinoma (RCC) | Phase 3 | Completed | 915 | Nagoya University Hospital; Urology • Chiba Cancer Center • Kyushu University Hospital ほか 20 施設 | 2015-05-20 – 2021-12-13 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 72 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-atezolizumab-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622594601 | テセントリク点滴静注１２００ｍｇ １，２００ｍｇ２０ｍＬ | 有効 |
| 629900601 | テセントリク点滴静注８４０ｍｇ １４ｍＬ | 有効 |

<!-- licenses:end -->

上表の品目は単一成分製剤です。承認適応症（添付文書の効能又は効果）はクイック概要に記載しています。

<!-- review:begin jp-lic-20261201s-atezolizumab-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「いずれも単一成分製剤で、有効な承認です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-atezolizumab-1 -->

<!-- review:begin jp-lic-20261201n-atezolizumab-3 -->

> **確認による訂正（2026-12-01）**：元の記載は「承認適応症の文言は、今回の情報では確認できていません。」でした。訂正：本薬の添付文書には効能又は効果があり、クイック概要の既存適応症に記載しました（jp-lic-20261201n-atezolizumab-1）。「承認適応症の文言は、今回の情報では確認できていません。」は本サイトのデータに適応症の欄がないことを前提にした記述でした（2026-12-01 確認）。出典：[添付文書（効能又は効果）：テセントリク点滴静注840mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00068280、2026年9月 改訂（第15版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00068280)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-atezolizumab-3 -->

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 免疫療法（免疫チェックポイント阻害薬、抗 PD-L1 抗体） |

骨髄抑制リスク、催吐性、モニタリング項目、取り扱い防護については、添付文書の警告および注意事項を参照してください。

<!-- review:begin jp-lf-20261225-atezolizumab-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Atezolizumab のデータには医薬品コードが 2 件あり、うち有効が 2 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 注１２００ｍｇ １，２００ｍｇ２０ｍＬ | 1 |
| 規格・剤形 | 注８４０ｍｇ １４ｍＬ | 1 |
| 単剤／配合剤 | 単剤 | 2 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 2 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-atezolizumab-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：75 件の相互作用が登録されています。
  - **Major**：アダリムマブ、バリシチニブ、BCG 生菌ワクチン（Bacillus Calmette-Guérin）
  - **Moderate（主なもの）**：副腎皮質ステロイド（ヒドロコルチゾン、プレドニゾロン、デキサメタゾンなど）、アザチオプリン、アレムツズマブ、アナキンラ、炭疽ワクチン、破傷風トキソイド

警告・禁忌については、添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
子宮靭帯腺癌を直接検討した臨床試験・文献が一件もなく、エビデンスはモデル予測のみ（L5）です。現時点では開発や適応拡大の判断材料が不足しています。

**進める場合に必要なもの：**
- 子宮靭帯腺癌での PD-L1 発現状況を示す前臨床・病理学的データ
- 類縁疾患（子宮頸部腺癌など）の試験結果に基づく、本疾患への外挿可能性の評価
- 添付文書（PMDA）にもとづく警告・禁忌の整理と安全性評価
- 詳細な作用機序データの補完
- 投与経路や剤形の適合性の確認

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Tecentriq (atezolizumab) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6fa682c9-a312-4932-9831-f286908660ee) |
| 2026-12-01 | 「いずれも単一成分製剤で、有効な承認です。」→上表の品目は単一成分製剤です。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：ナレッジグラフ上で記録されている関係：移行上皮癌（承認適応症→切除不能な進行・再発の非小細胞肺癌、PD-L1陽性の非小細胞肺癌における術後補助療法、進展… | 訂正 | [添付文書（効能又は効果）：テセントリク点滴静注840mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00068280、2026年9月 改訂（第15版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00068280)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：ナレッジグラフ上で記録されている関係：移行上皮癌（承認適応症→非小細胞肺癌、小細胞肺癌、肝細胞癌、乳癌などの悪性腫瘍 | 訂正 | [添付文書（効能又は効果）：テセントリク点滴静注840mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00068280、2026年9月 改訂（第15版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00068280)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 正文：「承認適応症の文言は、今回の情報では確認できていません。」→「承認適応症（添付文書の効能又は効果）はクイック概要に記載して」 | 訂正 | [添付文書（効能又は効果）：テセントリク点滴静注840mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00068280、2026年9月 改訂（第15版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00068280)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 2 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 12 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：テセントリク

**販売名（規格別）**：テセントリク点滴静注1200mg 1,200mg20mL、テセントリク点滴静注840mg 14mL
<!-- brand-names:end -->

