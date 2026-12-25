---
layout: default
title: Gefitinib
parent: モデル予測のみ
nav_order: 145
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Gefitinib：予測新適応症は歯肉線維腫症 (fibromatosis, gingival)（エビデンスレベル L5）。既存適応症：非小細胞肺癌（EGFR 遺伝子変異陽性）"
monitor_inn: "Gefitinib"
predicted_indications: ["fibromatosis, gingival", "fibroma of lung", "inclusion body myopathy with early-onset Paget disease with or without frontotemporal dementia", "hamartoma of lung", "lung benign neoplasm", "Leukomelanoderma-infantilism-intellectual disability-hypodontia-hypotrichosis syndrome", "lung germ cell tumor", "pulmonary sulcus neoplasm", "junctional epidermolysis bullosa"]
---

# Gefitinib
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

## ゲフィチニブ：非小細胞肺癌から歯肉線維腫症へ
{: .text-alpha }

## 一言要約

ゲフィチニブは EGFR チロシンキナーゼ阻害薬で、元々 EGFR 遺伝子変異陽性の非小細胞肺癌の治療に使用されていました。
TxGNN モデルは**歯肉線維腫症 (fibromatosis, gingival)** に有効である可能性を予測していますが、この疾患に対する臨床試験・文献は**ありません**（モデル予測のみ）。
なお、予測上位 10 件のうち、ある程度の文献が得られたのは肺癌関連の疾患に限られ、いずれも間接的な根拠にとどまります。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 非小細胞肺癌（EGFR 遺伝子変異陽性） |
| 予測新規適応症 | 歯肉線維腫症 (fibromatosis, gingival) |
| TxGNN 予測スコア | 0.9989 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 7 件／全 9 件） |
| 承認番号数 | 9 件（有効 7 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Gefitinib の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「上皮成長因子受容体（EGFR）は正常細胞及びがん細胞の両方の細胞表面に発現しており、細胞の増殖及び分裂の過程に関与している。NSCLC細胞内のある種のEGFR活性化変異（エクソン19欠失又はエクソン21点変異L858R）は、腫瘍細胞増殖の促進、アポトーシスの阻止、血管新生因子の産生増加及び転移過程の促進に寄与することが確認されている。[…] ゲフィチニブは、野生型及びある種の活性化変異型EGFRのキナーゼ活性を可逆的に阻害し、受容体に関連するチロシン残基の自己リン酸化を阻止することにより、さらに下流のシグナル伝達を阻害し、EGFR依存性の増殖を阻止する。」英語原文："The epidermal growth factor receptor (EGFR) is expressed on the cell surface of both normal and cancer cells and plays a role in the processes of cell growth and proliferation. Some EGFR activating mutations (exon 19 deletion or exon 21 point mutation L858R) within NSCLC cells have been identified as contributing to the promotion of tumor cell growth, blocking of apoptosis, increasing the production of angiogenic factors and facilitating the processes of metastasis. […] Gefitinib reversibly inhibits the kinase activity of wild-type and certain activating mutations of EGFR, preventing autophosphorylation of tyrosine residues associated with the receptor, thereby inhibiting further downstream signaling and blocking EGFR-dependent proliferation."（[DailyMed: Iressa (gefitinib) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=827d60e8-7e07-41b7-c28b-49ef1c4a5a41)、版 2023-02-28、参照日 2026-11-19）。既知の情報によると、ゲフィチニブは受容体型チロシンキナーゼ阻害薬に分類される抗悪性腫瘍薬で、EGFR 遺伝子変異陽性の非小細胞肺癌での有効性が確立されています。EGFR のチロシンキナーゼ経路を阻害することで、細胞増殖シグナルを抑えると考えられます。

歯肉線維腫症は線維芽細胞の過剰な増殖を特徴とする疾患です。EGFR シグナルの阻害が線維芽細胞の増殖を理論上抑える可能性はありますが、これは推測の域を出ません。臨床試験も文献もなく、根拠は TxGNN の予測のみです。既存適応症（肺癌）との類似性についても、現時点では評価できていません。

## 臨床試験エビデンス

現在、歯肉線維腫症に関連する臨床試験の登録はありません。

## 文献エビデンス

現在、歯肉線維腫症に関連する文献はありません。

参考として、予測 2〜10 位の疾患でも、直接的な臨床エビデンスは得られていません。

| 順位 | 予測疾患 | エビデンスレベル | 状況 |
|------|---------|----------------|------|
| 2 | 肺線維腫 | L5 | 試験・文献なし |
| 3 | VCP 関連封入体ミオパチー（Paget 病・前頭側頭型認知症を伴う） | L5 | EGFR との関連性は不明 |
| 4 | 肺過誤腫 | L5 | 試験・文献なし |
| 5 | 肺門部肺癌 | L4 | 症例報告 1 件（[22688581](https://pubmed.ncbi.nlm.nih.gov/22688581/)、2012 年、ゲフィチニブ著効後の救済手術） |
| 6 | 肺良性腫瘍 | L4 | 文献は悪性の NSCLC が中心で、間接的 |
| 7 | 白斑黒皮症・幼児症・知的障害・歯牙形成不全・乏毛症症候群 | L5 | 文献は皮膚・心臓・肺毒性が中心 |
| 8 | 肺胚細胞腫瘍 | L4 | 関連性の低い第 I 相試験 1 件（[NCT00068497](https://clinicaltrials.gov/study/NCT00068497)、頭頸部癌・NSCLC 対象）と一般的な総説のみ |
| 9 | 肺溝腫瘍 | L4 | 文献は stage III NSCLC の概説など |
| 10 | 接合部型表皮水疱症 | L5 | 試験・文献なし。皮膚毒性から利益は考えにくい |

<!-- review:begin jp-lt-20261225-gefitinib-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Gefitinib を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT00322452](https://clinicaltrials.gov/study/NCT00322452) | First Line IRESSA™ Versus Carboplatin/Paclitaxel in Asia | Phase 3 | Completed | 1329 | Research Site | 2006-03 – 2010-06 |
| [NCT02296125](https://clinicaltrials.gov/study/NCT02296125) | AZD9291 Versus Gefitinib or Erlotinib in Patients With Locally Advanced or Metastatic Non-small Cell Lung Cancer | Phase 3 | Completed | 674 | Research Site | 2014-12-03 – 2025-11-20 |
| [NCT02411448](https://clinicaltrials.gov/study/NCT02411448) | A Study of Ramucirumab (LY3009806) in Combination With Erlotinib in Previously Untreated Participants With EGFR Mutation-Positive Metastatic NSCLC (RE… | Phase 3 | Active Not Recruiting | 545 | Aichi Cancer Center Hospital • National Cancer Center Hospital East • Ehime University Hospital ほか 38 施設 | 2015-05-06 – 2026-12 |
| [NCT02588261](https://clinicaltrials.gov/study/NCT02588261) | A Study of ASP8273 vs. Erlotinib or Gefitinib in First-line Treatment of Patients With Stage IIIB/IV Non-small Cell Lung Cancer Tumors With EGFR Activ… | Phase 3 | Terminated | 530 | Site JP81018 • Site JP81013 • Site JP81014 ほか 18 施設 | 2016-02-11 – 2017-12-21 |
| [NCT00252707](https://clinicaltrials.gov/study/NCT00252707) | Iressa 2nd Line Phase III Study in Japan | Phase 3 | Completed | 484 | Research Site | 2003-09 – 2006-11 |
| [NCT01774721](https://clinicaltrials.gov/study/NCT01774721) | ARCHER1050: A Study of Dacomitinib vs. Gefitinib in 1st-Line Treatment Of Advanced NSCLC. | Phase 3 | Completed | 452 | Hokkaido • Kashiwa • Matsuyama ほか 6 施設 | 2013-05-09 – 2022-01-27 |
| [NCT01544179](https://clinicaltrials.gov/study/NCT01544179) | A Study of IRESSA Treatment Beyond Progression in Addition to Chemotherapy Versus Chemotherapy Alone | Phase 3 | Completed | 265 | Research Site | 2012-03-15 – 2019-11-20 |
| [NCT03944772](https://clinicaltrials.gov/study/NCT03944772) | Phase 2 Platform Study in Patients With Advanced Non-Small Lung Cancer Who Progressed on First-Line Osimertinib Therapy (ORCHARD) | Phase 2 | Active Not Recruiting | 247 | Research Site | 2019-06-25 – 2025-05-06 |
| [NCT01469000](https://clinicaltrials.gov/study/NCT01469000) | A Study of Pemetrexed and Gefitinib Versus Gefitinib in Non-Small Cell Lung Cancer (NSCLC) | Phase 2 | Completed | 195 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2012-02 – 2017-11 |
| [NCT01610336](https://clinicaltrials.gov/study/NCT01610336) | A Safety and Efficacy Study of INC280 and Gefitinib in Patients With EGFR Mutated, c-MET-amplified NSCLC Who Have Progressed After EGFRi Treatment | Phase 2 | Completed | 161 | Novartis Investigative Site | 2012-04-05 – 2020-05-27 |
| [NCT02088112](https://clinicaltrials.gov/study/NCT02088112) | MEDI4736 (Anti PD-L1) Combined With Gefitinib in Subjects With Non-Small Cell Lung Cancer(NSCLC). | Phase 1 | Completed | 56 | Research Site | 2014-03-24 – 2021-03-09 |
| [NCT03599518](https://clinicaltrials.gov/study/NCT03599518) | DS-1205c With Gefitinib for Metastatic or Unresectable Epidermal Growth Factor Receptor (EGFR)-Mutant Non-Small Cell Lung Cancer | Phase 1 | Terminated | 20 | Aichi Cancer Center • National Cancer Center Hospital East • Kindai University Hospital ほか 5 施設 | 2018-09-21 – 2020-06-29 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 14 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-gefitinib-1 -->

## 日本市販情報

日本では販売されており、承認には有効なものと薬価基準から削除済みのものがあります（件数はクイック概要を参照）。

<!-- review:begin jp-lic-20261117-gefitinib-1 -->

> **確認による訂正（2026-11-17）**：元の記載は「日本では販売されており、承認 9 件のうち 9 件が有効です。」でした。訂正：医薬品マスター（薬価基準収載品目）の 2026-11-12 全件ファイルでは、次の承認が経過措置期間満了などにより薬価基準から削除されています（622672301（廃止年月日 2026-03-31）、622679101（廃止年月日 2026-03-31））。薬価基準からの削除は承認の取消しを意味するものではなく、承認状況はこのデータでは確認できません。出典：[医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx)。

<!-- review:end jp-lic-20261117-gefitinib-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 610462027 | イレッサ錠２５０ ２５０ｍｇ | 有効 |
| 670462027 | イレッサ錠２５０ ２５０ｍｇ（選） | 有効 |
| 622679701 | ゲフィチニブ錠２５０ｍｇ「サワイ」 | 有効 |
| 622684501 | ゲフィチニブ錠２５０ｍｇ「ＪＧ」 | 有効 |
| 622672301 | ゲフィチニブ錠２５０ｍｇ「ＮＫ」 | 薬価削除（2026-03-31） |

上表はデータ上の 9 件のうち 5 件です。

<!-- licenses:end -->

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 分子標的薬（EGFR チロシンキナーゼ阻害薬） |
| 骨髄抑制リスク | 添付文書の警告および注意事項を参照してください |
| 催吐性分類 | 添付文書の警告および注意事項を参照してください |
| モニタリング項目 | 肝機能、呼吸器症状（間質性肺疾患の兆候）、皮膚症状。QT 延長に関する報告もあります |
| 取り扱い防護 | 添付文書および施設の抗悪性腫瘍薬取り扱い規程に従ってください |

<!-- review:begin jp-lf-20261225-gefitinib-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Gefitinib のデータには医薬品コードが 9 件あり、うち有効が 7 件、薬価基準から削除済みが 2 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠２５０ｍｇ「サワイ」 | 1 |
| 規格・剤形 | 錠２５０ ２５０ｍｇ | 1 |
| 規格・剤形 | 錠２５０ｍｇ「ＪＧ」 | 1 |
| 規格・剤形 | 錠２５０ ２５０ｍｇ（選） | 1 |
| 規格・剤形 | 錠２５０ｍｇ「ＤＳＥＰ」 | 1 |
| 規格・剤形 | 錠２５０ｍｇ「サンド」 | 1 |
| 規格・剤形 | 錠２５０ｍｇ「日医工」 | 1 |
| 単剤／配合剤 | 単剤 | 7 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 7 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-gefitinib-1 -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連疾患**（添付文書の記載ではありません）：肝疾患、胆嚢疾患、間質性肺疾患、肺線維症、炎症後肺線維症
- **文献で報告されている安全性の論点**：ゲフィチニブによる急性肺臓炎・間質性肺疾患（致死例の症例報告あり）、ざ瘡様皮疹などの皮膚毒性、QT 延長、心筋梗塞の症例報告
- **薬物相互作用**（合計 100 件、中等度の主なもの）：
  - 胃酸抑制薬：ファモチジン、ラニチジン、シメチジン、ニザチジン、オメプラゾール、ランソプラゾール、ラベプラゾール、パントプラゾール、エソメプラゾール、デクスランソプラゾール
  - CYP 関連：クラリスロマイシン、ミコナゾール、クロトリマゾール、アプレピタント、デキサメタゾン
  - その他：ナルトレキソン、トログリタゾン

詳細な警告・禁忌については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 予測 1 位の歯肉線維腫症は、臨床試験・文献がなくモデル予測のみ（L5）で、機序的な裏付けも推測にとどまります。

<!-- review:begin jp-lic-20261106-gefitinib-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「予測 1 位の歯肉線維腫症は、臨床試験・文献がなくモデル予測のみ（L5）で、機序的な裏付けも推測にとどまります。／日本の承認は全て取り消し済みで、添付文書の警告・禁忌情報も未取得です。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-gefitinib-1 -->

**進める場合に必要なもの：**
- 添付文書（PMDA）の警告・禁忌の取得と、安全性スクリーニングの実施
- 詳細な作用機序データ（DrugBank など）の補充
- 歯肉線維腫症における EGFR シグナルの関与を示す前臨床データ（線維芽細胞モデルなど）
- 肝疾患・間質性肺疾患など、知識グラフ上の禁忌関連疾患に対するリスク評価
- 現在の国内供給状況の確認

<!-- review:begin jp-lic-20261106-gefitinib-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「現在の国内供給状況の確認（承認が全て取り消し済みのため）」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-gefitinib-2 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本の承認は全て取り消し済みで、添付文書の警告・禁忌情報も未取得です」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「承認が全て取り消し済みのため」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-17 | 訂正：承認の件数・状態を医薬品マスターの最新収載状況に合わせました | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Iressa (gefitinib) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=827d60e8-7e07-41b7-c28b-49ef1c4a5a41) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 7 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 12 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：イレッサ

**販売名（規格別）**：イレッサ錠250 250mg、ゲフィチニブ錠250mg
<!-- brand-names:end -->

