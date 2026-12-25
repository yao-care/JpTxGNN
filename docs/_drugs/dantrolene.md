---
layout: default
title: Dantrolene
parent: モデル予測のみ
nav_order: 102
evidence_level: L5
indication_count: 7
monitor_inn: "Dantrolene"
predicted_indications: ["moderate multiminicore disease with hand involvement", "King-Denborough syndrome", "congenital multicore myopathy with external ophthalmoplegia", "central core myopathy", "hypokalemic periodic paralysis", "thyrotoxic periodic paralysis", "myopathy, centronuclear"]
last_modified_at: 2026-12-01
description: "Dantrolene：予測新適応症は手の障害を伴う中等度マルチミニコア病 (moderate multiminicore disease with hand involvement)（エビデンスレベル L5）。薬価基準の品目：2 件（現在収載 2 件）"
---

# Dantrolene
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **7** 件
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

## ダントロレン：骨格筋弛緩薬（RyR1 阻害） → 手の障害を伴う中等度マルチミニコア病 (moderate multiminicore disease with hand involvement)
{: .text-alpha }

## 一言要約

ダントロレンは、骨格筋の小胞体にあるリアノジン受容体 1 (RyR1) の阻害が想定される骨格筋弛緩薬です。日本ではカプセル剤と静注用製剤が承認されています。
TxGNN モデルは **手の障害を伴う中等度マルチミニコア病 (moderate multiminicore disease with hand involvement)** に有効である可能性を予測しています。
ただし、この疾患を直接検討した臨床試験と文献は **0 件**で、根拠はモデル予測のみです。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 内服：脳血管障害後遺症、脳性麻痺、脊髄損傷などに伴う痙性麻痺、全身こむら返り病、悪性症候群／注射：麻酔時における悪性高熱症、悪性症候群 |
| 予測新規適応症 | 手の障害を伴う中等度マルチミニコア病 (moderate multiminicore disease with hand involvement) |
| TxGNN 予測スコア | 0.9990 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 2 件／全 2 件） |
| 承認番号数 | 2 件（有効 2 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-dantrolene-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（ダントリウムカプセル25mg、ダントリウム静注用20mg）の効能又は効果は「内服：脳血管障害後遺症、脳性麻痺、脊髄損傷などに伴う痙性麻痺、全身こむら返り病、悪性症候群／注射：麻酔時における悪性高熱症、悪性症候群」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ダントリウムカプセル25mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00062670、2023年11月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00062670)；[添付文書（効能又は効果）：ダントリウム静注用20mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00051894、2023年11月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00051894)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-dantrolene-1 -->

## この予測が妥当である理由

米国 FDA が承認した Dantrolene の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「単離神経筋標本において、ダントロレンは神経筋接合部より先の部位で筋の収縮反応に影響を及ぼすことにより弛緩をもたらすことが示されている。骨格筋において、ダントロレンはおそらく筋小胞体からのCa ++ の放出を妨げることにより、興奮収縮連関を解離させる。」英語原文："In isolated nerve-muscle preparation, dantrolene has been shown to produce relaxation by affecting the contractile response of the muscle at a site beyond the myoneural junction. In skeletal muscle, dantrolene dissociates the excitation-contraction coupling, probably by interfering with the release of Ca ++ from the sarcoplasmic reticulum."（[DailyMed: Ryanodex Dantrolene Sodium (dantrolene sodium) prescribing information, Eagle Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8f7b3ac0-604d-4c78-b545-5e0f8ea3d698)、版 2024-10-30、参照日 2026-11-19）。ただし、ダントロレンは RyR1 を介した小胞体からのカルシウム放出を抑える薬剤として知られています。

マルチミニコア病は、RYR1 または SEPN1 の変異と関連することが多い先天性ミオパチーです。RYR1 の異常があるタイプでは、カルシウム放出の調節障害が病態に関わると考えられます。このため、RyR1 を阻害するダントロレンには機序的に検討する余地があります。

ただし、これは仮説の段階です。今回まとめたデータには、この疾患を直接対象とした研究は含まれていません。臨床的な有効性や安全性は未検証です。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620003574 | ダントリウムカプセル２５ｍｇ | 有効 |
| 620003753 | ダントリウム静注用２０ｍｇ | 有効 |

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-dantrolene-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Dantrolene のデータには医薬品コードが 2 件あり、うち有効が 2 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | カプセル２５ｍｇ | 1 |
| 規格・剤形 | 注用２０ｍｇ | 1 |
| 単剤／配合剤 | 単剤 | 2 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 2 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-dantrolene-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：相互作用データベースで 72 件の相互作用が登録されています。主なものは次のとおりです。
  - **重大 (Major)**：モルヒネ、モルヒネ（リポソーム製剤）
  - **中等度 (Moderate)**：ドロナビノール、メトクロプラミド、ナビロン、ナルトレキソン、アヘン、シブトラミン、エタノール、プロメタジン

その他の警告・禁忌については、添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測スコアは高いものの、この疾患を直接検討した臨床試験や文献がなく、根拠はモデル予測のみ（L5）です。現時点では研究課題として位置づけ、投資や開発を進める段階ではありません。

**進める場合に必要なもの：**
- 手の障害を伴う中等度マルチミニコア病における RYR1 / SEPN1 変異との関連を示す、疾患特異的な文献調査
- 前臨床研究（患者由来細胞でのカルシウム放出に対するダントロレンの効果）
- 詳細な作用機序 (MOA) データの整備
- 添付文書の警告・禁忌の確認と、安全性評価（肝機能、筋力低下、併用薬との相互作用）
- 対象疾患の患者数と、既存製剤の剤形・投与経路の適合性の評価

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Ryanodex Dantrolene Sodium (dantrolene sodium) prescribing information, Eagle Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8f7b3ac0-604d-4c78-b545-5e0f8ea3d698) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→内服：脳血管障害後遺症、脳性麻痺、脊髄損傷などに伴う痙性麻痺、全身こむら返り病、悪性症候群… | 訂正 | [添付文書（効能又は効果）：ダントリウムカプセル25mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00062670、2023年11月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00062670)；[添付文書（効能又は効果）：ダントリウム静注用20mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00051894、2023年11月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00051894)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 2 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**販売名（規格別）**：ダントリウムカプセル25mg、ダントリウム静注用20mg
<!-- brand-names:end -->

