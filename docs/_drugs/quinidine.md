---
layout: default
title: Quinidine
parent: モデル予測のみ
nav_order: 262
evidence_level: L5
indication_count: 1
monitor_inn: "Quinidine"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis"]
last_modified_at: 2026-11-24
description: "Quinidine：予測新適応症は腎性抗利尿ホルモン不適合分泌症候群 (nephrogenic syndrome of inappropriate antidiuresis)（エビデンスレベル L5）。既存適応症：期外収縮、新鮮心房細動、発作性心房細動、心房粗動"
---

# Quinidine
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

## キニジン：不整脈から腎性不適切抗利尿症候群へ
{: .text-alpha }

## 一言要約

キニジンはナトリウムチャネル遮断薬（クラス IA 抗不整脈薬）で、元々期外収縮や心房細動、心房粗動の治療に使用されていました。
TxGNN モデルは **腎性抗利尿ホルモン不適合分泌症候群 (nephrogenic syndrome of inappropriate antidiuresis)** に有効である可能性を予測していますが、
現在、関連する臨床試験や文献は **ありません**（モデル予測のみ）。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 期外収縮、新鮮心房細動、発作性心房細動、心房粗動 |
| 予測新規適応症 | 腎性抗利尿ホルモン不適合分泌症候群 (nephrogenic syndrome of inappropriate antidiuresis) |
| TxGNN 予測スコア | 0.9927 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 3 件／全 3 件） |
| 承認番号数 | 3 件（有効 3 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Quinidine の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「マラリア患者において、キニジンは主として赤血球内シゾント殺滅薬として作用し、スポロゾイト又は赤血球前期の原虫に対してはほとんど作用しない。キニジンは三日熱マラリア原虫（Plasmodium vivax）及び四日熱マラリア原虫（P. malariae）に対して生殖母体殺滅作用を示すが、熱帯熱マラリア原虫（P. falciparum）に対しては示さない。」英語原文："In patients with malaria, quinidine acts primarily as an intra-erythrocytic schizonticide, with little effect upon sporozites or upon pre-erythrocytic parasites. Quinidine is gametocidal to Plasmodium vivax and P. malariae, but not to P. falciparum."（[DailyMed: quinidine gluconate prescribing information, Golden State Medical Supply](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ad2ad985-cca2-25b5-e053-2995a90a402f)、版 2024-08-27、参照日 2026-11-19）。既知の情報によると、キニジンはクラス IA 抗不整脈薬に分類されるナトリウムチャネル遮断薬で、期外収縮や心房細動などの不整脈で使用されてきました。

腎性抗利尿ホルモン不適合分泌症候群は、バソプレシン V2 受容体（AVPR2）の機能獲得型変異により、水の再吸収が過剰になる疾患です。キニジンの作用（ナトリウムチャネル遮断）とこの受容体シグナルとの間に、確立した機序的なつながりは確認されていません。腎での水の扱いへの関与は推測にとどまり、この予測の根拠は現時点では TxGNN のモデル予測のみです。既存適応症との類似性についても、評価は未了です。

<!-- review:begin jp-lt-20261225-quinidine-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Quinidine を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT00789165](https://clinicaltrials.gov/study/NCT00789165) | Empiric Quinidine for Asymptomatic Brugada Syndrome | Phase 2/3 | Withdrawn | 0 | National Cardiovascular Center | 2009-12 – 2020-12-31 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 1 件のうち 1 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-quinidine-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 612120143 | キニジン硫酸塩水和物 | 有効 |
| 620249804 | キニジン硫酸塩錠１００ｍｇ「ＶＴＲＳ」 | 有効 |
| 620249604 | キニジン硫酸塩「ＶＴＲＳ」原末 | 有効 |

<!-- licenses:end -->

<!-- review:begin jp-lic-20261201s-quinidine-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「3 件の承認はいずれも有効で、現在、日本で販売されています。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-quinidine-1 -->

<!-- review:begin jp-lf-20261225-quinidine-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Quinidine のデータには医薬品コードが 3 件あり、うち有効が 3 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠１００ｍｇ「ＶＴＲＳ」 | 1 |
| 単剤／配合剤 | 単剤 | 3 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 3 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-quinidine-1 -->

## 安全性に関する考慮事項

- **禁忌（疾患との関連）**：知識グラフ上で、以下の疾患との禁忌関係が示されています（添付文書の記載ではありません）。
  - 心血管系：QT 延長症候群（家族性を含む）、トルサード・ド・ポワンツ、房室ブロック、進行性家族性心ブロック、左脚ブロック、心不全、ジギタリス中毒、低血圧
  - 腎・肝・胆道：腎疾患、膿尿管、肝疾患、胆嚢疾患
  - 神経筋：重症筋無力症、神経筋接合部疾患
  - その他：血小板減少症、カリウム欠乏症、乾癬、類乾癬、肺気腫、食道運動障害
- **薬物相互作用**：相互作用データは 100 件あります。主なものは次のとおりです。
  - 重大 (Major)：ロペラミド、クラリスロマイシン、ピコスルファート、ポリエチレングリコール（電解質配合）、ドラセトロン、エリグルスタット、パロノセトロン
  - 中等度 (Moderate)：ファモチジン、ラニチジン、シメチジン、メトホルミン、アプレピタント、アセチルサリチル酸、ビサコジル、グリコピロニウム、クロルプロパミド、グリメピリド、カリウムクエン酸塩、エルクサドリン、トロスピウム

警告や禁忌の詳細については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
この予測は TxGNN のモデル予測（ディープラーニング）のみに基づいており、臨床試験も文献もありません（L5）。キニジンと腎性不適切抗利尿症候群の間に機序的なつながりも確認できません。なお、日本での件数と状態はクイック概要と日本市販情報の表にあります。さらに、QT 延長や心ブロックなど重大な心血管リスクがあります。

<!-- review:begin jp-lic-20261201s-quinidine-2 -->

> **確認による訂正（2026-12-01）**：元の記載は「なお、日本ではキニジンは販売されており、3 件の承認はすべて有効です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-quinidine-2 -->

**進める場合に必要なもの：**
- 添付文書の警告・禁忌の取得（PMDA サイトから添付文書 PDF を入手して解析）。これがないと安全性スクリーニングに進めません。
- 詳細な作用機序データ（DrugBank API などから取得）
- キニジンと V2 受容体シグナル・腎での水再吸収との関連についての前臨床・機序研究の確認
- 関連する臨床試験・文献の系統的調査
- 投与経路の適合性評価（現在は未評価）
- 日本での供給状況の確認

<!-- review:begin jp-lic-20261106-quinidine-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「日本での供給状況の確認（承認が取り消されているため）」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-quinidine-1 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「承認が取り消されているため」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: quinidine gluconate prescribing information, Golden State Medical Supply](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ad2ad985-cca2-25b5-e053-2995a90a402f) |
| 2026-12-01 | 「3 件の承認はいずれも有効で、現在、日本で販売されています。」→（削除） | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 「なお、日本ではキニジンは販売されており、3 件の承認はすべて有効です。」→なお、日本での件数と状態はクイック概要と日本市販情報の表にあります。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 3 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 1 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**販売名（規格別）**：キニジン硫酸塩原末、キニジン硫酸塩水和物、キニジン硫酸塩錠100mg
<!-- brand-names:end -->

