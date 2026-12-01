---
layout: default
title: Abatacept
parent: 中エビデンスレベル
nav_order: 11
evidence_level: L3
indication_count: 7
monitor_inn: "Abatacept"
predicted_indications: ["ankylosing spondylitis", "hypermobility of coccyx", "inflammatory spondylopathy", "Kummell disease", "vertebral disease", "brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome"]
last_modified_at: 2026-12-01
description: "Abatacept：予測新適応症は強直性脊椎炎 (ankylosing spondylitis)（エビデンスレベル L3）。薬価基準の品目：3 件（現在収載 3 件）"
---

# Abatacept
{: .fs-9 }

エビデンスレベル: **L3** | 予測適応症: **7** 件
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

## アバタセプト：T細胞共刺激阻害薬 → 強直性脊椎炎 (ankylosing spondylitis)
{: .text-alpha }

## 一言要約

アバタセプトは CD80/86–CD28 経路によるT細胞共刺激を阻害する CTLA-4-Ig 製剤です（日本での件数と状態はクイック概要と日本市販情報の表にあります）。
TxGNN モデルは**強直性脊椎炎 (ankylosing spondylitis)** に有効である可能性を予測していますが、この疾患を直接検討した研究は小規模な非対照試験が中心で、効果に否定的な報告もあります。
このため、エビデンスは限定的です。

<!-- review:begin jp-lic-20261201s-abatacept-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「製剤で、日本では3件の承認が有効です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-abatacept-1 -->

---

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 既存治療で効果不十分な関節リウマチ（関節の構造的損傷の防止を含む）／多関節に活動性を有する若年性特発性関節炎（点滴静注用） |
| 予測新規適応症 | 強直性脊椎炎 (ankylosing spondylitis) |
| TxGNN 予測スコア | 0.9991 |
| エビデンスレベル | L3 |
| 日本市販状況 | 販売中（有効な承認 3 件／全 3 件） |
| 承認番号数 | 3 件（有効 3 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-abatacept-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（オレンシア皮下注125mgシリンジ1mL、オレンシア点滴静注用250mg）の効能又は効果は「既存治療で効果不十分な関節リウマチ（関節の構造的損傷の防止を含む）／多関節に活動性を有する若年性特発性関節炎（点滴静注用）」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：オレンシア皮下注125mgシリンジ1mL 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00066199、2026年5月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00066199)；[添付文書（効能又は効果）：オレンシア点滴静注用250mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00058784、2026年5月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00058784)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-abatacept-1 -->

---

## この予測が妥当である理由

米国 FDA が承認した Abatacept の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「アバタセプトは選択的共刺激調節剤であり、CD80およびCD86に結合することでCD28との相互作用を阻害し、T細胞（Tリンパ球）の活性化を抑制する。この相互作用は、Tリンパ球の完全な活性化に必要な共刺激シグナルをもたらす。」英語原文："Abatacept, a selective costimulation modulator, inhibits T-cell (T lymphocyte) activation by binding to CD80 and CD86, thereby blocking interaction with CD28. This interaction provides a costimulatory signal necessary for full activation of T lymphocytes."（[DailyMed: Orencia (abatacept) prescribing information, E.R. Squibb & Sons, L.L.C.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0836c6ac-ee37-5640-2fed-a3185a0b16eb)、版 2025-11-13、参照日 2026-11-19）。ただしアバタセプトは CTLA-4-Ig 融合蛋白として、CD80/86 と CD28 の結合を阻害し、T細胞の活性化を抑えることが知られています。この作用は、関節リウマチなど免疫介在性の関節疾患で利用されています。

強直性脊椎炎も免疫介在性の脊椎関節炎であるため、T細胞の活性化を抑えることで炎症が軽減する可能性は理論上あります。

ただし、強直性脊椎炎の病態は主に TNF/IL-17/IL-23 経路によって駆動されると考えられており、T細胞共刺激経路の寄与は限定的とされます。機序的な妥当性は「弱い」と評価するのが適切です。

---

## 臨床試験エビデンス

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT00558506](https://clinicaltrials.gov/study/NCT00558506) | Phase 2 | 不明 | 30 | 強直性脊椎炎に対するアバタセプトの非盲検パイロット試験（30週まで）。対照群なし |
| [NCT01965132](https://clinicaltrials.gov/study/NCT01965132) | 該当なし | 募集中 | 10000 | 韓国の生物学的製剤レジストリ。関節リウマチ、強直性脊椎炎、乾癬性関節炎の安全性を観察。アバタセプト特異的ではない |
| [NCT07138898](https://clinicaltrials.gov/study/NCT07138898) | Phase 2 | 募集中 | 80 | リウマチ患者の肩関節置換術前後の免疫抑制薬管理。強直性脊椎炎での有効性を評価するものではない |

---

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [21415053](https://pubmed.ncbi.nlm.nih.gov/21415053/) | 2011 | 非盲検パイロット試験 | Ann Rheum Dis | 活動性強直性脊椎炎に対するアバタセプトの24週間の短期有効性と安全性を検討 |
| [27856659](https://pubmed.ncbi.nlm.nih.gov/27856659/) | 2016 | Review | Rheumatology (Oxford) | 抗TNF薬は有効だが、T細胞を標的とするアバタセプトなどの非TNF生物学的製剤は有効でないと記載 |
| [22450391](https://pubmed.ncbi.nlm.nih.gov/22450391/) | 2012 | Review | Curr Opin Rheumatol | TNF阻害薬が効かない強直性脊椎炎に対する代替治療を検討 |
| [25488787](https://pubmed.ncbi.nlm.nih.gov/25488787/) | 2014 | Review | Best Pract Res Clin Rheumatol | TNF阻害を超えた脊椎関節炎の治療選択肢を概説 |
| [31171316](https://pubmed.ncbi.nlm.nih.gov/31171316/) | 2018 | Review | Best Pract Res Clin Rheumatol | 脊椎関節炎の新たな治療選択肢を概説 |
| [26968522](https://pubmed.ncbi.nlm.nih.gov/26968522/) | 2016 | Review | Pediatr Rheumatol Online J | 若年性脊椎関節症における生物学的製剤を概説 |
| [20959960](https://pubmed.ncbi.nlm.nih.gov/20959960/) | 2011 | Review | Osteoporos Int | 関節リウマチおよび強直性脊椎炎における生物学的製剤の全身的な骨への影響 |

---

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622265701 | オレンシア皮下注１２５ｍｇシリンジ１ｍＬ | 有効 |
| 622002901 | オレンシア点滴静注用２５０ｍｇ | 有効 |
| 622491601 | オレンシア皮下注１２５ｍｇオートインジェクター１ｍＬ | 有効 |

<!-- licenses:end -->

---

## 安全性に関する考慮事項

- **薬物相互作用**：相互作用は合計73件が登録されています。そのうち主要なものは次のとおりです。
  - 重大（Major）：アダリムマブ、バリシチニブ、セルトリズマブ ペゴル、BCG 生ワクチン
  - 中等度（Moderate）：アナキンラ、カナキヌマブ、アレムツズマブ、アレファセプト、アザチオプリン、ロフルミラスト、各種生ワクチン

  他の生物学的製剤や JAK 阻害薬との併用、および生ワクチンの接種には特に注意が必要です。

そのほかの警告・禁忌については、添付文書を参照してください。

---

## 結論と次のステップ

**決定：Hold**

**理由：**
- 強直性脊椎炎を直接検討した試験は小規模な非盲検パイロット試験のみで、対照を置いた有効性データがありません。
- レビュー文献では、アバタセプトを含む非TNF生物学的製剤は有効でないとされ、機序的な根拠も弱いため、現時点で開発を進める根拠は不十分です。

**進める場合に必要なもの：**
- 既存の非盲検パイロット試験（NCT00558506、PMID 21415053）の結果の詳細な確認
- ランダム化比較試験による有効性データ（実施する場合）
- 詳細な作用機序データ（MOA）
- 添付文書に基づく警告・禁忌の確認
- 併用薬（特に他の生物学的製剤や JAK 阻害薬）に関する安全性管理計画

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Orencia (abatacept) prescribing information, E.R. Squibb & Sons, L.L.C.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0836c6ac-ee37-5640-2fed-a3185a0b16eb) |
| 2026-12-01 | 「製剤で、日本では3件の承認が有効です。」→製剤です（日本での件数と状態はクイック概要と日本市販情報の表にあります）。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→既存治療で効果不十分な関節リウマチ（関節の構造的損傷の防止を含む）／多関節に活動性を有する… | 訂正 | [添付文書（効能又は効果）：オレンシア皮下注125mgシリンジ1mL 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00066199、2026年5月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00066199)；[添付文書（効能又は効果）：オレンシア点滴静注用250mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00058784、2026年5月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00058784)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：オレンシア

**販売名（規格別）**：オレンシア点滴静注用250mg、オレンシア皮下注125mgオートインジェクター1mL、オレンシア皮下注125mgシリンジ1mL
<!-- brand-names:end -->

