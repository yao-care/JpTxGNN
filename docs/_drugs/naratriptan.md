---
layout: default
title: Naratriptan
parent: モデル予測のみ
nav_order: 219
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-01
monitor_inn: "naratriptan"
predicted_indications: ["atrophoderma vermiculata", "ulerythema ophryogenesis"]
description: "Naratriptan：予測新適応症はAtrophoderma vermiculata（エビデンスレベル L5）。薬価基準の品目：3 件（現在収載 3 件）"
---

# Naratriptan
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

## Naratriptan: Atrophoderma vermiculata
{: .text-alpha }

## 一言要約

ナラトリプタンは5-HT1B/1D受容体作動薬（トリプタン系）で、元々片頭痛の治療に使用されていました。
このデータでは、臨床試験の登録はなく、**19 編の文献**（片頭痛全般を扱うもので、脳幹性前兆に特化したものではありません）が参考情報として得られています。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 片頭痛 |
| 予測新規適応症 | Atrophoderma vermiculata |
| TxGNN 予測スコア | 0.9974 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 3 件／全 3 件） |
| 承認番号数 | 3 件（有効 3 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-naratriptan-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（アマージ錠2.5mg）の効能又は効果は「片頭痛」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：アマージ錠2.5mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00054544、2025年6月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00054544)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-naratriptan-1 -->

## この予測が妥当である理由

米国 FDA が承認した Naratriptan の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「ナラトリプタンは、ヒトクローン化 5-HT 1B/1D 受容体に高い親和性で結合する。片頭痛は、局所的な頭蓋内血管拡張、および/または三叉神経系の神経終末からの感覚神経ペプチド（サブスタンス P 及びカルシトニン遺伝子関連ペプチドを含む）の放出によるものと考えられる。」英語原文："Naratriptan binds with high affinity to human cloned 5-HT 1B/1D receptors. Migraines are likely due to local cranial vasodilatation and/or to the release of sensory neuropeptides (including substance P and calcitonin gene-related peptide) through nerve endings in the trigeminal system."（[DailyMed: naratriptan prescribing information, ASCLEMED USA INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=63ea356f-0895-4540-b242-8e611eacd938)、版 2026-08-07、参照日 2026-11-19）。ただし、ナラトリプタンは5-HT1B/1D受容体作動薬として知られています。頭蓋内血管を収縮させ、三叉神経からのCGRP放出を抑えることで、急性期の片頭痛に効果を示すと考えられています。

そのため、疾患としての関連性は高く、モデルが高いスコアを付けた理由も理解できます。

一方で、収集した文献は片頭痛全般を扱っており、脳幹性前兆に特化した研究ではありません。トリプタン類は、血管収縮への懸念から、脳幹性前兆や片麻痺性片頭痛での使用に注意が促されてきた経緯があります。今回の予測は機序的に近いものの、安全性面では慎重な検討が必要です。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [10972634](https://pubmed.ncbi.nlm.nih.gov/10972634/) | 2000 | RCT | Clinical therapeutics | 頭痛再発を起こしやすい片頭痛患者で、ナラトリプタンとスマトリプタンの再発率を比較した二重盲検クロスオーバー試験 |
| [10961768](https://pubmed.ncbi.nlm.nih.gov/10961768/) | 2000 | RCT | Cephalalgia | 前駆期にナラトリプタンを投与し、片頭痛発作の予防効果を検討 |
| [11264684](https://pubmed.ncbi.nlm.nih.gov/11264684/) | 2001 | 無作為化二重盲検試験（プラセボ対照） | Headache | 月経関連片頭痛の短期予防として、ナラトリプタン 1 mg・2.5 mg 1日2回をプラセボと比較 |
| [25600718](https://pubmed.ncbi.nlm.nih.gov/25600718/) | 2015 | Review | Headache | 米国頭痛学会による、成人の片頭痛急性期治療薬のエビデンス評価 |
| [25841032](https://pubmed.ncbi.nlm.nih.gov/25841032/) | 2015 | Cohort | Neurology | 前兆を伴う片頭痛では、前兆のない片頭痛に比べスマトリプタンの効果が低い |
| [27910087](https://pubmed.ncbi.nlm.nih.gov/27910087/) | 2017 | Review | Headache | 月経関連片頭痛の治療選択肢のレビュー |
| [25100506](https://pubmed.ncbi.nlm.nih.gov/25100506/) | 2014 | Review | Expert opinion on pharmacotherapy | 月経関連片頭痛のホルモン要因、予防、治療に関する最新レビュー |
| [14511276](https://pubmed.ncbi.nlm.nih.gov/14511276/) | 2003 | Case series | Headache | 難治性片頭痛に対するナラトリプタンの使用 |
| [15926020](https://pubmed.ncbi.nlm.nih.gov/15926020/) | 2005 | 非盲検パイロット試験 | Neurological sciences | 純粋月経時片頭痛に対するナラトリプタンの短期予防効果と忍容性を検討 |
| [23877022](https://pubmed.ncbi.nlm.nih.gov/23877022/) | 2014 | 症例報告 | Brain & development | 脳梗塞の既往があるスタージ・ウェーバー症候群患者で、ナラトリプタンが難治性の片頭痛様頭痛を改善 |

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620006771 | アマージ錠２．５ｍｇ | 有効 |
| 622794201 | ナラトリプタン錠２．５ｍｇ「ＫＯ」 | 有効 |
| 670006771 | アマージ錠２．５ｍｇ（選） | 有効 |

<!-- licenses:end -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連疾患**（添付文書の記載ではなく、知識グラフの薬物-疾患禁忌関係に基づく情報）：
  - 心血管系：高血圧、冠動脈疾患、心筋梗塞、心筋虚血、プリンツメタル狭心症、末梢血管疾患、間欠性跛行、末梢動脈疾患
  - 脳血管系：脳卒中、脳血管障害、脳梗塞、一過性脳虚血発作、椎骨脳底動脈循環不全
  - その他：肝不全、糖尿病、糖尿病性ケトアシドーシス、肥満、ヘモグロビン異常症
  - **家族性または孤発性片麻痺性片頭痛**：予測された適応症と近い疾患であり、特に注意が必要です。
- **薬物相互作用**（合計 39 件、うち主なものを記載）：
  - 重大（Major）：ロルカセリン、ドラセトロン、パロノセトロン、デクスフェンフルラミン、フェンフルラミン、グラニセトロン、オンダンセトロン、シブトラミン、メチレンブルー（いずれもセロトニン関連の相互作用が懸念されます）
  - 中等度（Moderate）：モルヒネ（リポソーム製剤を含む）
  - 影響度が不明なもの：ランソプラゾール、パントプラゾール、オメプラゾール、プレドニゾン、ラニチジン、クラリスロマイシン、ブプロピオン、ブデソニド、プロメタジン

## 結論と次のステップ

**決定：Hold**

**理由：**
- 臨床試験がなく、文献も片頭痛全般を扱うもので脳幹性前兆に特化していないため、現状は研究仮説の段階です。
- 脳幹性前兆や片麻痺性片頭痛では血管収縮への懸念からトリプタンの使用が慎重に扱われてきました。さらに、知識グラフ上でも片麻痺性片頭痛が禁忌関連疾患に挙がっています。

<!-- review:begin jp-lic-20261106-naratriptan-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「さらに、知識グラフ上でも片麻痺性片頭痛が禁忌関連疾患に挙がっています。加えて、日本国内では現在販売中の承認がありません。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-naratriptan-1 -->

**進める場合に必要なもの：**
- 添付文書の警告・禁忌の取得と解析（現状の最大の障壁）
- 詳細な作用機序データ（MOA）の補充
- 脳幹性前兆に特化した安全性レビュー（脳血管系リスクを含む）
- 脳幹性前兆を伴う片頭痛を対象にした文献調査と臨床試験の確認
- 国内での承認状況と供給可否の再確認

---

**補足：他の予測候補について**

2位の萎縮性毛包性皮膚症（atrophoderma vermiculata、スコア 0.9974）と3位の眉毛部紅斑性毛包性角化症（ulerythema ophryogenesis、スコア 0.9947）は、いずれもモデル予測のみ（L5）で、臨床試験も文献もありません。ナラトリプタンの作用機序との関連も確認されておらず、推奨は **Hold** です。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「加えて、日本国内では現在販売中の承認がありません」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: naratriptan prescribing information, ASCLEMED USA INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=63ea356f-0895-4540-b242-8e611eacd938) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→片頭痛… | 訂正 | [添付文書（効能又は効果）：アマージ錠2.5mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00054544、2025年6月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00054544)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：アマージ

**販売名（規格別）**：アマージ錠2.5mg、ナラトリプタン錠2.5mg
<!-- brand-names:end -->

