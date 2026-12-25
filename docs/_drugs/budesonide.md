---
layout: default
title: Budesonide
parent: モデル予測のみ
nav_order: 53
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Budesonide：予測新適応症はアトピー性湿疹 (atopic eczema)（エビデンスレベル L5）。既存適応症：気管支喘息、クローン病、潰瘍性大腸炎"
monitor_inn: "Budesonide"
predicted_indications: ["atopic eczema", "bronchitis", "dermatitis, atopic", "polyp of vocal cord", "polyp of middle ear", "epulis", "fibroepithelial polyp", "uterine polyp", "polyp of frontal sinus", "polyp of external auditory canal"]
---

# Budesonide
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

## ブデソニド：気管支喘息・クローン病・潰瘍性大腸炎から アトピー性湿疹 へ
{: .text-alpha }

## 一言要約

ブデソニドはグルココルチコイド受容体作動薬で、元々気管支喘息、クローン病、潰瘍性大腸炎の治療に使用されていました。
TxGNN モデルは**アトピー性湿疹 (atopic eczema)** に有効である可能性を予測していますが、この疾患に直接関連する臨床試験は登録されておらず、文献 **20 編**もほとんどが接触アレルギーや製剤開発に関するものです。
そのため、現時点のエビデンスは弱く、研究課題の段階にあります。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 気管支喘息、クローン病、潰瘍性大腸炎 |
| 予測新規適応症 | アトピー性湿疹 (atopic eczema) |
| TxGNN 予測スコア | 0.9996 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 22 件／全 22 件） |
| 承認番号数 | 22 件（有効 22 件） |
| 推奨決定 | Hold |

> 補足：予測の上位 2 位の気管支炎 (bronchitis) は、関連する臨床試験 10 件があり L3 と評価されています。新規適応症としての優先度は気管支炎のほうが高いと考えられます。ただし、本レポートは 1 位のアトピー性湿疹を中心に記載します。

## この予測が妥当である理由

米国 FDA が承認した Budesonide の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「ブデソニドは抗炎症作用を有する副腎皮質ステロイドであり、強力な糖質コルチコイド作用及び弱い鉱質コルチコイド作用を示す。標準的なin vitro試験及び動物モデルにおいて、ブデソニドはコルチゾールと比較して、糖質コルチコイド受容体に対して約200倍高い親和性を有し、局所抗炎症作用は1000倍強力である（ラットクロトン油耳浮腫試験）。」英語原文："Budesonide is an anti-inflammatory corticosteroid that exhibits potent glucocorticoid activity and weak mineralocorticoid activity. In standard in vitro and animal models, budesonide has approximately a 200-fold higher affinity for the glucocorticoid receptor and a 1000-fold higher topical anti-inflammatory potency than cortisol (rat croton oil ear edema assay)."（[DailyMed: Budesonide Inhalation Suspension (budesonide) prescribing information, Cipla USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c52c5382-1400-44b9-95be-a30e1cf706da)、版 2026-06-10、参照日 2026-11-19）。既知の情報によると、ブデソニドはグルココルチコイド受容体作動薬で、抗炎症薬に分類されます。気管支喘息や炎症性腸疾患など、粘膜の炎症性疾患で使われてきました。

アトピー性湿疹は Th2 型の皮膚炎症を特徴とします。グルココルチコイドは NF-κB を介した炎症性サイトカインの産生を抑えるため、クラスとしての抗炎症効果は理論上期待できます。既存適応症とは、アレルギー性・好酸球性の炎症という共通点があります。

ただし、ブデソニド自体の臨床的な有効性を示す直接的な報告はありません。皮膚への適用は、前臨床段階のハイドロゲル製剤の研究にとどまります。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

質の高い試験（RCT）はなく、レビュー、コホート研究、前臨床研究が中心です。

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [38275852](https://pubmed.ncbi.nlm.nih.gov/38275852/) | 2024 | In vitro | Gels (Basel) | 小児アトピー性皮膚炎の局所療法に向けた、ブデソニド封入ナノ粒子ハイドロゲルの製剤化 |
| [35056927](https://pubmed.ncbi.nlm.nih.gov/35056927/) | 2021 | 前臨床 | Pharmaceutics | シクロデキストリンとポロキサマーゲルによるブデソニドの皮膚保持の改善 |
| [16428071](https://pubmed.ncbi.nlm.nih.gov/16428071/) | 2006 | 前臨床 | Int Immunopharmacol | ブデソニドはヒト角化細胞の免疫機能に影響し、タクロリムスは影響しなかった |
| [9496795](https://pubmed.ncbi.nlm.nih.gov/9496795/) | 1998 | 臨床 | Pediatr Dermatol | アトピー性皮膚炎の小児（14 名）で、局所ブデソニドが短期的な成長に与える影響を下腿長測定で評価 |
| [19571596](https://pubmed.ncbi.nlm.nih.gov/19571596/) | 2009 | Review | Neuroimmunomodulation | 鼻腔用ステロイドと副腎抑制（全身性副作用の評価法） |
| [14616123](https://pubmed.ncbi.nlm.nih.gov/14616123/) | 2003 | Review | Allergy | 喘息患者におけるコルチコステロイドアレルギー（遅延型接触アレルギーが多い） |
| [31705907](https://pubmed.ncbi.nlm.nih.gov/31705907/) | 2020 | Review | J Allergy Clin Immunol | 好酸球性食道炎の新規治療（アトピー性湿疹に直接関連しない） |
| [33931866](https://pubmed.ncbi.nlm.nih.gov/33931866/) | 2021 | 観察研究 | Contact Dermatitis | イタリアでのブデソニドのパッチテスト（ブデソニドのアレルギーは減少傾向） |
| [37927648](https://pubmed.ncbi.nlm.nih.gov/37927648/) | 2023 | Case report | Cureus | ステロイドによる血管性浮腫と蕁麻疹の症例（アトピー性皮膚炎の既往あり） |
| [23331686](https://pubmed.ncbi.nlm.nih.gov/23331686/) | 2013 | システマティックレビュー | Vet Dermatol | イヌのアトピー性皮膚炎に対する RCT のレビュー（ヒトのデータではない） |

<!-- review:begin jp-lt-20261225-budesonide-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Budesonide を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT01069289](https://clinicaltrials.gov/study/NCT01069289) | Efficacy and Safety Study of Symbicort® Turbuhaler® Versus Oxis® Turbuhaler® in Chronic Obstructive Pulmonary Disease (COPD) Patients | Phase 3 | Completed | 1293 | Research Site • Researche Site | 2010-01 – 2011-03 |
| [NCT00252785](https://clinicaltrials.gov/study/NCT00252785) | Efficacy & Safety of Symbicort® TURBUHALER® 160/4.5 µg Twice Daily & Pulmicort® TURBUHALER® 200 µg Twice Daily + Theolong® Tablet 200 mg Twice Daily i… | Phase 3 | Completed | 340 | Research Site | 2005-10 – 2006-11 |
| [NCT01070784](https://clinicaltrials.gov/study/NCT01070784) | A Safety and Efficacy Study of Symbicort Turbuhaler Compared With Standard Chronic Obstructive Pulmonary Disease (COPD) Treatment in Japan | Phase 3 | Completed | 328 | Research Site | 2010-01 – 2011-10 |
| [NCT03412682](https://clinicaltrials.gov/study/NCT03412682) | To Evaluate the Efficacy and Safety of FE 999315 in Japanese Subjects With Mild to Moderate Active Ulcerative Colitis | Phase 3 | Completed | 274 | Ferring Investigator Site JPN27 • Ferring Investigator Site JPN52 • Ferring Investigator Site JPN47 ほか 69 施設 | 2018-03-02 – 2020-05-26 |
| [NCT00509028](https://clinicaltrials.gov/study/NCT00509028) | Safety and Efficacy Study of Budesonide (Pulmicort®) Turbuhaler® in Japanese Children With Bronchial Asthma | Phase 3 | Completed | 241 | Research Site | 2006-12 – 2008-10 |
| [NCT00504062](https://clinicaltrials.gov/study/NCT00504062) | Open-label, Safety and Efficacy Study of Pulmicort® Turbuhaler® in Japanese Children With Bronchial Asthma | Phase 3 | Completed | 240 | Research Site | 2006-10 – 2007-10 |
| [NCT00255255](https://clinicaltrials.gov/study/NCT00255255) | Safety & Efficacy of Symbicort® Turbuhaler® (1, 2, and 4 x 160/4.5 µg Twice Daily) in Japanese Patients With Asthma | Phase 3 | Completed | 120 | Research Site | 2005-11 – 2007-06 |
| [NCT00855959](https://clinicaltrials.gov/study/NCT00855959) | Study to Evaluate Efficacy and Safety of Pulmicort Respules in Japanese Adult Asthmatic Patients | Phase 3 | Completed | 108 | Research Site • Research City | 2009-02 – 2009-08 |
| [NCT00232648](https://clinicaltrials.gov/study/NCT00232648) | Long Term Safety & Efficacy of Budesonide Inhalation Suspension in Japanese Children With Bronchial Asthma | Phase 3 | Completed | 54 | Fukuoka • Isehara • Tsu ほか 6 施設 | 2004-01 – 2006-11 |
| [NCT06676319](https://clinicaltrials.gov/study/NCT06676319) | Study of Lunsekimig (SAR443765) Compared With Placebo in Adults With High-risk Asthma | Phase 2 | Active Not Recruiting | 556 | Investigational Site Number : 3920001 | 2024-11-07 – 2027-07-19 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 10 件のうち 10 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-budesonide-1 -->

## 日本市販情報

件数と状態はクイック概要と下表のとおりです。代表的なものを示します。

<!-- review:begin jp-lic-20261201s-budesonide-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「22 件の承認のうち 22 件が有効です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-budesonide-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620004367 | パルミコート吸入液０．５ｍｇ ２ｍＬ | 有効 |
| 620004366 | パルミコート吸入液０．２５ｍｇ ２ｍＬ | 有効 |
| 622701901 | ブデソニド吸入液０．５ｍｇ「武田テバ」 ２ｍＬ | 有効 |
| 622701801 | ブデソニド吸入液０．２５ｍｇ「武田テバ」 ２ｍＬ | 有効 |
| 621950701 | シムビコートタービュヘイラー３０吸入 | 有効 |

上表はデータ上の 22 件のうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-budesonide-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Budesonide のデータには医薬品コードが 22 件あり、うち有効が 22 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 吸入（選） | 2 |
| 規格・剤形 | 吸入 | 2 |
| 規格・剤形 | 吸入 １１．２ｍｇ | 2 |
| 規格・剤形 | 液０．２５ｍｇ「武田テバ」 ２ｍＬ | 1 |
| 規格・剤形 | 吸入粉末剤３０吸入「ニプロ」 | 1 |
| 規格・剤形 | 吸入粉末剤６０吸入「ＪＧ」 | 1 |
| 規格・剤形 | 吸入粉末剤６０吸入「ＭＹＬ」 | 1 |
| 規格・剤形 | 液０．５ｍｇ ２ｍＬ | 1 |
| 規格・剤形 | ほか 11 種類 | 11 |
| 単剤／配合剤 | 単剤 | 12 |
| 単剤／配合剤 | 配合剤 | 10 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 22 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-budesonide-1 -->

## 安全性に関する考慮事項

- **禁忌に関連する疾患**：添付文書の記載に基づくものではありません。高血圧、うっ血性心不全、てんかん、肝疾患、胆嚢疾患、高血糖、麻疹、単純ヘルペスウイルス角膜炎、下垂体機能低下症（成長ホルモン欠損症などを含む）が挙げられています。
- **薬物相互作用**：100 件が検出されています。主なものは以下のとおりです。
  - 重大（Major）：アダリムマブ、ホスアンプレナビル
  - 中等度（Moderate）：ジドブジン、イソトレチノイン、アセブトロール、ケトロラク、ニフェジピン、イブプロフェン、エチニルエストラジオール、フルボキサミンなど
  - 軽微（Minor）：ホルモテロール、サルブタモール
- **文献上の懸念**：コルチコステロイドの接触アレルギー、副腎抑制、小児の成長への影響が報告されています。

添付文書の警告・禁忌の情報は未取得です。詳細は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- アトピー性湿疹に対するブデソニドの臨床試験はなく、文献も製剤開発と接触アレルギーの報告が中心です。エビデンスはモデル予測と前臨床研究にとどまります。

<!-- review:begin jp-lic-20261106-budesonide-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「エビデンスはモデル予測と前臨床研究にとどまります。／日本では現在有効な承認がなく、添付文書の安全性情報も未取得のため、安全性の評価も完了していません。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-budesonide-1 -->

**進める場合に必要なもの：**
- 添付文書の警告・禁忌の取得（PMDA）
- 作用機序データの補完（DrugBank）
- 皮膚外用の剤形・投与経路の適合性の評価（現在の国内製剤は吸入剤のほか、経口のカプセル・錠と注腸フォーム）
- 既存の外用ステロイドとの比較による優位性の検討
- 小児での全身曝露、副腎抑制、接触感作のリスク評価
- 前臨床の製剤研究から、探索的な臨床試験への展開の検討

<!-- review:begin jp-lic-20261124b-budesonide-1 -->

> **確認による訂正（2026-11-24）**：元の記載は「（現在の承認は吸入剤のみ）」でした。訂正：医薬品マスター（薬価基準収載品目）には、吸入剤（パルミコート、シムビコートなど）のほか、経口剤（ゼンタコートカプセル３ｍｇ、コレチメント錠９ｍｇ）と注腸フォーム（レクタブル２ｍｇ注腸フォーム）が収載されています。出典：[医薬品マスター（全件ファイル y_ALL20261112.zip）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261124b-budesonide-1 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本では現在有効な承認がなく、添付文書の安全性情報も未取得のため、安全性の評価も完了していません」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Budesonide Inhalation Suspension (budesonide) prescribing information, Cipla USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c52c5382-1400-44b9-95be-a30e1cf706da) |
| 2026-11-24 | 訂正：ブデソニドの国内製剤は吸入剤だけではない | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター（全件ファイル y_ALL20261112.zip）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 「22 件の承認のうち 22 件が有効です。」→件数と状態はクイック概要と下表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 22 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 10 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：コレチメント、ゼンタコート、パルミコート、レクタブル

**販売名（規格別）**：パルミコート吸入液0.25mg 2mL、パルミコート吸入液0.5mg 2mL、ブデソニド吸入液0.25mg 2mL、ブデソニド吸入液0.5mg 2mL

**配合剤（この成分を含む）**：シムビコートタービュヘイラー30吸入、シムビコートタービュヘイラー60吸入、ブデホル吸入粉末剤30吸入、ブデホル吸入粉末剤60吸入
<!-- brand-names:end -->

