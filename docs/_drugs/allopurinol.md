---
layout: default
title: Allopurinol
parent: モデル予測のみ
nav_order: 20
evidence_level: L5
indication_count: 10
monitor_inn: "Allopurinol"
predicted_indications: ["hepatic porphyria", "hepatoportal sclerosis", "hepatopulmonary syndrome", "early-onset familial noncirrhotic portal hypertension", "idiopathic copper-associated cirrhosis", "primitive portal vein thrombosis", "disorder of phenylalanine metabolism", "immune-mediated necrotizing myopathy", "antisynthetase syndrome", "inflammatory myopathy with abundant macrophages"]
last_modified_at: 2026-12-01
description: "Allopurinol：予測新適応症は肝性ポルフィリン症（エビデンスレベル L5）。既存適応症：痛風、高尿酸血症を伴う高血圧症における高尿酸血症の是正"
---

# Allopurinol
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **10** 件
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

## アロプリノール：痛風から肝性ポルフィリン症へ
{: .text-alpha }

## 一言要約

アロプリノールはキサンチンオキシダーゼ阻害薬で、日本では痛風治療薬として使われています。
TxGNN モデルは**肝性ポルフィリン症 (Hepatic Porphyria)** に有効である可能性を予測していますが、この疾患を直接検討した臨床試験はなく、文献も仮説論文と動物実験のみです。
予測を裏付けるエビデンスは限られており、現時点ではモデル予測の段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 痛風、高尿酸血症を伴う高血圧症における高尿酸血症の是正 |
| 予測新規適応症 | 肝性ポルフィリン症 |
| TxGNN 予測スコア | 0.9995 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 18 件以上） |
| 承認番号数 | 20 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201o-allopurinol-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／痛風（尿酸生合成抑制薬、キサンチンオキシダーゼ阻害薬）」でした。訂正：添付文書（アロプリノール錠50mg「アメル」）の効能・効果は「痛風、高尿酸血症を伴う高血圧症における高尿酸血症の是正」です。「痛風（尿酸生合成抑制薬、キサンチンオキシダーゼ阻害薬）」は効能・効果の一部しか載せていないか、薬効分類名を含んでいます（2026-12-01 確認）。出典：[添付文書（効能または効果）：アロプリノール錠50mg「アメル」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00072103）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00072103)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-allopurinol-1 -->

## この予測が妥当である理由

米国 FDA が承認した Allopurinol の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「アロプリノールは天然のプリン塩基であるヒポキサンチンの構造類似体である。アロプリノールおよびその代謝物であるオキシプリノールは、キサンチンオキシダーゼを阻害する。キサンチンオキシダーゼは、ヒトにおけるプリン代謝の最終産物である尿酸への変換、すなわちヒポキサンチンからキサンチンへの変換およびキサンチンから尿酸への変換を担う酵素である。」英語原文："Allopurinol is a structural analogue of the natural purine base, hypoxanthine. Allopurinol and its oxypurinol metabolite inhibitor xanthine oxidase, the enzyme responsible for the conversion of hypoxanthine to xanthine and of xanthine to uric acid, the end product of purine metabolism in humans."（[DailyMed: Aloprim (allopurinol) prescribing information, Mylan Institutional LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10cc918f-aa44-415b-932d-2404695ac449)、版 2022-02-18、参照日 2026-11-19）。既知の情報によると、アロプリノールはキサンチンオキシダーゼを阻害して尿酸の生成を抑える薬で、痛風での使用が確立しています。

古い動物研究では、アロプリノールが肝臓のヘム代謝や ALAS1（ヘム合成の律速酵素）の調節に影響を与える可能性が報告されています。ただし間接的な知見にとどまります。さらに、アロプリノールはポルフィリン症を誘発しうる薬剤としても知られており、予測された方向とは逆の作用が懸念されます。

したがって、機序面の裏付けは弱く、この予測は臨床データで支持されていません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

肝性ポルフィリン症そのものを対象に、アロプリノールを直接検討した研究は見当たりません。以下は関連領域の文献です。

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [31443750](https://pubmed.ncbi.nlm.nih.gov/31443750/) | 2019 | Review | Medical Hypotheses | トリプトファンやトリプトファン 2,3-ジオキシゲナーゼ阻害による ALAS1 の代謝的制御を、急性肝性ポルフィリン症の治療仮説として提案（アロプリノールを直接検討したものではない） |
| [1567472](https://pubmed.ncbi.nlm.nih.gov/1567472/) | 1992 | 動物研究 | Biochemical Pharmacology | カルバマゼピンがラット肝のヘム代謝に影響し、肝性ポルフィリン症を悪化させうることを検討 |

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620856211 | アロプリノール錠１００ｍｇ「ＴＣＫ」 | 有効 |
| 622001501 | アロプリノール錠５０ｍｇ「アメル」 | 有効 |
| 620856210 | アロプリノール錠１００ｍｇ「タカタ」 | 有効 |
| 670463077 | ザイロリック錠１００ １００ｍｇ（選） | 薬価削除（2026-03-31） |
| 610463077 | ザイロリック錠１００ １００ｍｇ | 薬価削除（2026-03-31） |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

承認は少なくとも 20 件で、上の表は一部です。すべて単剤の経口錠剤です。

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関係**（添付文書の記載ではありません）：肝疾患、胆嚢疾患、腎機能障害、過敏性血管炎、皮膚白血球破砕性血管炎、アレルギー性皮膚血管炎、抗糸球体基底膜病
- **薬物相互作用**（DDInter、100 件を検出。主なものを記載）：
  - 中等度：水酸化アルミニウム、アタパルジャイト、カオリン、マガルドラート、スクラルファート
  - 軽度：アモキシシリン、クロルプロパミド
  - 重要度不明：カルシトリオール、グリメピリド、メトホルミン、オメプラゾールなど

警告・禁忌の詳細は、添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
肝性ポルフィリン症を直接検討した臨床試験や研究はなく、エビデンスはモデル予測のみ（L5）です。アロプリノールにはポルフィリン症を誘発する可能性も指摘されており、安全性上の懸念もあります。

**進める場合に必要なもの：**
- 添付文書（PMDA）の警告・禁忌の確認
- 作用機序データ（MOA）の補充
- ヘム合成経路への影響を調べる前臨床研究
- ポルフィリン症誘発リスクの評価
- 肝性ポルフィリン症患者を対象とした安全性・有効性データ

なお、2 位以下の予測（肝門脈硬化症、肝肺症候群など）も、いずれも臨床試験・文献による裏付けがなく、現時点では Hold が妥当です。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Aloprim (allopurinol) prescribing information, Mylan Institutional LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10cc918f-aa44-415b-932d-2404695ac449) |
| 2026-12-01 | クイック概要「既存適応症」：痛風（尿酸生合成抑制薬、キサンチンオキシダーゼ阻害薬）→痛風、高尿酸血症を伴う高血圧症における高尿酸血症の是正 | 訂正 | [添付文書（効能または効果）：アロプリノール錠50mg「アメル」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00072103）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00072103)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：痛風（尿酸生合成抑制薬、キサンチンオキシダーゼ阻害薬）→痛風、高尿酸血症を伴う高血圧症における高尿酸血症の是正 | 訂正 | [添付文書（効能または効果）：アロプリノール錠50mg「アメル」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00072103）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00072103)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ザイロリック

**販売名（規格別）**：アロプリノール100mg錠、アロプリノール50mg錠、アロプリノール錠100mg、アロプリノール錠50mg、ザイロリック錠100 100mg
<!-- brand-names:end -->

