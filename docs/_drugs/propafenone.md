---
layout: default
title: Propafenone
parent: モデル予測のみ
nav_order: 257
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-01
description: "Propafenone：予測新適応症は躁病性双極性障害。TxGNN モデル（深層学習）のスコアは 0.9980（エビデンスレベル L5）。既存適応症：頻脈性不整脈（他の抗不整脈薬が使用できないか又は無効の場合）"
monitor_inn: "Propafenone"
predicted_indications: ["manic bipolar affective disorder", "periodic paralysis with transient compartment-like syndrome", "Prinzmetal angina", "arrhythmogenic right ventricular cardiomyopathy", "nephrogenic syndrome of inappropriate antidiuresis", "trichotillomania"]
---

# Propafenone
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

## プロパフェノン：不整脈から躁病性双極性障害へ
{: .text-alpha }

## 一言要約

プロパフェノンはクラス IC に分類されるナトリウムチャネル遮断薬で、元々は抗不整脈薬として使用されていました。
TxGNN モデルの最上位予測は**躁病性双極性障害 (manic bipolar affective disorder)** ですが、文献は躁状態を副作用として報告しているだけで、予測を支持していません。そのためこのレポートでは、機序的にもっとも筋が通り、エビデンスも比較的そろっている**カテコラミン誘発多形性心室頻拍 (CPVT)** を主な評価対象とします。
CPVT には **10 編の文献**（コホート研究、症例報告、in vitro 研究）がありますが、臨床試験の登録はありません。

---

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 頻脈性不整脈（他の抗不整脈薬が使用できないか又は無効の場合） |
| 予測新規適応症 | 躁病性双極性障害 |
| TxGNN 予測スコア | 0.9980（躁病性双極性障害） |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 6 件／全 7 件） |
| 承認番号数 | 7 件（有効 6 件） |
| 推奨決定 | Hold（研究課題として継続検討） |

<!-- review:begin jp-lic-20261201o-propafenone-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／抗不整脈薬、ナトリウムチャネル遮断薬」でした。訂正：添付文書（プロノン錠150mg）の効能・効果は「頻脈性不整脈（他の抗不整脈薬が使用できないか又は無効の場合）」です。「抗不整脈薬、ナトリウムチャネル遮断薬」は効能・効果ではなく薬効分類の名称（KEGG の薬効分類）です（2026-12-01 確認）。出典：[添付文書（効能または効果）：プロノン錠150mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00004895）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00004895)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-propafenone-1 -->

---

## この予測が妥当である理由

米国 FDA が承認した Propafenone の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「プロパフェノンは、局所麻酔作用及び心筋膜に対する直接的な膜安定化作用を有するクラス 1C 抗不整脈薬である。プロパフェノンの電気生理学的作用は、単相性活動電位の立ち上がり速度（第 0 相）の低下として現れる。」英語原文："Propafenone is a Class 1C antiarrhythmic drug with local anesthetic effects, and a direct stabilizing action on myocardial membranes. The electrophysiological effect of propafenone manifests itself in a reduction of upstroke velocity (Phase 0) of the monophasic action potential."（[DailyMed: propafenone hydrochloride prescribing information, Northstar Rx LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2ecd6452-ccc3-493f-9a4a-69f0fbf67a42)、版 2026-06-04、参照日 2026-11-19）。ただし、プロパフェノンはクラス IC の抗不整脈薬であり、ナトリウムチャネル遮断により心筋の興奮伝導を抑えることが知られています。

CPVT は、リアノジン受容体 2 (RyR2) などの変異により、心筋細胞内でカルシウムが漏出して起こる遺伝性不整脈です。同じクラス IC のフレカイニドは RyR2 チャネルを遮断し、CPVT を抑えることがマウスとヒトで示されています。in vitro 研究では、プロパフェノン（特に R-プロパフェノン）も RyR2 を阻害し、不整脈の原因となる自発的なカルシウム波を抑えることが報告されています。

既存適応症（不整脈）と CPVT はどちらも心室性・上室性の不整脈という共通の領域にあり、機序的に適用できる可能性があります。ただし臨床面の裏付けは、35 年間有効だった長期症例報告など、症例レベルにとどまります。

他の予測候補についての評価は次のとおりです。
- **躁病性双極性障害**：抗躁作用の機序は知られていません。文献は躁病や精神症状をプロパフェノンの副作用・相互作用として報告しており、安全性上のシグナルです。
- **乳児の持続性心室頻拍**：小規模で古い観察研究のみで、L3 相当です。
- **催不整脈性右室心筋症**：プロパフェノンによる QRS 幅の拡大や持続性心室頻拍の誘発が報告されており、安全性の懸念が有効性データを上回ります。
- **周期性四肢麻痺（一過性コンパートメント様症候群を伴うもの）、異型狭心症、腎性抗利尿ホルモン不適合分泌症候群、抜毛症**：試験・文献がなく、機序的な根拠も乏しい状態です（L5）。

---

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

---

## 文献エビデンス

CPVT に関する主な文献です。

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [30820400](https://pubmed.ncbi.nlm.nih.gov/30820400/) | 2019 | Case report | HeartRhythm Case Reports | プロパフェノンによる CPVT の 35 年間の有効な治療経過 |
| [21270101](https://pubmed.ncbi.nlm.nih.gov/21270101/) | 2011 | In vitro | Circ Arrhythm Electrophysiol | クラス I 抗不整脈薬の効果は RyR2 の阻害で決まる |
| [26121139](https://pubmed.ncbi.nlm.nih.gov/26121139/) | 2015 | In vitro | PLoS One | フレカイニドと R-プロパフェノンが、心筋細胞の不整脈性カルシウム波を RyR2 の活性に応じて抑制 |
| [21798265](https://pubmed.ncbi.nlm.nih.gov/21798265/) | 2011 | In vitro | J Mol Cell Cardiol | カルセクエストリン欠損心筋細胞で、クラス I 薬のカルシウム波抑制効果をスクリーニング |
| [35892906](https://pubmed.ncbi.nlm.nih.gov/35892906/) | 2022 | Cohort（システマティックレビュー） | Life (Basel) | 中国の CPVT 患者の臨床像・遺伝子所見・不整脈転帰 |
| [39564160](https://pubmed.ncbi.nlm.nih.gov/39564160/) | 2024 | Cohort | Ann Pediatr Cardiol | CPVT 患者の 10 年超の長期経過 |
| [23965883](https://pubmed.ncbi.nlm.nih.gov/23965883/) | 2013 | Cohort | Zhongguo Dang Dai Er Ke Za Zhi | CPVT における心室性不整脈の予測因子、薬物効果、長期転帰 |
| [36082968](https://pubmed.ncbi.nlm.nih.gov/36082968/) | 2023 | Case series | Clin Exp Pharmacol Physiol | CPVT 患者で RyR2 機能獲得変異 (R1760W) を同定 |
| [29668588](https://pubmed.ncbi.nlm.nih.gov/29668588/) | 2018 | Case report | Medicine | RYR2 変異を持つ 9 歳児で、診断が 6 年遅れた CPVT |
| [42558477](https://pubmed.ncbi.nlm.nih.gov/42558477/) | 2026 | Case report | Front Pediatr | CALM2 関連カルモジュリン異常症で、QT 延長症候群と CPVT が重なった 2 例 |

CPVT 以外の候補では、乳児の持続性心室頻拍に対する経口プロパフェノンの小児観察研究（[8237821](https://pubmed.ncbi.nlm.nih.gov/8237821/)、1993 年、Case series）があります。

<!-- review:begin jp-lic-20261106-propafenone-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「日本のすべての承認が整理済みで、現在市販中の承認はありません。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-propafenone-1 -->

---

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 612120244 | プロノン錠１５０ｍｇ | 有効 |
| 612120300 | プロノン錠１００ｍｇ | 有効 |
| 620260002 | プロパフェノン塩酸塩錠１５０ｍｇ「オーハラ」 | 有効 |
| 622006902 | プロパフェノン塩酸塩錠１００ｍｇ「オーハラ」 | 有効 |
| 622720100 | プロパフェノン塩酸塩１５０ｍｇ錠 | 薬価削除（2026-03-31） |

上表はデータ上の 7 件のうち 5 件です。

<!-- licenses:end -->

---

<!-- review:begin jp-lf-20261225-propafenone-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Propafenone のデータには医薬品コードが 7 件あり、うち有効が 6 件、薬価基準から削除済みが 1 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠１５０ｍｇ「オーハラ」 | 1 |
| 規格・剤形 | 錠１００ｍｇ「オーハラ」 | 1 |
| 規格・剤形 | 錠１００ｍｇ（選） | 1 |
| 規格・剤形 | 錠１５０ｍｇ | 1 |
| 規格・剤形 | 錠１００ｍｇ | 1 |
| 規格・剤形 | 錠１５０ｍｇ（選） | 1 |
| 単剤／配合剤 | 単剤 | 6 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 6 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-propafenone-1 -->

## 安全性に関する考慮事項

- **禁忌・慎重投与が示唆される疾患（知識グラフ上の情報で、添付文書の記載ではありません）**：QT 延長症候群（先天性を含む）、torsades de pointes、心筋梗塞、冠動脈疾患・動脈硬化、低血圧、低カリウム血症、腎疾患、肝疾患、胆嚢疾患、重症筋無力症、無顆粒球症・好中球減少症などが挙げられています。
- **薬物相互作用**：100 件の相互作用が確認されています。Major はドラセトロンとエリグルスタットです。Moderate にはシメチジン、クラリスロマイシン、ブプロピオン、レボフロキサシン、オンダンセトロン、パロノセトロン、ファモチジン、アプレピタントなどがあります。QT 延長や CYP 阻害に関連する薬剤が多く含まれます。
- **構造的心疾患での催不整脈リスク**：催不整脈性右室心筋症で、QRS 幅の拡大や持続性心室頻拍の誘発が報告されています。

PMDA の添付文書にある警告・禁忌は、今回のデータには含まれていません。投与を検討する際は、添付文書で確認してください。

---

## 結論と次のステップ

**決定：Hold（CPVT は研究課題として継続検討）**

**理由：**
- CPVT には RyR2 阻害という機序的根拠と症例報告がありますが、臨床試験がなく、エビデンスは L4 にとどまります。
- TxGNN 最上位の躁病性双極性障害は、文献が副作用の報告にとどまっており、支持されません。
- 日本では有効な承認があり（件数はクイック概要を参照）、市販されています。添付文書の警告・禁忌も未確認です。

<!-- review:begin jp-lic-20261117-propafenone-1 -->

> **確認による訂正（2026-11-17）**：元の記載は「日本では有効な承認が 7 件中 7 件あり、市販されています。」でした。訂正：医薬品マスター（薬価基準収載品目）の 2026-11-12 全件ファイルでは、次の承認が経過措置期間満了などにより薬価基準から削除されています（622720100（廃止年月日 2026-03-31））。薬価基準からの削除は承認の取消しを意味するものではなく、承認状況はこのデータでは確認できません。出典：[医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx)。

<!-- review:end jp-lic-20261117-propafenone-1 -->

**進める場合に必要なもの：**
- PMDA の添付文書（警告・禁忌）の取得と確認（現時点で安全性評価を進めるうえで必須）
- DrugBank からの作用機序データの補完
- CPVT でプロパフェノンとフレカイニドを比較した臨床データの収集（後ろ向きコホートまたは前向き試験）
- 国内で使用できる製剤・供給体制の確認
- QT 延長、構造的心疾患、CYP 阻害薬併用の患者に対するモニタリング計画の作成

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本のすべての承認が整理済みで、現在市販中の承認はありません」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-17 | 訂正：承認の件数・状態を医薬品マスターの最新収載状況に合わせました | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: propafenone hydrochloride prescribing information, Northstar Rx LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2ecd6452-ccc3-493f-9a4a-69f0fbf67a42) |
| 2026-12-01 | クイック概要「既存適応症」：抗不整脈薬、ナトリウムチャネル遮断薬→頻脈性不整脈（他の抗不整脈薬が使用できないか又は無効の場合） | 訂正 | [添付文書（効能または効果）：プロノン錠150mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00004895）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00004895)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：抗不整脈薬、ナトリウムチャネル遮断薬→頻脈性不整脈（他の抗不整脈薬が使用できないか又は無効の場合） | 訂正 | [添付文書（効能または効果）：プロノン錠150mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00004895）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00004895)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 6 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：プロノン

**販売名（規格別）**：プロノン錠100mg、プロノン錠150mg、プロパフェノン塩酸塩150mg錠、プロパフェノン塩酸塩錠100mg、プロパフェノン塩酸塩錠150mg
<!-- brand-names:end -->

