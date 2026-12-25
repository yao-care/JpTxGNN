---
layout: default
title: Lamivudine
parent: モデル予測のみ
nav_order: 200
evidence_level: L5
indication_count: 5
monitor_inn: "Lamivudine"
predicted_indications: ["simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "obsolete familial combined hyperlipidemia", "chronic hepatitis C virus infection"]
last_modified_at: 2026-12-01
description: "Lamivudine：予測新適応症はサル免疫不全ウイルス感染症 (simian immunodeficiency virus infection)（エビデンスレベル L5）。薬価基準の品目：3 件（現在収載 3 件）"
---

# Lamivudine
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

## ラミブジン：逆転写酵素阻害薬 → サル免疫不全ウイルス感染症 (simian immunodeficiency virus infection)
{: .text-alpha }

## 一言要約

ラミブジンはヌクレオシド系逆転写酵素阻害薬です。
TxGNN モデルは**サル免疫不全ウイルス感染症 (simian immunodeficiency virus infection)** に有効である可能性を予測しています。
関連する臨床試験の登録はなく、**15 編の文献**（主にマカクを用いた動物実験や in vitro 研究）が間接的に支持しているのみです。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | HIV感染症における他の抗HIV薬との併用療法（エピビル）／B型肝炎ウイルスの増殖を伴い肝機能の異常が確認されたB型慢性肝疾患におけるB型肝炎ウイルスの増殖抑制（ゼフィックス） |
| 予測新規適応症 | サル免疫不全ウイルス感染症 (simian immunodeficiency virus infection) |
| TxGNN 予測スコア | 0.9993 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 3 件／全 3 件） |
| 承認番号数 | 3 件（有効 3 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-lamivudine-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（エピビル錠150、ゼフィックス錠100）の効能又は効果は「HIV感染症における他の抗HIV薬との併用療法（エピビル）／B型肝炎ウイルスの増殖を伴い肝機能の異常が確認されたB型慢性肝疾患におけるB型肝炎ウイルスの増殖抑制（ゼフィックス）」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：エピビル錠150 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00049786、2024年8月 改訂（第5版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00049786)；[添付文書（効能又は効果）：ゼフィックス錠100（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00046338、2026年2月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00046338)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-lamivudine-1 -->

## この予測が妥当である理由

米国 FDA が承認した Lamivudine の添付文書（Prescribing Information）の「Mechanism of Action」および「Microbiology」の項によると（非公式訳）、「ラミブジンは抗レトロウイルス薬である。[…] ラミブジンは合成ヌクレオシド類似体である。ラミブジンは細胞内でリン酸化され、活性代謝物である5′-三リン酸体、ラミブジン三リン酸（3TC-TP）となる。3TC-TPの主な作用機序は、ヌクレオチド類似体の取り込み後のDNA鎖伸長停止によるHIV-1逆転写酵素（RT）の阻害である。」英語原文："Lamivudine is an antiretroviral agent. […] Lamivudine is a synthetic nucleoside analogue. Intracellularly, lamivudine is phosphorylated to its active 5′-triphosphate metabolite, lamivudine triphosphate (3TC-TP). The principal mode of action of 3TC-TP is inhibition of HIV-1 reverse transcriptase (RT) via DNA chain termination after incorporation of the nucleotide analogue."（[DailyMed: Epivir (lamivudine) prescribing information, ViiV Healthcare Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=89226149-47fa-4f7d-bb1f-1aa7034486b8)、版 2024-08-15、参照日 2026-11-19）。既知の情報として、ラミブジンはヌクレオシド系逆転写酵素阻害薬であり、レトロウイルスの逆転写酵素を阻害します。SIV の逆転写酵素も阻害するため、マカクモデルで活性が確認されています。

SIV はヒト免疫不全ウイルス (HIV) の動物モデルとして用いられるウイルスです。逆転写酵素の構造が似ているため、機序的には適用可能と考えられます。ただし、SIV はヒトの疾患ではなく、このエビデンスはヒトへの再利用には間接的です。

なお、収載された文献は SIV を研究対象とする動物実験が中心です。ただし、ヒトの SIV 感染症に対する臨床的な治療を直接検討した研究ではありません。このためエビデンスレベルは L5 としています。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [12021341](https://pubmed.ncbi.nlm.nih.gov/12021341/) | 2002 | 動物実験 | Journal of Virology | ラミブジンまたはエムトリシタビン投与の新生仔マカクで M184V 変異が 5 週以内に出現。変異ウイルスは適応度が低下 |
| [19240457](https://pubmed.ncbi.nlm.nih.gov/19240457/) | 2009 | 動物実験 | AIDS | ジドブジン・ラミブジン・インジナビルによる曝露後予防の、マカクでの経腟 SIV 感染に対する効果を評価 |
| [16973590](https://pubmed.ncbi.nlm.nih.gov/16973590/) | 2006 | 動物実験 | Journal of Virology | SIV 感染マカクへの 4 剤併用療法でのウイルス量の急速な減少 |
| [12502828](https://pubmed.ncbi.nlm.nih.gov/12502828/) | 2003 | 動物実験 | Journal of Virology | ラミブジン併用下でもテノホビルにより SIV の M184V 変異の復帰が選択される |
| [15919889](https://pubmed.ncbi.nlm.nih.gov/15919889/) | 2005 | 動物実験 | Journal of Virology | エファビレンツ・ラミブジン・テノホビル併用が RT-SHIV 感染マカクのウイルス量を抑制 |
| [11689641](https://pubmed.ncbi.nlm.nih.gov/11689641/) | 2001 | 動物実験 | Journal of Virology | SHIV 感染マカクで、HAART によるウイルス血症の抑制後も骨髄造血障害が持続 |
| [31658118](https://pubmed.ncbi.nlm.nih.gov/31658118/) | 2020 | レビュー | Current Opinion in HIV and AIDS | イスラトラビルの HIV-1 の治療・予防における役割を論じたレビュー（ラミブジン自体は主題ではない） |
| [39509655](https://pubmed.ncbi.nlm.nih.gov/39509655/) | 2024 | レビュー | AIDS Reviews | コートジボワールの HIV-1・HIV-2 流行の実態。SIV は HIV の生物学的前駆体として言及 |
| [15040537](https://pubmed.ncbi.nlm.nih.gov/15040537/) | 2004 | 記載なし | Antiviral Therapy | HIV-2、SIV、SHIV の各種抗 HIV-1 薬への感受性を評価 |
| [12163615](https://pubmed.ncbi.nlm.nih.gov/12163615/) | 2002 | 記載なし | Journal of Virology | M184V 変異が弱毒化 SIV の復帰を遅らせる |

<!-- review:begin jp-lt-20261225-lamivudine-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Lamivudine を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT00544128](https://clinicaltrials.gov/study/NCT00544128) | Comparison of Epzicom and Truvada for the Initial Once Daily HIV Treatment | Phase 4 | Completed | 109 | International Medical Center of Japan | 2007-10 – 2012-02 |
| [NCT00337922](https://clinicaltrials.gov/study/NCT00337922) | Pharmacokinetic Study Of EPZICOM Tablet | Phase 4 | Completed | 8 | GSK Investigational Site | 2006-07 |
| [NCT03446573](https://clinicaltrials.gov/study/NCT03446573) | Switch Study to Evaluate Dolutegravir Plus Lamivudine in Virologically Suppressed Human Immunodeficiency Virus Type 1 Positive Adults (TANGO) | Phase 3 | Completed | 743 | GSK Investigational Site | 2018-01-18 – 2022-05-03 |
| [NCT05979311](https://clinicaltrials.gov/study/NCT05979311) | A Study to Evaluate the Efficacy, Safety, and Tolerability of Using an Oral Once-daily 2 Drug Regimen Compared to an Oral Once-daily 3 Drug Regimen fo… | Phase 3 | Active Not Recruiting | 463 | GSK Investigational Site | 2024-02-21 – 2027-03-26 |
| [NCT07202546](https://clinicaltrials.gov/study/NCT07202546) | A Phase 2b Study Evaluating Oral VH4524184 Regimens in Treatment Naïve Persons With HIV-1 (INNOVATE Study) | Phase 2 | Recruiting | 186 | GSK Investigational Site | 2026-02-11 – 2032-07-09 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 5 件のうち 5 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-lamivudine-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622699101 | ラバミコム配合錠「アメル」 | 有効 |
| 671657001 | エプジコム配合錠（選） | 有効 |
| 621657001 | エプジコム配合錠 | 有効 |

<!-- licenses:end -->

上記はいずれも配合錠の承認です。ラミブジン単剤の承認状況を示すものではありません。

<!-- review:begin jp-lf-20261225-lamivudine-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Lamivudine のデータには医薬品コードが 3 件あり、うち有効が 3 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠「アメル」 | 1 |
| 規格・剤形 | 錠（選） | 1 |
| 規格・剤形 | 錠 | 1 |
| 単剤／配合剤 | 配合剤 | 3 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 3 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-lamivudine-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：DDI データベースで 100 件の相互作用が確認されています。主なものは、中等度のラクチトール、マンニトール、ナルトレキソン、オルリスタット、ソルビトールです。そのほか、メトホルミン、オメプラゾール、シメチジンなどが「重症度不明」として挙がっています。

それ以外の警告・禁忌については、添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
SIV は動物のウイルスであり、ヒトの疾患に対する再利用としては直接的な臨床試験がありません。予測疾患そのものを直接検討した臨床的な研究もなく、エビデンスはモデル予測と間接的な動物研究にとどまります。

**進める場合に必要なもの：**
- 日本の添付文書（警告・禁忌・適応症）の取得と確認
- 詳細な作用機序データ（DrugBank など）
- ヒトへの再利用としての意義の整理（SIV は動物モデルであり、ヒトでの対象疾患の再定義が必要）
- ラミブジン単剤の日本での承認・市販状況の確認

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Epivir (lamivudine) prescribing information, ViiV Healthcare Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=89226149-47fa-4f7d-bb1f-1aa7034486b8) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→HIV感染症における他の抗HIV薬との併用療法（エピビル）／B型肝炎ウイルスの増殖を伴い肝… | 訂正 | [添付文書（効能又は効果）：エピビル錠150 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00049786、2024年8月 改訂（第5版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00049786)；[添付文書（効能又は効果）：ゼフィックス錠100（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00046338、2026年2月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00046338)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 3 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 5 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**配合剤（この成分を含む）**：エプジコム配合錠、ラバミコム配合錠
<!-- brand-names:end -->

