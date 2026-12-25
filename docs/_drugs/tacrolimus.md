---
layout: default
title: Tacrolimus
parent: 高エビデンスレベル
nav_order: 293
evidence_level: L1
indication_count: 2
last_modified_at: 2026-12-01
monitor_inn: "Tacrolimus"
predicted_indications: ["seborrheic dermatitis", "parapsoriasis"]
description: "Tacrolimus：予測新適応症は脂漏性皮膚炎 (seborrheic dermatitis)（エビデンスレベル L1）。薬価基準の品目：33 件以上"
---

# Tacrolimus
{: .fs-9 }

エビデンスレベル: **L1** | 予測適応症: **2** 件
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

## Tacrolimus: 脂漏性皮膚炎 (seborrheic dermatitis)
{: .text-alpha }

## 一言要約

タクロリムスはカルシニューリン阻害薬で、元々は臓器移植における拒絶反応や自己免疫疾患の治療に使用されていました。
TxGNN モデルは**脂漏性皮膚炎 (Seborrheic Dermatitis)** に有効である可能性を予測しており、現在 **2 件の臨床試験**（うち Phase 3 が 1 件）と **20 編の文献**がこの方向性を支持しています。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 内服・注射：臓器移植（腎、肝、心、肺、膵、小腸）における拒絶反応の抑制、骨髄移植における拒絶反応及び移植片対宿主病の抑制（内服はさらに重症筋無力症、関節リウマチ、ループス腎炎、難治性の活動期潰瘍性大腸炎、多発性筋炎・皮膚筋炎に合併する間質性肺炎、細胞移植に伴う免疫反応の抑制）／軟膏：アトピー性皮膚炎／点眼：春季カタル（抗アレルギー剤が効果不十分な場合） |
| 予測新規適応症 | 脂漏性皮膚炎 (seborrheic dermatitis) |
| TxGNN 予測スコア | 0.9926 |
| エビデンスレベル | L1 |
| 日本市販状況 | 販売中（有効な承認 33 件以上） |
| 承認番号数 | 33 件以上 |
| 推奨決定 | Proceed with Guardrails |

<!-- review:begin jp-lic-20261201n-tacrolimus-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（プログラフカプセル1mg、プログラフ注射液2mg、プロトピック軟膏0.1％ 等）の効能又は効果は「内服・注射：臓器移植（腎、肝、心、肺、膵、小腸）における拒絶反応の抑制、骨髄移植における拒絶反応及び移植片対宿主病の抑制（内服はさらに重症筋無力症、関節リウマチ、ループス腎炎、難治性の活動期潰瘍性大腸炎、多発性筋炎・皮膚筋炎に合併する間質性肺炎、細胞移植に伴う免疫反応の抑制）／軟膏：アトピー性皮膚炎／点眼：春季カタル（抗アレルギー剤が効果不十分な場合）」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：プログラフカプセル1mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00044346、2026年6月 改訂（第6版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00044346)；[添付文書（効能又は効果）：プログラフ注射液2mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00059403、2026年3月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00059403)；[添付文書（効能又は効果）：プロトピック軟膏0.1％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00045821、2026年10月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00045821)；[添付文書（効能又は効果）：タリムス点眼液0.1％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00054599、2023年2月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00054599)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-tacrolimus-1 -->

> エビデンスレベルについて：L1 の基準は「完了した Phase 3 RCT が 2 件以上」ですが、脂漏性皮膚炎の完了済み Phase 3 は 1 件のみです。そのため、厳密に適用すると L2 相当になります。上記の L1 は、今回編纂したデータ上の判定をそのまま記載したものです。

## この予測が妥当である理由

米国 FDA が承認した Tacrolimus の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「タクロリムスは細胞内タンパク質であるFKBP-12に結合する。次いで、タクロリムス-FKBP-12、カルシウム、カルモジュリン及びカルシニューリン（哺乳類の細胞内に普遍的に存在する酵素）からなる複合体が形成され、カルシニューリンのホスファターゼ活性が阻害される。」英語原文："Tacrolimus binds to an intracellular protein, FKBP-12. A complex of tacrolimus-FKBP-12, calcium, calmodulin, and calcineurin (an ubiquitous mammalian intracellular enzyme) is then formed and the phosphatase activity of calcineurin inhibited."（[DailyMed: Envarsus Xr (tacrolimus) prescribing information, Veloxis Pharmaceuticals, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de2315b0-6344-43ac-9aea-3e3b68d828e7)、版 2025-02-26、参照日 2026-11-19）。既知の情報によると、タクロリムスはカルシニューリン阻害薬に分類される免疫抑制薬です。FKBP12 に結合してカルシニューリンを阻害し、NFAT を介した T 細胞の活性化と IL-2 などのサイトカイン産生を抑えます。

脂漏性皮膚炎は、皮脂分泌の多い部位に生じる慢性の炎症性皮膚疾患です。*Malassezia* 属真菌に対する異常な炎症反応が関与すると考えられています。タクロリムスは既にアトピー性皮膚炎（外用）で承認されており、皮膚の T 細胞性炎症を抑える作用が確立されています。この点で、脂漏性皮膚炎の炎症成分にも機序的に適用できると考えられます。

ただし、*Malassezia* に関連する炎症への作用は、もっともらしいものの確立はされていません。

## 臨床試験エビデンス

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT02004860](https://clinicaltrials.gov/study/NCT02004860) | Phase 3 | 完了 | 120 | 成人の顔面の重症脂漏性皮膚炎に対するタクロリムス軟膏（プロトピック）の維持療法。再発頻度の低下とステロイド外用の削減を目指す |
| [NCT01591070](https://clinicaltrials.gov/study/NCT01591070) | Phase 4 | 完了 | 104 | 0.1% タクロリムス軟膏を週 1〜2 回プロアクティブに使用し、成人顔面の脂漏性皮膚炎の寛解維持と増悪抑制を評価 |

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [39219446](https://pubmed.ncbi.nlm.nih.gov/39219446/) | 2024 | Meta-analysis | Clin Exp Allergy | 湿疹に対する外用抗炎症薬の Cochrane システマティックレビュー／ネットワークメタ解析 |
| [26512166](https://pubmed.ncbi.nlm.nih.gov/26512166/) | 2015 | Cohort | Ann Dermatol | 0.1% タクロリムス軟膏による顔面脂漏性皮膚炎の維持療法 |
| [19222250](https://pubmed.ncbi.nlm.nih.gov/19222250/) | 2009 | Review | Am J Clin Dermatol | 脂漏性皮膚炎における外用カルシニューリン阻害薬の病態、安全性、有効性。ステロイドの長期使用に代わる安全な選択肢と位置づけ |
| [27804089](https://pubmed.ncbi.nlm.nih.gov/27804089/) | 2017 | Systematic review | Am J Clin Dermatol | 顔面脂漏性皮膚炎の外用療法（抗真菌薬、角質溶解薬、ステロイド）のシステマティックレビュー |
| [24171300](https://pubmed.ncbi.nlm.nih.gov/24171300/) | 2013 | 臨床試験 | Ann Parasitol | 脂漏性皮膚炎患者 60 例で、セルタコナゾール 2% クリームとタクロリムス 0.03% クリームの有効性を比較 |
| [19213227](https://pubmed.ncbi.nlm.nih.gov/19213227/) | 2009 | Review | J Drugs Dermatol | 顔面脂漏性皮膚炎の現状と今後の治療の展望 |
| [31476936](https://pubmed.ncbi.nlm.nih.gov/31476936/) | 2019 | Review | J Cutan Med Surg | 外用カルシニューリン阻害薬の皮膚疾患への適応外使用に関するエビデンスの要約 |
| [17685874](https://pubmed.ncbi.nlm.nih.gov/17685874/) | 2007 | Review | Expert Opin Investig Drugs | 外用タクロリムスの新たな役割 |
| [15461548](https://pubmed.ncbi.nlm.nih.gov/15461548/) | 2004 | Review | Expert Opin Pharmacother | タクロリムス軟膏のアトピー性皮膚炎やその他の炎症性皮膚疾患への使用 |
| [11770914](https://pubmed.ncbi.nlm.nih.gov/11770914/) | 2001 | Review | Semin Cutan Med Surg | 外用タクロリムスとピメクロリムスの今後の方向性。乾癬、脂漏性皮膚炎、扁平苔癬などへの応用 |

<!-- review:begin jp-lt-20261225-tacrolimus-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Tacrolimus を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT00319917](https://clinicaltrials.gov/study/NCT00319917) | A Double Blind Placebo Controlled Study to Assess the Efficacy on Joint Damage in RA Patients | Phase 4 | Completed | 123 | Chyugoku Region • Hokkaido Region • Hokuriku Region ほか 5 施設 | 2006-04 – 2008-10 |
| [NCT06241118](https://clinicaltrials.gov/study/NCT06241118) | A Study to Evaluate the Efficacy and Safety of Subcutaneous Amlitelimab on Background Topical Corticosteroids Therapy in Participants Aged 12 Years an… | Phase 3 | Active Not Recruiting | 464 | Investigational Site Number : 3923113 • Investigational Site Number : 3923109 • Investigational Site Number : 3923110 ほか 5 施設 | 2024-02-29 – 2027-07-21 |
| [NCT01888432](https://clinicaltrials.gov/study/NCT01888432) | Efficacy and Safety of Everolimus in Liver Transplant Recipients of Living Donor Liver Transplants | Phase 3 | Completed | 285 | Novartis Investigative Site | 2013-09-25 – 2018-04-21 |
| [NCT06962800](https://clinicaltrials.gov/study/NCT06962800) | A Study to Learn More About the Effects and Safety of Felzartamab Infusions in Adults With Primary Membranous Nephropathy (PMN) | Phase 3 | Recruiting | 180 | National Hospital Organization Chiba Medical Center Chibahigashi National Hospital • Juntendo University Urayasu Hospital • Hokkaido University Hospital ほか 10 施設 | 2025-05-22 – 2031-01-17 |
| [NCT07204275](https://clinicaltrials.gov/study/NCT07204275) | Evaluation of Efficacy, Safety, and Tolerability of Povetacicept in Participants With Primary Membranous Nephropathy (pMN) | Phase 2/3 | Recruiting | 176 | Kanazawa University Hospital • Kasugai Municipal Hospital • St.Marianna University School of Medicine Hospital ほか 5 施設 | 2025-09-30 – 2029-06-27 |
| [NCT02373202](https://clinicaltrials.gov/study/NCT02373202) | A Study Assessing the Safety and Efficacy of Sarilumab Added to Non-MTX DMARDs or as Monotherapy in Japanese Patients With Active Rheumatoid Arthritis… | Phase 3 | Completed | 91 | Investigational Site Number 392010 • Investigational Site Number 392001 • Investigational Site Number 392070 ほか 37 施設 | 2015-02 – 2016-11 |
| [NCT00309088](https://clinicaltrials.gov/study/NCT00309088) | FK506 Phase 3 Study: a Study for Steroid Non-resistant Myasthenia Gravis (MG) Patients | Phase 3 | Completed | 80 | Chubu Region • Chugoku Region • Hokkaido Region ほか 6 施設 | 2006-04 – 2008-06 |
| [NCT00469131](https://clinicaltrials.gov/study/NCT00469131) | Effects of Immunosuppression on HCV Recurrence After Living Donor Liver Transplantation - Comparative Study Between Tacrolimus + MMF and Tacrolimus +… | Phase 3 | Completed | 79 | Kyoto University Hospital | 2003-09 – 2011-08 |
| [NCT00429377](https://clinicaltrials.gov/study/NCT00429377) | Phase 3 Study of Tacrolimus (FK506) for Lupus Nephritis: A Placebo Controlled, Double-Blind Multicenter, Comparative Study | Phase 3 | Completed | 64 | Chubu Region • Hokkaido Region • Hokuriku Region ほか 4 施設 | 2003-06 |
| [NCT00347048](https://clinicaltrials.gov/study/NCT00347048) | Tacrolimus (FK506) Study in Moderate to Severe Refractory Ulcerative Colitis Patients | Phase 3 | Completed | 62 | Chubu Region • Hokkaido Region • Kansai Region ほか 3 施設 | 2006-09 – 2008-04 |
| [NCT00567762](https://clinicaltrials.gov/study/NCT00567762) | Phase III Study of 0.1% Tacrolimus(FK506) Ophthalmic Suspension in Patients With Vernal Keratoconjunctivitis | Phase 3 | Completed | 56 | Ehime • Hokkaido • Kagoshima ほか 5 施設 | 2004-02 – 2004-09 |
| [NCT00567918](https://clinicaltrials.gov/study/NCT00567918) | Phase III, Long-Term, Open-Label, Extension Study of 0.1% Tacrolimus(FK506) Ophthalmic Suspension in Patients With Vernal Keratoconjunctivitis | Phase 3 | Completed | 52 | Ehime • Hokkaido • Kagoshima ほか 5 施設 | 2004-05 – 2008-01 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 18 件のうち 12 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-tacrolimus-1 -->

## 日本市販情報

件数と状態はクイック概要と下表のとおりです。以下は主な承認の記録です。

<!-- review:begin jp-lic-20261201s-tacrolimus-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では、タクロリムスは販売中で、有効な承認が 20 件あります。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-tacrolimus-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 660432014 | プロトピック軟膏０．１％ | 有効 |
| 622146301 | タクロリムス軟膏０．１％「ＰＰ」 | 有効 |
| 622438101 | タクロリムスカプセル５ｍｇ「サンド」 | 有効 |
| 622270501 | タクロリムス錠０．５ｍｇ「日医工」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 4 件です。

<!-- licenses:end -->

軟膏剤形（0.1%）が存在し、外用での脂漏性皮膚炎への使用と剤形面で整合します。

<!-- review:begin jp-lf-20261225-tacrolimus-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Tacrolimus のデータには医薬品コードが 33 件あり、うち有効が 33 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠 | 5 |
| 規格・剤形 | カプセル | 3 |
| 規格・剤形 | カプセル１ｍｇ | 2 |
| 規格・剤形 | 錠０．５ｍｇ「日医工」 | 1 |
| 規格・剤形 | 錠１．５ｍｇ「トーワ」 | 1 |
| 規格・剤形 | 錠０．５ｍｇ「あゆみ」 | 1 |
| 規格・剤形 | 錠５ｍｇ「日医工」 | 1 |
| 規格・剤形 | 錠５ｍｇ「トーワ」 | 1 |
| 規格・剤形 | ほか 18 種類 | 18 |
| 単剤／配合剤 | 単剤 | 33 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 33 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-tacrolimus-1 -->

## 安全性に関する考慮事項

- **禁忌（薬物-疾患関係上の関連）**：添付文書の記載ではなく、薬物-疾患関係に基づく情報です。高血圧、QT 延長症候群、肝不全、腎疾患、糖尿病・高血糖、てんかん、感染症（単純ヘルペス、帯状疱疹、進行性多巣性白質脳症など）、悪性腫瘍・リンパ腫、後頭葉白質脳症症候群などが挙げられています。主に全身投与での懸念ですが、外用でも感染症や悪性腫瘍に関する注意は必要です。
- **薬物相互作用**：100 件が検出されています。主要（Major）なものは、アムホテリシン B、ロペラミド、メサラジン、オメプラゾール、バルサラジドです。中等度（Moderate）のものには、ファモチジン、ラベプラゾール、各種ステロイド（ヒドロコルチゾン、デキサメタゾンなど）、メトホルミン、アプレピタントなどがあります。外用では全身曝露が小さいため影響は限定的と考えられますが、確認が必要です。
- **関連する文献上の注意**：外用カルシニューリン阻害薬のがんリスクを評価したメタ解析（PMID: 36370744）があります。また、外用タクロリムス使用中の飲酒による皮膚刺激も報告されています。

警告・禁忌の添付文書情報は今回のデータに含まれていないため、添付文書で確認してください。

## 結論と次のステップ

**決定：Proceed with Guardrails**

**理由：**
- 脂漏性皮膚炎に対し、完了済みの Phase 3 試験（n=120）と Phase 4 試験（n=104）があります。維持療法を検討した文献や機序面の裏付けもあり、エビデンスは一定程度あります。
- 一方で、Phase 3 は 1 件のみで、結果の詳細は今回のデータに含まれていません。

<!-- review:begin jp-lic-20261106-tacrolimus-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「一方で、Phase 3 は 1 件のみで、結果の詳細は今回のデータに含まれていません。日本では脂漏性皮膚炎の適応がなく、現在有効な承認もありません。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-tacrolimus-1 -->

**進める場合に必要なもの：**
- 作用機序データ（MOA）の補充
- 添付文書（PMDA）の警告・禁忌情報の取得と、安全性スクリーニングの実施
- NCT02004860 などの試験結果（有効性・再発抑制効果）の精査
- 日本での販売状況（現在の供給）の確認
- 外用での長期使用に伴う感染症・悪性腫瘍リスクのモニタリング計画
- 外用剤形（軟膏）に限定した投与経路の検討

<!-- review:begin jp-lic-20261106-tacrolimus-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「日本での販売状況（承認取消の経緯と現在の供給）の確認」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-tacrolimus-2 -->

## 補足：その他の予測適応症（参考）

| 予測適応症 | TxGNN スコア | エビデンスレベル | 推奨 |
|-----------|-------------|-----------------|------|
| 類乾癬 (Parapsoriasis) | 0.9924 | L5 | Research Question |

ケロイド性痤瘡は、タクロリムス使用中の移植患者での発症報告があり、治療効果ではなく有害事象の可能性を示唆しています。慢性萎縮性肢端皮膚炎は感染症であり、免疫抑制が悪化させるおそれがあります。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本では脂漏性皮膚炎の適応がなく、現在有効な承認もありません」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「承認取消の経緯と」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Envarsus Xr (tacrolimus) prescribing information, Veloxis Pharmaceuticals, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de2315b0-6344-43ac-9aea-3e3b68d828e7) |
| 2026-12-01 | 「日本では、タクロリムスは販売中で、有効な承認が 20 件あります。」→件数と状態はクイック概要と下表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→内服・注射：臓器移植（腎、肝、心、肺、膵、小腸）における拒絶反応の抑制、骨髄移植における拒… | 訂正 | [添付文書（効能又は効果）：プログラフカプセル1mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00044346、2026年6月 改訂（第6版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00044346)；[添付文書（効能又は効果）：プログラフ注射液2mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00059403、2026年3月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00059403)；[添付文書（効能又は効果）：プロトピック軟膏0.1％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00045821、2026年10月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00045821)；[添付文書（効能又は効果）：タリムス点眼液0.1％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00054599、2023年2月 改訂（第1版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00054599)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 33 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 12 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：グラセプター、タリムス、プログラフ、プロトピック

**販売名（規格別）**：タクロリムス5mg錠、タクロリムスカプセル0.5mg、タクロリムスカプセル1mg、タクロリムスカプセル5mg、タクロリムス軟膏0.1%、タクロリムス錠0.5mg、タクロリムス錠1.5mg、タクロリムス錠1mg、タクロリムス錠2mg、タクロリムス錠3mg、タクロリムス錠5mg、プログラフカプセル0.5mg、プログラフカプセル1mg、プログラフカプセル5mg、プログラフ注射液2mg 0.4mL、プログラフ注射液5mg 1mL、プログラフ顆粒0.2mg、プログラフ顆粒1mg、プロトピック軟膏0.03%小児用、プロトピック軟膏0.1%
<!-- brand-names:end -->

