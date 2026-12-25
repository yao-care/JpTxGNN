---
layout: default
title: Warfarin
parent: モデル予測のみ
nav_order: 342
evidence_level: L5
indication_count: 7
last_modified_at: 2026-12-01
monitor_inn: "Warfarin"
predicted_indications: ["heparin cofactor 2 deficiency", "factor 5 excess with spontaneous thrombosis", "antithrombin deficiency type 2", "thrombophilia", "rheumatoid arthritis", "breast fibrocystic disease", "benign mammary dysplasia"]
description: "Warfarin：予測新適応症はHeparin cofactor 2 deficiency（エビデンスレベル L5）。薬価基準の品目：18 件（現在収載 17 件）"
---

# Warfarin
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **7** 件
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

## Warfarin: Heparin cofactor 2 deficiency
{: .text-alpha }

## 一言要約

ワルファリンはビタミンK拮抗薬（抗凝固薬）として使われてきた薬です。
TxGNN モデルは複数の血栓性疾患、とくに**血栓性素因 (Thrombophilia)** に有効である可能性を予測しています。
血栓性素因については **1 件の臨床試験**と **20 編の文献**がありますが、多くは間接的な根拠（レビューや静脈血栓塞栓症の集団を対象とした研究）です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 血栓塞栓症（静脈血栓症、心筋梗塞症、肺塞栓症、脳塞栓症、緩徐に進行する脳血栓症等）の治療及び予防 |
| 予測新規適応症 | Heparin cofactor 2 deficiency |
| TxGNN 予測スコア | 0.9987 |
| エビデンスレベル | L5（血栓性素因） |
| 日本市販状況 | 販売中（有効な承認 17 件／全 18 件） |
| 承認番号数 | 18 件（有効 17 件） |
| 推奨決定 | Proceed with Guardrails |

<!-- review:begin jp-lic-20261201n-warfarin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（ワーファリン錠0.5mg）の効能又は効果は「血栓塞栓症（静脈血栓症、心筋梗塞症、肺塞栓症、脳塞栓症、緩徐に進行する脳血栓症等）の治療及び予防」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ワーファリン錠0.5mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00068210、2026年4月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00068210)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-warfarin-1 -->

> 補足：スコア最上位のヘパリンコファクターII欠乏症は症例報告のみ（L4）で、研究課題の段階です。本レポートでは、エビデンスが最も厚い血栓性素因を中心に評価します。

## この予測が妥当である理由

米国 FDA が承認した Warfarin の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「ワルファリンは、第II、VII、IX及びX因子並びに抗凝固タンパク質であるプロテインC及びプロテインSを含むビタミンK依存性凝固因子の合成を阻害することにより作用する。ビタミンKは、ビタミンK依存性凝固因子のリボソーム後合成に必須の補因子である。ビタミンKは、これらのタンパク質の生物学的活性に必須であるγ-カルボキシグルタミン酸残基の生合成を促進する。」英語原文："Warfarin acts by inhibiting the synthesis of vitamin K-dependent clotting factors, which include Factors II, VII, IX, and X, and the anticoagulant proteins C and S. Vitamin K is an essential cofactor for the post ribosomal synthesis of the vitamin K-dependent clotting factors. Vitamin K promotes the biosynthesis of γ-carboxyglutamic acid residues in the proteins that are essential for biological activity."（[DailyMed: Jantoven (warfarin sodium) prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=19a69a72-ac5d-45d5-a94d-a5aaecbe4730)、版 2026-10-28、参照日 2026-11-19）。ただし既知の情報では、ワルファリンは VKORC1 を阻害し、ビタミンK依存性凝固因子（II、VII、IX、X）の機能を低下させてトロンビン産生を抑えます。

血栓性素因は、遺伝性・後天性の過凝固状態により血栓ができやすくなる病態です。ワルファリンの凝固因子低下作用はこの過凝固状態を和らげるため、機序的に適用可能と考えられます。ビタミンK拮抗薬は静脈血栓塞栓症の二次予防で確立した選択肢でもあります。

ただし、血栓性素因の個別サブグループに特化した証拠は、ほとんどがレビューや VTE 集団の研究による間接的なものです。

## 臨床試験エビデンス

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT00895505](https://clinicaltrials.gov/study/NCT00895505) | Phase 3 | 不明 | 300 | 初発の誘因なし深部静脈血栓症後に、D-ダイマーで経口抗凝固療法の期間を調整する無作為化試験（対象は VTE 患者で、血栓性素因に限定されない） |

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [27358434](https://pubmed.ncbi.nlm.nih.gov/27358434/) | 2016 | RCT | Circulation | 心房細動患者でエドキサバンとワルファリンを腎機能別に比較（血栓性素因に直接関係しない） |
| [33141212](https://pubmed.ncbi.nlm.nih.gov/33141212/) | 2020 | Review | JAMA | 下肢静脈血栓塞栓症の診断と治療。再発率は10年で20〜36% |
| [39233011](https://pubmed.ncbi.nlm.nih.gov/39233011/) | 2024 | Review | J Thromb Haemost | 重症血栓性素因での VTE 二次予防における DOAC の使用。根拠はコホート・単施設研究に限られる |
| [12871277](https://pubmed.ncbi.nlm.nih.gov/12871277/) | 2003 | Review | J Thromb Haemost | 血栓性素因の管理。第V因子ライデン変異などの情報の使い方には不確実性がある |
| [15706484](https://pubmed.ncbi.nlm.nih.gov/15706484/) | 2005 | Review | Semin Thromb Hemost | 遺伝性素因があっても抗凝固療法の強度は通常変えなくてよい |
| [31422520](https://pubmed.ncbi.nlm.nih.gov/31422520/) | 2020 | Cohort | J Thromb Thrombolysis | 急性下肢 DVT でリバーロキサバンとワルファリンの血栓消失を比較 |
| [14633797](https://pubmed.ncbi.nlm.nih.gov/14633797/) | 2003 | 教育講演 | Hematology ASH Educ Program | 血栓性疾患の診断と治療の概説 |
| [10596396](https://pubmed.ncbi.nlm.nih.gov/10596396/) | 1999 | Review | Obstet Gynecol Surv | 妊娠中の遺伝性凝固異常とリスク |
| [11711685](https://pubmed.ncbi.nlm.nih.gov/11711685/) | 2001 | Review | J Thromb Thrombolysis | 妊娠中の血栓性素因と治療 |
| [20008203](https://pubmed.ncbi.nlm.nih.gov/20008203/) | 2009 | Review | Hematology ASH Educ Program | 抗リン脂質抗体症候群では抗血栓療法が治療の中心 |

<!-- review:begin jp-lt-20261225-warfarin-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Warfarin を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT07431762](https://clinicaltrials.gov/study/NCT07431762) | Comparison of Anti-Thrombotic Treatments Between Aspirin and Warfarin During Initial Six Months After Bioprosthetic Heart Valve Replacement | Phase 4 | Recruiting | 1058 | National Cerebral and Cardiovascular Center Hospital • Osaka University Hospital | 2026-06-05 – 2031-03-31 |
| [NCT02348723](https://clinicaltrials.gov/study/NCT02348723) | Uninterrupted Dabigatran Etexilate in Comparison to Uninterrupted Warfarin in Pulmonary Vein Ablation (RE-CIRCUIT) | Phase 4 | Completed | 678 | Anjo-kosei Hospital • Nagoya City East Medical Center • Nagoya University Hospital ほか 7 施設 | 2015-04-28 – 2016-11-14 |
| [NCT02024230](https://clinicaltrials.gov/study/NCT02024230) | Rivaroxaban Estimation With Warfarin in Atrial Fibrillation Patients With Coronary Stent Implantation Study (REWRAPS) | Phase 4 | Completed | 500 | Yukio Ozaki | 2014-01 – 2022-12 |
| [NCT00781391](https://clinicaltrials.gov/study/NCT00781391) | Global Study to Assess the Safety and Effectiveness of Edoxaban (DU-176b) vs Standard Practice of Dosing With Warfarin in Patients With Atrial Fibrill… | Phase 3 | Completed | 21105 | Kyoto • Lida-shi • Ueda-shi ほか 36 施設 | 2008-11 – 2013-05 |
| [NCT00412984](https://clinicaltrials.gov/study/NCT00412984) | Apixaban for the Prevention of Stroke in Subjects With Atrial Fibrillation | Phase 3 | Completed | 20976 | Local Institution | 2006-12-31 – 2011-05-25 |
| [NCT00262600](https://clinicaltrials.gov/study/NCT00262600) | Randomized Evaluation of Long Term Anticoagulant Therapy (RE-LY) With Dabigatran Etexilate | Phase 3 | Completed | 18113 | 1160.26.1204 Boehringer Ingelheim Investigational Site • 1160.26.1209 Boehringer Ingelheim Investigational Site • 1160.26.1193 Boehringer Ingelheim Investigational Site ほか 46 施設 | 2005-12 |
| [NCT00986154](https://clinicaltrials.gov/study/NCT00986154) | Comparative Investigation of Low Molecular Weight (LMW) Heparin/Edoxaban Tosylate (DU176b) Versus (LMW) Heparin/Warfarin in the Treatment of Symptomat… | Phase 3 | Completed | 8292 | Investigational Site 6137 • Investigational Site 6104 • Investigational Site 6117 ほか 29 施設 | 2009-10 – 2013-04 |
| [NCT02164864](https://clinicaltrials.gov/study/NCT02164864) | Evaluation of Dual Therapy With Dabigatran vs. Triple Therapy With Warfarin in Patients With AF That Undergo a PCI With Stenting (REDUAL-PCI) | Phase 3 | Completed | 2725 | Japanese Red Cross Nagoya Daini Hospital • Hirosaki University Hospital • Chiba University Hospital ほか 35 施設 | 2014-07-22 – 2017-06-05 |
| [NCT00494871](https://clinicaltrials.gov/study/NCT00494871) | Efficacy and Safety of Rivaroxaban for the Prevention of Stroke in Subjects With Non-Valvular Atrial Fibrillation | Phase 3 | Completed | 1280 | Kasugai • Nagoya • Okazaki ほか 113 施設 | 2007-06 – 2010-01 |
| [NCT01780987](https://clinicaltrials.gov/study/NCT01780987) | AStudy To Evaluate Safety And Eficacy Of Apixaban In Japanese Acute Deep Vein Thrombosis (DVT) And Pulmonary Embolism (PE) Patients | Phase 3 | Completed | 80 | Aichi Medical University Hospital • Toho University Sakura Medical Center • Kokura Memorial Hospital ほか 17 施設 | 2013-01 – 2014-09 |
| [NCT04730037](https://clinicaltrials.gov/study/NCT04730037) | Clinical Trial to Investigate Safety and Efficacy of Edoxaban in Patients With CTEPH (KABUKI) | Phase 3 | Completed | 74 | Kyushu University Hospital | 2021-03-23 – 2023-06-27 |
| [NCT01516840](https://clinicaltrials.gov/study/NCT01516840) | Venous Thromboembolism (VTE) Treatment Study in Japanese Deep Vein Thrombosis (DVT) Patients | Phase 3 | Completed | 60 | Toyoake • Aomori • Sakura ほか 25 施設 | 2012-03 – 2014-01 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 20 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-warfarin-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 610463228 | ワルファリンカリウム錠 ２ｍｇ | 有効 |
| 610463227 | ワルファリンカリウム錠 ０．５ｍｇ | 有効 |
| 613330001 | ワルファリンカリウム錠 １ｍｇ | 有効 |
| 613330002 | ワルファリンカリウム錠 ５ｍｇ | 有効 |
| 613330004 | ワーファリン錠５ｍｇ | 有効 |

上表はデータ上の 18 件のうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-warfarin-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Warfarin のデータには医薬品コードが 18 件あり、うち有効が 17 件、薬価基準から削除済みが 1 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠 ２ｍｇ | 1 |
| 規格・剤形 | 錠 ０．５ｍｇ | 1 |
| 規格・剤形 | 錠５ｍｇ | 1 |
| 規格・剤形 | 細粒０．２％「ＮＳ」 | 1 |
| 規格・剤形 | 顆粒０．２％ | 1 |
| 規格・剤形 | 錠０．５ｍｇ「ＮＰ」 | 1 |
| 規格・剤形 | 錠１ｍｇ | 1 |
| 規格・剤形 | 錠１ｍｇ「トーワ」 | 1 |
| 規格・剤形 | ほか 9 種類 | 9 |
| 単剤／配合剤 | 単剤 | 17 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 17 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-warfarin-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**（合計100件のうち主なもの）：
  - 重大（Major）：アセチルサリチル酸、メトロニダゾール
  - 中等度（Moderate）：ラニチジン、ラベプラゾール、ドキシサイクリン、ヒドロコルチゾン、メトホルミン、アモキシシリン、ブプロピオン、アプレピタント、デキサメタゾンなど
- **知識グラフ上の禁忌関連疾患**（添付文書ではなく TxGNN 知識グラフに基づく）：肝不全・肝疾患、高血圧、うっ血性心不全、血液凝固疾患、腎機能障害、ネフローゼ症候群、甲状腺機能低下症、精神疾患、胆汁うっ滞、貧血、慢性下痢性疾患など
- 出血リスクに加え、まれな合併症として皮膚壊死の報告があります（有病率 0.01〜0.1%）。

詳細な警告・禁忌は添付文書を参照してください。

## 結論と次のステップ

**決定：Proceed with Guardrails**

**理由：**
- 血栓性素因は機序的に妥当で、VTE 二次予防におけるビタミンK拮抗薬の位置づけも確立しています。ただし、血栓性素因に特化した直接的エビデンスは乏しく、DOAC など代替薬との比較も必要です。

**進める場合に必要なもの：**
- 添付文書の警告・禁忌の取得（現状は安全性スクリーニングを進められないブロッキング事項）
- 詳細な作用機序データ（MOA）の補充
- 血栓性素因サブグループ（抗凝固因子欠乏症など）での比較試験またはレジストリ解析
- INR モニタリングと相互作用管理を含む安全性計画

**その他の予測適応症の扱い：**
- 第V因子過剰症：TxGNN 予測のみ（L5）で保留です。
- 関節リウマチ、乳腺線維嚢胞症、良性乳腺異形成、乳腺アポクリン腺症、乳腺鈍性導管腺症：機序的根拠がなく、関連資料も相互作用情報にとどまるため保留です。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Jantoven (warfarin sodium) prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=19a69a72-ac5d-45d5-a94d-a5aaecbe4730) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→血栓塞栓症（静脈血栓症、心筋梗塞症、肺塞栓症、脳塞栓症、緩徐に進行する脳血栓症等）の治療及… | 訂正 | [添付文書（効能又は効果）：ワーファリン錠0.5mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00068210、2026年4月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00068210)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 17 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 12 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ワーファリン

**販売名（規格別）**：ワルファリンK細粒0.2%、ワルファリンK錠0.5mg、ワルファリンK錠1mg、ワルファリンK錠2mg、ワルファリンカリウム錠 0.5mg、ワルファリンカリウム錠 1mg、ワルファリンカリウム錠 2mg、ワルファリンカリウム錠 5mg、ワーファリン錠0.5mg、ワーファリン錠1mg、ワーファリン錠5mg、ワーファリン顆粒0.2%
<!-- brand-names:end -->

