---
layout: default
title: Naftopidil
parent: モデル予測のみ
nav_order: 218
evidence_level: L5
indication_count: 5
monitor_inn: "Naftopidil"
predicted_indications: ["Ambras type hypertrichosis universalis congenita", "hypertrichosis (disease)", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality"]
last_modified_at: 2026-12-01
description: "Naftopidil：予測新適応症はAmbras 型先天性汎発性多毛症 (Ambras type hypertrichosis universalis congenita)（エビデンスレベル L5）。既存適応症：前立腺肥大症に伴う排尿障害"
---

# Naftopidil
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

## ナフトピジル：排尿障害から Ambras 型先天性汎発性多毛症へ
{: .text-alpha }

## 一言要約

ナフトピジルは α1 アドレナリン受容体拮抗薬で、元々は排尿障害の改善に使用されていました。
TxGNN モデルは **Ambras 型先天性汎発性多毛症 (Ambras type hypertrichosis universalis congenita)** に有効である可能性を予測していますが、現在、関連する臨床試験や文献は **0 件**で、モデル予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 前立腺肥大症に伴う排尿障害 |
| 予測新規適応症 | Ambras 型先天性汎発性多毛症 (Ambras type hypertrichosis universalis congenita) |
| TxGNN 予測スコア | 0.9996 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 18 件以上） |
| 承認番号数 | 20 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201o-naftopidil-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／排尿障害改善薬、α1アドレナリン受容体拮抗薬」でした。訂正：添付文書（フリバスOD錠25mg）の効能・効果は「前立腺肥大症に伴う排尿障害」です。「排尿障害改善薬、α1アドレナリン受容体拮抗薬」は効能・効果ではなく薬効分類の名称（KEGG の薬効分類）です（2026-12-01 確認）。出典：[添付文書（効能または効果）：フリバスOD錠25mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00055595）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00055595)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-naftopidil-1 -->

## この予測が妥当である理由

ChEMBL（EMBL-EBI）に登録されている Naftopidil の作用機序（非公式訳）：「α1d アドレナリン受容体拮抗薬」。英語原文："Alpha-1d adrenergic receptor antagonist"（[ChEMBL CHEMBL142635 (naftopidil): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL142635)、CC BY-SA 3.0、参照日 2026-11-19）。既知の情報によると、ナフトピジルは α1 アドレナリン受容体拮抗薬（α1D/α1A 選択的）で、排尿障害の改善に使われてきました。

一方、Ambras 症候群は、8q22 領域の染色体再編成により TRPS1 の制御が変化することで生じる発生異常です。α1 受容体遮断との間に確立された機序的関連は見つかっていません。今回のスコアは TxGNN モデル（ディープラーニング）によるもので、モデルが学習した関連疾患間の類似性を反映している可能性があり、生物学的な根拠ではありません。

そのため、この予測の妥当性は現時点では裏付けがなく、仮説の段階です。

### 参考：その他の予測候補

上位 5 件の予測はいずれも臨床試験・文献がなく、エビデンスレベルは L5 です。

| 順位 | 予測疾患 | スコア | 機序面の評価 |
|------|---------|--------|-------------|
| 2 | 多毛症 | 0.9995 | α1 遮断による毛包周囲の血管緊張変化は理論上あり得るが推測にとどまる。治療ではなく、むしろ多毛を引き起こす方向の可能性があり、方向性は未解決 |
| 3 | 歯・歯周組織の異常を伴う奇形症候群 | 0.9993 | 妥当な機序的関連は確認できない。スコアは TxGNN モデル（ディープラーニング）によるもので、モデルが学習した関連疾患間の類似性を反映している可能性があり、生物学的な根拠ではない |
| 4 | Dandy-Walker 奇形を主徴とする症候群 | 0.9993 | 先天性の構造異常を α1 遮断で改善する根拠はない |
| 5 | 遺伝性の孤立性毛幹異常 | 0.9992 | 原因は構造遺伝子の欠損が中心で、α1 拮抗薬の標的ではない |

## 日本市販情報

主な承認は以下のとおりです。

<!-- review:begin jp-lic-20261106-naftopidil-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「現在有効な承認はなく、20 件すべてが整理済みです。主な承認は以下のとおりです。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-naftopidil-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620002803 | フリバス錠７５ｍｇ | 有効 |
| 622475200 | ナフトピジル７５ｍｇ錠 | 薬価削除（2026-03-31） |
| 670421350 | フリバス錠５０ｍｇ（選） | 有効 |
| 622420801 | ナフトピジル錠２５ｍｇ「ＪＧ」 | 薬価削除（2026-03-31） |
| 622435801 | ナフトピジル錠５０ｍｇ「日医工」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

## 結論と次のステップ

**決定：Hold**

**理由：**
- 臨床試験・文献ともに裏付けがなく、機序的な関連も確認できないため、モデル予測のみの段階です。
- 安全性情報（警告・禁忌）は未取得のため、現時点では先に進められません。
- 多毛症については、α1 遮断薬が症状を改善するのか、むしろ誘発し得るのか、方向性も未解決です。

<!-- review:begin jp-lic-20261201s-naftopidil-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では販売されており、有効な承認が 20 件ありますが、安全性情報（警告・禁忌）は未取得のため、現時点では先に進められません。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-naftopidil-1 -->

**進める場合に必要なもの：**
- PMDA の添付文書から警告・禁忌情報を取得し、安全性スクリーニングを実施する
- DrugBank などから詳細な作用機序データ（MOA）を補充する
- α1 受容体拮抗と毛包・TRPS1 関連経路の関係に関する前臨床・機序研究の探索
- 投与経路や剤形の適合性の評価（現在は経口錠剤のみ）

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「現在有効な承認はなく、20 件すべてが整理済みです」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を ChEMBL データベースの抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え（2026-11-20 改訂、旧版は記録に保存） | [ChEMBL CHEMBL142635 (naftopidil): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL142635) |
| 2026-12-01 | 「- 日本では販売されており、有効な承認が 20 件ありますが、安全性情報（警…」→- 安全性情報（警告・禁忌）は未取得のため、現時点では先に進められません。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：排尿障害改善薬、α1アドレナリン受容体拮抗薬→前立腺肥大症に伴う排尿障害 | 訂正 | [添付文書（効能または効果）：フリバスOD錠25mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00055595）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00055595)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：排尿障害改善薬、α1アドレナリン受容体拮抗薬→前立腺肥大症に伴う排尿障害 | 訂正 | [添付文書（効能または効果）：フリバスOD錠25mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00055595）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00055595)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：フリバス

**販売名（規格別）**：ナフトピジル25mg口腔内崩壊錠、ナフトピジル25mg錠、ナフトピジル50mg口腔内崩壊錠、ナフトピジル50mg錠、ナフトピジル75mg口腔内崩壊錠、ナフトピジル75mg錠、ナフトピジルOD錠25mg、ナフトピジルOD錠50mg、ナフトピジルOD錠75mg、ナフトピジル錠25mg、ナフトピジル錠50mg、ナフトピジル錠75mg、フリバスOD錠25mg、フリバスOD錠50mg、フリバスOD錠75mg、フリバス錠25mg、フリバス錠50mg、フリバス錠75mg
<!-- brand-names:end -->

