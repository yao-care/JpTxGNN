---
layout: default
title: Levofloxacin
parent: モデル予測のみ
nav_order: 185
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-01
monitor_inn: "Levofloxacin"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia", "blood group incompatibility", "premalignant hematological system disease", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy", "congenital hematological disorder"]
description: "Levofloxacin：予測新適応症は点状表層角結膜炎 (punctate epithelial keratoconjunctivitis)（エビデンスレベル L5）。薬価基準の品目：21 件以上"
---

# Levofloxacin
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

## Levofloxacin: 点状表層角結膜炎 (punctate epithelial keratoconjunctivitis)
{: .text-alpha }

## 一言要約

レボフロキサシンは、細菌の核酸合成を阻害するフルオロキノロン系抗菌薬です。
TxGNN モデルは**点状表層角結膜炎 (punctate epithelial keratoconjunctivitis)** に有効である可能性を予測しています。
ただし、この疾患を直接検討した臨床試験はなく、関連する文献は **1 編**（マイクロスポリジウム性角結膜炎の集団発生報告）のみです。エビデンスは限定的です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 内服・注射：感性菌による皮膚感染症、呼吸器感染症（肺炎、急性気管支炎等）、尿路感染症、前立腺炎、胆嚢炎・胆管炎、感染性腸炎、腸チフス、婦人科・耳鼻科・歯科領域の感染症、炭疽、ペスト、肺結核等の各種感染症／点眼：眼瞼炎、涙嚢炎、麦粒腫、結膜炎、瞼板腺炎、角膜炎、眼科周術期の無菌化療法／耳科用：外耳炎、中耳炎 |
| 予測新規適応症 | 点状表層角結膜炎 (punctate epithelial keratoconjunctivitis) |
| TxGNN 予測スコア | 0.9992 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 19 件以上） |
| 承認番号数 | 21 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-levofloxacin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（クラビット錠250mg、クラビット点滴静注バッグ500mg／100mL、クラビット点眼液1.5％ 等）の効能又は効果は「内服・注射：感性菌による皮膚感染症、呼吸器感染症（肺炎、急性気管支炎等）、尿路感染症、前立腺炎、胆嚢炎・胆管炎、感染性腸炎、腸チフス、婦人科・耳鼻科・歯科領域の感染症、炭疽、ペスト、肺結核等の各種感染症／点眼：眼瞼炎、涙嚢炎、麦粒腫、結膜炎、瞼板腺炎、角膜炎、眼科周術期の無菌化療法／耳科用：外耳炎、中耳炎」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：クラビット錠250mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00056893、2023年3月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00056893)；[添付文書（効能又は効果）：クラビット点滴静注バッグ500mg／100mL 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00059158、2020年8月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00059158)；[添付文書（効能又は効果）：クラビット点眼液1.5％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00059439、2020年12月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00059439)；[添付文書（効能又は効果）：コムレクス耳科用液1.5％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00070814、2025年2月 改訂（第6版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00070814)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-levofloxacin-1 -->

## この予測が妥当である理由

米国 FDA が承認した Levofloxacin の添付文書（Prescribing Information）の「Mechanism of Action」および「Microbiology」の項によると（非公式訳）、「レボフロキサシンはフルオロキノロン系抗菌薬の一つである。[…] レボフロキサシンは、キノロン系抗菌薬であるラセミ体オフロキサシンのL-異性体である。オフロキサシンの抗菌活性は主にL-異性体に存在する。レボフロキサシン及び他のフルオロキノロン系抗菌薬の作用機序には、DNAの複製、転写、修復及び組換えに必要な酵素である細菌のトポイソメラーゼIV及びDNAジャイレース（いずれもII型トポイソメラーゼ）の阻害が関与している。」英語原文："Levofloxacin is a member of the fluoroquinolone class of antibacterial agents. […] Levofloxacin is the L-isomer of the racemate, ofloxacin, a quinolone antimicrobial agent. The antibacterial activity of ofloxacin resides primarily in the L-isomer. The mechanism of action of levofloxacin and other fluoroquinolone antimicrobials involves inhibition of bacterial topoisomerase IV and DNA gyrase (both of which are type II topoisomerases), enzymes required for DNA replication, transcription, repair and recombination."（[DailyMed: levofloxacin prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=814450ae-439e-4a5d-8c60-9b21b6f14be5)、版 2026-11-05、参照日 2026-11-19）。ただし、レボフロキサシンは細菌の DNA ジャイレースとトポイソメラーゼ IV を阻害する抗菌薬です。日本では点眼剤を含む複数の剤形が市販されており、眼科領域での使用実績があります。この点が、眼表面の疾患にも適用できるのではないかというモデル予測の背景と考えられます。

一方で、関連づけられた唯一の報告はマイクロスポリジウム（真核生物）による角結膜炎です。この病原体は、レボフロキサシンの標的である細菌酵素を持ちません。したがって、機序面での裏付けは弱いと判断します。点状表層角結膜炎は、ウイルス、微生物、眼表面の障害など原因が多様です。細菌性の病態に限って、抗菌作用が意味を持つ可能性があります。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [30055152](https://pubmed.ncbi.nlm.nih.gov/30055152/) | 2018 | Case series | American Journal of Ophthalmology | 台湾のプール水の汚染に関連したマイクロスポリジウム性角結膜炎の集団発生を報告。レボフロキサシンの有効性を検証した研究ではない |

<!-- review:begin jp-lt-20261225-levofloxacin-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Levofloxacin を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT02735707](https://clinicaltrials.gov/study/NCT02735707) | Randomized, Embedded, Multifactorial Adaptive Platform Trial for Community- Acquired Pneumonia | Phase 3 | Recruiting | 20000 | St Marianna University School of Medicine • Yokohama City University Hospital • St. Marianna University Yokohama City Seibu Hospital ほか 7 施設 | 2016-04-11 – 2029-02 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 1 件のうち 1 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-levofloxacin-1 -->

## 日本市販情報

日本では、レボフロキサシンを有効成分とする錠剤、点眼液、点滴静注製剤が市販されています。以下は主要な承認の抜粋で、一覧は一部のみです。

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 621925701 | クラビット錠２５０ｍｇ （レボフロキサシンとして） | 有効 |
| 672061301 | クラビット点眼液１．５％（選） | 有効 |
| 622260401 | レボフロキサシン点眼液１．５％「科研」 | 薬価削除（2026-03-31） |
| 622388901 | レボフロキサシン錠５００ｍｇ「ケミファ」 レボフロキサシンとして | 有効 |
| 622096701 | レボフロキサシン点眼液０．５％「ＴＳ」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-levofloxacin-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Levofloxacin のデータには医薬品コードが 21 件あり、うち有効が 19 件、薬価基準から削除済みが 2 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 液０．５％「ＴＳ」 | 1 |
| 規格・剤形 | 液０．５％「日新」 | 1 |
| 規格・剤形 | 液１．５％「ニプロ」 | 1 |
| 規格・剤形 | 錠２５０ｍｇ「トーワ」 レボフロキサシンとして | 1 |
| 規格・剤形 | 液１．５％「杏林」 | 1 |
| 規格・剤形 | 液１．５％「ＦＦＰ」 | 1 |
| 規格・剤形 | 液１．５％「ＴＳ」 | 1 |
| 規格・剤形 | 液１．５％（選） | 1 |
| 規格・剤形 | ほか 11 種類 | 11 |
| 単剤／配合剤 | 単剤 | 19 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 19 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-levofloxacin-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：相互作用データベースで 100 件の該当があります。主なものは次のとおりです。
  - **Major**：トラマドール、ヒドロコルチゾン
  - **Moderate**：メトホルミン、ピオグリタゾン、イブプロフェン、ケトロラク、ファモチジン、サルブタモール、ホルモテロールなど
- 上記以外の警告・禁忌については、添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 予測スコアは高いものの、点状表層角結膜炎を直接検討した臨床試験や文献はなく、エビデンスは L5（モデル予測のみ）です。
- 関連する報告は非細菌性の病原体によるもので、抗菌薬の作用機序では説明しにくい状況です。

**進める場合に必要なもの：**
- 点状表層角結膜炎に対するレボフロキサシン（特に点眼剤）の有効性を直接検討した臨床研究・文献の収集
- 原因別（細菌性かどうか）の対象集団と、機序上の位置づけの整理
- 詳細な作用機序データ（MOA）の補充
- 添付文書の警告・禁忌の確認（安全性スクリーニング用）

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: levofloxacin prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=814450ae-439e-4a5d-8c60-9b21b6f14be5) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→内服・注射：感性菌による皮膚感染症、呼吸器感染症（肺炎、急性気管支炎等）、尿路感染症、前立… | 訂正 | [添付文書（効能又は効果）：クラビット錠250mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00056893、2023年3月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00056893)；[添付文書（効能又は効果）：クラビット点滴静注バッグ500mg／100mL 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00059158、2020年8月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00059158)；[添付文書（効能又は効果）：クラビット点眼液1.5％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00059439、2020年12月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00059439)；[添付文書（効能又は効果）：コムレクス耳科用液1.5％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00070814、2025年2月 改訂（第6版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00070814)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 19 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 1 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：クラビット、コムレクス

**販売名（規格別）**：クラビット点滴静注500mg/20mL、クラビット点滴静注バッグ500mg/100mL、クラビット点眼液0.5%、クラビット点眼液1.5%、クラビット細粒10% 100mg(レボフロキサシンとして)、クラビット錠250mg (レボフロキサシンとして)、クラビット錠500mg (レボフロキサシンとして)、レボフロキサシン0.5%1mL点眼液、レボフロキサシン1.5%1mL点眼液、レボフロキサシン500mg錠 (レボフロキサシンとして)、レボフロキサシンOD錠250mgトーワ(レボフロキサシンとして)、レボフロキサシン内用液250mgトーワ10mLレボフロキサシン、レボフロキサシン点滴静注500mg/20mL、レボフロキサシン点滴静注バッグ500mg/100mL、レボフロキサシン点滴静注バッグ500mg 100mL、レボフロキサシン点眼液0.5%、レボフロキサシン点眼液1.5%、レボフロキサシン粒状錠250mgモチダ(レボフロキサシンとして)、レボフロキサシン粒状錠500mgモチダ(レボフロキサシンとして)、レボフロキサシン細粒10%DSEP100mg(レボフロキサシン)、レボフロキサシン錠250mg (レボフロキサシンとして)、レボフロキサシン錠250mg レボフロキサシンとして、レボフロキサシン錠500mg (レボフロキサシンとして)、レボフロキサシン錠500mg レボフロキサシンとして
<!-- brand-names:end -->

