---
layout: default
title: Phenylephrine
parent: 中エビデンスレベル
nav_order: 243
evidence_level: L4
indication_count: 2
last_modified_at: 2026-12-01
monitor_inn: "Phenylephrine"
predicted_indications: ["nasal cavity disease", "trigeminal autonomic cephalalgia"]
description: "Phenylephrine：予測新適応症は鼻腔疾患 (nasal cavity disease)（エビデンスレベル L4）。薬価基準の品目：3 件（現在収載 3 件）"
---

# Phenylephrine
{: .fs-9 }

エビデンスレベル: **L4** | 予測適応症: **2** 件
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

## Phenylephrine: 鼻腔疾患 (nasal cavity disease)
{: .text-alpha }

## 一言要約

フェニレフリンは α1 アドレナリン受容体作動薬で、元々アレルギー性鼻炎、血管運動性鼻炎、風邪、咽頭炎、結膜炎、痔核などの治療に関連づけられてきました。
TxGNN モデルは**鼻腔疾患 (Nasal Cavity Disease)** に有効である可能性を予測していますが、臨床試験の登録はなく、**5 編の文献**（多くは配合剤や手術時の使用に関するもの）が間接的に関連するのみです。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 注射：急性低血圧又はショック時の補助治療、発作性上室頻拍、局所麻酔時の作用延長／点眼：診断または治療を目的とする散瞳 |
| 予測新規適応症 | 鼻腔疾患 (nasal cavity disease) |
| TxGNN 予測スコア | 0.9997 |
| エビデンスレベル | L4 |
| 日本市販状況 | 販売中（有効な承認 3 件／全 3 件） |
| 承認番号数 | 3 件（有効 3 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-phenylephrine-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（ネオシネジンコーワ注1mg、ネオシネジンコーワ5％点眼液）の効能又は効果は「注射：急性低血圧又はショック時の補助治療、発作性上室頻拍、局所麻酔時の作用延長／点眼：診断または治療を目的とする散瞳」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ネオシネジンコーワ注1mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00050725、2026年5月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00050725)；[添付文書（効能又は効果）：ネオシネジンコーワ5％点眼液（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00003695、2026年5月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00003695)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-phenylephrine-1 -->

## この予測が妥当である理由

米国 FDA が承認した Phenylephrine の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「フェニレフリン塩酸塩はα-1アドレナリン受容体作動薬である。」英語原文："Phenylephrine hydrochloride is an α-1 adrenergic receptor agonist."（[DailyMed: Biorphen (phenylephrine hydrochloride) prescribing information, Dr. Reddy's Laboratories Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2f715e4e-b269-b935-d2c9-003cb29770be)、版 2026-03-31、参照日 2026-11-19）。既知の情報によると、フェニレフリンは α1 アドレナリン受容体作動薬で、粘膜血管を収縮させ、鼻づまりや粘膜出血を軽減します。

既存の適応症（鼻炎、風邪、咽頭炎）はいずれも鼻・上気道粘膜の充血や浮腫を伴う疾患です。そのため、血管収縮作用が鼻腔疾患全般にも適用できる可能性があります。

ただし、鼻腔疾患に関するエビデンスは間接的です。主なものは、配合点鼻薬（Polydexa）の使用や内視鏡下副鼻腔手術での術野管理に関する報告で、フェニレフリン単剤の有効性を直接示したものではありません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [25133491](https://pubmed.ncbi.nlm.nih.gov/25133491/) | 2014 | RCT | PloS one | 慢性副鼻腔炎の内視鏡下副鼻腔手術で、トラネキサム酸の局所投与が出血と術野に与える影響を検討（三重盲検。フェニレフリン自体の評価ではない） |
| [37970776](https://pubmed.ncbi.nlm.nih.gov/37970776/) | 2023 | Review | Vestnik otorinolaringologii | 鼻・副鼻腔の炎症性疾患に対する病態に基づく治療のレビュー。粘膜の充血・腫脹を抑える薬剤選択の考え方を整理 |
| [37184554](https://pubmed.ncbi.nlm.nih.gov/37184554/) | 2023 | コホート | Vestnik otorinolaringologii | フェニレフリン含有の Polydexa 点鼻薬（デキサメタゾン・ネオマイシン・ポリミキシン B 配合）による術後の鼻粘膜の内視鏡所見を評価 |
| [40899890](https://pubmed.ncbi.nlm.nih.gov/40899890/) | 2025 | コホート | Vestnik otorinolaringologii | 急性鼻副鼻腔炎におけるフェニレフリン配合 Polydexa スプレーの安全性と有効性を実験的・臨床的に評価 |
| [7378007](https://pubmed.ncbi.nlm.nih.gov/7378007/) | 1980 | 症例集積 | Archives of ophthalmology | 涙嚢鼻腔吻合術でのコカイン中毒の報告。うち 1 例は点鼻フェニレフリンにも反応。高血圧性心血管疾患などでは注意が必要 |

<!-- review:begin jp-lt-20261225-phenylephrine-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Phenylephrine を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT04934748](https://clinicaltrials.gov/study/NCT04934748) | The GUARDIAN Trial - Vasopressor Sub-Study | Phase 4 | Enrolling By Invitation | 6254 | National Defense College | 2021-07-25 – 2027-04-25 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 1 件のうち 1 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-phenylephrine-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620002594 | ネオシネジンコーワ注５ｍｇ ０．５％１ｍＬ | 有効 |
| 620002593 | ネオシネジンコーワ注１ｍｇ ０．１％１ｍＬ | 有効 |
| 661310098 | ネオシネジンコーワ５％点眼液 | 有効 |

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-phenylephrine-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Phenylephrine のデータには医薬品コードが 3 件あり、うち有効が 3 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 注５ｍｇ ０．５％１ｍＬ | 1 |
| 規格・剤形 | 注１ｍｇ ０．１％１ｍＬ | 1 |
| 規格・剤形 | 液 | 1 |
| 単剤／配合剤 | 単剤 | 3 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 3 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-phenylephrine-1 -->

## 安全性に関する考慮事項

- **禁忌（関連疾患）**：高血圧、肝不全、てんかん、慢性閉塞性肺疾患、腎疾患、膵炎、血小板減少症、副腎皮質機能不全、甲状腺機能低下症、消化性潰瘍、炎症性腸疾患、精神疾患など。これは添付文書の記載ではなく、TxGNNモデル（ディープラーニング）が学習した関連疾患間の類似性を反映したものであり、生物学的な根拠ではありません。
- **薬物相互作用**：100 件が検出されました。そのうち確認できた 20 件はすべて中等度（Moderate）です。主なものは次のとおりです。
  - 糖尿病治療薬（アカルボース、グリメピリド、グリピジド、グリブリド、ダパグリフロジン、エンパグリフロジン、エキセナチド、インスリン製剤など）
  - 抗コリン薬（アトロピン点眼、ヒヨスチアミン、クリジニウム）
  - ジエチルプロピオン

警告や禁忌の添付文書情報は確認できていないため、詳細は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測スコアは高いものの、臨床試験がなく、文献も配合剤や術中使用に関する間接的なものにとどまります。現時点で再利用を進める根拠は不十分です。

<!-- review:begin jp-lic-20261201s-phenylephrine-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では販売されており、3件の承認のうち3件が有効ですが、現時点で再利用を進める根拠は不十分です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-phenylephrine-1 -->

**進める場合に必要なもの：**
- PMDA の添付文書から警告・禁忌情報を取得し、安全性スクリーニングを実施する
- DrugBank から作用機序（MOA）データを取得し、機序面の裏付けを補強する
- フェニレフリン単剤による鼻腔疾患への効果を直接評価した臨床試験・文献を調査する
- 剤形・投与経路（点鼻など）の適合性を確認する

<!-- review:begin jp-lic-20261106-phenylephrine-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「剤形・投与経路（点鼻など）の適合性を確認する／日本で承認が取り消された経緯を確認する」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-phenylephrine-1 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本で承認が取り消された経緯を確認する」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Biorphen (phenylephrine hydrochloride) prescribing information, Dr. Reddy's Laboratories Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2f715e4e-b269-b935-d2c9-003cb29770be) |
| 2026-12-01 | 「日本では販売されており、3件の承認のうち3件が有効ですが、現時点で再利用を進…」→現時点で再利用を進める根拠は不十分です。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→注射：急性低血圧又はショック時の補助治療、発作性上室頻拍、局所麻酔時の作用延長／点眼：診断… | 訂正 | [添付文書（効能又は効果）：ネオシネジンコーワ注1mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00050725、2026年5月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00050725)；[添付文書（効能又は効果）：ネオシネジンコーワ5％点眼液（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00003695、2026年5月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00003695)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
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

**商品名**：ネオシネジンコーワ

**販売名（規格別）**：ネオシネジンコーワ5%点眼液、ネオシネジンコーワ注1mg 0.1%1mL、ネオシネジンコーワ注5mg 0.5%1mL

**配合剤（この成分を含む）**：ミドリンP点眼液
<!-- brand-names:end -->

