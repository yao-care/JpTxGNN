---
layout: default
title: Ketoprofen
parent: モデル予測のみ
nav_order: 171
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-01
description: "Ketoprofen：予測新適応症は肢端中間異形成症 Hunter-Thompson 型 (acromesomelic dysplasia…（エビデンスレベル L5）。既存適応症：変形性関節症、腰痛症、関節リウマチ、外傷・手術後などの鎮痛・消炎、痛風発作の鎮痛（筋注）など"
monitor_inn: "Ketoprofen"
predicted_indications: ["acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome", "myosclerosis", "brachyolmia", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachydactyly-syndactyly syndrome", "pseudoachondroplasia", "WHIM syndrome", "juvenile arthritis due to defect in LACC1"]
---

# Ketoprofen
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **9** 件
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

## ケトプロフェン：痛風発作・関節リウマチから先端中肢異形成 Hunter-Thompson 型へ
{: .text-alpha }

## 一言要約

ケトプロフェンは、元々痛風発作や関節リウマチなどの鎮痛・抗炎症・解熱に使用されてきた COX 阻害薬（NSAID）です。
TxGNN モデルは**肢端中間異形成症 Hunter-Thompson 型 (acromesomelic dysplasia, Hunter-Thompson type)** に有効である可能性を予測していますが、関連する臨床試験・文献は **0 件**で、モデル予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 外用剤：変形性関節症、肩関節周囲炎、腱・腱鞘炎、筋肉痛、外傷後の腫脹・疼痛、腰痛症などの鎮痛・消炎、関節リウマチにおける関節局所の鎮痛／坐剤：関節リウマチ、変形性関節症、腰痛症などの鎮痛・消炎・解熱、外傷・手術後の鎮痛・消炎／筋注：術後、外傷、各種癌、痛風発作、症候性神経痛における鎮痛・消炎、緊急の解熱 |
| 予測新規適応症 | 肢端中間異形成症 Hunter-Thompson 型 (acromesomelic dysplasia, Hunter-Thompson type) |
| TxGNN 予測スコア | 0.9998 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 22 件以上） |
| 承認番号数 | 25 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201o-ketoprofen-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／鎮痛薬・抗炎症薬・解熱薬（痛風発作、関節リウマチ）」でした。訂正：添付文書（モーラスパップXR240mg、セクターローション3％、ケトプロフェン坐剤50mg「日新」ほか）の効能・効果は「外用剤：変形性関節症、肩関節周囲炎、腱・腱鞘炎、筋肉痛、外傷後の腫脹・疼痛、腰痛症などの鎮痛・消炎、関節リウマチにおける関節局所の鎮痛／坐剤：関節リウマチ、変形性関節症、腰痛症などの鎮痛・消炎・解熱、外傷・手術後の鎮痛・消炎／筋注：術後、外傷、各種癌、痛風発作、症候性神経痛における鎮痛・消炎、緊急の解熱」です。「鎮痛薬・抗炎症薬・解熱薬（痛風発作、関節リウマチ）」は効能・効果ではなく薬効分類の名称（KEGG の薬効分類）です（2026-12-01 確認）。出典：[添付文書（効能または効果）：モーラスパップXR240mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00066556）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00066556)；[添付文書（効能または効果）：セクターローション3％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00054304）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00054304)；[添付文書（効能または効果）：ケトプロフェン坐剤50mg「日新」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00063382）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00063382)；[添付文書（効能または効果）：ケトプロフェン筋注50mg「日新」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00065618）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00065618)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-ketoprofen-1 -->

## この予測が妥当である理由

米国 FDA が承認した Ketoprofen の添付文書（Prescribing Information）の「Clinical Pharmacology」の項によると（非公式訳）、「抗炎症モデルにおいて、ケトプロフェンはプロスタグランジン及びロイコトリエンの合成に対する阻害作用、抗ブラジキニン活性、並びにリソソーム膜安定化作用を有することが示されている。しかしながら、その作用機序は、他の非ステロイド性抗炎症薬と同様に、完全には解明されていない。」英語原文："In anti-inflammatory models ketoprofen has been shown to have inhibitory effects on prostaglandin and leukotriene synthesis, to have antibradykinin activity, as well as to have lysosomal membrane-stabilizing action. However, its mode of action, like that of other non-steroidal anti-inflammatory drugs, is not fully understood."（[DailyMed: Orudis (ketoprofen) prescribing information, Allegis Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=47d0b808-7142-c7a9-e063-6394a90a6e0d)、版 2026-01-07、参照日 2026-11-19）。既知の情報によると、ケトプロフェンはシクロオキシゲナーゼ（COX）阻害作用を持つ NSAID で、プロスタグランジン合成を抑えることで鎮痛・抗炎症・解熱作用を示します。

一方、Hunter-Thompson 型の先端中肢異形成は、GDF5 の異常による骨格形成異常です。COX 阻害との間に妥当な機序的関連は見つかっておらず、このスコアは TxGNN モデル（深層学習）が出力したもので、モデルが学習した関連疾患間の類似性を反映している可能性があるものの、生物学的な証拠ではありません。仮に使用するとしても、関節痛への対症的な効果にとどまると考えられます。

なお、予測上位 10 件には、機序的な妥当性が比較的高いものとして「脊椎関節症（感受性）」（スコア 0.9986）があります。NSAID は脊椎関節炎の標準的な対症療法ですが、これについても試験や文献は確認されておらず、エビデンスはモデル予測のみです。

## 日本市販情報

件数と状態はクイック概要と下表のとおりです。主な承認は以下のとおりです。

<!-- review:begin jp-lic-20261201s-ketoprofen-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では、ケトプロフェンは販売されており、20 件の承認が有効です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-ketoprofen-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620007796 | ミルタックスパップ３０ｍｇ １０ｃｍ×１４ｃｍ | 薬価削除（2026-03-31） |
| 620007804 | モーラステープＬ４０ｍｇ １０ｃｍ×１４ｃｍ | 有効 |
| 622906000 | ケトプロフェン５０ｍｇ坐剤 | 有効 |
| 622748900 | ケトプロフェン５０ｍｇ注射液 | 薬価削除（2026-03-31） |
| 620114603 | ケトプロフェン坐剤５０ｍｇ「日新」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-ketoprofen-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Ketoprofen のデータには医薬品コードが 25 件あり、うち有効が 22 件、薬価基準から削除済みが 3 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | テープ２０ｍｇ ７ｃｍ×１０ｃｍ（選） | 1 |
| 規格・剤形 | パップ３０ｍｇ「三和」 １０ｃｍ×１４ｃｍ | 1 |
| 規格・剤形 | テープＬ４０ｍｇ １０ｃｍ×１４ｃｍ | 1 |
| 規格・剤形 | テープ４０ｍｇ「三和」 １０ｃｍ×１４ｃｍ | 1 |
| 規格・剤形 | パップ３０ｍｇ「ラクール」 １０ｃｍ×１４ｃｍ | 1 |
| 規格・剤形 | テープ４０ｍｇ「トーワ」 １０ｃｍ×１４ｃｍ | 1 |
| 規格・剤形 | テープ４０ｍｇ「パテル」 １０ｃｍ×１４ｃｍ | 1 |
| 規格・剤形 | 坐剤 | 1 |
| 規格・剤形 | ほか 12 種類 | 12 |
| 単剤／配合剤 | 単剤 | 22 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 22 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-ketoprofen-1 -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連疾患**（添付文書ではなくモデルの知識グラフに基づく）：高血圧、肝不全、腎疾患、消化性潰瘍（活動性を含む）、血液凝固障害、心筋梗塞、冠動脈血栓症、ヘモグロビン異常症、心血管疾患・心疾患など。
- **薬物相互作用**（合計 100 件のうち主なもの）：
  - 中等度：アセチルサリチル酸、副腎皮質ステロイド（ヒドロコルチゾン、デキサメタゾン、ベタメタゾン、トリアムシノロン、ブデソニド）、メトホルミン、グリメピリド、クロルプロパミド、メサラジン、バルサラジド、ナルトレキソン、クエン酸カリウム、炭酸水素カリウム など
  - 軽度：ファモチジン、ラニチジン、シメチジン、リナクロチド

警告・禁忌の詳細は、添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 予測は TxGNN のモデルスコアのみに基づき、臨床試験・文献がなく、GDF5 欠損に起因する疾患と COX 阻害の間に機序的な関連も認められません。
- 日本での件数と状態はクイック概要と日本市販情報の表にあります。

<!-- review:begin jp-lic-20261201s-ketoprofen-2 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本ではケトプロフェンが販売されており、20 件の承認が有効です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-ketoprofen-2 -->

**進める場合に必要なもの：**
- 詳細な作用機序データ（MOA）の取得
- 添付文書の警告・禁忌情報の確認（PMDA）
- 機序的妥当性が比較的高い候補（脊椎関節症など）への優先順位の見直しと、文献・試験の調査
- 前臨床での機序検証と、剤形・投与経路の適合性評価

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Orudis (ketoprofen) prescribing information, Allegis Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=47d0b808-7142-c7a9-e063-6394a90a6e0d) |
| 2026-12-01 | 「日本では、ケトプロフェンは販売されており、20 件の承認が有効です。」→件数と状態はクイック概要と下表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 「- 日本ではケトプロフェンが販売されており、20 件の承認が有効です。」→- 日本での件数と状態はクイック概要と日本市販情報の表にあります。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：鎮痛薬・抗炎症薬・解熱薬（痛風発作、関節リウマチ）→外用剤：変形性関節症、肩関節周囲炎、腱・腱鞘炎、筋肉痛、外傷後の腫脹・疼痛、腰痛… | 訂正 | [添付文書（効能または効果）：モーラスパップXR240mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00066556）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00066556)；[添付文書（効能または効果）：セクターローション3％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00054304）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00054304)；[添付文書（効能または効果）：ケトプロフェン坐剤50mg「日新」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00063382）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00063382)；[添付文書（効能または効果）：ケトプロフェン筋注50mg「日新」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00065618）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00065618)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：鎮痛薬・抗炎症薬・解熱薬（痛風発作、関節リウマチ）→変形性関節症、腰痛症、関節リウマチ、外傷・手術後などの鎮痛・消炎、痛風発作の鎮痛… | 訂正 | [添付文書（効能または効果）：モーラスパップXR240mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00066556）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00066556)；[添付文書（効能または効果）：セクターローション3％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00054304）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00054304)；[添付文書（効能または効果）：ケトプロフェン坐剤50mg「日新」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00063382）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00063382)；[添付文書（効能または効果）：ケトプロフェン筋注50mg「日新」（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00065618）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00065618)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 22 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：セクター、ミルタックス、モーラス

**販売名（規格別）**：ケトプロフェン(120mg)10cm×14cm貼付剤、ケトプロフェン(20mg)7cm×10cm貼付剤、ケトプロフェン(30mg)10cm×14cm貼付剤、ケトプロフェン(40mg)10cm×14cm貼付剤、ケトプロフェン50mg坐剤、ケトプロフェン50mg注射液、ケトプロフェンテープ20mg 7cm×10cm、ケトプロフェンテープ40mg 10cm×14cm、ケトプロフェンテープS20mg 7cm×10cm、ケトプロフェンパップ30mg 10cm×14cm、ケトプロフェンパップXR120mg 10×14cm、ケトプロフェン坐剤50mg、ケトプロフェン坐剤75mg、ケトプロフェン筋注50mg、ミルタックスパップ30mg 10cm×14cm、モーラステープ20mg 7cm×10cm、モーラステープL40mg 10cm×14cm、モーラスパップ30mg 10cm×14cm、モーラスパップXR120mg 10cm×14cm
<!-- brand-names:end -->

