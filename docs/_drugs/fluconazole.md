---
layout: default
title: Fluconazole
parent: モデル予測のみ
nav_order: 136
evidence_level: L5
indication_count: 1
monitor_inn: "Fluconazole"
predicted_indications: ["punctate epithelial keratoconjunctivitis"]
last_modified_at: 2026-11-24
description: "Fluconazole：予測新適応症は点状表層角結膜炎 (Punctate Epithelial Keratoconjunctivitis)（エビデンスレベル L5）。既存適応症：カンジダ症、クリプトコッカス症"
---

# Fluconazole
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

## フルコナゾール：カンジダ症・クリプトコッカス症から点状表層角結膜炎へ
{: .text-alpha }

## 一言要約

フルコナゾールは抗真菌薬（エルゴステロール合成阻害薬）で、元々カンジダ症とクリプトコッカス症の治療に使用されていました。
TxGNN モデルは**点状表層角結膜炎 (Punctate Epithelial Keratoconjunctivitis)** に有効である可能性を予測していますが、現時点で裏付けとなる**臨床試験・文献はありません**（モデル予測のみ）。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | カンジダ症、クリプトコッカス症 |
| 予測新規適応症 | 点状表層角結膜炎 (Punctate Epithelial Keratoconjunctivitis) |
| TxGNN 予測スコア | 0.9924 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 18 件以上） |
| 承認番号数 | 20 件以上 |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Fluconazole の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「フルコナゾールは真菌のチトクロムP450依存性酵素であるラノステロール14-α-脱メチル化酵素の高選択的阻害薬である。この酵素はラノステロールをエルゴステロールに変換する働きを持つ。その結果生じる正常ステロールの消失は真菌における14-α-メチルステロールの蓄積と相関しており、フルコナゾールの静真菌作用の原因である可能性がある。」英語原文："Fluconazole is a highly selective inhibitor of fungal cytochrome P450 dependent enzyme lanosterol 14-α-demethylase. This enzyme functions to convert lanosterol to ergosterol. The subsequent loss of normal sterols correlates with the accumulation of 14-α-methyl sterols in fungi and may be responsible for the fungistatic activity of fluconazole."（[DailyMed: Diflucan (fluconazole) prescribing information, Roerig](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f694c617-3383-416c-91b6-b94fda371204)、版 2026-04-02、参照日 2026-11-19）。既知の情報によると、フルコナゾールは真菌の CYP51（ラノステロール 14α-デメチラーゼ）を阻害してエルゴステロール合成を遮断するアゾール系抗真菌薬で、カンジダ症やクリプトコッカス症での有効性が確立しています。

ただし、この機序が関与するのは真菌が原因の病態に限られます。点状表層角結膜炎は、通常ウイルス性（アデノウイルスなど）または中毒性・炎症性であり、抗真菌作用が有効に働く機序的根拠は確立していません。TxGNN の高スコア（0.9924）は、現時点では裏付けのない計算上の予測と考えるべきです。真菌性の症例に限れば、限定的に妥当性を検討する余地はあります。

<!-- review:begin jp-lt-20261225-fluconazole-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Fluconazole を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT00304772](https://clinicaltrials.gov/study/NCT00304772) | Fluconazole Versus Micafungin for Candida Bloodstream Infection in Non-Neutropenic Patients | Phase 4 | Withdrawn | 0 | Department of Clinical Laboratory Medicine, Kyoto University Hospital | 2006-08 – 2008-12 |
| [NCT01806623](https://clinicaltrials.gov/study/NCT01806623) | The Study Of Fluconazole For Vulvovaginal Candidiasis | Phase 3 | Completed | 157 | Ai WOMEN'S CLINIC • Shirokane Ladies' Clinic • Takane Medical Clinic ほか 7 施設 | 2013-03-05 – 2013-11-22 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 2 件のうち 2 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-fluconazole-1 -->

## 日本市販情報

件数と状態はクイック概要と下表のとおりです。主な承認は以下のとおりです。

<!-- review:begin jp-lic-20261201s-fluconazole-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「有効な承認が20件あり、現在販売されています。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-fluconazole-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620002805 | フルコナゾールカプセル１００ｍｇ「アメル」 | 有効 |
| 620000122 | フルコナゾールカプセル１００ｍｇ「Ｆ」 | 有効 |
| 621688201 | フルコナゾールカプセル５０ｍｇ「サワイ」 | 有効 |
| 622765500 | フルコナゾール０．２％５０ｍＬ注射液 | 薬価削除（2026-03-31） |
| 616290164 | ジフルカンカプセル５０ｍｇ | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-fluconazole-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Fluconazole のデータには医薬品コードが 20 件あり、うち有効が 18 件、薬価基準から削除済みが 2 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 注液５０ｍｇ「Ｆ」 ０．１％５０ｍＬ | 1 |
| 規格・剤形 | 注液１００ｍｇ「サワイ」 ０．２％５０ｍＬ | 1 |
| 規格・剤形 | カプセル５０ｍｇ「ＪＧ」 | 1 |
| 規格・剤形 | カプセル１００ｍｇ「アメル」 | 1 |
| 規格・剤形 | 注１００ｍｇ「トーワ」 ０．２％５０ｍＬ | 1 |
| 規格・剤形 | 注液２００ｍｇ「サワイ」 ０．２％１００ｍＬ | 1 |
| 規格・剤形 | 注５０ｍｇ「トーワ」 ０．１％５０ｍＬ | 1 |
| 規格・剤形 | カプセル１００ｍｇ「Ｆ」 | 1 |
| 規格・剤形 | ほか 10 種類 | 10 |
| 単剤／配合剤 | 単剤 | 18 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 18 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-fluconazole-1 -->

## 安全性に関する考慮事項

- **TxGNNモデル（深層学習）が示す禁忌関連疾患**（添付文書の記載ではなく、モデルが学習した関連疾患間の類似性を反映したもので、生物学的根拠ではありません）：QT延長症候群、家族性QT延長症候群、腎疾患、尿管膿瘍、肝疾患、胆嚢疾患
- **薬物相互作用**（計 100 件中の主なもの）：
  - 重大（Major）：クロルプロパミド
  - 中等度（Moderate）：ファモチジン、ラベプラゾール、オメプラゾール、デキサメタゾン、ヒドロコルチゾン、ベタメタゾン、トリアムシノロン、ブデソニド、アプレピタント、ロペラミド、サキサグリプチンなど
  - 軽微（Minor）：アムホテリシン B、クラリスロマイシン

その他の安全性情報については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測は TxGNN のモデルスコアのみに基づき、臨床試験も文献もありません。さらに、抗真菌機序が非真菌性の角結膜炎に当てはまる根拠が乏しい状況です。

<!-- review:begin jp-lic-20261201s-fluconazole-2 -->

> **確認による訂正（2026-12-01）**：元の記載は「さらに、抗真菌機序が非真菌性の角結膜炎に当てはまる根拠が乏しく、日本では有効な承認も残っていません。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-fluconazole-2 -->

**進める場合に必要なもの：**
- 添付文書の警告・禁忌情報の取得（PMDA の添付文書を入手して解析）
- 詳細な作用機序データ（MOA）の補完（DrugBank）
- 点状表層角結膜炎のうち、真菌性など抗真菌薬が合理的に作用しうる病型の特定
- 前臨床・観察研究・症例報告などの文献調査
- 眼科用途に適した投与経路・剤形の検討（現状は経口・注射のみ）
- QT延長や肝腎機能に関する安全性評価、併用薬の相互作用の確認

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Diflucan (fluconazole) prescribing information, Roerig](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f694c617-3383-416c-91b6-b94fda371204) |
| 2026-12-01 | 「有効な承認が20件あり、現在販売されています。」→件数と状態はクイック概要と下表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 「さらに、抗真菌機序が非真菌性の角結膜炎に当てはまる根拠が乏しく、日本では有効…」→さらに、抗真菌機序が非真菌性の角結膜炎に当てはまる根拠が乏しい状況です。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 18 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 2 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**販売名（規格別）**：ジフルカンDS1400mg 40mg(懸濁後の内用液として)、ジフルカンカプセル100mg、ジフルカンカプセル50mg、ジフルカンドライシロップ350mg 10mg懸濁後の内用液として、フルコナゾール0.1%50mL注射液、フルコナゾール0.2%100mL注射液、フルコナゾール0.2%50mL注射液、フルコナゾールカプセル100mg、フルコナゾールカプセル50mg、フルコナゾール静注100mg 0.2%50mL、フルコナゾール静注200mg 0.2%100mL、フルコナゾール静注50mg 0.1%50mL、フルコナゾール静注液100mg 0.2%50mL、フルコナゾール静注液200mg 0.2%100mL、フルコナゾール静注液50mg 0.1%50mL
<!-- brand-names:end -->

