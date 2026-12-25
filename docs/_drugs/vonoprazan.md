---
layout: default
title: Vonoprazan
parent: モデル予測のみ
nav_order: 340
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-01
monitor_inn: "vonoprazan"
predicted_indications: ["peptic ulcer perforation", "hiatus hernia (disease)", "achlorhydria", "Dieulafoy lesion", "pylorospasm", "gastric dilatation", "cascade stomach", "hemorrhagic duodenitis"]
description: "Vonoprazan：予測新適応症はPeptic ulcer perforation（エビデンスレベル L5）。薬価基準の品目：4 件（現在収載 4 件）"
---

# Vonoprazan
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

## Vonoprazan: Peptic ulcer perforation
{: .text-alpha }

## 一言要約

ボノプラザンはカリウム競合型アシッドブロッカー（P-CAB）で、元々胃潰瘍、十二指腸潰瘍、逆流性食道炎などの治療に使用されていました。
この予測に関する臨床試験の登録はありませんが、**メタアナリシスや RCT を含む文献**が方向性を支持しています。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 胃潰瘍、十二指腸潰瘍、逆流性食道炎、低用量アスピリン又は非ステロイド性抗炎症薬投与時における胃潰瘍又は十二指腸潰瘍の再発抑制／ヘリコバクター・ピロリの除菌の補助 |
| 予測新規適応症 | Peptic ulcer perforation |
| TxGNN 予測スコア | 0.9997 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 4 件／全 4 件） |
| 承認番号数 | 4 件（有効 4 件） |
| 推奨決定 | Proceed with Guardrails |

<!-- review:begin jp-lic-20261201n-vonoprazan-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（タケキャブ錠10mg）の効能又は効果は「胃潰瘍、十二指腸潰瘍、逆流性食道炎、低用量アスピリン又は非ステロイド性抗炎症薬投与時における胃潰瘍又は十二指腸潰瘍の再発抑制／ヘリコバクター・ピロリの除菌の補助」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：タケキャブ錠10mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00065139、2026年7月 改訂（第7版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00065139)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-vonoprazan-1 -->

## この予測が妥当である理由

ボノプラザンは胃のプロトンポンプ（H+/K+-ATPase）を可逆的に阻害し、強力で持続的な胃酸抑制をもたらします。プロトンポンプ阻害薬（PPI）と異なり、酸による活性化を必要としません。米国 FDA が承認した Vonoprazan の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「ボノプラザンは、胃壁細胞の分泌面においてH+,K+-ATPase酵素系をカリウム競合的に阻害することにより、基礎胃酸分泌及び刺激による胃酸分泌を抑制する。この酵素は壁細胞内の酸(プロトン)ポンプとみなされていることから、ボノプラザンは酸産生の最終段階を遮断するという点で、胃プロトンポンプ阻害剤の一種として特徴づけられている。」英語原文："Vonoprazan suppresses basal and stimulated gastric acid secretion at the secretory surface of the gastric parietal cell through inhibition of the H +, K + -ATPase enzyme system in a potassium-competitive manner. Because this enzyme is regarded as the acid (proton) pump within the parietal cell, vonoprazan has been characterized as a type of gastric proton-pump inhibitor, in that it blocks the final step of acid production."（[DailyMed: Voquezna (vonoprazan fumarate) prescribing information, Phathom Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0cc52ac5-77ec-4d66-a770-762a1a960914)、版 2026-07-16、参照日 2026-11-19）。

そのため、胃酸抑制による治癒促進や H. pylori 除菌療法での併用という機序が共通して適用できます。

同じ機序から、上位の予測には吻合部（胃空腸）潰瘍、出血性十二指腸炎なども挙がっています。ただし、無酸症、ディーラフォイ病変、幽門痙攣、胃拡張、カスケード胃は、機序的関連が乏しいか、むしろ逆効果になり得ます。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [38345252](https://pubmed.ncbi.nlm.nih.gov/38345252/) | 2024 | メタアナリシス | Am J Gastroenterol | LA 分類 C/D の重症食道炎で P-CAB と PPI の有効性・安全性を比較 |
| [28988197](https://pubmed.ncbi.nlm.nih.gov/28988197/) | 2018 | RCT | Gut | NSAID 潰瘍の二次予防で、ボノプラザンのランソプラゾールに対する非劣性を検討し、長期使用の安全性も評価 |
| [28267236](https://pubmed.ncbi.nlm.nih.gov/28267236/) | 2017 | RCT | Dig Endosc | ESD 後の人工胃潰瘍に対するボノプラザンの治癒効果を検証 |
| [26369775](https://pubmed.ncbi.nlm.nih.gov/26369775/) | 2016 | Review | Clin Pharmacokinet | 薬物動態・薬力学の総説。胃十二指腸潰瘍に 20 mg 1日1回、NSAID/低用量アスピリン潰瘍の再発予防に 10 mg |
| [39156336](https://pubmed.ncbi.nlm.nih.gov/39156336/) | 2024 | Review | Cureus | 胃酸関連疾患（GERD、消化性潰瘍、H. pylori）におけるボノプラザンの有効性・安全性 |
| [32998241](https://pubmed.ncbi.nlm.nih.gov/32998241/) | 2020 | Review | Pharmaceuticals | H. pylori 除菌療法におけるボノプラザンの利点 |
| [37066678](https://pubmed.ncbi.nlm.nih.gov/37066678/) | 2023 | PK/PD 研究 | Aliment Pharmacol Ther | びらん性食道炎と H. pylori 感染に対する最適用量を PK/PD で検討 |
| [42084149](https://pubmed.ncbi.nlm.nih.gov/42084149/) | 2026 | Review | Pol Arch Intern Med | びらん性逆流性疾患とストレス潰瘍予防における P-CAB の総説 |

上位の予測に直接関連する補足として、消化性潰瘍に関する次の文献もあります。
- [39294424](https://pubmed.ncbi.nlm.nih.gov/39294424/)（2024、メタアナリシス）：胃・十二指腸潰瘍の治療と予防でボノプラザンと PPI を比較。ただし潰瘍に対する有効性は議論が残るとされています。
- [27891632](https://pubmed.ncbi.nlm.nih.gov/27891632/)（2017、RCT）：胃・十二指腸潰瘍でボノプラザンとランソプラゾールを比較した 2 件の第 3 相非劣性試験。

<!-- review:begin jp-lt-20261225-vonoprazan-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Vonoprazan を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT02679508](https://clinicaltrials.gov/study/NCT02679508) | Vonoprazan Study in Patients With Erosive Esophagitis to Evaluate Long-term Safety | Phase 4 | Completed | 208 | Tokatsu Tsujinaka Hospital • Hohnodai Hospital National Center For Global Health and Medicine • Red Cross Matsuyama Hospital ほか 33 施設 | 2016-03-20 – 2022-03-05 |
| [NCT03116841](https://clinicaltrials.gov/study/NCT03116841) | Vonoprazan Study of Investigating the Effect on Sleep Disturbance Associated With Reflux Esophagitis- Exploratory Evaluation | Phase 4 | Completed | 3 | Tokatsu Tsujinaka Hospital • Amada Clinic • Aoyama Clinic ほか 3 施設 | 2017-08-02 – 2017-12-20 |
| [NCT02827942](https://clinicaltrials.gov/study/NCT02827942) | Comparison of Vonoprazan-based Dual and Triple Therapies for H. Pylori Eradication | Phase 3 | Completed | 112 | Hamamatsu University School of Medicine | 2016-07-01 – 2019-03-31 |
| [NCT02037477](https://clinicaltrials.gov/study/NCT02037477) | Phase 3 Study to Evaluate the Acid-Inhibitory Effect of Multiple Oral Doses of Vonoprazan (TAK-438) | Phase 3 | Completed | 20 | Fukuoka | 2014-01 – 2014-03 |
| [NCT04720781](https://clinicaltrials.gov/study/NCT04720781) | The Need of Revisiting to an Outpatient Clinic After the Prescription of Vonoprazan or Esomeprazole | N/A | Completed | 300 | Showa Inan General hospital | 2021-01-21 – 2024-12-31 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 5 件のうち 5 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-vonoprazan-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622944301 | タケキャブＯＤ錠１０ｍｇ | 有効 |
| 622404501 | タケキャブ錠２０ｍｇ | 有効 |
| 622404401 | タケキャブ錠１０ｍｇ | 有効 |
| 622944401 | タケキャブＯＤ錠２０ｍｇ | 有効 |

<!-- licenses:end -->

<!-- review:begin jp-lic-20261201s-vonoprazan-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「有効な承認は確認できていません。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-vonoprazan-1 -->

<!-- review:begin jp-lf-20261225-vonoprazan-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Vonoprazan のデータには医薬品コードが 4 件あり、うち有効が 4 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠１０ｍｇ | 2 |
| 規格・剤形 | 錠２０ｍｇ | 2 |
| 単剤／配合剤 | 単剤 | 4 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 4 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-vonoprazan-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：現在の相互作用データは薬理学的標的（ATP4A、胃プロトンポンプ）に関する情報のみで、具体的な併用禁忌薬は確認されていません。
- **長期使用の留意点**：長期使用後に胃粘膜の変化、反跳性の胃酸過剰分泌、十二指腸粘膜病変が報告された症例があります。また、ボノプラザンに関連する胃粘膜発赤や白色球状外観病変の症例報告もあります。

その他の警告・禁忌については添付文書を参照してください。

## 結論と次のステップ

**決定：Proceed with Guardrails**

**理由：**
- 活動性消化性潰瘍は既存適応症（胃・十二指腸潰瘍）と機序的にほぼ重なり、メタアナリシスや RCT を含む文献が支持しています。一方、このレポートの範囲では臨床試験登録がなく、安全性の一次情報も不足しているため、条件付きの推進が妥当です。

<!-- review:begin jp-lic-20261106-vonoprazan-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「一方、このレポートの範囲では臨床試験登録がなく、日本の承認は取り消し済みで、安全性の一次情報も不足しているため、条件付きの推進が妥当です。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-vonoprazan-1 -->

**進める場合に必要なもの：**
- 添付文書（PMDA）の警告・禁忌情報の取得と安全性スクリーニング
- 詳細な作用機序データ（DrugBank など）の補完
- 活動性消化性潰瘍を対象とした臨床試験デザインの検討
- 長期使用時の反跳性酸分泌や胃粘膜変化に対するモニタリング計画

<!-- review:begin jp-lic-20261106-vonoprazan-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「日本での承認取り消しの経緯と現在の販売状況の確認／活動性消化性潰瘍を対象とした臨床試験デザインの検討」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-vonoprazan-2 -->

なお、順位の低い予測（無酸症、ディーラフォイ病変、幽門痙攣、胃拡張、カスケード胃）は保留（Hold）とします。吻合部潰瘍、消化性潰瘍穿孔、食道裂孔ヘルニア、出血性十二指腸炎は、機序的な妥当性はあるものの直接的エビデンスが限られ、研究課題（Research Question）の段階です。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本の承認は取り消し済みで」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「日本での承認取り消しの経緯と現在の販売状況の確認」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Voquezna (vonoprazan fumarate) prescribing information, Phathom Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0cc52ac5-77ec-4d66-a770-762a1a960914) |
| 2026-12-01 | 「有効な承認は確認できていません。」→（削除） | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→胃潰瘍、十二指腸潰瘍、逆流性食道炎、低用量アスピリン又は非ステロイド性抗炎症薬投与時におけ… | 訂正 | [添付文書（効能又は効果）：タケキャブ錠10mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00065139、2026年7月 改訂（第7版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00065139)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 4 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 5 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：タケキャブ

**販売名（規格別）**：タケキャブOD錠10mg、タケキャブOD錠20mg、タケキャブ錠10mg、タケキャブ錠20mg
<!-- brand-names:end -->

