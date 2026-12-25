---
layout: default
title: Baricitinib
parent: モデル予測のみ
nav_order: 38
evidence_level: L5
indication_count: 2
monitor_inn: "Baricitinib"
predicted_indications: ["colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachydactyly-syndactyly syndrome"]
last_modified_at: 2026-11-24
description: "Baricitinib：予測新適応症はコロボーマ性小眼球症-根性肢異形成症候群 (colobomatous microphthalmia-rhizomelic dysplasi…（エビデンスレベル L5）。既存適応症：関節リウマチ"
---

# Baricitinib
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **2** 件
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

## バリシチニブ：関節リウマチからコロボーマ性小眼球症-根性肢異形成症候群（予測）へ
{: .text-alpha }

## 一言要約

バリシチニブは JAK1/JAK2 を選択的に阻害する薬で、元々は関節リウマチの治療に使用されていました。
TxGNN モデルは **コロボーマ性小眼球症-根性肢異形成症候群 (colobomatous microphthalmia-rhizomelic dysplasia syndrome)** に有効である可能性を予測していますが、関連する臨床試験や文献は **現時点で 0 件** で、モデル予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 関節リウマチ |
| 予測新規適応症 | コロボーマ性小眼球症-根性肢異形成症候群 (colobomatous microphthalmia-rhizomelic dysplasia syndrome) |
| TxGNN 予測スコア | 0.9994 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 4 件／全 4 件） |
| 承認番号数 | 4 件（有効 4 件） |
| 推奨決定 | Hold |

なお、2 番目の予測候補は **合指趾症を伴う短指症症候群 (brachydactyly-syndactyly syndrome)**（スコア 0.9994）で、こちらも L5・Hold です。

## この予測が妥当である理由

米国 FDA が承認した Baricitinib の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「バリシチニブはヤヌスキナーゼ（JAK）阻害薬である。JAKは細胞内酵素であり、細胞膜上のサイトカイン又は成長因子と受容体との相互作用から生じるシグナルを伝達し、造血及び免疫細胞機能の細胞プロセスに影響を及ぼす。」英語原文："Baricitinib is a Janus kinase (JAK) inhibitor. JAKs are intracellular enzymes which transmit signals arising from cytokine or growth factor-receptor interactions on the cellular membrane to influence cellular processes of hematopoiesis and immune cell function."（[DailyMed: Olumiant (baricitinib) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=866e9f35-9035-4581-a4b1-75a621ab55cf)、版 2026-10-09、参照日 2026-11-19）。既知の情報では、バリシチニブは JAK1/JAK2 阻害薬であり、関節リウマチでの有効性が知られています。ただし、今回まとめたデータでは、この薬の作用経路と予測された希少な発生異常症候群を結ぶ根拠は確認できていません。

関節リウマチは自己免疫性の炎症性疾患です。一方、予測された疾患は先天性の発生異常で、病態の性質が大きく異なります。既存適応症との類似性は評価できていません。

TxGNN のスコアは高い値ですが、これは計算上の予測にすぎません。臨床試験や文献による裏付けはなく、妥当性は現時点で示されていません。

<!-- review:begin jp-lt-20261225-baricitinib-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Baricitinib を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT02735707](https://clinicaltrials.gov/study/NCT02735707) | Randomized, Embedded, Multifactorial Adaptive Platform Trial for Community- Acquired Pneumonia | Phase 3 | Recruiting | 20000 | St Marianna University School of Medicine • Yokohama City University Hospital • St. Marianna University Yokohama City Seibu Hospital ほか 7 施設 | 2016-04-11 – 2029-02 |
| [NCT01885078](https://clinicaltrials.gov/study/NCT01885078) | An Extension Study in Participants With Moderate to Severe Rheumatoid Arthritis | Phase 3 | Completed | 2877 | Chubu-Rosai Hospital • Nagoya Medical Center • Nagoya University Hospital ほか 71 施設 | 2013-06-27 – 2020-11-12 |
| [NCT03334435](https://clinicaltrials.gov/study/NCT03334435) | A Study of Long-term Baricitinib (LY3009104) Therapy in Atopic Dermatitis | Phase 3 | Completed | 1645 | Yanagihara dermatology clinic • Kawashima Dermatology Clinic • Medical Corporation Soleil Miyata Dermatology Clinic ほか 33 施設 | 2018-03-28 – 2023-07-12 |
| [NCT04421027](https://clinicaltrials.gov/study/NCT04421027) | A Study of Baricitinib (LY3009104) in Participants With COVID-19 | Phase 3 | Completed | 1525 | Yokohama Municipal Citizen's Hospital • Edogawa Medicare Hospital • Tokyo Medical University Hachioji Medical Center | 2020-06-12 – 2021-06-10 |
| [NCT01710358](https://clinicaltrials.gov/study/NCT01710358) | A Study in Moderate to Severe Rheumatoid Arthritis | Phase 3 | Completed | 1307 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2012-10 – 2015-09 |
| [NCT03843125](https://clinicaltrials.gov/study/NCT03843125) | A Study of Baricitinib in Participants With Systemic Lupus Erythematosus (SLE) | Phase 3 | Terminated | 1147 | University of Occupational and Enviromental Health • National Hospital Organization Asahikawa Medical Center • Hokkaido University Hospital ほか 14 施設 | 2019-09-09 – 2022-04-01 |
| [NCT04401579](https://clinicaltrials.gov/study/NCT04401579) | Adaptive COVID-19 Treatment Trial 2 (ACTT-2) | Phase 3 | Completed | 1033 | National Center for Global Health and Medicine Hospital - Disease Control and Prevention Center | 2020-05-08 – 2020-07-31 |
| [NCT04640168](https://clinicaltrials.gov/study/NCT04640168) | Adaptive COVID-19 Treatment Trial 4 (ACTT-4) | Phase 3 | Completed | 1010 | Tokyo Medical and Dental University - Medical Hospital - Department of Respiratory Medicine • National Center for Global Health and Medicine Hospital - Disease Control and Prevention Center | 2020-12-02 – 2021-06-18 |
| [NCT03570749](https://clinicaltrials.gov/study/NCT03570749) | A Study of Baricitinib (LY3009104) in Participants With Severe or Very Severe Alopecia Areata | Phase 2/3 | Completed | 784 | Kurume University Hospital • Hamamatsu University School of Medicine, University Hospital • Tokyo Medical Univ. Hospital ほか 1 施設 | 2018-09-24 – 2025-01-29 |
| [NCT03616964](https://clinicaltrials.gov/study/NCT03616964) | A Study of Baricitinib in Participants With Systemic Lupus Erythematosus (SLE-BRAVE II) | Phase 3 | Completed | 778 | University of Occupational and Enviromental Health • Hiroshima University Hospital • National Hospital Organization Asahikawa Medical Center ほか 13 施設 | 2018-08-02 – 2021-10-20 |
| [NCT01721057](https://clinicaltrials.gov/study/NCT01721057) | A Study in Moderate to Severe Rheumatoid Arthritis Participants | Phase 3 | Completed | 684 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2012-12 – 2014-12 |
| [NCT03334396](https://clinicaltrials.gov/study/NCT03334396) | A Study of Baricitinib (LY3009104) in Patients With Moderate to Severe Atopic Dermatitis | Phase 3 | Completed | 660 | Kawashima Dermatology Clinic • Fumimori Clinic • Hiroshima University Hospital ほか 13 施設 | 2017-11-23 – 2019-08-16 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 33 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-baricitinib-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622964801 | オルミエント錠１ｍｇ | 有効 |
| 622573701 | オルミエント錠４ｍｇ | 有効 |
| 622573801 | オルミエント錠２ｍｇ | 有効 |

上表はデータ上の 4 件のうち 3 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-baricitinib-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Baricitinib のデータには医薬品コードが 4 件あり、うち有効が 4 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠１ｍｇ | 1 |
| 規格・剤形 | 錠４ｍｇ | 1 |
| 規格・剤形 | 錠２ｍｇ | 1 |
| 規格・剤形 | 液２ｍｇ／ｍＬ １５ｍｇ７．５ｍＬ | 1 |
| 単剤／配合剤 | 単剤 | 4 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 4 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-baricitinib-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**（DDI 照会で 100 件を確認。主なものを記載）：
  - **Major**：ヒドロコルチゾン、トリアムシノロン（眼科用を含む）、ベタメタゾン、ブデソニド、デキサメタゾン、プレドニゾロン、プレドニゾン（いずれもコルチコステロイド）、デフェリプロン、イブリツモマブ チウキセタン、イオベングアン (I-131)、トシツモマブ (I-131)
  - **Moderate**：モルヒネ（リポソーム製剤を含む）、アセチルサリチル酸、ニチシノン、アヘン
  - **Minor**：酢酸亜鉛、グルコン酸亜鉛、硫酸亜鉛

その他の警告・禁忌については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測はTxGNNモデル（深層学習）のみに基づき、臨床試験・文献がなく（L5）、作用機序と疾患を結ぶ根拠もありません。スコアはモデルが学習した関連疾患間の類似性を反映している可能性があり、生物学的な根拠ではありません。日本での件数と状態はクイック概要と日本市販情報の表にあります。添付文書の安全性情報は未取得のため、現時点で次の段階には進めません。

<!-- review:begin jp-lic-20261201s-baricitinib-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では4件の承認がいずれも有効で販売されていますが、添付文書の安全性情報は未取得のため、現時点で次の段階には進めません。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-baricitinib-1 -->

**進める場合に必要なもの：**
- 添付文書（PMDA）から警告・禁忌情報を取得する
- DrugBank から作用機序（MOA）データを取得し、JAK-STAT 経路と予測疾患の関連を検討する
- 予測疾患の病態に関する前臨床・機序研究、症例報告を調査する
- 投与経路の適合性（経口剤での適用可否）を確認する

<!-- review:begin jp-lic-20261106-baricitinib-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「投与経路の適合性（経口剤での適用可否）を確認する／日本での承認取消の経緯と現在の供給状況を確認する」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-baricitinib-1 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本での承認取消の経緯と現在の供給状況を確認する」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Olumiant (baricitinib) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=866e9f35-9035-4581-a4b1-75a621ab55cf) |
| 2026-12-01 | 「日本では4件の承認がいずれも有効で販売されていますが、添付文書の安全性情報は…」→日本での件数と状態はクイック概要と日本市販情報の表にあります。添付文書の安全性情報は未取得のため… | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 4 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 12 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：オルミエント

**販売名（規格別）**：オルミエント錠1mg、オルミエント錠2mg、オルミエント錠4mg
<!-- brand-names:end -->

