---
layout: default
title: Amantadine
parent: モデル予測のみ
nav_order: 22
evidence_level: L5
indication_count: 4
monitor_inn: "Amantadine"
predicted_indications: ["Rasmussen subacute encephalitis", "transaldolase deficiency", "myelitis", "PLA2G6-associated neurodegeneration"]
last_modified_at: 2026-11-24
description: "Amantadine：予測新適応症はRasmussen 亜急性脳炎 (Rasmussen subacute encephalitis)（エビデンスレベル L5）。既存適応症：パーキンソン症候群、A型インフルエンザウイルス感染症"
---

# Amantadine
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

## アマンタジン：パーキンソン症候群・A型インフルエンザから Rasmussen 亜急性脳炎へ
{: .text-alpha }

## 一言要約

アマンタジンは、元々パーキンソン症候群と A 型インフルエンザウイルス感染症の治療に使われていた薬です。
TxGNN モデルは **Rasmussen 亜急性脳炎 (Rasmussen subacute encephalitis)** に有効である可能性を予測していますが、関連する臨床試験も文献もなく、**モデル予測のみ**の段階です。
なお、予測順位 3 位の脊髄炎 (myelitis) には、ポリオ後症候群の疲労に関する文献 8 編があり、参考情報として末尾に記載しました。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | パーキンソン症候群、A型インフルエンザウイルス感染症 |
| 予測新規適応症 | Rasmussen 亜急性脳炎 (Rasmussen subacute encephalitis) |
| TxGNN 予測スコア | 0.9948 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 18 件／全 19 件） |
| 承認番号数 | 19 件（有効 18 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Amantadine の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「パーキンソン病患者におけるジスキネジアの治療、またはパーキンソン病患者で「オフ」エピソードを呈する患者に対するレボドパ/カルビドパとの併用療法において、アマンタジンが有効性を発揮する機序は不明である。アマンタジンはNMDA受容体の弱い不競合的拮抗薬である。」英語原文："The mechanism by which amantadine exerts efficacy in the treatment of dyskinesia in patients with Parkinson's disease or as adjunctive treatment to levodopa/carbidopa in patients with Parkinson's disease experiencing 'off' episodes is unknown. Amantadine is a weak uncompetitive antagonist of the NMDA receptor."（[DailyMed: Gocovri (amantadine) prescribing information, Adamas Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=82ff865f-78f3-4c94-b6a9-727a54944b28)、版 2026-10-05、参照日 2026-11-19）。既知の情報によると、アマンタジンは NMDA 受容体拮抗作用、ドパミン作動性の調節作用、M2 チャネル阻害作用を持つ薬剤です。パーキンソン症候群と A 型インフルエンザでの使用実績があります。

Rasmussen 脳炎では、グルタミン酸による興奮毒性が病態に関与すると考えられています。アマンタジンの NMDA 拮抗作用が、理論上はこの興奮毒性を弱める可能性があります。ただし、これは推測の域を出ません。臨床・文献の裏付けはなく、根拠は TxGNN の予測のみです。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

Rasmussen 亜急性脳炎に関する文献は、現在ありません。

## 日本市販情報

販売承認には有効なものと薬価基準から削除済みのものがあります（件数はクイック概要を参照）。

<!-- review:begin jp-lic-20261117-amantadine-1 -->

> **確認による訂正（2026-11-17）**：元の記載は「販売承認 19 件はすべて有効です。」でした。訂正：医薬品マスター（薬価基準収載品目）の 2026-11-12 全件ファイルでは、次の承認が経過措置期間満了などにより薬価基準から削除されています（671240079（廃止年月日 2026-03-31））。薬価基準からの削除は承認の取消しを意味するものではなく、承認状況はこのデータでは確認できません。出典：[医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx)。

<!-- review:end jp-lic-20261117-amantadine-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 611240080 | シンメトレル錠５０ｍｇ | 有効 |
| 611240079 | シンメトレル錠１００ｍｇ | 有効 |
| 620117103 | アマンタジン塩酸塩錠５０ｍｇ「サワイ」 | 有効 |
| 620117413 | アマンタジン塩酸塩錠１００ｍｇ「日医工」 | 有効 |
| 620116802 | アマンタジン塩酸塩細粒１０％「サワイ」 | 有効 |

上表はデータ上の 19 件のうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-amantadine-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Amantadine のデータには医薬品コードが 19 件あり、うち有効が 18 件、薬価基準から削除済みが 1 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠 | 2 |
| 規格・剤形 | 錠１００ｍｇ「日医工」 | 1 |
| 規格・剤形 | 錠５０ｍｇ「サワイ」 | 1 |
| 規格・剤形 | 錠１００ｍｇ「ツルハラ」 | 1 |
| 規格・剤形 | 錠５０ｍｇ「ＺＥ」 | 1 |
| 規格・剤形 | 錠５０ｍｇ「杏林」 | 1 |
| 規格・剤形 | 錠５０ｍｇ「日医工」 | 1 |
| 規格・剤形 | 錠５０ｍｇ「ツルハラ」 | 1 |
| 規格・剤形 | ほか 9 種類 | 9 |
| 単剤／配合剤 | 単剤 | 18 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 18 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-amantadine-1 -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連疾患**（添付文書の記載ではなく、TxGNN の知識グラフに基づく）：多系統萎縮症、体位性頻脈症候群、起立性低血圧、てんかん、腎疾患、うっ血性心不全、精神病性障害、統合失調症様障害、統合失調感情障害、精神障害、悪性黒色腫、閉塞隅角緑内障、物質関連障害、アトピー性皮膚炎、皮膚炎 など。
- **薬物相互作用**：計 93 件が報告されています。
  - 重要度が高いもの（Major）：ブプロピオン。
  - 中等度（Moderate）のもの：抗コリン薬（アトロピン、スコポラミン、ジシクロミン、グリコピロニウム、トロスピウムなど）、メトクロプラミド、腸管洗浄剤（ポリエチレングリコール、ピコスルファート、硫酸ナトリウム）。

添付文書の警告・禁忌は今回のデータで確認できていません。詳細は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
Rasmussen 亜急性脳炎については、臨床試験も文献もなく、根拠は TxGNN の予測のみ (L5) です。日本での件数と状態はクイック概要と日本市販情報の表にあります。既存の製品情報を踏まえた確認が必要です。

<!-- review:begin jp-lic-20261201s-amantadine-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では現在販売されており（有効な販売承認 18 件）、既存の製品情報を踏まえた確認が必要です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-amantadine-1 -->

**進める場合に必要なもの：**
- 添付文書（警告・禁忌）の取得と安全性評価
- 作用機序データ（MOA）の補充
- Rasmussen 脳炎に対する前臨床研究または症例報告の調査
- 日本での供給・承認状況の再確認（有効な承認あり、件数はクイック概要を参照）

<!-- review:begin jp-lic-20261117-amantadine-2 -->

> **確認による訂正（2026-11-17）**：元の記載は「日本での供給・承認状況の再確認（現在は有効な承認 19 件あり）」でした。訂正：医薬品マスター（薬価基準収載品目）の 2026-11-12 全件ファイルでは、次の承認が経過措置期間満了などにより薬価基準から削除されています（671240079（廃止年月日 2026-03-31））。薬価基準からの削除は承認の取消しを意味するものではなく、承認状況はこのデータでは確認できません。出典：[医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx)。

<!-- review:end jp-lic-20261117-amantadine-2 -->

### 参考：他の予測候補

| 順位 | 予測疾患 | スコア | エビデンスレベル | 推奨 | 補足 |
|------|---------|--------|----------------|------|------|
| 2 | 転写アルドラーゼ欠損症 (transaldolase deficiency) | 0.9927 | L5 | Hold | 機序的な関連は見当たらず、根拠は予測のみ |
| 3 | 脊髄炎 (myelitis) | 0.9924 | L5 | Research Question | ポリオ後症候群の疲労に関する文献あり。急性・炎症性脊髄炎への直接の根拠ではない |
| 4 | PLA2G6 関連神経変性症 | 0.9923 | L5 | Research Question | 関連疾患 PKAN の歩行障害に対する症例集積のみ |

脊髄炎の主な文献は次のとおりです。

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [7611638](https://pubmed.ncbi.nlm.nih.gov/7611638/) | 1995 | RCT | Ann N Y Acad Sci | ポリオ後症候群の疲労に対するアマンタジンの二重盲検プラセボ対照試験（23 例が 6 週間の治療を完了） |
| [25984923](https://pubmed.ncbi.nlm.nih.gov/25984923/) | 2015 | Meta-analysis | Cochrane Database Syst Rev | ポリオ後症候群の治療のレビュー（薬物療法の有効性は未確立） |
| [21328301](https://pubmed.ncbi.nlm.nih.gov/21328301/) | 2011 | Meta-analysis | Cochrane Database Syst Rev | 同上の初版 |
| [16879288](https://pubmed.ncbi.nlm.nih.gov/16879288/) | 2006 | Review | Eur J Neurol | ポリオ後症候群の診断・管理に関する EFNS ガイドライン |
| [2039376](https://pubmed.ncbi.nlm.nih.gov/2039376/) | 1991 | Case series | Arch Neurol | アマンタジンによるポリオ後疲労の治療 |

PLA2G6 関連神経変性症については、[31366412](https://pubmed.ncbi.nlm.nih.gov/31366412/)（2019 年、Case series、Can J Neurol Sci）が PKAN の歩行障害に対するアマンタジンを報告しています。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-17 | 訂正：承認の件数・状態を医薬品マスターの最新収載状況に合わせました | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx) |
| 2026-11-17 | 訂正：承認の件数・状態を医薬品マスターの最新収載状況に合わせました | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Gocovri (amantadine) prescribing information, Adamas Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=82ff865f-78f3-4c94-b6a9-727a54944b28) |
| 2026-12-01 | 「日本では現在販売されており（有効な販売承認 18 件）、既存の製品情報を踏ま…」→日本での件数と状態はクイック概要と日本市販情報の表にあります。既存の製品情報を踏まえた確認が必要… | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 18 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：シンメトレル

**販売名（規格別）**：アマンタジン塩酸塩10%細粒、アマンタジン塩酸塩100mg錠、アマンタジン塩酸塩50mg錠、アマンタジン塩酸塩細粒10%、アマンタジン塩酸塩錠100mg、アマンタジン塩酸塩錠50mg、シンメトレル錠100mg、シンメトレル錠50mg
<!-- brand-names:end -->

