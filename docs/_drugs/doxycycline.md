---
layout: default
title: Doxycycline
parent: モデル予測のみ
nav_order: 102
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Doxycycline：予測新適応症は点状表層角結膜炎 (Punctate Epithelial Keratoconjunctivitis)（エビデンスレベル L5）。既存適応症：気管支炎、ざ瘡、細菌性肺炎、炭疽（吸入・消化管）、淋菌感染症、咽頭炎、放線菌症、軟性下疳、レプトスピラ症、鼠径リンパ肉芽腫 など"
monitor_inn: "Doxycycline"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "otitis externa", "postinfectious vasculitis", "post-bacterial disorder", "post-infectious syndrome", "infective urethral stricture", "Chagas cardiomyopathy", "infection-related hemolytic uremic syndrome", "exposure keratitis", "chronic gingivitis"]
---

# Doxycycline
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **10** 件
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

## ドキシサイクリン：気管支炎・ざ瘡・細菌感染症から点状表層角結膜炎へ
{: .text-alpha }

## 一言要約

ドキシサイクリンはテトラサイクリン系抗菌薬で、気管支炎、ざ瘡、細菌性肺炎、炭疽、淋菌感染症などの治療に使われてきました。
TxGNN モデルは**点状表層角結膜炎 (Punctate Epithelial Keratoconjunctivitis)** に有効である可能性を予測しています（スコア 0.9994）。
ただし、裏付けとなる臨床試験は **0 件**で、文献は **1 編**（症例報告レベル）にとどまります。エビデンスは限定的です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 気管支炎、ざ瘡、細菌性肺炎、炭疽（吸入・消化管）、淋菌感染症、咽頭炎、放線菌症、軟性下疳、レプトスピラ症、鼠径リンパ肉芽腫 など |
| 予測新規適応症 | 点状表層角結膜炎 (Punctate Epithelial Keratoconjunctivitis) |
| TxGNN 予測スコア | 0.9994 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 2 件／全 2 件） |
| 承認番号数 | 2 件（有効 2 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

ドキシサイクリンは細菌の 30S リボソームに作用してタンパク質合成を阻害する、広域スペクトルの静菌性抗菌薬です。米国 FDA が承認した Doxycycline の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「ドキシサイクリンは30Sリボソームサブユニットに結合することにより細菌のタンパク質合成を阻害する。ドキシサイクリンは広範囲のグラム陽性菌及びグラム陰性菌に対して静菌作用を有する。」英語原文："Doxycycline inhibits bacterial protein synthesis by binding to the 30S ribosomal subunit. Doxycycline has bacteriostatic activity against a broad range of Gram-positive and Gram-negative bacteria."（[DailyMed: Doxycyclate Hyclate (doxycycline hyclate) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4dc319c1-b7ef-40e4-9e66-fb24cfdefea8)、版 2026-07-09、参照日 2026-11-19）。

既存適応症にはクラミジアなどの細胞内寄生菌による感染症が含まれます。クラミジア性濾胞性結膜炎の後に点状表層角膜炎が続くことがあり、ここが予測の接点になります。ドキシサイクリンには、マトリックスメタロプロテアーゼ (MMP) 阻害作用と抗炎症作用もあります。この作用が眼表面の炎症を和らげる可能性があります。

ただし、現時点の裏付けは、クラミジア性結膜炎の治療後に点状表層角膜炎が再発した 2 症例の報告のみです。この報告ではテトラサイクリンまたはドキシサイクリンで濾胞は消失したものの、その後に角膜病変が出現しました。ドキシサイクリンが角膜病変そのものに有効であることを直接示す証拠ではありません。

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [1424659](https://pubmed.ncbi.nlm.nih.gov/1424659/) | 1992 | Case series | Cornea | クラミジア性濾胞性結膜炎の 2 症例。経口テトラサイクリンまたはドキシサイクリンで濾胞は消失したが、その後に両眼性の再発性点状表層角膜炎が出現した |

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620006084 | ビブラマイシン錠１００ｍｇ | 有効 |
| 620006083 | ビブラマイシン錠５０ｍｇ | 有効 |

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-doxycycline-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Doxycycline のデータには医薬品コードが 2 件あり、うち有効が 2 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠１００ｍｇ | 1 |
| 規格・剤形 | 錠５０ｍｇ | 1 |
| 単剤／配合剤 | 単剤 | 2 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 2 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-doxycycline-1 -->

## 安全性に関する考慮事項

- **禁忌（疾患との関連）**：知識グラフ上、以下の疾患が禁忌として関連づけられています。これは添付文書の記載ではありません。
  - *Clostridium difficile* 大腸炎
  - 周産期壊死性腸炎
  - 食道ジスキネジア
- **薬物相互作用**：100 件の相互作用が登録されています。確認できた範囲で重大度が「Major」のものは次のとおりです。
  - イソトレチノイン
  - アシトレチン
  - アミノレブリン酸
  
  アルミニウム製剤（水酸化アルミニウム）、アモキシシリン、アンピシリン、アミノフィリンなどは「Moderate」です。

添付文書の警告・禁忌の内容は今回のデータでは確認できていないため、詳細は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 予測スコアは高いものの、関連する臨床試験の登録はなく、文献も 1992 年の 2 症例報告のみです。

<!-- review:begin jp-lic-20261106-doxycycline-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「予測スコアは高いものの、関連する臨床試験の登録はなく、文献も 1992 年の 2 症例報告のみです。／日本では現在有効な承認もないため、再利用の判断に進める段階ではありません。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-doxycycline-1 -->

**進める場合に必要なもの：**
- 点状表層角結膜炎に対するドキシサイクリンの有効性を評価する臨床研究（眼科領域の観察研究や小規模な比較試験）
- 作用機序データの補完（MMP 阻害・抗炎症作用と眼表面病態の関連）
- 添付文書（警告・禁忌）の確認と、安全性スクリーニングの実施
- 投与経路の検討（全身投与か局所投与か）と、日本での製剤の入手可否の確認

**参考：** 同じデータ内の他の予測候補では、慢性歯肉炎（歯周炎に対する局所・補助投与の無作為化試験が複数あり、エビデンスレベル L2、Proceed with Guardrails）が相対的にエビデンスが厚く、優先検討の余地があります。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本では現在有効な承認もないため、再利用の判断に進める段階ではありません」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Doxycyclate Hyclate (doxycycline hyclate) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4dc319c1-b7ef-40e4-9e66-fb24cfdefea8) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 2 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ビブラマイシン

**販売名（規格別）**：ビブラマイシン錠100mg、ビブラマイシン錠50mg
<!-- brand-names:end -->

