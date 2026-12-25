---
layout: default
title: Ponatinib
parent: モデル予測のみ
nav_order: 249
evidence_level: L5
indication_count: 2
monitor_inn: "Ponatinib"
predicted_indications: ["fibromatosis, gingival", "liposarcoma"]
last_modified_at: 2026-11-24
description: "Ponatinib：予測新適応症は歯肉線維腫症 (Fibromatosis, Gingival)（エビデンスレベル L5）。既存適応症：慢性骨髄性白血病（BCR-ABL1 陽性）"
---

# Ponatinib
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

## ポナチニブ：慢性骨髄性白血病から歯肉線維腫症へ
{: .text-alpha }

## 一言要約

ポナチニブは多標的チロシンキナーゼ阻害薬で、元々 BCR-ABL1 陽性の慢性骨髄性白血病の治療に使用されていました。
TxGNN モデルは**歯肉線維腫症 (Fibromatosis, Gingival)** に有効である可能性を予測していますが、この予測を裏付ける臨床試験・文献は現時点でありません。
なお、2 番目の予測候補である**脂肪肉腫 (Liposarcoma)** については、前臨床（in vitro）の文献が 1 編あります。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 慢性骨髄性白血病（BCR-ABL1 陽性） |
| 予測新規適応症 | 歯肉線維腫症 (Fibromatosis, Gingival) |
| TxGNN 予測スコア | 0.9904 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 1 件／全 1 件） |
| 承認番号数 | 1 件（有効 1 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Ponatinib の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「ポナチニブはキナーゼ阻害薬である。ポナチニブは in vitro において ABL 及び T315I 変異型 ABL のチロシンキナーゼ活性を阻害し、その IC 50 値はそれぞれ 0.4 nM 及び 2.0 nM であった。ポナチニブは、VEGFR、PDGFR、FGFR、EPH 受容体及び SRC キナーゼファミリーのメンバー、並びに KIT、RET、TIE2 及び FLT3 を含む他のキナーゼの in vitro 活性も、0.1 nM から 20 nM の IC 50 値で阻害した。」英語原文："Ponatinib is a kinase inhibitor. Ponatinib inhibited the in vitro tyrosine kinase activity of ABL and T315I mutant ABL with IC 50 concentrations of 0.4 nM and 2.0 nM, respectively. Ponatinib inhibited the in vitro activity of additional kinases with IC 50 concentrations between 0.1 nM and 20 nM, including members of the VEGFR, PDGFR, FGFR, EPH receptors and SRC families of kinases, and KIT, RET, TIE2, and FLT3."（[DailyMed: Iclusig (ponatinib hydrochloride) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=16d804b6-4957-43ee-b18c-3b36ec37c5ac)、版 2026-08-14、参照日 2026-11-19）。ポナチニブは BCR-ABL、FGFR、PDGFR、VEGFR、SRC を標的とする多標的チロシンキナーゼ阻害薬として知られており、慢性骨髄性白血病での有効性が示されています。

これらのキナーゼは線維芽細胞の増殖や細胞外マトリックスの沈着にも関与するため、理論上は歯肉線維腫症の病態に影響し得ます。ただし、この関連付けは TxGNN の予測に基づくもので、臨床・文献による裏付けはありません。

### 参考：第 2 候補（脂肪肉腫）

脂肪肉腫 (Liposarcoma) の TxGNN 予測スコアは 0.9900 です。ポナチニブが阻害する FGFR、PDGFR、SRC ファミリーキナーゼは、前臨床のキナーゼプロファイリング研究で脂肪肉腫の治療標的候補とされており、間接的な前臨床の裏付けがあります（エビデンスレベル L4、推奨は Hold）。

## 文献エビデンス（参考：脂肪肉腫）

歯肉線維腫症については、現在、関連する臨床試験の登録および文献はありません。第 2 候補の脂肪肉腫については次の文献が 1 編あります。

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [29132397](https://pubmed.ncbi.nlm.nih.gov/29132397/) | 2017 | In vitro | Journal of Hematology & Oncology | RNAi と薬剤スクリーニングによるキナーゼプロファイリングで、脂肪肉腫の治療標的となり得るキナーゼを同定 |

<!-- review:begin jp-lt-20261225-ponatinib-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Ponatinib を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT03589326](https://clinicaltrials.gov/study/NCT03589326) | A Study of Ponatinib Versus Imatinib in Adults With Acute Lymphoblastic Leukemia | Phase 3 | Active Not Recruiting | 245 | Chiba Aoba Municipal Hospital • National Cancer Center Hospital East • Fukushima Medical University Hospital ほか 3 施設 | 2018-10-04 – 2030-06-30 |
| [NCT01667133](https://clinicaltrials.gov/study/NCT01667133) | A Study of Ponatinib in Japanese Participants With Chronic Myeloid Leukemia (CML) and Ph+ Acute Lymphoblastic Leukemia (ALL) | Phase 1/2 | Completed | 35 | Aichi Cancer Center Hospital • Akita University Hospital • Hiroshima Red Cross Hospital & Atomic-bomb Survivors Hospital ほか 8 施設 | 2012-08-31 – 2018-08-02 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 2 件のうち 2 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-ponatinib-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622483401 | アイクルシグ錠１５ｍｇ | 有効 |

<!-- licenses:end -->

## 細胞毒性

ポナチニブは抗腫瘍薬（分子標的薬：チロシンキナーゼ阻害薬）です。詳細な細胞毒性関連データはないため、添付文書の警告および注意事項を参照してください。

<!-- review:begin jp-lf-20261225-ponatinib-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Ponatinib のデータには医薬品コードが 1 件あり、うち有効が 1 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠１５ｍｇ | 1 |
| 単剤／配合剤 | 単剤 | 1 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 1 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-ponatinib-1 -->

## 安全性に関する考慮事項

**薬物相互作用**（100 件の相互作用情報のうち、主なもの）：
- **Major**：アセチルサリチル酸、クラリスロマイシン
- **Moderate**：ロペラミド、アプレピタント、デキサメタゾン、ナルデメジン、ナルトレキソン、メトロニダゾール、ミコナゾール
- **Minor**：H2 ブロッカー（ファモチジン、ラニチジン、シメチジン、ニザチジン）、プロトンポンプ阻害薬（オメプラゾール、ランソプラゾール、ラベプラゾール、パントプラゾール、デクスランソプラゾール）、酸化マグネシウム、ナロキセゴル

警告および禁忌については、添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
安全性の根拠となる添付文書情報も未確認のため、現段階で先に進めることはできません。

<!-- review:begin jp-lic-20261106-ponatinib-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「歯肉線維腫症への適用は TxGNN の予測のみで、臨床試験も文献もなく（L5）、日本での承認も整理済みです。安全性の根拠となる添付文書情報も未確認のため、現段階で先に進めることはできません。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-ponatinib-1 -->

**進める場合に必要なもの：**
- 添付文書（PMDA）の警告・禁忌情報の取得と安全性スクリーニング
- 詳細な作用機序データ（MOA）の取得（DrugBank）
- 歯肉線維腫症におけるキナーゼ経路の関与を示す前臨床研究
- 第 2 候補（脂肪肉腫）についても、前臨床エビデンスの追加と臨床的関連性の評価
- 日本での供給・承認状況の再確認

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「歯肉線維腫症への適用は TxGNN の予測のみで、臨床試験も文献もなく（L5）、日本での承認も整理済みです」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Iclusig (ponatinib hydrochloride) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=16d804b6-4957-43ee-b18c-3b36ec37c5ac) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 1 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 2 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：アイクルシグ

**販売名（規格別）**：アイクルシグ錠15mg
<!-- brand-names:end -->

