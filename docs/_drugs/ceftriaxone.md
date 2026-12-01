---
layout: default
title: Ceftriaxone
parent: モデル予測のみ
nav_order: 64
evidence_level: L5
indication_count: 5
monitor_inn: "Ceftriaxone"
predicted_indications: ["polyclonal hyperviscosity syndrome", "hyperamylasemia", "congenital analbuminemia", "blood group incompatibility", "chronic otitis media"]
last_modified_at: 2026-12-01
description: "Ceftriaxone：予測新適応症は多クローン性過粘稠度症候群 (polyclonal hyperviscosity syndrome)（エビデンスレベル L5）。薬価基準の品目：17 件（現在収載 17 件）"
---

# Ceftriaxone
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **5** 件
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

## Ceftriaxone: 多クローン性過粘稠度症候群 (polyclonal hyperviscosity syndrome)
{: .text-alpha }

## 一言要約

セフトリアキソンは細菌の細胞壁合成を阻害する注射用の抗生物質です。
TxGNN モデルは**多クローン性過粘稠度症候群 (polyclonal hyperviscosity syndrome)** に有効である可能性を予測しています（予測スコア 0.9939）。
ただし、この疾患を直接検討した臨床試験や文献は、今回まとめたデータには**ありません**。モデル予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 感性菌による敗血症、咽頭・喉頭炎、扁桃炎、急性気管支炎、肺炎、肺膿瘍、膿胸、慢性呼吸器病変の二次感染、膀胱炎、腎盂腎炎、精巣上体炎、尿道炎、子宮頸管炎、骨盤内炎症性疾患、直腸炎、腹膜炎、腹腔内膿瘍、胆嚢炎、胆管炎、子宮内感染、子宮付属器炎、化膿性髄膜炎、角膜炎、中耳炎、副鼻腔炎、顎骨周辺の蜂巣炎、顎炎など |
| 予測新規適応症 | 多クローン性過粘稠度症候群 (polyclonal hyperviscosity syndrome) |
| TxGNN 予測スコア | 0.9939 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 17 件／全 17 件） |
| 承認番号数 | 17 件（有効 17 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-ceftriaxone-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（ロセフィン静注用0.5g）の効能又は効果は「感性菌による敗血症、咽頭・喉頭炎、扁桃炎、急性気管支炎、肺炎、肺膿瘍、膿胸、慢性呼吸器病変の二次感染、膀胱炎、腎盂腎炎、精巣上体炎、尿道炎、子宮頸管炎、骨盤内炎症性疾患、直腸炎、腹膜炎、腹腔内膿瘍、胆嚢炎、胆管炎、子宮内感染、子宮付属器炎、化膿性髄膜炎、角膜炎、中耳炎、副鼻腔炎、顎骨周辺の蜂巣炎、顎炎など」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ロセフィン静注用0.5g 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00049429、2026年6月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00049429)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-ceftriaxone-1 -->

## この予測が妥当である理由

米国 FDA が承認した Ceftriaxone の添付文書（Prescribing Information）の「Mechanism of Action」および「Microbiology」の項によると（非公式訳）、「セフトリアキソンは抗菌薬である。[…] セフトリアキソンは殺菌性の薬剤であり、細菌の細胞壁合成を阻害することにより作用する。セフトリアキソンは、グラム陰性菌およびグラム陽性菌の一部のβ-ラクタマーゼ（ペニシリナーゼおよびセファロスポリナーゼの両方）の存在下でも活性を有する。」英語原文："Ceftriaxone is an antibacterial drug. […] Ceftriaxone is a bactericidal agent that acts by inhibition of bacterial cell wall synthesis. Ceftriaxone has activity in the presence of some beta-lactamases, both penicillinases and cephalosporinases, of Gram-negative and Gram-positive bacteria."（[DailyMed: Ceftriaxone And Dextrose (ceftriaxone) prescribing information, B. Braun Medical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=67153914-16bc-490d-82d7-638061618467)、版 2022-01-13、参照日 2026-11-19）。一般的な薬理学的知見では、セフトリアキソンは細菌の細胞壁合成を阻害するセフェム系抗生物質です。

多クローン性過粘稠度症候群は、免疫グロブリンの増加によって血液の粘稠度が上がる疾患です。細菌の細胞壁合成阻害という作用機序と、この病態との間に、現時点で妥当な機序的関連は見いだせません。今回の予測は TxGNN モデルのスコアだけに基づいており、機序面の裏付けはありません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

## 日本市販情報

日本では、セフトリアキソン単剤の製剤が複数承認されており、有効な承認が確認されています。主な製品は次のとおりです。

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 646130268 | ロセフィン静注用０．５ｇ ５００ｍｇ | 有効 |
| 646130269 | ロセフィン静注用１ｇ | 有効 |
| 640470011 | ロセフィン点滴静注用１ｇバッグ （生理食塩液１００ｍＬ付） | 有効 |
| 622983800 | セフトリアキソンナトリウム１ｇ静注用 | 有効 |
| 621488601 | セフトリアキソンＮａ静注用１ｇ「サワイ」 | 有効 |

上表はデータ上の 17 件のうち 5 件です。

<!-- licenses:end -->

## 安全性に関する考慮事項

- **薬物相互作用（主要なもの）**
  - 重大（Major）：カルシウム含有製剤（塩化カルシウム、グルコヘプトン酸カルシウム、グルコン酸カルシウム）
  - 中等度（Moderate）：アミノグリコシド系抗生物質（カナマイシン、ネオマイシン、ストレプトマイシン）、ピコスルファート

添付文書の警告・禁忌は今回のデータに含まれていないため、詳細は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
この疾患を直接検討した臨床試験・文献がなく、作用機序からも関連性を説明できません。根拠は予測スコアのみ（エビデンスレベル L5）のため、現時点で再利用の検討を進める根拠は不足しています。

**進める場合に必要なもの：**
- 詳細な作用機序（MOA）データの補充
- この疾患とセフトリアキソンの関連を示す前臨床または臨床データ
- 添付文書の警告・禁忌情報の取得と安全性の確認

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Ceftriaxone And Dextrose (ceftriaxone) prescribing information, B. Braun Medical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=67153914-16bc-490d-82d7-638061618467) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→感性菌による敗血症、咽頭・喉頭炎、扁桃炎、急性気管支炎、肺炎、肺膿瘍、膿胸、慢性呼吸器病変… | 訂正 | [添付文書（効能又は効果）：ロセフィン静注用0.5g 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00049429、2026年6月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00049429)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**販売名（規格別）**：セフトリアキソンNa静注用0.5g 500mg、セフトリアキソンNa静注用1g、セフトリアキソンナトリウム1g静注用、セフトリアキソンナトリウム500mg静注用、セフトリアキソンナトリウム点滴用1gVTRS 生食100mL付、セフトリアキソンナトリウム点滴用1gバッグNP 生食100mL付、セフトリアキソンナトリウム静注用0.5g 500mg、セフトリアキソンナトリウム静注用1g、ロセフィン点滴静注用1gバッグ (生理食塩液100mL付)、ロセフィン静注用0.5g 500mg、ロセフィン静注用1g
<!-- brand-names:end -->

