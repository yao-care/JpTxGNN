---
layout: default
title: Bosentan
parent: 中エビデンスレベル
nav_order: 49
evidence_level: L4
indication_count: 8
last_modified_at: 2026-12-01
description: "Bosentan：予測新適応症は関節リウマチ (Rheumatoid Arthritis)（エビデンスレベル L4）。既存適応症：肺動脈性肺高血圧症、全身性強皮症における手指潰瘍の発症抑制"
monitor_inn: "bosentan"
predicted_indications: ["rheumatoid arthritis", "brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "pseudoxanthoma elasticum, forme fruste", "kyphoscoliotic heart disease", "elastoma", "gout", "hypertrichosis (disease)"]
---

# Bosentan
{: .fs-9 }

エビデンスレベル: **L4** | 予測適応症: **8** 件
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

## ボセンタン：肺動脈性肺高血圧症・全身性強皮症から関節リウマチへ
{: .text-alpha }

## 一言要約

ボセンタンはエンドセリン受容体拮抗薬で、元々肺動脈性肺高血圧症と全身性強皮症の治療に使用されていました。
TxGNN モデルは**関節リウマチ (Rheumatoid Arthritis)** に有効である可能性を予測していますが、臨床試験の登録はなく、裏付けとなるのはマウスの関節炎モデルなどの前臨床研究が中心です。
なお、スコア上位の予測のうち「限局性全身性強皮症」は既存適応症と重なるため、真の再利用例ではありません。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 肺動脈性肺高血圧症、全身性強皮症における手指潰瘍の発症抑制（手指潰瘍を現在有している、または既往歴のある場合に限る） |
| 予測新規適応症 | 関節リウマチ (Rheumatoid Arthritis) |
| TxGNN 予測スコア | 0.9980 |
| エビデンスレベル | L4 |
| 日本市販状況 | 販売中（有効な承認 9 件／全 10 件） |
| 承認番号数 | 10 件（有効 9 件） |
| 推奨決定 | Hold（研究課題として継続） |

<!-- review:begin jp-lic-20261201o-bosentan-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／肺動脈性肺高血圧症、全身性強皮症（血圧降下薬、エンドセリン受容体拮抗薬）」でした。訂正：添付文書（トラクリア錠62.5mg、トラクリア小児用分散錠32mg）の効能・効果は「肺動脈性肺高血圧症、全身性強皮症における手指潰瘍の発症抑制（手指潰瘍を現在有している、または既往歴のある場合に限る）」です。「肺動脈性肺高血圧症、全身性強皮症（血圧降下薬、エンドセリン受容体拮抗薬）」は効能・効果の一部しか載せていないか、薬効分類名を含んでいます（2026-12-01 確認）。出典：[添付文書（効能または効果）：トラクリア錠62.5mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00050615）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00050615)；[添付文書（効能または効果）：トラクリア小児用分散錠32mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00066052）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00066052)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-bosentan-1 -->

## この予測が妥当である理由

米国 FDA が承認した Bosentan の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「ボセンタンはエンドセリン受容体ET A及びET Bの特異的かつ競合的拮抗薬である。ボセンタンはET B受容体よりもET A受容体に対してわずかに高い親和性を有する。エンドセリン二重遮断の臨床的影響は不明である。」英語原文："Bosentan is a specific and competitive antagonist at endothelin receptor types ET A and ET B. Bosentan has a slightly higher affinity for ET A receptors than for ET B receptors. The clinical impact of dual endothelin blockage is unknown."（[DailyMed: Tracleer (bosentan) prescribing information, Actelion Pharmaceuticals US, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=749e42fb-2fe0-45dd-9268-b43bb3f4081c)、版 2025-11-17、参照日 2026-11-19）。既知の情報によると、ボセンタンはエンドセリン ET-A/ET-B 受容体の二重拮抗薬で、肺動脈性肺高血圧症と全身性強皮症で使用されてきました。

関節リウマチでは、エンドセリン-1 が滑膜の炎症や血管障害に関与すると考えられています。マウスのコラーゲン誘発関節炎モデルでは、ボセンタンが TNF-α を介した炎症と関節の痛覚過敏を軽減しました。また、ザイモサン誘発関節炎モデルでも、エンドセリン受容体の遮断により好中球の集積や浮腫が抑えられています。

ただし、これらはいずれも動物実験の結果で、ヒトの関節リウマチに対する有効性データはありません。既存適応症である全身性強皮症は自己免疫・血管疾患であり、炎症性結合組織疾患という点で関節リウマチと共通性があるため、機序的に検討する余地はあります。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [22249931](https://pubmed.ncbi.nlm.nih.gov/22249931/) | 2012 | 動物実験 | Inflamm Res | ボセンタンがマウスのコラーゲン誘発関節炎を改善。TNF-α がエンドセリン系遺伝子の誘導に関与 |
| [18515326](https://pubmed.ncbi.nlm.nih.gov/18515326/) | 2008 | 動物実験 | J Leukoc Biol | ザイモサン誘発関節炎でエンドセリンが好中球集積と浮腫に関与 |
| [16766656](https://pubmed.ncbi.nlm.nih.gov/16766656/) | 2006 | 動物実験 | PNAS | IL-15 による痛覚過敏がエンドセリン受容体拮抗薬で抑制された |
| [24268012](https://pubmed.ncbi.nlm.nih.gov/24268012/) | 2014 | Review | Rheum Dis Clin North Am | 結合組織病関連肺動脈性肺高血圧症のレビュー |
| [16218473](https://pubmed.ncbi.nlm.nih.gov/16218473/) | 2005 | Review | Lupus | 結合組織病に伴う肺動脈性肺高血圧症（関節リウマチも低頻度で合併） |
| [20054770](https://pubmed.ncbi.nlm.nih.gov/20054770/) | 2009 | 症例報告 | Kardiol Pol | アイゼンメンジャー症候群の小児にボセンタンを投与、後に若年性関節リウマチを併発（関節リウマチへの効果を示すものではない） |

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622512303 | ボセンタン錠６２．５ｍｇ「ＶＴＲＳ」 | 有効 |
| 620002492 | トラクリア錠６２．５ｍｇ | 有効 |
| 622525001 | ボセンタン錠６２．５ｍｇ「ＪＧ」 | 有効 |
| 670002492 | トラクリア錠６２．５ｍｇ（選） | 有効 |
| 622512801 | ボセンタン錠６２．５ｍｇ「モチダ」 | 薬価削除（2026-09-30、後継コード 622692200） |

上表はデータ上の 10 件のうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lic-20261106-bosentan-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「※ 8 件すべてが取消・整理済みの状態です。上記は主要な 5 件を記載しています。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-bosentan-1 -->

<!-- review:begin jp-lf-20261225-bosentan-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Bosentan のデータには医薬品コードが 10 件あり、うち有効が 9 件、薬価基準から削除済みが 1 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠６２．５ｍｇ「ＶＴＲＳ」 | 1 |
| 規格・剤形 | 錠６２．５ｍｇ | 1 |
| 規格・剤形 | 錠６２．５ｍｇ「ＪＧ」 | 1 |
| 規格・剤形 | 錠６２．５ｍｇ（選） | 1 |
| 規格・剤形 | 錠６２．５ｍｇ「サワイ」 | 1 |
| 規格・剤形 | 錠 | 1 |
| 規格・剤形 | 錠６２．５ｍｇ「ＤＳＥＰ」 | 1 |
| 規格・剤形 | 錠３２ｍｇ | 1 |
| 単剤／配合剤 | 単剤 | 9 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 9 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-bosentan-1 -->

## 安全性に関する考慮事項

- **禁忌に関連する疾患（知識グラフ上の情報、添付文書の記載ではありません）**：肝不全、肝疾患、胆嚢疾患、血小板減少症、うっ血性心不全、貧血、高ビリルビン血症（ジルベール症候群を含む）、薬剤性肝障害、肺水腫、肺静脈閉塞症
- **薬物相互作用**：100 件の相互作用が検出されています（中等度）。主なものは次のとおりです。
  - ステロイド：ヒドロコルチゾン、デキサメタゾン、ベタメタゾン、トリアムシノロン
  - 血糖降下薬：ピオグリタゾン、アセトヘキサミド、クロルプロパミド、SGLT2 阻害薬（カナグリフロジン、ダパグリフロジン、エンパグリフロジン、エルトグリフロジン）
  - CYP 関連薬：クラリスロマイシン、シメチジン、クロトリマゾール、エリグルスタット
  - その他：アプレピタント、メトロニダゾール、シサプリド、ドロナビノール、エルクサドリン

添付文書の警告・禁忌の詳細は未取得です。必ず添付文書を確認してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
関節リウマチへの予測は、マウスの関節炎モデルによる前臨床エビデンス（L4）にとどまり、ヒトでの有効性データや臨床試験がありません。さらに添付文書の安全性情報も未取得のため、先に進める段階ではありません。

<!-- review:begin jp-lic-20261106-bosentan-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「さらに日本での有効な承認は現在なく、添付文書の安全性情報も未取得のため、先に進める段階ではありません。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-bosentan-2 -->

**進める場合に必要なもの：**
- 添付文書（警告・禁忌）の取得と安全性スクリーニング
- 詳細な作用機序（MOA）データの補完
- 関節リウマチ患者を対象とした探索的臨床試験の設計（肝機能障害リスクへの対応を含む）

<!-- review:begin jp-lic-20261106-bosentan-3 -->

> **確認による訂正（2026-11-06）**：元の記載は「関節リウマチ患者を対象とした探索的臨床試験の設計（肝機能障害リスクへの対応を含む）／日本での承認状況（取消の経緯）と供給可否の確認」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-bosentan-3 -->

**参考：その他の予測候補**
- **その他の予測**（短指趾症・合指症症候群、コロボーマ性小眼球症・根幹部異形成症候群、弾性線維性仮性黄色腫（不全型）、後側弯性心疾患、弾性線維腫、痛風、多毛症）：機序的根拠がないか、エビデンスがなく、すべて Hold です。痛風については、エンドセリン受容体拮抗薬の有害事象に関する薬剤安全性解析が 1 件あるのみで、有効性を示すものではありません。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「※ 8 件すべてが取消・整理済みの状態です」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「日本での有効な承認は現在なく」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「日本での承認状況（取消の経緯）と供給可否の確認」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-17 | 表：622512801 は有効ではなく薬価基準から削除済み | プログラム生成の承認情報表に置き換え（元の対応：訂正） | [医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Tracleer (bosentan) prescribing information, Actelion Pharmaceuticals US, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=749e42fb-2fe0-45dd-9268-b43bb3f4081c) |
| 2026-12-01 | クイック概要「既存適応症」：肺動脈性肺高血圧症、全身性強皮症（血圧降下薬、エンドセリン受容体拮抗薬）→肺動脈性肺高血圧症、全身性強皮症における手指潰瘍の発症抑制（手指潰瘍を現在有して… | 訂正 | [添付文書（効能または効果）：トラクリア錠62.5mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00050615）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00050615)；[添付文書（効能または効果）：トラクリア小児用分散錠32mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00066052）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00066052)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：肺動脈性肺高血圧症、全身性強皮症（血圧降下薬、エンドセリン受容体拮抗薬）→肺動脈性肺高血圧症、全身性強皮症における手指潰瘍の発症抑制 | 訂正 | [添付文書（効能または効果）：トラクリア錠62.5mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00050615）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00050615)；[添付文書（効能または効果）：トラクリア小児用分散錠32mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00066052）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00066052)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 9 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：トラクリア

**販売名（規格別）**：トラクリア錠62.5mg、ボセンタン62.5mg錠、ボセンタン錠62.5mg
<!-- brand-names:end -->

