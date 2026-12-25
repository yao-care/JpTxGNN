---
layout: default
title: Verapamil
parent: モデル予測のみ
nav_order: 334
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-01
monitor_inn: "Verapamil"
predicted_indications: ["obsolete bundle branch block", "malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "Braddock syndrome", "periodic paralysis with transient compartment-like syndrome"]
description: "Verapamil：予測新適応症は閉塞性脚ブロック (obsolete bundle branch block)（エビデンスレベル L5）。薬価基準の品目：10 件（現在収載 9 件）"
---

# Verapamil
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **6** 件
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

## Verapamil: 閉塞性脚ブロック (obsolete bundle branch block)
{: .text-alpha }

## 一言要約

ベラパミルはカルシウムチャネル遮断薬で、元々は心房細動・狭心症・心筋梗塞などの治療に使用されていました。
TxGNN モデルは **閉塞性脚ブロック (obsolete bundle branch block)** に有効である可能性を予測していますが、関連する臨床試験・文献は **0 件** で、モデル予測のみの段階です。
なお、上位 10 件の予測の中では、**肺高血圧症（低酸素・肺疾患に伴うもの）** と **不整脈原性右室心筋症** に前臨床・間接的な文献があり、相対的に検討しやすい候補です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 内服：頻脈性不整脈（心房細動・粗動、発作性上室性頻拍）、狭心症、心筋梗塞（急性期を除く）、その他の虚血性心疾患／注射：頻脈性不整脈（発作性上室性頻拍、発作性心房細動、発作性心房粗動） |
| 予測新規適応症 | 閉塞性脚ブロック (obsolete bundle branch block) |
| TxGNN 予測スコア | 0.9962 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 9 件／全 10 件） |
| 承認番号数 | 10 件（有効 9 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-verapamil-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（ワソラン錠40mg、ワソラン静注5mg）の効能又は効果は「内服：頻脈性不整脈（心房細動・粗動、発作性上室性頻拍）、狭心症、心筋梗塞（急性期を除く）、その他の虚血性心疾患／注射：頻脈性不整脈（発作性上室性頻拍、発作性心房細動、発作性心房粗動）」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ワソラン錠40mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00052429、2025年2月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00052429)；[添付文書（効能又は効果）：ワソラン静注5mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00053077、2025年2月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00053077)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-verapamil-1 -->

## この予測が妥当である理由

米国 FDA が承認した Verapamil の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「狭心症：抗狭心症薬としてのベラパミル塩酸塩の正確な作用機序は完全には解明されていないが、以下の2つの機序が含まれる。1. 冠動脈攣縮の弛緩及び予防：ベラパミル塩酸塩は、正常領域及び虚血領域のいずれにおいても主要な冠動脈及び冠細動脈を拡張し、自然発生性又はエルゴノビン誘発性のいずれの冠動脈攣縮に対しても強力な抑制作用を示す。」英語原文："Angina: The precise mechanism of action of verapamil hydrochloride as an antianginal agent remains to be fully determined, but includes the following two mechanisms: 1. Relaxation and prevention of coronary artery spasm: Verapamil hydrochloride dilates the main coronary arteries and coronary arterioles, both in normal and ischemic regions, and is a potent inhibitor of coronary artery spasm, whether spontaneous or ergonovine-induced."（[DailyMed: verapamil hydrochloride prescribing information, Preferred Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c7a54ee0-80c0-4c7e-a6a3-cb60142f860c)、版 2026-10-30、参照日 2026-11-19）。既知の情報によると、ベラパミルは L 型カルシウムチャネルを遮断し、房室結節の伝導を遅らせる薬剤です。この作用により、心房細動などの上室性不整脈、狭心症で有効性が示されてきました。

ただし、脚ブロックは房室結節より下位の伝導系の障害です。ベラパミルにこれを改善する機序的根拠は見当たらず、むしろ伝導障害を悪化させるおそれがあります。この予測はモデルのスコアのみに基づいており、機序的な裏付けは弱いと判断します。

## 他の予測候補（参考）

| 予測疾患 | スコア | エビデンスレベル | 所見 |
|------|------|------|------|
| 悪性高血圧性腎疾患 | 0.9927 | L5 | 降圧作用による腎血管保護は理論上あり得るが、エビデンスなし |
| 原因不明の多因子性肺高血圧症 | 0.9926 | L5 | 肺動脈平滑筋の弛緩は理論上あり得るが、エビデンスなし |
| 肺疾患・低酸素に伴う肺高血圧症 | 0.9926 | L5 | 血管・低酸素の前臨床研究あり。右心不全悪化のリスクに注意 |
| Braddock 症候群 | 0.9915 | L5 | 機序的関連を確立できず |
| 一過性コンパートメント様症候群を伴う周期性麻痺 | 0.9908 | L5 | 支持エビデンスなし |

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

予測 1 位（閉塞性脚ブロック）に関する文献はありません。以下は、エビデンスがある上位候補の文献です。

**肺疾患・低酸素に伴う肺高血圧症**

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [1353873](https://pubmed.ncbi.nlm.nih.gov/1353873/) | 1992 | Review | Pathologie-biologie | 片頭痛予防でのベラパミル等の有効性は確立されていないとするレビュー |
| [9440591](https://pubmed.ncbi.nlm.nih.gov/9440591/) | 1998 | Review | Chest | COPD に多い多源性心房頻拍の治療に関するレビュー |
| [24977753](https://pubmed.ncbi.nlm.nih.gov/24977753/) | 2014 | Animal | J Trauma Acute Care Surg | 低酸素・再酸素化後の腸モデルでベラパミルが細胞骨格機能を保護 |
| [21962069](https://pubmed.ncbi.nlm.nih.gov/21962069/) | 2011 | Animal | High Alt Med Biol | 長期低酸素後のヒツジ肺動脈で L 型 Ca チャネルを介する収縮を検討 |
| [6452122](https://pubmed.ncbi.nlm.nih.gov/6452122/) | 1980 | 動物（ラット） | Basic Res Cardiol | ベラパミルが低酸素誘発性の心肥大を抑制 |
| [9768801](https://pubmed.ncbi.nlm.nih.gov/9768801/) | 1998 | Animal | Anesth Analg | ケタミンの肺血管拡張に L 型 Ca チャネルが部分的に関与 |

**不整脈原性右室心筋症**

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [24827485](https://pubmed.ncbi.nlm.nih.gov/24827485/) | 2014 | Case report | Internal Medicine | 左室緻密化障害患者のベラパミル感受性脚枝心室頻拍 |
| [7884360](https://pubmed.ncbi.nlm.nih.gov/7884360/) | 1994 | Cohort | J Electrocardiol | ベラパミル感受性左室頻拍等の加算平均心電図の解析 |
| [8846953](https://pubmed.ncbi.nlm.nih.gov/8846953/) | 1995 | Review | Harefuah | 不整脈原性右室異形成の症例と概説 |
| [15475817](https://pubmed.ncbi.nlm.nih.gov/15475817/) | 2004 | Review | AACN Clin Issues | 特発性心室頻拍の診断と治療 |

**悪性腎血管性高血圧**

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [22147655](https://pubmed.ncbi.nlm.nih.gov/22147655/) | 2012 | Review | Horm Metab Res | アルドステロン/レニン比に影響する因子。ベラパミルの治療評価ではない |

いずれもベラパミルを予測疾患の治療として直接評価した研究ではありません。

## 日本市販情報

主なもの：

<!-- review:begin jp-lic-20261106-verapamil-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「現在有効な承認はなく、10 件すべてが取消済みです。主なもの：」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-verapamil-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620004629 | ワソラン錠４０ｍｇ | 有効 |
| 620309102 | ベラパミル塩酸塩錠４０ｍｇ「ツルハラ」 | 有効 |
| 622750600 | ベラパミル塩酸塩０．２５％２ｍＬ注射液 | 薬価削除（2026-03-31） |
| 620005243 | ワソラン静注５ｍｇ ０．２５％２ｍＬ | 有効 |
| 620007085 | ベラパミル塩酸塩錠４０ｍｇ「タイヨー」 | 有効 |

上表はデータ上の 10 件のうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-verapamil-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Verapamil のデータには医薬品コードが 10 件あり、うち有効が 9 件、薬価基準から削除済みが 1 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠４０ｍｇ | 1 |
| 規格・剤形 | 錠４０ｍｇ「ツルハラ」 | 1 |
| 規格・剤形 | 注５ｍｇ「ＮＩＧ」 ０．２５％２ｍＬ | 1 |
| 規格・剤形 | 錠４０ｍｇ（選） | 1 |
| 規格・剤形 | 注５ｍｇ ０．２５％２ｍＬ | 1 |
| 規格・剤形 | 錠 | 1 |
| 規格・剤形 | 錠４０ｍｇ「タイヨー」 | 1 |
| 規格・剤形 | 注５ｍｇ ０．２５％２ｍＬ（選） | 1 |
| 規格・剤形 | ほか 1 種類 | 1 |
| 単剤／配合剤 | 単剤 | 9 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 9 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-verapamil-1 -->

## 安全性に関する考慮事項

- **禁忌（モデルが学習した関連疾患に基づくもので、添付文書の記載ではありません）**：房室ブロック、心不全、大動脈弁狭窄、肥大型心筋症、低血圧性疾患、心室頻拍、腎疾患、肝疾患、好中球減少、無顆粒球症、重症筋無力症、血管性浮腫など。特に**房室ブロックや伝導障害のある患者**は、予測 1 位の脚ブロックと関連し、悪化の懸念があります。
- **薬物相互作用**（計 100 件中、一部を抜粋）：
  - 重大 (Major)：ロペラミド
  - 中等度 (Moderate)：クラリスロマイシン、シメチジン、アプレピタント、ブプロピオン、メトホルミン、アスピリン、カナグリフロジン、ステロイド類（ヒドロコルチゾン、デキサメタゾン、ベタメタゾン、トリアムシノロン、ブデソニド）、カルシウム製剤
  - 軽微 (Minor)：モルヒネ

添付文書の警告・禁忌は未取得のため、正式な安全性評価には添付文書の確認が必要です。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 予測 1 位の閉塞性脚ブロックには臨床試験も文献もなく、機序的にも支持されず、ベラパミルが伝導障害を悪化させる懸念があります。

<!-- review:begin jp-lic-20261106-verapamil-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「予測 1 位の閉塞性脚ブロックには臨床試験も文献もなく、機序的にも支持されず、ベラパミルが伝導障害を悪化させる懸念があります。／日本では現在有効な承認がなく、添付文書の安全性情報も未取得のため、先に進める根拠が不足しています。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-verapamil-2 -->

**進める場合に必要なもの：**
- PMDA 添付文書の警告・禁忌情報の取得（安全性スクリーニングの前提）
- DrugBank からの詳細な作用機序データの取得
- 肺高血圧症（低酸素・肺疾患に伴うもの）や不整脈原性右室心筋症を優先候補とする再評価（L4 のため研究課題として検討可）
- 房室ブロック・心不全など伝導障害や心機能低下のある集団に対するリスク評価

<!-- review:begin jp-lic-20261106-verapamil-3 -->

> **確認による訂正（2026-11-06）**：元の記載は「房室ブロック・心不全など伝導障害や心機能低下のある集団に対するリスク評価／日本での承認取消の経緯の確認と、投与経路・剤形の適合性評価」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-verapamil-3 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「現在有効な承認はなく、10 件すべてが取消済みです」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「日本では現在有効な承認がなく、添付文書の安全性情報も未取得のため、先に進める根拠が不足しています」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「日本での承認取消の経緯の確認と、投与経路・剤形の適合性評価」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: verapamil hydrochloride prescribing information, Preferred Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c7a54ee0-80c0-4c7e-a6a3-cb60142f860c) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→内服：頻脈性不整脈（心房細動・粗動、発作性上室性頻拍）、狭心症、心筋梗塞（急性期を除く）、… | 訂正 | [添付文書（効能又は効果）：ワソラン錠40mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00052429、2025年2月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00052429)；[添付文書（効能又は効果）：ワソラン静注5mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00053077、2025年2月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00053077)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 9 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**販売名（規格別）**：ベラパミル塩酸塩0.25%2mL注射液、ベラパミル塩酸塩40mg錠、ベラパミル塩酸塩錠40mg、ベラパミル塩酸塩静注5mg 0.25%2mL、ワソラン錠40mg、ワソラン静注5mg 0.25%2mL
<!-- brand-names:end -->

