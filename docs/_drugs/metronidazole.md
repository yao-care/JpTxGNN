---
layout: default
title: Metronidazole
parent: モデル予測のみ
nav_order: 209
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-01
description: "Metronidazole：予測新適応症はニューモシスチス症 (Pneumocystosis)（エビデンスレベル L5）。既存適応症：トリコモナス症、嫌気性菌感染症、感染性腸炎、細菌性腟症、ヘリコバクター・ピロリ感染症、アメーバ赤痢など"
monitor_inn: "Metronidazole"
predicted_indications: ["pneumocystosis", "punctate epithelial keratoconjunctivitis", "ulcerative proctosigmoiditis", "nocardiosis", "postmenopausal atrophic vaginitis", "Cryptococcal meningitis", "papillary conjunctivitis", "myiasis", "cap polyposis", "ulceration of vulva"]
---

# Metronidazole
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

## メトロニダゾール：抗菌薬・抗原虫薬から ニューモシスチス症 へ
{: .text-alpha }

## 一言要約

メトロニダゾールは、抗菌薬・抗原虫薬・DNA合成阻害薬として使われてきた薬です。
TxGNN モデルは **ニューモシスチス症 (Pneumocystosis)** に有効である可能性を予測しています（予測スコア 0.9999）。
ただし、関連する臨床試験は **0 件**で、文献 10 編も一般的な抗寄生虫薬の総説や HIV 関連の症例報告が中心です。メトロニダゾールの有効性を示すものはなく、エビデンスは弱い状態です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 内服錠：トリコモナス症、嫌気性菌感染症、感染性腸炎（偽膜性大腸炎を含む）、細菌性腟症、ヘリコバクター・ピロリ感染症、アメーバ赤痢、ランブル鞭毛虫感染症／腟錠：トリコモナス腟炎、細菌性腟症／ゲル：がん性皮膚潰瘍部位の殺菌・臭気の軽減、酒さ |
| 予測新規適応症 | ニューモシスチス症 (Pneumocystosis) |
| TxGNN 予測スコア | 0.9999 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 4 件／全 4 件） |
| 承認番号数 | 4 件（有効 4 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201o-metronidazole-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／抗菌薬、抗原虫薬、DNA合成阻害薬」でした。訂正：添付文書（フラジール内服錠250mg、フラジール腟錠250mg、ロゼックスゲル0.75％）の効能・効果は「内服錠：トリコモナス症、嫌気性菌感染症、感染性腸炎（偽膜性大腸炎を含む）、細菌性腟症、ヘリコバクター・ピロリ感染症、アメーバ赤痢、ランブル鞭毛虫感染症／腟錠：トリコモナス腟炎、細菌性腟症／ゲル：がん性皮膚潰瘍部位の殺菌・臭気の軽減、酒さ」です。「抗菌薬、抗原虫薬、DNA合成阻害薬」は効能・効果ではなく薬効分類の名称（KEGG の薬効分類）です（2026-12-01 確認）。出典：[添付文書（効能または効果）：フラジール内服錠250mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00054871）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00054871)；[添付文書（効能または効果）：フラジール腟錠250mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00054870）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00054870)；[添付文書（効能または効果）：ロゼックスゲル0.75％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00065137）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00065137)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-metronidazole-1 -->

## この予測が妥当である理由

米国 FDA が承認した Metronidazole の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「ニトロイミダゾール系薬剤であるメトロニダゾールは、嫌気性環境下で大部分の偏性嫌気性菌に対して抗菌作用を示す。メトロニダゾールは受動拡散により菌体内に入り、感受性嫌気性菌の細胞質内で活性化されると還元される。この過程には、フェレドキシン等の細胞内電子伝達供与体、及びメトロニダゾールのニトロ基への電子の移動が含まれ、これにより短寿命のニトロソフリーラジカルが生成される。」英語原文："Metronidazole, a nitroimidazole, exerts antibacterial effects in an anaerobic environment against most obligate anaerobes. Once metronidazole enters the organism by passive diffusion and activated in the cytoplasm of susceptible anaerobic bacteria, it is reduced; this process includes intra-cellular electron transport donors such as ferredoxin and transfer of an electron to the nitro group of the metronidazole leading to formation of a short-lived nitroso free radical."（[DailyMed: metronidazole prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=49360d6f-c8b3-420e-af75-154cf7b05255)、版 2026-11-02、参照日 2026-11-19）。既知の情報によると、メトロニダゾールはニトロイミダゾール系の薬で、嫌気的条件下で活性化され、DNA を傷害するラジカルを生じます。この作用で嫌気性菌や原虫に効果を示します。

ニューモシスチスは好気性の真菌で、メトロニダゾールに感受性を示す標的は確立されていません。既存適応症（嫌気性菌・原虫感染）との関連も薄く、今回の予測は TxGNN のスコアだけが根拠です。機序面から適用できるとは現時点で言えません。

取得した文献は、抗寄生虫薬の総説（1980〜1992年）、AIDS の日和見感染の総説、PCP を合併した症例報告などです。多くは PCP の標準治療にトリメトプリム・スルファメトキサゾールを挙げており、メトロニダゾールの有効性を示すものではありません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [1545596](https://pubmed.ncbi.nlm.nih.gov/1545596/) | 1992 | Review | Mayo Clin Proc | 抗寄生虫薬全般の総説。耐性や副作用が課題として挙げられている |
| [7355683](https://pubmed.ncbi.nlm.nih.gov/7355683/) | 1980 | Review | Am Fam Physician | メトロニダゾールはアメーバ症やトリコモナス症に使用。ニューモシスチス肺炎にはトリメトプリム・スルファメトキサゾールが選択される |
| [1782741](https://pubmed.ncbi.nlm.nih.gov/1782741/) | 1991 | Review | Clin Pharmacokinet | 原虫感染症の薬物療法を薬物動態の観点から整理 |
| [2996829](https://pubmed.ncbi.nlm.nih.gov/2996829/) | 1985 | Review | Clin Pharm | AIDS の感染症治療の総説。ニューモシスチス肺炎が最多 |
| [26518395](https://pubmed.ncbi.nlm.nih.gov/26518395/) | 2015 | Review | Top Antivir Med | HIV 関連日和見感染の現状 |
| [6771863](https://pubmed.ncbi.nlm.nih.gov/6771863/) | 1980 | Review | Rev Infect Dis | 抗菌薬予防投与試験の批判的検討 |
| [6282154](https://pubmed.ncbi.nlm.nih.gov/6282154/) | 1982 | 症例報告 | Am Rev Respir Dis | メトロニダゾール等の投与歴がある健常成人に発症した PCP とサイトメガロウイルス肺炎 |
| [2338506](https://pubmed.ncbi.nlm.nih.gov/2338506/) | 1990 | 症例報告 | 感染症学雑誌 | アメーバ赤痢にメトロニダゾールが奏効した AIDS 患者が、のちに PCP を発症 |
| [16496064](https://pubmed.ncbi.nlm.nih.gov/16496064/) | 2005 | 症例報告 | J Formos Med Assoc | AIDS 患者のアメーバ性大腸炎とサイトメガロウイルスによる結腸穿孔 |
| [42178576](https://pubmed.ncbi.nlm.nih.gov/42178576/) | 2026 | 症例報告 | J Med Case Rep | サルコイドーシスに伴う小脳膿瘍の症例 |

<!-- review:begin jp-lt-20261225-metronidazole-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Metronidazole を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT00508690](https://clinicaltrials.gov/study/NCT00508690) | Trial of Antibiotic Prophylaxis in Elective Laparoscopic Colorectal Surgery: Oral and Systemic Versus Systemic Antibiotics | Phase 3 | Completed | 584 | Kyoto Univercity Hospital • National Hospital Organization, Kyoto Medical Center • Kyoto Katsura Hospital ほか 2 施設 | 2007-09 – 2011-12 |
| [NCT02827942](https://clinicaltrials.gov/study/NCT02827942) | Comparison of Vonoprazan-based Dual and Triple Therapies for H. Pylori Eradication | Phase 3 | Completed | 112 | Hamamatsu University School of Medicine | 2016-07-01 – 2019-03-31 |
| [NCT04927312](https://clinicaltrials.gov/study/NCT04927312) | Study to Assess Efficacy and Safety of PF-06947386 in Japanese Adult Patients With Complicated Intra-abdominal Infection | Phase 3 | Completed | 60 | Nagoya Ekisaikai Hospital • National Hospital Organization Nagoya Medical Center • National Hospital Organization Toyohashi Medical Center ほか 25 施設 | 2021-10-01 – 2022-09-15 |
| [NCT01473836](https://clinicaltrials.gov/study/NCT01473836) | A Phase 3 Study Of Intravenous Metronidazole For Intrabdominal Infection | Phase 3 | Completed | 38 | Daiyukai First Hospital • Hirosaki National Hospital • National Hospital Organization Chiba Medical Center ほか 12 施設 | 2011-11 – 2012-10 |
| [NCT00197418](https://clinicaltrials.gov/study/NCT00197418) | Second Line Therapy for the Cure of Helicobacter Pylori (H. Pylori) Infection | Phase 2/3 | Unknown | – | Hamamatsu University School of Medicine | 2003-08 |
| [NCT07913347](https://clinicaltrials.gov/study/NCT07913347) | Safety, Dosage, and Microbiome Engraftment Study of MGT-006 for Ulcerative Colitis (ROOT Study) | Phase 1/2 | Recruiting | 54 | Fukuoka University Hospital • Sapporo Medical University Hospital • Kawasaki Medical School Hospital ほか 6 施設 | 2026-07-09 – 2028-09-30 |
| [NCT01407016](https://clinicaltrials.gov/study/NCT01407016) | A Study To Assess The Safety, Tolerability And Pharmacokinetics Of Metronidazole Injection In Healthy Japanese Subjects | Phase 1 | Completed | 6 | Pfizer Investigational Site | 2011-08 – 2011-09 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 7 件のうち 7 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-metronidazole-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620007756 | フラジール腟錠２５０ｍｇ | 有効 |
| 622405101 | ロゼックスゲル０．７５％ | 有効 |
| 622979501 | メトロニダゾールゲル０．７５％「マルイシ」 | 有効 |
| 620007057 | フラジール内服錠２５０ｍｇ | 有効 |

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-metronidazole-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Metronidazole のデータには医薬品コードが 4 件あり、うち有効が 4 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠２５０ｍｇ | 2 |
| 規格・剤形 | ゲル０．７５％ | 1 |
| 規格・剤形 | ゲル０．７５％「マルイシ」 | 1 |
| 単剤／配合剤 | 単剤 | 4 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 4 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-metronidazole-1 -->

## 安全性に関する考慮事項

- **禁忌（関連疾患）**：肝不全、肝疾患、てんかん、腎疾患、血液疾患、好中球減少症、無顆粒球症、白血球減少症、末梢神経障害、脳疾患、視神経疾患、血液凝固障害、うっ血性心不全、糖尿病、糖尿病性ケトアシドーシス、痛風、胆嚢疾患、皮膚炎、非感染性髄膜炎、物質乱用・依存などが挙げられています。これらは添付文書に基づく情報ではなく、確認が必要です。
- **薬物相互作用**：100 件が検出されました（今回の一覧は 20 件）。主なものは次のとおりです。
  - 重大（Major）：エタノール
  - 中等度（Moderate）：パクリタキセル、アダリムマブ、トラスツズマブ エムタンシン、エチニルエストラジオール、エストラジオール、ブタルビタール、アミオダロン、セレコキシブ、アモバルビタール、ロペラミド

詳細な警告・禁忌は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
ニューモシスチスは好気性真菌で、メトロニダゾールの作用機序（嫌気的活性化）と合致しません。臨床試験もなく、文献に有効性を示すものがないため、スコアが高くても根拠は予測のみ（L5）です。日本での件数と状態はクイック概要と日本市販情報の表にあります。

<!-- review:begin jp-lic-20261201s-metronidazole-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では販売されており、4件の承認すべてが有効です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-metronidazole-1 -->

**進める場合に必要なもの：**
- PMDA 添付文書の警告・禁忌の確認（現時点で未取得）
- 詳細な作用機序データ（DrugBank など）
- ニューモシスチスに対する in vitro・前臨床での活性データ
- 参考：同じ予測リストでは、外陰部潰瘍（L3）、キャップポリポーシス（L4）、潰瘍性直腸S状結腸炎（L4）、ハエ症（L4）のほうが文献の裏付けがあり、優先して検討する価値があります。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: metronidazole prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=49360d6f-c8b3-420e-af75-154cf7b05255) |
| 2026-12-01 | 「日本では販売されており、4件の承認すべてが有効です。」→日本での件数と状態はクイック概要と日本市販情報の表にあります。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：抗菌薬、抗原虫薬、DNA合成阻害薬→内服錠：トリコモナス症、嫌気性菌感染症、感染性腸炎（偽膜性大腸炎を含む）、細菌性… | 訂正 | [添付文書（効能または効果）：フラジール内服錠250mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00054871）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00054871)；[添付文書（効能または効果）：フラジール腟錠250mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00054870）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00054870)；[添付文書（効能または効果）：ロゼックスゲル0.75％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00065137）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00065137)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：抗菌薬、抗原虫薬、DNA合成阻害薬→トリコモナス症、嫌気性菌感染症、感染性腸炎、細菌性腟症、ヘリコバクター・ピロリ感… | 訂正 | [添付文書（効能または効果）：フラジール内服錠250mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00054871）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00054871)；[添付文書（効能または効果）：フラジール腟錠250mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00054870）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00054870)；[添付文書（効能または効果）：ロゼックスゲル0.75％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00065137）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00065137)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 4 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 7 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：フラジール内服、フラジール腟、ロゼックス

**販売名（規格別）**：フラジール内服錠250mg、フラジール腟錠250mg、メトロニダゾールゲル0.75%、ロゼックスゲル0.75%
<!-- brand-names:end -->

