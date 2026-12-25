---
layout: default
title: Vancomycin
parent: モデル予測のみ
nav_order: 332
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Vancomycin：予測新適応症はびまん型強皮症 (Diffuse Scleroderma)（エビデンスレベル L5）。既存適応症：MRSA 感染症、ペニシリン耐性肺炎球菌感染症、メチシリン耐性表皮ブドウ球菌感染症、感染性心内膜炎、結膜炎、眼瞼炎…"
monitor_inn: "Vancomycin"
predicted_indications: ["diffuse scleroderma", "paratyphoid fever", "salmonellosis", "congenital analbuminemia", "polyclonal hyperviscosity syndrome", "hyperamylasemia", "typhoid fever", "blood group incompatibility", "streptococcal pneumonia", "premalignant hematological system disease"]
---

# Vancomycin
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

## バンコマイシン：細菌感染症（MRSA・C. difficile 腸炎など）からびまん型強皮症へ
{: .text-alpha }

## 一言要約

バンコマイシンは細胞壁合成を阻害するグリコペプチド系抗生物質で、元々メチシリン耐性黄色ブドウ球菌（MRSA）感染症やクロストリジウム・ディフィシル腸炎などの治療に使用されていました。
TxGNN モデルは**びまん型強皮症 (diffuse scleroderma)** に有効である可能性を予測していますが、臨床試験は **0 件**、関連文献も **1 編**（症例報告で、薬効を支持する内容ではありません）にとどまります。
機序的な裏付けもなく、現時点ではモデル予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | MRSA 感染症、ペニシリン耐性肺炎球菌感染症、メチシリン耐性表皮ブドウ球菌感染症、感染性心内膜炎、結膜炎、眼瞼炎、クロストリジウム・ディフィシルによる感染性腸炎（偽膜性大腸炎を含む） |
| 予測新規適応症 | びまん型強皮症 (Diffuse Scleroderma) |
| TxGNN 予測スコア | 0.9992 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 15 件／全 15 件） |
| 承認番号数 | 15 件（有効 15 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Vancomycin の添付文書（Prescribing Information）の「Mechanism of Action」および「Microbiology」の項によると（非公式訳）、「バンコマイシンは抗菌薬である。[…] バンコマイシンの殺菌作用は主に細胞壁生合成の阻害によるものである。さらに、バンコマイシンは細菌の細胞膜透過性及びRNA合成を変化させる。」英語原文："Vancomycin is an antibacterial drug. […] The bactericidal action of vancomycin results primarily from inhibition of cell-wall biosynthesis. In addition, vancomycin alters bacterial-cell-membrane permeability and RNA synthesis."（[DailyMed: Tyzavan (vancomycin) prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=72e9c5e2-07cc-4a8b-ba64-b2e7619ea560)、版 2026-08-19、参照日 2026-11-19）。既知の情報によると、バンコマイシンはペプチドグリカン前駆体の D-Ala-D-Ala 末端に結合して細菌の細胞壁合成を阻害するグリコペプチド系抗生物質で、グラム陽性菌に対して有効性が確立されています。

一方、強皮症は線維化・血管障害・自己免疫を特徴とする疾患です。バンコマイシンには、強皮症に関連する抗線維化作用や免疫調節作用は知られていません。そのため、今回の予測は機序的に支持されません。

TxGNN のスコアは高い（0.9992）ものの、これは TxGNN モデル（深層学習）が学習した関連疾患間の類似性を反映している可能性があるもので、生物学的な根拠ではありません。実際の研究による裏付けは確認できませんでした。

なお、予測上位の他の候補（パラチフス、サルモネラ症、腸チフスなど）も、グラム陰性菌はバンコマイシンの抗菌スペクトル外であり、同様に機序的根拠がありません。肺炎球菌肺炎は機序的に妥当ですが、既存適応（ペニシリン耐性肺炎球菌感染症）と重複しており、真の再利用シグナルではありません。

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [31541072](https://pubmed.ncbi.nlm.nih.gov/31541072/) | 2019 | 症例集積 | The American Journal of Case Reports | 敗血症と好酸球増多を伴うびまん性剥脱性皮疹（紅皮症）の症例報告。強皮症に対するバンコマイシンの有効性を示すものではない |

臨床試験については、現在、関連する臨床試験の登録はありません。

<!-- review:begin jp-lt-20261225-vancomycin-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Vancomycin を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT02179658](https://clinicaltrials.gov/study/NCT02179658) | A Study to Compare Safety and Efficacy of OPT-80(Fidaxomicin) With Vancomycin in Subjects With Clostridium Difficile-associated Diarrhea (CDAD) | Phase 3 | Completed | 210 | Chugoku • Chūbu • Hokkaido ほか 4 施設 | 2014-06-23 – 2016-09-08 |
| [NCT07913347](https://clinicaltrials.gov/study/NCT07913347) | Safety, Dosage, and Microbiome Engraftment Study of MGT-006 for Ulcerative Colitis (ROOT Study) | Phase 1/2 | Recruiting | 54 | Fukuoka University Hospital • Sapporo Medical University Hospital • Kawasaki Medical School Hospital ほか 6 施設 | 2026-07-09 – 2028-09-30 |
| [NCT01918813](https://clinicaltrials.gov/study/NCT01918813) | Risk of Methicillin-resistant S.Aureus (MRSA) Infections in MRSA Carrier Under Introduction of Rapid MRSA Screening | N/A | Completed | 662 | Hyogo College of Medicine | 2009-11 – 2012-02 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 3 件のうち 3 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-vancomycin-1 -->

## 日本市販情報

件数と状態はクイック概要と下表のとおりです。主な承認は以下のとおりです。

<!-- review:begin jp-lic-20261201s-vancomycin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本の承認 15 件はすべて有効で、現在市販されています。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-vancomycin-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 621897303 | バンコマイシン塩酸塩散０．５ｇ「ＮＩＧ」 ５００ｍｇ | 有効 |
| 622852701 | バンコマイシン塩酸塩散０．５ｇ「明治」 ５００ｍｇ | 有効 |
| 621738804 | バンコマイシン塩酸塩散０．５ｇ「ＶＴＲＳ」 ５００ｍｇ | 有効 |
| 620008047 | バンコマイシン塩酸塩散０．５ｇ「サワイ」 ５００ｍｇ | 有効 |
| 621971901 | バンコマイシン眼軟膏１％ | 有効 |

上表はデータ上の 15 件のうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-vancomycin-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Vancomycin のデータには医薬品コードが 15 件あり、うち有効が 15 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 注用０．５ｇ「明治」 | 1 |
| 規格・剤形 | 散０．５ｇ「ＮＩＧ」 ５００ｍｇ | 1 |
| 規格・剤形 | 散０．５ｇ「明治」 ５００ｍｇ | 1 |
| 規格・剤形 | 注用０．５ｇ「ＶＴＲＳ」 | 1 |
| 規格・剤形 | 散０．５ｇ「ＶＴＲＳ」 ５００ｍｇ | 1 |
| 規格・剤形 | 注用０．５ｇ「ＮＩＧ」 | 1 |
| 規格・剤形 | 軟膏１％ | 1 |
| 規格・剤形 | 注用１ｇ「明治」 | 1 |
| 規格・剤形 | ほか 7 種類 | 7 |
| 単剤／配合剤 | 単剤 | 15 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 15 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-vancomycin-1 -->

## 安全性に関する考慮事項

- **禁忌（関連疾患）**：腎疾患、膿尿管症、好中球減少症、無顆粒球症、聴覚障害、聴覚系疾患。これらは添付文書の記載ではありません。
- **薬物相互作用**：100 件の相互作用が検出されています。
  - **重大 (Major)**：ヒト免疫グロブリン G（静注）、ヒトボツリヌス神経毒素 A/B 免疫グロブリン、コレラ生ワクチン（CVD 103-HgR 株）
  - **中等度 (Moderate)**：アミノグリコシド系のアミカシン、アムホテリシン B、カプレオマイシン、カルボプラチン、NSAIDs（ケトロラク、イブプロフェン、ジクロフェナク、セレコキシブ）、コレスチラミンなど。腎毒性や聴器毒性の増強、吸収への影響が懸念されます。

詳細な警告・禁忌については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 臨床試験がなく、文献も薬効を支持するものではありません。作用機序上も強皮症との関連が見いだせず、モデル予測のみ（L5）の段階です。
- 日本での件数と状態はクイック概要と日本市販情報の表にあります。

<!-- review:begin jp-lic-20261201s-vancomycin-2 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では有効な承認 15 件があり、市販されています。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-vancomycin-2 -->

**進める場合に必要なもの：**
- 添付文書（PMDA）の警告・禁忌情報の取得と解析（安全性スクリーニングの前提）
- DrugBank からの作用機序（MOA）データの取得
- 強皮症に対する抗線維化・免疫調節作用を示す前臨床研究（機序の裏付け）
- 肺炎球菌肺炎など、既存適応と重複しない候補の再検討

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Tyzavan (vancomycin) prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=72e9c5e2-07cc-4a8b-ba64-b2e7619ea560) |
| 2026-12-01 | 「日本の承認 15 件はすべて有効で、現在市販されています。」→件数と状態はクイック概要と下表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 「- 日本では有効な承認 15 件があり、市販されています。」→- 日本での件数と状態はクイック概要と日本市販情報の表にあります。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 15 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 3 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**販売名（規格別）**：バンコマイシン塩酸塩散0.5g 500mg、バンコマイシン塩酸塩点滴静注用0.5g、バンコマイシン塩酸塩点滴静注用1g、バンコマイシン点滴静注用0.5g、バンコマイシン眼軟膏1%
<!-- brand-names:end -->

