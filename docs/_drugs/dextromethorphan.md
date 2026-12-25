---
layout: default
title: Dextromethorphan
parent: モデル予測のみ
nav_order: 91
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-01
description: "Dextromethorphan：予測新適応症は鼻腔疾患 (nasal cavity disease)（エビデンスレベル L5）。既存適応症：感冒、気管支炎、気管支拡張症、肺炎、上気道炎などに伴う咳嗽"
monitor_inn: "Dextromethorphan"
predicted_indications: ["nasal cavity disease", "faucial diphtheria", "trigeminal autonomic cephalalgia", "cervical disc degenerative disorder", "allergic urticaria"]
---

# Dextromethorphan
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

## デキストロメトルファン：鎮咳薬（気管支拡張症）から鼻腔疾患へ
{: .text-alpha }

## 一言要約

デキストロメトルファンは、日本で鎮咳薬として使われてきた薬で、承認されている効能・効果は感冒、急性・慢性気管支炎、気管支拡張症、肺炎、肺結核、上気道炎に伴う咳嗽などです。
TxGNN モデルは**鼻腔疾患 (nasal cavity disease)** に有効である可能性を予測していますが、関連する臨床試験と文献は **0 件**で、予測スコアのみが根拠です。

<!-- review:begin jp-lic-20261201o-dextromethorphan-3 -->

> **確認による訂正（2026-12-01）**：元の記載は「承認適応症は気管支拡張症に伴う咳です。」でした。訂正：メジコン錠15mg の添付文書の効能・効果は「感冒、急性気管支炎、慢性気管支炎、気管支拡張症、肺炎、肺結核、上気道炎（咽喉頭炎、鼻カタル）に伴う咳嗽」と「気管支造影術および気管支鏡検査時の咳嗽」で、気管支拡張症に限られません（2026-12-01 確認）。出典：[添付文書（効能または効果）：メジコン錠15mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00052400）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00052400)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-dextromethorphan-3 -->

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 感冒、急性・慢性気管支炎、気管支拡張症、肺炎、肺結核、上気道炎に伴う咳嗽、気管支造影術および気管支鏡検査時の咳嗽 |
| 予測新規適応症 | 鼻腔疾患 (nasal cavity disease) |
| TxGNN 予測スコア | 0.9998 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 7 件／全 7 件） |
| 承認番号数 | 7 件（有効 7 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201o-dextromethorphan-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／鎮咳薬（気管支拡張症）」でした。訂正：添付文書（メジコン錠15mg）の効能・効果は「感冒、急性・慢性気管支炎、気管支拡張症、肺炎、肺結核、上気道炎に伴う咳嗽、気管支造影術および気管支鏡検査時の咳嗽」です。「鎮咳薬（気管支拡張症）」は効能・効果ではなく薬効分類の名称（KEGG の薬効分類）です（2026-12-01 確認）。出典：[添付文書（効能または効果）：メジコン錠15mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00052400）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00052400)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-dextromethorphan-1 -->

## この予測が妥当である理由

米国 FDA が承認した dextromethorphan hydrobromide, bupropion hydrochloride（Dextromethorphanを含む配合剤） の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「デキストロメトルファンは、NMDA受容体（イオンチャネル型グルタミン酸受容体）の不競合的拮抗薬であり、シグマ-1受容体作動薬である。MDD及びアルツハイマー病による認知症に伴う激越の治療におけるデキストロメトルファンの作用機序は明らかではない。」英語原文："Dextromethorphan is an uncompetitive antagonist of the NMDA receptor (an ionotropic glutamate receptor) and a sigma-1 receptor agonist. The mechanism of dextromethorphan in the treatment of MDD and agitation associated with dementia due to Alzheimer’s disease is unclear."（[DailyMed: Auvelity (dextromethorphan hydrobromide, bupropion hydrochloride) prescribing information, Axsome Therapeutics, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dcefda7c-9a68-278e-e053-2995a90aec79)、版 2026-08-17、参照日 2026-11-19）。ただし、デキストロメトルファンは NMDA 受容体拮抗作用とシグマ-1 受容体作動作用を持ち、脳幹の咳中枢に働いて咳反射を抑える中枢性鎮咳薬として知られています。

既存適応症は気管支拡張症に伴う咳で、予測された鼻腔疾患は同じ上気道・呼吸器領域にあります。ただし、鼻腔病変そのものに作用する機序を示すデータは、今回まとめたデータの中にありません。

<!-- review:begin jp-lic-20261201o-dextromethorphan-4 -->

> **確認による注記（2026-12-01）**：注記：この推論は既存適応症を気管支拡張症に伴う咳だけとしていますが、添付文書の効能・効果は感冒、急性・慢性気管支炎、気管支拡張症、肺炎、肺結核、上気道炎（咽喉頭炎、鼻カタル）に伴う咳嗽などです。予測そのものとエビデンスレベルは変えていません（2026-12-01 確認）。出典：[添付文書（効能または効果）：メジコン錠15mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00052400）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00052400)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-dextromethorphan-4 -->

そのため、この予測は TxGNN スコアのみに依存しており、機序面の裏付けは弱いと判断します。

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 621369301 | デキストロメトルファン臭化水素酸塩細粒１０％「ツルハラ」 | 有効 |
| 612220325 | メジコン錠１５ｍｇ | 有効 |
| 620374001 | デキストロメトルファン臭化水素酸塩錠１５ｍｇ「ツルハラ」 | 有効 |
| 620374101 | デキストロメトルファン臭化水素酸塩錠１５ｍｇ「トーワ」 | 有効 |
| 620374204 | デキストロメトルファン臭化水素酸塩錠１５ｍｇ「ＮＰ」 | 有効 |

上表はデータ上の 7 件のうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lic-20261201s-dextromethorphan-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「7 件の承認のうち 7 件が有効です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-dextromethorphan-1 -->

<!-- review:begin jp-lf-20261225-dextromethorphan-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Dextromethorphan のデータには医薬品コードが 7 件あり、うち有効が 7 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 細粒１０％「ツルハラ」 | 1 |
| 規格・剤形 | 錠１５ｍｇ | 1 |
| 規格・剤形 | 錠１５ｍｇ「ツルハラ」 | 1 |
| 規格・剤形 | 錠１５ｍｇ「トーワ」 | 1 |
| 規格・剤形 | 錠１５ｍｇ「ＮＰ」 | 1 |
| 規格・剤形 | シロップ | 1 |
| 規格・剤形 | 散１０％ | 1 |
| 単剤／配合剤 | 単剤 | 6 |
| 単剤／配合剤 | 配合剤 | 1 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 7 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-dextromethorphan-1 -->

## 安全性に関する考慮事項

- **薬物相互作用（重大）**：デキスフェンフルラミン、ドラセトロン、フェンフルラミン、グラニセトロン、ロルカセリン、オンダンセトロン、パロノセトロン、シブトラミン。セロトニン系やQT延長に関わる薬剤が中心です。
- **薬物相互作用（中等度）**：ブプロピオン、モルヒネ、シメチジン、ドロナビノール、エリグルスタット、メトクロプラミド、オピウム、フェンテルミンなど。
- **知識グラフ上の禁忌関連疾患**（添付文書の記載ではありません）：高血圧、QT延長症候群、torsades de pointes、肝不全・肝疾患、てんかん、COPD、腎疾患、膵炎、消化性潰瘍、糖尿病、甲状腺機能低下症、副腎皮質機能不全、前立腺肥大症、血小板減少症など。

警告・禁忌の正式な情報は、添付文書で確認してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測スコアは高いものの、鼻腔疾患に関する臨床試験・文献がなく、機序的な裏付けもありません。エビデンスはモデル予測のみ（L5）です。なお、スコアは TxGNN モデル（深層学習）によるもので、モデルが学習した関連疾患間の類似性を反映している可能性があり、生物学的エビデンスではありません。日本での件数と状態はクイック概要と日本市販情報の表にあります。

<!-- review:begin jp-lic-20261201s-dextromethorphan-2 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では市販されており、7 件の承認すべてが有効です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-dextromethorphan-2 -->

**進める場合に必要なもの：**
- 鼻腔疾患に対する作用機序の検討と、関連する前臨床・臨床データの収集
- PMDA 添付文書の警告・禁忌の取得と、安全性評価
- 作用機序（MOA）データの補完
- 剤形・投与経路の適合性の確認
- 販売再開の可否を含む、日本での規制上の位置づけの確認

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Auvelity (dextromethorphan hydrobromide, bupropion hydrochloride) prescribing information, Axsome Therapeutics, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dcefda7c-9a68-278e-e053-2995a90aec79) |
| 2026-12-01 | 「7 件の承認のうち 7 件が有効です。」→（削除） | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 「日本では市販されており、7 件の承認すべてが有効です。」→日本での件数と状態はクイック概要と日本市販情報の表にあります。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：鎮咳薬（気管支拡張症）→感冒、急性・慢性気管支炎、気管支拡張症、肺炎、肺結核、上気道炎に伴う咳嗽、気管支… | 訂正 | [添付文書（効能または効果）：メジコン錠15mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00052400）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00052400)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：鎮咳薬（気管支拡張症）→感冒、気管支炎、気管支拡張症、肺炎、上気道炎などに伴う咳嗽 | 訂正 | [添付文書（効能または効果）：メジコン錠15mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00052400）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00052400)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 「承認適応症は気管支拡張症に伴う咳」→感冒、気管支炎、気管支拡張症などに伴う咳嗽 | 訂正 | [添付文書（効能または効果）：メジコン錠15mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00052400）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00052400)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 「既存適応症は気管支拡張症に伴う咳」という前提に注記 | 注記を追加 | [添付文書（効能または効果）：メジコン錠15mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00052400）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00052400)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 7 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：メジコン

**販売名（規格別）**：デキストロメトルファン臭化水素酸塩細粒10%、デキストロメトルファン臭化水素酸塩錠15mg、メジコン散10%、メジコン錠15mg

**配合剤（この成分を含む）**：メジコン配合シロップ
<!-- brand-names:end -->

