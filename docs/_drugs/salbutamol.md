---
layout: default
title: Salbutamol
parent: モデル予測のみ
nav_order: 275
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-24
description: "Salbutamol：予測新適応症は乳頭結膜炎 (Papillary Conjunctivitis)（エビデンスレベル L5）。既存適応症：喘息、気管支疾患"
monitor_inn: "Salbutamol"
predicted_indications: ["papillary conjunctivitis", "nasal cavity disease", "pharyngitis", "acute laryngopharyngitis", "anaphylaxis", "common cold", "atopic conjunctivitis", "anorectal stricture"]
---

# Salbutamol
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **8** 件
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

## サルブタモール：喘息から乳頭結膜炎へ
{: .text-alpha }

## 一言要約

サルブタモールは短時間作用型のβ2刺激薬で、元々は喘息や気管支疾患の治療に使われていました。
TxGNN モデルは**乳頭結膜炎 (Papillary Conjunctivitis)** に有効である可能性を予測していますが、この予測を直接支持する**臨床試験は 0 件、文献も 0 編**で、現時点ではモデル予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 喘息、気管支疾患 |
| 予測新規適応症 | 乳頭結膜炎 (Papillary Conjunctivitis) |
| TxGNN 予測スコア | 1.0000 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 4 件／全 4 件） |
| 承認番号数 | 4 件（有効 4 件） |
| 推奨決定 | Hold |

既存適応症は、日本の承認情報に適応症の記載がなかったため、別の情報源に基づく適応症情報によるものです。なお、予測スコアはTxGNNモデル(深層学習)によるもので、関連する疾患間でモデルが学習した類似性を反映している可能性があり、生物学的な証拠ではありません。

## この予測が妥当である理由

米国 FDA が承認した Salbutamol の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「サルブタモール硫酸塩はβ2アドレナリン受容体作動薬である。サルブタモール硫酸塩の薬理作用は、気道平滑筋のβ2アドレナリン受容体の活性化に起因する。β2アドレナリン受容体の活性化は、アデニル酸シクラーゼの活性化及び細胞内のサイクリック3',5'-アデノシン一リン酸(サイクリックAMP)濃度の上昇をもたらす。」英語原文："Albuterol sulfate is a beta 2 -adrenergic agonist. The pharmacologic effects of albuterol sulfate are attributable to activation of beta 2 -adrenergic receptors on airway smooth muscle. Activation of beta 2 -adrenergic receptors leads to the activation of adenylcyclase and to an increase in the intracellular concentration of cyclic-3', 5’-adenosine monophosphate (cyclic AMP)."（[DailyMed: Albuterol Sulfate Inhalation (albuterol sulfate) prescribing information, Amneal Pharmaceuticals NY LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2e449282-ee58-4e36-b983-85c4e6f0864d)、版 2024-12-20、参照日 2026-11-19）。既知の情報によると、サルブタモールはβ2アドレナリン受容体作動薬で、気道平滑筋を弛緩させて喘息や気管支疾患の症状を和らげる薬剤です。

結膜にもβ2受容体が存在し、マスト細胞が関与する炎症反応を調節する可能性があります。乳頭結膜炎はアレルギー性の炎症が関わる疾患のため、機序の上では理論的に関連づけられます。

ただし、これはモデル予測に基づく仮説にすぎません。臨床試験や文献による裏付けはなく、既存適応症との類似性の評価も完了していません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

<!-- review:begin jp-lt-20261225-salbutamol-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Salbutamol を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT02924688](https://clinicaltrials.gov/study/NCT02924688) | A Phase III Parallel Group Study, Comparing the Efficacy, Safety and Tolerability of the Fixed Dose Combination (FDC) of Fluticasone Furoate+Umeclidin… | Phase 3 | Completed | 2436 | GSK Investigational Site | 2016-10-13 – 2019-02-22 |
| [NCT02414854](https://clinicaltrials.gov/study/NCT02414854) | Evaluation of Dupilumab in Patients With Persistent Asthma (Liberty Asthma Quest) | Phase 3 | Completed | 1902 | Investigational Site Number 392185 • Investigational Site Number 392128 • Investigational Site Number 392118 ほか 69 施設 | 2015-04-27 – 2017-11-23 |
| [NCT02729051](https://clinicaltrials.gov/study/NCT02729051) | Comparative Study of Fluticasone Furoate(FF)/Umeclidinium Bromide (UMEC)/ Vilanterol (VI) Closed Therapy Versus FF/VI Plus UMEC Open Therapy in Subjec… | Phase 3 | Completed | 1055 | GSK Investigational Site | 2016-06-29 – 2017-05-23 |
| [NCT03184987](https://clinicaltrials.gov/study/NCT03184987) | A Long-term Safety Study of Fixed Dose Combination Therapy Fluticasone Furoate/Umeclidinium Bromide/Vilanterol Trifenatate in Japanese Subjects With A… | Phase 3 | Completed | 111 | GSK Investigational Site | 2017-06-22 – 2019-06-25 |
| [NCT01096017](https://clinicaltrials.gov/study/NCT01096017) | To Investigate the Relative Efficacy of Terbutaline Turbuhaler® and Salbutamol Pressurized Metered Dose Inhaler (pMDI) a Single Blind Study | Phase 3 | Completed | 24 | Research Site | 2010-03 – 2010-04 |
| [NCT01854047](https://clinicaltrials.gov/study/NCT01854047) | An Evaluation of Dupilumab in Patients With Moderate to Severe Uncontrolled Asthma | Phase 2 | Completed | 776 | Investigational Site Number 392009 • Investigational Site Number 392037 • Investigational Site Number 392007 ほか 37 施設 | 2013-06 – 2015-04 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 6 件のうち 6 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-salbutamol-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620009062 | ベネトリン吸入液０．５％ | 有効 |
| 620008714 | ベネトリンシロップ０．０４％ | 有効 |

上表はデータ上の 4 件のうち 2 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-salbutamol-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Salbutamol のデータには医薬品コードが 4 件あり、うち有効が 4 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 液０．５％ | 1 |
| 規格・剤形 | シロップ０．０４％ | 1 |
| 規格・剤形 | 錠２ｍｇ「日医工」 | 1 |
| 単剤／配合剤 | 単剤 | 4 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 4 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-salbutamol-1 -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連疾患**（添付文書の記載ではなく、薬物と疾患の関連データによる）：
  - 心血管系：高血圧、QT延長症候群、心停止、心伝導障害、心筋虚血、冠動脈疾患
  - 代謝・内分泌：糖尿病、糖尿病性ケトアシドーシス、アシドーシス、カリウム欠乏症、甲状腺機能亢進症（バセドウ病、甲状腺中毒症）
  - その他：てんかん、閉塞隅角緑内障、高眼圧症、前立腺肥大症、膀胱頸部閉塞
- **薬物相互作用**：相互作用は 100 件が確認されています。
  - 中等度（Moderate）の例：
    - 血糖降下薬（アカルボース、カナグリフロジン、ダパグリフロジン、アログリプチン、クロルプロパミドなど）
    - エピネフリン
    - クラリスロマイシン
    - シサプリド
    - ファモチジン
    - ビサコジル
  - 軽微（Minor）の例：ヒドロコルチゾン、ベクロメタゾン、ベタメタゾン、ブデソニド、デキサメタゾンなどのコルチコステロイド

添付文書に基づく警告・禁忌は、今回の報告では確認できていません。使用前に添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 乳頭結膜炎については、TxGNN の予測スコアは非常に高いものの、臨床試験も文献も存在せず、エビデンスは L5（モデル予測のみ）です。

<!-- review:begin jp-lic-20261106-salbutamol-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「乳頭結膜炎については、TxGNN の予測スコアは非常に高いものの、臨床試験も文献も存在せず、エビデンスは L5（モデル予測のみ）です。／日本の承認も取り消し済みで、結膜への適用に向けた剤形（点眼など）も整っていません。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-salbutamol-1 -->

**進める場合に必要なもの：**
- 詳細な作用機序データ（MOA）の取得
- 添付文書の警告・禁忌の確認（現時点で未確認）
- 結膜炎に対するβ2刺激薬の前臨床研究と文献の体系的な調査
- 眼局所投与の剤形・投与経路の適合性評価
- 眼局所投与時の全身性の心血管系影響など、安全性の検討

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本の承認も取り消し済みで、結膜への適用に向けた剤形（点眼など）も整っていません」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Albuterol Sulfate Inhalation (albuterol sulfate) prescribing information, Amneal Pharmaceuticals NY LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2e449282-ee58-4e36-b983-85c4e6f0864d) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 4 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 6 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ベネトリン

**販売名（規格別）**：ベネトリンシロップ0.04%、ベネトリン吸入液0.5%
<!-- brand-names:end -->

