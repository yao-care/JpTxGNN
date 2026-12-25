---
layout: default
title: Heparin
parent: モデル予測のみ
nav_order: 174
evidence_level: L5
indication_count: 2
monitor_inn: "Heparin"
predicted_indications: ["thrombophilia due to protein C deficiency, autosomal recessive", "primary release disorder of platelets"]
last_modified_at: 2026-12-01
description: "Heparin：予測新適応症は常染色体劣性プロテインC欠損による血栓性素因 (thrombophilia due to protein C deficiency, autosomal recessive)（エビデンスレベル L5）。薬価基準の品目：18 件以上"
---

# Heparin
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

## ヘパリン：抗凝固薬（アンチトロンビン依存性の凝固抑制）→ 常染色体劣性プロテインC欠損による血栓性素因 (thrombophilia due to protein C deficiency, autosomal recessive)
{: .text-alpha }

## 一言要約

ヘパリンは抗凝固薬で、アンチトロンビンの作用を増強して凝固反応を抑える薬です。
TxGNN モデルは**常染色体劣性プロテインC欠損による血栓性素因 (thrombophilia due to protein C deficiency, autosomal recessive)** に有効である可能性を予測しています（スコア 0.9929）。
ただし、この疾患を直接検討した臨床試験・文献は、今回まとめたデータには含まれておらず、**モデル予測のみ**の段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 血液体外循環時における灌流血液の凝固防止、汎発性血管内血液凝固症候群の治療、血管カテーテル挿入時・輸血及び血液検査の際の血液凝固の防止、血栓塞栓症の治療及び予防／血液透析の体外循環装置使用時の血液凝固の防止（透析用製剤）／静脈内留置ルート内の血液凝固の防止（ロック用製剤） |
| 予測新規適応症 | 常染色体劣性プロテインC欠損による血栓性素因 (thrombophilia due to protein C deficiency, autosomal recessive) |
| TxGNN 予測スコア | 0.9929 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 18 件以上） |
| 承認番号数 | 18 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-heparin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（ヘパリンCa注射液2万単位／20mL「サワイ」、ヘパフィルド透析用150単位／mLシリンジ20mL、ヘパフラッシュ10単位／mLシリンジ5mL）の効能又は効果は「血液体外循環時における灌流血液の凝固防止、汎発性血管内血液凝固症候群の治療、血管カテーテル挿入時・輸血及び血液検査の際の血液凝固の防止、血栓塞栓症の治療及び予防／血液透析の体外循環装置使用時の血液凝固の防止（透析用製剤）／静脈内留置ルート内の血液凝固の防止（ロック用製剤）」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ヘパリンCa注射液2万単位／20mL「サワイ」 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00062392、2024年7月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00062392)；[添付文書（効能又は効果）：ヘパフィルド透析用150単位／mLシリンジ20mL 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00060135、2024年7月 改訂（第5版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00060135)；[添付文書（効能又は効果）：ヘパフラッシュ10単位／mLシリンジ5mL 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00050298、2024年7月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00050298)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-heparin-1 -->

## この予測が妥当である理由

米国 FDA が承認した Heparin の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「ヘパリンは天然に存在する血漿タンパク質であるアンチトロンビンIIIと相互作用して立体構造変化を誘導し、アンチトロンビンIIIのセリンプロテアーゼ（阻害）活性を著しく増強することにより、凝固カスケードの最終段階に関与する活性化凝固因子、特にXa及びIIaを阻害する。少量のヘパリンは第Xa因子を阻害し、より多量のヘパリンはトロンビン（第IIa因子）を阻害する。」英語原文："Heparin interacts with the naturally occurring plasma protein, antithrombin III, to induce a conformational change, which markedly enhances the serine protease activity of antithrombin III, thereby inhibiting the activated coagulation factors involved in the closing sequence, particularly Xa and IIa. Small amounts of heparin inhibit Factor Xa, and larger amounts inhibit thrombin (Factor IIa)."（[DailyMed: Heparin Sodium And Dextrose (heparin sodium) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=eede8a0c-5ae6-4166-84b3-12081405f08e)、版 2026-05-25、参照日 2026-11-19）。ただし、ヘパリンはアンチトロンビンを介してトロンビンなどの凝固因子を阻害する抗凝固薬として広く知られています。

プロテインC欠損症では、凝固を抑える生体内の仕組みが弱まり、血栓ができやすい状態になります。ヘパリンはアンチトロンビン経路で凝固を抑えるため、この過凝固状態に対して生物学的にはもっともらしいと考えられます。

ただし、これは機序からの推測にすぎません。この疾患での有効性や安全性を示した臨床試験・文献は、今回のデータにはありません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

<!-- review:begin jp-lt-20261225-heparin-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Heparin を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT02100228](https://clinicaltrials.gov/study/NCT02100228) | Study Of The Blood Thinner, Apixaban, For Patients Who Have An Abnormal Heart Rhythm (Atrial Fibrillation) And Expected To Have Treatment To Put Them… | Phase 4 | Completed | 1500 | Tosei General Hospital • Toho University Ohashi Medical Center • Osaka General Medical Center ほか 1 施設 | 2014-07-14 – 2017-02-08 |
| [NCT00986154](https://clinicaltrials.gov/study/NCT00986154) | Comparative Investigation of Low Molecular Weight (LMW) Heparin/Edoxaban Tosylate (DU176b) Versus (LMW) Heparin/Warfarin in the Treatment of Symptomat… | Phase 3 | Completed | 8292 | Investigational Site 6137 • Investigational Site 6104 • Investigational Site 6117 ほか 29 施設 | 2009-10 – 2013-04 |
| [NCT01780987](https://clinicaltrials.gov/study/NCT01780987) | AStudy To Evaluate Safety And Eficacy Of Apixaban In Japanese Acute Deep Vein Thrombosis (DVT) And Pulmonary Embolism (PE) Patients | Phase 3 | Completed | 80 | Aichi Medical University Hospital • Toho University Sakura Medical Center • Kokura Memorial Hospital ほか 17 施設 | 2013-01 – 2014-09 |
| [NCT01516840](https://clinicaltrials.gov/study/NCT01516840) | Venous Thromboembolism (VTE) Treatment Study in Japanese Deep Vein Thrombosis (DVT) Patients | Phase 3 | Completed | 60 | Toyoake • Aomori • Sakura ほか 25 施設 | 2012-03 – 2014-01 |
| [NCT00981409](https://clinicaltrials.gov/study/NCT00981409) | The Treatment of Acute Pulmonary Thromboembolism (PE) of GSK576428 (Fondaparinux Sodium) in Japanese Patients | Phase 3 | Completed | 41 | GSK Investigational Site | 2007-07 – 2008-12 |
| [NCT01516814](https://clinicaltrials.gov/study/NCT01516814) | Venous Thromboembolism (VTE) Treatment Study in Japanese Pulmonary Embolism (PE) Patients | Phase 3 | Completed | 40 | Nagoya • Toyoake • Aomori ほか 25 施設 | 2012-02 – 2013-11 |
| [NCT00911157](https://clinicaltrials.gov/study/NCT00911157) | The Treatment of Acute Deep Vein Thrombosis (DVT) of GSK576428 (Fondaparinux Sodium) in Japanese Patients | Phase 3 | Completed | 39 | GSK Investigational Site | 2008-06 – 2009-11 |
| [NCT05498428](https://clinicaltrials.gov/study/NCT05498428) | A Study of Amivantamab in Participants With Advanced or Metastatic Solid Tumors Including Epidermal Growth Factor Receptor (EGFR)-Mutated Non-Small Ce… | Phase 2 | Recruiting | 520 | National Hospital Organization Himeji Medical Center • Saiseikai Matsusaka Municipal Hospital • Niigata Cancer Center Hospital ほか 3 施設 | 2022-11-11 – 2028-08-18 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 8 件のうち 8 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-heparin-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620006734 | ヘパリンナトリウム注射液 ５０，０００単位５０ｍＬ | 有効 |
| 621826402 | ヘパリンナトリウム注１０万単位／１００ｍＬ「ＡＹ」 １０万単位 | 有効 |
| 620006725 | ヘパリンナトリウム注射液 ５，０００単位５ｍＬ | 有効 |
| 620002282 | ヘパフラッシュ１０単位／ｍＬシリンジ５ｍＬ ５０単位 | 有効 |
| 620002283 | ヘパフラッシュ１０単位／ｍＬシリンジ１０ｍＬ １００単位 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

ほかにも承認記録があり、一覧は一部のみの可能性があります。

<!-- review:begin jp-lf-20261225-heparin-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Heparin のデータには医薬品コードが 18 件あり、うち有効が 18 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 注射液 ５，０００単位５ｍＬ | 2 |
| 規格・剤形 | 注射液 ５０，０００単位５０ｍＬ | 1 |
| 規格・剤形 | 注１０万単位／１００ｍＬ「ＡＹ」 １０万単位 | 1 |
| 規格・剤形 | 注射液１０万単位／１００ｍＬ「サワイ」 １０万単位 | 1 |
| 規格・剤形 | 注射液 | 1 |
| 規格・剤形 | 注Ｎ１万単位／１０ｍＬ「ＹＤ」 １万単位 | 1 |
| 規格・剤形 | 注１万単位／１０ｍＬ「ＹＤ」 １０，０００単位 | 1 |
| 規格・剤形 | 注５万単位／５０ｍＬ「ＹＤ」 ５０，０００単位 | 1 |
| 規格・剤形 | ほか 2 種類 | 2 |
| 単剤／配合剤 | 単剤 | 18 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 18 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-heparin-1 -->

## 安全性に関する考慮事項

- **併用に注意が必要な薬物**：Acetylsalicylic acid、スルホニルウレア系薬（グリメピリド、グリピジド、グリブリド、トルブタミドなど）、レパグリニド、ナテグリニドなどで中等度の相互作用が報告されています。そのほか、フェンフルラミン、シブトラミンなども中等度です。
- **注意すべき併存疾患**（添付文書の記載ではなく、モデルが参照した関連情報による）：肝不全、血小板減少症（ヘパリン起因性血小板減少症を含む）、血友病などの出血性疾患、頭蓋内出血、活動性消化性潰瘍、感染性心内膜炎、網膜症（糖尿病性・高血圧性）、骨粗鬆症、抗トロンビンIII欠損症など。出血リスクに特に注意が必要です。

添付文書の警告・禁忌は今回のデータで確認できていないため、実際の判断には添付文書の確認が必要です。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測スコアは高いものの、この疾患を直接検討した臨床試験や文献がなく、エビデンスはモデル予測のみ（L5）です。添付文書の警告・禁忌も未確認のため、現時点では先に進められません。

**進める場合に必要なもの：**
- プロテインC欠損症に対するヘパリン使用の臨床試験・症例報告・ガイドラインの調査
- 添付文書（PMDA）の警告・禁忌の取得と安全性評価
- 詳細な作用機序データ（MOA）の補完
- 出血リスクや相互作用を踏まえた、対象患者集団の安全性モニタリング計画

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Heparin Sodium And Dextrose (heparin sodium) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=eede8a0c-5ae6-4166-84b3-12081405f08e) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→血液体外循環時における灌流血液の凝固防止、汎発性血管内血液凝固症候群の治療、血管カテーテル… | 訂正 | [添付文書（効能又は効果）：ヘパリンCa注射液2万単位／20mL「サワイ」 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00062392、2024年7月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00062392)；[添付文書（効能又は効果）：ヘパフィルド透析用150単位／mLシリンジ20mL 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00060135、2024年7月 改訂（第5版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00060135)；[添付文書（効能又は効果）：ヘパフラッシュ10単位／mLシリンジ5mL 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00050298、2024年7月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00050298)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 18 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 8 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ヘパフィルド、ヘパフラッシュ

**販売名（規格別）**：ヘパリンCa注射液10万単位/100mL 10万単位、ヘパリンCa注射液2万単位/20mL 20,000単位、ヘパリンCa注射液5万単位/50mL 50,000単位、ヘパリンCa皮下注1万単位/0.4mL 1万単位、ヘパリンCa皮下注2万単位/0.8mL 2万単位、ヘパリンNaロック100U/mLシリンジオーツカ10mL 1千U、ヘパリンNaロック100U/mLシリンジオーツカ5mL 500U、ヘパリンNaロック10U/mLシリンジオーツカ10mL 100U、ヘパリンNaロック10U/mLシリンジオーツカ5mL 50U、ヘパリンNaロック用100U/mLシリンジ10mLNIG 1千U、ヘパリンNaロック用100U/mLシリンジ10mLニプロ 1千U、ヘパリンNaロック用100U/mLシリンジ5mLNIG 500U、ヘパリンNaロック用100U/mLシリンジ5mLニプロ 500U、ヘパリンNaロック用10U/mLシリンジ10mLNIG 100U、ヘパリンNaロック用10U/mLシリンジ10mLニプロ 100U、ヘパリンNaロック用10U/mLシリンジ5mLNIG 50U、ヘパリンNaロック用10U/mLシリンジ5mLニプロ 50U、ヘパリンNa注1万単位/10mL 10,000単位、ヘパリンNa注5千単位/5mL 5,000単位、ヘパリンNa透析150U/mLシリンジ20mL 3千U、ヘパリンNa透析200U/mLシリンジ20mL 4千U、ヘパリンNa透析250U/mLシリンジ20mL 5千U、ヘパリンNa透析350U/mLシリンジ20mL 7千U、ヘパリンNa透析ロック用1千U/mLシリンジ5mLニプロ 5千U、ヘパリンNa透析用150単位/mLシリンジ20mLフソー 3千U、ヘパリンNa透析用150単位/mLフソー20mL 3千U、ヘパリンNa透析用200単位/mLフソー20mL 4千U、ヘパリンNa透析用250U/mL20mL 5千U、ヘパリンNa透析用250U/mLシリンジ12mLニプロ 3千U、ヘパリンNa透析用250U/mLシリンジ16mLニプロ 4千U、ヘパリンNa透析用250U/mLシリンジ20mLニプロ 5千U、ヘパリンNa透析用250単位/mL20mL 5千U、ヘパリンNa透析用500U/mLシリンジ10mL 5千U、ヘパリンNa透析用500U/mLシリンジ20mL 1万U、ヘパリンカルシウム注1万単位/10mL 10,000単位、ヘパリンカルシウム注5万単位/50mL 50,000単位、ヘパリンナトリウム注10万単位/100mL 10万単位、ヘパリンナトリウム注1万単位/10mL 10,000単位、ヘパリンナトリウム注1万単位/10mL 1万単位、ヘパリンナトリウム注5万単位/50mL 50,000単位、ヘパリンナトリウム注5万単位/50mL 5万単位、ヘパリンナトリウム注5千単位/5mL 5,000単位、ヘパリンナトリウム注N1万単位/10mL 1万単位、ヘパリンナトリウム注N5千単位/5mL 5,000単位、ヘパリンナトリウム注射液 10,000単位10mL、ヘパリンナトリウム注射液 100,000単位100mL、ヘパリンナトリウム注射液 5,000単位5mL、ヘパリンナトリウム注射液 50,000単位50mL
<!-- brand-names:end -->

