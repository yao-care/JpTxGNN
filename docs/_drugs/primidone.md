---
layout: default
title: Primidone
parent: モデル予測のみ
nav_order: 255
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
description: "Primidone：予測新適応症は三叉神経腫瘍 (trigeminal nerve neoplasm)（エビデンスレベル L5）。既存適応症：てんかんのけいれん発作、精神運動発作、小型（運動）発作（抗てんかん薬）"
monitor_inn: "Primidone"
predicted_indications: ["trigeminal nerve neoplasm", "trigeminal neuralgia", "beta-ketothiolase deficiency"]
---

# Primidone
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **3** 件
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

## プリミドン：点頭てんかんから三叉神経腫瘍へ
{: .text-alpha }

## 一言要約

プリミドンは抗てんかん薬で、日本ではてんかんのけいれん発作（強直間代発作、焦点発作）、精神運動発作、小型（運動）発作（ミオクロニー発作、失立発作、点頭てんかん）を効能・効果として承認されています。
TxGNN モデルは **三叉神経腫瘍 (trigeminal nerve neoplasm)** に有効である可能性を予測していますが、臨床試験・文献ともに **0 件**で、モデル予測のみの段階です。
なお、予測上位にはてんかん関連疾患（反射てんかんなど）や三叉神経痛も含まれ、これらには一定の文献があります。

<!-- review:begin jp-lic-20261201j-primidone-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「承認されていました。」でした。訂正：医薬品マスター（薬価基準収載品目）の 2026-11-12 全件ファイルでは現在も有効な収載品目があるため、過去形を現在形に改めました（2026-12-01 確認）。件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201j-primidone-1 -->

<!-- review:begin jp-lic-20261201i-primidone-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「プリミドンは抗てんかん薬で、日本では点頭てんかんを適応として承認されています。」でした。訂正：プリミドン製剤（プリミドン錠250mg「日医工」、プリミドン細粒99.5％「日医工」）の添付文書の効能・効果は「てんかんのけいれん発作（強直間代発作、焦点発作）、精神運動発作、小型（運動）発作〔ミオクロニー発作、失立（無動）発作、点頭てんかん〕」で、点頭てんかんはその一部です（2026-12-01 確認）。出典：[添付文書（効能または効果）：プリミドン錠250mg「日医工」、プリミドン細粒99.5％「日医工」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00059325）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00059325)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201i-primidone-1 -->

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | てんかんのけいれん発作（強直間代発作、焦点発作）、精神運動発作、小型（運動）発作（点頭てんかんを含む）（抗てんかん薬） |
| 予測新規適応症 | 三叉神経腫瘍 (trigeminal nerve neoplasm) |
| TxGNN 予測スコア | 0.9999 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 2 件／全 2 件） |
| 承認番号数 | 2 件（有効 2 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201i-primidone-2 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／点頭てんかん（抗てんかん薬）」でした。訂正：プリミドン製剤の添付文書の効能・効果はてんかんのけいれん発作（強直間代発作、焦点発作）、精神運動発作、小型（運動）発作（ミオクロニー発作、失立発作、点頭てんかん）で、点頭てんかんはその一部です（2026-12-01 確認）。出典：[添付文書（効能または効果）：プリミドン錠250mg「日医工」、プリミドン細粒99.5％「日医工」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00059325）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00059325)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201i-primidone-2 -->

## この予測が妥当である理由

米国 FDA が承認した Primidone の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「MYSOLINE は、実験動物において電気ショック又は化学ショックによる痙攣閾値を上昇させる、又は痙攣パターンを変化させる。プリミドンの抗てんかん作用の機序は不明である。プリミドン自体が抗痙攣作用を有し、その 2 つの代謝物であるフェノバルビタール及びフェニルエチルマロンアミド（PEMA）も同様に抗痙攣作用を有する。」英語原文："MYSOLINE raises electro- or chemoshock seizure thresholds or alters seizure patterns in experimental animals. The mechanism(s) of primidone’s antiepileptic action is not known. Primidone per se has anticonvulsant activity as do its two metabolites, phenobarbital and phenylethylmalonamide (PEMA)."（[DailyMed: Mysoline (primidone) prescribing information, Bausch Health US, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=af593171-dabb-4ea3-b44c-89ed457b2c46)、版 2026-09-10、参照日 2026-11-19）。既知の情報では、プリミドンは代謝物のフェノバルビタールと PEMA を介して作用する抗てんかん薬です。主に GABA-A を介した抑制の増強により、神経の過剰興奮を抑えると考えられます。

一方、三叉神経腫瘍は腫瘍性疾患です。プリミドンには抗腫瘍作用の知見がなく、既存適応症との機序的な関連も見いだせません。この予測は臨床的にも機序的にも裏付けがなく、妥当性は低いと判断します。

参考として、次点以降の予測にはてんかん関連疾患が多く含まれます（thinking seizures、eating seizures、startle epilepsy、audiogenic seizures、reading seizures など）。これらは抗てんかん作用の延長として機序上は説明しやすい一方、エビデンスは症例報告、総説、動物実験にとどまります。三叉神経痛は抗てんかん薬の標準的な治療対象ですが、得られた文献の多くはカルバマゼピンに関するもので、プリミドン固有のデータではありません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

三叉神経腫瘍に関する文献はありません。参考として、次点以降の予測疾患に関する主な文献を示します。

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [8548670](https://pubmed.ncbi.nlm.nih.gov/8548670/) | 1995 | 症例報告 | Zhonghua Yi Xue Za Zhi | 驚愕てんかん（startle epilepsy）がドロップアタックとして現れた小児例 |
| [116632](https://pubmed.ncbi.nlm.nih.gov/116632/) | 1979 | 症例集積 | Archives of Neurology | 描画で誘発されるミオクロニー発作の症例（反射てんかん） |
| [8891399](https://pubmed.ncbi.nlm.nih.gov/8891399/) | 1995 | Review | Clinical Neuroscience | ミオクローヌスの治療。プリミドンは有用な薬剤の一つとされる |
| [15246950](https://pubmed.ncbi.nlm.nih.gov/15246950/) | 2004 | Review | Epileptic Disorders | 抗てんかん薬のてんかん以外への適応。多くは症例集積や小規模試験で、確認試験が必要 |
| [41432787](https://pubmed.ncbi.nlm.nih.gov/41432787/) | 2025 | Review | Journal of Neurology | 抗てんかん薬の精神・行動面の副作用を整理 |
| [184518](https://pubmed.ncbi.nlm.nih.gov/184518/) | 1976 | 動物実験 | Neurologie et Psychiatrie | 聴原性てんかんマウスで、プリミドンなどが脳内酵素活性に与える影響 |
| [19054416](https://pubmed.ncbi.nlm.nih.gov/19054416/) | 2009 | コホート | Epilepsia | 高齢の新規発症てんかんにおける人種、診断場所、薬剤選択の関連 |

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 621639203 | プリミドン細粒９９．５％「日医工」 | 有効 |
| 621639303 | プリミドン錠２５０ｍｇ「日医工」 | 有効 |

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-primidone-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Primidone のデータには医薬品コードが 2 件あり、うち有効が 2 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 細粒９９．５％「日医工」 | 1 |
| 規格・剤形 | 錠２５０ｍｇ「日医工」 | 1 |
| 単剤／配合剤 | 単剤 | 2 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 2 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-primidone-1 -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連疾患**（添付文書の記載ではなく、TxGNN の知識グラフに基づく）：
  - ポルフィリン症（遺伝性ポルフィリン症を含む）
  - 腎疾患、肝疾患、胆嚢疾患
  - 血液障害（血小板減少症、好中球減少症、無顆粒球症、白血球減少症、汎血球減少症、貧血）
  - 閉塞性睡眠時無呼吸症候群などの呼吸関連疾患
  - 不安障害、神経症、気分変調症
  - 物質乱用・依存
- **薬物相互作用**（DDInter、計 100 件のうち主なもの）：
  - 重大（Major）：モルヒネ、エリグルスタット
  - 中等度（Moderate）：ドキシサイクリン、ヒドロコルチゾン、デキサメタゾン、ベタメタゾン、トリアムシノロン、ピオグリタゾン、ブプロピオン、アプレピタント、メトロニダゾール、カナグリフロジン、サキサグリプチン、ドロナビノール など
  - 軽微（Minor）：シメチジン

添付文書の警告・禁忌については別途確認が必要です。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 第 1 位の予測である三叉神経腫瘍には、臨床試験も文献もなく、抗腫瘍作用の機序的根拠もありません。エビデンスはモデル予測のみ（L5）です。
- 日本での件数と状態はクイック概要と日本市販情報の表にあります。

<!-- review:begin jp-lic-20261201s-primidone-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では市販されており、2件の承認のうち2件が有効です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-primidone-1 -->

**進める場合に必要なもの：**
- 添付文書（PMDA）の警告・禁忌情報の取得と解析
- DrugBank からの作用機序データの補充
- 再検討するなら、抗腫瘍の見込みが薄い第 1 位ではなく、てんかん関連（反射てんかンなど）や三叉神経痛を優先し、プリミドン固有の臨床データを調査する
- 日本での販売再開や供給の可否の確認

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Mysoline (primidone) prescribing information, Bausch Health US, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=af593171-dabb-4ea3-b44c-89ed457b2c46) |
| 2026-12-01 | 「- 日本では市販されており、2件の承認のうち2件が有効です。」→- 日本での件数と状態はクイック概要と日本市販情報の表にあります。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 「承認されていました。」→承認されています。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 「点頭てんかんを適応として承認」→てんかんのけいれん発作・精神運動発作・小型（運動）発作（点頭てんかんを含む） | 訂正 | [添付文書（効能または効果）：プリミドン錠250mg「日医工」、プリミドン細粒99.5％「日医工」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00059325）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00059325)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：点頭てんかん→添付文書の効能・効果 | 訂正 | [添付文書（効能または効果）：プリミドン錠250mg「日医工」、プリミドン細粒99.5％「日医工」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00059325）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00059325)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：点頭てんかん→添付文書の効能・効果 | 訂正 | [添付文書（効能または効果）：プリミドン錠250mg「日医工」、プリミドン細粒99.5％「日医工」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00059325）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00059325)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 2 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**販売名（規格別）**：プリミドン細粒99.5%、プリミドン錠250mg
<!-- brand-names:end -->

