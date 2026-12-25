---
layout: default
title: Selegiline
parent: モデル予測のみ
nav_order: 277
evidence_level: L5
indication_count: 4
monitor_inn: "Selegiline"
predicted_indications: ["polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "schizophrenia", "congenital disorder of glycosylation with defective fucosylation", "retinal dystrophy with or without extraocular anomalies"]
last_modified_at: 2026-12-01
description: "Selegiline：予測新適応症はPolymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis（エビデンスレベル L5）。薬価基準の品目：4 件（現在収載 4 件）"
---

# Selegiline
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

## Selegiline: Polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis
{: .text-alpha }

## 一言要約

セレギリンは選択的 MAO-B 阻害薬で、元々パーキンソン病の治療に使用されていました。
TxGNN モデルが最上位に挙げた予測は希少な先天性脳奇形ですが、裏付けとなる研究はありません。本レポートでは、エビデンスが最も充実している **統合失調症 (Schizophrenia)**（予測順位 2 位）を主な評価対象としました。
この方向性については **1 件の臨床試験**（完了、早期 Phase 1）と、陰性症状に対する上乗せ療法を扱った RCT を含む**約 20 編の文献**があります。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | パーキンソン病（レボドパ含有製剤を併用する場合：Yahr重症度ステージI〜IV、併用しない場合：Yahr重症度ステージI〜III） |
| 予測新規適応症 | Polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis |
| TxGNN 予測スコア | 0.9915 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 4 件／全 4 件） |
| 承認番号数 | 4 件（有効 4 件） |
| 推奨決定 | Proceed with Guardrails |

<!-- review:begin jp-lic-20261201n-selegiline-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（エフピーOD錠2.5）の効能又は効果は「パーキンソン病（レボドパ含有製剤を併用する場合：Yahr重症度ステージI〜IV、併用しない場合：Yahr重症度ステージI〜III）」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：エフピーOD錠2.5（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00053454、2024年2月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00053454)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-selegiline-1 -->

## この予測が妥当である理由

米国 FDA が承認した Selegiline の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「セレギリンは、中枢神経系及び末梢組織においてカテコールアミン及びセロトニンの代謝的分解を調節するモノアミン酸化酵素(MAO)の不可逆的阻害薬である。推奨用量において、セレギリンは脳内の主要な分子種であるMAO B型(MAO-B)に選択的である。」英語原文："Selegiline is an irreversible inhibitor of monoamine oxidase (MAO), which regulates the metabolic degradation of catecholamines and serotonin in the central nervous system and peripheral tissues. At recommended doses, selegiline is selective for MAO type B (MAO-B), the major form in the brain."（[DailyMed: Zelapar (selegiline hydrochloride) prescribing information, Bausch Health US, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=380d7717-2a79-42f3-a712-efe5e7696ba0)、版 2021-06-01、参照日 2026-11-19）。ただし予測の根拠として、セレギリンは MAO-B を不可逆的に阻害してドパミンの利用可能性を高めることが知られています。

統合失調症の陰性症状は、前頭前野のドパミン機能低下と関連すると考えられています。パーキンソン病でドパミン系を補う作用が、抗精神病薬への上乗せ療法として陰性症状の改善に結びつく可能性があります。

ただし、高用量では MAO-A も阻害するため、抗精神病薬との併用では相互作用や精神症状の悪化に注意が必要です。また、先行研究の結果は一貫していません。

なお、1 位の多小脳回症、3 位の糖鎖修飾異常症、4 位の網膜ジストロフィーについては、MAO-B 阻害との機序的な関連が確認できず、モデルスコアに依拠した予測にとどまります。

## 臨床試験エビデンス

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT00456976](https://clinicaltrials.gov/study/NCT00456976) | Early Phase 1 | 完了 | 70 | 慢性統合失調症の入院患者で、抗精神病薬へのセレギリン上乗せによる陰性症状の改善をプラセボと比較する無作為化試験 |

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [17972359](https://pubmed.ncbi.nlm.nih.gov/17972359/) | 2008 | RCT | Human Psychopharmacology | リスペリドンへのセレギリン上乗せを、陰性症状が顕著な慢性統合失調症で 8 週間の二重盲検で検証 |
| [15677608](https://pubmed.ncbi.nlm.nih.gov/15677608/) | 2005 | RCT | Am J Psychiatry | 陰性症状のある外来患者での、抗精神病薬へのセレギリン上乗せの二重盲検多施設試験 |
| [10587287](https://pubmed.ncbi.nlm.nih.gov/10587287/) | 1999 | RCT | J Clin Psychopharmacol | 陰性症状が主体の安定期患者 16 名での、デプレニル上乗せの二重盲検対照試験 |
| [8102552](https://pubmed.ncbi.nlm.nih.gov/8102552/) | 1993 | RCT | Biol Psychiatry | 遅発性ジスキネジア患者 33 名に対するセレギリン 10 mg/日とプラセボの比較 |
| [37087864](https://pubmed.ncbi.nlm.nih.gov/37087864/) | 2023 | Meta-analysis | Eur Neuropsychopharmacol | 経口・経皮製剤のセレギリンの精神疾患横断での有効性と安全性を評価 |
| [17405823](https://pubmed.ncbi.nlm.nih.gov/17405823/) | 2007 | Review | Ann Pharmacother | 統合失調症の陰性症状に対するセレギリンの役割を評価 |
| [16930948](https://pubmed.ncbi.nlm.nih.gov/16930948/) | 2006 | Systematic review | Schizophr Res | 統合失調症の原発性陰性症状に対する薬物治療のシステマティックレビュー |
| [8627275](https://pubmed.ncbi.nlm.nih.gov/8627275/) | 1996 | パイロット研究 | J Nerv Ment Dis | 低用量セレギリン（5 mg 1日2回）上乗せの非盲検試験。ドパミンの役割を検討 |
| [26848926](https://pubmed.ncbi.nlm.nih.gov/26848926/) | 2016 | Meta-analysis | Cochrane Database Syst Rev | 統合失調症に対する抗酸化療法 |
| [29552749](https://pubmed.ncbi.nlm.nih.gov/29552749/) | 2018 | Meta-analysis | Cochrane Database Syst Rev | 抗精神病薬誘発性遅発性ジスキネジアに対するその他の治療 |

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620005364 | エフピーＯＤ錠２．５ ２．５ｍｇ | 有効 |
| 620005511 | セレギリン塩酸塩錠２．５ｍｇ「タイヨー」 | 有効 |
| 622711300 | セレギリン塩酸塩２．５ｍｇ錠 | 有効 |
| 620003975 | セレギリン塩酸塩錠２．５ｍｇ「アメル」 | 有効 |

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-selegiline-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Selegiline のデータには医薬品コードが 4 件あり、うち有効が 4 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠２．５ ２．５ｍｇ | 1 |
| 規格・剤形 | 錠２．５ｍｇ「タイヨー」 | 1 |
| 規格・剤形 | 錠 | 1 |
| 規格・剤形 | 錠２．５ｍｇ「アメル」 | 1 |
| 単剤／配合剤 | 単剤 | 4 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 4 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-selegiline-1 -->

## 安全性に関する考慮事項

- **禁忌（疾患）**：知識グラフ上の禁忌関連として、多系統萎縮症、起立性低血圧、体位性頻脈症候群、腎疾患、肝疾患、胆嚢疾患、双極性障害、精神病性障害、統合失調症様障害、統合失調感情障害、褐色細胞腫、傍神経節腫、悪性黒色腫、心臓伝導障害、心停止、遅発性ジスキネジアなどが挙がっています。統合失調症を含む精神病性障害が関連疾患に含まれている点は、新規適応を検討する上で特に重要です。
- **薬物相互作用**（100 件を検出、主なもの）：
  - 重大 (Major)：イソメテプテン、ブプロピオン、ジエチルプロピオン、フェンテルミン、デクスフェンフルラミン
  - 中等度 (Moderate)：エピネフリン、メトクロプラミド、スルホニルウレア系（クロルプロパミド、グリメピリド など）、グリニド系（レパグリニド、ナテグリニド）、各種インスリン製剤

詳細な警告・禁忌については添付文書を参照してください。

## 結論と次のステップ

**決定：Proceed with Guardrails**（統合失調症の陰性症状に対する上乗せ療法について。他の 3 つの予測疾患は Hold）

**理由：**
- 統合失調症の陰性症状について、複数の RCT と完了した臨床試験があり、機序も説明可能です。一方で結果は一貫せず、試験はいずれも小規模で、臨床試験は早期 Phase 1 のため、確証的なエビデンスとは言えません。
- 多小脳回症、糖鎖修飾異常症、網膜ジストロフィーは、臨床エビデンスも機序的根拠もなく、Hold が妥当です。

**進める場合に必要なもの：**
- 添付文書の警告・禁忌の確認（現在データなし。安全性評価を進める上で必須）
- 詳細な作用機序（MOA）データの補充
- 精神病性障害が禁忌関連に挙がっている点の精査と、抗精神病薬との併用時の相互作用モニタリング計画
- 検証的な Phase 2/3 試験（用量、MAO-A 阻害が生じる高用量での安全性を含む）

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Zelapar (selegiline hydrochloride) prescribing information, Bausch Health US, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=380d7717-2a79-42f3-a712-efe5e7696ba0) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→パーキンソン病（レボドパ含有製剤を併用する場合：Yahr重症度ステージI〜IV、併用しない… | 訂正 | [添付文書（効能又は効果）：エフピーOD錠2.5（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00053454、2024年2月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00053454)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 4 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：エフピー

**販売名（規格別）**：エフピーOD錠2.5 2.5mg、セレギリン塩酸塩2.5mg錠、セレギリン塩酸塩錠2.5mg
<!-- brand-names:end -->

