---
layout: default
title: Docetaxel
parent: 高エビデンスレベル
nav_order: 114
evidence_level: L2
indication_count: 7
monitor_inn: "docetaxel"
predicted_indications: ["Ewing sarcoma", "primary pulmonary lymphoma", "botryoid-type embryonal rhabdomyosarcoma of the vagina", "pulmonary blastoma", "rhabdomyosarcoma (disease)", "embryonal extrahepatic bile duct rhabdomyosarcoma", "parameningeal embryonal rhabdomyosarcoma"]
last_modified_at: 2026-12-01
description: "Docetaxel：予測新適応症はユーイング肉腫 (Ewing sarcoma)（エビデンスレベル L2）。薬価基準の品目：20 件以上"
---

# Docetaxel
{: .fs-9 }

エビデンスレベル: **L2** | 予測適応症: **7** 件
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

## ドセタキセル：微小管安定化薬 → ユーイング肉腫 (Ewing sarcoma)
{: .text-alpha }

## 一言要約

ドセタキセルは微小管を安定化して細胞分裂を止めるタキサン系の抗悪性腫瘍薬です。
TxGNN モデルは**ユーイング肉腫 (Ewing sarcoma)** に有効である可能性を予測しており、現在 **8 件の臨床試験**と **20 編の文献**がこの方向性に関連しています。ただし、活性は主にゲムシタビンなどとの併用レジメンで報告されており、単剤での効果は限定的です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 乳癌、非小細胞肺癌、胃癌、頭頸部癌、卵巣癌、食道癌、子宮体癌、前立腺癌 |
| 予測新規適応症 | ユーイング肉腫 (Ewing sarcoma) |
| TxGNN 予測スコア | 0.9990 |
| エビデンスレベル | L2 |
| 日本市販状況 | 販売中（有効な承認 12 件以上） |
| 承認番号数 | 20 件以上 |
| 推奨決定 | Proceed with Guardrails |

<!-- review:begin jp-lic-20261201n-docetaxel-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（ワンタキソテール点滴静注20mg／1mL）の効能又は効果は「乳癌、非小細胞肺癌、胃癌、頭頸部癌、卵巣癌、食道癌、子宮体癌、前立腺癌」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ワンタキソテール点滴静注20mg／1mL 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00059662、2026年10月 改訂（第6版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00059662)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-docetaxel-1 -->

## この予測が妥当である理由

米国 FDA が承認した Docetaxel の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「ドセタキセルは、有糸分裂期及び間期の細胞機能に必須である細胞内の微小管ネットワークを破綻させることにより作用する抗悪性腫瘍薬である。ドセタキセルは遊離チューブリンに結合し、チューブリンの重合による安定な微小管の形成を促進すると同時に、その脱重合を阻害する。」英語原文："Docetaxel is an antineoplastic agent that acts by disrupting the microtubular network in cells that is essential for mitotic and interphase cellular functions. Docetaxel binds to free tubulin and promotes the assembly of tubulin into stable microtubules while simultaneously inhibiting their disassembly."（[DailyMed: Beizray (docetaxel) prescribing information, Zydus Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8fb7d980-d6c7-468b-a9f0-adff16101a4b)、版 2025-12-17、参照日 2026-11-19）。一般的な薬理知識として、ドセタキセルは微小管の脱重合を抑え、有糸分裂の停止を引き起こすことで、増殖の速い腫瘍細胞に細胞傷害性を示します。

ユーイング肉腫は増殖が速い小児・若年成人の骨・軟部腫瘍であり、抗有糸分裂薬の作用が及ぶ可能性があります。前臨床研究では、ゲムシタビンの後にドセタキセルを投与する逐次投与で相乗的な細胞傷害性が示唆されています。

ただし、ユーイング肉腫での臨床活性は控えめで、主に併用レジメンに由来します。単剤の再発・難治例を対象とした第 II 相試験や、ゲムシタビン併用の試験が報告されています。

## 臨床試験エビデンス

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT00073983](https://clinicaltrials.gov/study/NCT00073983) | Phase 2 | 完了 | 54 | 再発ユーイング肉腫・骨肉腫・軟骨肉腫におけるゲムシタビン→ドセタキセル逐次投与 |
| [NCT00002825](https://clinicaltrials.gov/study/NCT00002825) | Phase 2 | 完了 | 20 | 小児の再発固形腫瘍に対するドセタキセル単剤 |
| [NCT02511132](https://clinicaltrials.gov/study/NCT02511132) | Phase 2 | 完了 | 22 | 転移性ユーイング肉腫での Vigil とゲムシタビン＋ドセタキセルの比較（二部構成） |
| [NCT03449901](https://clinicaltrials.gov/study/NCT03449901) | Phase 2 | 完了 | 98 | ADI-PEG 20 とゲムシタビン＋ドセタキセルの併用（肉腫・小細胞肺癌） |
| [NCT00014456](https://clinicaltrials.gov/study/NCT00014456) | Phase 1 | 完了 | 35 | 進行固形腫瘍でのドセタキセル、ゲムシタビン、フィルグラスチム併用の用量漸増 |
| [NCT00049296](https://clinicaltrials.gov/study/NCT00049296) | Phase 1 | 完了 | 26 | サリドマイドとドセタキセルの薬物動態試験 |
| [NCT05116800](https://clinicaltrials.gov/study/NCT05116800) | Phase 2 | 取り下げ | 0 | 9-ING-41 とゲムシタビン＋ドセタキセルの併用（登録なし） |
| [NCT04183062](https://clinicaltrials.gov/study/NCT04183062) | Phase 2 | 取り下げ | 0 | BIO-11006 とゲムシタビン＋ドセタキセルの併用（登録なし） |

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [22363068](https://pubmed.ncbi.nlm.nih.gov/22363068/) | 2012 | Cohort | The Oncologist | 再発ユーイング肉腫などに対するゲムシタビン→ドセタキセルの第 II 相試験（SARC003） |
| [28787430](https://pubmed.ncbi.nlm.nih.gov/28787430/) | 2017 | Cohort | Br J Cancer | 新規診断の高リスクユーイング肉腫に対するゲムシタビン＋ドセタキセルを含む強化化学療法（GEIS-21） |
| [25164234](https://pubmed.ncbi.nlm.nih.gov/25164234/) | 2014 | Cohort | BMC Cancer | 再発・難治ユーイング肉腫ファミリー腫瘍に対するドセタキセル＋イリノテカン |
| [18521364](https://pubmed.ncbi.nlm.nih.gov/18521364/) | 2003 | 第 II 相試験 | Sarcoma | 再発・難治ユーイング腫瘍に対するドセタキセル単剤 |
| [18484657](https://pubmed.ncbi.nlm.nih.gov/18484657/) | 2008 | Cohort | Cancer | 小児・若年成人の難治性骨肉腫に対するゲムシタビン＋ドセタキセルの毒性と有効性 |
| [22302783](https://pubmed.ncbi.nlm.nih.gov/22302783/) | 2012 | Cohort | Pediatr Blood Cancer | 再発・難治の小児肉腫に対するゲムシタビン＋ドセタキセル（GEMDOX） |
| [19727011](https://pubmed.ncbi.nlm.nih.gov/19727011/) | 2009 | 症例報告 | J Pediatr Hematol Oncol | 再発・難治の小児肉腫でのゲムシタビン＋ドセタキセル使用経験 |
| [15117993](https://pubmed.ncbi.nlm.nih.gov/15117993/) | 2004 | In vitro | J Clin Oncol | 肉腫でのゲムシタビン→ドセタキセル逐次投与による相乗的細胞傷害性 |
| [26154614](https://pubmed.ncbi.nlm.nih.gov/26154614/) | 2015 | 前臨床 | Pediatr Blood Cancer | 小児前臨床試験プログラムでのカバジタキセルとドセタキセルの初期評価 |
| [32386107](https://pubmed.ncbi.nlm.nih.gov/32386107/) | 2020 | Cohort | Pediatr Blood Cancer | 再発ユーイング肉腫に対するゲムシタビン＋ナブパクリタキセルの第 II 相試験 |

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622356401 | ドセタキセル点滴静注液２０ｍｇ／１ｍＬ「サワイ」 | 薬価削除（2026-03-31） |
| 670919901 | タキソテール点滴静注用８０ｍｇ ２ｍＬ（溶解液付）（選） | 薬価削除（2026-03-31） |
| 622285201 | ドセタキセル点滴静注液２０ｍｇ／２ｍＬ「ホスピーラ」 | 有効 |
| 622215401 | ドセタキセル点滴静注液８０ｍｇ／８ｍＬ「サンド」 | 有効 |
| 622435002 | ドセタキセル点滴静注２０ｍｇ／１ｍＬ「ニプロ」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

承認の一部のみを記載しています（記録は一部のみの可能性があります）。

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 従来型細胞毒性薬（タキサン系微小管阻害薬） |
| 骨髄抑制リスク | 高（好中球減少、血小板減少、貧血が懸念される） |
| 催吐性分類 | 低〜中等度 |
| モニタリング項目 | CBC（分画含む）、肝機能（ビリルビン等）、末梢神経症状、体液貯留 |
| 取り扱い防護 | 細胞毒性薬取り扱い規程に従った防護措置が必要 |

## 安全性に関する考慮事項

- **薬物相互作用**：主要な相互作用としてクラリスロマイシン（Major）があります。中等度ではアプレピタント、シメチジン、メトロニダゾール、ミコナゾール、ロラピタント、ロスバスタチン、シンバスタチン、チニダゾール、トログリタゾン、エリグルスタットが挙げられます。デキサメタゾン、プレドニゾロン、プレドニゾン、レボフロキサシンは軽微（Minor）です。

その他の警告・禁忌については添付文書を参照してください。

## 結論と次のステップ

**決定：Proceed with Guardrails**

**理由：**
- 再発ユーイング肉腫を対象とした完了済みの第 II 相試験や複数のコホート研究があり、ゲムシタビン併用を中心に一定の臨床的知見があります。一方、活性は控えめで、無作為化第 III 相試験による確証はありません。

**進める場合に必要なもの：**
- 添付文書の警告・禁忌の確認（現時点で未取得）
- 詳細な作用機序データの補充
- 単剤と併用レジメンの有効性を切り分ける比較データ
- 骨髄抑制、好中球減少、末梢神経障害に対する安全性モニタリング計画

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Beizray (docetaxel) prescribing information, Zydus Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8fb7d980-d6c7-468b-a9f0-adff16101a4b) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→乳癌、非小細胞肺癌、胃癌、頭頸部癌、卵巣癌、食道癌、子宮体癌、前立腺癌… | 訂正 | [添付文書（効能又は効果）：ワンタキソテール点滴静注20mg／1mL 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00059662、2026年10月 改訂（第6版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00059662)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：タキソテール、ワンタキソテール

**販売名（規格別）**：タキソテール点滴静注用20mg 0.5mL(溶解液付)、タキソテール点滴静注用80mg 2mL(溶解液付)、ドセタキセル点滴静注20mg/1mL、ドセタキセル点滴静注80mg/4mL、ドセタキセル点滴静注液120mg/12mL、ドセタキセル点滴静注液20mg/1mL、ドセタキセル点滴静注液20mg/2mL、ドセタキセル点滴静注液80mg/4mL、ドセタキセル点滴静注液80mg/8mL、ドセタキセル点滴静注用20mg 0.5mL(溶解液付)、ドセタキセル点滴静注用80mg 2mL(溶解液付)、ワンタキソテール点滴静注20mg/1mL、ワンタキソテール点滴静注80mg/4mL
<!-- brand-names:end -->

