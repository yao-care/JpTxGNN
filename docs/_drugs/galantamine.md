---
layout: default
title: Galantamine
parent: モデル予測のみ
nav_order: 144
evidence_level: L5
indication_count: 9
monitor_inn: "Galantamine"
predicted_indications: ["psychogenic movement disorders", "chronic tic disorder", "primary orthostatic tremor", "extrapyramidal and movement disease", "benign shuddering attacks", "tremor-nystagmus-duodenal ulcer syndrome", "lingual-facial-buccal dyskinesia", "benign paroxysmal tonic upgaze of childhood with ataxia", "acute intermittent porphyria"]
last_modified_at: 2026-12-01
description: "Galantamine：予測新適応症は心因性運動障害 (Psychogenic Movement Disorders)（エビデンスレベル L5）。既存適応症：軽度及び中等度のアルツハイマー型認知症における認知症症状の進行抑制"
---

# Galantamine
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

## ガランタミン：認知症から心因性運動障害へ
{: .text-alpha }

## 一言要約

ガランタミンは、元々認知症の治療（アセチルコリンエステラーゼ阻害薬）に使用されていました。
TxGNN モデルは**心因性運動障害 (Psychogenic Movement Disorders)** に有効である可能性を予測していますが、この疾患に直接関連する臨床試験・文献はありません。モデル予測のみの段階です。
なお、予測順位 7 位の**舌・顔・頬部ジスキネジア（遅発性ジスキネジアに相当）**には 20 編超の文献があり、データ上最も裏付けが多い候補です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 軽度及び中等度のアルツハイマー型認知症における認知症症状の進行抑制 |
| 予測新規適応症 | 心因性運動障害 (Psychogenic Movement Disorders) |
| TxGNN 予測スコア | 0.9990 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 20 件以上） |
| 承認番号数 | 20 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201o-galantamine-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／認知症治療薬、アセチルコリンエステラーゼ阻害薬」でした。訂正：添付文書（レミニール錠4mg）の効能・効果は「軽度及び中等度のアルツハイマー型認知症における認知症症状の進行抑制」です。「認知症治療薬、アセチルコリンエステラーゼ阻害薬」は効能・効果ではなく薬効分類の名称（KEGG の薬効分類）です（2026-12-01 確認）。出典：[添付文書（効能または効果）：レミニール錠4mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00059343）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00059343)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-galantamine-1 -->

## この予測が妥当である理由

米国 FDA が承認した Galantamine の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「アルツハイマー病（AD）における認知機能障害の病因は完全には解明されていないが、アルツハイマー病患者の脳ではアセチルコリン産生ニューロンが変性することが報告されている。このコリン作動性神経の脱落の程度は、認知機能障害の程度及びアミロイド斑（アルツハイマー病の神経病理学的特徴）の密度と相関することが示されている。[…] 3級アルカロイドであるガランタミンは、アセチルコリンエステラーゼの競合的かつ可逆的な阻害薬である。」英語原文："Although the etiology of cognitive impairment in Alzheimer’s disease (AD) is not fully understood, it has been reported that acetylcholine-producing neurons degenerate in the brains of patients with Alzheimer’s disease. The degree of this cholinergic loss has been correlated with degree of cognitive impairment and density of amyloid plaques (a neuropathological hallmark of Alzheimer’s disease). […] Galantamine, a tertiary alkaloid, is a competitive and reversible inhibitor of acetylcholinesterase."（[DailyMed: galantamine prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=261889d3-41c8-4655-98f7-41317778e7a1)、版 2026-07-02、参照日 2026-11-19）。既知の情報によると、ガランタミンはアセチルコリンエステラーゼ阻害薬であり、ニコチン性受容体の正のアロステリックモジュレーターでもあります。認知症での有効性が確認されており、コリン作動性の調節を介して運動回路に作用する可能性があります。

心因性運動障害への関連は、コリン作動性による運動回路の調節という推測の域を出ません。認知症と機能性運動障害は病態が大きく異なり、予測の根拠は TxGNN のネットワーク予測のみです。

### 参考：他の予測候補

| 順位 | 予測適応症 | スコア | エビデンスレベル | 備考 |
|------|-----------|--------|----------------|------|
| 2 | 慢性チック症 | 0.9989 | L5 | 基底核のコリン作動性調節という仮説のみ |
| 3 | 原発性起立性振戦 | 0.9989 | L5 | 機序的な関連は確認されていない |
| 4 | 錐体外路・運動疾患 | 0.9988 | L4 | 間接的な前臨床データのみ。AChE 阻害薬が運動障害に関連するというシステマティックレビューは安全性上の懸念 |
| 5 | 良性戦慄発作 | 0.9988 | L5 | 根拠なし |
| 6 | 振戦・眼振・十二指腸潰瘍症候群 | 0.9988 | L5 | 根拠なし |
| 7 | 舌・顔・頬部ジスキネジア | 0.9988 | L4 | 遅発性ジスキネジアに相当。コリン作動薬のクラスレベルの文献あり |
| 8 | 小児良性発作性上方視と失調 | 0.9988 | L5 | 根拠なし |
| 9 | 急性間欠性ポルフィリン症 | 0.9971 | L5 | 直接の機序なし。自律神経への影響に注意 |

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

予測順位 1 位の心因性運動障害については、関連する文献はありません。参考として、遅発性ジスキネジア（順位 7）の主な文献を示します。

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [29553158](https://pubmed.ncbi.nlm.nih.gov/29553158/) | 2018 | Meta-analysis | Cochrane Database Syst Rev | 抗精神病薬誘発性遅発性ジスキネジアに対するコリン作動薬のレビュー |
| [15610922](https://pubmed.ncbi.nlm.nih.gov/15610922/) | 2004 | Meta-analysis | Prog Neuropsychopharmacol Biol Psychiatry | 神経遮断薬誘発性遅発性ジスキネジアに対するコリン作動薬の RCT メタ解析（ガランタミンを含む） |
| [12137608](https://pubmed.ncbi.nlm.nih.gov/12137608/) | 2002 | Meta-analysis | Cochrane Database Syst Rev | 神経遮断薬誘発性遅発性ジスキネジアに対するコリン作動薬のレビュー |
| [17388711](https://pubmed.ncbi.nlm.nih.gov/17388711/) | 2007 | RCT | J Clin Psychiatry | 遅発性ジスキネジア患者を対象としたガランタミンの 30 週間無作為化二重盲検クロスオーバー試験 |
| [23897874](https://pubmed.ncbi.nlm.nih.gov/23897874/) | 2013 | ガイドライン | Neurology | 米国神経学会による遅発性症候群の治療ガイドライン |
| [25734590](https://pubmed.ncbi.nlm.nih.gov/25734590/) | 2015 | Meta-analysis | Cochrane Database Syst Rev | 神経疾患に伴うまれな認知症に対するコリンエステラーゼ阻害薬 |
| [24127392](https://pubmed.ncbi.nlm.nih.gov/24127392/) | 2014 | 薬剤疫学 | Pharmacotherapy | コリンエステラーゼ阻害薬とピサ症候群（ジストニアの一種）の関連を FAERS で解析。安全性上の懸念 |
| [25850380](https://pubmed.ncbi.nlm.nih.gov/25850380/) | 2015 | Animal | J Pharmacol Sci | マウスで抗アルツハイマー薬と抗精神病薬の錐体外路症状への相互作用を検討 |
| [18938211](https://pubmed.ncbi.nlm.nih.gov/18938211/) | 2008 | 前臨床 | Neurosci Lett | ハンチントン病ラットモデルでガランタミンが線条体変性を軽減 |
| [40224553](https://pubmed.ncbi.nlm.nih.gov/40224553/) | 2025 | Meta-analysis | Brain Circ | アルツハイマー型認知症の AChE 阻害薬に伴う運動障害のシステマティックレビュー（順位 4 の文献） |

これらの文献はコリン作動薬のクラスレベルの知見が中心であり、ガランタミン単独での有効性を示すものではありません。

<!-- review:begin jp-lt-20261225-galantamine-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Galantamine を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT01478633](https://clinicaltrials.gov/study/NCT01478633) | Evaluation of Efficacy and Safety of Galantamine in Patients With Dementia of Alzheimer's Type Who Failed to Benefit From Donepezil | Phase 4 | Completed | 102 | Akita • Izunokuni • Kochi ほか 8 施設 | 2011-09 – 2013-06 |
| [NCT00814801](https://clinicaltrials.gov/study/NCT00814801) | An Efficacy and Safety Study of Galantamine for the Treatment of Patients With Alzheimer's Disease | Phase 3 | Completed | 580 | Fukuoka | 2007-02 – 2008-09 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 2 件のうち 2 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-galantamine-1 -->

## 日本市販情報

主な承認を示します。

<!-- review:begin jp-lic-20261106-galantamine-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「現在有効な承認はなく、20 件すべてが取消済みです。主な承認を示します。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-galantamine-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622045801 | レミニール錠４ｍｇ | 有効 |
| 622045901 | レミニール錠８ｍｇ | 有効 |
| 622046101 | レミニールＯＤ錠４ｍｇ | 有効 |
| 622046301 | レミニールＯＤ錠１２ｍｇ | 有効 |
| 622812501 | ガランタミンＯＤ錠４ｍｇ「サワイ」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

剤形はすべて経口剤です。

<!-- review:begin jp-lf-20261225-galantamine-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Galantamine のデータには医薬品コードが 20 件あり、うち有効が 20 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠４ｍｇ | 2 |
| 規格・剤形 | 錠４ｍｇ「トーワ」 | 1 |
| 規格・剤形 | 錠８ｍｇ | 1 |
| 規格・剤形 | 錠８ｍｇ「日医工」 | 1 |
| 規格・剤形 | 錠１２ｍｇ「日医工」 | 1 |
| 規格・剤形 | 錠８ｍｇ「アメル」 | 1 |
| 規格・剤形 | 錠４ｍｇ「ＪＧ」 | 1 |
| 規格・剤形 | 錠８ｍｇ（選） | 1 |
| 規格・剤形 | ほか 11 種類 | 11 |
| 単剤／配合剤 | 単剤 | 20 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 20 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-galantamine-1 -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連疾患**（添付文書の記載ではなく、TxGNN の知識グラフに基づく情報）：家族性QT延長症候群、肝不全、てんかん、慢性閉塞性肺疾患（COPD）、腎疾患、膿尿管、肝疾患、胆嚢疾患、消化性潰瘍、喘息（内因性・アレルギー性を含む）、膀胱頸部閉塞、十二指腸潰瘍、房室ブロック
- **薬物相互作用**：100 件の相互作用が検出されています。主なものは以下のとおりです。
  - **重大 (Major)**：ブプロピオン
  - **中等度 (Moderate)**：ファモチジン、ラニチジン、シメチジン、アトロピン、クラリスロマイシン、ジサイクロミン、ドラセトロン、エリグルスタット、ロペラミド、ヒヨスチアミン、ロルカセリン、メトロニダゾール、グリコピロニウム、トロスピウム など
  - 抗コリン薬とは薬理作用が相反する可能性があります。
- **運動障害に関する注意**：AChE 阻害薬が運動障害（ピサ症候群、錐体外路症状など）と関連する報告があり、運動障害を対象とする再利用では安全性上の懸念になります。

詳細は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 心因性運動障害を含む上位候補の大半は TxGNN の予測のみで、臨床試験も文献もありません（L5）。
- AChE 阻害薬が運動障害を誘発するという報告もあるため、現時点で進めるのは適切ではありません。

<!-- review:begin jp-lic-20261201s-galantamine-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では販売されており、有効な承認が20件ありますが、AChE 阻害薬が運動障害を誘発するという報告もあるため、現時点で進めるのは適切ではありません。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-galantamine-1 -->

**進める場合に必要なもの：**
- 作用機序データ（MOA）の補充
- 添付文書の警告・禁忌の取得（現状は安全性スクリーニングに進めない）
- 心因性運動障害に対する機序的根拠と前臨床データの調査
- 遅発性ジスキネジア（順位 7）については、ガランタミン単独の試験結果（PMID 17388711 など）の精査と、研究課題としての再評価
- 現在の日本での供給状況と剤形の確認

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「現在有効な承認はなく、20 件すべてが取消済みです」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: galantamine prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=261889d3-41c8-4655-98f7-41317778e7a1) |
| 2026-12-01 | 「- 日本では販売されており、有効な承認が20件ありますが、AChE 阻害薬が…」→- AChE 阻害薬が運動障害を誘発するという報告もあるため、現時点で進めるのは適切ではありませ… | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：認知症治療薬、アセチルコリンエステラーゼ阻害薬→軽度及び中等度のアルツハイマー型認知症における認知症症状の進行抑制 | 訂正 | [添付文書（効能または効果）：レミニール錠4mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00059343）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00059343)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：認知症治療薬、アセチルコリンエステラーゼ阻害薬→軽度及び中等度のアルツハイマー型認知症における認知症症状の進行抑制 | 訂正 | [添付文書（効能または効果）：レミニール錠4mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00059343）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00059343)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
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

**商品名**：レミニール

**販売名（規格別）**：ガランタミンOD錠12mg、ガランタミンOD錠4mg、ガランタミンOD錠8mg、ガランタミン臭化水素酸塩12mg口腔内崩壊錠、ガランタミン臭化水素酸塩8mg口腔内崩壊錠、レミニールOD錠12mg、レミニールOD錠4mg、レミニールOD錠8mg、レミニール内用液4mg/mL 0.4%、レミニール錠12mg、レミニール錠4mg、レミニール錠8mg
<!-- brand-names:end -->

