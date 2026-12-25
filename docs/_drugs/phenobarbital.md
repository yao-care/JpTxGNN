---
layout: default
title: Phenobarbital
parent: モデル予測のみ
nav_order: 242
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-01
description: "Phenobarbital：予測新適応症は三叉神経腫瘍 (Trigeminal Nerve Neoplasm)（エビデンスレベル L5）。既存適応症：不眠症、不安緊張状態の鎮静、てんかんのけいれん発作（強直間代発作、焦点発作）、自律神経発作、精神運動発作"
monitor_inn: "Phenobarbital"
predicted_indications: ["trigeminal nerve neoplasm", "trigeminal neuralgia", "beta-ketothiolase deficiency"]
---

# Phenobarbital
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **3** 件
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

## フェノバルビタール：不眠症から三叉神経腫瘍へ
{: .text-alpha }

## 一言要約

フェノバルビタールは、日本で抗不安薬・抗けいれん薬・催眠鎮静薬として、不眠症などに使用されてきた薬です。
TxGNN モデルは**三叉神経腫瘍 (Trigeminal Nerve Neoplasm)** に有効である可能性を予測していますが、この予測を支持する臨床試験は **0 件**、直接関連する文献もほぼなく、エビデンスはモデル予測のみの段階です。
一方、同じ薬が予測された反射性発作（聴原性発作など）については、動物実験を中心とした文献があり、より現実的な再利用候補です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 不眠症、不安緊張状態の鎮静、てんかんのけいれん発作（強直間代発作、焦点発作）、自律神経発作、精神運動発作 |
| 予測新規適応症 | 三叉神経腫瘍 (Trigeminal Nerve Neoplasm) |
| TxGNN 予測スコア | 0.9996 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 9 件／全 9 件） |
| 承認番号数 | 9 件（有効 9 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201o-phenobarbital-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／不眠症（抗不安薬、抗けいれん薬、催眠鎮静薬）」でした。訂正：添付文書（フェノバール原末、フェノバール注射液100mg）の効能・効果は「不眠症、不安緊張状態の鎮静、てんかんのけいれん発作（強直間代発作、焦点発作）、自律神経発作、精神運動発作」です。「不眠症（抗不安薬、抗けいれん薬、催眠鎮静薬）」は効能・効果の一部しか載せていないか、薬効分類名を含んでいます（2026-12-01 確認）。出典：[添付文書（効能または効果）：フェノバール原末（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00057293）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00057293)；[添付文書（効能または効果）：フェノバール注射液100mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00051566）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00051566)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-phenobarbital-1 -->

## この予測が妥当である理由

米国 FDA が承認した Phenobarbital の添付文書（Prescribing Information）の「Clinical Pharmacology」の項によると（非公式訳）、「新生児発作の治療におけるフェノバルビタールの正確な作用機序は完全には解明されていないが、GABA A 受容体への作用を介したシナプス抑制の増強が関与すると考えられている。」英語原文："The precise mechanism of action for phenobarbital for the treatment of neonatal seizures is not fully understood, but it is thought to involve potentiation of synaptic inhibition through an action on the GABA A receptor."（[DailyMed: Sezaby (phenobarbital sodium) prescribing information, Sun Pharmaceutical Industries, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8c7d0402-4977-4c25-bc4b-11db91339e9a)、版 2026-10-23、参照日 2026-11-19）。既知の情報によると、フェノバルビタールはバルビツール酸系の抗けいれん薬・催眠鎮静薬で、GABA-A 受容体のクロライド電流を増強し、神経の興奮を抑える作用があると考えられています。

ただし、この作用は腫瘍そのものを抑えるものではありません。三叉神経腫瘍に対して抗腫瘍効果を示す根拠はなく、腫瘍に伴うけいれん発作を抑える程度の効果にとどまると考えられます。そのため、この予測は機序的には支持されていません。

なお、予測上位には聴原性発作、摂食誘発発作、startle てんかんなどの反射性発作が並んでいます。これらは GABA 作用による発作閾値の上昇という既知の機序と整合し、機序的にはより妥当です。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

三叉神経腫瘍に関する文献は 1 編のみで、薬効を直接示すものではありません。

<!-- review:begin jp-lic-20261106-phenobarbital-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「日本では現在、有効な承認はなく、9 件すべてが取消済みです。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-phenobarbital-1 -->

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [9157801](https://pubmed.ncbi.nlm.nih.gov/9157801/) | 1997 | Case series | Anales espanoles de pediatria | Sturge-Weber 症候群 14 例の臨床経過と治療反応のレビュー。三叉神経腫瘍に対するフェノバルビタールの効果を直接示すものではない |

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 611120064 | フェノバルビタール | 有効 |
| 610462033 | フェノバルビタール散１０％ | 有効 |
| 611120159 | フェノバルビタール散１０％「ホエイ」 | 有効 |
| 611120063 | フェノバール錠３０ｍｇ | 有効 |
| 620003795 | フェノバール注射液１００ｍｇ １０％１ｍＬ | 有効 |

上表はデータ上の 9 件のうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-phenobarbital-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Phenobarbital のデータには医薬品コードが 9 件あり、うち有効が 9 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 散１０％ | 2 |
| 規格・剤形 | 錠３０ｍｇ | 1 |
| 規格・剤形 | 散１０％「ホエイ」 | 1 |
| 規格・剤形 | 注射液１００ｍｇ １０％１ｍＬ | 1 |
| 単剤／配合剤 | 単剤 | 9 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 9 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-phenobarbital-1 -->

## 安全性に関する考慮事項

- **禁忌（ナレッジグラフ上の関連疾患）**：以下は添付文書の記載ではなく、知識グラフに基づく情報です。
  - ポルフィリン症
  - 重度の肝障害・肝不全
  - 腎疾患
  - 慢性閉塞性肺疾患 (COPD)
  - 甲状腺機能低下症
  - 血小板減少症
  - 消化性潰瘍
  - 精神疾患
  - 全身性エリテマトーデス
  - 高血圧
- **薬物相互作用**（計 100 件中、主なもの）：
  - **重大 (Major)**：モルヒネ（リポソーム製剤を含む）、エリグルスタット、ナルデメジン、ナロキセゴール、ロラピタント
  - **中等度 (Moderate)**：ドキシサイクリン、ヒドロコルチゾン、デキサメタゾン、プレドニゾロン、ブプロピオン、ピオグリタゾン、アプレピタント、メトロニダゾールなど

詳細な警告・禁忌は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 三叉神経腫瘍に対する臨床試験はなく、機序的な裏付けも乏しいため、現時点では再利用を進める根拠がありません。
- 日本での件数と状態はクイック概要と日本市販情報の表にあります。

<!-- review:begin jp-lic-20261201s-phenobarbital-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では9件の承認すべてが有効で、販売されています。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-phenobarbital-1 -->

**進める場合に必要なもの：**
- 添付文書の警告・禁忌の取得と解析（PMDA）
- 作用機序（MOA）データの補完（DrugBank）
- 反射性発作（聴原性発作など）に絞った再評価と、ヒトでのエビデンス収集
- 三叉神経腫瘍については、腫瘍関連発作の抑制という限定的な位置づけでの検討

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本では現在、有効な承認はなく、9 件すべてが取消済みです」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Sezaby (phenobarbital sodium) prescribing information, Sun Pharmaceutical Industries, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8c7d0402-4977-4c25-bc4b-11db91339e9a) |
| 2026-12-01 | 「- 日本では9件の承認すべてが有効で、販売されています。」→- 日本での件数と状態はクイック概要と日本市販情報の表にあります。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：不眠症（抗不安薬、抗けいれん薬、催眠鎮静薬）→不眠症、不安緊張状態の鎮静、てんかんのけいれん発作（強直間代発作、焦点発作）、自… | 訂正 | [添付文書（効能または効果）：フェノバール原末（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00057293）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00057293)；[添付文書（効能または効果）：フェノバール注射液100mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00051566）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00051566)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：不眠症（抗不安薬、抗けいれん薬、催眠鎮静薬）→不眠症、不安緊張状態の鎮静、てんかんのけいれん発作（強直間代発作、焦点発作）、自… | 訂正 | [添付文書（効能または効果）：フェノバール原末（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00057293）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00057293)；[添付文書（効能または効果）：フェノバール注射液100mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00051566）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00051566)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 9 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：フェノバール、フェノバールエリキシル

**販売名（規格別）**：フェノバルビタール、フェノバルビタール原末、フェノバルビタール散10%、フェノバールエリキシル0.4%、フェノバール原末、フェノバール散10%、フェノバール注射液100mg 10%1mL、フェノバール錠30mg

**配合剤（この成分を含む）**：ヒダントールD配合錠、ヒダントールE配合錠、ヒダントールF配合錠、複合アレビアチン配合錠
<!-- brand-names:end -->

