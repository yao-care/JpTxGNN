---
layout: default
title: Zolpidem
parent: モデル予測のみ
nav_order: 346
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-01
monitor_inn: "Zolpidem"
predicted_indications: ["benign paroxysmal torticollis of infancy", "agoraphobia"]
description: "Zolpidem：予測新適応症はBenign paroxysmal torticollis of infancy（エビデンスレベル L5）。薬価基準の品目：20 件以上"
---

# Zolpidem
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

## Zolpidem: Benign paroxysmal torticollis of infancy
{: .text-alpha }

## 一言要約

ゾルピデムは催眠鎮静薬として、元々不眠症の治療に使用されてきました。
ただし、この予測は既存適応症とほぼ同じ領域にあります。この方向性を支持する文献は **20 編**ありますが、このカテゴリに登録された臨床試験はありません。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 不眠症（統合失調症及び躁うつ病に伴う不眠症は除く） |
| 予測新規適応症 | Benign paroxysmal torticollis of infancy |
| TxGNN 予測スコア | 0.9926 |
| エビデンスレベル | L5（データ上の判定。ただし直接の臨床試験は未登録で、文献ベース） |
| 日本市販状況 | 販売中（有効な承認 19 件以上） |
| 承認番号数 | 20 件以上 |
| 推奨決定 | Proceed with Guardrails |

<!-- review:begin jp-lic-20261201n-zolpidem-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（ゾルピデム酒石酸塩内用液5mg「タカタ」）の効能又は効果は「不眠症（統合失調症及び躁うつ病に伴う不眠症は除く）」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ゾルピデム酒石酸塩内用液5mg「タカタ」 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00060488、2023年12月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00060488)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-zolpidem-1 -->

## この予測が妥当である理由

米国 FDA が承認した Zolpidem の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「ゾルピデムはGABAA受容体陽性モジュレーターであり、α1サブユニットを含むGABAA受容体のベンゾジアゼピン結合部位に結合し、塩化物イオンチャネルの開口頻度を増加させ、その結果神経細胞の興奮を抑制することにより、不眠症の短期治療における治療効果を発揮すると推定される。」英語原文："Zolpidem is a GABA A receptor positive modulator presumed to exert its therapeutic effects in the short-term treatment of insomnia through binding to the benzodiazepine site of α1 subunit containing GABA A receptors, increasing the frequency of chloride channel opening resulting in the inhibition of neuronal excitation."（[DailyMed: Ambien (zolpidem tartrate) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=747949c5-2c91-4909-8a07-71b6826f8e97)、版 2025-02-07、参照日 2026-11-19）。既知の情報によると、ゾルピデムはベンゾジアゼピン結合部位に作用する非ベンゾジアゼピン系の催眠薬です。α1 サブユニットを含む GABA-A 受容体を正に調節し、抑制性神経伝達を高めることで、入眠と睡眠維持を促します。

そのため、これは新規適応症の発見というより、既存適応症の再確認に近いものです。再利用としての新規性は限定的です。

文献では、不眠症に対する薬物療法の network meta-analysis（Lancet 2022）、米国睡眠医学会の治療ガイドライン（2017）、Z 薬に関する各種レビューがゾルピデムの位置づけを支持しています。一方、高齢者では転倒、認知機能低下、依存などのリスクが繰り返し指摘されています。

### 参考：その他の予測候補

TxGNN は他にも候補を予測していますが、いずれも直接の支持は弱いです。

- うつ病に伴う不眠に対する併用療法（Z 薬の補助療法の meta-analysis、ゾルピデム徐放錠＋エスシタロプラムの RCT）の根拠はあります。ただし、ゾルピデム自体に抗うつ作用があるわけではありません。
- 推奨は Hold です。
- **その他の候補（乳児良性発作性斜頸、広場恐怖症、急性脳症、ウェルニッケ・コルサコフ症候群、小児欠神てんかん）**：臨床試験も文献もありません。

## 臨床試験エビデンス

現在、予測された適応症（睡眠障害）に関する臨床試験の登録はありません。

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [35843245](https://pubmed.ncbi.nlm.nih.gov/35843245/) | 2022 | Meta-analysis | Lancet | 成人不眠症に対する薬物療法の急性期・長期の比較有効性を network meta-analysis で評価 |
| [27998379](https://pubmed.ncbi.nlm.nih.gov/27998379/) | 2017 | Meta-analysis | J Clin Sleep Med | 米国睡眠医学会による慢性不眠症の薬物療法ガイドライン。個別薬剤ごとに推奨を提示 |
| [34121443](https://pubmed.ncbi.nlm.nih.gov/34121443/) | 2021 | Meta-analysis | J Manag Care Spec Pharm | レンボレキサントと他の不眠症治療の有効性・安全性を比較 |
| [31880796](https://pubmed.ncbi.nlm.nih.gov/31880796/) | 2019 | RCT | JAMA Netw Open | 高齢不眠症患者でレンボレキサントをプラセボ、ゾルピデム徐放錠と比較した Phase 3 試験 |
| [31859791](https://pubmed.ncbi.nlm.nih.gov/31859791/) | 2020 | 無作為化試験 | Rev Bras Psiquiatr | ゾルピデム舌下 5 mg と経口 10 mg を 3 か月間比較。夜間覚醒時の頓用も評価 |
| [29487083](https://pubmed.ncbi.nlm.nih.gov/29487083/) | 2018 | Review | Pharmacol Rev | Z 薬を含む GABA 系薬は有効だが、認知障害、耐性、依存などの副作用がある |
| [37549414](https://pubmed.ncbi.nlm.nih.gov/37549414/) | 2023 | Review | J Fam Pract | プライマリケアにおける不眠症管理の総説 |
| [30058034](https://pubmed.ncbi.nlm.nih.gov/30058034/) | 2018 | Review | Drugs Aging | 高齢者不眠症に対する薬物療法の推奨 |
| [41187937](https://pubmed.ncbi.nlm.nih.gov/41187937/) | 2025 | ガイドライン | Arq Neuropsiquiatr | Z 薬の乱用・依存の診断と管理。使用は原則 4 週間以内とされる |
| [39923608](https://pubmed.ncbi.nlm.nih.gov/39923608/) | 2025 | ガイドライン | Sleep Med | 慢性不眠症における睡眠薬の切り替え・減薬のコンセンサス |

<!-- review:begin jp-lt-20261225-zolpidem-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Zolpidem を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT00432198](https://clinicaltrials.gov/study/NCT00432198) | Zolpidem Postmarketing Study in Adolescent Patients With Insomnia | Phase 4 | Completed | 122 | Chubu Region • Chugoku Region • Hokkaido Region ほか 4 施設 | 2007-02 – 2010-01 |
| [NCT00653562](https://clinicaltrials.gov/study/NCT00653562) | Zolpidem (Myslee) Post Marketing Study in Adolescent Patients With Insomnia - Evaluation With Polysomnography | Phase 4 | Completed | 11 | Kansai • Kantou • Kyusyu ほか 1 施設 | 2006-11 – 2010-03 |
| [NCT00283946](https://clinicaltrials.gov/study/NCT00283946) | A Double-blind, Group-comparison Study Using Zolpidem (Myslee) as a Comparative Drug in Patients With Insomnia | Phase 3 | Completed | 876 | Chubu Region • Chugoku Region • Hokkaido Region ほか 5 施設 | 2006-02 – 2007-11 |
| [NCT00374777](https://clinicaltrials.gov/study/NCT00374777) | A Double-blind, Group-comparison P-III Study With Zolpidem MR Using Placebo and Nitrazepam in Insomnia Patients | Phase 3 | Completed | 450 | Chubu Region • Hokkaido Region • Kansai Region ほか 3 施設 | 2006-08 – 2008-06 |
| [NCT00770510](https://clinicaltrials.gov/study/NCT00770510) | A Phase II/III Study of SEP-190 (Eszopiclone) in Patients With Primary Insomnia (Study 190-126) | Phase 2/3 | Completed | 192 | Toyohashi • Akita • Fukuoka ほか 17 施設 | 2008-09 – 2010-05 |
| [NCT00999219](https://clinicaltrials.gov/study/NCT00999219) | A Study of FK199B to Compare Efficacy With Zolpidem by Polysomnography in Patients With Insomnia | Phase 3 | Completed | 55 | Chūbu • Hokkaido • Kansai ほか 4 施設 | 2006-03 – 2007-07 |
| [NCT03375203](https://clinicaltrials.gov/study/NCT03375203) | A Study to Evaluate the Efficacy, Safety, and Tolerability of JNJ-42847922 in Participants With Insomnia Disorder | Phase 2 | Completed | 365 | SOUSEIKAI PS Clinic • You Ariyoshi Sleep Clinic • Takedakai Kochi Kagamigawa Hospital ほか 9 施設 | 2017-11-23 – 2019-04-03 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 7 件のうち 7 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-zolpidem-1 -->

## 日本市販情報

以下はその一部です。

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622144101 | ゾルピデム酒石酸塩錠５ｍｇ「アメル」 | 有効 |
| 622144201 | ゾルピデム酒石酸塩錠１０ｍｇ「アメル」 | 有効 |
| 622162501 | ゾルピデム酒石酸塩錠５ｍｇ「ケミファ」 | 有効 |
| 622174101 | ゾルピデム酒石酸塩錠１０ｍｇ「日医工」 | 有効 |
| 622473400 | ゾルピデム酒石酸塩５ｍｇ錠 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-zolpidem-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Zolpidem のデータには医薬品コードが 20 件あり、うち有効が 19 件、薬価基準から削除済みが 1 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠 | 2 |
| 規格・剤形 | 錠５ｍｇ「アメル」 | 1 |
| 規格・剤形 | 錠５ｍｇ「ケミファ」 | 1 |
| 規格・剤形 | 錠５ｍｇ「トーワ」 | 1 |
| 規格・剤形 | 錠１０ｍｇ「アメル」 | 1 |
| 規格・剤形 | 錠１０ｍｇ「ＹＤ」 | 1 |
| 規格・剤形 | 錠１０ｍｇ「ＮＰ」 | 1 |
| 規格・剤形 | 錠１０ｍｇ「杏林」 | 1 |
| 規格・剤形 | ほか 9 種類 | 9 |
| 単剤／配合剤 | 単剤 | 19 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 19 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-zolpidem-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：100 件が検出されています。主なものは次のとおりです。
  - **重大（Major）**：モルヒネ、モルヒネ（リポソーム製剤）。中枢抑制の増強が懸念されます。
  - **中等度（Moderate）**：ブプロピオン、アプレピタント、デキサメタゾン、シメチジン、クラリスロマイシン、ドロナビノール、ナビロン、メトクロプラミド、ミコナゾール、クロトリマゾール、オピウムなど。
- **文献上の安全性シグナル**：依存、離脱せん妄、躁転の症例報告、高齢者の転倒・骨折リスクが報告されています。

添付文書の警告・禁忌の詳細は今回の収集データに含まれていないため、添付文書で確認してください。

## 結論と次のステップ

**決定：Proceed with Guardrails**

**理由：**
予測された適応症は既存の不眠症とほぼ同一で、ガイドラインや meta-analysis を含む文献の裏付けは十分です。ただし、直接の臨床試験登録はありません。依存や高齢者でのリスクもあるため、条件付きで進めるのが妥当です。

<!-- review:begin jp-lic-20261201s-zolpidem-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「ただし、直接の臨床試験登録はなく、日本では有効な承認がありません。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-zolpidem-1 -->

**進める場合に必要なもの：**
- 添付文書の警告・禁忌の確認（今回のデータでは未取得）
- 作用機序データの補充（DrugBank など）
- 現在の日本での販売状況と承認の再確認
- 高齢者、肝疾患、睡眠時無呼吸、依存歴のある患者向けの安全性モニタリング計画

<!-- review:begin jp-lic-20261106-zolpidem-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「現在の日本での販売状況と承認の再確認（取消の理由を含む）」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-zolpidem-1 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「取消の理由を含む」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Ambien (zolpidem tartrate) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=747949c5-2c91-4909-8a07-71b6826f8e97) |
| 2026-12-01 | 「ただし、直接の臨床試験登録はなく、日本では有効な承認がありません。」→ただし、直接の臨床試験登録はありません。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→不眠症（統合失調症及び躁うつ病に伴う不眠症は除く）… | 訂正 | [添付文書（効能又は効果）：ゾルピデム酒石酸塩内用液5mg「タカタ」 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00060488、2023年12月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00060488)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 19 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 7 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：マイスリー

**販売名（規格別）**：ゾルピデム酒石酸塩10mg錠、ゾルピデム酒石酸塩5mg口腔内崩壊錠、ゾルピデム酒石酸塩5mg錠、ゾルピデム酒石酸塩ODフィルム10mg、ゾルピデム酒石酸塩ODフィルム5mg、ゾルピデム酒石酸塩OD錠10mg、ゾルピデム酒石酸塩OD錠5mg、ゾルピデム酒石酸塩内用液10mg 2mL、ゾルピデム酒石酸塩内用液5mg 1mL、ゾルピデム酒石酸塩錠10mg、ゾルピデム酒石酸塩錠5mg、マイスリー錠10mg、マイスリー錠5mg
<!-- brand-names:end -->

