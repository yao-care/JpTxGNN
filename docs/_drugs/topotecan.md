---
layout: default
title: Topotecan
parent: モデル予測のみ
nav_order: 364
evidence_level: L5
indication_count: 2
monitor_inn: "Topotecan"
predicted_indications: ["female breast carcinoma", "adult germ cell tumor"]
last_modified_at: 2026-12-01
description: "Topotecan：予測新適応症は女性乳癌 (female breast carcinoma)（エビデンスレベル L5）。薬価基準の品目：2 件（現在収載 2 件）"
---

# Topotecan
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **2** 件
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

## トポテカン：トポイソメラーゼ I 阻害薬 → 女性乳癌 (female breast carcinoma)
{: .text-alpha }

## 一言要約

トポテカンはトポイソメラーゼ I を阻害する細胞毒性の抗腫瘍薬です。
TxGNN モデルは**女性乳癌 (female breast carcinoma)** に有効である可能性を予測しています。
関連する臨床試験は **3 件**、文献は **20 編**ですが、乳癌そのものを直接検討した研究は早期のものが中心で、エビデンスは限定的です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 小細胞肺癌／がん化学療法後に増悪した卵巣癌／小児悪性固形腫瘍／進行又は再発の子宮頸癌 |
| 予測新規適応症 | 女性乳癌 (female breast carcinoma) |
| TxGNN 予測スコア | 0.9992 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 2 件／全 2 件） |
| 承認番号数 | 2 件（有効 2 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-topotecan-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（ハイカムチン注射用1.1mg）の効能又は効果は「小細胞肺癌／がん化学療法後に増悪した卵巣癌／小児悪性固形腫瘍／進行又は再発の子宮頸癌」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ハイカムチン注射用1.1mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00053055、2023年5月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00053055)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-topotecan-1 -->

## この予測が妥当である理由

米国 FDA が承認した Topotecan の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「トポイソメラーゼIは、可逆的な一本鎖切断を誘導することによりDNAのねじれひずみを解消する。トポテカンはトポイソメラーゼI-DNA複合体に結合し、これらの一本鎖切断の再結合を阻害する。トポテカンの細胞傷害作用は、DNA合成中に複製酵素がトポテカン、トポイソメラーゼI及びDNAにより形成される三者複合体と相互作用する際に生じる二本鎖DNA損傷によるものと考えられている。」英語原文："Topoisomerase I relieves torsional strain in DNA by inducing reversible single-strand breaks. Topotecan binds to the topoisomerase I-DNA complex and prevents re-ligation of these single-strand breaks. The cytotoxicity of topotecan is thought to be due to double-strand DNA damage produced during DNA synthesis, when replication enzymes interact with the ternary complex formed by topotecan, topoisomerase I, and DNA."（[DailyMed: Hycamtin (topotecan) prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b23b46f5-c276-47f5-8bbd-940680b3f579)、版 2023-09-18、参照日 2026-11-19）。ただし、トポテカンはトポイソメラーゼ I 阻害薬として知られ、DNA 鎖切断を誘導して増殖の速い腫瘍細胞を傷害する細胞毒性薬です。

この作用は乳癌にも機序的に適用できる可能性があります。特に MYC 駆動型やトリプルネガティブ乳癌では、トポイソメラーゼ I 阻害が合成致死を誘導することを示す前臨床研究（PMID 37987734）があります。

一方、臨床面の手がかりは早期試験に限られます。持続点滴での検討では、効果の上乗せは認められませんでした（PMID 9413954）。

## 臨床試験エビデンス

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT00006032](https://clinicaltrials.gov/study/NCT00006032) | Phase 2 | 中止 | 不明 | 転移性乳癌に対し、高用量トポテカン・イホスファミド/メスナ・エトポシド併用後に自家幹細胞移植を行う試験。中止されたため有効性の情報は限られる |
| [NCT02419495](https://clinicaltrials.gov/study/NCT02419495) | Phase 1 | 中止 | 221 | 進行悪性腫瘍で、セリネキソルと複数の標準化学療法・免疫療法の併用の安全性を評価。トポテカンは併用候補の一つ |
| [NCT06840886](https://clinicaltrials.gov/study/NCT06840886) | Phase 1 | 募集中 | 426 | 進行・再発固形腫瘍における PHST001 の用量漸増・拡大試験。トポテカンとの直接的な関係は間接的 |

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [9413954](https://pubmed.ncbi.nlm.nih.gov/9413954/) | 1997 | Phase 2 | Br J Cancer | 進行乳癌・非小細胞肺癌での持続点滴トポテカンは、効果の上乗せを示さなかった |
| [9425961](https://pubmed.ncbi.nlm.nih.gov/9425961/) | 1997 | Review | Semin Oncol | 進行乳癌におけるトポテカンの可能性についての総説 |
| [11455218](https://pubmed.ncbi.nlm.nih.gov/11455218/) | 2001 | 試験的研究 | Onkologie | 脳転移を有する乳癌患者での一次化学療法としてのトポテカンのパイロット研究 |
| [37987734](https://pubmed.ncbi.nlm.nih.gov/37987734/) | 2023 | In vitro | Cancer Res | MYC 駆動型癌でトポイソメラーゼ 1 阻害が R ループ蓄積を介して合成致死を誘導 |
| [10472342](https://pubmed.ncbi.nlm.nih.gov/10472342/) | 1999 | 前臨床 | Anticancer Res | 異種移植モデルでの各薬剤の感受性比較。トポテカンの乳癌への効果を検討 |
| [10930538](https://pubmed.ncbi.nlm.nih.gov/10930538/) | 2000 | 前臨床 | Biochem Pharmacol | トポテカン耐性乳癌細胞で BCRP の発現を確認 |
| [15836850](https://pubmed.ncbi.nlm.nih.gov/15836850/) | 2005 | 前臨床 | J Surg Res | MCF-7 と MDA-MB-231 乳癌細胞でのトポテカンとケルセチンの併用による細胞毒性 |

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620005197 | ハイカムチン注射用１．１ｍｇ | 有効 |
| 622993001 | ハイカムチン点滴静注液１ｍｇ／１ｍＬ | 有効 |

<!-- licenses:end -->

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 従来型細胞毒性薬（トポイソメラーゼ I 阻害薬） |
| 骨髄抑制リスク | 高（骨髄抑制が主要な毒性） |
| 催吐性分類 | 中等度 |
| モニタリング項目 | CBC（分画含む）、肝腎機能 |
| 取り扱い防護 | 細胞毒性薬取り扱い規程に従う必要あり |

## 安全性に関する考慮事項

- **注意が必要な病態**：血小板減少、好中球減少、無顆粒球症、貧血、間質性肺疾患、肺線維症、下痢、腎機能障害（これらは添付文書の記載ではなく、関連データからの情報です）。
- **薬物相互作用**（併用時に注意）：
  - 重大：デフェリプロン、サマリウム (153Sm) レキシドロナム
  - 中等度：エリグルスタット、ロラピタント、ヨウ素 (131I) ベングアン、パリフェルミン、塩化ストロンチウム (89Sr)、イブリツモマブ チウキセタン

詳細は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
乳癌を直接検討した試験は、中止された Phase 2 試験と、効果の上乗せを示さなかった小規模 Phase 2 試験にとどまります。機序的な妥当性はありますが、臨床的な裏付けは弱い状況です。

**進める場合に必要なもの：**
- 乳癌（特にトリプルネガティブや MYC 駆動型）を対象とした、適切に設計された臨床試験データ
- 詳細な作用機序データ（MOA）
- 添付文書に基づく警告・禁忌の確認
- 骨髄抑制を中心とした安全性モニタリング計画

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Hycamtin (topotecan) prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b23b46f5-c276-47f5-8bbd-940680b3f579) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→小細胞肺癌／がん化学療法後に増悪した卵巣癌／小児悪性固形腫瘍／進行又は再発の子宮頸癌… | 訂正 | [添付文書（効能又は効果）：ハイカムチン注射用1.1mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00053055、2023年5月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00053055)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ハイカムチン

**販売名（規格別）**：ハイカムチン注射用1.1mg、ハイカムチン点滴静注液1mg/1mL
<!-- brand-names:end -->

