---
layout: default
title: Miglitol
parent: モデル予測のみ
nav_order: 210
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Miglitol：予測新適応症は巣状スティフリム症候群 (Focal Stiff Limb Syndrome)（エビデンスレベル L5）。既存適応症：糖尿病（α-グルコシダーゼ阻害薬）"
monitor_inn: "Miglitol"
predicted_indications: ["focal stiff limb syndrome", "classic stiff person syndrome", "thiamine-responsive dysfunction syndrome", "opsismodysplasia", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pancreatic agenesis", "pressure-induced localized lipoatrophy", "idiopathic localized lipodystrophy"]
---

# Miglitol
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

## ミグリトール：糖尿病から巣状スティフリム症候群へ
{: .text-alpha }

## 一言要約

ミグリトールは α-グルコシダーゼ阻害薬で、元々は糖尿病の食後高血糖の改善に使用されていました。
TxGNN モデルは**巣状スティフリム症候群 (focal stiff limb syndrome)** に有効である可能性を予測していますが、関連する**臨床試験は 0 件、文献も 0 編**で、モデル予測のみの段階です。
なお、予測上位 10 位の 1 型糖尿病にはまとまったエビデンスがあり、後述の補足にまとめました。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 糖尿病（α-グルコシダーゼ阻害薬） |
| 予測新規適応症 | 巣状スティフリム症候群 (Focal Stiff Limb Syndrome) |
| TxGNN 予測スコア | 0.9987 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 20 件以上） |
| 承認番号数 | 22 件以上 |
| 推奨決定 | Hold |

## この予測が妥当である理由

現在、詳細な作用機序データは収録されていません。ミグリトールは小腸の α-グルコシダーゼを阻害して炭水化物の消化・吸収を遅らせ、食後血糖の急上昇を抑える薬剤として知られています。

一方、限局性硬直肢症候群は、抗 GAD 抗体などの自己免疫や GABA 系の異常が関わるとされる神経疾患です。ミグリトールの作用はこれらの病態に直接関係せず、**機序的な裏付けは確認できません**。このスコアは TxGNN モデル（深層学習）によるもので、モデルが関連疾患間で学習した類似性を反映している可能性があり、生物学的な根拠ではありません。同じ理由で、古典的スティッフパーソン症候群（0.9987）など上位の他の予測にも機序的根拠はありません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

<!-- review:begin jp-lt-20261225-miglitol-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Miglitol を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT00213070](https://clinicaltrials.gov/study/NCT00213070) | Double-Blind Trial of Miglitol in Type 2 Diabetic Patients With Insulin Treatment | Phase 3 | Completed | – | Aichi • Chiba • Fukuoka ほか 13 施設 | – |
| [NCT00213109](https://clinicaltrials.gov/study/NCT00213109) | Open Trial of Miglitol in Type 1 Diabetic Patients With Insulin Treatment | Phase 3 | Completed | – | Chiba • Fukuoka • Gifu ほか 4 施設 | – |
| [NCT00213122](https://clinicaltrials.gov/study/NCT00213122) | Effects of Miglitol on Daily Plasma Glucose in type2 Diabetes Treated With Insulin | Phase 3 | Completed | – | Ibaraki | – |
| [NCT00334399](https://clinicaltrials.gov/study/NCT00334399) | Double-Blind Trial of Miglitol in Type 2 Diabetic Patients Treated With Biguanide | Phase 3 | Completed | – | Aichi • Chiba • Fukuoka ほか 10 施設 | – |
| [NCT00334503](https://clinicaltrials.gov/study/NCT00334503) | Open Trial of Miglitol in Type 2 Diabetic Patients Treated With Biguanide | Phase 3 | Completed | – | Aichi • Chiba • Fukuoka ほか 10 施設 | – |
| [NCT00380822](https://clinicaltrials.gov/study/NCT00380822) | Double-Blind Study of Miglitol in Japanese With type2 Diabetes | Phase 3 | Completed | – | Aichi • Chiba • Fukuoka ほか 24 施設 | – |
| [NCT01099839](https://clinicaltrials.gov/study/NCT01099839) | A Study to Assess Drug-Drug Interaction Between ASP1941 and Miglitol | Phase 1 | Completed | 30 | Kantou | 2010-02 – 2010-04 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 7 件のうち 7 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-miglitol-1 -->

## 日本市販情報

件数と状態はクイック概要と下表のとおりです。主なものは次のとおりです。

<!-- review:begin jp-lic-20261201s-miglitol-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「承認は 20 件あり、現在有効です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-miglitol-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622544301 | ミグリトール錠２５ｍｇ「トーワ」 | 有効 |
| 622935100 | ミグリトール２５ｍｇ錠 | 有効 |
| 622664201 | ミグリトール錠５０ｍｇ「ＪＧ」 | 有効 |
| 622544501 | ミグリトール錠７５ｍｇ「トーワ」 | 有効 |
| 620003129 | セイブル錠７５ｍｇ | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-miglitol-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Miglitol のデータには医薬品コードが 22 件あり、うち有効が 20 件、薬価基準から削除済みが 2 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠 | 4 |
| 規格・剤形 | 錠２５ｍｇ「トーワ」 | 2 |
| 規格・剤形 | 錠５０ｍｇ | 2 |
| 規格・剤形 | 錠５０ｍｇ（選） | 2 |
| 規格・剤形 | 錠７５ｍｇ「サワイ」 | 1 |
| 規格・剤形 | 錠５０ｍｇ「ＪＧ」 | 1 |
| 規格・剤形 | 錠７５ｍｇ「トーワ」 | 1 |
| 規格・剤形 | 錠７５ｍｇ（選） | 1 |
| 規格・剤形 | ほか 6 種類 | 6 |
| 単剤／配合剤 | 単剤 | 20 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 20 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-miglitol-1 -->

## 安全性に関する考慮事項

添付文書上の警告・禁忌は取得できていないため、添付文書を参照してください。以下は参考情報です。

- **知識グラフ上の禁忌関連疾患**（添付文書の記載ではありません）：腎疾患、膿尿管症、炎症性腸疾患、潰瘍性大腸炎、感染症、低血糖、外傷
- **薬物相互作用**：100 件が該当しました。主な Moderate 相互作用は次のとおりです。
  - 交感神経作動薬：エピネフリン、フェニレフリン、プソイドエフェドリン
  - β2 刺激薬：サルブタモール、ホルモテロール
  - 副腎皮質ステロイド：ヒドロコルチゾン、トリアムシノロン
  - エストロゲン：エチニルエストラジオール、エストラジオール
  - その他：アセタゾラミド、ヒドロクロロチアジド、エタノール、アリピプラゾール、アセナピン、アルペリシブ、アスパラギナーゼ

## 補足：エビデンスのある予測候補（1 型糖尿病）

作用機序は、小腸での炭水化物消化を遅らせて食後血糖の急上昇を抑えるというものです。インスリンの代替ではなく併用が前提です。

エビデンスレベルは、完了した Phase 3 試験が 1 件のため、判定ルール上は **L2 相当**です。

### 臨床試験

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT00213109](https://clinicaltrials.gov/study/NCT00213109) | Phase 3 | 完了 | 不明 | インスリン治療中の 1 型糖尿病患者におけるミグリトールの有効性と安全性を評価した非盲検試験 |

### 文献

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [2060451](https://pubmed.ncbi.nlm.nih.gov/2060451/) | 1991 | RCT | Diabetes Care | 1 型糖尿病で、食事負荷後の血糖とインスリン投与タイミングへの影響を検討 |
| [2180090](https://pubmed.ncbi.nlm.nih.gov/2180090/) | 1990 | RCT | S Afr Med J | ミグリトール 50 mg がプラセボに比べ食後 30・60 分の血糖上昇を有意に抑制 |
| [2663321](https://pubmed.ncbi.nlm.nih.gov/2663321/) | 1989 | RCT | Diabetes Res | 13 例で血糖曲線下面積が有意に低下（p<0.01）、空腹時血糖は低下せず |
| [21869539](https://pubmed.ncbi.nlm.nih.gov/21869539/) | 2011 | Cohort | Endocr J | 強化インスリン療法中の 1 型糖尿病 11 例で、血糖管理、低血糖頻度、インクレチン反応を評価 |
| [24843410](https://pubmed.ncbi.nlm.nih.gov/24843410/) | 2010 | Cohort | J Diabetes Investig | 1 型糖尿病における食後高血糖に対し、インスリンとの併用が有益である可能性を示唆 |
| [12073790](https://pubmed.ncbi.nlm.nih.gov/12073790/) | 2002 | Review | Rev Med Liege | 食後高血糖の薬物療法として、α-グルコシダーゼ阻害薬を含む選択肢を概説 |
| [11460577](https://pubmed.ncbi.nlm.nih.gov/11460577/) | 2001 | Review | Exp Clin Endocrinol Diabetes | 経口血糖降下薬（SU 薬、α-グルコシダーゼ阻害薬、インスリン抵抗性改善薬）の総説 |

## 結論と次のステップ

**決定：Hold**

**理由：**
- 最上位の予測である巣状スティフリム症候群には、臨床試験も文献もなく、機序的な根拠も見当たらないため、現時点で開発を進める根拠がありません。

<!-- review:begin jp-lic-20261106-miglitol-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「最上位の予測である巣状スティフリム症候群には、臨床試験も文献もなく、機序的な根拠も見当たらないため、現時点で開発を進める根拠がありません。／日本では全承認が整理済みで、現在市販されている製剤もありません。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-miglitol-1 -->

**進める場合に必要なもの：**
- 添付文書（警告・禁忌）の取得と確認
- 詳細な作用機序データの補充
- 巣状スティフリム症候群との生物学的関連を示す前臨床データ
- 1 型糖尿病の補助療法を優先候補とする場合は、現行の臨床ガイドラインとの整合確認、Phase 3 試験の結果の精査、低血糖リスクを含む安全性評価（その場合は Proceed with Guardrails が妥当）

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本では全承認が整理済みで、現在市販されている製剤もありません」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-12-01 | 「承認は 20 件あり、現在有効です。」→件数と状態はクイック概要と下表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 20 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 7 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：セイブル

**販売名（規格別）**：セイブルOD錠25mg、セイブルOD錠50mg、セイブルOD錠75mg、セイブル錠25mg、セイブル錠50mg、セイブル錠75mg、ミグリトール25mg口腔内崩壊錠、ミグリトール25mg錠、ミグリトールOD錠25mg、ミグリトールOD錠50mg、ミグリトールOD錠75mg、ミグリトール錠25mg、ミグリトール錠50mg、ミグリトール錠75mg
<!-- brand-names:end -->

