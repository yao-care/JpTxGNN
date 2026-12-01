---
layout: default
title: Chlorpheniramine
parent: モデル予測のみ
nav_order: 85
evidence_level: L5
indication_count: 1
monitor_inn: "Chlorpheniramine"
predicted_indications: ["nasal cavity disease"]
last_modified_at: 2026-12-01
description: "Chlorpheniramine：予測新適応症は鼻腔疾患 (nasal cavity disease)（エビデンスレベル L5）。薬価基準の品目：22 件以上"
---

# Chlorpheniramine
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **1** 件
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

## クロルフェニラミン：H1受容体拮抗薬 → 鼻腔疾患 (nasal cavity disease)
{: .text-alpha }

## 一言要約

クロルフェニラミンは H1 受容体拮抗薬に分類される抗アレルギー薬です。
TxGNN モデルは**鼻腔疾患 (nasal cavity disease)** に有効である可能性を予測しています。
ただし、この疾患を対象とした臨床試験はなく、文献 8 編もすべて動物モデルまたは基礎的な研究で、エビデンスはモデル予測の段階にとどまります。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | じん麻疹／血管運動性浮腫／枯草熱／皮膚疾患に伴うそう痒（湿疹・皮膚炎、皮膚そう痒症、薬疹）／アレルギー性鼻炎／血管運動性鼻炎／感冒等上気道炎に伴うくしゃみ・鼻汁・咳嗽 |
| 予測新規適応症 | 鼻腔疾患 (nasal cavity disease) |
| TxGNN 予測スコア | 0.9953 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 21 件以上） |
| 承認番号数 | 22 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-chlorpheniramine-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（ポララミンシロップ0.04％）の効能又は効果は「じん麻疹／血管運動性浮腫／枯草熱／皮膚疾患に伴うそう痒（湿疹・皮膚炎、皮膚そう痒症、薬疹）／アレルギー性鼻炎／血管運動性鼻炎／感冒等上気道炎に伴うくしゃみ・鼻汁・咳嗽」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ポララミンシロップ0.04％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00056374、2023年10月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00056374)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-chlorpheniramine-1 -->

## この予測が妥当である理由

米国 FDA が承認した codeine phosphate and chlorpheniramine maleate（Chlorpheniramineを含む配合剤） の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「クロルフェニラミン　クロルフェニラミンはアルキルアミン系のプロピルアミン誘導体の抗ヒスタミン薬（H 1 受容体拮抗薬）であり、抗コリン作用および鎮静作用も有する。」英語原文："Chlorpheniramine Chlorpheniramine is a propylamine derivative antihistamine (H 1 -receptor antagonist) of the alkylamine class that also possesses anticholinergic and sedative activity."（[DailyMed: Tuxarin (codeine phosphate and chlorpheniramine maleate) prescribing information, Mainpointe Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a7cfab67-6087-4ab4-b7cd-4f9295413180)、版 2024-01-10、参照日 2026-11-19）。既知の情報によると、クロルフェニラミンは H1 受容体拮抗薬に分類される抗アレルギー薬です。

H1 受容体を遮断すると、ヒスタミンによる鼻の血管透過性亢進、分泌亢進、鼻閉が抑えられると考えられます。動物モデルの研究には、H1 拮抗薬としてクロルフェニラミンを用い、肥満細胞の脱顆粒で誘発した鼻閉への影響を調べたものがあります。

ただし「鼻腔疾患」は広い病名であり、具体的な病態（アレルギー性鼻炎、鼻閉など）を特定した試験はありません。機序的に適用できる可能性はありますが、ヒトでの検証は示されていません。

## 文献エビデンス

臨床試験の登録はなく、以下はすべて動物実験またはヒトの小規模な基礎研究です。この疾患を直接検証したヒト対象の治療試験は含まれていません。

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [10582118](https://pubmed.ncbi.nlm.nih.gov/10582118/) | 1999 | 動物実験 | American Journal of Rhinology | ネコの鼻閉モデルで、H1 拮抗薬クロルフェニラミンと H3 拮抗薬の併用が鼻気道抵抗の上昇を抑制 |
| [10582116](https://pubmed.ncbi.nlm.nih.gov/10582116/) | 1999 | 動物実験 | American Journal of Rhinology | ネコの鼻閉モデルで、圧式および音響式鼻腔計測により鼻腔抵抗と鼻腔形状の変化を評価 |
| [12962193](https://pubmed.ncbi.nlm.nih.gov/12962193/) | 2003 | 動物実験 | American Journal of Rhinology | ブタクサ感作イヌのアレルギー性鼻閉モデルを報告 |
| [12387934](https://pubmed.ncbi.nlm.nih.gov/12387934/) | 2002 | 動物実験 | J Pharmacol Toxicol Methods | 非侵襲的な慢性イヌ鼻閉モデルの薬理学的特性を評価 |
| [11895194](https://pubmed.ncbi.nlm.nih.gov/11895194/) | 2002 | 動物実験 | American Journal of Rhinology | 音響式鼻腔計測を用いたイヌの鼻閉モデルを開発し薬理学的に評価 |
| [10822083](https://pubmed.ncbi.nlm.nih.gov/10822083/) | 2000 | 動物実験 | Immunopharmacology | ラットのアレルギー性鼻炎モデルで H1 拮抗薬を評価 |
| [1705288](https://pubmed.ncbi.nlm.nih.gov/1705288/) | 1990 | 動物実験 | Journal of Pharmacobio-Dynamics | ブラウンノルウェーラットのアレルギー性鼻炎モデルで抗アレルギー薬を評価 |
| [2923378](https://pubmed.ncbi.nlm.nih.gov/2923378/) | 1989 | 症例集積 | Am Rev Respir Dis | ヒスタミン誘発鼻分泌物中のタンパク質の由来を評価 |

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 641410017 | クロルフェニラミンマレイン酸塩注射液 ０．５％１ｍＬ | 有効 |
| 620008736 | ポララミンドライシロップ０．２％ | 有効 |
| 620936002 | ｄ−クロルフェニラミンマレイン酸塩シロップ０．０４％「日新」 | 有効 |
| 611410187 | クロルフェニラミンマレイン酸塩錠 ４ｍｇ | 有効 |
| 620006576 | クロルフェニラミンマレイン酸塩散１％「日医工」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lic-20261201p-chlorpheniramine-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「承認記録は全 20 件で、この一覧は一部の記録に基づく可能性があります。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201p-chlorpheniramine-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：全 100 件の相互作用が検出されています。重大（Major）なものとして塩化カリウム、クエン酸カリウムがあります。中等度（Moderate）では、抗コリン作用を持つ薬剤（アトロピン、ジシクロミン、グリコピロニウムなど）、オピオイド（モルヒネ、ロペラミドなど）、ブプロピオン、メトクロプラミド、ドロナビノールなどが挙げられます。

その他の安全性情報（警告・禁忌）については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- モデルスコアは高い（0.9953）ものの、この疾患を直接検証したヒトの臨床試験や文献はなく、動物モデルと機序に関する研究のみのため、エビデンスは L5 にとどまります。
- 「鼻腔疾患」は範囲が広く、具体的な対象病態が定まっていません。

**進める場合に必要なもの：**
- 対象とする具体的な病態（アレルギー性鼻炎、鼻閉など）の特定
- ヒトを対象とした臨床試験または臨床研究のエビデンス
- 添付文書の警告・禁忌の確認（現状は未取得）
- 詳細な作用機序データ
- 剤形・投与経路の適合性の評価

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Tuxarin (codeine phosphate and chlorpheniramine maleate) prescribing information, Mainpointe Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a7cfab67-6087-4ab4-b7cd-4f9295413180) |
| 2026-12-01 | 「承認記録は全 20 件で、この一覧は一部の記録に基づく可能性があります。」→（削除） | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→じん麻疹／血管運動性浮腫／枯草熱／皮膚疾患に伴うそう痒（湿疹・皮膚炎、皮膚そう痒症、薬疹）… | 訂正 | [添付文書（効能又は効果）：ポララミンシロップ0.04％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00056374、2023年10月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00056374)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：アレルギン、ネオレスタミン、ネオレスタミンコーワ、ネオレスタール、ビスミラー

**販売名（規格別）**：クロルフェニラミンマレイン酸塩、クロルフェニラミンマレイン酸塩散 1%、クロルフェニラミンマレイン酸塩散1%、クロルフェニラミンマレイン酸塩注射液 0.2%1mL、クロルフェニラミンマレイン酸塩注射液 0.5%1mL、クロルフェニラミンマレイン酸塩注射液 1%1mL、クロルフェニラミンマレイン酸塩錠 2mg、クロルフェニラミンマレイン酸塩錠 4mg、ネオレスタミンコーワ散1%
<!-- brand-names:end -->

