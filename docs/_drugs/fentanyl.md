---
layout: default
title: Fentanyl
parent: モデル予測のみ
nav_order: 133
evidence_level: L5
indication_count: 2
monitor_inn: "Fentanyl"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "Tourette syndrome"]
last_modified_at: 2026-12-01
description: "Fentanyl：予測新適応症は腎性抗利尿ホルモン不適切分泌症候群 (nephrogenic syndrome of inappropriate antidiuresis)（エビデンスレベル L5）。薬価基準の品目：36 件以上"
---

# Fentanyl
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

## Fentanyl: 腎性抗利尿ホルモン不適切分泌症候群 (nephrogenic syndrome of inappropriate antidiuresis)
{: .text-alpha }

## 一言要約

フェンタニルは、元々麻薬性鎮痛薬（オピオイド受容体作動薬）として使用されてきた薬です。
TxGNN モデルは**腎性抗利尿ホルモン不適切分泌症候群 (Nephrogenic Syndrome of Inappropriate Antidiuresis)** に有効である可能性を予測しています。しかし、この疾患に直接関連する臨床試験・文献は**ゼロ件**で、予測はモデルによるものにとどまります。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 非オピオイド鎮痛剤及び弱オピオイド鎮痛剤で治療困難な、中等度から高度の疼痛を伴う各種癌及び中等度から高度の慢性疼痛における鎮痛（貼付剤；慢性疼痛は他のオピオイド鎮痛剤から切り替えて使用する場合に限る） |
| 予測新規適応症 | 腎性抗利尿ホルモン不適切分泌症候群 (nephrogenic syndrome of inappropriate antidiuresis) |
| TxGNN 予測スコア | 0.9946 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 35 件以上） |
| 承認番号数 | 36 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-fentanyl-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（デュロテップMTパッチ2.1mg、フェントステープ0.5mg）の効能又は効果は「非オピオイド鎮痛剤及び弱オピオイド鎮痛剤で治療困難な、中等度から高度の疼痛を伴う各種癌及び中等度から高度の慢性疼痛における鎮痛（貼付剤；慢性疼痛は他のオピオイド鎮痛剤から切り替えて使用する場合に限る）」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：デュロテップMTパッチ2.1mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00055312、2024年12月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00055312)；[添付文書（効能又は効果）：フェントステープ0.5mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00067617、2025年1月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00067617)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-fentanyl-1 -->

## この予測が妥当である理由

米国 FDA が承認した Fentanyl の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「フェンタニルクエン酸塩注射液はオピオイド作動薬であり、治療上価値のある主な作用は鎮痛及び鎮静である。」英語原文："Fentanyl Citrate Injection is an opioid agonist, whose principal actions of therapeutic value are analgesia and sedation."（[DailyMed: fentanyl citrate prescribing information, Phlow Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=58dcd3f7-e3d8-4929-a186-8f680a51ff11)、版 2026-10-23、参照日 2026-11-19）。既知の情報によると、フェンタニルはμオピオイド受容体作動薬で、中枢性の鎮痛作用を持ちます。

この予測は、機序面からは**妥当とは言い難い**と判断します。この疾患は、バソプレシン V2 受容体の機能獲得型変異によって起こります。フェンタニルにはこの受容体の異常を是正する機序が知られていません。むしろオピオイドは抗利尿ホルモンの放出を促す可能性があるため、病態を悪化させる方向に働くおそれもあります。

このスコアは TxGNN モデル（ディープラーニング）によるもので、関連する疾患間でモデルが学習した類似性を反映している可能性があります。生物学的な根拠ではありません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

<!-- review:begin jp-lt-20261225-fentanyl-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Fentanyl を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT01008553](https://clinicaltrials.gov/study/NCT01008553) | A Confirmatory Study of Fentanyl in Participants With Post-herpetic Neuralgia, Complex Regional Pain Syndrome or Postoperative Pain Syndrome | Phase 3 | Completed | 258 | Aichi • Amagasaki • Asahikawa ほか 76 施設 | 2008-12 – 2010-03 |
| [NCT01008618](https://clinicaltrials.gov/study/NCT01008618) | A Confirmatory Study of Fentanyl in Participants With Osteoarthritis or Low Back Pain | Phase 3 | Completed | 218 | Aki • Akō • Amagasaki ほか 56 施設 | 2009-01 – 2010-02 |
| [NCT00644787](https://clinicaltrials.gov/study/NCT00644787) | A Dose-Finding Study of Fentanyl (JNS020 QD) 1-Day Transdermal Patch in Participants With Cancer Pain | Phase 2/3 | Completed | 156 | Asahi • Asahikawa • Bunkyō City ほか 40 施設 | 2007-12 – 2008-10 |
| [NCT00788372](https://clinicaltrials.gov/study/NCT00788372) | An Efficacy and Safety Study of Fentanyl in Participants With Chronic Pain | Phase 3 | Completed | 142 | Amagasaki • Chūō • Fukuoka ほか 20 施設 | 2008-11 – 2010-11 |
| [NCT00641667](https://clinicaltrials.gov/study/NCT00641667) | An Efficacy and Safety Study of Fentanyl (JNS020QD) in Participants With Cancer Pain | Phase 3 | Completed | 66 | Kitakyushu | 2008-01 – 2008-06 |
| [NCT00684632](https://clinicaltrials.gov/study/NCT00684632) | A Phase III Clinical Study of KW-2246 for Breakthrough Pain in Cancer Patients | Phase 3 | Completed | 51 | Nagoya • Katori-shi • Matsuyama ほか 17 施設 | 2008-03 – 2009-04 |
| [NCT00683995](https://clinicaltrials.gov/study/NCT00683995) | A Phase III Clinical Study of KW-2246 | Phase 3 | Completed | 43 | Nagoya • Katori-shi • Matsuyama ほか 17 施設 | 2008-03 – 2011-10 |
| [NCT00355628](https://clinicaltrials.gov/study/NCT00355628) | Clinical Study of KW-2246 in Patients With Cancer Pain | Phase 2 | Completed | 40 | Nagoya Medical Center | 2006-07 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 8 件のうち 8 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-fentanyl-1 -->

## 日本市販情報

件数と状態はクイック概要と下表のとおりです。主な承認は以下のとおりです。

<!-- review:begin jp-lic-20261201s-fentanyl-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では販売されており、有効な承認が 20 件あります。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-fentanyl-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 672041901 | ワンデュロパッチ０．８４ｍｇ（選） | 有効 |
| 671988702 | フェントステープ４ｍｇ（選） | 薬価削除（2026-03-31） |
| 622042001 | ワンデュロパッチ１．７ｍｇ | 有効 |
| 621988602 | フェントステープ２ｍｇ | 有効 |
| 622696801 | フェンタニルクエン酸塩１日用テープ１ｍｇ「テイコク」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-fentanyl-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Fentanyl のデータには医薬品コードが 36 件あり、うち有効が 35 件、薬価基準から削除済みが 1 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | テープ１６．８ｍｇ「トーワ」 | 1 |
| 規格・剤形 | テープ４．２ｍｇ「ＨＭＴ」 | 1 |
| 規格・剤形 | テープ１６．８ｍｇ「ＨＭＴ」 | 1 |
| 規格・剤形 | テープ２ｍｇ | 1 |
| 規格・剤形 | テープ８．４ｍｇ「トーワ」 | 1 |
| 規格・剤形 | テープ８ｍｇ | 1 |
| 規格・剤形 | テープ１ｍｇ「テイコク」 | 1 |
| 規格・剤形 | テープ１２．６ｍｇ「ユートク」 | 1 |
| 規格・剤形 | ほか 10 種類 | 10 |
| 単剤／配合剤 | 単剤 | 35 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 35 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-fentanyl-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：相互作用は 100 件が検出されています。このうち確認できた 20 件の主なものは以下のとおりです。
  - 重大（Major）：アルビモパン、アプレピタント、ブプロピオン、クラリスロマイシン、クロトリマゾール、デキサメタゾン、デクスフェンフルラミン、フェンフルラミン、ドラセトロン、グラニセトロン、ロルカセリン
  - 中等度（Moderate）：アトロピン、シメチジン、クリジニウム、ジシクロミン、ドロナビノール、エルクサドリン、グリコピロニウム、ヒヨスチアミンなど
- **知識グラフ上の禁忌関連疾患**：添付文書の記載ではなく、TxGNN の知識グラフに基づく情報です。
  - 循環器：高血圧、起立性低血圧、QT 延長症候群、トルサード・ド・ポワント
  - 呼吸器：慢性閉塞性肺疾患、喘息
  - 肝・腎・消化器：肝不全、肝疾患、腎疾患、膵炎、胆嚢疾患、炎症性腸疾患
  - 神経・精神：不安障害、物質乱用・依存
  - その他：良性前立腺肥大症

主要な警告・禁忌の詳細は、添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測新規適応症に対する臨床試験・文献はなく、エビデンスレベルは L5（モデル予測のみ）です。機序的にも、オピオイドが抗利尿ホルモン放出を促す可能性があり、整合しません。

<!-- review:begin jp-lic-20261106-fentanyl-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「機序的にも、オピオイドが抗利尿ホルモン放出を促す可能性があり、整合しません。日本では有効な承認もなく、現時点で再利用を進める根拠はありません。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-fentanyl-1 -->

**進める場合に必要なもの：**
- 添付文書の警告・禁忌情報の取得
- 詳細な作用機序データ（MOA）の補充
- V2 受容体異常に対するフェンタニルの作用を検証する前臨床的な機序研究
- 同一薬物の他の予測候補の検討。ただし、試験と本疾患との適合は未検証で、長期オピオイド使用の依存・過量投与リスクも考慮が必要です。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本では有効な承認もなく、現時点で再利用を進める根拠はありません」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: fentanyl citrate prescribing information, Phlow Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=58dcd3f7-e3d8-4929-a186-8f680a51ff11) |
| 2026-12-01 | 「日本では販売されており、有効な承認が 20 件あります。」→件数と状態はクイック概要と下表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→非オピオイド鎮痛剤及び弱オピオイド鎮痛剤で治療困難な、中等度から高度の疼痛を伴う各種癌及び… | 訂正 | [添付文書（効能又は効果）：デュロテップMTパッチ2.1mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00055312、2024年12月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00055312)；[添付文書（効能又は効果）：フェントステープ0.5mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00067617、2025年1月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00067617)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 35 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 8 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：デュロテップ、フェントス、ラフェンタ、ワンデュロ、ワンデュロパッチ

**販売名（規格別）**：フェンタニル1.38mg貼付剤、フェンタニル11mg貼付剤、フェンタニル1日用テープ0.84mg、フェンタニル1日用テープ1.7mg、フェンタニル1日用テープ3.4mg、フェンタニル1日用テープ5mg、フェンタニル1日用テープ6.7mg、フェンタニル2.75mg貼付剤、フェンタニル3日用テープ12.6mg、フェンタニル3日用テープ16.8mg、フェンタニル3日用テープ2.1mg、フェンタニル3日用テープ4.2mg、フェンタニル3日用テープ8.4mg、フェンタニル5.5mg貼付剤、フェンタニル8.25mg貼付剤、フェンタニルクエン酸塩0.005%2mL注射液、フェンタニルクエン酸塩0.005%5mL注射液、フェンタニルクエン酸塩1日用テープ0.5mg、フェンタニルクエン酸塩1日用テープ1mg、フェンタニルクエン酸塩1日用テープ2mg、フェンタニルクエン酸塩1日用テープ4mg、フェンタニルクエン酸塩1日用テープ6mg、フェンタニルクエン酸塩1日用テープ8mg、フェンタニル注射液0.1mg 0.005%2mL、フェンタニル注射液0.1mg第一三共 0.005%2mL、フェンタニル注射液0.25mg 0.005%5mL、フェンタニル注射液0.25mg第一三共 0.005%5mL、フェンタニル注射液0.5mg 0.005%10mL、フェントステープ0.5mg、フェントステープ1mg、フェントステープ2mg、フェントステープ4mg、フェントステープ6mg、フェントステープ8mg、ワンデュロパッチ0.84mg、ワンデュロパッチ1.7mg、ワンデュロパッチ3.4mg、ワンデュロパッチ5mg、ワンデュロパッチ6.7mg
<!-- brand-names:end -->

