---
layout: default
title: Propylthiouracil
parent: モデル予測のみ
nav_order: 259
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Propylthiouracil：予測新適応症は甲状腺ホルモン受容体β変異による甲状腺ホルモン不応症（エビデンスレベル L5）。既存適応症：甲状腺機能亢進症"
monitor_inn: "Propylthiouracil"
predicted_indications: ["resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta", "hyperthyroxinemia"]
---

# Propylthiouracil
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

## プロピルチオウラシル：甲状腺機能亢進症から甲状腺ホルモン受容体β変異による甲状腺ホルモン不応症へ
{: .text-alpha }

## 一言要約

プロピルチオウラシル（PTU）は抗甲状腺薬で、元々は甲状腺機能亢進症の治療に使用されていました。
TxGNN モデルは**甲状腺ホルモンβ受容体変異による甲状腺ホルモン不応症**に有効である可能性を予測していますが、臨床試験の登録はなく、PTU の投与を直接評価した文献もありません。現時点のエビデンスはモデル予測が中心です（文献 4 編は疾患の記述と動物モデルが主体）。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 甲状腺機能亢進症 |
| 予測新規適応症 | 甲状腺ホルモンβ受容体変異による甲状腺ホルモン不応症 (Resistance to thyroid hormone due to a mutation in THRB) |
| TxGNN 予測スコア | 0.9966 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 3 件／全 3 件） |
| 承認番号数 | 3 件（有効 3 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Propylthiouracil の添付文書（Prescribing Information）の「Clinical Pharmacology」の項によると（非公式訳）、「プロピルチオウラシルは甲状腺ホルモンの合成を阻害し、それにより甲状腺機能亢進症の治療に有効である。本剤は、甲状腺内に貯蔵されている又は血中を循環している既存のチロキシン及びトリヨードチロニンを不活化せず、また経口又は注射により投与された甲状腺ホルモンの有効性を妨げることもない。」英語原文："Propylthiouracil inhibits the synthesis of thyroid hormones and thus is effective in the treatment of hyperthyroidism. The drug does not inactivate existing thyroxine and triiodothyronine that are stored in the thyroid or circulating in the blood, nor does it interfere with the effectiveness of thyroid hormones given by mouth or by injection."（[DailyMed: propylthiouracil prescribing information, American Health Packaging](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d819e532-09ac-434a-84a6-636c4204c7aa)、版 2026-08-27、参照日 2026-11-19）。既知の情報では、PTU は甲状腺ペルオキシダーゼを阻害して甲状腺ホルモンの合成を抑え、末梢での T4 から T3 への変換も抑える薬剤です。

ただし、機序面での適合性には大きな疑問があります。甲状腺ホルモン不応症では、異常は受容体側にあります。ホルモン合成を抑えると TSH がさらに上昇し、甲状腺腫を悪化させる可能性があります。実際に、PTU で治療された不応症患者で甲状腺腫が増大した症例報告がありますが、これは別の予測疾患（高サイロキシン血症）に付随する文献で、本疾患の根拠ではありません。そのため、TxGNN の高スコアは機序的な裏付けにはなっていません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [12201835](https://pubmed.ncbi.nlm.nih.gov/12201835/) | 2002 | 症例報告 | Clin Endocrinol | TRβ 変異（M313T）の家系での新生児甲状腺中毒症と母体の不妊。PTU 治療の評価ではない |
| [10724359](https://pubmed.ncbi.nlm.nih.gov/10724359/) | 1999 | 症例報告 | Endocr J | タイ人女性の de novo L330S 変異例。甲状腺中毒症と誤診され PTU を 9 か月使用し、甲状腺腫がむしろ増大 |
| [22919057](https://pubmed.ncbi.nlm.nih.gov/22919057/) | 2012 | 動物研究 | Endocrinology | Thrb 変異マウスでの TSH の役割と非対称性甲状腺癌の自然発生。PTU の評価ではない |
| [21909131](https://pubmed.ncbi.nlm.nih.gov/21909131/) | 2012 | 動物研究 | Oncogene | 甲状腺ホルモンによる濾胞癌マウスモデルでの腫瘍細胞増殖の促進。PTU の評価ではない |

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620009232 | チウラジール錠５０ｍｇ | 有効 |
| 612430003 | プロピルチオウラシル錠 ５０ｍｇ | 有効 |

上表はデータ上の 3 件のうち 2 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-propylthiouracil-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Propylthiouracil のデータには医薬品コードが 3 件あり、うち有効が 3 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠５０ｍｇ | 2 |
| 規格・剤形 | 錠 ５０ｍｇ | 1 |
| 単剤／配合剤 | 単剤 | 3 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 3 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-propylthiouracil-1 -->

## 安全性に関する考慮事項

- **添付文書の警告・禁忌**：今回まとめたデータには含まれていません。添付文書を参照してください（添付文書の確認は未了で、安全性評価の前提となる必須項目です）。
- **既知の禁忌関連疾患（知識グラフ由来、添付文書の記載ではありません）**：血小板減少症、白血球減少症、汎血球減少症、無顆粒球症、好中球減少症（各種先天性を含む）、甲状腺機能低下症・粘液水腫、先天性甲状腺機能低下症、高ビリルビン血症（ジルベール症候群を含む）、間質性肺疾患、薬剤性肝障害。
- **薬物相互作用**：83 件が報告されています。主なものは以下のとおりです。
  - **重大（Major）**：デフェリプロン
  - **中等度（Moderate）**：ワルファリン、ジクマロール、テオフィリン、アミノフィリン、オキストリフィリン、ナルトレキソン、ヨウ化物 I-131、ヨウ化物 I-123、マシモレリン

## 結論と次のステップ

**決定：Hold**

**理由：**
- 臨床試験がなく、文献も PTU の有効性を直接評価していません（エビデンスレベル L5）。
- 機序上は、受容体異常に対するホルモン合成抑制が TSH 上昇と甲状腺腫悪化を招くおそれがあります。

<!-- review:begin jp-lic-20261106-propylthiouracil-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「機序上は、受容体異常に対するホルモン合成抑制が TSH 上昇と甲状腺腫悪化を招くおそれがあります。／日本の販売承認はすでに取り消されています。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-propylthiouracil-1 -->

**進める場合に必要なもの：**
- 添付文書（警告・禁忌）の取得と解析（必須）
- 作用機序データ（DrugBank など）の補完
- 甲状腺ホルモン不応症で PTU の有益性を支持する臨床・前臨床データ（現状では否定的な症例報告のみ）

<!-- review:begin jp-lic-20261106-propylthiouracil-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「甲状腺ホルモン不応症で PTU の有益性を支持する臨床・前臨床データ（現状では否定的な症例報告のみ）／日本で販売承認が取り消された経緯と、現在の入手経路の確認」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-propylthiouracil-2 -->

### 参考：他の予測適応症

- **高サイロキシン血症**（スコア 0.9908、L4）：直接の PTU のエビデンスは 1 件の症例報告（PMID 18334584）のみです。家族性異常アルブミン性高サイロキシン血症や甲状腺ホルモン不応症では合成阻害の効果が期待できません。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本の販売承認はすでに取り消されています」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「日本で販売承認が取り消された経緯と、現在の入手経路の確認」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: propylthiouracil prescribing information, American Health Packaging](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d819e532-09ac-434a-84a6-636c4204c7aa) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 3 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：チウラジール、プロパジール

**販売名（規格別）**：チウラジール錠50mg、プロピルチオウラシル錠 50mg
<!-- brand-names:end -->

