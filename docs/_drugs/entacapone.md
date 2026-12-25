---
layout: default
title: Entacapone
parent: モデル予測のみ
nav_order: 110
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-01
description: "Entacapone：予測新適応症はPLA2G6 関連神経変性症 (PLA2G6-associated neurodegeneration)（エビデンスレベル L5）。既存適応症：レボドパ製剤との併用によるパーキンソン病における症状の日内変動（wearing-off現象）の改善"
monitor_inn: "Entacapone"
predicted_indications: ["PLA2G6-associated neurodegeneration", "Rasmussen subacute encephalitis", "myelitis", "paralysis agitans, juvenile, of Hunt", "transaldolase deficiency", "lethal infantile mitochondrial myopathy", "Lewy body dementia", "fructose-1,6-bisphosphatase deficiency", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "progressive supranuclear palsy-corticobasal syndrome"]
---

# Entacapone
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

## エンタカポン：パーキンソン病から PLA2G6 関連神経変性症へ
{: .text-alpha }

## 一言要約

エンタカポンは COMT 阻害薬で、元々パーキンソン病の治療に使用されていました。
TxGNN モデルは **PLA2G6 関連神経変性症 (PLA2G6-associated neurodegeneration)** に有効である可能性を予測していますが、この疾患に直接関連する臨床試験や文献は **ありません**。
エビデンスはモデル予測のみ (L5) で、現時点では保留が妥当です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | レボドパ・カルビドパ又はレボドパ・ベンセラジド塩酸塩との併用によるパーキンソン病における症状の日内変動（wearing-off現象）の改善 |
| 予測新規適応症 | PLA2G6 関連神経変性症 (PLA2G6-associated neurodegeneration) |
| TxGNN 予測スコア | 0.9976 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 6 件／全 6 件） |
| 承認番号数 | 6 件（有効 6 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201o-entacapone-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／パーキンソン病（COMT 阻害薬、抗ジスキネジア）」でした。訂正：添付文書（コムタン錠100mg）の効能・効果は「レボドパ・カルビドパ又はレボドパ・ベンセラジド塩酸塩との併用によるパーキンソン病における症状の日内変動（wearing-off現象）の改善」です。「パーキンソン病（COMT 阻害薬、抗ジスキネジア）」は効能・効果の一部しか載せていないか、薬効分類名を含んでいます（2026-12-01 確認）。出典：[添付文書（効能または効果）：コムタン錠100mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00052766）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00052766)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-entacapone-1 -->

## この予測が妥当である理由

米国 FDA が承認した Entacapone の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「エンタカポンはCOMTの選択的かつ可逆的な阻害薬である。哺乳類において、COMTは様々な臓器に分布しており、肝臓及び腎臓で最も高い活性を示す。COMTは心臓、肺、平滑筋及び骨格筋、腸管、生殖器、各種腺組織、脂肪組織、皮膚、血液細胞、並びに神経組織、特にグリア細胞にも存在する。」英語原文："Entacapone is a selective and reversible inhibitor of COMT. In mammals, COMT is distributed throughout various organs with the highest activities in the liver and kidney. COMT also occurs in the heart, lung, smooth and skeletal muscles, intestinal tract, reproductive organs, various glands, adipose tissue, skin, blood cells, and neuronal tissues, especially in glial cells."（[DailyMed: entacapone prescribing information, Rising Pharma Holdings, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ee02a04a-4b42-4cfa-8d9d-b1459c0ee9fd)、版 2026-02-16、参照日 2026-11-19）。既知の情報では、エンタカポンは COMT（カテコール-O-メチルトランスフェラーゼ）阻害薬で、レボドパやドパミンの利用可能時間を延ばすことでパーキンソン病を治療します。

PLA2G6 関連神経変性症にはジストニア・パーキンソニズムの表現型が含まれ、ドパミン系の機能障害が関与します。そのため、ドパミンを補う治療との概念的な関連はあります。ただし、この関連は推測の域を出ず、TxGNN の予測のみに基づいています。

## 臨床試験エビデンス

現在、予測新規適応症（PLA2G6 関連神経変性症）に関連する臨床試験の登録はありません。

## 文献エビデンス

現在、予測新規適応症に関連する文献はありません。

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622478401 | エンタカポン錠１００ｍｇ「トーワ」 | 有効 |
| 622878901 | エンタカポン錠１００ｍｇ「サンド」 | 有効 |
| 622490101 | エンタカポン錠１００ｍｇ「ＪＧ」 | 有効 |
| 670004853 | コムタン錠１００ｍｇ（選） | 有効 |
| 620004853 | コムタン錠１００ｍｇ | 有効 |

上表はデータ上の 6 件のうち 5 件です。

<!-- licenses:end -->

他に「エンタカポン錠１００ｍｇ「アメル」」があります。

<!-- review:begin jp-lic-20261106-entacapone-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「他に「エンタカポン錠１００ｍｇ「アメル」」（承認番号 622498501、取消）があります。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-entacapone-1 -->

<!-- review:begin jp-lf-20261225-entacapone-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Entacapone のデータには医薬品コードが 6 件あり、うち有効が 6 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠１００ｍｇ「トーワ」 | 1 |
| 規格・剤形 | 錠１００ｍｇ「サンド」 | 1 |
| 規格・剤形 | 錠１００ｍｇ「ＪＧ」 | 1 |
| 規格・剤形 | 錠１００ｍｇ（選） | 1 |
| 規格・剤形 | 錠１００ｍｇ | 1 |
| 規格・剤形 | 錠１００ｍｇ「アメル」 | 1 |
| 単剤／配合剤 | 単剤 | 6 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 6 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-entacapone-1 -->

## 安全性に関する考慮事項

- **禁忌（知識グラフ上の情報）**：添付文書の記載ではなく、TxGNN の知識グラフにある薬物-疾患の禁忌関係です。多系統萎縮症、起立性低血圧、薬剤性ジスキネジア、てんかん、肝疾患、腎疾患、消化性潰瘍、緑内障（開放隅角・閉塞隅角）、精神疾患（統合失調症様障害・統合失調感情障害など）、糖尿病・糖尿病性ケトアシドーシス、黒色腫、心筋梗塞・冠動脈血栓症、突然の心停止、心伝導障害、ヘモグロビン異常症、下痢性疾患などが挙げられています。
- **薬物相互作用**：82 件が確認されています。主なものは次のとおりです。
  - 中等度：エピネフリン（注射・点眼・外用を含む）、モルヒネ（リポソーム製剤を含む）、ドロナビノール、アヘン、ナビロン、メトクロプラミド、鉄剤
  - 重症度不明：パントプラゾール、オメプラゾール、ランソプラゾール、ドキシサイクリン、メトホルミン、アトロピン、ラクツロース、プレドニゾン、シンバスタチン、塩化カリウム
- 添付文書の警告・禁忌の情報は今回取得できていないため、詳細は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 予測はモデルのみに基づき (L5)、臨床試験も文献もありません。機序上の関連も推測段階です。
- 日本での件数と状態はクイック概要と日本市販情報の表にあります。添付文書の安全性情報は未取得です。

<!-- review:begin jp-lic-20261201s-entacapone-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では販売されており、6件の販売承認のうち6件が有効です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-entacapone-1 -->

**進める場合に必要なもの：**
- 添付文書（警告・禁忌）の取得と安全性スクリーニング
- 詳細な作用機序データ（MOA）の補完
- PLA2G6 関連神経変性症におけるドパミン系障害と COMT 阻害の関連を検討する前臨床・機序研究
- 疾患が稀少であるため、症例報告や患者レジストリの調査

## 参考：他の予測候補

| 順位 | 予測疾患 | スコア | エビデンス | 備考 |
|------|---------|--------|-----------|------|
| 4 | 若年性パーキンソン病（Hunt 型） | 0.9960 | L5 | 既存適応症に近く機序的に整合するが、試験・文献なし |
| 7 | レビー小体型認知症 | 0.9925 | L5 | α-シヌクレインに関する in vitro 研究 2 編と、間接的な Phase 1 画像試験 1 件のみ。直接の治療エビデンスはなし |
| 10 | 進行性核上性麻痺-大脳皮質基底核症候群 | 0.9904 | L5 | 歩行解析の観察研究のみで、エンタカポンは評価されていない |

その他の予測（Rasmussen 脳炎、脊髄炎、トランスアルドラーゼ欠損症、乳児致死性ミトコンドリアミオパチー、フルクトース-1,6-ビスホスファターゼ欠損症、多小脳回症候群）は、機序的な裏付けがなく、優先度は低いと考えられます。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「承認番号 622498501、取消」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: entacapone prescribing information, Rising Pharma Holdings, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ee02a04a-4b42-4cfa-8d9d-b1459c0ee9fd) |
| 2026-12-01 | 「- 日本では販売されており、6件の販売承認のうち6件が有効です。」→- 日本での件数と状態はクイック概要と日本市販情報の表にあります。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：パーキンソン病（COMT 阻害薬、抗ジスキネジア）→レボドパ・カルビドパ又はレボドパ・ベンセラジド塩酸塩との併用によるパーキンソン病… | 訂正 | [添付文書（効能または効果）：コムタン錠100mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00052766）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00052766)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：パーキンソン病（COMT 阻害薬、抗ジスキネジア）→レボドパ製剤との併用によるパーキンソン病における症状の日内変動（wearing-… | 訂正 | [添付文書（効能または効果）：コムタン錠100mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00052766）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00052766)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 6 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：コムタン

**販売名（規格別）**：エンタカポン錠100mg、コムタン錠100mg

**配合剤（この成分を含む）**：スタレボ配合錠L100、スタレボ配合錠L50
<!-- brand-names:end -->

