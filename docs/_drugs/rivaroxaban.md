---
layout: default
title: Rivaroxaban
parent: モデル予測のみ
nav_order: 268
evidence_level: L5
indication_count: 4
monitor_inn: "Rivaroxaban"
predicted_indications: ["rheumatoid arthritis", "gout", "HIV infectious disease", "brachydactyly-syndactyly syndrome"]
last_modified_at: 2026-12-01
description: "Rivaroxaban：予測新適応症は関節リウマチ (Rheumatoid Arthritis)（エビデンスレベル L5）。既存適応症：非弁膜症性心房細動患者における虚血性脳卒中及び全身性塞栓症の発症抑制、静脈血栓塞栓症の治療及び再発抑制"
---

# Rivaroxaban
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **4** 件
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

## リバーロキサバン：抗血栓薬（第Xa因子阻害薬）から関節リウマチへ
{: .text-alpha }

## 一言要約

リバーロキサバンは第Xa因子阻害薬で、元々は抗血栓薬として使用されていました。
TxGNN モデルは**関節リウマチ (Rheumatoid Arthritis)** に有効である可能性を予測していますが、現時点で関連する臨床試験は **0 件**、直接の裏付けとなる文献もなく、**モデル予測の段階**にとどまります。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 非弁膜症性心房細動患者における虚血性脳卒中及び全身性塞栓症の発症抑制、静脈血栓塞栓症（深部静脈血栓症及び肺血栓塞栓症）の治療及び再発抑制（小児はほかにFontan手術施行後における血栓・塞栓形成の抑制） |
| 予測新規適応症 | 関節リウマチ (Rheumatoid Arthritis) |
| TxGNN 予測スコア | 0.9957 |
| エビデンスレベル | L5（モデル予測のみ。データ上の暫定評価は L4） |
| 日本市販状況 | 販売中（有効な承認 29 件以上） |
| 承認番号数 | 29 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201o-rivaroxaban-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／抗血栓薬、第Xa因子阻害薬」でした。訂正：添付文書（イグザレルト錠10mg）の効能・効果は「非弁膜症性心房細動患者における虚血性脳卒中及び全身性塞栓症の発症抑制、静脈血栓塞栓症（深部静脈血栓症及び肺血栓塞栓症）の治療及び再発抑制（小児はほかにFontan手術施行後における血栓・塞栓形成の抑制）」です。「抗血栓薬、第Xa因子阻害薬」は効能・効果ではなく薬効分類の名称（KEGG の薬効分類）です（2026-12-01 確認）。出典：[添付文書（効能または効果）：イグザレルト錠10mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00060251）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00060251)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-rivaroxaban-1 -->

## この予測が妥当である理由

米国 FDA が承認した Rivaroxaban の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「XARELTOはFXaの選択的阻害薬である。その活性発現に補因子(アンチトロンビンIIIなど)を必要としない。リバーロキサバンは遊離FXa及びプロトロンビナーゼ活性を阻害する。リバーロキサバンは血小板凝集に対する直接的な作用を有しないが、トロンビンにより誘発される血小板凝集を間接的に阻害する。」英語原文："XARELTO is a selective inhibitor of FXa. It does not require a cofactor (such as Anti-thrombin III) for activity. Rivaroxaban inhibits free FXa and prothrombinase activity. Rivaroxaban has no direct effect on platelet aggregation, but indirectly inhibits platelet aggregation induced by thrombin."（[DailyMed: Xarelto (rivaroxaban) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10db92f9-2300-4a80-836b-673e1ae91610)、版 2026-09-10、参照日 2026-11-19）。既知の情報によると、リバーロキサバンは第Xa因子を阻害する抗凝固薬であり、血栓症の予防・治療で用いられてきました。

関節リウマチを含む自己免疫疾患では血液凝固が亢進しやすく、トロンビンが炎症に関与することが知られています。第Xa因子阻害によりトロンビン介在性の炎症を多少弱める可能性はあります。ただし、関節リウマチに対する疾患修飾作用を示す直接的な証拠はなく、機序的な関連は仮説の域を出ません。

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [33141212](https://pubmed.ncbi.nlm.nih.gov/33141212/) | 2020 | Review | JAMA | 下肢静脈血栓塞栓症の診断と治療に関するレビュー。関節リウマチへの有効性は扱っていない |
| [34175144](https://pubmed.ncbi.nlm.nih.gov/34175144/) | 2021 | Review | La Revue de médecine interne | 自己免疫疾患におけるトロンビン生成試験。過凝固状態の評価に関する内容 |
| [29621248](https://pubmed.ncbi.nlm.nih.gov/29621248/) | 2018 | Cohort | PLoS One | 非弁膜症性心房細動におけるリバーロキサバンとアピキサバンの服薬アドヒアランス比較 |
| [41918541](https://pubmed.ncbi.nlm.nih.gov/41918541/) | 2026 | Case series | Cureus | 関節リウマチでステロイド内服中の高齢女性における周術期血栓塞栓性脳梗塞の症例報告 |

いずれも関節リウマチに対するリバーロキサバンの有効性を直接示すものではありません。なお、関連する臨床試験の登録は現在ありません。

<!-- review:begin jp-lt-20261225-rivaroxaban-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Rivaroxaban を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT02642419](https://clinicaltrials.gov/study/NCT02642419) | Atrial Fibrillation and Ischemic Events With Rivaroxaban in Patients With Stable Coronary Artery Disease Study | Phase 4 | Unknown | 2200 | Japan Cardiovascular Research Foundation | 2015-01 – 2017-12 |
| [NCT02024230](https://clinicaltrials.gov/study/NCT02024230) | Rivaroxaban Estimation With Warfarin in Atrial Fibrillation Patients With Coronary Stent Implantation Study (REWRAPS) | Phase 4 | Completed | 500 | Yukio Ozaki | 2014-01 – 2022-12 |
| [NCT02331602](https://clinicaltrials.gov/study/NCT02331602) | Anti-inflammatory Effects of Rivaroxaban Versus Dabigatran | Phase 4 | Unknown | 200 | Ashigara Kami Hospital • Chigasaki Municipal Hospital • Fujisawa City Hospital ほか 13 施設 | 2013-07 – 2015-12 |
| [NCT01776424](https://clinicaltrials.gov/study/NCT01776424) | Rivaroxaban for the Prevention of Major Cardiovascular Events in Coronary or Peripheral Artery Disease | Phase 3 | Completed | 27395 | Nagoya • Toyoake • Kisarazu ほか 33 施設 | 2013-02-28 – 2021-06-15 |
| [NCT00809965](https://clinicaltrials.gov/study/NCT00809965) | An Efficacy and Safety Study for Rivaroxaban in Patients With Acute Coronary Syndrome | Phase 3 | Completed | 15526 | Anan • Fukui • Fukuoka ほか 35 施設 | 2008-11 – 2011-09 |
| [NCT00571649](https://clinicaltrials.gov/study/NCT00571649) | Venous Thromboembolic Event (VTE) Prophylaxis in Medically Ill Patients | Phase 3 | Completed | 8101 | Ichinomiya • Kasugai • Ōbu ほか 30 施設 | 2007-12 – 2010-11 |
| [NCT02313909](https://clinicaltrials.gov/study/NCT02313909) | Rivaroxaban Versus Aspirin in Secondary Prevention of Stroke and Prevention of Systemic Embolism in Patients With Recent Embolic Stroke of Undetermine… | Phase 3 | Terminated | 7213 | Nagoya • Okazaki • Seto ほか 32 施設 | 2014-12-23 – 2018-02-15 |
| [NCT07318610](https://clinicaltrials.gov/study/NCT07318610) | Reducing Adverse Vascular Outcomes With Factor XI Inhibition in Adult Participants With Peripheral Artery Disease | Phase 3 | Recruiting | 7050 | Kita Harima Medical Center • The Sakakibara Heart Institute of Okayama • Osaka Keisatsu Hospital | 2026-07-10 – 2029-11-16 |
| [NCT02504216](https://clinicaltrials.gov/study/NCT02504216) | Efficacy and Safety of Rivaroxaban in Reducing the Risk of Major Thrombotic Vascular Events in Subjects With Symptomatic Peripheral Artery Disease Und… | Phase 3 | Completed | 6564 | Nagakute • Matsuyama • Kitakyushu ほか 37 施設 | 2015-08-18 – 2020-01-09 |
| [NCT01877915](https://clinicaltrials.gov/study/NCT01877915) | A Study to Assess the Effectiveness and Safety of Rivaroxaban in Reducing the Risk of Death, Myocardial Infarction or Stroke in Participants With Hear… | Phase 3 | Completed | 5081 | Aichi • Chiba • Chikushino-shi ほか 48 施設 | 2013-09-10 – 2018-04-19 |
| [NCT00494871](https://clinicaltrials.gov/study/NCT00494871) | Efficacy and Safety of Rivaroxaban for the Prevention of Stroke in Subjects With Non-Valvular Atrial Fibrillation | Phase 3 | Completed | 1280 | Kasugai • Nagoya • Okazaki ほか 113 施設 | 2007-06 – 2010-01 |
| [NCT02234843](https://clinicaltrials.gov/study/NCT02234843) | EINSTEIN Junior: Oral Rivaroxaban in Children With Venous Thrombosis | Phase 3 | Completed | 500 | Ōbu • Azumino • Bunkyo-ku | 2014-11-13 – 2019-01-30 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 27 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-rivaroxaban-1 -->

## 日本市販情報

主なものは以下のとおりです。

<!-- review:begin jp-lic-20261106-rivaroxaban-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「現在有効な承認はなく、20 件すべてが取消済みです。主なものは以下のとおりです。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-rivaroxaban-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622068301 | イグザレルト錠１０ｍｇ | 有効 |
| 622068401 | イグザレルト錠１５ｍｇ | 有効 |
| 622972701 | リバーロキサバン錠１０ｍｇ「バイエル」 | 有効 |
| 622972801 | リバーロキサバン錠１５ｍｇ「バイエル」 | 有効 |
| 622973701 | リバーロキサバン錠１０ｍｇ「サワイ」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-rivaroxaban-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Rivaroxaban のデータには医薬品コードが 29 件あり、うち有効が 29 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠１５ｍｇ「サワイ」 | 2 |
| 規格・剤形 | 錠１５ｍｇ | 2 |
| 規格・剤形 | 錠１０ｍｇ「バイエル」 | 2 |
| 規格・剤形 | 錠１５ｍｇ「バイエル」 | 2 |
| 規格・剤形 | 錠１０ｍｇ「サワイ」 | 2 |
| 規格・剤形 | 錠１０ｍｇ（選） | 2 |
| 規格・剤形 | 錠１５ｍｇ（選） | 2 |
| 規格・剤形 | 錠１０ｍｇ「トーワ」 | 1 |
| 規格・剤形 | ほか 14 種類 | 14 |
| 単剤／配合剤 | 単剤 | 29 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 29 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-rivaroxaban-1 -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連疾患**：肝不全、腎疾患、尿管膿瘍、肝疾患、胆嚢疾患、血液凝固疾患（添付文書の記載ではなく、モデルの知識グラフに基づく情報）
- **薬物相互作用**（合計 100 件、うち主要なもの）：
  - 重大（Major）：アセチルサリチル酸（アスピリン）、コビシスタット、デフェラシロクス、イブリツモマブ チウキセタン、トシツモマブ (I-131)
  - 中等度（Moderate）：アプレピタント、デキサメタゾン、シメチジン、クラリスロマイシン、ミコナゾールなど

出血リスクのある併用薬には特に注意が必要です。詳細は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
関節リウマチに対する臨床試験も直接的な文献もなく、予測はモデルのスコアのみに基づいています。機序的な関連も仮説にとどまり、出血リスクを伴う薬剤であることから、現時点で再利用を進める根拠は不十分です。

**進める場合に必要なもの：**
- 詳細な作用機序データの取得
- 添付文書（警告・禁忌）の確認と安全性スクリーニング
- 関節リウマチにおけるトロンビン/第Xa因子の役割を検証する前臨床・機序研究
- 出血リスクと便益を評価する探索的臨床試験の設計
- 日本での承認状況（件数と状態はクイック概要と日本市販情報の表を参照）の確認

<!-- review:begin jp-lic-20261201s-rivaroxaban-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本で販売されており、有効な承認が20件あることの確認」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-rivaroxaban-1 -->

## 補足：他の予測候補について

上位 10 件の予測のうち、他の候補も現時点ではいずれも Hold です。

- **HIV 感染症（スコア 0.9917）**：リバーロキサバンに抗ウイルス作用はなく、文献は HIV 患者での抗凝固薬の安全性（リトナビル/コビシスタットとの相互作用による出血リスク）に関するものです。治療適応ではなく薬物相互作用の問題です。
- **痛風、短指趾合指症候群、コロボーマ性小眼球症、硬化性胆管炎、全身性肥満細胞症（含むくすぶり型）、ネコ後天性免疫不全症候群、サル免疫不全ウイルス感染症**：機序的根拠や直接的な研究がなく、モデル予測のみ（L5）です。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「現在有効な承認はなく、20 件すべてが取消済みです」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Xarelto (rivaroxaban) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10db92f9-2300-4a80-836b-673e1ae91610) |
| 2026-12-01 | 「- 日本で販売されており、有効な承認が20件あることの確認」→- 日本での承認状況（件数と状態はクイック概要と日本市販情報の表を参照）の確認 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：抗血栓薬、第Xa因子阻害薬→非弁膜症性心房細動患者における虚血性脳卒中及び全身性塞栓症の発症抑制、静脈血栓塞… | 訂正 | [添付文書（効能または効果）：イグザレルト錠10mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00060251）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00060251)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：抗血栓薬、第Xa因子阻害薬→非弁膜症性心房細動患者における虚血性脳卒中及び全身性塞栓症の発症抑制、静脈血栓塞… | 訂正 | [添付文書（効能または効果）：イグザレルト錠10mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00060251）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00060251)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 29 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 12 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：イグザレルト

**販売名（規格別）**：イグザレルトOD錠10mg、イグザレルトOD錠15mg、イグザレルト錠10mg、イグザレルト錠15mg、リバーロキサバンOD錠10mg、リバーロキサバンOD錠15mg、リバーロキサバン錠10mg、リバーロキサバン錠15mg
<!-- brand-names:end -->

