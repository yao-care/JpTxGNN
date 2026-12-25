---
layout: default
title: Rivastigmine
parent: モデル予測のみ
nav_order: 269
evidence_level: L5
indication_count: 1
monitor_inn: "Rivastigmine"
predicted_indications: ["glaucoma"]
last_modified_at: 2026-11-24
description: "Rivastigmine：予測新適応症は緑内障 (Glaucoma)（エビデンスレベル L5）。既存適応症：アルツハイマー型認知症（認知症治療薬、アセチルコリンエステラーゼ阻害薬）"
---

# Rivastigmine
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

## リバスチグミン：アルツハイマー型認知症から緑内障へ
{: .text-alpha }

## 一言要約

リバスチグミンはアセチルコリンエステラーゼ阻害薬で、元々アルツハイマー型認知症の治療に使用されていました。
TxGNN モデルは**緑内障 (Glaucoma)** に有効である可能性を予測していますが、現時点で裏付けとなる臨床試験はなく、**3 編の文献**（ウサギを用いた前臨床研究 1 編とレビュー 2 編）があるのみです。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | アルツハイマー型認知症（認知症治療薬、アセチルコリンエステラーゼ阻害薬） |
| 予測新規適応症 | 緑内障 (Glaucoma) |
| TxGNN 予測スコア | 0.9927 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 20 件以上） |
| 承認番号数 | 20 件以上 |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Rivastigmine の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「リバスチグミンの正確な作用機序は不明であるが、コリン作動性機能を増強することにより治療効果を発揮すると考えられている。これは、コリンエステラーゼによるアセチルコリンの加水分解を可逆的に阻害し、アセチルコリン濃度を上昇させることによって達成される。」英語原文："Although the precise mechanism of action of rivastigmine is unknown, it is thought to exert its therapeutic effect by enhancing cholinergic function. This is accomplished by increasing the concentration of acetylcholine through reversible inhibition of its hydrolysis by cholinesterase."（[DailyMed: rivastigmine tartrate prescribing information, American Health Packaging](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=52781229-ee82-43f9-a113-4419a611978d)、版 2025-11-11、参照日 2026-11-19）。既知の情報によると、リバスチグミンはアセチルコリンエステラーゼおよびブチリルコリンエステラーゼを阻害し、コリン作動性の働きを高める薬剤です。アルツハイマー型認知症での使用が確立しており、この作用は眼組織でも機序的に応用できる可能性があります。

眼では、コリン作動性の亢進により毛様体筋が収縮し、線維柱帯からの房水流出が促進されて眼圧が下がると考えられます。これは他のコリン作動薬で知られている作用です。緑内障の主要な管理目標は眼圧低下であるため、機序的なつながりは理解できます。

ただし、この裏付けはウサギでの点眼投与データと、機序・システムレベルのレビューに限られます。ヒトでの有効性・安全性データはありません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [10673128](https://pubmed.ncbi.nlm.nih.gov/10673128/) | 2000 | 動物実験 | J Ocul Pharmacol Ther | 選択的アセチルコリンエステラーゼ阻害薬であるリバスチグミンの点眼が、正常眼圧のウサギで眼圧を低下させるかを検討した研究 |
| [39130374](https://pubmed.ncbi.nlm.nih.gov/39130374/) | 2024 | Review | Front Mol Biosci | 眼圧低下に向けたコリン作動薬について、システム遺伝学・分子モデリング・in vivo の観点から整理。M3 受容体作動薬は全身性のコリン作動性副作用が課題 |
| [27967267](https://pubmed.ncbi.nlm.nih.gov/27967267/) | 2017 | Review | Expert Opin Ther Pat | アセチルコリンエステラーゼ阻害薬と再活性化薬の特許文献レビュー。軽度の AChE 阻害はアルツハイマー病、重症筋無力症、緑内障などで治療的意義があるとされる |

<!-- review:begin jp-lt-20261225-rivastigmine-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Rivastigmine を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT02703636](https://clinicaltrials.gov/study/NCT02703636) | NextStep:Study to Evaluate Safety,Efficacy & Tolerability of Rivastigmine Patch in Mild to Moderate Alzheimer's Patients. | Phase 4 | Completed | 118 | Novartis Investigative Site | 2016-05-09 – 2018-05-07 |
| [NCT01529619](https://clinicaltrials.gov/study/NCT01529619) | Efficacy, Safety and Tolerability of Rivastigmine Patch in Patients With Mild to Moderate Alzheimer's Disease Switched From Cholinesterase Inhibitors | Phase 4 | Completed | 52 | Novartis Investigative Site | 2012-03 – 2013-12 |
| [NCT00423085](https://clinicaltrials.gov/study/NCT00423085) | Efficacy and Safety of Rivastigmine Transdermal Patch in Patients With Mild to Moderate Alzheimer's Disease | Phase 3 | Completed | 859 | Novartis Investigative Site | 2007-01 – 2010-04 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 3 件のうち 3 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-rivastigmine-1 -->

## 日本市販情報

件数と状態はクイック概要と下表のとおりです。

<!-- review:begin jp-lic-20261201s-rivastigmine-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では販売されており、有効な承認は 20 件です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-rivastigmine-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622820301 | リバスチグミンテープ１８ｍｇ「久光」 | 有効 |
| 622825901 | リバスチグミンテープ９ｍｇ「日医工」 | 有効 |
| 622839801 | リバスチグミンテープ４．５ｍｇ「ニプロ」 | 有効 |
| 622081701 | イクセロンパッチ９ｍｇ | 有効 |
| 622084801 | リバスタッチパッチ４．５ｍｇ | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-rivastigmine-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Rivastigmine のデータには医薬品コードが 20 件あり、うち有効が 20 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | テープ１８ｍｇ「久光」 | 1 |
| 規格・剤形 | テープ９ｍｇ「日医工」 | 1 |
| 規格・剤形 | テープ４．５ｍｇ「ニプロ」 | 1 |
| 規格・剤形 | テープ１８ｍｇ「ＤＳＥＰ」 | 1 |
| 規格・剤形 | テープ１３．５ｍｇ「サワイ」 | 1 |
| 規格・剤形 | テープ４．５ｍｇ「久光」 | 1 |
| 規格・剤形 | テープ１３．５ｍｇ「久光」 | 1 |
| 規格・剤形 | テープ９ｍｇ「ＹＤ」 | 1 |
| 規格・剤形 | ほか 5 種類 | 5 |
| 単剤／配合剤 | 単剤 | 20 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 20 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-rivastigmine-1 -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連疾患**（添付文書の記載ではなく、TxGNN の知識グラフに基づく）：てんかん、大脳基底核疾患、局所性手ジストニア、眼瞼痙攣、慢性閉塞性肺疾患（COPD）、喘息（内因性・アレルギー性を含む）、下痢性疾患、心停止、心伝導障害、神経性やせ症、活動性消化性潰瘍、尿路閉塞、洞不全症候群、パーキンソン病・パーキンソン症候群、房室ブロック
- **薬物相互作用**（DDInter、100 件が検索済み、うち主なもの）：
  - **Major**：ブプロピオン
  - **Moderate**：抗コリン薬（アトロピン、ヒヨスチアミン、グリコピロニウム、ジサイクロミン、トロスピウムなど）、H2 ブロッカー（ファモチジン、ラニチジン、シメチジン）、クラリスロマイシン、メトロニダゾール、レボフロキサシン、ロペラミド、制吐薬（ドラセトロン、パロノセトロン）、下剤・腸管洗浄剤

添付文書の警告・禁忌の詳細は今回のデータに含まれていないため、添付文書で確認が必要です。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 裏付けはウサギの前臨床データと機序レビューのみで、ヒトでの有効性・安全性データがありません。
- 添付文書の警告・禁忌情報は未取得です。

<!-- review:begin jp-lic-20261201s-rivastigmine-2 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では販売されており、有効な販売承認は 20 件ありますが、添付文書の警告・禁忌情報は未取得です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-rivastigmine-2 -->

**進める場合に必要なもの：**
- PMDA の添付文書（警告・禁忌）の取得と解析
- 作用機序データの補完（DrugBank など）
- 眼局所投与の製剤化と全身曝露を含めた安全性評価
- ヒトでの探索的試験（眼圧への影響）の計画
- 心伝導障害、喘息・COPD、てんかんなどの併存疾患を持つ緑内障患者でのリスク評価
- 上記の知識グラフ上の禁忌関連疾患について、添付文書との照合

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: rivastigmine tartrate prescribing information, American Health Packaging](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=52781229-ee82-43f9-a113-4419a611978d) |
| 2026-12-01 | 「日本では販売されており、有効な承認は 20 件です。」→件数と状態はクイック概要と下表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 「- 日本では販売されており、有効な販売承認は 20 件ありますが、添付文書の…」→- 添付文書の警告・禁忌情報は未取得です。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 20 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 3 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：イクセロン、イクセロンパッチ、リバスタッチ、リバスタッチパッチ、リバルエンLAパッチ

**販売名（規格別）**：イクセロンパッチ13.5mg、イクセロンパッチ18mg、イクセロンパッチ4.5mg、イクセロンパッチ9mg、リバスタッチパッチ13.5mg、リバスタッチパッチ18mg、リバスタッチパッチ4.5mg、リバスタッチパッチ9mg、リバスチグミンテープ13.5mg、リバスチグミンテープ18mg、リバスチグミンテープ4.5mg、リバスチグミンテープ9mg、リバルエンLAパッチ25.92mg、リバルエンLAパッチ51.84mg
<!-- brand-names:end -->

