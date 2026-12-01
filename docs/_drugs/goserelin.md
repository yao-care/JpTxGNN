---
layout: default
title: Goserelin
parent: 中エビデンスレベル
nav_order: 152
evidence_level: L3
indication_count: 3
monitor_inn: "Goserelin"
predicted_indications: ["amenorrhea (disease)", "renal hypoplasia (disease)", "renal hypoplasia, bilateral"]
last_modified_at: 2026-11-24
description: "Goserelin：予測新適応症は無月経 (Amenorrhea)（エビデンスレベル L3）。既存適応症：子宮内膜症"
---

# Goserelin
{: .fs-9 }

エビデンスレベル: **L3** | 予測適応症: **3** 件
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

## ゴセレリン：無月経 (Amenorrhea)
{: .text-alpha }

## 一言要約

ゴセレリンは GnRH アゴニストで、元々子宮内膜症の治療に使用されていました。
TxGNN モデルは**無月経 (Amenorrhea)** に有効である可能性を予測しています。現在、**1 件の臨床試験**と **15 編の文献**が関連していますが、無月経はゴセレリンの薬理作用によって生じる状態でもあり、治療対象としては解釈に注意が必要です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 子宮内膜症 |
| 予測新規適応症 | 無月経 (Amenorrhea) |
| TxGNN 予測スコア | 0.9999 |
| エビデンスレベル | L3 |
| 日本市販状況 | 販売中（有効な承認 3 件／全 3 件） |
| 承認番号数 | 3 件（有効 3 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Goserelin の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「ZOLADEXはGnRHの合成デカペプチドアナログである。ZOLADEXは、生分解性製剤として投与された場合、下垂体からのゴナドトロピン分泌の阻害薬として作用する。動物試験及びin vitro試験において、ゴセレリンの投与により、ホルモン感受性のジメチルベンズアントラセン（DMBA）誘発ラット乳腺腫瘍及びDunning R3327前立腺腫瘍の退縮又は増殖抑制が認められた。」英語原文："ZOLADEX is a synthetic decapeptide analogue of GnRH. ZOLADEX acts as an inhibitor of pituitary gonadotropin secretion when administered in the biodegradable formulation. In animal and in vitro studies, administration of goserelin resulted in the regression or inhibition of growth of the hormonally sensitive dimethylbenzanthracene (DMBA)-induced rat mammary tumor and Dunning R3327 prostate tumor."（[DailyMed: Zoladex (goserelin) prescribing information, TerSera Therapeutics LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=294b168b-6e5f-4db9-bf70-d599271458b3)、版 2026-03-24、参照日 2026-11-19）。既知の情報によると、ゴセレリンは GnRH アゴニストであり、下垂体の GnRH 受容体をダウンレギュレーションして LH/FSH を抑制し、卵巣のエストロゲン産生を低下させます。この作用により、低エストロゲン状態での無月経が確実に誘導されます。

子宮内膜症は、エストロゲン依存性の病変であるため、この卵巣抑制作用が治療に結びつきます。無月経との関連も同じ作用軸にあります。

ただし、無月経はゴセレリンの薬理作用の結果であり、「治療すべき疾患」としての関連は概念的に逆転しています。支持されうる用途は、無月経の是正ではなく、卵巣抑制や卵巣保護（化学療法中の卵巣機能保護など）です。

## 臨床試験エビデンス

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT02132390](https://clinicaltrials.gov/study/NCT02132390) | Phase 3 | 不明 | 300 | 閉経前のホルモン受容体陽性乳癌（化学療法による無月経の有無を問わない）で、トレミフェン単独とゴセレリン併用を比較。対象疾患は乳癌で、無月経は副次的な位置づけにとどまる |

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [17159194](https://pubmed.ncbi.nlm.nih.gov/17159194/) | 2007 | RCT | J Clin Oncol | 閉経前乳癌で、化学療法後のゴセレリンが無月経、ほてり、QOL に与える影響を比較（IBCSG Trial VIII） |
| [12488406](https://pubmed.ncbi.nlm.nih.gov/12488406/) | 2002 | RCT | J Clin Oncol | 節陽性の閉経前乳癌で、ゴセレリンと CMF 療法を補助療法として比較（ZEBRA 試験） |
| [14679153](https://pubmed.ncbi.nlm.nih.gov/14679153/) | 2003 | RCT | J Natl Cancer Inst | 節陰性の閉経前乳癌で、化学療法後のゴセレリンと各単独療法を比較 |
| [8513962](https://pubmed.ncbi.nlm.nih.gov/8513962/) | 1993 | RCT | Fertil Steril | 子宮内膜症に伴う骨盤痛で、ゴセレリンと低用量経口避妊薬を比較 |
| [28472240](https://pubmed.ncbi.nlm.nih.gov/28472240/) | 2017 | Meta-analysis | Ann Oncol | 早期乳癌の化学療法中に GnRH アゴニストを使用し、卵巣毒性（早発卵巣不全）を抑制できるかを検討（OPTION 試験） |
| [1533675](https://pubmed.ncbi.nlm.nih.gov/1533675/) | 1992 | Review | J R Army Med Corps | 無月経の誘導法を概説。ゴセレリンの有効性にも言及 |
| [12353820](https://pubmed.ncbi.nlm.nih.gov/12353820/) | 2002 | Review | Breast Cancer Res Treat | 早期乳癌における LHRH アゴニストによる可逆的卵巣機能抑制の概説 |
| [12734855](https://pubmed.ncbi.nlm.nih.gov/12734855/) | 2003 | Review | Br J Surg | 閉経前・閉経周辺期乳癌の補助療法としての卵巣機能抑制の概説 |
| [25187267](https://pubmed.ncbi.nlm.nih.gov/25187267/) | 2015 | Cohort | Cancer Res Treat | 化学療法による無月経がない II/III 期乳癌で、ゴセレリンによる卵巣機能抑制が生存を改善 |
| [26951320](https://pubmed.ncbi.nlm.nih.gov/26951320/) | 2016 | Cohort | J Clin Oncol | 乳癌の卵巣抑制療法中にエストラジオールのモニタリングが必要かを検討 |

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 642490105 | ゾラデックス３．６ｍｇデポ （ゴセレリンとして） | 有効 |
| 640443027 | ゾラデックス１．８ｍｇデポ （ゴセレリンとして） | 有効 |
| 640462004 | ゾラデックスＬＡ１０．８ｍｇデポ （ゴセレリンとして） | 有効 |

<!-- licenses:end -->

## 安全性に関する考慮事項

- **禁忌に関連する疾患**：高血圧、高血糖、糖尿病（糖尿病性ケトアシドーシスを含む）、高カルシウム血症、腎石灰化症、リン代謝異常、肥満、尿路閉塞が挙げられています。これは添付文書の記載ではなく、関連情報です。
- **薬物相互作用**：データベース上で 100 件の相互作用が確認されています。
  - 重大（Major）：ドラセトロン
  - 中等度（Moderate）：血糖降下薬（アカルボース、メトホルミン、グリメピリド、DPP-4 阻害薬、SGLT2 阻害薬、GLP-1 作動薬など）、クラリスロマイシン、パロノセトロン、ファモチジン、ロペラミド、下剤（ビサコジル、ピコスルファート、ポリエチレングリコール）など

禁忌・警告の詳細については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 無月経はゴセレリンの薬理作用の結果であり、治療対象としての適応は概念的に逆転しています。関連する試験・文献の多くは乳癌が対象で、無月経そのものの治療を直接支持するものではありません。
- 日本での件数と状態はクイック概要と日本市販情報の表にあります。添付文書の警告・禁忌情報は入手できていません。

<!-- review:begin jp-lic-20261201s-goserelin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では3件の承認のうち3件が有効で、販売されています。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-goserelin-1 -->

**進める場合に必要なもの：**
- 添付文書（PMDA）の警告・禁忌情報の取得と安全性スクリーニング
- 詳細な作用機序データ（MOA）の補充
- 「無月経の治療」ではなく「卵巣抑制・卵巣保護」を目的とした用途に再定義し、その方向で臨床試験・文献を再評価すること

<!-- review:begin jp-lic-20261106-goserelin-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「「無月経の治療」ではなく「卵巣抑制・卵巣保護」を目的とした用途に再定義し、その方向で臨床試験・文献を再評価すること／日本での販売・承認状況（取消の経緯）の確認」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-goserelin-1 -->

なお、2 位（腎低形成、0.9906）、3 位（両側腎低形成、0.9906）の予測は、TxGNN モデル（深層学習）のスコアは高いものの、機序上の関連が見いだされず、臨床試験・文献もないため（L5）、Hold とします。このスコアはモデルが学習した関連疾患間の類似性を反映している可能性があり、生物学的な証拠ではありません。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本での販売・承認状況（取消の経緯）の確認」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Zoladex (goserelin) prescribing information, TerSera Therapeutics LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=294b168b-6e5f-4db9-bf70-d599271458b3) |
| 2026-12-01 | 「- 日本では3件の承認のうち3件が有効で、販売されています。」→- 日本での件数と状態はクイック概要と日本市販情報の表にあります。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ゾラデックス、ゾラデックスLA

**販売名（規格別）**：ゾラデックス1.8mgデポ (ゴセレリンとして)、ゾラデックス3.6mgデポ (ゴセレリンとして)、ゾラデックスLA10.8mgデポ (ゴセレリンとして)
<!-- brand-names:end -->

