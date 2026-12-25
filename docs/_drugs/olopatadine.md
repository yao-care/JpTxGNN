---
layout: default
title: Olopatadine
parent: モデル予測のみ
nav_order: 226
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-01
description: "Olopatadine：予測新適応症は酒さ性結膜炎 (Rosacea Conjunctivitis)（エビデンスレベル L5）。既存適応症：アレルギー性鼻炎、じん麻疹、皮膚疾患に伴うそう痒（湿疹・皮膚炎、痒疹、皮膚そう痒症、尋常性乾癬など）"
monitor_inn: "Olopatadine"
predicted_indications: ["rosacea conjunctivitis"]
---

# Olopatadine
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

## オロパタジン：アレルギー性鼻炎・尋常性乾癬から酒さ性結膜炎へ
{: .text-alpha }

## 一言要約

オロパタジンは H1 受容体拮抗薬（抗アレルギー薬）で、元々アレルギー性鼻炎および尋常性乾癬の治療に使用されていました。
TxGNN モデルは**酒さ性結膜炎 (Rosacea Conjunctivitis)** に有効である可能性を予測していますが、
現時点で関連する**臨床試験・文献は確認されておらず**、モデル予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | アレルギー性鼻炎、じん麻疹、皮膚疾患に伴うそう痒（湿疹・皮膚炎、痒疹、皮膚そう痒症、尋常性乾癬、多形滲出性紅斑）（小児はアレルギー性鼻炎、じん麻疹、皮膚疾患（湿疹・皮膚炎、皮膚そう痒症）に伴うそう痒） |
| 予測新規適応症 | 酒さ性結膜炎 (Rosacea Conjunctivitis) |
| TxGNN 予測スコア | 0.9941 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 18 件以上） |
| 承認番号数 | 21 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201o-olopatadine-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／アレルギー性鼻炎、尋常性乾癬（抗アレルギー薬、H1 受容体拮抗薬）」でした。訂正：添付文書（アレロック顆粒0.5％）の効能・効果は「アレルギー性鼻炎、じん麻疹、皮膚疾患に伴うそう痒（湿疹・皮膚炎、痒疹、皮膚そう痒症、尋常性乾癬、多形滲出性紅斑）（小児はアレルギー性鼻炎、じん麻疹、皮膚疾患（湿疹・皮膚炎、皮膚そう痒症）に伴うそう痒）」です。「アレルギー性鼻炎、尋常性乾癬（抗アレルギー薬、H1 受容体拮抗薬）」は効能・効果の一部しか載せていないか、薬効分類名を含んでいます（2026-12-01 確認）。出典：[添付文書（効能または効果）：アレロック顆粒0.5％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00059790）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00059790)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-olopatadine-1 -->

## この予測が妥当である理由

米国 FDA が承認した Olopatadine の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「オロパタジンはヒスタミン H 1 受容体拮抗薬である。オロパタジンの抗ヒスタミン作用は、摘出組織、動物モデル及びヒトにおいて確認されている。」英語原文："Olopatadine is a histamine H 1 receptor antagonist. The antihistaminic activity of olopatadine has been documented in isolated tissues, animal models, and humans."（[DailyMed: olopatadine hydrochloride prescribing information, Apotex Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3aa27224-7b72-38eb-0c21-b8d73525ee85)、版 2026-09-15、参照日 2026-11-19）。既知の情報によると、オロパタジンは H1 受容体拮抗作用とマスト細胞安定化作用を持つ抗アレルギー薬で、アレルギー性結膜炎などヒスタミン関連の疾患で使用されてきました。そのため、ヒスタミンが関与する眼表面の炎症を和らげる可能性があります。

一方で、酒さに伴う眼の炎症は、主にマイボーム腺機能不全や涙液層の不安定化、ヒスタミン以外の経路によって生じます。アレルギー性疾患との機序的な重なりは限定的で、効果は一部の症状に限られる可能性があります。

TxGNN の高いスコア（0.9941）は予測値にすぎません。これを裏付ける臨床試験や文献は、現時点ではありません。

<!-- review:begin jp-lic-20261106-olopatadine-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「主要な承認（いずれも取消済み）：」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-olopatadine-1 -->

<!-- review:begin jp-lt-20261225-olopatadine-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Olopatadine を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT01109485](https://clinicaltrials.gov/study/NCT01109485) | Clinical Evaluation of 0.1% Olopatadine Hydrochloride Ophthalmic Solution in Pediatric Patients | Phase 4 | Completed | 42 | Contact Alcon Call Center For Trial Locations | 2010-03 – 2011-07 |
| [NCT02161146](https://clinicaltrials.gov/study/NCT02161146) | AGN-229666 Ophthalmic Solution in Japanese Patients With Allergic Conjunctivitis | Phase 3 | Completed | 240 | Tokyo | 2014-06-04 – 2014-12-20 |
| [NCT01037179](https://clinicaltrials.gov/study/NCT01037179) | An Open-Label, Long-Term Study With AL-4943A Ophthalmic Solution, 0.2% in Patients With Allergic Conjunctivitis | Phase 3 | Completed | 110 | Investigational Center | 2010-02 – 2010-05 |
| [NCT01363700](https://clinicaltrials.gov/study/NCT01363700) | Study of DE-114 Ophthalmic Solution in Patients With Allergic Conjunctivitis | Phase 3 | Completed | 87 | Santen study sites | – |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 4 件のうち 4 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-olopatadine-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622938301 | オロパタジン塩酸塩錠５ｍｇ「フェルゼン」 | 有効 |
| 620004365 | パタノール点眼液０．１％ | 有効 |
| 670443066 | アレロック錠２．５ ２．５ｍｇ（選） | 有効 |
| 670443067 | アレロック錠５ ５ｍｇ（選） | 有効 |
| 622873601 | オロパタジン点眼液０．１％「トーワ」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-olopatadine-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Olopatadine のデータには医薬品コードが 21 件あり、うち有効が 18 件、薬価基準から削除済みが 3 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠２．５ ２．５ｍｇ（選） | 2 |
| 規格・剤形 | 錠 | 2 |
| 規格・剤形 | 錠５ｍｇ「フェルゼン」 | 1 |
| 規格・剤形 | 錠２．５ｍｇ「ダイト」 | 1 |
| 規格・剤形 | 錠２．５ｍｇ「トーワ」 | 1 |
| 規格・剤形 | 液０．１％ | 1 |
| 規格・剤形 | 錠２．５ｍｇ「ＪＧ」 | 1 |
| 規格・剤形 | 錠５ｍｇ「杏林」 | 1 |
| 規格・剤形 | ほか 8 種類 | 8 |
| 単剤／配合剤 | 単剤 | 18 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 18 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-olopatadine-1 -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連疾患**（添付文書の記載ではなく、TxGNN 知識グラフ由来）：下気道疾患、副鼻腔疾患、鼻腔疾患、上気道疾患
- **薬物相互作用**：相互作用データベースで 100 件が報告されています。主なものはパントプラゾール、ドキシサイクリン、メトホルミン、オメプラゾール、シメチジン、プレドニゾンなどですが、重症度は「不明」のため、臨床的な重要度は評価できません。

詳細な警告・禁忌は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 予測スコアは高いものの、裏付ける臨床試験・文献がなく、エビデンスは L5（モデル予測のみ）です。
- 酒さ性結膜炎の病態にはヒスタミン以外の要因が大きく関わるため、現時点で進める根拠は不足しています。

<!-- review:begin jp-lic-20261201s-olopatadine-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では販売されており、有効な承認(許可)が20件ありますが、酒さ性結膜炎の病態にはヒスタミン以外の要因が大きく関わるため、現時点で進める根拠は不足しています。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-olopatadine-1 -->

**進める場合に必要なもの：**
- 添付文書（PMDA）の警告・禁忌情報の取得と安全性スクリーニング
- 作用機序（MOA）データの補充（DrugBank など）
- 酒さ性結膜炎に関する臨床試験・文献の系統的調査
- 投与経路（点眼剤など）の適合性評価
- 既存適応症との類似性の評価
- 現在の日本での供給状況の確認

<!-- review:begin jp-lic-20261106-olopatadine-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「取消済み承認の経緯の確認と、現在の日本での供給状況の確認」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-olopatadine-2 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「主要な承認（いずれも取消済み）：」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「取消済み承認の経緯の確認と」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: olopatadine hydrochloride prescribing information, Apotex Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3aa27224-7b72-38eb-0c21-b8d73525ee85) |
| 2026-12-01 | 「- 日本では販売されており、有効な承認(許可)が20件ありますが、酒さ性結膜…」→- 酒さ性結膜炎の病態にはヒスタミン以外の要因が大きく関わるため、現時点で進める根拠は不足してい… | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：アレルギー性鼻炎、尋常性乾癬（抗アレルギー薬、H1 受容体拮抗薬）→アレルギー性鼻炎、じん麻疹、皮膚疾患に伴うそう痒（湿疹・皮膚炎、痒疹、皮膚そう痒… | 訂正 | [添付文書（効能または効果）：アレロック顆粒0.5％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00059790）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00059790)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：アレルギー性鼻炎、尋常性乾癬（抗アレルギー薬、H1 受容体拮抗薬）→アレルギー性鼻炎、じん麻疹、皮膚疾患に伴うそう痒（湿疹・皮膚炎、痒疹、皮膚そう痒… | 訂正 | [添付文書（効能または効果）：アレロック顆粒0.5％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00059790）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00059790)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 18 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 4 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：アレロック、パタノール

**販売名（規格別）**：アレロックOD錠2.5 2.5mg、アレロックOD錠5 5mg、アレロック錠2.5 2.5mg、アレロック錠5 5mg、アレロック顆粒0.5%、オロパタジン塩酸塩2.5mg口腔内崩壊錠、オロパタジン塩酸塩2.5mg錠、オロパタジン塩酸塩5mg口腔内崩壊錠、オロパタジン塩酸塩5mg錠、オロパタジン塩酸塩ODフィルム2.5mg、オロパタジン塩酸塩ODフィルム5mg、オロパタジン塩酸塩OD錠2.5mg、オロパタジン塩酸塩OD錠5mg、オロパタジン塩酸塩ドライシロップ1%、オロパタジン塩酸塩錠2.5mg、オロパタジン塩酸塩錠5mg、オロパタジン塩酸塩顆粒0.5%、オロパタジン点眼液0.1%、パタノール点眼液0.1%
<!-- brand-names:end -->

