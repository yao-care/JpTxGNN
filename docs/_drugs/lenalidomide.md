---
layout: default
title: Lenalidomide
parent: 高エビデンスレベル
nav_order: 179
evidence_level: L2
indication_count: 4
last_modified_at: 2026-11-24
description: "Lenalidomide：予測新適応症は骨髄性白血病 (Myeloid Leukemia)（エビデンスレベル L2）。既存適応症：多発性骨髄腫、骨髄異形成症候群（5番染色体長腕部欠失）"
monitor_inn: "Lenalidomide"
predicted_indications: ["myeloid leukemia", "refractory cytopenia of childhood", "aregenerative anemia", "severe congenital hypochromic anemia with ringed sideroblasts"]
---

# Lenalidomide
{: .fs-9 }

エビデンスレベル: **L2** | 予測適応症: **4** 件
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

## レナリドミド：多発性骨髄腫・5番染色体長腕部欠失を伴う骨髄異形成症候群から骨髄性白血病へ
{: .text-alpha }

## 一言要約

レナリドミドは免疫調節薬で、元々多発性骨髄腫と 5q 欠失を伴う骨髄異形成症候群 (MDS) の治療に使用されていました。
TxGNN モデルは**骨髄性白血病 (Myeloid Leukemia)** に有効である可能性を予測しており、現在 **45 件の臨床試験**と **18 編の文献**がこの方向性に関連しています。ただし、文献の多くは総説で、ランダム化比較試験による確証はまだありません。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 多発性骨髄腫、骨髄異形成症候群（5番染色体長腕部欠失） |
| 予測新規適応症 | 骨髄性白血病 (Myeloid Leukemia) |
| TxGNN 予測スコア | 0.9949 |
| エビデンスレベル | L2 |
| 日本市販状況 | 販売中（有効な承認 14 件／全 14 件） |
| 承認番号数 | 14 件（有効 14 件） |
| 推奨決定 | Proceed with Guardrails |

## この予測が妥当である理由

レナリドミドはサリドマイド誘導体で、セレブロン (CRL4-CRBN E3 ユビキチンリガーゼ) に結合し、IKZF1/IKZF3 や CSNK1A1 の分解を促します。さらに NK 細胞・T 細胞の免疫調節作用と TNF-α 阻害作用を持ちます。米国 FDA が承認した Lenalidomide の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「レナリドミドは、免疫調節作用、血管新生阻害作用及び抗腫瘍作用を有するサリドマイドの類似体である。レナリドミドの細胞における作用は、カリン・リングE3ユビキチンリガーゼ酵素複合体の構成要素であるその標的セレブロンを介して発現する。」英語原文："Lenalidomide is an analogue of thalidomide with immunomodulatory, antiangiogenic, and antineoplastic properties. Cellular activities of lenalidomide are mediated through its target cereblon, a component of a cullin ring E3 ubiquitin ligase enzyme complex."（[DailyMed: Revlimid (lenalidomide) prescribing information, Celgene Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5fa97bf5-28a2-48f1-8955-f56012d296be)、版 2023-03-24、参照日 2026-11-19）。

既存適応症の 5q 欠失 MDS は、骨髄系の腫瘍性疾患で、急性骨髄性白血病 (AML) へ移行することがあります。骨髄性白血病は MDS と病態が近く、del(5q) 細胞では CSNK1A1 の片アレル欠失により、レナリドミドによる分解に特に感受性が高まります。この点は、5q 異常を伴う AML でも機序的に適用できる可能性を示します。

実際に、AML や高リスク MDS を対象に、アザシチジンや従来の化学療法との併用、寛解後の維持療法、移植後の維持療法など、多くの試験が行われています。

## 臨床試験エビデンス

関連性の高い試験のうち、主要なものを示します（登録は全 45 件）。

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT00360672](https://clinicaltrials.gov/study/NCT00360672) | Phase 2 | 完了 | 27 | 再発・難治性 AML または 5 番染色体異常を伴う高リスク MDS でのレナリドミド |
| [NCT02126553](https://clinicaltrials.gov/study/NCT02126553) | Phase 2 | 完了 | 29 | 寛解期の高リスク AML に対するレナリドミド維持療法 |
| [NCT00831766](https://clinicaltrials.gov/study/NCT00831766) | Phase 1/2 | 完了 | 51 | イダルビシン＋シタラビンに続くレナリドミド（MDS RAEB-2 または未治療 AML） |
| [NCT00352001](https://clinicaltrials.gov/study/NCT00352001) | Phase 1/2 | 完了 | 37 | 進行 MDS でのレナリドミド＋アザシチジン |
| [NCT01681537](https://clinicaltrials.gov/study/NCT01681537) | Phase 1 | 完了 | 36 | AML の再導入療法における MEC 化学療法＋レナリドミド |
| [NCT01629082](https://clinicaltrials.gov/study/NCT01629082) | Phase 1 | 完了 | 4 | 高リスク MDS・AML でのクロファラビン後レナリドミド（症例数少） |
| [NCT01358734](https://clinicaltrials.gov/study/NCT01358734) | Phase 2 | 完了 | 88 | 高齢の新規診断 AML でのレナリドミド、アザシチジン逐次併用、アザシチジン単独の比較 |
| [NCT01038635](https://clinicaltrials.gov/study/NCT01038635) | Phase 1/2 | 完了 | 94 | 高リスク MDS・AML でのアザシチジン＋レナリドミド |
| [NCT00352365](https://clinicaltrials.gov/study/NCT00352365) | Phase 2 | 完了 | 41 | 化学療法を希望しない 60 歳以上の del(5q) AML での単剤 |
| [NCT04490707](https://clinicaltrials.gov/study/NCT04490707) | Phase 3 | 不明 | 60 | 高齢または不適格 AML での MRD に基づくアザシチジン＋レナリドミド維持療法 |

## 文献エビデンス

優先度の高い文献を示します。ランダム化比較試験はなく、総説と基礎研究が中心です。

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [32899586](https://pubmed.ncbi.nlm.nih.gov/32899586/) | 2020 | Review | Cancers | 免疫調節薬は多発性骨髄腫や MDS に加え、AML への応用も検討されている |
| [23316859](https://pubmed.ncbi.nlm.nih.gov/23316859/) | 2013 | Review | Expert Opin Investig Drugs | レナリドミドは del(5q) 低リスク MDS で承認済みで、高リスク MDS と AML でも試験が行われている |
| [39881283](https://pubmed.ncbi.nlm.nih.gov/39881283/) | 2025 | 基礎研究 | Cell Mol Biol Lett | KDM5C がセレブロンを安定化し、AML 細胞のレナリドミド感受性を高める |
| [37288607](https://pubmed.ncbi.nlm.nih.gov/37288607/) | 2023 | Review | Am J Hematol | MDS の診断、リスク分類、治療の最新総説 |
| [29795386](https://pubmed.ncbi.nlm.nih.gov/29795386/) | 2018 | Review | Blood Cancer J | MDS の現行治療アルゴリズム |
| [24656536](https://pubmed.ncbi.nlm.nih.gov/24656536/) | 2014 | Review | Lancet | MDS の病態と治療の概説 |
| [17488990](https://pubmed.ncbi.nlm.nih.gov/17488990/) | 2007 | Review | J Clin Oncol | 高齢者の AML・MDS では治験的治療が望ましい |

<!-- review:begin jp-lt-20261225-lenalidomide-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Lenalidomide を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT03416374](https://clinicaltrials.gov/study/NCT03416374) | A Study to Evaluate the Efficacy and Safety of Ixazomib in Combination With Lenalidomide and Dexamethasone in Patients With Relapsed and/or Refractory… | Phase 4 | Completed | 45 | Kameda Medical Center • The Jikei University Kashiwa Hospital • Ogaki Municipal Hospital ほか 20 施設 | 2018-02-18 – 2021-05-28 |
| [NCT05552222](https://clinicaltrials.gov/study/NCT05552222) | A Study of Teclistamab in Combination With Daratumumab and Lenalidomide (Tec-DR) and Talquetamab in Combination With Daratumumab and Lenalidomide (Tal… | Phase 3 | Recruiting | 1590 | Juntendo University Hospital • Chiba Cancer Center • Kameda Medical Center ほか 18 施設 | 2022-10-25 – 2033-10-28 |
| [NCT05827016](https://clinicaltrials.gov/study/NCT05827016) | A Study to Compare Iberdomide Maintenance Versus Lenalidomide Maintenance Therapy Following Autologous Stem Cell Transplant in Participants With Newly… | Phase 3 | Active Not Recruiting | 1230 | Local Institution - 0106 • Local Institution - 0197 • Local Institution - 0198 ほか 19 施設 | 2023-06-22 – 2036-01-01 |
| [NCT06191744](https://clinicaltrials.gov/study/NCT06191744) | Study of Subcutaneous Epcoritamab in Combination With Intravenous Rituximab and Oral Lenalidomide (R2) to Assess Adverse Events and Change in Disease… | Phase 3 | Active Not Recruiting | 1095 | Fujita Health University Hospital /ID# 264679 • Matsuyama Red Cross Hospital /ID# 266426 • University of Fukui Hospital /ID# 265680 ほか 18 施設 | 2024-02-05 – 2037-11 |
| [NCT05623020](https://clinicaltrials.gov/study/NCT05623020) | A Study to Learn About the Effects of the Combination of Elranatamab, Daratumumab and Lenalidomide Compared With Daratumumab, Bortezomib, Lenalidomide… | Phase 3 | Recruiting | 1060 | University of Fukui Hospital • Gunma University Hospital • Iwate Medical University Hospital ほか 7 施設 | 2022-11-10 – 2033-10-03 |
| [NCT01476787](https://clinicaltrials.gov/study/NCT01476787) | Combined Rituximab and Lenalidomide Treatment for Untreated Patients With Follicular Lymphoma | Phase 3 | Completed | 1030 | Local Institution - 40722 • Local Institution - 40222 • Local Institution - 41122 ほか 7 施設 | 2011-12-29 – 2024-04-30 |
| [NCT07665450](https://clinicaltrials.gov/study/NCT07665450) | A Study of Ramantamig Plus Daratumumab Versus Daratumumab, Bortezomib, Lenalidomide, and Dexamethasone (DVRd) or Daratumumab, Lenalidomide, and Dexame… | Phase 3 | Recruiting | 1000 | Chiba Cancer Center • Kameda Medical Center • National Hospital Organization Mito Medical Center ほか 3 施設 | 2026-09-09 – 2035-02-02 |
| [NCT07903272](https://clinicaltrials.gov/study/NCT07903272) | A Trial Comparing Ramantamig and Daratumumab (Ramantamig-D) Versus Daratumumab, Bortezomib, Lenalidomide, and Dexamethasone in Participants With Newly… | Phase 3 | Recruiting | 1000 | University Hospital Kyoto Prefectural University of Medicine • Japanese Red Cross Medical Center • The Cancer Institute Hospital of JFCR ほか 2 施設 | 2026-12-21 – 2037-01-11 |
| [NCT04824092](https://clinicaltrials.gov/study/NCT04824092) | Tafasitamab + Lenalidomide + R-CHOP Versus R-CHOP in Newly Diagnosed High-intermediate and High Risk DLBCL Patients | Phase 3 | Active Not Recruiting | 899 | MorphoSys Research Site | 2021-05-11 – 2027-11-01 |
| [NCT05317416](https://clinicaltrials.gov/study/NCT05317416) | Study With Elranatamab Versus Lenalidomide in Patients With Newly Diagnosed Multiple Myeloma After Transplant | Phase 3 | Active Not Recruiting | 854 | Nagoya City University Hospital • Gunma University Hospital • Kobe City Medical Center General Hospital ほか 11 施設 | 2022-03-25 – 2029-10-31 |
| [NCT05100862](https://clinicaltrials.gov/study/NCT05100862) | A Study of Zanubrutinib Plus Anti-CD20 Versus Lenalidomide Plus Rituximab in Participants With Relapsed/Refractory Follicular or Marginal Zone Lymphom… | Phase 3 | Active Not Recruiting | 799 | Matsuyama Red Cross Hospital • Hiroshima Red Cross Hospital and Atomic Bomb Survivors Hospital • National Hospital Organization Hokkaido Cancer Center ほか 10 施設 | 2022-03-10 – 2030-06 |
| [NCT05257083](https://clinicaltrials.gov/study/NCT05257083) | A Study of Daratumumab, Bortezomib, Lenalidomide and Dexamethasone (DVRd) Followed by Ciltacabtagene Autoleucel Versus Daratumumab, Bortezomib, Lenali… | Phase 3 | Active Not Recruiting | 759 | Juntendo University Hospital • Kyushu University Hospital - Hematology/Oncology • Hokkaido University Hospital-Department of Hematology ほか 8 施設 | 2023-10-10 – 2040-08 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 56 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-lenalidomide-1 -->

## 日本市販情報

日本の承認にはジェネリックも含まれ（件数と状態はクイック概要と下表を参照）、現在販売されています。主なものを示します。

<!-- review:begin jp-lic-20261124c-lenalidomide-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本の承認はジェネリックを含め 12 件あり、そのすべてが有効で、」でした。訂正：医薬品マスター（薬価基準収載品目）の 2026-11-12 全件ファイルでは、レナリドミドの品目（レブラミドカプセル、レナリドミドカプセル各社、（選）コードを含む）はいずれも収載中（有効）です。件数はクイック概要と上表の説明に記載しています。 2026-12-01 更新：件数・状態を書き込んだ記載を除き、最新の件数と状態はクイック概要と日本市販情報の表に記載しています。出典：[医薬品マスター（全件ファイル y_ALL20261112.zip）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261124c-lenalidomide-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 621927401 | レブラミドカプセル５ｍｇ | 有効 |
| 622456401 | レブラミドカプセル２．５ｍｇ | 有効 |
| 622940201 | レナリドミドカプセル２．５ｍｇ「サワイ」 | 有効 |
| 622953601 | レナリドミドカプセル５ｍｇ「ＢＭＳＨ」 | 有効 |
| 622978001 | レナリドミドカプセル５ｍｇ「トーワ」 | 有効 |

上表はデータ上の 14 件のうち 5 件です。

<!-- licenses:end -->

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 免疫調節薬（セレブロン調節薬）。従来型の細胞毒性薬ではなく、抗悪性腫瘍薬に分類 |
| 骨髄抑制リスク | 高（知識グラフ上の禁忌関連として血小板減少、好中球減少、無顆粒球症が挙げられている） |
| モニタリング項目 | CBC（分画含む）、腎機能、血栓塞栓症の徴候 |
| 取り扱い防護 | 添付文書の警告および注意事項を参照してください |

<!-- review:begin jp-lf-20261225-lenalidomide-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Lenalidomide のデータには医薬品コードが 14 件あり、うち有効が 14 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | カプセル２．５ｍｇ「トーワ」 | 1 |
| 規格・剤形 | カプセル５ｍｇ「ＦＮＫ」 | 1 |
| 規格・剤形 | カプセル２．５ｍｇ「サワイ」 | 1 |
| 規格・剤形 | カプセル５ｍｇ「Ｆ」 | 1 |
| 規格・剤形 | カプセル５ｍｇ「ＢＭＳＨ」 | 1 |
| 規格・剤形 | カプセル２．５ｍｇ「Ｆ」 | 1 |
| 規格・剤形 | カプセル５ｍｇ | 1 |
| 規格・剤形 | カプセル２．５ｍｇ | 1 |
| 規格・剤形 | ほか 6 種類 | 6 |
| 単剤／配合剤 | 単剤 | 14 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 14 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-lenalidomide-1 -->

## 安全性に関する考慮事項

- **禁忌関連（知識グラフ上の情報、添付文書の記載ではありません）**：血小板減少、好中球減少、無顆粒球症、肺塞栓症、腎機能障害、がん、胎児性腫瘍
- **薬物相互作用（重要度 Major）**：ロスバスタチン、シンバスタチン
- **薬物相互作用（重要度 Moderate）**：エリグルスタット、ナルトレキソン
- 相互作用は合計 100 件が確認されており、上記は重要度が判明しているものです。

添付文書に基づく警告・禁忌は今回のデータに含まれていないため、添付文書を参照してください。

## 結論と次のステップ

**決定：Proceed with Guardrails**

**理由：**
- AML・高リスク MDS を対象に、完了済みの Phase 2 試験が複数あり、機序的にも整合します。ただし、確証的な Phase 3 試験の結果はなく、各試験の規模も小さいです。

<!-- review:begin jp-lic-20261106-lenalidomide-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「ただし、確証的な Phase 3 試験の結果はなく、各試験の規模も小さいです。／日本の承認は全件が取消済みで、添付文書の警告・禁忌データも欠けているため、安全性面のガードレールが必要です。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-lenalidomide-1 -->

**進める場合に必要なもの：**
- PMDA の添付文書（警告・禁忌）の取得と安全性スクリーニング
- 詳細な作用機序データ（MOA）の補完
- Phase 2 試験の有効性結果（寛解率、生存期間）の精査
- 骨髄抑制、血栓塞栓症、催奇形性（胎児毒性）に対するモニタリング計画

<!-- review:begin jp-lic-20261106-lenalidomide-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「骨髄抑制、血栓塞栓症、催奇形性（胎児毒性）に対するモニタリング計画／日本での承認取消の経緯の確認と、供給体制の確認」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-lenalidomide-2 -->

### 補足：他の予測適応症

| 順位 | 予測疾患 | スコア | エビデンス | 推奨 |
|------|---------|--------|-----------|------|
| 3 | 小児不応性血球減少症 | 0.9935 | L5 | Hold |
| 4 | 無再生性貧血 | 0.9932 | L5 | Research Question |
| 5 | 重症先天性低色素性貧血（環状鉄芽球を伴う） | 0.9928 | L5 | Hold |

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本の承認は全件が取消済みで、添付文書の警告・禁忌データも欠けているため、安全性面のガードレールが必要です」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「日本での承認取消の経緯の確認と、供給体制の確認」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Revlimid (lenalidomide) prescribing information, Celgene Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5fa97bf5-28a2-48f1-8955-f56012d296be) |
| 2026-12-01 | 訂正：承認の件数を医薬品マスターの収載状況に合わせました | 訂正（2026-12-01 改訂、旧版は記録に保存） | [医薬品マスター（全件ファイル y_ALL20261112.zip）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 14 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 12 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：レブラミド

**販売名（規格別）**：レナリドミドカプセル2.5mg、レナリドミドカプセル5mg、レブラミドカプセル2.5mg、レブラミドカプセル5mg
<!-- brand-names:end -->

