---
layout: default
title: Sunitinib
parent: 高エビデンスレベル
nav_order: 291
evidence_level: L2
indication_count: 5
last_modified_at: 2026-12-01
description: "Sunitinib：予測新適応症は脂肪肉腫 (Liposarcoma)（エビデンスレベル L2）。既存適応症：イマチニブ抵抗性の消化管間質腫瘍、根治切除不能又は転移性の腎細胞癌、膵神経内分泌腫瘍"
monitor_inn: "Sunitinib"
predicted_indications: ["liposarcoma", "ovarian myxoid liposarcoma", "dermatofibrosarcoma protuberans", "angiolipoma", "heart fibrosarcoma"]
---

# Sunitinib
{: .fs-9 }

エビデンスレベル: **L2** | 予測適応症: **5** 件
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

## スニチニブ：抗悪性腫瘍薬（血管新生阻害薬・受容体型チロシンキナーゼ阻害薬）から脂肪肉腫へ
{: .text-alpha }

## 一言要約

スニチニブは受容体型チロシンキナーゼ阻害薬で、血管新生阻害作用を持つ抗悪性腫瘍薬として使われてきました。
TxGNN モデルは**脂肪肉腫 (Liposarcoma)** に有効である可能性を予測しており、完了した **Phase 2 試験 2 件**と**関連文献 9 編**が参考情報として得られています。ただし、いずれも単群または広い軟部肉腫を対象とした試験で、脂肪肉腫に特化したランダム化試験はありません。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | イマチニブ抵抗性の消化管間質腫瘍、根治切除不能又は転移性の腎細胞癌、膵神経内分泌腫瘍 |
| 予測新規適応症 | 脂肪肉腫 (Liposarcoma) |
| TxGNN 予測スコア | 0.9987 |
| エビデンスレベル | L2 |
| 日本市販状況 | 販売中（有効な承認 2 件／全 2 件） |
| 承認番号数 | 2 件（有効 2 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201o-sunitinib-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／抗悪性腫瘍薬、血管新生阻害薬、受容体型チロシンキナーゼ阻害薬」でした。訂正：添付文書（スーテントカプセル12.5mg）の効能・効果は「イマチニブ抵抗性の消化管間質腫瘍、根治切除不能又は転移性の腎細胞癌、膵神経内分泌腫瘍」です。「抗悪性腫瘍薬、血管新生阻害薬、受容体型チロシンキナーゼ阻害薬」は効能・効果ではなく薬効分類の名称（KEGG の薬効分類）です（2026-12-01 確認）。出典：[添付文書（効能または効果）：スーテントカプセル12.5mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00054613）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00054613)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-sunitinib-1 -->

## この予測が妥当である理由

米国 FDA が承認した Sunitinib の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「スニチニブは複数の受容体型チロシンキナーゼ（RTK）を阻害する低分子化合物であり、これらのRTKの一部は腫瘍増殖、病的血管新生及びがんの転移進行に関与している。」英語原文："Sunitinib is a small molecule that inhibits multiple receptor tyrosine kinases (RTKs), some of which are implicated in tumor growth, pathologic angiogenesis, and metastatic progression of cancer."（[DailyMed: Sutent (sunitinib malate) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=43a4d7f8-48ae-4a63-9108-2fa8e3ea9d9c)、版 2026-02-20、参照日 2026-11-19）。既知の情報によると、スニチニブは VEGFR、PDGFR、KIT を標的とする多標的チロシンキナーゼ阻害薬で、血管新生を抑える抗腫瘍作用があります。この作用は固形腫瘍に広く関わるため、軟部肉腫にも機序的に適用できる可能性があります。

既存の用途は抗悪性腫瘍薬としての使用で、脂肪肉腫も悪性腫瘍です。血管新生や増殖シグナルを抑える戦略は、軟部肉腫の標的治療でも検討されています。ただし、脂肪肉腫での個別の機序的根拠は、今回のデータでは確認できていません。

## 臨床試験エビデンス

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT00474994](https://clinicaltrials.gov/study/NCT00474994) | Phase 2 | 完了 | 53 | 非 GIST 肉腫に対するスニチニブ連続投与の多施設試験。脂肪肉腫の個別コホートは未確認 |
| [NCT00400569](https://clinicaltrials.gov/study/NCT00400569) | Phase 2 | 完了 | 48 | 切除不能・転移性軟部肉腫（脂肪肉腫を含む）を対象とした単施設の非盲検試験 |

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [21154746](https://pubmed.ncbi.nlm.nih.gov/21154746/) | 2011 | コホート（Phase 2） | International Journal of Cancer | 再発・難治性軟部肉腫（平滑筋肉腫、脂肪肉腫、悪性線維性組織球腫）に対するスニチニブの安全性と有効性を検討 |
| [23482782](https://pubmed.ncbi.nlm.nih.gov/23482782/) | 2013 | 症例報告 | Anticancer Research | 前治療歴の多い転移性脂肪肉腫で、スニチニブによる長期の臨床的ベネフィットを報告 |
| [38254762](https://pubmed.ncbi.nlm.nih.gov/38254762/) | 2024 | Review | Cancers | 脂肪肉腫の遺伝子・エピジェネティック・トランスクリプトーム異常と標的治療選択 |
| [24555529](https://pubmed.ncbi.nlm.nih.gov/24555529/) | 2014 | Review | Expert Review of Anticancer Therapy | 成人軟部肉腫の新規治療の概説 |
| [22987955](https://pubmed.ncbi.nlm.nih.gov/22987955/) | 2012 | Review | Annals of Oncology | 軟部肉腫の組織型別治療。脂肪肉腫ではトラベクテジンが有効 |
| [24712007](https://pubmed.ncbi.nlm.nih.gov/24712007/) | 2014 | Review | Magyar Onkologia | 組織型に基づく軟部肉腫の薬物治療 |

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622972201 | スニチニブ錠１２．５ｍｇ「ＮＫ」 | 有効 |
| 620006801 | スーテントカプセル１２．５ｍｇ | 有効 |

<!-- licenses:end -->

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 分子標的薬（受容体型チロシンキナーゼ阻害薬） |
| 骨髄抑制リスク | 添付文書の警告および注意事項を参照してください |
| 催吐性分類 | 添付文書の警告および注意事項を参照してください |
| モニタリング項目 | 添付文書の警告および注意事項を参照してください（一般に CBC、肝機能、甲状腺機能、心機能などの確認が想定されます） |
| 取り扱い防護 | 添付文書の警告および注意事項を参照してください |

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連疾患**（添付文書の記載ではなく、TxGNN の知識グラフに基づく）：QT 延長症候群、トルサード・ド・ポワンツ、肝不全・肝疾患・薬剤性肝障害、てんかん、血小板減少症、副腎皮質機能不全、甲状腺機能低下症・亢進症、うっ血性心不全、膵炎、後部白質脳症症候群、貧血、高ビリルビン血症などが挙げられています。
- **薬物相互作用**：相互作用データは 100 件ありました。主なものは次のとおりです。
  - 重大（Major）：ドラセトロン
  - 中等度（Moderate）：クラリスロマイシン、デキサメタゾン、パロノセトロン、ファモチジン、ロペラミド、各種インスリン製剤、グリメピリド、クロルプロパミド、下剤類（ビサコジル、ピコスルファート、ポリエチレングリコール、硫酸ナトリウム）

詳細な警告・禁忌は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 脂肪肉腫に関する根拠は、広い軟部肉腫を対象とした単群 Phase 2 試験と少数の症例報告にとどまり、ランダム化試験はありません。
- 添付文書の警告・禁忌のデータが得られていないため、安全性評価に進めません。

<!-- review:begin jp-lic-20261201s-sunitinib-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では販売されており、販売承認2件のうち2件が有効ですが、添付文書の警告・禁忌のデータも得られていないため、安全性評価に進めません。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-sunitinib-1 -->

**進める場合に必要なもの：**
- PMDA の添付文書（警告・禁忌）の取得と解析
- 詳細な作用機序データ（DrugBank など）の補充
- 脂肪肉腫サブタイプ別の有効性データの確認（NCT00474994、NCT00400569 の結果の精査）
- 脂肪肉腫を対象とした前向き試験の検討
- QT 延長、肝機能、心機能に関する安全性モニタリング計画と、相互作用の高い併用薬の確認

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Sutent (sunitinib malate) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=43a4d7f8-48ae-4a63-9108-2fa8e3ea9d9c) |
| 2026-12-01 | 「- 日本では販売されており、販売承認2件のうち2件が有効ですが、添付文書の警…」→- 添付文書の警告・禁忌のデータが得られていないため、安全性評価に進めません。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：抗悪性腫瘍薬、血管新生阻害薬、受容体型チロシンキナーゼ阻害薬→イマチニブ抵抗性の消化管間質腫瘍、根治切除不能又は転移性の腎細胞癌、膵神経内分泌… | 訂正 | [添付文書（効能または効果）：スーテントカプセル12.5mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00054613）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00054613)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：抗悪性腫瘍薬、血管新生阻害薬、受容体型チロシンキナーゼ阻害薬→イマチニブ抵抗性の消化管間質腫瘍、根治切除不能又は転移性の腎細胞癌、膵神経内分泌… | 訂正 | [添付文書（効能または効果）：スーテントカプセル12.5mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00054613）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00054613)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：スーテント

**販売名（規格別）**：スニチニブ錠12.5mg、スーテントカプセル12.5mg
<!-- brand-names:end -->

