---
layout: default
title: Tamsulosin
parent: モデル予測のみ
nav_order: 296
evidence_level: L5
indication_count: 10
monitor_inn: "Tamsulosin"
predicted_indications: ["Ambras type hypertrichosis universalis congenita", "hypertrichosis (disease)", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "diffuse alopecia areata", "alopecia", "migraine with brainstem aura"]
last_modified_at: 2026-12-01
description: "Tamsulosin：予測新適応症はAmbras 型汎発性先天性多毛症 (Ambras type hypertrichosis universalis congenita)（エビデンスレベル L5）。既存適応症：前立腺肥大症に伴う排尿障害"
---

# Tamsulosin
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

## タムスロシン：排尿障害から Ambras 型汎発性先天性多毛症へ
{: .text-alpha }

## 一言要約

タムスロシンは α1 アドレナリン受容体拮抗薬で、元々排尿障害の改善に使用されていました。
TxGNN モデルは **Ambras 型汎発性先天性多毛症 (Ambras type hypertrichosis universalis congenita)** に有効である可能性を予測していますが、この疾患に対する臨床試験も文献も見つかっておらず、**モデル予測のみ**の段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 前立腺肥大症に伴う排尿障害 |
| 予測新規適応症 | Ambras 型汎発性先天性多毛症 (Ambras type hypertrichosis universalis congenita) |
| TxGNN 予測スコア | 1.0000 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 18 件以上） |
| 承認番号数 | 20 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201o-tamsulosin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／排尿障害改善薬、α1 アドレナリン受容体拮抗薬」でした。訂正：添付文書（ハルナールD錠0.1mg）の効能・効果は「前立腺肥大症に伴う排尿障害」です。「排尿障害改善薬、α1 アドレナリン受容体拮抗薬」は効能・効果ではなく薬効分類の名称（KEGG の薬効分類）です（2026-12-01 確認）。出典：[添付文書（効能または効果）：ハルナールD錠0.1mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00050601）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00050601)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-tamsulosin-1 -->

## この予測が妥当である理由

米国 FDA が承認した Tamsulosin の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「前立腺肥大症（BPH）に伴う症状は膀胱出口部閉塞に関連しており、膀胱出口部閉塞は静的要素と動的要素の2つの基礎的要素から構成される。静的要素は、一部は前立腺間質における平滑筋細胞の増殖により引き起こされる前立腺の腫大に関連している。[…] α1アドレナリン受容体遮断薬であるタムスロシンは、ヒト前立腺のα1受容体に対して選択性を示す。」英語原文："The symptoms associated with benign prostatic hyperplasia (BPH) are related to bladder outlet obstruction, which is comprised of two underlying components: static and dynamic. The static component is related to an increase in prostate size caused, in part, by a proliferation of smooth muscle cells in the prostatic stroma. […] Tamsulosin, an alpha 1 adrenoceptor blocking agent, exhibits selectivity for alpha 1 receptors in the human prostate."（[DailyMed: tamsulosin hydrochloride prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f6b6aeab-bedd-4254-8811-4f65cf8a351f)、版 2026-11-12、参照日 2026-11-19）。既知の情報によると、タムスロシンは α1 アドレナリン受容体拮抗薬で、排尿障害の改善に使われる薬です。

Ambras 型多毛症は、TRPS1 遺伝子の制御に影響する染色体再配列に由来する遺伝性疾患です。α1 アドレナリン遮断がこの遺伝的な原因に作用する経路は知られていません。**この予測はモデル由来であり、機序面での裏付けは現時点でありません。**

なお、上位 10 件の予測は多毛症、毛幹異常、脱毛症、先天性奇形症候群などに偏っています。いずれも機序的な根拠は確認できず、同様にモデル予測にとどまります。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

Ambras 型多毛症に関する文献はありません。参考として、予測順位 9 位の「脱毛症」で検索された文献は以下の 2 編です。いずれもタムスロシンの有効性を示すものではありません。

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [33175100](https://pubmed.ncbi.nlm.nih.gov/33175100/) | 2021 | コホート研究 | JAMA Dermatology | フィナステリド使用者における自殺念慮・精神面の有害事象の調査。タムスロシンの効果とは無関係 |
| [32826647](https://pubmed.ncbi.nlm.nih.gov/32826647/) | 2021 | 症例対照研究 | Cornea | 前立腺肥大症の男性におけるマイボーム腺の形態変化。タムスロシンの脱毛症への効果とは無関係 |

<!-- review:begin jp-lt-20261225-tamsulosin-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Tamsulosin を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT00771394](https://clinicaltrials.gov/study/NCT00771394) | Solifenacin as Add-on Therapy for Overactive Bladder Symptoms in Men Treated for Benign Prostatic Hyperplasia | Phase 4 | Completed | 638 | Chugoku • Chūbu • Hokkaido ほか 5 施設 | 2008-10 – 2010-01 |
| [NCT02656173](https://clinicaltrials.gov/study/NCT02656173) | A Phase 4 Study to Evaluate the Efficacy, Safety, and Tolerability of Mirabegron in Male Subjects With Overactive Bladder (OAB) Symptoms, While Taking… | Phase 4 | Completed | 568 | Site JP81046 • Site JP81009 • Site JP81045 ほか 50 施設 | 2016-01-25 – 2017-07-21 |
| [NCT00861757](https://clinicaltrials.gov/study/NCT00861757) | Multinational Study to Evaluate Tadalafil in Asian Men With Signs and Symptoms of Benign Prostatic Hyperplasia | Phase 3 | Completed | 612 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2009-03 – 2010-06 |
| [NCT02058368](https://clinicaltrials.gov/study/NCT02058368) | Study to Compare the Efficacy and Safety of Combination Treatment With Dutasteride and Tamsulosin With Tamsulosin Monotherapy, in Men With Moderate to… | Phase 3 | Completed | 607 | GSK Investigational Site | 2014-02-10 – 2017-03-03 |
| [NCT02038868](https://clinicaltrials.gov/study/NCT02038868) | A Study to Evaluate the Efficacy and Safety of ASP4901 in Patients With Benign Prostate Hyperplasia | Phase 2 | Completed | 320 | Kansai • Kanto | 2013-07-22 – 2014-04-04 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 5 件のうち 5 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-tamsulosin-1 -->

## 日本市販情報

件数と状態はクイック概要と下表のとおりです。主な承認は以下のとおりです。

<!-- review:begin jp-lic-20261201s-tamsulosin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本の承認 20 件は有効で、現在販売されています。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-tamsulosin-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 621668104 | タムスロシン塩酸塩カプセル０．２ｍｇ「ＮＩＧ」 | 有効 |
| 621668004 | タムスロシン塩酸塩カプセル０．１ｍｇ「ＮＩＧ」 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 2 件です。

<!-- licenses:end -->

他の主な承認には、ハルナールD錠（0.1mg、0.2mg）や各社の OD 錠（日医工、サワイ、トーワ、ケミファ、明治、日新、あすか など）があります。

<!-- review:begin jp-lic-20261106-tamsulosin-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「他の主な取消済み承認には、ハルナールD錠（0.1mg、0.2mg）や各社の OD 錠（日医工、サワイ、トーワ、ケミファ、明治、日新、あすか など）があります。」でした。削除：医薬品マスター（薬価基準収載品目）の収載情報と一致しない記載でした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-tamsulosin-1 -->

<!-- review:begin jp-lf-20261225-tamsulosin-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Tamsulosin のデータには医薬品コードが 20 件あり、うち有効が 18 件、薬価基準から削除済みが 2 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠０．１ｍｇ「ＶＴＲＳ」 | 1 |
| 規格・剤形 | 錠０．１ｍｇ「日医工」 | 1 |
| 規格・剤形 | 錠０．１ｍｇ「サワイ」 | 1 |
| 規格・剤形 | 錠０．２ｍｇ | 1 |
| 規格・剤形 | 錠０．１ｍｇ「ケミファ」 | 1 |
| 規格・剤形 | 錠０．２ｍｇ「トーワ」 | 1 |
| 規格・剤形 | 錠０．２ｍｇ「日医工」 | 1 |
| 規格・剤形 | 錠 | 1 |
| 規格・剤形 | ほか 10 種類 | 10 |
| 単剤／配合剤 | 単剤 | 18 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 18 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-tamsulosin-1 -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連疾患**（添付文書の記載ではなく、TxGNN の知識グラフに基づく情報）：多系統萎縮症、体位性頻脈症候群、起立性低血圧、肝疾患、胆嚢疾患、持続勃起症、術中虹彩緊張低下症候群（IFIS）
- **薬物相互作用**（合計 100 件を検出）：
  - 重大 (Major)：クラリスロマイシン
  - 中等度 (Moderate)：ブプロピオン、アプレピタント、モルヒネ、ロルカセリン、シメチジン、ミコナゾール、クロトリマゾール、SGLT2 阻害薬（カナグリフロジン、ダパグリフロジン、エンパグリフロジン、エルツグリフロジン）など

添付文書上の警告・禁忌は今回のデータでは確認できていないため、添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 予測スコアは高いものの、臨床試験も関連文献もなく、機序的な裏付けもないため、エビデンスレベルは L5 です。
- 安全性の基本情報（添付文書の警告・禁忌）は確認できていません。

<!-- review:begin jp-lic-20261201s-tamsulosin-2 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では販売されており、有効な承認は 20 件ですが、安全性の基本情報（添付文書の警告・禁忌）は確認できていません。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-tamsulosin-2 -->

**進める場合に必要なもの：**
- 添付文書（PMDA）の警告・禁忌情報の取得と解析
- 詳細な薬物作用機序データ（MOA）の補完
- α1 アドレナリン遮断と毛髪・毛包の制御との関連を示す前臨床または機序研究
- 剤形・投与経路の適合性評価（現時点では未評価）
- 予測上位の他の適応症（多毛症、脱毛症など）を含めた再評価

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「取消済み」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: tamsulosin hydrochloride prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f6b6aeab-bedd-4254-8811-4f65cf8a351f) |
| 2026-12-01 | 「日本の承認 20 件は有効で、現在販売されています。」→件数と状態はクイック概要と下表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 「- 日本では販売されており、有効な承認は 20 件ですが、安全性の基本情報（…」→- 安全性の基本情報（添付文書の警告・禁忌）は確認できていません。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：排尿障害改善薬、α1 アドレナリン受容体拮抗薬→前立腺肥大症に伴う排尿障害 | 訂正 | [添付文書（効能または効果）：ハルナールD錠0.1mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00050601）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00050601)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：排尿障害改善薬、α1 アドレナリン受容体拮抗薬→前立腺肥大症に伴う排尿障害 | 訂正 | [添付文書（効能または効果）：ハルナールD錠0.1mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00050601）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00050601)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 18 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 5 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ハルナール、ハルナールD

**販売名（規格別）**：タムスロシン塩酸塩0.1mg口腔内崩壊錠、タムスロシン塩酸塩0.2mg口腔内崩壊錠、タムスロシン塩酸塩OD錠0.1mg、タムスロシン塩酸塩OD錠0.2mg、タムスロシン塩酸塩カプセル0.1mg、タムスロシン塩酸塩カプセル0.2mg、ハルナールD錠0.1mg、ハルナールD錠0.2mg
<!-- brand-names:end -->

