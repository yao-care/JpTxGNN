---
layout: default
title: Azithromycin
parent: モデル予測のみ
nav_order: 36
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Azithromycin：予測新適応症は高アミラーゼ血症 (Hyperamylasemia)（エビデンスレベル L5）。既存適応症：歯周組織炎、MAC症、結膜炎、眼瞼炎"
monitor_inn: "Azithromycin"
predicted_indications: ["hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia", "punctate epithelial keratoconjunctivitis", "blood group incompatibility", "premalignant hematological system disease", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy", "septicemic plague", "congenital hematological disorder"]
---

# Azithromycin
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

## アジスロマイシン：歯周組織炎・MAC症・結膜炎・眼瞼炎から高アミラーゼ血症へ
{: .text-alpha }

## 一言要約

アジスロマイシンはマクロライド系の抗生物質（タンパク質合成阻害薬）で、元々は歯周組織炎、マイコバクテリウム・アビウムコンプレックス（MAC）症、結膜炎、眼瞼炎などの治療に使われてきました。
TxGNN モデルは**高アミラーゼ血症 (Hyperamylasemia)** に有効である可能性を予測しています。ただし、この予測を支持する臨床試験・文献は **0 件**で、モデル予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 歯周組織炎、MAC症、結膜炎、眼瞼炎 |
| 予測新規適応症 | 高アミラーゼ血症 (Hyperamylasemia) |
| TxGNN 予測スコア | 0.9981 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 16 件／全 16 件） |
| 承認番号数 | 16 件（有効 16 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Azithromycin の添付文書（Prescribing Information）の「Mechanism of Action」および「Microbiology」の項によると（非公式訳）、「アジスロマイシンはマクロライド系抗菌薬である。[…] アジスロマイシンは、感受性微生物の50Sリボソームサブユニットの23S rRNAに結合して細菌のタンパク質合成を阻害し、50Sリボソームサブユニットの組み立てを妨げることにより作用する。」英語原文："Azithromycin is a macrolide antibacterial drug. […] Azithromycin acts by binding to the 23S rRNA of the 50S ribosomal subunit of susceptible microorganisms inhibiting bacterial protein synthesis and impeding the assembly of the 50S ribosomal subunit."（[DailyMed: Zithromax (azithromycin dihydrate) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8d24bacb-feff-4c6a-b8df-625e1435387a)、版 2026-09-09、参照日 2026-11-19）。既知の情報によると、アジスロマイシンは細菌の 50S リボソームサブユニットに作用してタンパク質合成を阻害するマクロライド系抗生物質です。歯周組織炎や結膜炎などの細菌感染症での有効性が確立されています。

一方、高アミラーゼ血症は血清アミラーゼが上昇する状態で、膵臓や唾液腺の障害などに伴って起こります。タンパク質合成阻害という作用との間に、確立した機序的な関連は見つかっていません。今回の予測は、TxGNN モデル（深層学習）による計算上のものにとどまります。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

## 日本市販情報

件数と状態はクイック概要と下表のとおりです。

<!-- review:begin jp-lic-20261201s-azithromycin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「データ上、承認 16 件はすべて有効です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-azithromycin-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622274501 | アジスロマイシン小児用細粒１０％「タカタ」 １００ｍｇ | 有効 |
| 622274601 | アジスロマイシン小児用錠１００ｍｇ「タカタ」 | 有効 |
| 622411501 | アジスロマイシン細粒小児用１０％「トーワ」 １００ｍｇ | 有効 |
| 670443026 | ジスロマック錠２５０ｍｇ（選） | 有効 |
| 622295401 | アジスロマイシン錠２５０ｍｇ「サワイ」 | 有効 |

上表はデータ上の 16 件のうち 5 件です。

<!-- licenses:end -->

## 安全性に関する考慮事項

添付文書の警告・禁忌情報は、今回まとめたデータには含まれていません。添付文書を参照してください。

- **知識グラフ上の禁忌関連疾患**（添付文書の記載ではありません）：QT延長症候群（先天性を含む）、トルサード・ド・ポワント、肝疾患、胆嚢疾患、クロストリジウム・ディフィシル腸炎、壊死性腸炎（周産期）、重症筋無力症、神経筋接合部疾患、聴覚障害
- **薬物相互作用**（照会結果 100 件のうち上位 20 件を確認）：
  - **Major**：シサプリド、ドラセトロン（QT延長リスクに注意）
  - **Moderate**：クラリスロマイシン、レボフロキサシン、グラニセトロン、ファモチジン、ロペラミド、制酸薬（水酸化アルミニウム、マグネシウム製剤など）、各種下剤（ビサコジル、ラクツロースなど）、バルサラジド
  - **Minor**：アモキシシリン、メトロニダゾール

## 結論と次のステップ

**決定：Hold**

**理由：**
- 高アミラーゼ血症については臨床試験・文献が 1 件もなく、機序的なつながりも確認できません。予測スコアは高いものの、モデル予測のみ（L5）の段階です。
- 日本での件数と状態はクイック概要と日本市販情報の表にあります。

<!-- review:begin jp-lic-20261201s-azithromycin-2 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では承認 16 件すべてが有効で、販売されています。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-azithromycin-2 -->

**進める場合に必要なもの：**
- 添付文書の警告・禁忌情報の取得と確認（現状では安全性の評価を進められません）
- 作用機序データの補充と、高アミラーゼ血症との機序的関連の検討
- 高アミラーゼ血症に関する前臨床または観察研究の探索
- 参考として、今回の予測順位では、鎌状赤血球症（先天性血液疾患）や敗血症型ペストの方が関連データは多くなっています。ただし、鎌状赤血球症の試験 2 件は被験者 0 人で中止されており、ペストは in vitro で効果が乏しいとの報告があります。こうした他の候補疾患も、並行して検討する価値があります。

<!-- review:begin jp-lic-20261106-azithromycin-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「日本での承認状況（失効扱いの理由、現在の流通状況）の再確認／高アミラーゼ血症に関する前臨床または観察研究の探索」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-azithromycin-1 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本での承認状況（失効扱いの理由、現在の流通状況）の再確認」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Zithromax (azithromycin dihydrate) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8d24bacb-feff-4c6a-b8df-625e1435387a) |
| 2026-12-01 | 「データ上、承認 16 件はすべて有効です。」→件数と状態はクイック概要と下表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 「- 日本では承認 16 件すべてが有効で、販売されています。」→- 日本での件数と状態はクイック概要と日本市販情報の表にあります。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：アジマイシン、ジスロマック

**販売名（規格別）**：アジスロマイシン小児用細粒10% 100mg、アジスロマイシン小児用錠100mg、アジスロマイシン細粒小児用10% 100mg、アジスロマイシン錠250mg、アジスロマイシン錠500mg、ジスロマックカプセル小児用100mg、ジスロマック点滴静注用500mg、ジスロマック細粒小児用10% 100mg、ジスロマック錠250mg、ジスロマック錠600mg
<!-- brand-names:end -->

