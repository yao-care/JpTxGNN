---
layout: default
title: Voglibose
parent: モデル予測のみ
nav_order: 339
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-08
monitor_inn: "Voglibose"
predicted_indications: ["hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "autoimmune oophoritis", "diffuse alopecia areata", "IDDM 1", "Wolman disease with hypolipoproteinemia and acanthocytosis", "familial apolipoprotein C-II deficiency", "cholesteryl ester storage disease", "opsismodysplasia"]
description: "Voglibose：予測新適応症は頭皮の単純性乏毛症 (hypotrichosis simplex of the scalp)（スコア第1位）。エビデンスのある代表候補は1型糖尿病 (hypotrichosis simplex of the scalp)（エビデンスレベル L5）。薬価基準の品目：25 件以上"
---

# Voglibose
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

## Voglibose: 頭皮の単純性乏毛症 (hypotrichosis simplex of the scalp)（スコア第1位）。エビデンスのある代表候補は1型糖尿病 (hypotrichosis simplex of the scalp)
{: .text-alpha }

## 一言要約

ボグリボースは α-グルコシダーゼ阻害薬で、元々は糖尿病（2型糖尿病）の治療に使用されていました。
TxGNN モデルの予測スコア第1位は**頭皮の単純性乏毛症 (hypotrichosis simplex of the scalp)** ですが、これを支持する研究はなく、臨床的に意味のある候補は第2位の**1型糖尿病 (type 1 diabetes mellitus)** です。
1型糖尿病については臨床試験は **0 件**で、**3 編の文献**（小規模コホート研究を含む）があるのみです。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 糖尿病の食後過血糖の改善（食事療法・運動療法等で十分な効果が得られない場合に限る）／耐糖能異常における2型糖尿病の発症抑制（0.2mg製剤のみ） |
| 予測新規適応症 | 頭皮の単純性乏毛症 (hypotrichosis simplex of the scalp)（スコア第1位）。エビデンスのある代表候補は1型糖尿病 (hypotrichosis simplex of the scalp) |
| TxGNN 予測スコア | 0.9986 |
| エビデンスレベル | L5（乏毛症）／L3（1型糖尿病） |
| 日本市販状況 | 販売中（有効な承認 21 件以上） |
| 承認番号数 | 25 件以上 |
| 推奨決定 | Hold（乏毛症）／Hold（1型糖尿病は研究課題として位置づけ） |

<!-- review:begin jp-lic-20261201n-voglibose-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（ベイスンOD錠0.2）の効能又は効果は「糖尿病の食後過血糖の改善（食事療法・運動療法等で十分な効果が得られない場合に限る）／耐糖能異常における2型糖尿病の発症抑制（0.2mg製剤のみ）」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ベイスンOD錠0.2 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00050134、2026年3月 改訂（第5版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00050134)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-voglibose-1 -->

## この予測が妥当である理由

ChEMBL（EMBL-EBI）に登録されている Voglibose の作用機序（非公式訳）：「α-グルコシダーゼ阻害薬」。英語原文："Alpha glucosidase inhibitor"（[ChEMBL CHEMBL476960 (voglibose): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL476960)、CC BY-SA 3.0、参照日 2026-11-19）。既知の情報によると、ボグリボースは小腸の α-グルコシダーゼを阻害して糖質の吸収を遅らせ、食後の血糖上昇を抑える薬剤です。

**第1位の乏毛症**：遺伝性の毛包疾患と α-グルコシダーゼ阻害との間に、妥当な機序的関連は見つかっていません。このスコアは TxGNN モデル（深層学習）によるもので、関連疾患間でモデルが学習した類似性を反映している可能性があり、生物学的な証拠ではありません。臨床試験も文献もありません。第3位以降の先天性乏毛症・稗粒腫、自己免疫性卵巣炎、びまん性円形脱毛症、リソソーム病や脂質代謝異常、骨異形成症なども同様で、機序的な裏づけはありません。

**1型糖尿病**：既存適応症の2型糖尿病と同じく血糖管理が主題で、機序的に最も筋が通ります。食後高血糖を抑えることで、インスリン強化療法中の患者の補助的な血糖管理に役立つ可能性があります。夕食前投与で夜間低血糖が改善したとする小規模な報告があります。ただし、これはインスリン療法の補助という位置づけで、病態そのものを治療するものではありません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

1型糖尿病（第2位）に関する文献です。第6位の「IDDM 1」は1型糖尿病の同義語で、同じ文献が該当します。

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [10778865](https://pubmed.ncbi.nlm.nih.gov/10778865/) | 2000 | コホート研究 | Metabolism | インスリン強化療法中の1型糖尿病患者10例で、夕食直前にボグリボース 0.3 mg を5日間投与し、夜間低血糖の改善を評価 |
| [39723258](https://pubmed.ncbi.nlm.nih.gov/39723258/) | 2024 | Review | Frontiers in Pharmacology | 1型・2型糖尿病患者の歯科インプラント成績に対する糖尿病治療薬の影響を総括したレビュー（ボグリボースに特化した内容ではない） |
| [9778959](https://pubmed.ncbi.nlm.nih.gov/9778959/) | 1998 | 症例報告 | 日本老年医学会雑誌 | 関節リウマチと橋本病を合併した、79歳女性の緩徐進行1型糖尿病（SPIDDM）の症例報告 |

<!-- review:begin jp-lt-20261225-voglibose-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Voglibose を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT01309698](https://clinicaltrials.gov/study/NCT01309698) | Drug Interaction of Vildagliptin (LAF237) With Voglibose in Japanese Patients With Type 2 Diabetes | Phase 4 | Completed | 24 | Novartis Investigative Site | 2011-02 |
| [NCT00654381](https://clinicaltrials.gov/study/NCT00654381) | Japanese P III vs Voglibose and Placebo | Phase 3 | Completed | 561 | 1218.23.05 Boehringer Ingelheim Investigational Site • 1218.23.06 Boehringer Ingelheim Investigational Site • 1218.23.21 Boehringer Ingelheim Investigational Site ほか 44 施設 | 2008-04 |
| [NCT01263470](https://clinicaltrials.gov/study/NCT01263470) | Efficacy and Safety of Alogliptin in Participants With Type 2 Diabetes in Japan | Phase 2 | Completed | 480 | Okayama | 2007-01 – 2007-12 |
| [NCT00212017](https://clinicaltrials.gov/study/NCT00212017) | Assessment of an Alpha-glucosidase Inhibitor to Block Cardiac Events in Patients With MI and IGT | N/A | Terminated | 3000 | National Cardiovascular Center | 2005-04 – 2017-08 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 4 件のうち 4 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-voglibose-1 -->

## 日本市販情報

以下は主な記録です。

<!-- review:begin jp-lic-20261106-voglibose-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「現在、有効な承認は残っておらず、20 件すべてが整理済み（取り消し・失効）です。以下は主な記録です。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-voglibose-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 670406390 | ベイスン錠０．２ ０．２ｍｇ（選） | 有効 |
| 622662801 | ボグリボース錠０．３ｍｇ「武田テバ」 | 有効 |
| 621689001 | ボグリボース錠０．２ｍｇ「ＹＤ」 | 有効 |
| 621690402 | ボグリボース錠０．２ｍｇ「杏林」 | 有効 |
| 621673601 | ボグリボース錠０．３ｍｇ「日医工」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-voglibose-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Voglibose のデータには医薬品コードが 25 件あり、うち有効が 21 件、薬価基準から削除済みが 4 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠 | 3 |
| 規格・剤形 | 錠０．２ｍｇ「ＴＳＰ」 | 2 |
| 規格・剤形 | 錠０．３ｍｇ「ＴＳＰ」 | 2 |
| 規格・剤形 | 錠０．２ｍｇ「ケミファ」 | 1 |
| 規格・剤形 | 錠０．２ｍｇ「ＹＤ」 | 1 |
| 規格・剤形 | 錠０．３ｍｇ「武田テバ」 | 1 |
| 規格・剤形 | 錠０．２ ０．２ｍｇ（選） | 1 |
| 規格・剤形 | 錠０．３ｍｇ「ケミファ」 | 1 |
| 規格・剤形 | ほか 9 種類 | 9 |
| 単剤／配合剤 | 単剤 | 21 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 21 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-voglibose-1 -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連疾患**（添付文書の記載ではなく、TxGNN の知識グラフに基づく）：末梢神経系疾患、末梢神経障害、腎機能障害
- **薬物相互作用**：今回のデータでは該当する相互作用は確認されませんでした。

警告・禁忌の詳細については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 予測スコア第1位の乏毛症など、大半の候補は臨床試験も文献もなく、機序的な裏づけもないモデル予測のみ（L5）です。
- 1型糖尿病は小規模なコホート研究と症例報告があるもののエビデンスは限定的（L3）で、インスリン療法の補助という位置づけに留まるため、現時点では研究課題として扱うのが妥当です。

<!-- review:begin jp-lic-20261106-voglibose-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「1型糖尿病は小規模なコホート研究と症例報告があるもののエビデンスは限定的（L3）で、インスリン療法の補助という位置づけに留まるため、現時点では研究課題として扱うのが妥当です。／日本では現行の有効な承認がなく、添付文書の警告・禁忌も未確認です。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-voglibose-2 -->

**進める場合に必要なもの：**
- PMDA の添付文書（警告・禁忌）の取得と確認（安全性スクリーニングに必須）
- DrugBank からの作用機序（MOA）データの補完
- 1型糖尿病について、夜間低血糖や食後血糖管理に関する、より大規模な対照試験の探索または設計
- 日本での販売状況と流通の再確認

<!-- review:begin jp-lic-20261106-voglibose-3 -->

> **確認による訂正（2026-11-06）**：元の記載は「日本での販売状況と流通の再確認（承認が整理済みのため）」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-voglibose-3 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「現在、有効な承認は残っておらず、20 件すべてが整理済み（取り消し・失効）です」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「日本では現行の有効な承認がなく、添付文書の警告・禁忌も未確認です」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「承認が整理済みのため」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を ChEMBL データベースの抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え（2026-11-20 改訂、旧版は記録に保存） | [ChEMBL CHEMBL476960 (voglibose): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL476960) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→糖尿病の食後過血糖の改善（食事療法・運動療法等で十分な効果が得られない場合に限る）／耐糖能… | 訂正 | [添付文書（効能又は効果）：ベイスンOD錠0.2 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00050134、2026年3月 改訂（第5版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00050134)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 21 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 4 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ベイスン

**販売名（規格別）**：ベイスンOD錠0.2 0.2mg、ベイスンOD錠0.3 0.3mg、ベイスン錠0.2 0.2mg、ベイスン錠0.3 0.3mg、ボグリボース0.2mg口腔内崩壊錠、ボグリボース0.2mg錠、ボグリボース0.3mg口腔内崩壊錠、ボグリボース0.3mg錠、ボグリボースODフィルム0.2 0.2mg、ボグリボースODフィルム0.3 0.3mg、ボグリボースOD錠0.2mg、ボグリボースOD錠0.3mg、ボグリボース錠0.2mg、ボグリボース錠0.3mg
<!-- brand-names:end -->

