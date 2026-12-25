---
layout: default
title: Amiodarone
parent: モデル予測のみ
nav_order: 23
evidence_level: L5
indication_count: 9
monitor_inn: "Amiodarone"
predicted_indications: ["catecholaminergic polymorphic ventricular tachycardia", "incessant infant ventricular tachycardia", "obsolete bundle branch block", "rheumatoid arthritis", "brachydactyly-syndactyly syndrome", "heparin cofactor 2 deficiency", "trichotillomania", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "gout"]
last_modified_at: 2026-12-01
description: "Amiodarone：予測新適応症はカテコラミン誘発性多形性心室頻拍 (catecholaminergic polymorphic ventricular tachycardia)（エビデンスレベル L5）。薬価基準の品目：11 件（現在収載 10 件）"
---

# Amiodarone
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **9** 件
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

## Amiodarone: カテコラミン誘発性多形性心室頻拍 (catecholaminergic polymorphic ventricular tachycardia)
{: .text-alpha }

## 一言要約

アミオダロンは、日本で抗不整脈薬（カリウムチャネル遮断薬）として市販されている薬です。
TxGNN モデルは**カテコラミン誘発性多形性心室頻拍 (catecholaminergic polymorphic ventricular tachycardia)** への有効性を予測しています。
ただし、アミオダロンをこの疾患で直接検証した臨床試験や文献は見つかっておらず、エビデンスレベルは **L5（モデル予測のみ）** です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 内服：生命に危険のある再発性不整脈（心室細動、心室性頻拍、心不全（低心機能）又は肥大型心筋症に伴う心房細動）で他の抗不整脈薬が無効か使用できない場合／注射：生命に危険のある不整脈（心室細動、血行動態不安定な心室頻拍）で難治性かつ緊急を要する場合、電気的除細動抵抗性の心室細動あるいは無脈性心室頻拍による心停止 |
| 予測新規適応症 | カテコラミン誘発性多形性心室頻拍 (catecholaminergic polymorphic ventricular tachycardia) |
| TxGNN 予測スコア | 0.9978 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 10 件／全 11 件） |
| 承認番号数 | 11 件（有効 10 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-amiodarone-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（アンカロン錠100、アンカロン注150）の効能又は効果は「内服：生命に危険のある再発性不整脈（心室細動、心室性頻拍、心不全（低心機能）又は肥大型心筋症に伴う心房細動）で他の抗不整脈薬が無効か使用できない場合／注射：生命に危険のある不整脈（心室細動、血行動態不安定な心室頻拍）で難治性かつ緊急を要する場合、電気的除細動抵抗性の心室細動あるいは無脈性心室頻拍による心停止」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：アンカロン錠100（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00003150、2024年7月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00003150)；[添付文書（効能又は効果）：アンカロン注150（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00052966、2024年7月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00052966)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-amiodarone-1 -->

## この予測が妥当である理由

米国 FDA が承認した Amiodarone の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「アミオダロンはクラスIII抗不整脈薬とされているが、Vaughan Williams分類の4つのクラスすべての電気生理学的特性を有する。アミオダロンは、クラスI薬と同様に高頻度ペーシング時にナトリウムチャネルを遮断し、クラスII薬と同様に非競合的な抗交感神経作用を示す。」英語原文："Amiodarone is considered a class III antiarrhythmic drug, but it possesses electrophysiologic characteristics of all four Vaughan Williams classes. Like class I drugs, amiodarone blocks sodium channels at rapid pacing frequencies, and like class II drugs, amiodarone exerts a noncompetitive antisympathetic action."（[DailyMed: Pacerone (amiodarone hydrochloride) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dcadce9c-d0a0-4235-8ff8-dd93c09e03b3)、版 2025-11-05、参照日 2026-11-19）。アミオダロンは K⁺・Na⁺・Ca²⁺ チャネルを複数遮断し、抗アドレナリン作用も持つ薬剤として知られています。

この疾患は、交感神経刺激で誘発される RyR2 などのカルシウム調節異常による不整脈です。理論上は、アミオダロンのカテコラミン刺激を抑える作用が不整脈の抑制に働く可能性があります。

しかし、この疾患の確立した治療はβ遮断薬とフレカイニドです。アミオダロンを支持する直接的な根拠は、現時点で確認できていません。上記の機序は仮説の段階にとどまります。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

この疾患でアミオダロンを検証した研究はありません。下表の文献は、疾患そのものの特徴、他の治療法、または抗不整脈薬全般を扱ったものです。

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [26513538](https://pubmed.ncbi.nlm.nih.gov/26513538/) | 2015 | Review | Expert Opin Pharmacother | 心室性不整脈に対する抗不整脈薬治療の進歩を概説（本疾患に特化した内容ではない） |
| [35892906](https://pubmed.ncbi.nlm.nih.gov/35892906/) | 2022 | システマティックレビュー（コホート） | Life (Basel) | 中国人患者の臨床像、遺伝子所見、不整脈転帰を整理 |
| [39076628](https://pubmed.ncbi.nlm.nih.gov/39076628/) | 2022 | Cohort | Rev Cardiovasc Med | 中国の都市における臨床像、遺伝的背景、医療資源利用と費用を検討 |
| [22553997](https://pubmed.ncbi.nlm.nih.gov/22553997/) | 2012 | Case report | Pacing Clin Electrophysiol | 除細動器作動の連鎖（ストーム）をフレカイニドで抑制した小児例 |
| [39735866](https://pubmed.ncbi.nlm.nih.gov/39735866/) | 2024 | Case report | Front Cardiovasc Med | 左心臓交感神経切除後に右側切除で不整脈が抑制された若年例 |
| [29668588](https://pubmed.ncbi.nlm.nih.gov/29668588/) | 2018 | Case report | Medicine | RYR2 変異を持つ 9 歳児で、診断が 6 年遅れた例 |

<!-- review:begin jp-lt-20261225-amiodarone-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Amiodarone を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT00993382](https://clinicaltrials.gov/study/NCT00993382) | Dose Ranging Study of Celivarone With Amiodarone as Calibrator for the Prevention of Implantable Cardioverter Defibrillator (ICD) Interventions or Dea… | Phase 2 | Completed | 486 | Investigational Site Number 392004 • Investigational Site Number 392005 • Investigational Site Number 392006 ほか 3 施設 | 2009-09 – 2011-05 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 1 件のうち 1 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-amiodarone-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 672120358 | アンカロン錠１００ １００ｍｇ（選） | 薬価削除（2026-03-31） |
| 612120358 | アンカロン錠１００ １００ｍｇ | 有効 |
| 620003885 | アミオダロン塩酸塩錠１００ｍｇ「サワイ」 | 有効 |
| 620004876 | アンカロン注１５０ １５０ｍｇ３ｍＬ | 有効 |
| 622609302 | アミオダロン塩酸塩静注１５０ｍｇ「ＴＥ」 ３ｍＬ | 有効 |

上表はデータ上の 11 件のうち 5 件です。

<!-- licenses:end -->

主要な承認のみを掲載しています。データには錠剤と注射剤の品目があります。件数と状態はクイック概要と上表のとおりです。

<!-- review:begin jp-lic-20261201s-amiodarone-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「有効な承認は合計 11 件で、錠剤と注射剤があります。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-amiodarone-1 -->

<!-- review:begin jp-lf-20261225-amiodarone-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Amiodarone のデータには医薬品コードが 11 件あり、うち有効が 10 件、薬価基準から削除済みが 1 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠１００ｍｇ「サワイ」 | 1 |
| 規格・剤形 | 錠１００ｍｇ「サンド」 | 1 |
| 規格・剤形 | 錠 | 1 |
| 規格・剤形 | 錠５０ｍｇ「ＴＥ」 | 1 |
| 規格・剤形 | 注１５０ １５０ｍｇ３ｍＬ（選） | 1 |
| 規格・剤形 | 錠１００ １００ｍｇ | 1 |
| 規格・剤形 | 錠１００ｍｇ「トーワ」 | 1 |
| 規格・剤形 | 注１５０ｍｇ「ＴＥ」 ３ｍＬ | 1 |
| 規格・剤形 | ほか 2 種類 | 2 |
| 単剤／配合剤 | 単剤 | 10 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 10 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-amiodarone-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：相互作用の記録は 100 件あります。重大（Major）に分類される主なものは次のとおりです。
  - クラリスロマイシン
  - シサプリド
  - ドラセトロン
  - アムホテリシン B（各製剤）
  - ヒドロコルチゾン
  - デキサメタゾン
  - クロトリマゾール
  - エリグルスタット
  - アガルシダーゼ ベータ
  - QT 延長作用や電解質異常を介する組み合わせに、特に注意が必要です。
- **注意が必要な病態**：データ上、次の病態が挙げられています。使用の際は添付文書で確認してください。
  - QT 延長症候群、トルサード ド ポワント、房室ブロック、洞不全症候群
  - 甲状腺機能低下症・亢進症
  - 間質性肺疾患、過敏性肺炎
  - 肝疾患
  - 視神経炎、角膜沈着物
  - 末梢神経障害
  - カリウム欠乏

添付文書の警告・禁忌の詳細は、今回の集計データでは確認できていません。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 予測スコアは高いものの、アミオダロンをこの疾患で検証した臨床試験や文献がなく、エビデンスはモデル予測のみ（L5）です。
- 既存の標準治療（β遮断薬、フレカイニド）があり、アミオダロンが優先される根拠は示されていません。

**進める場合に必要なもの：**
- この疾患でのアミオダロンの有効性を直接検討した研究（前臨床・症例集積・臨床試験）の探索と整理
- 詳細な作用機序データ（MOA）の補充
- 添付文書に基づく警告・禁忌の確認と、安全性評価の実施
- 標準治療との位置づけの比較
- QT 延長を起こしうる併用薬を考慮した、相互作用の管理方針

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Pacerone (amiodarone hydrochloride) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dcadce9c-d0a0-4235-8ff8-dd93c09e03b3) |
| 2026-12-01 | 「有効な承認は合計 11 件で、錠剤と注射剤があります。」→データには錠剤と注射剤の品目があります。件数と状態はクイック概要と上表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→内服：生命に危険のある再発性不整脈（心室細動、心室性頻拍、心不全（低心機能）又は肥大型心筋… | 訂正 | [添付文書（効能又は効果）：アンカロン錠100（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00003150、2024年7月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00003150)；[添付文書（効能又は効果）：アンカロン注150（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00052966、2024年7月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00052966)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 10 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 1 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：アンカロン

**販売名（規格別）**：アミオダロン塩酸塩100mg錠、アミオダロン塩酸塩速崩錠100mg、アミオダロン塩酸塩速崩錠50mg、アミオダロン塩酸塩錠100mg、アミオダロン塩酸塩静注150mg 3mL、アンカロン注150 150mg3mL、アンカロン錠100 100mg
<!-- brand-names:end -->

