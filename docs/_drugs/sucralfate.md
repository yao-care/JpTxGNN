---
layout: default
title: Sucralfate
parent: 高エビデンスレベル
nav_order: 287
evidence_level: L2
indication_count: 2
last_modified_at: 2026-12-01
monitor_inn: "Sucralfate"
predicted_indications: ["duodenogastric reflux", "duodenal obstruction"]
description: "Sucralfate：予測新適応症は十二指腸胃逆流 (duodenogastric reflux)（エビデンスレベル L2）。薬価基準の品目：7 件（現在収載 5 件）"
---

# Sucralfate
{: .fs-9 }

エビデンスレベル: **L2** | 予測適応症: **2** 件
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

## Sucralfate: 十二指腸胃逆流 (duodenogastric reflux)
{: .text-alpha }

## 一言要約

スクラルファートは、元々胃潰瘍・十二指腸潰瘍の治療に使用されていた粘膜保護薬（抗ペプシン薬）です。
TxGNN モデルは**十二指腸胃逆流 (duodenogastric reflux)** に有効である可能性を予測しており、この方向性を支持する文献が **10 編**ありますが、登録された臨床試験はありません。小規模なランダム化比較試験（RCT）が 2 件あり、直接的ではあるものの限定的な裏付けにとどまります。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 胃潰瘍、十二指腸潰瘍／急性胃炎、慢性胃炎の急性増悪期の胃粘膜病変（びらん、出血、発赤、浮腫）の改善 |
| 予測新規適応症 | 十二指腸胃逆流 (duodenogastric reflux) |
| TxGNN 予測スコア | 0.9937 |
| エビデンスレベル | L2 |
| 日本市販状況 | 販売中（有効な承認 5 件／全 7 件） |
| 承認番号数 | 7 件（有効 5 件） |
| 推奨決定 | Proceed with Guardrails |

<!-- review:begin jp-lic-20261201n-sucralfate-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（アルサルミン内用液10％）の効能又は効果は「胃潰瘍、十二指腸潰瘍／急性胃炎、慢性胃炎の急性増悪期の胃粘膜病変（びらん、出血、発赤、浮腫）の改善」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：アルサルミン内用液10％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00054923、2024年3月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00054923)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-sucralfate-1 -->

## この予測が妥当である理由

米国 FDA が承認した Sucralfate の添付文書（Prescribing Information）の「Clinical Pharmacology」の項によると（非公式訳）、「スクラルファートが十二指腸潰瘍の治癒を促進する機序は完全には解明されていないが、全身作用ではなく局所作用によりその効果を発揮することが知られている。以下の知見も関連すると考えられる:1.」英語原文："Although the mechanism of sucralfate's ability to accelerate healing of duodenal ulcers remains to be fully defined, it is known that it exerts its effect through a local, rather than systemic, action. The following observations also appear pertinent: 1."（[DailyMed: Sucralfate Oral Suspension (sucralfate) prescribing information, Glenmark Pharmaceuticals Inc., USA](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e595c2a-edd0-43f7-a2db-69553b9557d9)、版 2026-01-06、参照日 2026-11-19）。既知の情報によると、スクラルファートは非全身性の粘膜保護薬で、潰瘍部位に保護バリアを形成します。このため、既存適応症である胃・十二指腸潰瘍での有効性が確立されています。

十二指腸胃逆流は、胆汁を含む十二指腸内容物が胃へ逆流し、粘膜を傷害する病態です。収集した文献では、スクラルファートが胆汁酸を吸着し、傷害粘膜を保護することで、胆汁逆流による胃粘膜障害を軽減しうると考えられています。胃・十二指腸粘膜の保護という既存の作用と同じ方向であり、機序的に適用可能です。

ただし、直接の根拠は小規模 RCT に限られます。逆流そのものを減らす薬ではない点にも注意が必要です。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [3839973](https://pubmed.ncbi.nlm.nih.gov/3839973/) | 1985 | RCT | Am J Med | 胃手術後のアルカリ逆流性胃炎症状を呈する 23 例で、スクラルファート 6 g/日とプラセボを 6 週間比較した二重盲検試験 |
| [12923369](https://pubmed.ncbi.nlm.nih.gov/12923369/) | 2003 | RCT | Eur J Gastroenterol Hepatol | 胆嚢摘出後のアルカリ反応性胃炎で、スクラルファートとラベプラゾールまたは無治療を比較 |
| [1391144](https://pubmed.ncbi.nlm.nih.gov/1391144/) | 1992 | Cohort | Minerva Gastroenterol Dietol | 十二指腸胃逆流性胃炎に伴う消化不良 18 例で、シサプリド（9 例）とスクラルファート 4 g/日（9 例）を 2 か月間比較 |
| [6372664](https://pubmed.ncbi.nlm.nih.gov/6372664/) | 1984 | Review | Annu Rev Med | アルカリ逆流（胆汁）性胃炎・食道炎の病態、診断、治療を概説 |
| [14723838](https://pubmed.ncbi.nlm.nih.gov/14723838/) | 2004 | Review | Curr Treat Options Gastroenterol | 十二指腸胃食道逆流による食道炎の治療。最良の内科治療はプロトンポンプ阻害薬（PPI） |
| [3475771](https://pubmed.ncbi.nlm.nih.gov/3475771/) | 1987 | Review | Scand J Gastroenterol Suppl | 症状・内視鏡所見のある胃炎でスクラルファートとプラセボを半年間比較したランダム化試験 |
| [3616071](https://pubmed.ncbi.nlm.nih.gov/3616071/) | 1987 | Case series | Rev Esp Enferm Apar Dig | 術後胆汁逆流性胃炎 50 例をスクラルファートで治療した評価 |
| [12836018](https://pubmed.ncbi.nlm.nih.gov/12836018/) | 2003 | Case series | Eur J Pediatr | 小児・青年の原発性十二指腸胃逆流 6 例の報告 |
| [10228771](https://pubmed.ncbi.nlm.nih.gov/10228771/) | 1999 | Case series | Hepatogastroenterology | 病的十二指腸胃逆流に対する十二指腸スイッチ手術の適応と成績 |
| [3838414](https://pubmed.ncbi.nlm.nih.gov/3838414/) | 1985 | 記載なし | Am J Gastroenterol | 潰瘍以外でのスクラルファートの使用。胃炎などへの有望性はあるが、未確立でさらなる研究が必要 |

## 日本市販情報

日本では、有効な承認と薬価基準から削除済みの承認があり（件数はクイック概要を参照）、現在販売されています。

<!-- review:begin jp-lic-20261117-sucralfate-1 -->

> **確認による訂正（2026-11-17）**：元の記載は「日本では、7件の承認のうち7件が有効で、現在販売されています。」でした。訂正：医薬品マスター（薬価基準収載品目）の 2026-11-12 全件ファイルでは、次の承認が経過措置期間満了などにより薬価基準から削除されています（622733700（廃止年月日 2026-03-31）、670006833（廃止年月日 2026-03-31））。薬価基準からの削除は承認の取消しを意味するものではなく、承認状況はこのデータでは確認できません。出典：[医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx)。

<!-- review:end jp-lic-20261117-sucralfate-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620441301 | スクラルファート細粒９０％「ツルハラ」 | 有効 |
| 622733700 | スクラルファート１０％液 | 薬価削除（2026-03-31） |
| 620006833 | アルサルミン細粒９０％ | 有効 |
| 670006833 | アルサルミン細粒９０％（選） | 薬価削除（2026-03-31） |
| 620006834 | アルサルミン内用液１０％ | 有効 |

上表はデータ上の 7 件のうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-sucralfate-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Sucralfate のデータには医薬品コードが 7 件あり、うち有効が 5 件、薬価基準から削除済みが 2 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 細粒９０％「ツルハラ」 | 1 |
| 規格・剤形 | 液１０％ | 1 |
| 規格・剤形 | 液１０％（選） | 1 |
| 規格・剤形 | 液１０％「ＮＩＧ」 | 1 |
| 規格・剤形 | 細粒９０％ | 1 |
| 単剤／配合剤 | 単剤 | 5 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 5 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-sucralfate-1 -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連疾患**（添付文書の記載ではなく、モデルの知識グラフに基づく情報）：高血糖、慢性腎臓病、慢性腎不全、末期腎不全
- **薬物相互作用**：計 100 件が報告されています。主なものは次のとおりです。
  - **Major**：ドルテグラビル、ビクテグラビル
  - **Moderate**：ドキシサイクリン、テトラサイクリン、アレンドロン酸、リセドロン酸、イバンドロン酸、ピオグリタゾン、アログリプチン、アルビグルチド、アカルボース、アロプリノール、アスコルビン酸、バロキサビル マルボキシル、カルシフェジオール
  - **Minor**：アセブトロール、アテノロール、ベタキソロール、ビソプロロール、アナグレリド

詳細な警告・禁忌については添付文書を参照してください。

## 結論と次のステップ

**決定：Proceed with Guardrails**

**理由：**
- アルカリ逆流性胃炎を対象とした小規模 RCT が 2 件あり、直接的な支持はありますが、症例数が少なく、年代も古いです。登録された臨床試験もありません。
- 日本には有効な承認があり（件数はクイック概要を参照）、現在市販されています。

<!-- review:begin jp-lic-20261117-sucralfate-2 -->

> **確認による訂正（2026-11-17）**：元の記載は「日本の承認は7件すべてが有効で、現在市販されています。」でした。訂正：医薬品マスター（薬価基準収載品目）の 2026-11-12 全件ファイルでは、次の承認が経過措置期間満了などにより薬価基準から削除されています（622733700（廃止年月日 2026-03-31）、670006833（廃止年月日 2026-03-31））。薬価基準からの削除は承認の取消しを意味するものではなく、承認状況はこのデータでは確認できません。出典：[医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx)。

<!-- review:end jp-lic-20261117-sucralfate-2 -->

**進める場合に必要なもの：**
- 添付文書の警告・禁忌の確認（安全性スクリーニングの前提となる重大なデータ不足）
- 詳細な作用機序データの補充
- 十二指腸胃逆流を対象とした、より大規模で質の高い RCT の計画
- 腎機能低下患者（アルミニウム蓄積の懸念）や相互作用薬を併用する患者に対するモニタリング計画
- 販売再開や剤形確保など、日本での供給体制の確認

---

**補足：他の予測適応症の概要**

| 順位 | 疾患 | スコア | エビデンスレベル | 推奨 |
|------|------|--------|------------------|------|
| 2 | 十二指腸閉塞 | 0.9930 | L5 | Hold |

- 食道炎では、好酸球性食道炎を対象とした早期第 1 相試験（[NCT02353078](https://clinicaltrials.gov/study/NCT02353078)、被験者 3 名、完了）が 1 件あります。
- 活動性消化性潰瘍は既存適応症と重なるため、真の再利用候補ではありません。
- 十二指腸閉塞と C1 インヒビター欠損症は、機序的な裏付けがなくモデル予測のみに基づきます。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-17 | 訂正：承認の件数・状態を医薬品マスターの最新収載状況に合わせました | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx) |
| 2026-11-17 | 訂正：承認の件数・状態を医薬品マスターの最新収載状況に合わせました | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Sucralfate Oral Suspension (sucralfate) prescribing information, Glenmark Pharmaceuticals Inc., USA](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e595c2a-edd0-43f7-a2db-69553b9557d9) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→胃潰瘍、十二指腸潰瘍／急性胃炎、慢性胃炎の急性増悪期の胃粘膜病変（びらん、出血、発赤、浮腫… | 訂正 | [添付文書（効能又は効果）：アルサルミン内用液10％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00054923、2024年3月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00054923)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 5 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：アルサルミン

**販売名（規格別）**：アルサルミン内用液10%、アルサルミン細粒90%、スクラルファート10%液、スクラルファート内用液10%、スクラルファート細粒90%
<!-- brand-names:end -->

