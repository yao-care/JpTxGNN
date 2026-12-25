---
layout: default
title: Methotrexate
parent: モデル予測のみ
nav_order: 205
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
description: "Methotrexate：予測新適応症は肺芽腫 (pulmonary blastoma)（エビデンスレベル L5）。既存適応症：慢性リンパ性白血病、慢性骨髄性白血病、絨毛癌、乳癌、尿路上皮癌、骨肉腫、胃癌、関節リウマチ、尋常性乾癬、関節症性乾癬、膿疱性乾癬…"
monitor_inn: "Methotrexate"
predicted_indications: ["pulmonary blastoma", "primary pulmonary lymphoma", "well-differentiated fetal adenocarcinoma of the lung", "Hodgkins lymphoma", "rhabdomyosarcoma (disease)", "parameningeal embryonal rhabdomyosarcoma", "botryoid-type embryonal rhabdomyosarcoma of the vagina"]
---

# Methotrexate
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

## メトトレキサート：悪性腫瘍・関節リウマチ・乾癬から肺芽腫へ
{: .text-alpha }

## 一言要約

メトトレキサートは代謝拮抗薬で、元々は白血病、絨毛癌、乳癌、骨肉腫などの悪性腫瘍や、関節リウマチ、乾癬、若年性特発性関節炎の治療に使用されてきました。
TxGNN モデルは **肺芽腫 (pulmonary blastoma)** に有効である可能性を最上位で予測していますが、この疾患に関する臨床試験・文献は**ありません**（モデル予測のみ）。
一方、上位 10 件の予測のうち、**原発性肺リンパ腫、小細胞肺癌、ホジキンリンパ腫、横紋筋肉腫**には臨床試験や文献があり、検討の価値があります。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 慢性リンパ性白血病、慢性骨髄性白血病、絨毛癌、乳癌、尿路上皮癌、骨肉腫、胃癌、関節リウマチ、尋常性乾癬、関節症性乾癬、膿疱性乾癬、乾癬性紅皮症、若年性特発性関節炎 |
| 予測新規適応症 | 肺芽腫 (pulmonary blastoma) |
| TxGNN 予測スコア | 0.9945 |
| エビデンスレベル | L5（肺芽腫）。参考：原発性肺リンパ腫・小細胞肺癌は L4、ホジキンリンパ腫・横紋筋肉腫は L3 |
| 日本市販状況 | 販売中（有効な承認 22 件／全 24 件） |
| 承認番号数 | 24 件（有効 22 件） |
| 推奨決定 | Hold（肺芽腫）。他の候補は Research Question |

## この予測が妥当である理由

米国 FDA が承認した Methotrexate の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「メトトレキサートはジヒドロ葉酸還元酵素を阻害する。ジヒドロ葉酸は、プリンヌクレオチド及びチミジル酸の合成において一炭素基の担体として利用される前に、本酵素によりテトラヒドロ葉酸に還元される必要がある。」英語原文："Methotrexate inhibits dihydrofolic acid reductase. Dihydrofolates must be reduced to tetrahydrofolates by this enzyme before they can be utilized as carriers of one-carbon groups in the synthesis of purine nucleotides and thymidylate."（[DailyMed: Jylamvo (methotrexate) prescribing information, SHORLA ONCOLOGY INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=96e931f5-51ae-4bdf-a441-bb0dd26d4c0e)、版 2026-11-05、参照日 2026-11-19）。既知の情報によると、メトトレキサートはジヒドロ葉酸還元酵素 (DHFR) を阻害する葉酸代謝拮抗薬で、チミジル酸とプリン合成を枯渇させ、増殖の速い細胞に抗増殖作用を示します。

この作用は、既存適応症である白血病や各種固形癌と共通しています。肺芽腫は増殖性の腫瘍であり、機序的には適用可能性があります。ただし、肺芽腫に特異的な根拠や臨床的エビデンスは得られておらず、予測は裏付けられていません。

他の上位候補では、機序と臨床データの関連がより明確です。高用量メトトレキサートは節外性・中枢神経系 B 細胞リンパ腫の標準的レジメンの構成要素で、ホジキンリンパ腫では VBM 療法（ビンブラスチン、ブレオマイシン、メトトレキサート）の歴史的使用例があります。小細胞肺癌では 1980 年代の併用化学療法試験が複数ありますが、現在の標準治療ではありません。

## 臨床試験エビデンス

肺芽腫（予測 1 位）に関する臨床試験の登録は現在ありません。参考として、上位予測のうち試験があるものを示します。

**小細胞肺癌（予測 3 位）**

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT03520842](https://clinicaltrials.gov/study/NCT03520842) | Phase 2 | 完了 | 22 | KRAS 変異非小細胞肺癌に対するレゴラフェニブ＋経口メトトレキサート（組織型が異なる） |
| [NCT05663866](https://clinicaltrials.gov/study/NCT05663866) | Phase 2 | 進行中（募集終了） | 68 | アミバンタマブの点滴時反応予防にメトトレキサートを使用（抗腫瘍目的ではない） |
| [NCT04356222](https://clinicaltrials.gov/study/NCT04356222) | Phase 4 | 不明 | 30 | 非小細胞肺癌の髄膜転移に対するデュルバルマブ＋髄腔内化学療法（薬剤の詳細は不明） |

**ホジキンリンパ腫（予測 5 位）**

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT03206671](https://clinicaltrials.gov/study/NCT03206671) | Phase 3 | 進行中（募集終了） | 650 | 小児成熟 B 細胞性非ホジキンリンパ腫のリツキシマブ併用プロトコル（ホジキンではない） |
| [NCT00002552](https://clinicaltrials.gov/study/NCT00002552) | Phase 2 | 完了 | 40 | ホジキン病を含む造血幹細胞移植（メトトレキサートの役割は未確認） |
| [NCT00002471](https://clinicaltrials.gov/study/NCT00002471) | Phase 2 | 完了 | 不明 | 予後不良リンパ腫の短期集中併用化学療法 |
| [NCT00928018](https://clinicaltrials.gov/study/NCT00928018) | Phase 3 | 完了 | 139 | リンパ腫の移植後 GVHD 予防（支持療法であり抗腫瘍目的ではない） |
| [NCT00045539](https://clinicaltrials.gov/study/NCT00045539) | Phase 2 | 完了 | 不明 | 初発の原発性中枢神経系リンパ腫に対するメトトレキサート＋チオテパ |
| [NCT01399372](https://clinicaltrials.gov/study/NCT01399372) | Phase 2 | 完了 | 91 | 原発性中枢神経系リンパ腫に対するリツキシマブ・メトトレキサート等の併用（低線量全脳照射の有無で比較） |
| [NCT00574496](https://clinicaltrials.gov/study/NCT00574496) | Phase 2 | 完了 | 25 | 再発・高リスクのホジキンリンパ腫に対する救援化学療法後の同種移植 |

**横紋筋肉腫（予測 6 位）**

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT00357084](https://clinicaltrials.gov/study/NCT00357084) | Phase 2 | 完了 | 53 | 急性 GVHD に対するメトトレキサート＋糖質コルチコイド（横紋筋肉腫とは間接的な関連のみ） |
| [NCT00112645](https://clinicaltrials.gov/study/NCT00112645) | Phase 1 | 完了 | 10 | 小児固形腫瘍に対する同種移植の毒性評価（メトトレキサートは GVHD 予防） |

いずれも、予測された疾患に対するメトトレキサートの抗腫瘍効果を直接検証した試験ではありません。

## 文献エビデンス

肺芽腫に関する文献は現在ありません。参考として、他の候補の主な文献を示します。

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [42486133](https://pubmed.ncbi.nlm.nih.gov/42486133/) | 2026 | RCT | Lancet | 原発性中枢神経系リンパ腫で、MATRix 導入後の大量化学療法＋自家移植と非骨髄破壊的固め療法を比較した Phase 3 試験 |
| [24282143](https://pubmed.ncbi.nlm.nih.gov/24282143/) | 2013 | Review | Cochrane Database Syst Rev | 進展型小細胞肺癌における化学療法と最善支持療法の比較 |
| [21592816](https://pubmed.ncbi.nlm.nih.gov/21592816/) | 2012 | Review | Crit Rev Oncol Hematol | 早期ホジキンリンパ腫の VBM 療法。完全奏効率 94〜100%、5 年無増悪生存率 75〜95%。初期試験で肺毒性が報告された |
| [9329466](https://pubmed.ncbi.nlm.nih.gov/9329466/) | 1997 | Phase 2 | J Pediatr Hematol Oncol | 高リスクの未治療小児横紋筋肉腫に対する高用量メトトレキサート |
| [36614297](https://pubmed.ncbi.nlm.nih.gov/36614297/) | 2023 | Cohort | Int J Mol Sci | 成人の再発・転移横紋筋肉腫に対する BOMP-EPI（メトトレキサート含有・プラチナ系）の後ろ向き解析 |
| [32590768](https://pubmed.ncbi.nlm.nih.gov/32590768/) | 2020 | Case series | Medicine | 原発性肺 NK/T 細胞リンパ腫の 2 例報告と文献レビュー |
| [38720609](https://pubmed.ncbi.nlm.nih.gov/38720609/) | 2024 | Case series | Kyobu Geka | メトトレキサート関連リンパ増殖性疾患による原発性肺びまん性大細胞型 B 細胞リンパ腫の 1 例 |
| [2982882](https://pubmed.ncbi.nlm.nih.gov/2982882/) | 1985 | Cohort | J Cancer Res Clin Oncol | 小細胞肺癌 79 例に対する VMC 導入、メトトレキサート等の維持療法と免疫療法の併用 |
| [2835443](https://pubmed.ncbi.nlm.nih.gov/2835443/) | 1988 | Cohort | J Clin Oncol | 小細胞肺癌の切除後補助化学療法 |

なお、メトトレキサート自体がリンパ増殖性疾患（MTX-LPD）の原因となり得ることを示す報告も複数含まれています。

<!-- review:begin jp-lt-20261225-methotrexate-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Methotrexate を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT01758198](https://clinicaltrials.gov/study/NCT01758198) | Abatacept Post-marketing Clinical Study in Japan | Phase 4 | Completed | 405 | Local Institution | 2013-04-11 – 2016-12-26 |
| [NCT03505008](https://clinicaltrials.gov/study/NCT03505008) | Evaluation of the Optimal MTX Dose as an Add-on Therapy to Adalimumab for RA Patients in Japan, South Korea and Taiwan | Phase 4 | Completed | 300 | Fujita Health University Hospital • Chiba University Hospital • Hiroshima University Hospital ほか 9 施設 | 2018-04-18 – 2021-05-11 |
| [NCT01120366](https://clinicaltrials.gov/study/NCT01120366) | Success of Tocilizumab in RA Patients With Remission Induction and Sustained Efficacy After Discontinuation | Phase 4 | Completed | 233 | Hokkaido Medical Center for Rheumatic Diseases Hospital • Utazu Hama Clinic • Graduate School of Medical and Dental Sciences, Tokyo Medical and Dental University ほか 27 施設 | 2009-10 – 2014-12 |
| [NCT06913907](https://clinicaltrials.gov/study/NCT06913907) | Changes in MTX-PG Concentrations During Subcutaneous MTX Therapy in Patients With Rheumatoid Arthritis(COSMOS Study) | Phase 4 | Recruiting | 100 | Keio University Hospital | 2025-04-10 – 2027-12-31 |
| [NCT00716248](https://clinicaltrials.gov/study/NCT00716248) | Bucillamine Study of Holding Remission After Infliximab Dose-off | Phase 4 | Unknown | 40 | Department of Rheumatology/Clinical Immunology, Saitama Medical Center, Saitama Medical University | 2007-01 |
| [NCT01710358](https://clinicaltrials.gov/study/NCT01710358) | A Study in Moderate to Severe Rheumatoid Arthritis | Phase 3 | Completed | 1307 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2012-10 – 2015-09 |
| [NCT00152191](https://clinicaltrials.gov/study/NCT00152191) | A Randomized Controlled Study of Postoperative Adjuvant Therapy of Uracil-tegafur (UFT) Compared With Cyclophosphamide/Methotrexate/5-fluorouracil (CM… | Phase 3 | Completed | 1300 | National Cancer Center | 1996-10 – 2008-01 |
| [NCT01198002](https://clinicaltrials.gov/study/NCT01198002) | A Rheumatoid Arthritis Study in Participants on a Background Treatment of Methotrexate | Phase 3 | Terminated | 1041 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2010-12 – 2014-01 |
| [NCT02706873](https://clinicaltrials.gov/study/NCT02706873) | A Study to Compare Upadacitinib (ABT-494) Monotherapy to Methotrexate (MTX) Monotherapy in Adults With Rheumatoid Arthritis (RA) Who Have Not Previous… | Phase 3 | Completed | 1002 | Nagoya University Hospital /ID# 148031 • NHO Toyohashi Medical Center /ID# 161033 • Teikyo University Chiba Medical Center /ID# 159618 ほか 46 施設 | 2016-02-23 – 2022-11-10 |
| [NCT02504268](https://clinicaltrials.gov/study/NCT02504268) | Effects of Abatacept in Patients With Early Rheumatoid Arthritis | Phase 3 | Completed | 994 | Local Institution | 2015-09-03 – 2020-03-19 |
| [NCT00476996](https://clinicaltrials.gov/study/NCT00476996) | A Study of Ocrelizumab Compared to Placebo in Patients With Active Rheumatoid Arthritis Who Don't Have a Response to Anti-TNF-α Therapy (SCRIPT) | Phase 3 | Terminated | 836 | Seihoku Chuoh Hospital; Department Of Rheumatology • Univ. of Occupational and Environmental Health; Rheumatology, Clinical Immunology and Medicine • National Hospital Organization Kyushu Medical Center; Rheumatology and Internal Medicine ほか 11 施設 | 2007-05-15 – 2018-05-14 |
| [NCT00152178](https://clinicaltrials.gov/study/NCT00152178) | The Comparative Trial of UFT + TAM With CMF + TAM in Adjuvant Therapy for Breast Cancer (CUBC) | Phase 3 | Completed | 680 | Osaka Medical Center for Cancer and Cardiovascular Diseases | 1996-07 – 2008-08 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 47 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-methotrexate-1 -->

## 日本市販情報

現在、国内の承認には有効なものと薬価基準から削除済みのものがあります（件数はクイック概要を参照）。主な承認は以下のとおりです。

<!-- review:begin jp-lic-20261117-methotrexate-1 -->

> **確認による訂正（2026-11-17）**：元の記載は「現在、国内で有効な承認は 15 件中 15 件です。」でした。訂正：医薬品マスター（薬価基準収載品目）の 2026-11-12 全件ファイルでは、次の承認が経過措置期間満了などにより薬価基準から削除されています（622642401（廃止年月日 2026-03-31）、622742300（廃止年月日 2026-03-31））。薬価基準からの削除は承認の取消しを意味するものではなく、承認状況はこのデータでは確認できません。出典：[医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx)。

<!-- review:end jp-lic-20261117-methotrexate-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 610432016 | リウマトレックスカプセル２ｍｇ | 有効 |
| 670432016 | リウマトレックスカプセル２ｍｇ（選） | 有効 |
| 622742200 | メトトレキサート２ｍｇ錠 | 有効 |
| 622634501 | メトトレキサート錠２ｍｇ「ダイト」 | 有効 |
| 620004082 | メトトレキサートカプセル２ｍｇ「サワイ」 | 有効 |

上表はデータ上の 24 件のうち 5 件です。

<!-- licenses:end -->

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 従来型細胞毒性薬（葉酸代謝拮抗薬） |
| 骨髄抑制リスク | 高（今回のデータでは、知識グラフ上の禁忌として白血球減少、血小板減少、貧血が挙がっています） |
| 催吐性分類 | 低〜中（用量依存。高用量では上昇） |
| モニタリング項目 | CBC（分画含む）、肝機能、腎機能。高用量では血中メトトレキサート濃度 |
| 取り扱い防護 | 細胞毒性薬取り扱い規程に従った防護が必要 |

骨髄抑制や催吐性の詳細は、添付文書の警告および注意事項を参照してください。

<!-- review:begin jp-lf-20261225-methotrexate-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Methotrexate のデータには医薬品コードが 24 件あり、うち有効が 22 件、薬価基準から削除済みが 2 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠 | 1 |
| 規格・剤形 | カプセル２ｍｇ（選） | 1 |
| 規格・剤形 | 錠２ｍｇ「ダイト」 | 1 |
| 規格・剤形 | カプセル２ｍｇ「サワイ」 | 1 |
| 規格・剤形 | カプセル２ｍｇ「トーワ」 | 1 |
| 規格・剤形 | 錠２ｍｇ「あゆみ」 | 1 |
| 規格・剤形 | カプセル２ｍｇ「サンド」 | 1 |
| 規格・剤形 | 錠２ｍｇ「日本臓器」 | 1 |
| 規格・剤形 | ほか 14 種類 | 14 |
| 単剤／配合剤 | 単剤 | 22 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 22 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-methotrexate-1 -->

## 安全性に関する考慮事項

添付文書由来の警告・禁忌のデータは得られていません。以下は知識グラフおよび相互作用データベースに基づく参考情報です。

- **禁忌となり得る病態（知識グラフ上）**：肝不全・肝疾患、腎疾患、血小板減少、白血球減少、貧血（巨赤芽球性を含む）、間質性肺疾患、肺線維症、消化性潰瘍、潰瘍性大腸炎、炎症性腸疾患、口内炎、免疫系疾患、物質乱用・依存など。これは添付文書の記載ではありません。
- **薬物相互作用**：100 件が確認されています。Major に分類される主なものは、**ラベプラゾール、アモキシシリン、アセチルサリチル酸**です。Moderate には、ドキシサイクリン、テトラサイクリン、クラリスロマイシン、副腎皮質ステロイド（ヒドロコルチゾン、デキサメタゾンなど）、メサラジン、ピオグリタゾンなどがあります。
- **肺毒性**：メトトレキサート誘発性の肺疾患が文献で報告されています。肺疾患を標的とする場合は特に注意が必要です。

## 結論と次のステップ

**決定：Hold（肺芽腫）**

**理由：**
- 肺芽腫は TxGNN の予測のみ（L5）で、臨床試験も文献もなく、疾患特異的な機序の根拠もありません。
- 国内には有効な承認がありますが（件数はクイック概要を参照）、安全性の添付文書データが未取得（Blocking）のため、現時点では進められません。

<!-- review:begin jp-lic-20261117-methotrexate-2 -->

> **確認による訂正（2026-11-17）**：元の記載は「国内で有効な承認は 15 件中 15 件ですが、」でした。訂正：医薬品マスター（薬価基準収載品目）の 2026-11-12 全件ファイルでは、次の承認が経過措置期間満了などにより薬価基準から削除されています（622642401（廃止年月日 2026-03-31）、622742300（廃止年月日 2026-03-31））。薬価基準からの削除は承認の取消しを意味するものではなく、承認状況はこのデータでは確認できません。出典：[医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx)。

<!-- review:end jp-lic-20261117-methotrexate-2 -->

**進める場合に必要なもの：**
- PMDA 添付文書から警告・禁忌を取得し、安全性スクリーニングを行う（最優先）
- DrugBank から作用機序 (MOA) を補完する
- 肺芽腫に関する症例報告・基礎研究を調査する
- 優先度を再検討する：エビデンスのある**原発性肺リンパ腫（L4）、小細胞肺癌（L4）、ホジキンリンパ腫（L3）、横紋筋肉腫（L3）**を、研究課題 (Research Question) として評価する
- 再利用する場合の供給・剤形の経路を確認する（肺疾患が対象の場合は肺毒性を含む）

<!-- review:begin jp-lic-20261106-methotrexate-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「国内で現在有効な製剤がないため、再利用する場合の供給・剤形の経路を確認する（肺疾患が対象の場合は肺毒性を含む）」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-methotrexate-1 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「国内で現在有効な製剤がないため」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-17 | 訂正：承認の件数・状態を医薬品マスターの最新収載状況に合わせました | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx) |
| 2026-11-17 | 訂正：承認の件数・状態を医薬品マスターの最新収載状況に合わせました | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Jylamvo (methotrexate) prescribing information, SHORLA ONCOLOGY INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=96e931f5-51ae-4bdf-a441-bb0dd26d4c0e) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 22 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 12 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：メソトレキセート、メトジェクト、リウマトレックス

**販売名（規格別）**：メトトレキサート2mgカプセル、メトトレキサート2mg錠、メトトレキサートカプセル2mg、メトトレキサート錠1mg、メトトレキサート錠2mg、リウマトレックスカプセル2mg
<!-- brand-names:end -->

