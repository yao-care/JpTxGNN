---
layout: default
title: Carboplatin
parent: モデル予測のみ
nav_order: 76
evidence_level: L5
indication_count: 9
monitor_inn: "carboplatin"
predicted_indications: ["rectum mucinous adenocarcinoma", "colon mucinous adenocarcinoma", "adult germ cell tumor", "cervical mucinous adenocarcinoma", "gallbladder mucinous adenocarcinoma", "endometrial mucinous adenocarcinoma", "villoglandular endometrial endometrioid adenocarcinoma", "endometrial mixed adenocarcinoma", "extrahepatic bile duct mucinous adenocarcinoma"]
last_modified_at: 2026-12-01
description: "Carboplatin：予測新適応症は直腸粘液腺癌 (rectum mucinous adenocarcinoma)（エビデンスレベル L5）。薬価基準の品目：20 件以上"
---

# Carboplatin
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

## カルボプラチン：白金系抗悪性腫瘍薬 → 直腸粘液腺癌 (rectum mucinous adenocarcinoma)
{: .text-alpha }

## 一言要約

カルボプラチンは、DNA 架橋によって腫瘍細胞の増殖を抑える白金系の抗悪性腫瘍薬です。
TxGNN モデルは**直腸粘液腺癌 (rectum mucinous adenocarcinoma)** に有効な可能性を予測しています（スコア 0.9928）。
ただし、この疾患を直接検討した臨床試験や文献は、今回まとめたデータには含まれておらず、エビデンスはモデル予測のみ（L5）です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 頭頸部癌、肺小細胞癌、睾丸腫瘍、卵巣癌、子宮頸癌、悪性リンパ腫、非小細胞肺癌、乳癌、子宮体癌／小児悪性固形腫瘍（神経芽腫・網膜芽腫・肝芽腫・中枢神経系胚細胞腫瘍、再発又は難治性のユーイング肉腫ファミリー腫瘍・腎芽腫）に対する他の抗悪性腫瘍剤との併用療法 |
| 予測新規適応症 | 直腸粘液腺癌 (rectum mucinous adenocarcinoma) |
| TxGNN 予測スコア | 0.9928 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 18 件以上） |
| 承認番号数 | 20 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-carboplatin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（パラプラチン注射液50mg）の効能又は効果は「頭頸部癌、肺小細胞癌、睾丸腫瘍、卵巣癌、子宮頸癌、悪性リンパ腫、非小細胞肺癌、乳癌、子宮体癌／小児悪性固形腫瘍（神経芽腫・網膜芽腫・肝芽腫・中枢神経系胚細胞腫瘍、再発又は難治性のユーイング肉腫ファミリー腫瘍・腎芽腫）に対する他の抗悪性腫瘍剤との併用療法」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：パラプラチン注射液50mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00052576、2026年7月 改訂（第9版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00052576)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-carboplatin-1 -->

## この予測が妥当である理由

米国 FDA が承認した Carboplatin の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「カルボプラチンは白金系薬剤であり、DNAに結合してDNA架橋を形成する。これらの架橋はDNAの複製及び転写を阻害し、細胞死に至る細胞傷害過程を誘発する。」英語原文："Carboplatin is a platinum-based drug that binds to DNA and forms DNA cross-links. These crosslinks inhibit DNA replication and transcription and trigger cytotoxic processes that lead to cell death."（[DailyMed: Kyxata (carboplatin) prescribing information, AVYXA Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f91c48da-68d1-4aa7-89b8-d84a3e8b629b)、版 2026-11-09、参照日 2026-11-19）。一般に、カルボプラチンは白金系薬剤として DNA 鎖間・鎖内に架橋を作り、細胞の複製を妨げてアポトーシスを誘導します。この細胞傷害作用は、増殖の速い腺癌であれば原理的に働きうると考えられます。

一方で、粘液性の組織型は一般に化学療法への感受性が低いとされています。そのため、機序上は成り立つとしても、実際の効果は未確認です。直腸粘液腺癌でのカルボプラチンの有効性を示す臨床データは、今回のデータにはありません。

## 臨床エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

<!-- review:begin jp-lt-20261225-carboplatin-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Carboplatin を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT01020786](https://clinicaltrials.gov/study/NCT01020786) | A Study in Non-squamous Non Small Cell Lung Cancer in Asian Patients | Phase 4 | Completed | 109 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2009-11 – 2012-06 |
| [NCT01358877](https://clinicaltrials.gov/study/NCT01358877) | A Study of Pertuzumab in Addition to Chemotherapy and Trastuzumab as Adjuvant Therapy in Participants With Human Epidermal Growth Receptor 2 (HER2)-Po… | Phase 3 | Completed | 4804 | Aichi Cancer Center Hospital, Breast Oncology • Chiba Cancer Center • National Cancer Center Hospital East ほか 22 施設 | 2011-11-08 – 2024-11-28 |
| [NCT02477826](https://clinicaltrials.gov/study/NCT02477826) | An Investigational Immuno-therapy Trial of Nivolumab, or Nivolumab Plus Ipilimumab, or Nivolumab Plus Platinum-doublet Chemotherapy, Compared to Plati… | Phase 3 | Completed | 2747 | Local Institution - 0153 • Local Institution - 0152 • Local Institution - 0260 ほか 32 施設 | 2015-08-05 – 2024-10-25 |
| [NCT06966700](https://clinicaltrials.gov/study/NCT06966700) | A Clinical Study of Sacituzumab Tirumotecan (Sac-TMT, MK-2870) in People With Breast Cancer (MK-2870-032) | Phase 3 | Recruiting | 2400 | Nagoya City University Hospital ( Site 2310) • National Hospital Organization Shikoku Cancer Center ( Site 2319) • National Hospital Organization Hokkaido Cancer Center ( Site 2300) ほか 19 施設 | 2025-06-30 – 2034-12-29 |
| [NCT00262847](https://clinicaltrials.gov/study/NCT00262847) | Carboplatin and Paclitaxel With or Without Bevacizumab in Treating Patients With Stage III or Stage IV Ovarian Epithelial, Primary Peritoneal, or Fall… | Phase 3 | Completed | 1873 | Tohoku University School of Medicine • Kure National Hospital • Iwate Medical University School of Medicine ほか 7 施設 | 2005-09 – 2015-04 |
| [NCT03067181](https://clinicaltrials.gov/study/NCT03067181) | Active Surveillance, Bleomycin, Etoposide, Carboplatin or Cisplatin in Treating Pediatric and Adult Patients With Germ Cell Tumors | Phase 3 | Recruiting | 1780 | Tohoku University School of Medicine • Chiba University • Niigata Cancer Centre ほか 14 施設 | 2017-05-25 – 2027-06-30 |
| [NCT03737643](https://clinicaltrials.gov/study/NCT03737643) | Durvalumab Treatment in Combination With Chemotherapy and Bevacizumab, Followed by Maintenance Durvalumab, Bevacizumab and Olaparib Treatment in Advan… | Phase 3 | Active Not Recruiting | 1407 | Research Site | 2019-01-04 – 2026-12-23 |
| [NCT00063999](https://clinicaltrials.gov/study/NCT00063999) | Doxorubicin Hydrochloride, Cisplatin, and Paclitaxel or Carboplatin and Paclitaxel in Treating Patients With Stage III-IV or Recurrent Endometrial Can… | Phase 3 | Completed | 1381 | Tohoku University School of Medicine • Kure National Hospital • Hokkaido University Hospital ほか 12 施設 | 2003-08-25 – 2021-01-05 |
| [NCT03740165](https://clinicaltrials.gov/study/NCT03740165) | Study of Chemotherapy With Pembrolizumab (MK-3475) Followed by Maintenance With Olaparib (MK-7339) for the First-Line Treatment of Women With BRCA Non… | Phase 3 | Completed | 1367 | National Cancer Center Hospital East ( Site 2602) • National Hospital Organization Shikoku Cancer Center ( Site 2601) • Ehime University Hospital ( Site 2600) ほか 13 施設 | 2018-12-18 – 2026-06-16 |
| [NCT01450761](https://clinicaltrials.gov/study/NCT01450761) | Trial in Extensive-Disease Small Cell Lung Cancer (ED-SCLC) Subjects Comparing Ipilimumab Plus Etoposide and Platinum Therapy to Etoposide and Platinu… | Phase 3 | Completed | 1351 | Local Institution | 2011-12-13 – 2017-05-17 |
| [NCT05687266](https://clinicaltrials.gov/study/NCT05687266) | Phase III, Open-label, First-line Study of Dato-DXd in Combination With Durvalumab and Carboplatin for Advanced NSCLC Without Actionable Genomic Alter… | Phase 3 | Active Not Recruiting | 1350 | Research Site | 2022-12-29 – 2027-11-01 |
| [NCT03038100](https://clinicaltrials.gov/study/NCT03038100) | A Study of Atezolizumab Versus Placebo in Combination With Paclitaxel, Carboplatin, and Bevacizumab in Participants With Newly-Diagnosed Stage III or… | Phase 3 | Completed | 1301 | Nagoya University Hospital • National Hospital Organization Shikoku Cancer Center • Ehime University Hospital ほか 19 施設 | 2017-03-08 – 2022-08-12 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 200 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-carboplatin-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620004118 | カルボプラチン点滴静注液５０ｍｇ「サンド」 ５ｍＬ | 有効 |
| 620004120 | カルボプラチン点滴静注液１５０ｍｇ「サンド」 １５ｍＬ | 有効 |
| 620004122 | カルボプラチン点滴静注液４５０ｍｇ「サンド」 ４５ｍＬ | 有効 |
| 620004732 | パラプラチン注射液５０ｍｇ ５ｍＬ | 有効 |
| 620004733 | パラプラチン注射液１５０ｍｇ １５ｍＬ | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

日本では、カルボプラチンの単剤注射剤が複数の製造販売業者から承認されており、市販中です。承認一覧は一部の記録のみの可能性があります。件数と状態はクイック概要と上表のとおりです。個別の品目（医薬品コードと医薬品名・規格名）は上表のとおりです。

<!-- review:begin jp-lic-20261124b-carboplatin-1 -->

> **確認による訂正（2026-11-24）**：元の記載は「個別の承認番号・商品名・剤形の表はサイト側のプログラムが掲載します。」でした。訂正：品目の表は本ページに掲載しています（医薬品マスターのデータからプログラムで作成）。表の番号は医薬品マスターの医薬品コードで、承認番号ではありません。出典：[医薬品マスター（全件ファイル y_ALL20261112.zip）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261124b-carboplatin-1 -->

<!-- review:begin jp-lic-20261201s-carboplatin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「承認一覧は 20 件が有効として記録されていますが、記録が一部のみの可能性があります。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-carboplatin-1 -->

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 従来型細胞毒性薬（白金系アルキル化様薬剤） |
| 骨髄抑制リスク | 高（血小板減少、好中球減少、貧血が用量制限毒性） |
| 催吐性分類 | 中等度（高用量では高度） |
| モニタリング項目 | CBC（分画を含む）、腎機能、肝機能、電解質、聴力・末梢神経症状 |
| 取り扱い防護 | 細胞毒性薬取り扱い規程に従った調製・投与・廃棄が必要 |

添付文書の警告および注意事項も参照してください。

<!-- review:begin jp-lf-20261225-carboplatin-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Carboplatin のデータには医薬品コードが 20 件あり、うち有効が 18 件、薬価基準から削除済みが 2 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 注射液１５０ｍｇ １５ｍＬ | 1 |
| 規格・剤形 | 注液１５０ｍｇ「ＳＷ」 １５ｍＬ | 1 |
| 規格・剤形 | 注射液４５０ｍｇ ４５ｍＬ（選） | 1 |
| 規格・剤形 | 注液５０ｍｇ「サンド」 ５ｍＬ | 1 |
| 規格・剤形 | 注液１５０ｍｇ「サンド」 １５ｍＬ | 1 |
| 規格・剤形 | 注液１５０ｍｇ「ＮＫ」 １５ｍＬ | 1 |
| 規格・剤形 | 注液４５０ｍｇ「サンド」 ４５ｍＬ | 1 |
| 規格・剤形 | 注液４５０ｍｇ「ＮＫ」 ４５ｍＬ | 1 |
| 規格・剤形 | ほか 10 種類 | 10 |
| 単剤／配合剤 | 単剤 | 18 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 18 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-carboplatin-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：今回のデータでは 100 件の相互作用が記録されています。主なものは次のとおりです。
  - 中等度：プロトンポンプ阻害薬（オメプラゾール、エソメプラゾール、ランソプラゾール、パントプラゾール、ラベプラゾール、デクスランソプラゾール）
  - 中等度：アミノグリコシド系抗菌薬（カナマイシン、ネオマイシン、ストレプトマイシン）
  - 中等度：バンコマイシン
  - 中等度：メトロニダゾール、チニダゾール
  - 中等度：スタチン（ロスバスタチン、シンバスタチン）
  - 軽度：レボフロキサシン

腎毒性・聴器毒性を持つ薬剤との併用には、特に注意が必要です。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 直腸粘液腺癌を直接検討した臨床試験・文献がなく、根拠はモデル予測（L5）にとどまります。
- 粘液性組織型は化学療法感受性が低い傾向があり、有効性を裏付ける情報が不足しています。

**進める場合に必要なもの：**
- 直腸粘液腺癌、または粘液性大腸腺癌でのカルボプラチン使用に関する臨床・前臨床データの収集
- 添付文書の警告・禁忌の確認（今回のデータでは未取得）
- 詳細な作用機序データの整備
- 既存の標準治療に対する位置づけの検討と、対象集団の安全性モニタリング計画の策定

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Kyxata (carboplatin) prescribing information, AVYXA Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f91c48da-68d1-4aa7-89b8-d84a3e8b629b) |
| 2026-11-24 | 訂正：品目の表は本ページに掲載済み | 訂正 | [医薬品マスター（全件ファイル y_ALL20261112.zip）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 「承認一覧は 20 件が有効として記録されていますが、記録が一部のみの可能性が…」→承認一覧は一部の記録のみの可能性があります。件数と状態はクイック概要と上表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→頭頸部癌、肺小細胞癌、睾丸腫瘍、卵巣癌、子宮頸癌、悪性リンパ腫、非小細胞肺癌、乳癌、子宮体… | 訂正 | [添付文書（効能又は効果）：パラプラチン注射液50mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00052576、2026年7月 改訂（第9版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00052576)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 18 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 12 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：パラプラチン

**販売名（規格別）**：カルボプラチン150mg15mL注射液、カルボプラチン450mg45mL注射液、カルボプラチン注射液150mg 15mL、カルボプラチン注射液450mg 45mL、カルボプラチン注射液50mg 5mL、カルボプラチン点滴静注液150mg 15mL、カルボプラチン点滴静注液450mg 45mL、カルボプラチン点滴静注液50mg 5mL、パラプラチン注射液150mg 15mL、パラプラチン注射液450mg 45mL、パラプラチン注射液50mg 5mL
<!-- brand-names:end -->

