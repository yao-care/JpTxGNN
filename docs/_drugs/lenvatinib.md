---
layout: default
title: Lenvatinib
parent: 中エビデンスレベル
nav_order: 207
evidence_level: L3
indication_count: 5
monitor_inn: "Lenvatinib"
predicted_indications: ["liposarcoma", "ovarian myxoid liposarcoma", "angiolipoma", "familial spontaneous pneumothorax", "endocrine-cerebro-osteodysplasia syndrome"]
last_modified_at: 2026-12-01
description: "Lenvatinib：予測新適応症は脂肪肉腫 (liposarcoma)（エビデンスレベル L3）。薬価基準の品目：2 件（現在収載 2 件）"
---

# Lenvatinib
{: .fs-9 }

エビデンスレベル: **L3** | 予測適応症: **5** 件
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

## Lenvatinib: 脂肪肉腫 (liposarcoma)
{: .text-alpha }

## 一言要約

レンバチニブは VEGFR1-3、FGFR1-4、PDGFRα、KIT、RET を阻害するマルチキナーゼ阻害薬です。
TxGNN モデルは**脂肪肉腫 (liposarcoma)** に有効である可能性を予測しています。
エビデンスは **1 件の臨床試験**（エリブリンとの併用による単群 Phase Ib/II 試験）と **4 編の文献**で、エビデンスレベルは **L3** です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 根治切除不能な甲状腺癌、切除不能な肝細胞癌（4mg）、切除不能な胸腺癌、がん化学療法後に増悪した切除不能な進行・再発の子宮体癌、根治切除不能又は転移性の腎細胞癌 |
| 予測新規適応症 | 脂肪肉腫 (liposarcoma) |
| TxGNN 予測スコア | 0.9951 |
| エビデンスレベル | L3 |
| 日本市販状況 | 販売中（有効な承認 2 件／全 2 件） |
| 承認番号数 | 2 件（有効 2 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-lenvatinib-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（レンビマカプセル4mg）の効能又は効果は「根治切除不能な甲状腺癌、切除不能な肝細胞癌（4mg）、切除不能な胸腺癌、がん化学療法後に増悪した切除不能な進行・再発の子宮体癌、根治切除不能又は転移性の腎細胞癌」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：レンビマカプセル4mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00065427、2025年6月 改訂（第6版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00065427)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-lenvatinib-1 -->

## この予測が妥当である理由

米国 FDA が承認した Lenvatinib の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「レンバチニブは、血管内皮増殖因子（VEGF）受容体VEGFR1（FLT1）、VEGFR2（KDR）及びVEGFR3（FLT4）のキナーゼ活性を阻害するキナーゼ阻害剤である。レンバチニブは、正常な細胞機能に加えて病的血管新生、腫瘍増殖及びがんの進行に関与するとされる他のキナーゼ、すなわち線維芽細胞増殖因子（FGF）受容体FGFR1、2、3及び4、血小板由来増殖因子受容体α（PDGFRA）、KIT並びにRETも阻害する。」英語原文："Lenvatinib is a kinase inhibitor that inhibits the kinase activities of vascular endothelial growth factor (VEGF) receptors VEGFR1 (FLT1), VEGFR2 (KDR), and VEGFR3 (FLT4). Lenvatinib inhibits other kinases that have been implicated in pathogenic angiogenesis, tumor growth, and cancer progression in addition to their normal cellular functions, including fibroblast growth factor (FGF) receptors FGFR1, 2, 3, and 4; platelet derived growth factor receptor alpha (PDGFRA), KIT, and RET."（[DailyMed: Lenvima (lenvatinib) prescribing information, Eisai Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f4bedd21-efde-44c6-9d9c-b48b78d7ed1e)、版 2026-10-14、参照日 2026-11-19）。ただし、本剤は VEGFR1-3、FGFR1-4、PDGFRα、KIT、RET を阻害することが知られており、腫瘍の血管新生を抑える作用が軟部肉腫でも期待されます。

脂肪肉腫は血管新生に依存して増殖する軟部肉腫の一つであり、血管新生阻害という機序は理論的に適用可能です。ただし、これまでの臨床知見はエリブリンとの併用によるもので、レンバチニブ単独の寄与は明確ではありません。

## 臨床試験エビデンス

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT03526679](https://clinicaltrials.gov/study/NCT03526679) | Phase 1/2 | 完了 | 30 | 切除不能または転移性の脂肪肉腫・平滑筋肉腫に対するレンバチニブ＋エリブリン併用の安全性と有効性を検討する単群試験（LEADER 試験） |

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [36129471](https://pubmed.ncbi.nlm.nih.gov/36129471/) | 2022 | コホート（単群 Phase Ib/II） | Clin Cancer Res | 進行脂肪肉腫・平滑筋肉腫に対するレンバチニブ＋エリブリンの安全性と有効性を検討 |
| [34326745](https://pubmed.ncbi.nlm.nih.gov/34326745/) | 2021 | 症例報告 | Case Rep Oncol | 肺転移を伴う脱分化型脂肪肉腫で、個別化治療により腫瘍縮小が得られた報告 |
| [39103896](https://pubmed.ncbi.nlm.nih.gov/39103896/) | 2024 | 基礎研究 | Exp Hematol Oncol | 脱分化型脂肪肉腫における CDK4 の予後バイオマーカーとしての役割と、その阻害の相乗効果 |
| [29848686](https://pubmed.ncbi.nlm.nih.gov/29848686/) | 2018 | 基礎研究 | Anticancer Res | エリブリンと作用機序の異なる抗がん剤との併用による前臨床抗腫瘍活性 |

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622416001 | レンビマカプセル４ｍｇ | 有効 |
| 622416101 | レンビマカプセル１０ｍｇ | 有効 |

<!-- licenses:end -->

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 分子標的薬（マルチキナーゼ阻害薬） |
| 骨髄抑制リスク | 添付文書の警告および注意事項を参照してください |
| 催吐性分類 | 添付文書の警告および注意事項を参照してください |
| モニタリング項目 | CBC、肝腎機能、血圧、尿蛋白など（添付文書に従う） |
| 取り扱い防護 | 添付文書および施設の取り扱い規程に従ってください |

## 安全性に関する考慮事項

- **薬物相互作用**：100 件の相互作用が検索されました。主なものは次のとおりです。
  - 重大 (Major)：ドラセトロン、シサプリド
  - 中等度 (Moderate)：クラリスロマイシン、レボフロキサシン、ファモチジン、ロペラミド、パロノセトロン、グラニセトロン、ナルトレキソン、各種下剤（ビサコジル、ピコスルファート、ラクツロース、ポリエチレングリコールなど）
  - 軽度 (Minor)：メトロニダゾール

その他の安全性情報（警告・禁忌）は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
エビデンスレベルは L3 で、根拠は 1 件の単群 Phase Ib/II 試験（レンバチニブ＋エリブリン併用）のみです。ランダム化試験はなく、レンバチニブ単独の寄与も不明なため、現時点では研究課題として保留とします。

**進める場合に必要なもの：**
- レンバチニブ単独の寄与を評価できる比較試験データ
- 詳細な作用機序データ（MOA）
- 添付文書（警告・禁忌）の確認と、併用薬を考慮した安全性モニタリング計画

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Lenvima (lenvatinib) prescribing information, Eisai Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f4bedd21-efde-44c6-9d9c-b48b78d7ed1e) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→根治切除不能な甲状腺癌、切除不能な肝細胞癌（4mg）、切除不能な胸腺癌、がん化学療法後に増… | 訂正 | [添付文書（効能又は効果）：レンビマカプセル4mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00065427、2025年6月 改訂（第6版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00065427)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：レンビマ

**販売名（規格別）**：レンビマカプセル10mg、レンビマカプセル4mg
<!-- brand-names:end -->

