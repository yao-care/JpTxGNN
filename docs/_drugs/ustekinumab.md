---
layout: default
title: Ustekinumab
parent: 高エビデンスレベル
nav_order: 329
evidence_level: L2
indication_count: 10
last_modified_at: 2026-12-01
monitor_inn: "Ustekinumab"
predicted_indications: ["dermatitis", "neonatal dermatomyositis", "acne keloid", "acrodermatitis chronica atrophicans", "amyopathic dermatomyositis", "secondary interstitial lung disease specific to childhood associated with a connective tissue disease", "hydroa vacciniforme, familial", "severe nonproliferative diabetic retinopathy", "pityriasis lichenoides", "acute lichenoid pityriasis"]
description: "Ustekinumab：予測新適応症は皮膚炎 (dermatitis)（エビデンスレベル L2）。薬価基準の品目：3 件（現在収載 3 件）"
---

# Ustekinumab
{: .fs-9 }

エビデンスレベル: **L2** | 予測適応症: **10** 件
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

## Ustekinumab: 皮膚炎 (dermatitis)
{: .text-alpha }

## 一言要約

ウステキヌマブは IL-12/IL-23 の共通 p40 サブユニットを標的とする抗体医薬で、元々は乾癬性関節炎や乾癬の治療に使用されていました。
TxGNN モデルは**皮膚炎 (Dermatitis)** に有効である可能性を予測しており、現在 **6 件の臨床試験**と **20 編の文献**がこの方向性に関連しています。ただし、直接的な有効性を示す中心的な知見は、アトピー性皮膚炎を対象とした Phase 2 試験（効果は限定的）に限られます。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 既存治療で効果不十分な尋常性乾癬、乾癬性関節炎／中等症から重症の活動期クローン病及び潰瘍性大腸炎の維持療法（既存治療で効果不十分な場合に限る） |
| 予測新規適応症 | 皮膚炎 (dermatitis) |
| TxGNN 予測スコア | 0.9999 |
| エビデンスレベル | L2 |
| 日本市販状況 | 販売中（有効な承認 3 件／全 3 件） |
| 承認番号数 | 3 件（有効 3 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-ustekinumab-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（ステラーラ皮下注45mgシリンジ）の効能又は効果は「既存治療で効果不十分な尋常性乾癬、乾癬性関節炎／中等症から重症の活動期クローン病及び潰瘍性大腸炎の維持療法（既存治療で効果不十分な場合に限る）」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ステラーラ皮下注45mgシリンジ 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00072186、2026年10月 改訂（用量変更、用法変更）（第8版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00072186)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-ustekinumab-1 -->

## この予測が妥当である理由

米国 FDA が承認した Ustekinumab の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「ウステキヌマブ製剤は、IL-12及びIL-23の両サイトカインに共通して用いられるp40タンパク質サブユニットに特異的に結合するヒトIgG1κモノクローナル抗体である。IL-12及びIL-23は天然に存在するサイトカインであり、ナチュラルキラー細胞の活性化並びにCD4+ T細胞の分化及び活性化などの炎症反応及び免疫応答に関与している。」英語原文："Ustekinumab products are human IgG1κ monoclonal antibodies that bind with specificity to the p40 protein subunit used by both the IL-12 and IL-23 cytokines. IL-12 and IL-23 are naturally occurring cytokines that are involved in inflammatory and immune responses, such as natural killer cell activation and CD4+ T-cell differentiation and activation."（[DailyMed: Selarsdi (ustekinumab-aekn) prescribing information, Teva Pharmaceuticals USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=87f75b59-e48b-47c7-a4c0-5fe5965660e7)、版 2026-11-11、参照日 2026-11-19）。一般に知られている情報では、ウステキヌマブは IL-12 と IL-23 に共通する p40 サブユニットを阻害し、Th1 および Th17/Th22 経路の活性化を抑える抗体です。

乾癬はこれらの経路が関与する炎症性皮膚疾患であり、一部の皮膚炎のサブタイプにも同じ経路が関わっています。そのため、皮膚炎への適用には機序的な根拠があります。

一方、アトピー性皮膚炎は主に Th2 優位の疾患です。Phase 2 試験で効果が限定的だったことは、この点で説明できる可能性があります。皮膚炎全般への有効性は、サブタイプごとに慎重に見る必要があります。

## 臨床試験エビデンス

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT01945086](https://clinicaltrials.gov/study/NCT01945086) | Phase 2 | 完了 | 79 | 日本人の重症アトピー性皮膚炎成人を対象に、ウステキヌマブ 2 用量とプラセボを比較する二重盲検試験 |
| [NCT01806662](https://clinicaltrials.gov/study/NCT01806662) | Phase 2 | 完了 | 32 | 既存治療で効果不十分な慢性アトピー性皮膚炎に対するランダム化パイロット試験 |
| [NCT05535738](https://clinicaltrials.gov/study/NCT05535738) | Phase 2/3 | 進行中（募集終了） | 45 | 接触皮膚炎モデルで生物学的製剤の皮膚炎症への作用を調べる機序研究 |
| [NCT02074982](https://clinicaltrials.gov/study/NCT02074982) | Phase 3 | 完了 | 676 | 中等度から重度の尋常性乾癬で、セクキヌマブとウステキヌマブを比較（別疾患。IL-12/23 と IL-17 の機序比較として参考） |
| [NCT01356758](https://clinicaltrials.gov/study/NCT01356758) | N/A | 完了 | 126 | 重症乾癬で生物学的製剤を使う患者の心血管リスク評価（安全性の背景情報） |
| [NCT07352566](https://clinicaltrials.gov/study/NCT07352566) | Phase 4 | 募集前 | 10 | アトピー性皮膚炎や乾癬の薬剤を皮膚で直接試験する微小デバイス研究（間接的な情報） |

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [27304428](https://pubmed.ncbi.nlm.nih.gov/27304428/) | 2017 | RCT | Experimental Dermatology | 中等度から重度のアトピー性皮膚炎成人 33 例を対象とした Phase 2 二重盲検プラセボ対照試験で、ウステキヌマブの有効性と安全性を評価 |
| [28338223](https://pubmed.ncbi.nlm.nih.gov/28338223/) | 2017 | RCT（Phase 2） | British Journal of Dermatology | 日本人の重症アトピー性皮膚炎に対するウステキヌマブの Phase 2 二重盲検プラセボ対照試験 |
| [29164954](https://pubmed.ncbi.nlm.nih.gov/29164954/) | 2018 | システマティックレビュー | J Dermatol Treat | アトピー性皮膚炎に対するウステキヌマブの有効性と安全性を評価 |
| [29098604](https://pubmed.ncbi.nlm.nih.gov/29098604/) | 2018 | メタアナリシス | Am J Clin Dermatol | アトピー性皮膚炎に対する生物学的製剤の有効性を検討 |
| [33849369](https://pubmed.ncbi.nlm.nih.gov/33849369/) | 2022 | 実臨床データ解析 | J Dermatol Treat | アトピー性皮膚炎に対するウステキヌマブの実臨床での有効性を解析。報告間で結果に食い違いあり |
| [33074565](https://pubmed.ncbi.nlm.nih.gov/33074565/) | 2021 | メタアナリシス | Allergy | 中等度から重度のアトピー性皮膚炎に対する全身療法の評価（EAACI ガイドライン用） |
| [32927498](https://pubmed.ncbi.nlm.nih.gov/32927498/) | 2020 | メタアナリシス | Cochrane Database Syst Rev | 湿疹に対する全身療法のネットワークメタアナリシス |
| [36208443](https://pubmed.ncbi.nlm.nih.gov/36208443/) | 2022 | Review | Dermatologic Therapy | ウステキヌマブの適応外使用に関するレビュー |
| [32347968](https://pubmed.ncbi.nlm.nih.gov/32347968/) | 2020 | Review | Contact Dermatitis | アレルギー性接触皮膚炎における生物学的製剤の使用データをレビュー |
| [32172523](https://pubmed.ncbi.nlm.nih.gov/32172523/) | 2020 | Review | Clin Drug Investig | アトピー性皮膚炎の臨床試験で主要評価項目を達成できなかった薬剤の失敗要因を検討 |

<!-- review:begin jp-lt-20261225-ustekinumab-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Ustekinumab を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT07116967](https://clinicaltrials.gov/study/NCT07116967) | Long-Term Safety Study of Deucravacitinib Versus Ustekinumab in Participants With Psoriasis (PRAGMATYK) | Phase 3 | Recruiting | 3040 | Nagoya City University Hospital • Local Institution - 0451 • Local Institution - 0374 ほか 12 施設 | 2025-09-22 – 2031-01-16 |
| [NCT03466411](https://clinicaltrials.gov/study/NCT03466411) | A Study of the Efficacy and Safety of Guselkumab in Participants With Moderately to Severely Active Crohn's Disease | Phase 2/3 | Active Not Recruiting | 1409 | Asahikawa City Hospital • Tokyo Medical and Dental University Hospital • Juntendo University Hospital ほか 74 施設 | 2018-04-13 – 2028-01-28 |
| [NCT01369355](https://clinicaltrials.gov/study/NCT01369355) | A Study to Evaluate the Safety and Efficacy of Ustekinumab Maintenance Therapy in Patients With Moderately to Severely Active Crohn's Disease (IM-UNIT… | Phase 3 | Completed | 1282 | Chikushino-shi • Fukuoka • Hachiōji ほか 18 施設 | 2011-09-13 – 2019-10-01 |
| [NCT03926130](https://clinicaltrials.gov/study/NCT03926130) | A Study of Mirikizumab (LY3074828) in Participants With Crohn's Disease | Phase 3 | Completed | 1158 | Kojunkai Daido Clinic • Fujita Health University • National Hospital Organization Hirosaki General Medical Center ほか 42 施設 | 2019-07-23 – 2023-10-02 |
| [NCT02407236](https://clinicaltrials.gov/study/NCT02407236) | A Study to Evaluate the Safety and Efficacy of Ustekinumab Induction and Maintenance Therapy in Participants With Moderately to Severely Active Ulcera… | Phase 3 | Completed | 961 | Ageo-shi • Asahikawa • Bunkyō City ほか 39 施設 | 2015-07-10 – 2021-11-30 |
| [NCT01369329](https://clinicaltrials.gov/study/NCT01369329) | A Study to Evaluate the Safety and Efficacy of Ustekinumab in Patients With Moderately to Severely Active Crohn's Disease Who Have Failed or Are Intol… | Phase 3 | Completed | 769 | Chikushino-shi • Fukuoka • Hamamatsu ほか 9 施設 | 2011-07 – 2013-07 |
| [NCT01369342](https://clinicaltrials.gov/study/NCT01369342) | A Study to Evaluate the Safety and Efficacy of Ustekinumab Induction Therapy in Patients With Moderately to Severely Active Crohn's Disease (UNITI-2) | Phase 3 | Completed | 640 | Chikushino-shi • Hachiōji • Hamamatsu ほか 17 施設 | 2011-07 – 2014-10 |
| [NCT03370133](https://clinicaltrials.gov/study/NCT03370133) | A Study to Evaluate the Efficacy and Safety of Bimekizumab Compared to Placebo and an Active Comparator in Adult Subjects With Moderate to Severe Chro… | Phase 3 | Completed | 567 | Ps0009 629 • Ps0009 605 • Ps0009 607 ほか 27 施設 | 2017-12-06 – 2019-12-13 |
| [NCT03517722](https://clinicaltrials.gov/study/NCT03517722) | A Study of Ustekinumab in Participants With Active Systemic Lupus Erythematosus | Phase 3 | Terminated | 516 | Chiba University Hospital • National Hospital Organization Chiba East Hospital • Hospital of the University of Occupational and Enviromental Health ほか 19 施設 | 2018-04-16 – 2020-11-05 |
| [NCT06425549](https://clinicaltrials.gov/study/NCT06425549) | A Study to Evaluate the Efficacy and Safety of Bimekizumab Compared to Ustekinumab in Children and Adolescents From 6 Years to Less Than 18 Years of A… | Phase 3 | Active Not Recruiting | 176 | Ps0021 20071 • Ps0021 20033 • Ps0021 20337 | 2024-06-25 – 2030-11-08 |
| [NCT05092269](https://clinicaltrials.gov/study/NCT05092269) | A Long-term Extension Study of Ustekinumab in Pediatric Participants | Phase 3 | Active Not Recruiting | 159 | Juntendo University Hospital • Kindai University Nara Hospital • Kurume University Hospital ほか 5 施設 | 2021-10-18 – 2028-03-15 |
| [NCT00723528](https://clinicaltrials.gov/study/NCT00723528) | An Efficacy and Safety Study of Ustekinumab (CNTO 1275) in Participants With Plaque Psoriasis | Phase 3 | Completed | 158 | Asahikawa • Chitose • Chūō ほか 24 施設 | 2008-03 – 2010-03 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 19 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-ustekinumab-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622046501 | ステラーラ皮下注４５ｍｇシリンジ ０．５ｍＬ | 有効 |
| 622554701 | ステラーラ点滴静注１３０ｍｇ ２６ｍＬ | 有効 |

上表はデータ上の 3 件のうち 2 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-ustekinumab-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Ustekinumab のデータには医薬品コードが 3 件あり、うち有効が 3 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 注４５ｍｇシリンジ ０．５ｍＬ | 1 |
| 規格・剤形 | 注１３０ｍｇ ２６ｍＬ | 1 |
| 規格・剤形 | 注４５ｍｇバイアル ０．５ｍＬ | 1 |
| 単剤／配合剤 | 単剤 | 3 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 3 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-ustekinumab-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**（DDInter による。100 件が登録されており、主なものを示します）：
  - 中等度：副腎皮質ステロイド（ヒドロコルチゾン、トリアムシノロン、デキサメタゾン、ベタメタゾン、ブデソニド、プレドニゾン、プレドニゾロン）
  - 中等度：シンバスタチン
  - 中等度：抗凝固薬（アピキサバン、ワルファリン、リバーロキサバン、ジクマロール）
  - 中等度：放射性医薬品・抗体薬（イオベングアン I-131、イブリツモマブ チウキセタン、トシツモマブ）
  - 軽度：亜鉛製剤（硫酸亜鉛、酢酸亜鉛、グルコン酸亜鉛、塩化亜鉛）
- 予測された他の適応症のうち、新生児皮膚筋炎は新生児での安全性と予防接種への懸念があります。ライム病関連の慢性萎縮性肢端皮膚炎や EBV 関連の種痘様水疱症では、免疫抑制が感染制御を悪化させる可能性があります。

警告および禁忌については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- アトピー性皮膚炎を対象とした Phase 2 試験が 2 件あるものの、効果は限定的です。皮膚炎は主に Th2 優位であり、IL-12/23 阻害との機序的整合性にも限界があります。

<!-- review:begin jp-lic-20261106-ustekinumab-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「皮膚炎は主に Th2 優位であり、IL-12/23 阻害との機序的整合性にも限界があります。／日本での承認は 2 件とも取り消し済みで、警告・禁忌情報も不足しているため、安全性評価に進める状態ではありません。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-ustekinumab-1 -->

**進める場合に必要なもの：**
- PMDA 添付文書の警告・禁忌情報の取得と解析（安全性スクリーニングの前提）
- 詳細な作用機序データ（DrugBank など）の補充
- Th1/Th17 優位の皮膚炎サブタイプ（接触皮膚炎など）に絞った有効性の検討
- Phase 2 の結果を再検証する追加試験と、他の予測疾患での機序検証
- 日本での現在の販売状況の確認

<!-- review:begin jp-lic-20261106-ustekinumab-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「日本での現在の販売状況（承認の取り消し理由と、代替販売名の有無）の確認」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-ustekinumab-2 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本での承認は 2 件とも取り消し済みで、警告・禁忌情報も不足しているため、安全性評価に進める状態ではありません」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「承認の取り消し理由と、代替販売名の有無」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Selarsdi (ustekinumab-aekn) prescribing information, Teva Pharmaceuticals USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=87f75b59-e48b-47c7-a4c0-5fe5965660e7) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→既存治療で効果不十分な尋常性乾癬、乾癬性関節炎／中等症から重症の活動期クローン病及び潰瘍性… | 訂正 | [添付文書（効能又は効果）：ステラーラ皮下注45mgシリンジ 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00072186、2026年10月 改訂（用量変更、用法変更）（第8版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00072186)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 3 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 12 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ステラーラ

**販売名（規格別）**：ステラーラ点滴静注130mg 26mL、ステラーラ皮下注45mgシリンジ 0.5mL
<!-- brand-names:end -->

