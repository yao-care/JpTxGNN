---
layout: default
title: Travoprost
parent: モデル予測のみ
nav_order: 322
evidence_level: L5
indication_count: 10
monitor_inn: "travoprost"
predicted_indications: ["visceral calciphylaxis", "arterial thoracic outlet syndrome", "venous thoracic outlet syndrome", "neurogenic thoracic outlet syndrome", "vascular disease", "angiodysplasia of stomach", "blue toe syndrome", "lymphangiectasis", "idiopathic spontaneous coronary artery dissection", "hemangioendothelioma"]
last_modified_at: 2026-12-01
description: "Travoprost：予測新適応症はVisceral calciphylaxis（エビデンスレベル L5）。薬価基準の品目：3 件（現在収載 3 件）"
---

# Travoprost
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

## Travoprost: Visceral calciphylaxis
{: .text-alpha }

## 一言要約

トラボプロストはプロスタグランジン F 受容体作動薬で、元々緑内障の治療（眼圧下降）に使用されていました。
TxGNN モデルは**血管疾患 (Vascular Disease)** に有効である可能性を予測していますが、関連する臨床試験は緑内障患者を対象としたもので、血管疾患に対する治療効果を直接検証した研究はありません。エビデンスは **モデル予測と間接的な観察知見** にとどまります。

※ TxGNN スコアが最上位の「内臓カルシフィラキシー (visceral calciphylaxis)」は臨床試験・文献がなく (L5)、本レポートでは、臨床試験と文献が存在する「血管疾患」を中心に評価します。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 緑内障、高眼圧症 |
| 予測新規適応症 | Visceral calciphylaxis |
| TxGNN 予測スコア | 1.0000 |
| エビデンスレベル | L5（血管疾患）／L5（内臓カルシフィラキシー） |
| 日本市販状況 | 販売中（有効な承認 3 件／全 3 件） |
| 承認番号数 | 3 件（有効 3 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-travoprost-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（トラバタンズ点眼液0.004％）の効能又は効果は「緑内障、高眼圧症」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：トラバタンズ点眼液0.004％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00053617、2021年7月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00053617)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-travoprost-1 -->

## この予測が妥当である理由

米国 FDA が承認した Travoprost の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「プロスタグランジン類縁体であるトラボプロスト遊離酸は選択的FPプロスタノイド受容体作動薬であり、ぶどう膜強膜流出を増加させることによりIOPを低下させると考えられている。正確な作用機序は現時点では不明である。」英語原文："Travoprost free acid, a prostaglandin analog is a selective FP prostanoid receptor agonist, which is believed to reduce IOP by increasing uveoscleral outflow. The exact mechanism of action is unknown at this time."（[DailyMed: Travoprost Ophthalmic Soluton (travoprost) prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=498a376e-a74e-48d8-a022-ad15a1ecadb5)、版 2026-09-28、参照日 2026-11-19）。既知の情報によると、トラボプロストは FP 受容体作動薬（プロドラッグ）で、緑内障での眼圧下降効果が確認されています。

血管疾患との関連としては、眼組織での血管作用（結膜充血、脈絡膜血流や網膜血管径への影響の可能性）が観察されています。ただし、これらは緑内障患者における間接的な所見であり、血管疾患の治療効果を示すものではありません。

## 臨床試験エビデンス

血管疾患に対する試験はなく、以下は travoprost の安全性や血管関連指標に関する試験です。

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT00308945](https://clinicaltrials.gov/study/NCT00308945) | Phase 4 | 完了 | 20 | 緑内障患者でトラボプロストとラタノプロストの脈絡膜血流・網膜血管径への影響を比較（最も血管指標に近いが、血管疾患の集団ではない） |
| [NCT02136589](https://clinicaltrials.gov/study/NCT02136589) | Phase 4 | 完了 | 40 | トラボプロスト誘発の結膜充血と眼圧下降に対する NSAID 前処置の影響 |
| [NCT00293800](https://clinicaltrials.gov/study/NCT00293800) | Phase 3 | 完了 | 173 | 開放隅角緑内障／高眼圧症の有効性・安全性 |
| [NCT00293761](https://clinicaltrials.gov/study/NCT00293761) | Phase 3 | 完了 | 109 | 開放隅角緑内障／高眼圧症の有効性・安全性 |
| [NCT00293787](https://clinicaltrials.gov/study/NCT00293787) | Phase 3 | 完了 | 156 | 開放隅角緑内障／高眼圧症の有効性・安全性 |
| [NCT00672997](https://clinicaltrials.gov/study/NCT00672997) | Phase 3 | 完了 | 301 | トラボプロスト/チモロール配合剤（BAC フリー）の同等性試験（米国） |
| [NCT00760539](https://clinicaltrials.gov/study/NCT00760539) | Phase 3 | 完了 | 87 | 同上（日本） |
| [NCT02140060](https://clinicaltrials.gov/study/NCT02140060) | Phase 2 | 完了 | 327 | トラボプロスト/ブリンゾラミド配合懸濁液の眼圧下降効果 |
| [NCT01510145](https://clinicaltrials.gov/study/NCT01510145) | Phase 4 | 完了 | 191 | ラタノプロストからBAK フリートラボプロストへの切替時の有効性と忍容性 |
| [NCT00047554](https://clinicaltrials.gov/study/NCT00047554) | N/A | 中止 | 336 | 虹彩色素変化の 5 年間安全性モニタリング |

## 文献エビデンス

血管疾患への有効性を示す文献はなく、以下は緑内障領域での有効性・忍容性（特に充血）に関するものです。

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [25867658](https://pubmed.ncbi.nlm.nih.gov/25867658/) | 2015 | Meta-analysis | Curr Med Res Opin | プロスタグランジン・チモロール配合剤の有効性と忍容性 |
| [22167538](https://pubmed.ncbi.nlm.nih.gov/22167538/) | 2012 | Meta-analysis | Eur J Ophthalmol | 同配合剤の RCT メタ解析 |
| [19019922](https://pubmed.ncbi.nlm.nih.gov/19019922/) | 2009 | Meta-analysis | Br J Ophthalmol | ラタノプロストと他のプロスタグランジン類縁体（トラボプロスト含む）の結膜充血の比較 |
| [23231442](https://pubmed.ncbi.nlm.nih.gov/23231442/) | 2013 | Meta-analysis | J Ocul Pharmacol Ther | プロスタグランジン類縁体とチモロールの固定・非固定配合の比較 |
| [31335731](https://pubmed.ncbi.nlm.nih.gov/31335731/) | 2019 | Review | Medicine | 緑内障患者におけるトラボプロストの有効性評価 |
| [12648301](https://pubmed.ncbi.nlm.nih.gov/12648301/) | 2003 | Review | J Ocul Pharmacol Ther | 局所プロスタグランジンと結膜充血（トラボプロストでは最大約 50% に発現） |
| [21878000](https://pubmed.ncbi.nlm.nih.gov/21878000/) | 2011 | Meta-analysis | Curr Med Res Opin | プロスタグランジン類縁体の有効性と忍容性のバランス |
| [26847553](https://pubmed.ncbi.nlm.nih.gov/26847553/) | 2016 | Cohort | Jpn J Ophthalmol | 緑内障点眼薬と充血の関連（画像解析による定量） |
| [18497524](https://pubmed.ncbi.nlm.nih.gov/18497524/) | 2008 | Cohort | Ophthalmologica | トラボプロストとビマトプロストの眼表面副作用の比較 |
| [19107053](https://pubmed.ncbi.nlm.nih.gov/19107053/) | 2008 | Case report | J Fr Ophtalmol | Sturge-Weber-Krabbe 症候群患者でのトラボプロスト誘発ぶどう膜滲出（安全性シグナル） |

<!-- review:begin jp-lt-20261225-travoprost-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Travoprost を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT01995136](https://clinicaltrials.gov/study/NCT01995136) | Investigation of Intraocular Pressure (IOP) Reduction Efficacy of Travoprost Ophthalmic Solution in Patients With Normal Tension Glaucoma | Phase 4 | Completed | 32 | Alcon Japan, Ltd. | 2013-09 – 2014-06 |
| [NCT00760539](https://clinicaltrials.gov/study/NCT00760539) | Safety and Efficacy of Travoprost/Timolol BAC-free | Phase 3 | Completed | 87 | Manabe Clinic | 2008-06 – 2008-12 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 2 件のうち 2 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-travoprost-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620005833 | トラバタンズ点眼液０．００４％ | 有効 |
| 670005833 | トラバタンズ点眼液０．００４％（選） | 有効 |
| 622640001 | トラボプロスト点眼液０．００４％「ニットー」 | 有効 |

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-travoprost-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Travoprost のデータには医薬品コードが 3 件あり、うち有効が 3 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 液０．００４％ | 1 |
| 規格・剤形 | 液０．００４％（選） | 1 |
| 規格・剤形 | 液０．００４％「ニットー」 | 1 |
| 単剤／配合剤 | 単剤 | 3 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 3 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-travoprost-1 -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連疾患**（添付文書の記載ではなく、TxGNN 知識グラフに基づく）：ぶどう膜炎、虹彩疾患、毛様体疾患、汎ぶどう膜炎、虹彩炎、嚢胞様黄斑浮腫、黄斑網膜浮腫
- **薬物相互作用**：49 件が登録されています（カルシトリオール、パントプラゾール、モルヒネ、メトホルミン、プレドニゾンなど。いずれも重症度は未分類）。
- **関連する安全性の知見**：結膜充血（トラボプロストでは頻度が高い）、虹彩色素変化、血管奇形のある患者でのぶどう膜滲出の症例報告があります。

詳細な警告・禁忌については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測スコアは非常に高いものの、血管疾患をはじめとする予測疾患に対して直接の臨床試験・文献はなく、エビデンスはモデル予測と間接的な眼内血管作用の観察（L4〜L5）にとどまります。

**進める場合に必要なもの：**
- PMDA 添付文書の警告・禁忌の取得（安全性スクリーニングの前提）
- DrugBank からの作用機序（MOA）データの取得
- FP 受容体作動と血管病態（血管緊張、リンパ管機能など）との機序的関連の前臨床検証
- 点眼剤形から対象疾患への投与経路の適合性評価（全身投与の必要性を含む）
- 対象疾患の絞り込み（具体的な疾患ごとの文献・試験の再調査）

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Travoprost Ophthalmic Soluton (travoprost) prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=498a376e-a74e-48d8-a022-ad15a1ecadb5) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→緑内障、高眼圧症… | 訂正 | [添付文書（効能又は効果）：トラバタンズ点眼液0.004％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00053617、2021年7月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00053617)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 3 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 2 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：トラバタンズ

**販売名（規格別）**：トラバタンズ点眼液0.004%、トラボプロスト点眼液0.004%

**配合剤（この成分を含む）**：デュオトラバ配合点眼液、トラチモ配合点眼液
<!-- brand-names:end -->

