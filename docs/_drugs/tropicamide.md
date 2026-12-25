---
layout: default
title: Tropicamide
parent: モデル予測のみ
nav_order: 326
evidence_level: L5
indication_count: 3
monitor_inn: "Tropicamide"
predicted_indications: ["cauda equina syndrome", "obsolete neurogenic bladder (disease)", "irritable bowel syndrome"]
last_modified_at: 2026-12-01
description: "Tropicamide：予測新適応症は馬尾症候群 (Cauda Equina Syndrome)（エビデンスレベル L5）。既存適応症：診断または治療を目的とする散瞳と調節麻痺"
---

# Tropicamide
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

## トロピカミド：散瞳薬・ムスカリン受容体拮抗薬から馬尾症候群へ
{: .text-alpha }

## 一言要約

トロピカミドは、眼科で散瞳を目的に使われてきた短時間作用型のムスカリン受容体拮抗薬です。
TxGNN モデルは**馬尾症候群 (Cauda Equina Syndrome)** に有効である可能性を予測していますが、
現在のところ関連する**臨床試験・文献はともに 0 件**で、モデル予測のみが根拠です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 診断または治療を目的とする散瞳と調節麻痺 |
| 予測新規適応症 | 馬尾症候群 (Cauda Equina Syndrome) |
| TxGNN 予測スコア | 0.9953 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 6 件／全 7 件） |
| 承認番号数 | 7 件（有効 6 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201o-tropicamide-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／散瞳薬、ムスカリン受容体拮抗薬」でした。訂正：添付文書（ミドリンM点眼液0.4％）の効能・効果は「診断または治療を目的とする散瞳と調節麻痺」です。「散瞳薬、ムスカリン受容体拮抗薬」は効能・効果ではなく薬効分類の名称（KEGG の薬効分類）です（2026-12-01 確認）。出典：[添付文書（効能または効果）：ミドリンM点眼液0.4％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00051457）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00051457)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-tropicamide-1 -->

## この予測が妥当である理由

米国 FDA が承認した Tropicamide の添付文書（Prescribing Information）の「Clinical Pharmacology」の項によると（非公式訳）、「本抗コリン製剤は、コリン作動性刺激に対する虹彩括約筋及び毛様体筋の反応を遮断し、瞳孔を散大させる(散瞳)。高濃度製剤(1%)は調節麻痺も引き起こす。」英語原文："This anticholinergic preparation blocks the responses of the sphincter muscle of the iris and the ciliary muscle to cholinergic stimulation, dilating the pupil (mydriasis). The stronger preparation (1%) also paralyzes accommodation."（[DailyMed: Mydriacyl (tropicamide) prescribing information, Alcon Laboratories, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0d4f4a2e-eb00-4c65-b3fa-baf5738d468d)、版 2023-02-15、参照日 2026-11-19）。ただし薬理データでは、トロピカミドはムスカリン受容体（M2、M3、M4、M5）に作用する合成低分子で、眼の検査で水晶体、硝子体、網膜を観察しやすくするための短時間作用型散瞳薬として使われています。

馬尾症候群では膀胱機能障害が起こることがあります。抗ムスカリン作用により、排尿筋の過活動を抑えられる可能性が理論上は考えられます。ただし、神経圧迫という根本原因には働きません。また、トロピカミドは点眼剤であり、全身投与での使用実績はありません。この関連性は TxGNN の予測のみに基づいています。

参考として、次点以降の予測は以下のとおりです。いずれも臨床試験・文献はなく、エビデンスレベルは L5、推奨は Hold です。

| 順位 | 予測疾患 | TxGNN スコア | 備考 |
|------|----------|-------------|------|
| 2 | 神経因性膀胱（旧用語） | 0.9913 | 抗ムスカリン薬の機序として妥当だが、全身での膀胱データはなく、疾患名は現行の用語への置き換えが必要 |
| 3 | 過敏性腸症候群 | 0.9912 | 抗ムスカリン薬は消化管の痙攣抑制に使われるが、トロピカミド自体の根拠はなく推測の域を出ない |

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620003871 | ミドリンＭ点眼液０．４％ | 有効 |
| 670003871 | ミドリンＭ点眼液０．４％（選） | 薬価削除（2026-03-31） |
| 620003872 | ミドリンＰ点眼液 | 有効 |
| 620196401 | トロピカミド点眼液０．４％「日点」 | 有効 |

上表はデータ上の 7 件のうち 4 件です。

<!-- licenses:end -->

承認には有効なものと薬価基準から削除済みのものがあり（件数はクイック概要を参照）、国内で販売されています。

<!-- review:begin jp-lic-20261117-tropicamide-1 -->

> **確認による訂正（2026-11-17）**：元の記載は「4 件の承認のうち 4 件が有効で、国内で販売されています。」でした。訂正：医薬品マスター（薬価基準収載品目）の 2026-11-12 全件ファイルでは、次の承認が経過措置期間満了などにより薬価基準から削除されています（670003871（廃止年月日 2026-03-31））。薬価基準からの削除は承認の取消しを意味するものではなく、承認状況はこのデータでは確認できません。出典：[医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx)。

<!-- review:end jp-lic-20261117-tropicamide-1 -->

<!-- review:begin jp-lf-20261225-tropicamide-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Tropicamide のデータには医薬品コードが 7 件あり、うち有効が 6 件、薬価基準から削除済みが 1 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 液 | 4 |
| 規格・剤形 | 液０．４％ | 1 |
| 規格・剤形 | 液０．４％「日点」 | 1 |
| 単剤／配合剤 | 単剤 | 6 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 6 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-tropicamide-1 -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連疾患**（添付文書の記載ではありません）：閉塞隅角緑内障、開放隅角緑内障、高眼圧症、高血圧、糖尿病、糖尿病性ケトアシドーシス、突然の心停止、心伝導障害、甲状腺機能亢進症、バセドウ病、甲状腺中毒症、心筋虚血、冠動脈疾患
- **薬物相互作用**：14 件の相互作用情報が得られています。ただし、データベース上の相互作用の重症度はいずれも不明です。代表的な併用薬は、アトロピン、ワルファリン、リドカイン、ブリモニジン、フルコナゾール、シンバスタチン、プレドニゾロン、ファモチジン、バンコマイシン、塩化カリウムです。アトロピンは同じ抗ムスカリン薬のため、作用が重なる可能性に注意が必要です。

警告・禁忌の正式な内容については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測はモデルのスコアのみに基づいており、臨床試験も文献もありません。全身投与の安全性・薬物動態データもないため、現時点で先に進める根拠は不足しています。

<!-- review:begin jp-lic-20261106-tropicamide-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「点眼剤として販売終了となっており、全身投与の安全性・薬物動態データもないため、現時点で先に進める根拠は不足しています。」でした。削除：医薬品マスター（薬価基準収載品目）の収載情報と一致しない記載でした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-tropicamide-1 -->

**進める場合に必要なもの：**
- 添付文書の警告・禁忌情報の取得（現在は安全性評価を進められない状態です）
- 作用機序データの補完（DrugBank などから）
- 全身投与での安全性・薬物動態（点眼剤からの剤形・投与経路の適合性評価を含む）
- 予測疾患の用語の見直し（神経因性膀胱は旧用語のため現行の用語に置き換える）
- 馬尾症候群、神経因性膀胱、過敏性腸症候群での抗ムスカリン薬に関する文献と臨床試験の調査
- 全身性の抗ムスカリン薬（既存の排尿障害治療薬など）との比較による優位性の検討

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「点眼剤として販売終了となっており」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-17 | 訂正：承認の件数・状態を医薬品マスターの最新収載状況に合わせました | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Mydriacyl (tropicamide) prescribing information, Alcon Laboratories, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0d4f4a2e-eb00-4c65-b3fa-baf5738d468d) |
| 2026-12-01 | クイック概要「既存適応症」：散瞳薬、ムスカリン受容体拮抗薬→診断または治療を目的とする散瞳と調節麻痺 | 訂正 | [添付文書（効能または効果）：ミドリンM点眼液0.4％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00051457）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00051457)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：散瞳薬、ムスカリン受容体拮抗薬→診断または治療を目的とする散瞳と調節麻痺 | 訂正 | [添付文書（効能または効果）：ミドリンM点眼液0.4％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00051457）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00051457)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 6 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ミドリン、ミドリンM

**販売名（規格別）**：トロピカミド点眼液0.4%、ミドリンM点眼液0.4%

**配合剤（この成分を含む）**：ミドリンP点眼液
<!-- brand-names:end -->

