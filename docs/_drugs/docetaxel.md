---
layout: default
title: Docetaxel
parent: 高エビデンスレベル
nav_order: 114
evidence_level: L2
indication_count: 7
monitor_inn: "docetaxel"
predicted_indications: ["Ewing sarcoma", "primary pulmonary lymphoma", "botryoid-type embryonal rhabdomyosarcoma of the vagina", "pulmonary blastoma", "rhabdomyosarcoma (disease)", "embryonal extrahepatic bile duct rhabdomyosarcoma", "parameningeal embryonal rhabdomyosarcoma"]
last_modified_at: 2026-12-01
description: "Docetaxel：予測新適応症はユーイング肉腫 (Ewing sarcoma)（エビデンスレベル L2）。薬価基準の品目：20 件以上"
---

# Docetaxel
{: .fs-9 }

エビデンスレベル: **L2** | 予測適応症: **7** 件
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

## ドセタキセル：微小管安定化薬 → ユーイング肉腫 (Ewing sarcoma)
{: .text-alpha }

## 一言要約

ドセタキセルは微小管を安定化して細胞分裂を止めるタキサン系の抗悪性腫瘍薬です。
TxGNN モデルは**ユーイング肉腫 (Ewing sarcoma)** に有効である可能性を予測しており、現在 **8 件の臨床試験**と **20 編の文献**がこの方向性に関連しています。ただし、活性は主にゲムシタビンなどとの併用レジメンで報告されており、単剤での効果は限定的です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 乳癌、非小細胞肺癌、胃癌、頭頸部癌、卵巣癌、食道癌、子宮体癌、前立腺癌 |
| 予測新規適応症 | ユーイング肉腫 (Ewing sarcoma) |
| TxGNN 予測スコア | 0.9990 |
| エビデンスレベル | L2 |
| 日本市販状況 | 販売中（有効な承認 12 件以上） |
| 承認番号数 | 20 件以上 |
| 推奨決定 | Proceed with Guardrails |

<!-- review:begin jp-lic-20261201n-docetaxel-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（ワンタキソテール点滴静注20mg／1mL）の効能又は効果は「乳癌、非小細胞肺癌、胃癌、頭頸部癌、卵巣癌、食道癌、子宮体癌、前立腺癌」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ワンタキソテール点滴静注20mg／1mL 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00059662、2026年10月 改訂（第6版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00059662)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-docetaxel-1 -->

## この予測が妥当である理由

米国 FDA が承認した Docetaxel の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「ドセタキセルは、有糸分裂期及び間期の細胞機能に必須である細胞内の微小管ネットワークを破綻させることにより作用する抗悪性腫瘍薬である。ドセタキセルは遊離チューブリンに結合し、チューブリンの重合による安定な微小管の形成を促進すると同時に、その脱重合を阻害する。」英語原文："Docetaxel is an antineoplastic agent that acts by disrupting the microtubular network in cells that is essential for mitotic and interphase cellular functions. Docetaxel binds to free tubulin and promotes the assembly of tubulin into stable microtubules while simultaneously inhibiting their disassembly."（[DailyMed: Beizray (docetaxel) prescribing information, Zydus Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8fb7d980-d6c7-468b-a9f0-adff16101a4b)、版 2025-12-17、参照日 2026-11-19）。一般的な薬理知識として、ドセタキセルは微小管の脱重合を抑え、有糸分裂の停止を引き起こすことで、増殖の速い腫瘍細胞に細胞傷害性を示します。

ユーイング肉腫は増殖が速い小児・若年成人の骨・軟部腫瘍であり、抗有糸分裂薬の作用が及ぶ可能性があります。前臨床研究では、ゲムシタビンの後にドセタキセルを投与する逐次投与で相乗的な細胞傷害性が示唆されています。

ただし、ユーイング肉腫での臨床活性は控えめで、主に併用レジメンに由来します。単剤の再発・難治例を対象とした第 II 相試験や、ゲムシタビン併用の試験が報告されています。

## 臨床試験エビデンス

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT00073983](https://clinicaltrials.gov/study/NCT00073983) | Phase 2 | 完了 | 54 | 再発ユーイング肉腫・骨肉腫・軟骨肉腫におけるゲムシタビン→ドセタキセル逐次投与 |
| [NCT00002825](https://clinicaltrials.gov/study/NCT00002825) | Phase 2 | 完了 | 20 | 小児の再発固形腫瘍に対するドセタキセル単剤 |
| [NCT02511132](https://clinicaltrials.gov/study/NCT02511132) | Phase 2 | 完了 | 22 | 転移性ユーイング肉腫での Vigil とゲムシタビン＋ドセタキセルの比較（二部構成） |
| [NCT03449901](https://clinicaltrials.gov/study/NCT03449901) | Phase 2 | 完了 | 98 | ADI-PEG 20 とゲムシタビン＋ドセタキセルの併用（肉腫・小細胞肺癌） |
| [NCT00014456](https://clinicaltrials.gov/study/NCT00014456) | Phase 1 | 完了 | 35 | 進行固形腫瘍でのドセタキセル、ゲムシタビン、フィルグラスチム併用の用量漸増 |
| [NCT00049296](https://clinicaltrials.gov/study/NCT00049296) | Phase 1 | 完了 | 26 | サリドマイドとドセタキセルの薬物動態試験 |
| [NCT05116800](https://clinicaltrials.gov/study/NCT05116800) | Phase 2 | 取り下げ | 0 | 9-ING-41 とゲムシタビン＋ドセタキセルの併用（登録なし） |
| [NCT04183062](https://clinicaltrials.gov/study/NCT04183062) | Phase 2 | 取り下げ | 0 | BIO-11006 とゲムシタビン＋ドセタキセルの併用（登録なし） |

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [22363068](https://pubmed.ncbi.nlm.nih.gov/22363068/) | 2012 | Cohort | The Oncologist | 再発ユーイング肉腫などに対するゲムシタビン→ドセタキセルの第 II 相試験（SARC003） |
| [28787430](https://pubmed.ncbi.nlm.nih.gov/28787430/) | 2017 | Cohort | Br J Cancer | 新規診断の高リスクユーイング肉腫に対するゲムシタビン＋ドセタキセルを含む強化化学療法（GEIS-21） |
| [25164234](https://pubmed.ncbi.nlm.nih.gov/25164234/) | 2014 | Cohort | BMC Cancer | 再発・難治ユーイング肉腫ファミリー腫瘍に対するドセタキセル＋イリノテカン |
| [18521364](https://pubmed.ncbi.nlm.nih.gov/18521364/) | 2003 | 第 II 相試験 | Sarcoma | 再発・難治ユーイング腫瘍に対するドセタキセル単剤 |
| [18484657](https://pubmed.ncbi.nlm.nih.gov/18484657/) | 2008 | Cohort | Cancer | 小児・若年成人の難治性骨肉腫に対するゲムシタビン＋ドセタキセルの毒性と有効性 |
| [22302783](https://pubmed.ncbi.nlm.nih.gov/22302783/) | 2012 | Cohort | Pediatr Blood Cancer | 再発・難治の小児肉腫に対するゲムシタビン＋ドセタキセル（GEMDOX） |
| [19727011](https://pubmed.ncbi.nlm.nih.gov/19727011/) | 2009 | 症例報告 | J Pediatr Hematol Oncol | 再発・難治の小児肉腫でのゲムシタビン＋ドセタキセル使用経験 |
| [15117993](https://pubmed.ncbi.nlm.nih.gov/15117993/) | 2004 | In vitro | J Clin Oncol | 肉腫でのゲムシタビン→ドセタキセル逐次投与による相乗的細胞傷害性 |
| [26154614](https://pubmed.ncbi.nlm.nih.gov/26154614/) | 2015 | 前臨床 | Pediatr Blood Cancer | 小児前臨床試験プログラムでのカバジタキセルとドセタキセルの初期評価 |
| [32386107](https://pubmed.ncbi.nlm.nih.gov/32386107/) | 2020 | Cohort | Pediatr Blood Cancer | 再発ユーイング肉腫に対するゲムシタビン＋ナブパクリタキセルの第 II 相試験 |

<!-- review:begin jp-lt-20261225-docetaxel-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Docetaxel を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT01358877](https://clinicaltrials.gov/study/NCT01358877) | A Study of Pertuzumab in Addition to Chemotherapy and Trastuzumab as Adjuvant Therapy in Participants With Human Epidermal Growth Receptor 2 (HER2)-Po… | Phase 3 | Completed | 4804 | Aichi Cancer Center Hospital, Breast Oncology • Chiba Cancer Center • National Cancer Center Hospital East ほか 22 施設 | 2011-11-08 – 2024-11-28 |
| [NCT01966471](https://clinicaltrials.gov/study/NCT01966471) | A Study of Trastuzumab Emtansine (Kadcyla) Plus Pertuzumab (Perjeta) Following Anthracyclines in Comparison With Trastuzumab (Herceptin) Plus Pertuzum… | Phase 3 | Completed | 1846 | Aichi Cancer Center Hospital, Breast Oncology • Nagoya City University Hospital; Breast Surgery • Natl Hosp Org Shikoku; Cancer Ctr, Surgery ほか 29 施設 | 2014-01-31 – 2021-06-04 |
| [NCT00312377](https://clinicaltrials.gov/study/NCT00312377) | ZACTIMA (an Anti-EGFR / Anti-VEGF Agent) Combined With Docetaxel Compared to Docetaxel in Non-small Cell Lung Cancer | Phase 3 | Completed | 1690 | Research Site | 2006-05 – 2014-03 |
| [NCT06925737](https://clinicaltrials.gov/study/NCT06925737) | A Clinical Study of Ifinatamab Deruxtecan (I-DXd) in People With Metastatic Prostate Cancer (MK-2400-001) | Phase 3 | Recruiting | 1440 | Nagoya University Hospital ( Site 1508) • Toho University Sakura Medical Center ( Site 1503) • Ehime University Hospital ( Site 1514) ほか 28 施設 | 2025-05-13 – 2031-01-06 |
| [NCT03740165](https://clinicaltrials.gov/study/NCT03740165) | Study of Chemotherapy With Pembrolizumab (MK-3475) Followed by Maintenance With Olaparib (MK-7339) for the First-Line Treatment of Women With BRCA Non… | Phase 3 | Completed | 1367 | National Cancer Center Hospital East ( Site 2602) • National Hospital Organization Shikoku Cancer Center ( Site 2601) • Ehime University Hospital ( Site 2600) ほか 13 施設 | 2018-12-18 – 2026-06-16 |
| [NCT02799602](https://clinicaltrials.gov/study/NCT02799602) | Darolutamide in Addition to Standard Androgen Deprivation Therapy and Docetaxel in Metastatic Hormone-Sensitive Prostate Cancer | Phase 3 | Completed | 1306 | Nagoya • Hirosaki • Asahi ほか 35 施設 | 2016-11-30 – 2023-04-11 |
| [NCT02486718](https://clinicaltrials.gov/study/NCT02486718) | Study to Assess Safety and Efficacy of Atezolizumab (MPDL3280A) Compared to Best Supportive Care Following Chemotherapy in Patients With Lung Cancer [… | Phase 3 | Completed | 1280 | Sendai Kousei Hospital • Aichi Cancer Center Hospital • Hyogo Cancer Center ほか 21 施設 | 2015-10-31 – 2026-08-26 |
| [NCT02008227](https://clinicaltrials.gov/study/NCT02008227) | A Study of Atezolizumab Compared With Docetaxel in Participants With Locally Advanced or Metastatic Non-Small Cell Lung Cancer Who Have Failed Platinu… | Phase 3 | Completed | 1225 | Aichi Cancer Center Hospital; Respiratory Medicine • National Cancer Center Hospital East; Thoracic Oncology • National Hospital Organization Shikoku Cancer Center; Internal Medicine ほか 13 施設 | 2014-03-11 – 2019-01-09 |
| [NCT01308567](https://clinicaltrials.gov/study/NCT01308567) | Cabazitaxel Versus Docetaxel Both With Prednisone in Patients With Metastatic Castration Resistant Prostate Cancer | Phase 3 | Completed | 1168 | Investigational Site Number 392001 • Investigational Site Number 392003 • Investigational Site Number 392006 ほか 3 施設 | 2011-05-05 – 2018-05 |
| [NCT06952504](https://clinicaltrials.gov/study/NCT06952504) | A Study to Compare Sacituzumab Tirumotecan (MK-2870) in Combination With Pembrolizumab (MK-3475) Versus Pembrolizumab Alone as Treatment in Participan… | Phase 3 | Recruiting | 1123 | Aichi Cancer Center ( Site 2217) • National Hospital Organization Shikoku Cancer Center ( Site 2206) • Ehime University Hospital ( Site 2213) ほか 15 施設 | 2025-05-22 – 2032-05-24 |
| [NCT01120184](https://clinicaltrials.gov/study/NCT01120184) | A Study of Trastuzumab Emtansine (T-DM1) Plus Pertuzumab/Pertuzumab Placebo Versus Trastuzumab [Herceptin] Plus a Taxane in Participants With Metastat… | Phase 3 | Completed | 1095 | Aichi Cancer Center Hospital, Breast Oncology • Natl Hosp Org Shikoku; Cancer Ctr, Surgery • National Hospital Organization Kyushu Cancer Center;Breast Oncology ほか 25 施設 | 2010-07-31 – 2016-09-16 |
| [NCT00565851](https://clinicaltrials.gov/study/NCT00565851) | Carboplatin, Paclitaxel and Gemcitabine Hydrochloride With or Without Bevacizumab After Surgery in Treating Patients With Recurrent Ovarian, Epithelia… | Phase 3 | Active Not Recruiting | 1052 | Tohoku University School of Medicine • Kure Medical Center and Chugoku Cancer Center • Hokkaido University Hospital ほか 13 施設 | 2007-12-06 – 2028-01-01 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 117 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-docetaxel-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622356401 | ドセタキセル点滴静注液２０ｍｇ／１ｍＬ「サワイ」 | 薬価削除（2026-03-31） |
| 670919901 | タキソテール点滴静注用８０ｍｇ ２ｍＬ（溶解液付）（選） | 薬価削除（2026-03-31） |
| 622285201 | ドセタキセル点滴静注液２０ｍｇ／２ｍＬ「ホスピーラ」 | 有効 |
| 622215401 | ドセタキセル点滴静注液８０ｍｇ／８ｍＬ「サンド」 | 有効 |
| 622435002 | ドセタキセル点滴静注２０ｍｇ／１ｍＬ「ニプロ」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

承認の一部のみを記載しています（記録は一部のみの可能性があります）。

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 従来型細胞毒性薬（タキサン系微小管阻害薬） |
| 骨髄抑制リスク | 高（好中球減少、血小板減少、貧血が懸念される） |
| 催吐性分類 | 低〜中等度 |
| モニタリング項目 | CBC（分画含む）、肝機能（ビリルビン等）、末梢神経症状、体液貯留 |
| 取り扱い防護 | 細胞毒性薬取り扱い規程に従った防護措置が必要 |

<!-- review:begin jp-lf-20261225-docetaxel-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Docetaxel のデータには医薬品コードが 20 件あり、うち有効が 12 件、薬価基準から削除済みが 8 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 注液２０ｍｇ／２ｍＬ「ホスピーラ」 | 1 |
| 規格・剤形 | 注液８０ｍｇ／８ｍＬ「サンド」 | 1 |
| 規格・剤形 | 注２０ｍｇ／１ｍＬ「ニプロ」 | 1 |
| 規格・剤形 | 注８０ｍｇ／４ｍＬ「ニプロ」 | 1 |
| 規格・剤形 | 注２０ｍｇ／１ｍＬ（選） | 1 |
| 規格・剤形 | 注２０ｍｇ／１ｍＬ | 1 |
| 規格・剤形 | 注８０ｍｇ／４ｍＬ（選） | 1 |
| 規格・剤形 | 注用２０ｍｇ ０．５ｍＬ（溶解液付） | 1 |
| 規格・剤形 | ほか 4 種類 | 4 |
| 単剤／配合剤 | 単剤 | 12 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 12 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-docetaxel-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：主要な相互作用としてクラリスロマイシン（Major）があります。中等度ではアプレピタント、シメチジン、メトロニダゾール、ミコナゾール、ロラピタント、ロスバスタチン、シンバスタチン、チニダゾール、トログリタゾン、エリグルスタットが挙げられます。デキサメタゾン、プレドニゾロン、プレドニゾン、レボフロキサシンは軽微（Minor）です。

その他の警告・禁忌については添付文書を参照してください。

## 結論と次のステップ

**決定：Proceed with Guardrails**

**理由：**
- 再発ユーイング肉腫を対象とした完了済みの第 II 相試験や複数のコホート研究があり、ゲムシタビン併用を中心に一定の臨床的知見があります。一方、活性は控えめで、無作為化第 III 相試験による確証はありません。

**進める場合に必要なもの：**
- 添付文書の警告・禁忌の確認（現時点で未取得）
- 詳細な作用機序データの補充
- 単剤と併用レジメンの有効性を切り分ける比較データ
- 骨髄抑制、好中球減少、末梢神経障害に対する安全性モニタリング計画

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Beizray (docetaxel) prescribing information, Zydus Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8fb7d980-d6c7-468b-a9f0-adff16101a4b) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→乳癌、非小細胞肺癌、胃癌、頭頸部癌、卵巣癌、食道癌、子宮体癌、前立腺癌… | 訂正 | [添付文書（効能又は効果）：ワンタキソテール点滴静注20mg／1mL 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00059662、2026年10月 改訂（第6版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00059662)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 12 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 12 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：タキソテール、ワンタキソテール

**販売名（規格別）**：タキソテール点滴静注用20mg 0.5mL(溶解液付)、タキソテール点滴静注用80mg 2mL(溶解液付)、ドセタキセル点滴静注20mg/1mL、ドセタキセル点滴静注80mg/4mL、ドセタキセル点滴静注液120mg/12mL、ドセタキセル点滴静注液20mg/1mL、ドセタキセル点滴静注液20mg/2mL、ドセタキセル点滴静注液80mg/4mL、ドセタキセル点滴静注液80mg/8mL、ドセタキセル点滴静注用20mg 0.5mL(溶解液付)、ドセタキセル点滴静注用80mg 2mL(溶解液付)、ワンタキソテール点滴静注20mg/1mL、ワンタキソテール点滴静注80mg/4mL
<!-- brand-names:end -->

