---
layout: default
title: Trihexyphenidyl
parent: モデル予測のみ
nav_order: 325
evidence_level: L5
indication_count: 10
monitor_inn: "Trihexyphenidyl"
predicted_indications: ["attention deficit-hyperactivity disorder", "faciodigitogenital syndrome", "attention deficit hyperactivity disorder, inattentive type", "Rasmussen subacute encephalitis", "PLA2G6-associated neurodegeneration", "congenital disorder of glycosylation with defective fucosylation", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "retinal dystrophy with or without extraocular anomalies", "myelitis", "Charcot-Marie-Tooth disease, demyelinating, type 1G"]
last_modified_at: 2026-12-01
description: "Trihexyphenidyl：予測新適応症は注意欠如・多動症 (attention deficit-hyperactivity disorder)（エビデンスレベル L5）。既存適応症：特発性パーキンソニズム、その他のパーキンソニズム、向精神薬投与によるパーキンソニズム・ジスキネジア・アカシジア"
---

# Trihexyphenidyl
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

## トリヘキシフェニジル：パーキンソン病から注意欠如・多動症 (ADHD) へ
{: .text-alpha }

## 一言要約

トリヘキシフェニジルはムスカリン受容体拮抗薬で、元々パーキンソン病（特発性パーキンソニズムなど）の治療に使われていました。
TxGNN モデルは**注意欠如・多動症 (attention deficit-hyperactivity disorder)** に有効である可能性を予測していますが、臨床試験の登録はなく、関連文献も **1 編（チックとジストニアの症例シリーズ）**にとどまります。
ADHD への直接的なエビデンスはなく、現時点ではモデル予測に近い段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 特発性パーキンソニズム、その他のパーキンソニズム（脳炎後、動脈硬化性）、向精神薬投与によるパーキンソニズム・ジスキネジア（遅発性を除く）・アカシジア |
| 予測新規適応症 | 注意欠如・多動症 (attention deficit-hyperactivity disorder) |
| TxGNN 予測スコア | 0.9992 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 11 件／全 12 件） |
| 承認番号数 | 12 件（有効 11 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201o-trihexyphenidyl-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／パーキンソン病治療薬、ムスカリン受容体拮抗薬（特発性パーキンソニズム、その他のパーキンソニズム）」でした。訂正：添付文書（アーテン錠（2mg））の効能・効果は「特発性パーキンソニズム、その他のパーキンソニズム（脳炎後、動脈硬化性）、向精神薬投与によるパーキンソニズム・ジスキネジア（遅発性を除く）・アカシジア」です。「パーキンソン病治療薬、ムスカリン受容体拮抗薬（特発性パーキンソニズム、その他のパーキンソニズム）」は効能・効果ではなく薬効分類の名称（KEGG の薬効分類）です（2026-12-01 確認）。出典：[添付文書（効能または効果）：アーテン錠（2mg）（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00048189）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00048189)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-trihexyphenidyl-1 -->

## この予測が妥当である理由

米国 FDA が承認した Trihexyphenidyl の添付文書（Prescribing Information）の「Clinical Pharmacology」の項によると（非公式訳）、「塩酸トリヘキシフェニジルは、置換ピペリジン塩である3-(1-ピペリジル)-1-フェニルシクロヘキシル-1-プロパノール塩酸塩であり、副交感神経系に対して直接的な抑制作用を示す。また、平滑筋に対して弛緩作用を有し、この作用は筋組織そのものへの直接作用と、副交感神経系に対する抑制作用を介した間接作用の両方によって発揮される。」英語原文："Trihexyphenidyl Hydrochloride is the substituted piperidine salt, 3-(1-piperidyl)- 1-phenylcyclohexyl-1-propanol hydrochloride, which exerts a direct inhibitory effect upon the parasympathetic nervous system. It also has a relaxing effect on smooth musculature; exerted both directly upon the muscle tissue itself and indirectly through an inhibitory effect upon the parasympathetic nervous system."（[DailyMed: trihexyphenidyl hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b60ef86c-b8b6-4530-baaf-d4671ce961af)、版 2026-07-23、参照日 2026-11-19）。既知の情報によると、トリヘキシフェニジルは中枢性のムスカリン受容体拮抗薬で、大脳基底核のコリン作動性の過活動を抑える薬剤です。パーキンソン病に加え、ジストニアやチックにも使われます。

ADHD との関連は間接的です。チックやジストニアを併発する病態を介した関連が想定されるにすぎず、ADHD の症状そのものを改善する直接的な証拠はありません。理論上は、中枢性の抗コリン作用がコリン作動系とドパミン系のバランスに影響する可能性があります。一方で、注意力や認知機能をかえって悪化させるおそれもあります。

そのため、機序的な妥当性は限定的で、慎重な解釈が必要です。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [21506147](https://pubmed.ncbi.nlm.nih.gov/21506147/) | 2011 | Case series | Movement Disorders | 原発性チック障害とジストニアを併発する患者の臨床像を報告した症例シリーズ。ADHD への効果を直接検討したものではない |

## 日本市販情報

現在、日本の承認には有効なものと薬価基準から削除済みのものがあります（件数はクイック概要を参照）。以下は主な承認です。

<!-- review:begin jp-lic-20261117-trihexyphenidyl-1 -->

> **確認による訂正（2026-11-17）**：元の記載は「現在、日本で有効な承認は 10 件あり、承認 10 件すべてが有効です。」でした。訂正：医薬品マスター（薬価基準収載品目）の 2026-11-12 全件ファイルでは、次の承認が経過措置期間満了などにより薬価基準から削除されています（620119919（廃止年月日 2026-09-30、後継コード 611240304））。薬価基準からの削除は承認の取消しを意味するものではなく、承認状況はこのデータでは確認できません。出典：[医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx)。

<!-- review:end jp-lic-20261117-trihexyphenidyl-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620119919 | トリヘキシフェニジル塩酸塩錠２ｍｇ「ニプロ」 | 薬価削除（2026-09-30、後継コード 611240304） |
| 610454002 | アーテン散１％ | 有効 |
| 620119930 | トリヘキシフェニジル塩酸塩錠２ｍｇ「ＮＩＧ」 | 有効 |
| 620119923 | トリヘキシフェニジル塩酸塩錠２ｍｇ「杏林」 | 有効 |
| 620119927 | トリヘキシフェニジル塩酸塩錠２ｍｇ「ＣＨ」 | 有効 |

上表はデータ上の 12 件のうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-trihexyphenidyl-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Trihexyphenidyl のデータには医薬品コードが 12 件あり、うち有効が 11 件、薬価基準から削除済みが 1 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 散１％ | 1 |
| 規格・剤形 | 錠２ｍｇ「ＮＩＧ」 | 1 |
| 規格・剤形 | 錠（２ｍｇ） | 1 |
| 規格・剤形 | 錠２ｍｇ「杏林」 | 1 |
| 規格・剤形 | 錠２ｍｇ「ＣＨ」 | 1 |
| 規格・剤形 | 錠２ｍｇ「アメル」 | 1 |
| 規格・剤形 | 錠 ２ｍｇ | 1 |
| 規格・剤形 | 錠２ｍｇ「タカタ」 | 1 |
| 規格・剤形 | ほか 3 種類 | 3 |
| 単剤／配合剤 | 単剤 | 11 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 11 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-trihexyphenidyl-1 -->

## 安全性に関する考慮事項

- **注意が必要な併存疾患（知識グラフ上の禁忌関連）**：添付文書の記載ではなく、TxGNN の知識グラフに基づく情報です。
  - 緑内障（開放隅角・閉塞隅角）
  - 前立腺肥大症
  - 重症筋無力症
  - 麻痺性イレウス
  - 潰瘍性大腸炎などの炎症性腸疾患
  - アカラシア
  - 心血管疾患（高血圧、低血圧、冠動脈疾患、心伝導障害）
  - 肝疾患、腎疾患
  - 慢性閉塞性肺疾患
- **薬物相互作用**：100 件の相互作用が検出されています。主なものは次のとおりです。
  - **重大 (Major)**：塩化カリウム、クエン酸カリウム
  - **中等度 (Moderate)**：他の抗コリン薬（アトロピン、スコポラミン、ジシクロミン、グリコピロニウム、トロスピウムなど）、モルヒネ、ロペラミド、メトクロプラミド

添付文書の警告・禁忌については、直接確認が必要です。

## 結論と次のステップ

**決定：Hold**

**理由：**
ADHD に対する臨床試験はなく、文献もチックとジストニアの症例シリーズ 1 編のみで、直接的な裏付けがありません。機序的にも間接的で、抗コリン作用が注意力や認知機能を悪化させる懸念があります。

<!-- review:begin jp-lic-20261106-trihexyphenidyl-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「機序的にも間接的で、抗コリン作用が注意力や認知機能を悪化させる懸念があります。さらに、日本では現在有効な承認がありません。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-trihexyphenidyl-1 -->

**進める場合に必要なもの：**
- PMDA の添付文書から警告・禁忌情報を取得し、安全性スクリーニングを行う
- 詳細な作用機序データ（MOA）を DrugBank などから補充する
- ADHD、特にチックやジストニアを併発する症例での有効性・認知機能への影響を評価する前臨床または臨床研究
- 日本での再販・剤形の状況の確認

なお、予測順位 2 位以下（顔指趾生殖器症候群、PLA2G6 関連神経変性症など）も、直接的な根拠は乏しい状況です。PLA2G6 関連神経変性症のみ、パーキンソニズムやジストニアへの対症的な効果が想定されるため、今後の研究課題として検討の余地があります。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「さらに、日本では現在有効な承認がありません」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-17 | 訂正：承認の件数・状態を医薬品マスターの最新収載状況に合わせました | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: trihexyphenidyl hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b60ef86c-b8b6-4530-baaf-d4671ce961af) |
| 2026-12-01 | クイック概要「既存適応症」：パーキンソン病治療薬、ムスカリン受容体拮抗薬（特発性パーキンソニズム、その他のパ…→特発性パーキンソニズム、その他のパーキンソニズム（脳炎後、動脈硬化性）、向精神薬… | 訂正 | [添付文書（効能または効果）：アーテン錠（2mg）（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00048189）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00048189)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：パーキンソン病治療薬、ムスカリン受容体拮抗薬（特発性パーキンソニズム、その他のパ…→特発性パーキンソニズム、その他のパーキンソニズム、向精神薬投与によるパーキンソニ… | 訂正 | [添付文書（効能または効果）：アーテン錠（2mg）（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00048189）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00048189)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 11 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：アーテン、セドリーナ、パーキネス

**販売名（規格別）**：アーテン散1%、アーテン錠(2mg)、トリヘキシフェニジル塩酸塩散1%、トリヘキシフェニジル塩酸塩錠 2mg、トリヘキシフェニジル塩酸塩錠2mg
<!-- brand-names:end -->

