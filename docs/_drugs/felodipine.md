---
layout: default
title: Felodipine
parent: モデル予測のみ
nav_order: 131
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
description: "Felodipine：予測新適応症は肺疾患・低酸素に伴う肺高血圧症 (Pulmonary hypertension owing to lung disease and/or…（エビデンスレベル L5）。既存適応症：高血圧症（血圧降下薬・血管拡張薬・カルシウムチャネル遮断薬）"
monitor_inn: "Felodipine"
predicted_indications: ["pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "malignant hypertensive renal disease", "Braddock syndrome", "chronic pulmonary heart disease"]
---

# Felodipine
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **5** 件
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

## フェロジピン：高血圧症から 肺疾患・低酸素に伴う肺高血圧症へ
{: .text-alpha }

## 一言要約

フェロジピンはジヒドロピリジン系のカルシウムチャネル遮断薬で、元々は高血圧症の治療に使用されていました。
TxGNN モデルは**肺疾患・低酸素に伴う肺高血圧症 (Pulmonary hypertension owing to lung disease and/or hypoxia)** に有効である可能性を予測しています。
ただし、関連する臨床試験は **0 件**で、文献 **9 編**はすべて前臨床（in vitro・動物）研究です。肺高血圧症そのものを評価した研究はなく、エビデンスは間接的です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 高血圧症（血圧降下薬・血管拡張薬・カルシウムチャネル遮断薬） |
| 予測新規適応症 | 肺疾患・低酸素に伴う肺高血圧症 (Pulmonary hypertension owing to lung disease and/or hypoxia) |
| TxGNN 予測スコア | 0.9991 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 5 件／全 8 件） |
| 承認番号数 | 8 件（有効 5 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Felodipine の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「フェロジピンはジヒドロピリジン系のカルシウムチャネル拮抗薬（カルシウムチャネル遮断薬）の一つである。フェロジピンはジヒドロピリジン結合部位に対してニトレンジピン及び/又は他のカルシウムチャネル遮断薬と可逆的に競合し、血管平滑筋及び培養ウサギ心房細胞における電位依存性Ca ++ 電流を遮断し、ラット門脈のカリウム誘発性拘縮を遮断する。」英語原文："Felodipine is a member of the dihydropyridine class of calcium channel antagonists (calcium channel blockers). It reversibly competes with nitrendipine and/or other calcium channel blockers for dihydropyridine binding sites, blocks voltage-dependent Ca ++ currents in vascular smooth muscle and cultured rabbit atrial cells, and blocks potassium-induced contracture of the rat portal vein."（[DailyMed: Felopdipine (felodipine) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=129c48eb-29f2-462b-ad8a-b3bf1b193115)、版 2024-08-07、参照日 2026-11-19）。既知の情報によると、フェロジピンは L-type カルシウムチャネルを遮断して血管平滑筋を弛緩させ、末梢血管抵抗を下げる降圧薬です。この血管拡張作用は高血圧症での有効性が確立しており、機序的に肺血管の緊張にも適用できる可能性があります。

肺疾患や低酸素に伴う肺高血圧症では、低酸素による血管収縮とカルシウム過負荷が病態に関与すると考えられます。フェロジピンはこれらを抑える可能性があります。この点は、低酸素・再酸素化モデルでの血管反応や細胞保護作用を調べた前臨床研究と整合します。

ただし、これらの研究は摘出血管、培養細胞、動物を用いた間接的なものです。肺動脈圧や肺高血圧症の臨床転帰を評価した研究は、今回のデータには含まれていません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [8584414](https://pubmed.ncbi.nlm.nih.gov/8584414/) | 1995 | In vitro | Pflugers Archiv | ラット近位尿細管の低酸素障害に対し、フェロジピンがカルシウム非依存的な機序で保護作用を示した |
| [9431863](https://pubmed.ncbi.nlm.nih.gov/9431863/) | 1997 | In vitro | Int J Cardiol | ヒト心房筋の低酸素・再酸素化による機能障害（気絶心筋モデル）に対し、フェロジピンの前処置で保護の可能性を検討 |
| [8394565](https://pubmed.ncbi.nlm.nih.gov/8394565/) | 1993 | In vitro | Pflugers Archiv | 培養近位尿細管細胞で、L 型カルシウムチャネル遮断薬が無酸素時の細胞内カルシウム上昇に及ぼす影響を検討 |
| [8160846](https://pubmed.ncbi.nlm.nih.gov/8160846/) | 1994 | In vitro | Am J Physiol | ラット大動脈で、先行する無酸素曝露が次の無酸素による血管弛緩を減弱させた |
| [3142891](https://pubmed.ncbi.nlm.nih.gov/3142891/) | 1988 | In vitro | J Cereb Blood Flow Metab | イヌ脳動脈の再酸素化・カルシウム誘発収縮に対する血管拡張薬の影響 |
| [9864178](https://pubmed.ncbi.nlm.nih.gov/9864178/) | 1999 | In vitro | Blood | 低酸素・再酸素化後の好中球フリーラジカル産生に対する一酸化窒素の増強作用 |
| [3961832](https://pubmed.ncbi.nlm.nih.gov/3961832/) | 1986 | 動物 | Stroke | ラットで、ジヒドロピリジン系薬が無酸素時の脳血流増加を抑制した |
| [3343292](https://pubmed.ncbi.nlm.nih.gov/3343292/) | 1988 | 動物 | J Cereb Blood Flow Metab | 低酸素ラット大脳皮質で、ニフェジピンとフェロジピンがアデノシン・イノシン放出を抑制した |
| [8110031](https://pubmed.ncbi.nlm.nih.gov/8110031/) | 1993 | 動物 | Arch Int Pharmacodyn Ther | ラットで、カルシウム拮抗薬が受動的回避学習と低酸素による保持障害に及ぼす影響を検討 |

## 日本市販情報

承認には有効なものと薬価基準から削除済みのものがあります（件数はクイック概要を参照）。

<!-- review:begin jp-lic-20261117-felodipine-1 -->

> **確認による訂正（2026-11-17）**：元の記載は「8 件の承認はすべて有効です。」でした。訂正：医薬品マスター（薬価基準収載品目）の 2026-11-12 全件ファイルでは、次の承認が経過措置期間満了などにより薬価基準から削除されています（670407003（廃止年月日 2026-03-31）、622725500（廃止年月日 2026-03-31）、622725600（廃止年月日 2026-03-31））。薬価基準からの削除は承認の取消しを意味するものではなく、承認状況はこのデータでは確認できません。出典：[医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx)。

<!-- review:end jp-lic-20261117-felodipine-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 610407003 | スプレンジール錠２．５ｍｇ | 有効 |
| 610407004 | スプレンジール錠５ｍｇ | 有効 |
| 621671803 | フェロジピン錠５ｍｇ「ＮＩＧ」 | 有効 |
| 621671703 | フェロジピン錠２．５ｍｇ「ＮＩＧ」 | 有効 |
| 622725500 | フェロジピン２．５ｍｇ錠 | 薬価削除（2026-03-31） |

上表はデータ上の 8 件のうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-felodipine-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Felodipine のデータには医薬品コードが 8 件あり、うち有効が 5 件、薬価基準から削除済みが 3 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠２．５ｍｇ | 1 |
| 規格・剤形 | 錠５ｍｇ「ＮＩＧ」 | 1 |
| 規格・剤形 | 錠５ｍｇ | 1 |
| 規格・剤形 | 錠２．５ｍｇ「ＮＩＧ」 | 1 |
| 規格・剤形 | 錠５ｍｇ（選） | 1 |
| 単剤／配合剤 | 単剤 | 5 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 5 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-felodipine-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：計 100 件の相互作用が登録されています。
  - **Major**：ドラセトロン (Dolasetron)
  - **Moderate**（一部）：シメチジン、クラリスロマイシン、アプレピタント、ブプロピオン、アスピリン、モルヒネ、副腎皮質ステロイド（ヒドロコルチゾン、デキサメタゾン、ベタメタゾン、トリアムシノロン、ブデソニド）、SGLT2 阻害薬（カナグリフロジン、ダパグリフロジン、エンパグリフロジン）、硫酸マグネシウム
- **ナレッジグラフ上の禁忌関連疾患**：以下の疾患が関連付けられています。これは添付文書の記載ではなく、ナレッジグラフ（PrimeKG）の関連情報です。
  - 腎疾患、肝疾患、胆嚢疾患
  - 大動脈弁狭窄症、肥大型心筋症、低血圧性疾患
  - 心筋梗塞、冠動脈疾患、動脈硬化症
  - 血管性浮腫、好中球減少症、無顆粒球症

添付文書の警告・禁忌の詳細は今回確認できていないため、添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 肺高血圧症に対する臨床試験はなく、文献もすべて in vitro・動物の間接的な研究です（L4）。TxGNN の予測スコアは高いものの、現時点で臨床開発に進める根拠はありません。
- 日本では有効な承認があり（件数はクイック概要を参照）、市販されています。

<!-- review:begin jp-lic-20261117-felodipine-2 -->

> **確認による訂正（2026-11-17）**：元の記載は「日本では 8 件の承認のうち 8 件が有効で、市販されています。」でした。訂正：医薬品マスター（薬価基準収載品目）の 2026-11-12 全件ファイルでは、次の承認が経過措置期間満了などにより薬価基準から削除されています（670407003（廃止年月日 2026-03-31）、622725500（廃止年月日 2026-03-31）、622725600（廃止年月日 2026-03-31））。薬価基準からの削除は承認の取消しを意味するものではなく、承認状況はこのデータでは確認できません。出典：[医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx)。

<!-- review:end jp-lic-20261117-felodipine-2 -->

**進める場合に必要なもの：**
- 肺高血圧症モデル（低酸素誘発性など）での肺動脈圧・肺血管抵抗に関する直接的な前臨床データ
- 詳細な作用機序データ（MOA）の補充
- 添付文書（PMDA）の警告・禁忌の確認
- 全身性の血管拡張による低血圧、低酸素性肺血管収縮の抑制に伴うガス交換悪化のリスク評価
- 剤形・投与経路の適合性の確認

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-17 | 訂正：承認の件数・状態を医薬品マスターの最新収載状況に合わせました | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx) |
| 2026-11-17 | 訂正：承認の件数・状態を医薬品マスターの最新収載状況に合わせました | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Felopdipine (felodipine) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=129c48eb-29f2-462b-ad8a-b3bf1b193115) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 5 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：スプレンジール

**販売名（規格別）**：スプレンジール錠2.5mg、スプレンジール錠5mg、フェロジピン2.5mg錠、フェロジピン5mg錠、フェロジピン錠2.5mg、フェロジピン錠5mg
<!-- brand-names:end -->

