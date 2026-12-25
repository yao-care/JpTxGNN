---
layout: default
title: Omeprazole
parent: モデル予測のみ
nav_order: 227
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-08
monitor_inn: "Omeprazole"
predicted_indications: ["duodenal obstruction"]
description: "Omeprazole：予測新適応症はDuodenal obstruction（エビデンスレベル L5）。薬価基準の品目：22 件以上"
---

# Omeprazole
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

## Omeprazole: Duodenal obstruction
{: .text-alpha }

## 一言要約

オメプラゾールはプロトンポンプ阻害薬で、元々胃潰瘍、十二指腸潰瘍、逆流性食道炎などの治療に使用されていました。
エビデンスは限定的で、現時点では研究課題の段階にあります。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 内服：胃潰瘍、十二指腸潰瘍、吻合部潰瘍、逆流性食道炎、非びらん性胃食道逆流症（10mg）、Zollinger-Ellison症候群、ヘリコバクター・ピロリの除菌の補助／注射：経口投与不可能な出血を伴う胃潰瘍、十二指腸潰瘍、急性ストレス潰瘍及び急性胃粘膜病変、Zollinger-Ellison症候群 |
| 予測新規適応症 | Duodenal obstruction |
| TxGNN 予測スコア | 0.9964 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 20 件以上） |
| 承認番号数 | 22 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-omeprazole-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（オメプラール錠20、オメプラゾール注用20mg「NP」）の効能又は効果は「内服：胃潰瘍、十二指腸潰瘍、吻合部潰瘍、逆流性食道炎、非びらん性胃食道逆流症（10mg）、Zollinger-Ellison症候群、ヘリコバクター・ピロリの除菌の補助／注射：経口投与不可能な出血を伴う胃潰瘍、十二指腸潰瘍、急性ストレス潰瘍及び急性胃粘膜病変、Zollinger-Ellison症候群」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：オメプラール錠20 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00047377、2026年7月 改訂（第6版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00047377)；[添付文書（効能又は効果）：オメプラゾール注用20mg「NP」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00058981、2026年7月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00058981)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-omeprazole-1 -->

## この予測が妥当である理由

米国 FDA が承認した Omeprazole の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「オメプラゾールは、胃壁細胞の分泌面における H + /K + ATPase 酵素系を特異的に阻害することにより胃酸分泌を抑制する抗分泌化合物の一群である置換ベンズイミダゾール類に属する。この酵素系は胃粘膜内の酸（プロトン）ポンプとみなされていることから、オメプラゾールは酸生成の最終段階を遮断するという点で、胃酸ポンプ阻害薬として特徴づけられている。」英語原文："Omeprazole belongs to a class of antisecretory compounds, the substituted benzimidazoles, that suppress gastric acid secretion by specific inhibition of the H + /K + ATPase enzyme system at the secretory surface of the gastric parietal cell. Because this enzyme system is regarded as the acid (proton) pump within the gastric mucosa, omeprazole has been characterized as a gastric acid-pump inhibitor, in that it blocks the final step of acid production."（[DailyMed: Prilosec (omeprazole magnesium) prescribing information, Covis Pharma US, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b6761f84-53ac-4745-a8c8-1e5427d7e179)、版 2024-03-19、参照日 2026-11-19）。既知の情報によると、オメプラゾールは胃壁細胞の H+/K+ ATPase（プロトンポンプ）を阻害して胃酸分泌を抑えるプロトンポンプ阻害薬で、消化性潰瘍や逆流性食道炎での有効性が確立されています。

十二指腸胃逆流は、十二指腸内容物（胆汁など）が胃へ逆流する病態です。胃酸を抑えることで、逆流した内容物による粘膜障害を軽減できる可能性があります。ただし、逆流そのものを減らす効果については結果が一定していません。

Barrett 食道患者を対象とした研究では、オメプラゾールが十二指腸胃逆流に与える影響について結果が混在しています。さらに、ラットの実験では、慢性的な逆流下で酸抑制が発がんを促進する可能性が示唆されています。機序的な関連は成り立つものの、有益性と懸念の両面があります。

## 臨床試験エビデンス

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT02685150](https://clinicaltrials.gov/study/NCT02685150) | Phase NA | 完了 | 157 | 内視鏡トライモーダルイメージングで機能性ディスペプシアと逆流性疾患を鑑別する研究。画像診断が目的で、オメプラゾールの効果は検証していない |

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [10994616](https://pubmed.ncbi.nlm.nih.gov/10994616/) | 2000 | Cohort | Scand J Gastroenterol | Barrett 食道における幽門前庭部の十二指腸胃逆流に対するオメプラゾールの影響を検討 |
| [9824338](https://pubmed.ncbi.nlm.nih.gov/9824338/) | 1998 | Cohort | Gut | Barrett 食道で、オメプラゾール 20 mg 1 日 2 回が十二指腸胃逆流と胆汁逆流に与える影響を検討 |
| [16641575](https://pubmed.ncbi.nlm.nih.gov/16641575/) | 2006 | Cohort | J Pediatr Gastroenterol Nutr | 小児の食道胆汁逆流に対するオメプラゾールの前向き研究 |
| [8076761](https://pubmed.ncbi.nlm.nih.gov/8076761/) | 1994 | Cohort | Gastroenterology | 十二指腸胃食道逆流と pH の関係、Barrett 食道における重要性 |
| [18679668](https://pubmed.ncbi.nlm.nih.gov/18679668/) | 2008 | Review | Eur J Clin Pharmacol | PPI の臨床使用と薬物動態のレビュー |
| [12836018](https://pubmed.ncbi.nlm.nih.gov/12836018/) | 2003 | Case series | Eur J Pediatr | 小児・思春期の原発性十二指腸胃逆流 6 例（制酸薬が無効） |
| [33027361](https://pubmed.ncbi.nlm.nih.gov/33027361/) | 2020 | Animal | Acta Cir Bras | 十二指腸胃逆流モデルのラットで、オメプラゾールの胃腺癌に対する保護効果を検討 |
| [10389684](https://pubmed.ncbi.nlm.nih.gov/10389684/) | 1999 | Animal | Dig Dis Sci | ラットで、胃酸遮断が十二指腸胃逆流による胃発がんを促進 |
| [8943968](https://pubmed.ncbi.nlm.nih.gov/8943968/) | 1996 | Animal | Dig Dis Sci | 十二指腸胃逆流による前腸粘膜の増殖刺激が、胃酸遮断で増強される |

<!-- review:begin jp-lt-20261225-omeprazole-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Omeprazole を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT00247130](https://clinicaltrials.gov/study/NCT00247130) | Comparison of Intravenous Omeprazole to Ranitidine on Recurrent Bleeding After Endoscopic Treatment of Bleeding Ulcer | Phase 4 | Withdrawn | 0 | Department of Internal Medicine, Keio University School of Medicine | 2005-10 – 2007-07 |
| [NCT00633932](https://clinicaltrials.gov/study/NCT00633932) | Reflux Esophagitis Phase III Study (Initial Treatment) | Phase 3 | Completed | 602 | Research Site | 2007-12 – 2008-12 |
| [NCT00634114](https://clinicaltrials.gov/study/NCT00634114) | Reflux Esophagitis Phase III Study (Maintenance Treatment) | Phase 3 | Completed | 540 | Research Site | 2008-01 – 2009-05 |
| [NCT00259077](https://clinicaltrials.gov/study/NCT00259077) | Four-week Omeprazole Treatment of Non-erosive Reflux Disease in a Japanese Population | Phase 3 | Completed | 270 | Asa • Beppu • Chiyoda City ほか 23 施設 | 2003-10 – 2004-07 |
| [NCT00259051](https://clinicaltrials.gov/study/NCT00259051) | A Study to Investigate the Pharmacodynamic Effect After Four-week Omeprazole Treatment of Non-erosive Reflux Disease in a Japanese Population | Phase 3 | Completed | 40 | Research Site | 2004-01 – 2004-08 |
| [NCT03315676](https://clinicaltrials.gov/study/NCT03315676) | Efficacy of Proton Pump Inhibitors in Gastrointestinal Erosions and/or Ulcers | Phase 2 | Unknown | 124 | Yukio Nakamura | 2017-11-01 – 2025-09-04 |
| [NCT01159145](https://clinicaltrials.gov/study/NCT01159145) | Study to Assess the Pharmacodynamics/Pharmacokinetics After Repeated Dosing of D961H 10 mg and Omeprazole 10 mg in Japanese Healthy Male Subjects | Phase 1 | Completed | 42 | Research Site | 2010-07 – 2010-09 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 7 件のうち 7 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-omeprazole-1 -->

## 日本市販情報

主な承認は以下のとおりです。

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 610443070 | オメプラール錠１０ １０ｍｇ | 有効 |
| 610443071 | オメプラール錠２０ ２０ｍｇ | 有効 |
| 621622303 | オメプラゾール腸溶錠１０ｍｇ「武田テバ」 | 有効 |
| 622019802 | オメプラゾール注用２０ｍｇ「ＴＹＫ」 | 有効 |
| 621630301 | オメプラゾール錠２０ｍｇ「トーワ」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-omeprazole-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Omeprazole のデータには医薬品コードが 22 件あり、うち有効が 20 件、薬価基準から削除済みが 2 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠 | 2 |
| 規格・剤形 | 錠２０「ＳＷ」 ２０ｍｇ | 1 |
| 規格・剤形 | 錠２０ｍｇ「ケミファ」 | 1 |
| 規格・剤形 | 錠２０ ２０ｍｇ | 1 |
| 規格・剤形 | 錠１０ １０ｍｇ | 1 |
| 規格・剤形 | 錠１０ｍｇ「アメル」 | 1 |
| 規格・剤形 | 錠１０ｍｇ「トーワ」 | 1 |
| 規格・剤形 | 錠１０ｍｇ「武田テバ」 | 1 |
| 規格・剤形 | ほか 11 種類 | 11 |
| 単剤／配合剤 | 単剤 | 20 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 20 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-omeprazole-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：100 件の相互作用が確認されています。主なものは以下のとおりです。
  - 重大 (Major)：アカラブルチニブ、アタザナビル
  - 中等度 (Moderate)：アムホテリシン B、アミカシン、アルプラゾラム、アトルバスタチン、ヒドロクロロチアジド、フェノフィブラートなど
  - 軽微 (Minor)：リドカイン、ニフェジピン、アセチルサリチル酸など
- **知識グラフ上の禁忌関連疾患**（添付文書の記載ではなく、TxGNN の知識グラフに基づく）：肝不全、肝疾患、胆嚢疾患、うっ血性心不全、骨粗鬆症、閉経後骨粗鬆症、骨折、慢性萎縮性胃炎

警告・禁忌の詳細は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
十二指腸胃逆流に対しては直接の臨床試験がなく、文献も観察研究、動物実験、総説が中心です。オメプラゾールが逆流自体を減らすかどうかは結果が一定せず、動物実験では酸抑制が発がんを促進する懸念も示されています。

**進める場合に必要なもの：**
- 十二指腸胃逆流を対象とした、オメプラゾールの前向き比較試験（胆汁逆流の評価指標を含む）
- 作用機序データ（MOA）の補充
- 添付文書（警告・禁忌）の取得と安全性スクリーニング
- 長期酸抑制による発がんリスクの評価
- 日本での承認状況（代替製剤の有無）の確認

<!-- review:begin jp-lic-20261106-omeprazole-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「日本での承認状況（取消の経緯と代替製剤の有無）の確認」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-omeprazole-1 -->

---

### 参考：他の予測候補

同じ予測リストの中では、以下の候補の方がエビデンスが強い状況です。

- 肥満手術後の吻合部潰瘍予防を比較した Phase 4 試験（NCT00557349、完了、40 例）などがあります。
- ただし既存の承認適応症と重なるため、真の再利用ではありません。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「取消の経緯と」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Prilosec (omeprazole magnesium) prescribing information, Covis Pharma US, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b6761f84-53ac-4745-a8c8-1e5427d7e179) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→内服：胃潰瘍、十二指腸潰瘍、吻合部潰瘍、逆流性食道炎、非びらん性胃食道逆流症（10mg）、… | 訂正 | [添付文書（効能又は効果）：オメプラール錠20 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00047377、2026年7月 改訂（第6版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00047377)；[添付文書（効能又は効果）：オメプラゾール注用20mg「NP」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00058981、2026年7月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00058981)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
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

**商品名**：オメプラゾン、オメプラール

**販売名（規格別）**：オメプラゾン錠10mg、オメプラゾン錠20mg、オメプラゾール10mg腸溶錠、オメプラゾール20mg腸溶錠、オメプラゾールナトリウム20mg注射用、オメプラゾール注射用20mg、オメプラゾール注用20mg、オメプラゾール腸溶錠10mg、オメプラゾール腸溶錠20mg、オメプラゾール錠10mg、オメプラゾール錠10 10mg、オメプラゾール錠20mg、オメプラゾール錠20 20mg、オメプラール錠10 10mg、オメプラール錠20 20mg
<!-- brand-names:end -->

