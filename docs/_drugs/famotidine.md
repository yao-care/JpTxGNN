---
layout: default
title: Famotidine
parent: モデル予測のみ
nav_order: 147
evidence_level: L5
indication_count: 4
monitor_inn: "Famotidine"
predicted_indications: ["duodenal obstruction", "abnormality of glucagon secretion", "multiple endocrine neoplasia", "acne (disease)"]
last_modified_at: 2026-12-01
description: "Famotidine：予測新適応症は十二指腸閉塞 (duodenal obstruction)（エビデンスレベル L5）。薬価基準の品目：20 件以上"
---

# Famotidine
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **4** 件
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

## ファモチジン：H2受容体拮抗薬 → 十二指腸閉塞 (duodenal obstruction)
{: .text-alpha }

## 一言要約

ファモチジンは H2 受容体拮抗薬で、胃酸分泌を抑える薬として日本で広く使われています。
TxGNN モデルは**十二指腸閉塞 (duodenal obstruction)** に有効である可能性を予測していますが、この疾患を直接検討した臨床試験はなく、関連文献も症例報告 2 編にとどまります。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 内服：胃潰瘍、十二指腸潰瘍、吻合部潰瘍、上部消化管出血、逆流性食道炎、Zollinger-Ellison症候群、急性胃炎・慢性胃炎の急性増悪期の胃粘膜病変の改善／注射：上部消化管出血、Zollinger-Ellison症候群、侵襲ストレスによる上部消化管出血の抑制、麻酔前投薬 |
| 予測新規適応症 | 十二指腸閉塞 (duodenal obstruction) |
| TxGNN 予測スコア | 0.9999 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 16 件以上） |
| 承認番号数 | 20 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-famotidine-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（ガスターD錠10mg、ファモチジン注射用10mg「タカタ」）の効能又は効果は「内服：胃潰瘍、十二指腸潰瘍、吻合部潰瘍、上部消化管出血、逆流性食道炎、Zollinger-Ellison症候群、急性胃炎・慢性胃炎の急性増悪期の胃粘膜病変の改善／注射：上部消化管出血、Zollinger-Ellison症候群、侵襲ストレスによる上部消化管出血の抑制、麻酔前投薬」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ガスターD錠10mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00046278、2026年9月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00046278)；[添付文書（効能又は効果）：ファモチジン注射用10mg「タカタ」 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00060034、2023年11月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00060034)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-famotidine-1 -->

## この予測が妥当である理由

ファモチジンは H2 受容体を遮断して胃酸分泌を抑える薬です。米国 FDA が承認した Famotidine の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「ファモチジンはヒスタミン2（H2）受容体の競合的阻害薬である。ファモチジンの臨床的に重要な主な薬理作用は胃液分泌の抑制である。ファモチジンにより胃液分泌の酸濃度及び分泌量はいずれも抑制され、一方、ペプシン分泌の変化は分泌量に比例する。」英語原文："Famotidine is a competitive inhibitor of histamine-2 (H2) receptors. The primary clinically important pharmacologic activity of famotidine is inhibition of gastric secretion. Both the acid concentration and volume of gastric secretion are suppressed by famotidine, while changes in pepsin secretion are proportional to volume output."（[DailyMed: Pepcid (famotidine) prescribing information, Bausch Health US LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a06502d9-7903-4f37-833e-e5763d502def)、版 2024-06-01、参照日 2026-11-19）。

十二指腸閉塞そのものは機械的な通過障害であり、胃酸抑制では閉塞を解除できません。ただし、吻合部潰瘍などの潰瘍性合併症を伴う場合には、酸抑制が間接的に役立つ可能性があります。予測スコアが高いのは、承認されている酸関連疾患との近さを反映している可能性が高く、機序的な裏付けは間接的です。

収集した 2 編の文献（吻合部の巨大潰瘍、十二指腸クローン病の外科治療）は、いずれも十二指腸閉塞に対するファモチジンの効果を検討したものではありません。そのため、エビデンスレベルは L5 と判定しました。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [8165479](https://pubmed.ncbi.nlm.nih.gov/8165479/) | 1994 | Case report | Surgical Endoscopy | 胃空腸吻合後の巨大吻合部潰瘍の症例。潰瘍が疼痛、出血、閉塞、穿孔などの合併症を起こしうることを報告 |
| [9306611](https://pubmed.ncbi.nlm.nih.gov/9306611/) | 1997 | Case report | Surgery Today | 十二指腸クローン病により幽門部の狭窄と胃出口閉塞を来した 29 歳女性の外科治療例 |

<!-- review:begin jp-lt-20261225-famotidine-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Famotidine を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT00141960](https://clinicaltrials.gov/study/NCT00141960) | Famotidine in Subjects With Non-erosive Gastroesophageal Reflux Disease | Phase 2/3 | Completed | 480 | Hokkaido Region • Kanto Region • Kinki Region ほか 4 施設 | 2005-09 |
| [NCT00229424](https://clinicaltrials.gov/study/NCT00229424) | Verification Study on Lafutidine in Mild Reflux Oesophagitis - Double Blind Controlled Study With Famotidine - | Phase 3 | Completed | 325 | Tohoku University Hospital | 2005-04 – 2007-01 |
| [NCT01408186](https://clinicaltrials.gov/study/NCT01408186) | ASP (PPI_H2RA) Study-H2RA Versus PPI for the Prevention of Recurrent UGIB in High-risk Users of Low-dose ASA | Phase 3 | Completed | 264 | Second Department of Internal Medicine, Shimane University Faculty of Medicine, Izumo, Japan • Department of Molecular Gastroenterology and Hepatology, Kyoto Prefectural University of Medicine, Kyoto, Japan • Department of Gastroenterology, Osaka City General Hospital, Osaka, Japan (Satellite hospital of Osaka City University) ほか 4 施設 | 2011-01 – 2016-11 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 3 件のうち 3 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-famotidine-1 -->

## 日本市販情報

（日本では少なくとも 20 件の承認が確認されています。一覧は一部のみの可能性があります。）

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 610444041 | ガスターＤ錠１０ｍｇ | 有効 |
| 622063601 | ファモチジン静注２０ｍｇ「日新」 ２０ｍＬ | 有効 |
| 622901600 | ファモチジン２０ｍｇ２ｍＬ注射液 | 薬価削除（2026-03-31） |
| 612320417 | ガスター錠１０ｍｇ | 有効 |
| 621474901 | ファモチジン錠１０ｍｇ「日新」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-famotidine-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Famotidine のデータには医薬品コードが 20 件あり、うち有効が 16 件、薬価基準から削除済みが 4 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠１０ｍｇ | 2 |
| 規格・剤形 | 錠２０ｍｇ「ＹＤ」 | 2 |
| 規格・剤形 | 注２０ｍｇ「日新」 ２０ｍＬ | 1 |
| 規格・剤形 | 錠１０ｍｇ「日新」 | 1 |
| 規格・剤形 | 錠１０ｍｇ「Ｍｅ」 | 1 |
| 規格・剤形 | 注液１０ｍｇ「日医工」 １０ｍＬ | 1 |
| 規格・剤形 | 錠２０ｍｇ「ＴＣＫ」 | 1 |
| 規格・剤形 | 錠２０ｍｇ | 1 |
| 規格・剤形 | ほか 6 種類 | 6 |
| 単剤／配合剤 | 単剤 | 16 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 16 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-famotidine-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：100 件の相互作用が登録されており、主に中等度（Moderate）です。例：アビラテロン、アカラブルチニブ、トラマドール、アデノシン、サルブタモール、アミオダロン、アミトリプチリン、アリピプラゾール。軽度（Minor）の例として、アレンドロン酸、水酸化アルミニウムがあります。

併用薬がある患者では、添付文書で相互作用を確認してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 十二指腸閉塞を直接検討した臨床試験や文献がなく、エビデンスはモデル予測が中心です。ファモチジンは機械的閉塞そのものを治療しないため、機序的な裏付けも間接的です。

**進める場合に必要なもの：**
- 十二指腸閉塞に関連する酸関連合併症を対象とした臨床研究または観察研究
- 詳細な作用機序データ
- 添付文書の警告・禁忌情報の確認
- 対象を絞った適応の定義（閉塞に伴う潰瘍や症状への対症的使用に限るかどうかなど）

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Pepcid (famotidine) prescribing information, Bausch Health US LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a06502d9-7903-4f37-833e-e5763d502def) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→内服：胃潰瘍、十二指腸潰瘍、吻合部潰瘍、上部消化管出血、逆流性食道炎、Zollinger-… | 訂正 | [添付文書（効能又は効果）：ガスターD錠10mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00046278、2026年9月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00046278)；[添付文書（効能又は効果）：ファモチジン注射用10mg「タカタ」 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00060034、2023年11月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00060034)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 16 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 3 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ガスター、ガスターD

**販売名（規格別）**：ガスターD錠10mg、ガスターD錠20mg、ガスター散10%、ガスター散2%、ガスター注射液10mg 1mL、ガスター注射液20mg 2mL、ガスター錠10mg、ガスター錠20mg、ファモチジン10%散、ファモチジン10mg10mL注射液、ファモチジン10mg口腔内崩壊錠、ファモチジン10mg錠、ファモチジン2%散、ファモチジン20mg20mL注射液、ファモチジン20mg2mL注射液、ファモチジン20mg口腔内崩壊錠、ファモチジン20mg注射用、ファモチジン20mg錠、ファモチジンD錠10mg、ファモチジンD錠20mg、ファモチジンOD錠10mg、ファモチジンOD錠20mg、ファモチジン散10%、ファモチジン散2%、ファモチジン注射液10mg 1mL、ファモチジン注射液20mg 2mL、ファモチジン注射用10mg、ファモチジン注射用20mg、ファモチジン細粒2%、ファモチジン錠10mg、ファモチジン錠10 10mg、ファモチジン錠20mg、ファモチジン錠20 20mg、ファモチジン静注10mg 10mL、ファモチジン静注20mg 20mL、ファモチジン静注液10mg 10mL、ファモチジン静注液20mg 20mL
<!-- brand-names:end -->

