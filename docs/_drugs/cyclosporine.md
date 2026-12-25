---
layout: default
title: Cyclosporine
parent: モデル予測のみ
nav_order: 100
evidence_level: L5
indication_count: 7
monitor_inn: "Cyclosporine"
predicted_indications: ["granulomatous disease, chronic, autosomal recessive", "brain aneurysm", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "congenital ichthyosiform erythroderma", "fetal erythroblastosis", "brachydactyly-syndactyly syndrome", "prolapse of lacrimal gland"]
last_modified_at: 2026-12-01
description: "Cyclosporine：予測新適応症は慢性肉芽腫症、常染色体劣性 (granulomatous disease, chronic, autosomal recessive)（エビデンスレベル L5）。薬価基準の品目：20 件以上"
---

# Cyclosporine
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

## シクロスポリン：カルシニューリン阻害薬 → 慢性肉芽腫症、常染色体劣性 (granulomatous disease, chronic, autosomal recessive)
{: .text-alpha }

## 一言要約

シクロスポリンはカルシニューリン阻害作用を持つ免疫抑制薬です。
TxGNN モデルは**慢性肉芽腫症、常染色体劣性 (granulomatous disease, chronic, autosomal recessive)** に有効である可能性を予測しています。
ただし、この疾患を直接検討した臨床試験はなく、関連文献は幹細胞移植に関する **1 編**のみで、エビデンスは限定的です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 臓器移植（腎、肝、心、肺、膵、小腸）における拒絶反応の抑制、骨髄移植における拒絶反応及び移植片対宿主病の抑制、ベーチェット病（眼症状のある場合）及びその他の非感染性ぶどう膜炎、尋常性乾癬・膿疱性乾癬・乾癬性紅皮症・乾癬性関節炎、再生不良性貧血・赤芽球癆、ネフローゼ症候群、全身型重症筋無力症、アトピー性皮膚炎、川崎病の急性期（内用液）、細胞移植に伴う免疫反応の抑制（いずれも条件付き） |
| 予測新規適応症 | 慢性肉芽腫症、常染色体劣性 (granulomatous disease, chronic, autosomal recessive) |
| TxGNN 予測スコア | 0.9968 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 20 件以上） |
| 承認番号数 | 20 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-cyclosporine-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（ネオーラル内用液10％）の効能又は効果は「臓器移植（腎、肝、心、肺、膵、小腸）における拒絶反応の抑制、骨髄移植における拒絶反応及び移植片対宿主病の抑制、ベーチェット病（眼症状のある場合）及びその他の非感染性ぶどう膜炎、尋常性乾癬・膿疱性乾癬・乾癬性紅皮症・乾癬性関節炎、再生不良性貧血・赤芽球癆、ネフローゼ症候群、全身型重症筋無力症、アトピー性皮膚炎、川崎病の急性期（内用液）、細胞移植に伴う免疫反応の抑制（いずれも条件付き）」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ネオーラル内用液10％ 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00057440、2026年5月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00057440)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-cyclosporine-1 -->

## この予測が妥当である理由

米国 FDA が承認した Cyclosporine の添付文書（Prescribing Information）の「Clinical Pharmacology」の項によると（非公式訳）、「シクロスポリンは強力な免疫抑制薬であり、動物において皮膚、腎臓、肝臓、心臓、膵臓、骨髄、小腸および肺の同種移植片の生着期間を延長する。シクロスポリンは、多くの動物種において様々な臓器について、一部の体液性免疫を抑制し、さらにそれ以上に、同種移植片拒絶反応、遅延型過敏症、実験的アレルギー性脳脊髄炎、フロイントアジュバント関節炎および移植片対宿主病などの細胞性免疫反応を抑制することが示されている。」英語原文："Cyclosporine is a potent immunosuppressive agent that in animals prolongs survival of allogeneic transplants involving skin, kidney, liver, heart, pancreas, bone marrow, small intestine, and lung. Cyclosporine has been demonstrated to suppress some humoral immunity and to a greater extent, cell-mediated immune reactions such as allograft rejection, delayed hypersensitivity, experimental allergic encephalomyelitis, Freund’s adjuvant arthritis, and graft versus host disease in many animal species for a variety of organs."（[DailyMed: Cyclosporine, Modfied (cyclosporine) prescribing information, Apotex Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5baaf78c-90f6-abcf-52c8-814490f3cf9f)、版 2026-09-10、参照日 2026-11-19）。既知の情報によると、シクロスポリンはカルシニューリン阻害薬で、T 細胞の活性化を抑制します。

慢性肉芽腫症は食細胞の機能不全を本態とする疾患です。シクロスポリンがこの基礎的欠陥を治療する根拠は示されていません。関連が考えられるのは造血幹細胞移植の場面で、移植片対宿主病（GVHD）の予防に用いられる可能性があるという点に限られます。つまり、疾患そのものへの効果というより、移植を支える補助的な役割と考えられます。

今回の文献は、同胞または非血縁ドナーからの幹細胞移植で良好な生存が得られたという報告です。シクロスポリンの効果を直接検証したものではなく、この予測を直接支持するエビデンスとは言えません。そのため、エビデンスレベルは L5 と判定します。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [22078471](https://pubmed.ncbi.nlm.nih.gov/22078471/) | 2012 | Cohort | J Allergy Clin Immunol | 慢性肉芽腫症に対する同胞または非血縁ドナーからの幹細胞移植で良好な生存が報告された。シクロスポリン自体の効果は検討されていない |

<!-- review:begin jp-lt-20261225-cyclosporine-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Cyclosporine を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT00658320](https://clinicaltrials.gov/study/NCT00658320) | Concentration Controlled Everolimus With Reduced Dose Cyclosporine Versus Mycophenolate Mofetil With Standard Dose Cyclosporine in de Novo Renal Trans… | Phase 3 | Completed | 122 | Novartis Pharma K.K., Japan | 2008-02 – 2012-05 |
| [NCT04328727](https://clinicaltrials.gov/study/NCT04328727) | Combination of Eltrombopag With Immunosuppressive Therapy in East-Asian Patients With Severe Aplastic Anemia | Phase 2 | Completed | 36 | Novartis Investigative Site | 2020-11-04 – 2024-12-06 |
| [NCT04542252](https://clinicaltrials.gov/study/NCT04542252) | Drug-Drug Interaction Study of Intravenous Administration of SyB V-1901 and Cyclosporine in Japanese Healthy Subjects | Phase 1 | Completed | 13 | Research Site | 2020-11-09 – 2021-01-29 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 3 件のうち 3 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-cyclosporine-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 621674801 | シクロスポリンカプセル５０ｍｇ「日医工」 | 有効 |
| 622056201 | シクロスポリンカプセル１０ｍｇ「トーワ」 | 有効 |
| 610443018 | ネオーラル１０ｍｇカプセル | 有効 |
| 621326201 | ネオーラル内用液１０％ | 有効 |
| 622879201 | シクロスポリンカプセル２５ｍｇ「サンド」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

承認記録は少なくとも 20 件ありますが、一覧は一部のみの可能性があります。

<!-- review:begin jp-lf-20261225-cyclosporine-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Cyclosporine のデータには医薬品コードが 20 件あり、うち有効が 20 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | カプセル | 5 |
| 規格・剤形 | カプセル（選） | 3 |
| 規格・剤形 | カプセル５０ｍｇ「日医工」 | 1 |
| 規格・剤形 | カプセル１０ｍｇ「トーワ」 | 1 |
| 規格・剤形 | カプセル５０ｍｇ「トーワ」 | 1 |
| 規格・剤形 | カプセル２５ｍｇ「サンド」 | 1 |
| 規格・剤形 | 液１０％ | 1 |
| 規格・剤形 | カプセル２５ｍｇ「ＶＴＲＳ」 | 1 |
| 規格・剤形 | ほか 6 種類 | 6 |
| 単剤／配合剤 | 単剤 | 20 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 20 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-cyclosporine-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：100 件の相互作用が確認されています。主なものは以下のとおりです。
  - 重大（Major）：ロペラミド
  - 中等度（Moderate）：リファキシミンを除き、ラベプラゾール、ヒドロコルチゾン、アムホテリシン B、ブプロピオン、アプレピタント、メサラジン、アセチルサリチル酸、デキサメタゾン、メトロニダゾール、ブデソニドなど

## 結論と次のステップ

**決定：Hold**

**理由：**
- この疾患を直接検討した臨床試験はなく、文献も幹細胞移植に関する 1 編のみで、シクロスポリンの有効性を示すものではありません。予測スコアは高いものの、機序的な裏付けも限定的です。

**進める場合に必要なもの：**
- 慢性肉芽腫症の移植におけるシクロスポリンの役割を直接検討した臨床データ
- 詳細な作用機序データ（MOA）
- 添付文書に基づく警告・禁忌情報の確認
- 承認適応症を含む国内承認情報の補完

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Cyclosporine, Modfied (cyclosporine) prescribing information, Apotex Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5baaf78c-90f6-abcf-52c8-814490f3cf9f) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→臓器移植（腎、肝、心、肺、膵、小腸）における拒絶反応の抑制、骨髄移植における拒絶反応及び移… | 訂正 | [添付文書（効能又は効果）：ネオーラル内用液10％ 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00057440、2026年5月 改訂（第4版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00057440)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 20 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 3 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ネオーラル

**販売名（規格別）**：シクロスポリン10mgカプセル、シクロスポリン25mgカプセル、シクロスポリン50mgカプセル、シクロスポリンカプセル10mg、シクロスポリンカプセル25mg、シクロスポリンカプセル50mg、シクロスポリン細粒17%、ネオーラル10mgカプセル、ネオーラル25mgカプセル、ネオーラル50mgカプセル、ネオーラル内用液10%
<!-- brand-names:end -->

