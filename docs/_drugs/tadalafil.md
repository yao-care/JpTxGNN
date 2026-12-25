---
layout: default
title: Tadalafil
parent: モデル予測のみ
nav_order: 294
evidence_level: L5
indication_count: 8
monitor_inn: "Tadalafil"
predicted_indications: ["Ambras type hypertrichosis universalis congenita", "hypertrichosis (disease)", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "familial isolated trichomegaly", "kyphoscoliotic heart disease", "migraine with brainstem aura"]
last_modified_at: 2026-12-01
description: "Tadalafil：予測新適応症はAmbras 型汎発性先天性多毛症 (Ambras type hypertrichosis universalis congenita)（エビデンスレベル L5）。薬価基準の品目：20 件以上"
---

# Tadalafil
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **8** 件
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

## Tadalafil: Ambras 型汎発性先天性多毛症 (Ambras type hypertrichosis universalis congenita)
{: .text-alpha }

## 一言要約

タダラフィルは PDE5（ホスホジエステラーゼ5）阻害薬で、元々肺動脈性肺高血圧症などの治療に使用されてきました。
TxGNN モデルは **Ambras 型汎発性先天性多毛症 (Ambras type hypertrichosis universalis congenita)** に有効である可能性を予測していますが、関連する臨床試験・文献は **ありません**。現時点ではモデル予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 肺動脈性肺高血圧症（アドシルカ等）／前立腺肥大症に伴う排尿障害（ザルティア等） |
| 予測新規適応症 | Ambras 型汎発性先天性多毛症 (Ambras type hypertrichosis universalis congenita) |
| TxGNN 予測スコア | 0.9998 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 20 件以上） |
| 承認番号数 | 20 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-tadalafil-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（アドシルカ錠20mg、ザルティア錠2.5mg）の効能又は効果は「肺動脈性肺高血圧症（アドシルカ等）／前立腺肥大症に伴う排尿障害（ザルティア等）」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：アドシルカ錠20mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00058177、2026年10月 改訂（第7版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00058177)；[添付文書（効能又は効果）：ザルティア錠2.5mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00062691、2026年10月 改訂（第5版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00062691)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-tadalafil-1 -->

## この予測が妥当である理由

米国 FDA が承認した Tadalafil の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「性的刺激時の陰茎勃起は、陰茎動脈及び陰茎海綿体平滑筋の弛緩に起因する陰茎血流量の増加によって引き起こされる。この反応は、神経終末及び内皮細胞からの一酸化窒素(NO)の放出により媒介され、NOは平滑筋細胞内でのcGMPの合成を促進する。[…] タダラフィルはPDE5を阻害する。」英語原文："Penile erection during sexual stimulation is caused by increased penile blood flow resulting from the relaxation of penile arteries and corpus cavernosal smooth muscle. This response is mediated by the release of nitric oxide (NO) from nerve terminals and endothelial cells, which stimulates the synthesis of cGMP in smooth muscle cells. […] Tadalafil inhibits PDE5."（[DailyMed: Cialis (tadalafil) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bcd8f8ab-81a2-4891-83db-24a0b0e25895)、版 2026-06-03、参照日 2026-11-19）。既知の情報によると、タダラフィルは PDE5 阻害薬で、cGMP を上昇させて血管拡張を促します。この作用により肺動脈性肺高血圧症や勃起不全で有効性が確認されています。

一方、Ambras 症候群は 8 番染色体の調節領域の異常に起因する遺伝性疾患で、PDE5 阻害との機序的な関連は確立していません。したがって、この予測の妥当性は現時点では**支持されていません**。

ランク 2 の「多毛症 (hypertrichosis)」（スコア 0.9998）についても、cGMP を介した血管拡張がミノキシジル型の毛包血流改善に概念的に似ているという程度で、タダラフィルでの直接的な証拠はありません。上位 10 件の予測の多くは遺伝性の毛髪・発生異常で、機序的な裏付けは乏しい状況です。

なお、予測上位には偏頭痛関連（脳幹性前兆を伴う片頭痛、片頭痛）も含まれますが、これらは治療効果ではなく、タダラフィルが片頭痛の前兆を**誘発した**という症例報告（2006 年）です。

<!-- review:begin jp-lt-20261225-tadalafil-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Tadalafil を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT02891850](https://clinicaltrials.gov/study/NCT02891850) | Riociguat rEplacing PDE-5i Therapy evaLuated Against Continued PDE-5i thErapy | Phase 4 | Completed | 225 | Nagoya • Sendai • Bunkyo-ku | 2017-01-11 – 2020-03-03 |
| [NCT02431754](https://clinicaltrials.gov/study/NCT02431754) | A Study of Tadalafil (LY450190) in Participants With Lower Urinary Tract Symptoms (LUTS) Suggestive of Benign Prostatic Hyperplasia LUTS (BPH-LUTS). | Phase 4 | Completed | 171 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2015-04 – 2016-02 |
| [NCT00861757](https://clinicaltrials.gov/study/NCT00861757) | Multinational Study to Evaluate Tadalafil in Asian Men With Signs and Symptoms of Benign Prostatic Hyperplasia | Phase 3 | Completed | 612 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2009-03 – 2010-06 |
| [NCT01178073](https://clinicaltrials.gov/study/NCT01178073) | A Study of First-Line Ambrisentan and Tadalafil Combination Therapy in Subjects With Pulmonary Arterial Hypertension (PAH) | Phase 3 | Completed | 610 | GSK Investigational Site | 2010-10-01 – 2014-07-31 |
| [NCT01460342](https://clinicaltrials.gov/study/NCT01460342) | Phase 3 Study of Tadalafil Once-Daily in Asian Men With Benign Prostatic Hyperplasia (BPH) | Phase 3 | Completed | 610 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2011-12 – 2012-10 |
| [NCT00549302](https://clinicaltrials.gov/study/NCT00549302) | Study the Safety and Effectiveness of Tadalafil on High Blood Pressure in the Blood Vessel Going From the Heart to the Lungs | Phase 3 | Completed | 357 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon- Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2005-12 – 2012-02 |
| [NCT00547495](https://clinicaltrials.gov/study/NCT00547495) | Study the Safety and Effectiveness of Tadalafil in Men With Problems Getting or Maintaining an Erection When Taken Prior to Desiring an Erection | Phase 3 | Completed | 343 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon- Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2004-03 – 2004-11 |
| [NCT01865084](https://clinicaltrials.gov/study/NCT01865084) | A Study of Tadalafil for Duchenne Muscular Dystrophy | Phase 3 | Terminated | 331 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2013-09 – 2016-03 |
| [NCT03904693](https://clinicaltrials.gov/study/NCT03904693) | Clinical Study to Compare the Efficacy and Safety of Macitentan and Tadalafil Monotherapies With the Corresponding Fixed-dose Combination Therapy in S… | Phase 3 | Completed | 187 | The University of Tokyo Hospital • Chiba University Hospital • Kyushu University Hospital ほか 23 施設 | 2019-07-29 – 2024-09-27 |
| [NCT01824290](https://clinicaltrials.gov/study/NCT01824290) | A Study of Tadalafil in Pediatric Participants With Pulmonary Arterial Hypertension (PAH) | Phase 3 | Completed | 35 | Gunma Children's Medical Center • Asahikawa Medical College Hospital • Mie University Hospital ほか 5 施設 | 2014-02-05 – 2021-03-10 |
| [NCT00783094](https://clinicaltrials.gov/study/NCT00783094) | Study of Tadalafil Once-a-Day for 12 Weeks in Japanese Men With Benign Prostatic Hyperplasia Followed by an Open-Label Extension | Phase 2 | Completed | 422 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2008-11 – 2010-04 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 11 件のうち 11 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-tadalafil-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 621954301 | アドシルカ錠２０ｍｇ | 有効 |
| 671954301 | アドシルカ錠２０ｍｇ（選） | 有効 |
| 672306501 | ザルティア錠５ｍｇ（選） | 有効 |
| 628711002 | シアリス錠２０ｍｇ | 有効 |
| 628710902 | シアリス錠１０ｍｇ | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lic-20261201s-tadalafil-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「上記を含む 20 件の承認が有効な状態で、国内で販売されています。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-tadalafil-1 -->

<!-- review:begin jp-lf-20261225-tadalafil-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Tadalafil のデータには医薬品コードが 20 件あり、うち有効が 20 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠２０ｍｇ | 2 |
| 規格・剤形 | 錠２０ｍｇＡＤ「杏林」 | 1 |
| 規格・剤形 | 錠２０ｍｇ（選） | 1 |
| 規格・剤形 | 錠２．５ｍｇＺＡ「トーワ」 | 1 |
| 規格・剤形 | 錠５ｍｇＺＡ「フソー」 | 1 |
| 規格・剤形 | 錠５ｍｇＺＡ「ＪＧ」 | 1 |
| 規格・剤形 | 錠５ｍｇＺＡ「杏林」 | 1 |
| 規格・剤形 | 錠２．５ｍｇＺＡ「あすか」 | 1 |
| 規格・剤形 | ほか 11 種類 | 11 |
| 単剤／配合剤 | 単剤 | 20 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 20 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-tadalafil-1 -->

## 安全性に関する考慮事項

- **禁忌（関連疾患）**：以下はラベル本文に基づく情報ではなく、薬物と疾患の禁忌関係として整理された情報です。
  - 心血管系：大動脈弁狭窄症、低血圧、急性冠症候群、心筋梗塞、肥大型心筋症、脳梗塞などの脳血管障害
  - 血液系：血液凝固異常、鎌状赤血球症、ヘモグロビン異常症、多発性骨髄腫、白血病
  - 泌尿生殖器：持続勃起症、ペロニー病
  - その他：肝不全、てんかん、難聴
- **薬物相互作用**（DDInter、計 100 件、うち主なもの）：
  - 中等度：アプレピタント、デキサメタゾン、クラリスロマイシン、シメチジン、ミコナゾール、クロトリマゾール、ロルカセリン、サプロプテリン、トログリタゾン、SGLT2 阻害薬（カナグリフロジン、ダパグリフロジン、エンパグリフロジン、エルツグリフロジン）
  - 軽度：パパベリン

## 結論と次のステップ

**決定：Hold**

**理由：**
- 予測された適応症に対する臨床試験・文献がなく、エビデンスはモデル予測のみ（L5）です。機序的にも PDE5 阻害との関連が乏しく、遺伝性疾患のため治療的根拠が見当たりません。

<!-- review:begin jp-lic-20261106-tadalafil-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「機序的にも PDE5 阻害との関連が乏しく、遺伝性疾患のため治療的根拠が見当たりません。／日本ではすべての承認が整理済みで、市販中の製品がありません。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-tadalafil-1 -->

**進める場合に必要なもの：**
- 添付文書の警告・禁忌情報の取得（PMDA 添付文書の確認）
- 詳細な作用機序（MOA）データの補充
- 多毛症など毛髪関連疾患に対する前臨床・機序研究
- 予測疾患の機序的妥当性の再評価（候補の優先順位の見直しを含む）
- 現在の日本での供給・承認状況の確認

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本ではすべての承認が整理済みで、市販中の製品がありません」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Cialis (tadalafil) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bcd8f8ab-81a2-4891-83db-24a0b0e25895) |
| 2026-12-01 | 「上記を含む 20 件の承認が有効な状態で、国内で販売されています。」→（削除） | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→肺動脈性肺高血圧症（アドシルカ等）／前立腺肥大症に伴う排尿障害（ザルティア等）… | 訂正 | [添付文書（効能又は効果）：アドシルカ錠20mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00058177、2026年10月 改訂（第7版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00058177)；[添付文書（効能又は効果）：ザルティア錠2.5mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00062691、2026年10月 改訂（第5版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00062691)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 20 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 11 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：アドシルカ、ザルティア、シアリス

**販売名（規格別）**：アドシルカ錠20mg、ザルティア錠2.5mg、ザルティア錠5mg、シアリス錠10mg、シアリス錠20mg、シアリス錠5mg、タダラフィルOD錠2.5mgZA、タダラフィルOD錠5mgZA、タダラフィル錠2.5mgZA、タダラフィル錠20mgAD、タダラフィル錠5mgZA
<!-- brand-names:end -->

