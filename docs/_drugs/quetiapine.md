---
layout: default
title: Quetiapine
parent: モデル予測のみ
nav_order: 261
evidence_level: L5
indication_count: 10
monitor_inn: "Quetiapine"
predicted_indications: ["retinal dystrophy with or without extraocular anomalies", "congenital disorder of glycosylation with defective fucosylation", "hydranencephaly (disease)", "distal 17p13.3 microdeletion syndrome", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "myopia X-linked", "Charcot-Marie-Tooth disease, demyelinating, type 1G", "trichotillomania", "syndromic myopia", "myopia 26, X-linked, female-limited"]
last_modified_at: 2026-11-24
description: "Quetiapine：予測新適応症は網膜ジストロフィー（眼外異常を伴う、または伴わない）（エビデンスレベル L5）。既存適応症：統合失調症、双極性障害におけるうつ症状"
---

# Quetiapine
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

## クエチアピン：統合失調症から網膜ジストロフィーへ
{: .text-alpha }

## 一言要約

クエチアピンは非定型抗精神病薬で、元々は統合失調症と双極性障害におけるうつ症状の治療に使用されていました。
TxGNN モデルは**網膜ジストロフィー（retinal dystrophy with or without extraocular anomalies）**に有効である可能性を予測しています。ただし、現時点で支持する臨床試験・文献はなく、**モデル予測のみ（L5）**の段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 統合失調症、双極性障害におけるうつ症状 |
| 予測新規適応症 | 網膜ジストロフィー（眼外異常を伴う、または伴わない） |
| TxGNN 予測スコア | 0.9957 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 22 件以上） |
| 承認番号数 | 24 件以上 |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Quetiapine の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「記載された適応症におけるクエチアピンの作用機序は明らかではない。しかし、これらの適応症におけるクエチアピンの有効性は、ドパミン 2 型（D 2 ）受容体拮抗作用とセロトニン 2A 型（5HT 2A ）受容体拮抗作用の組み合わせを介している可能性がある。」英語原文："The mechanism of action of quetiapine in the listed indications is unclear. However, the efficacy of quetiapine in these indications could be mediated through a combination of dopamine type 2 (D 2 ) and serotonin type 2A (5HT 2A ) antagonism."（[DailyMed: Quetiapine Extended Release (quetiapine) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6953175c-78ec-442c-b91d-97dfb57db933)、版 2026-10-08、参照日 2026-11-19）。一般に知られているクエチアピンの薬理は、ドパミン D2、セロトニン 5-HT2A、ヒスタミン H1、α1 受容体に対する拮抗作用です。これらは精神症状の制御に関わる経路で、統合失調症と双極性障害のうつ症状での有効性が確認されています。

一方、遺伝性網膜変性の病態は、これらの受容体経路とは直接結びつきません。既存適応症との関連性も、機序の面から見て確立されていません。現時点で予測を支えているのは TxGNN のスコアだけで、機序的な裏付けは見当たりません。このため、予測は仮説の域を出ず、妥当性を裏付ける根拠は不足しています。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

<!-- review:begin jp-lt-20261225-quetiapine-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Quetiapine を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT01129674](https://clinicaltrials.gov/study/NCT01129674) | A Long-Term, Open-Label, Study on Schizophrenia | Phase 2/3 | Terminated | 560 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2010-06 – 2012-10 |
| [NCT04521478](https://clinicaltrials.gov/study/NCT04521478) | A Study to Test the Effect of Different Doses of BI 1358894 and Quetiapine in People With Depression | Phase 2 | Completed | 389 | National Center for Global Health and Medicine Kohnodai Hospital • Kaku Mental Clinic • Fukuoka University Hospital ほか 17 施設 | 2020-11-20 – 2024-02-02 |
| [NCT01725282](https://clinicaltrials.gov/study/NCT01725282) | Study to Evaluate the Effect and Safety of Quetiapine Extended Release (XR) (FK949E) in Major Depressive Disorder | Phase 2 | Completed | 172 | Hokkaidou • Kantou • Kinki | 2011-12-14 – 2013-08-24 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 3 件のうち 3 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-quetiapine-1 -->

## 日本市販情報

件数と状態はクイック概要と下表のとおりです。

<!-- review:begin jp-lic-20261201s-quetiapine-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本で取得された承認 20 件は現在有効で、国内で販売されています。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-quetiapine-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 610443072 | セロクエル２５ｍｇ錠 | 有効 |
| 610443073 | セロクエル１００ｍｇ錠 | 有効 |
| 621955701 | セロクエル２００ｍｇ錠 | 有効 |
| 620001928 | セロクエル細粒５０％ | 有効 |
| 622180001 | クエチアピン錠２５ｍｇ「明治」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-quetiapine-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Quetiapine のデータには医薬品コードが 24 件あり、うち有効が 22 件、薬価基準から削除済みが 2 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠 | 5 |
| 規格・剤形 | 錠５０ｍｇ「タカタ」 | 1 |
| 規格・剤形 | 細粒５０％「トーワ」 | 1 |
| 規格・剤形 | 錠１２．５ｍｇ「アメル」 | 1 |
| 規格・剤形 | 錠１００ｍｇ「日新」 | 1 |
| 規格・剤形 | 錠１００ｍｇ「ＶＴＲＳ」 | 1 |
| 規格・剤形 | 錠１００ｍｇ「タカタ」 | 1 |
| 規格・剤形 | 錠１００ｍｇ「ニプロ」 | 1 |
| 規格・剤形 | ほか 10 種類 | 10 |
| 単剤／配合剤 | 単剤 | 22 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 22 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-quetiapine-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：100 件の相互作用が登録されています。
  - **重大（Major）**：ブプロピオン、モルヒネ
  - **中等度（Moderate）**：アカルボース、ファモチジン、エピネフリン、メトホルミン、ピオグリタゾン、アトロピン、デキサメタゾン、ロペラミドなど
  - 血糖降下薬、抗コリン薬、中枢抑制作用のある薬剤との併用には注意が必要です。
- **知識グラフ上の禁忌関連疾患**（添付文書の記載ではありません）：
  - 循環器：高血圧、起立性低血圧、QT延長症候群、トルサード・ド・ポワント、心筋梗塞
  - 代謝・内分泌：糖尿病、糖尿病性ケトアシドーシス、高脂血症、肥満、甲状腺機能低下症
  - 血液：好中球減少症、無顆粒球症
  - 神経・肝胆：てんかん、肝疾患、胆嚢疾患

  添付文書の警告・禁忌は今回のデータに含まれていないため、実際の禁忌は添付文書で確認してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 臨床試験も文献もなく、根拠は TxGNN のスコアのみです。
- クエチアピンの受容体拮抗作用と遺伝性網膜変性の病態との間に機序的なつながりは確認できず。

<!-- review:begin jp-lic-20261106-quetiapine-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「クエチアピンの受容体拮抗作用と遺伝性網膜変性の病態との間に機序的なつながりは確認できず、日本での有効な承認もありません。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-quetiapine-1 -->

**進める場合に必要なもの：**
- 添付文書（PMDA）の警告・禁忌の取得と安全性スクリーニング
- DrugBank からの作用機序データの補完
- 網膜変性に対する機序仮説の提示と、前臨床での検証
- 他の予測候補の優先的な検討。たとえば、同じ予測リストの**抜毛症（trichotillomania）**には症例報告とレビューが 6 件あり（L4）、強迫スペクトラムとの関連から機序的にも説明しやすく、研究課題として優先度が高い候補です。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本での有効な承認もありません」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Quetiapine Extended Release (quetiapine) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6953175c-78ec-442c-b91d-97dfb57db933) |
| 2026-12-01 | 「日本で取得された承認 20 件は現在有効で、国内で販売されています。」→件数と状態はクイック概要と下表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 22 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 3 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：セロクエル、ビプレッソ

**販売名（規格別）**：クエチアピンフマル酸塩12.5mg錠、クエチアピンフマル酸塩25mg錠、クエチアピン細粒10%、クエチアピン細粒50%、クエチアピン錠100mg、クエチアピン錠12.5mg、クエチアピン錠200mg、クエチアピン錠25mg、クエチアピン錠50mg、セロクエル100mg錠、セロクエル200mg錠、セロクエル25mg錠、セロクエル細粒50%
<!-- brand-names:end -->

