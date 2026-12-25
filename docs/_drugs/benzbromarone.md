---
layout: default
title: Benzbromarone
parent: モデル予測のみ
nav_order: 40
evidence_level: L5
indication_count: 1
monitor_inn: "benzbromarone"
predicted_indications: ["hypouricemia, renal"]
last_modified_at: 2026-12-01
description: "Benzbromarone：予測新適応症は腎性低尿酸血症 (Hypouricemia, Renal)（エビデンスレベル L5）。既存適応症：痛風、高尿酸血症を伴う高血圧症における高尿酸血症の改善"
---

# Benzbromarone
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

## ベンズブロマロン：痛風から腎性低尿酸血症へ
{: .text-alpha }

## 一言要約

ベンズブロマロンは尿酸排泄促進薬で、元々痛風の治療に使用されていました。
TxGNN モデルは**腎性低尿酸血症 (Hypouricemia, Renal)** に有効である可能性を予測していますが、作用機序の面ではむしろ病態を悪化させる方向であり、この予測は治療効果を示すものとは考えにくい状況です。
現在、関連する臨床試験はなく、**20 編の文献**は診断検査や症例報告が中心で、治療効果を支持するものではありません。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 痛風、高尿酸血症を伴う高血圧症における高尿酸血症の改善 |
| 予測新規適応症 | 腎性低尿酸血症 (Hypouricemia, Renal) |
| TxGNN 予測スコア | 0.9907 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 10 件／全 10 件） |
| 承認番号数 | 10 件（有効 10 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201o-benzbromarone-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／痛風（尿酸排泄促進薬）」でした。訂正：添付文書（ユリノーム錠50mg）の効能・効果は「痛風、高尿酸血症を伴う高血圧症における高尿酸血症の改善」です。「痛風（尿酸排泄促進薬）」は効能・効果の一部しか載せていないか、薬効分類名を含んでいます（2026-12-01 確認）。出典：[添付文書（効能または効果）：ユリノーム錠50mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00050635）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00050635)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-benzbromarone-1 -->

## この予測が妥当でない可能性が高い理由

ChEMBL（EMBL-EBI）に登録されている Benzbromarone の作用機序（非公式訳）：「溶質輸送体ファミリー22メンバー12阻害薬」。英語原文："Solute carrier family 22 member 12 inhibitor"（[ChEMBL CHEMBL388590 (benzbromarone): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL388590)、CC BY-SA 3.0、参照日 2026-11-19）。ただし、ベンズブロマロンは URAT1 (SLC22A12) を阻害して腎臓での尿酸排泄を高める尿酸排泄促進薬として知られています。

遺伝性の腎性低尿酸血症は、URAT1 の機能喪失型変異により、尿酸が尿中に過剰に失われることで起こります。ベンズブロマロンの作用はこの病態をさらに悪化させる方向であり、治療薬としては機序的に不整合です。

TxGNN の高スコアは、薬物・標的・疾患の関連性を反映したもので、治療的な関連を示したものではない可能性が高いと考えられます。文献でも、ベンズブロマロンは治療ではなく、尿酸輸送欠損の型を判別する負荷試験（ピラジナミドとの併用試験）に使われています。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [31650389](https://pubmed.ncbi.nlm.nih.gov/31650389/) | 2020 | Review | Clin Rheumatol | リウマチ医向けの低尿酸血症の総説（病因分類と最新知見） |
| [8976099](https://pubmed.ncbi.nlm.nih.gov/8976099/) | 1996 | Review | Nihon Rinsho | 尿酸代謝異常の概念と分類（高尿酸血症・低尿酸血症） |
| [14694169](https://pubmed.ncbi.nlm.nih.gov/14694169/) | 2004 | Case series | J Am Soc Nephrol | 日本人の腎性低尿酸血症患者における URAT1 遺伝子変異と尿酸排泄の関係 |
| [14655203](https://pubmed.ncbi.nlm.nih.gov/14655203/) | 2003 | Case series | Am J Kidney Dis | 遺伝性腎性低尿酸血症の兄弟 2 例における運動後急性腎不全 |
| [10879667](https://pubmed.ncbi.nlm.nih.gov/10879667/) | 2000 | Case series | Clin Nephrol | 運動後急性腎不全と慢性腎機能障害を伴う腎性低尿酸血症 |
| [12862209](https://pubmed.ncbi.nlm.nih.gov/12862209/) | 2003 | Case series | Hypertens Res | ロサルタン等の降圧治療中に運動後急性腎不全を発症した特発性腎性低尿酸血症 |
| [4009341](https://pubmed.ncbi.nlm.nih.gov/4009341/) | 1985 | Case series | J Pediatr | 小児の遺伝性腎性低尿酸血症。ピラジナミドとベンズブロマロンでクリアランス比は変化せず |
| [8863890](https://pubmed.ncbi.nlm.nih.gov/8863890/) | 1996 | Case series | Acta Paediatr | 運動後急性腎不全を繰り返した症例。ベンズブロマロン/ピラジナミド試験で再吸収欠損を示唆 |
| [8893184](https://pubmed.ncbi.nlm.nih.gov/8893184/) | 1996 | Case series | Nephron | ファンコニ症候群に伴う著明な腎性低尿酸血症での尿酸輸送の解析 |
| [3380222](https://pubmed.ncbi.nlm.nih.gov/3380222/) | 1988 | Case series | Nephron | 孤立性の腎尿酸輸送欠損。ベンズブロマロン投与でさらに尿酸クリアランスが上昇 |

<!-- review:begin jp-lt-20261225-benzbromarone-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Benzbromarone を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT00422318](https://clinicaltrials.gov/study/NCT00422318) | Treatment of Hyperuricemia in Patients With Heart Failure | Phase 4 | Completed | – | Tottori University Hospital | 2004-01 – 2005-12 |
| [NCT03100318](https://clinicaltrials.gov/study/NCT03100318) | Benzbromarone-Controlled, Double-Blind, Comparative Study of FYU-981 in Hyperuricemia With or Without Gout | Phase 3 | Completed | 201 | Tokyo | 2017-04-01 – 2018-08-31 |
| [NCT02317861](https://clinicaltrials.gov/study/NCT02317861) | A PD/Safety Study of RDEA3170 in Combination With Febuxostat for Treating Gout or Asymptomatic Hyperuricemia Patients | Phase 1/2 | Completed | 110 | Research Site | 2014-12 – 2015-06 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 3 件のうち 3 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-benzbromarone-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620002547 | ユリノーム錠２５ｍｇ | 有効 |
| 620002548 | ユリノーム錠５０ｍｇ | 有効 |
| 621907601 | ベンズブロマロン錠２５ｍｇ「トーワ」 | 有効 |
| 622103003 | ベンズブロマロン錠２５ｍｇ「ＮＩＧ」 | 有効 |
| 620857306 | ベンズブロマロン錠５０ｍｇ「トーワ」 | 有効 |

上表はデータ上の 10 件のうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lic-20261201s-benzbromarone-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「販売承認 10 件のうち 10 件が有効です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-benzbromarone-1 -->

<!-- review:begin jp-lf-20261225-benzbromarone-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Benzbromarone のデータには医薬品コードが 10 件あり、うち有効が 10 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠 | 2 |
| 規格・剤形 | 錠５０ｍｇ「ＮＩＧ」 | 1 |
| 規格・剤形 | 錠２５ｍｇ | 1 |
| 規格・剤形 | 錠２５ｍｇ「トーワ」 | 1 |
| 規格・剤形 | 錠５０ｍｇ | 1 |
| 規格・剤形 | 錠５０ｍｇ（選） | 1 |
| 規格・剤形 | 錠２５ｍｇ（選） | 1 |
| 規格・剤形 | 錠２５ｍｇ「ＮＩＧ」 | 1 |
| 規格・剤形 | ほか 1 種類 | 1 |
| 単剤／配合剤 | 単剤 | 10 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 10 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-benzbromarone-1 -->

## 安全性に関する考慮事項

安全性情報については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
ベンズブロマロンは URAT1 を阻害して尿酸排泄を促進する薬であり、URAT1 機能喪失が原因の腎性低尿酸血症を悪化させる方向に働くため、機序的に治療効果は期待できません。臨床試験もなく、文献は診断試験や症例報告のみで、エビデンスはモデル予測のみ (L5) です。

**進める場合に必要なもの：**
- 詳細な薬物作用機序データ（MOA）の確認
- 添付文書の警告・禁忌情報の取得
- 予測が治療的関連ではなく、薬物・標的・疾患の関連に由来するのかの再検証
- 再評価する場合は、同じ標的の別の疾患（例：高尿酸血症関連）での適応可能性の検討

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を ChEMBL データベースの抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え（2026-11-20 改訂、旧版は記録に保存） | [ChEMBL CHEMBL388590 (benzbromarone): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL388590) |
| 2026-12-01 | 「販売承認 10 件のうち 10 件が有効です。」→（削除） | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：痛風（尿酸排泄促進薬）→痛風、高尿酸血症を伴う高血圧症における高尿酸血症の改善 | 訂正 | [添付文書（効能または効果）：ユリノーム錠50mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00050635）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00050635)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：痛風（尿酸排泄促進薬）→痛風、高尿酸血症を伴う高血圧症における高尿酸血症の改善 | 訂正 | [添付文書（効能または効果）：ユリノーム錠50mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00050635）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00050635)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 10 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 3 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ユリノーム

**販売名（規格別）**：ベンズブロマロン25mg錠、ベンズブロマロン50mg錠、ベンズブロマロン錠25mg、ベンズブロマロン錠50mg、ユリノーム錠25mg、ユリノーム錠50mg
<!-- brand-names:end -->

