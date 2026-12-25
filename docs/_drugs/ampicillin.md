---
layout: default
title: Ampicillin
parent: 中エビデンスレベル
nav_order: 26
evidence_level: L4
indication_count: 9
last_modified_at: 2026-12-01
description: "Ampicillin：予測新適応症は喉頭炎 (Laryngitis)（エビデンスレベル L4）。既存適応症：本剤感性菌による敗血症、皮膚感染症、肺炎、尿路感染症、化膿性髄膜炎、中耳炎など"
monitor_inn: "Ampicillin"
predicted_indications: ["laryngitis", "Ureaplasma urethritis", "chronic rhinosinusitis", "chronic ethmoidal sinusitis", "gingivitis", "paranasal sinus neoplasm (disease)", "bacterial arthritis", "conjunctivitis", "pericoronitis"]
---

# Ampicillin
{: .fs-9 }

エビデンスレベル: **L4** | 予測適応症: **9** 件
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

## アンピシリン：抗生物質から喉頭炎へ
{: .text-alpha }

## 一言要約

アンピシリンは広域スペクトルのペニシリン系抗生物質で、日本では抗生物質として承認されています。
TxGNN モデルは**喉頭炎 (Laryngitis)** に有効である可能性を予測していますが、登録された臨床試験はなく、**20 編の文献**も多くは間接的な裏付けにとどまります。
なお、予測上位 10 件のうち、エビデンスが最も厚いのは**淋菌性尿道炎**（RCT を含む文献 20 編）です。

<!-- review:begin jp-lic-20261201j-ampicillin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「承認されていました。」でした。訂正：医薬品マスター（薬価基準収載品目）の 2026-11-12 全件ファイルでは現在も有効な収載品目があるため、過去形を現在形に改めました（2026-12-01 確認）。件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201j-ampicillin-1 -->

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 本剤感性菌による敗血症、感染性心内膜炎、表在性・深在性皮膚感染症、咽頭・喉頭炎、扁桃炎、急性気管支炎、肺炎、膀胱炎、腎盂腎炎、淋菌感染症、腹膜炎、化膿性髄膜炎、中耳炎、副鼻腔炎など |
| 予測新規適応症 | 喉頭炎 (Laryngitis) |
| TxGNN 予測スコア | 0.9997 |
| エビデンスレベル | L4（機序・間接的な研究のみ） |
| 日本市販状況 | 販売中（有効な承認 21 件／全 21 件） |
| 承認番号数 | 21 件（有効 21 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201o-ampicillin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／抗生物質」でした。訂正：添付文書（ビクシリン注射用0.25g、ビクシリンドライシロップ10％）の効能・効果は「本剤感性菌による敗血症、感染性心内膜炎、表在性・深在性皮膚感染症、咽頭・喉頭炎、扁桃炎、急性気管支炎、肺炎、膀胱炎、腎盂腎炎、淋菌感染症、腹膜炎、化膿性髄膜炎、中耳炎、副鼻腔炎など」です。「抗生物質」は効能・効果ではなく薬効分類の名称（KEGG の薬効分類）です（2026-12-01 確認）。出典：[添付文書（効能または効果）：ビクシリン注射用0.25g（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00057343）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00057343)；[添付文書（効能または効果）：ビクシリンドライシロップ10％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00057341）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00057341)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-ampicillin-1 -->

## この予測が妥当である理由

米国 FDA が承認した Ampicillin の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「アンピシリンは、活発な増殖期にある感受性菌に対してペニシリンと同様の殺菌作用を示す。細胞壁生合成を阻害することにより作用し、細菌を死滅させる。」英語原文："Ampicillin is similar to penicillin in its bactericidal action against susceptible bacteria during the stage of active multiplication. It acts through the inhibition of cell wall biosynthesis that leads to the death of the bacteria."（[DailyMed: ampicillin prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4134cd79-c895-4e6e-b1d5-8e01c38bf2d1)、版 2026-07-27、参照日 2026-11-19）。一般的には、アンピシリンはペニシリン結合タンパク質に結合して細菌の細胞壁（ペプチドグリカン）合成を阻害します。この点は、今回の評価で参照した機序の整理とも一致します。

喉頭炎の大半はウイルス性で、抗菌薬の適応にはなりません。一方、急性喉頭蓋炎や喉頭膿瘍など、細菌が原因となる喉頭・声門上部の感染症では、アンピシリンが使われてきた経緯があります。そのため、機序的には細菌性の病態に限って適用できる可能性があります。ただし、支持する文献は間接的です。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

喉頭炎に関する主な文献は以下のとおりです（該当分野の文献 20 編のうち代表的なもの）。

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [1263338](https://pubmed.ncbi.nlm.nih.gov/1263338/) | 1976 | 症例集積 | Jpn J Antibiot | 耳鼻咽喉科領域の急性感染症 20 例にアモキシシリンを投与。急性喉頭炎 1 例を含み、多くで有効 |
| [3026014](https://pubmed.ncbi.nlm.nih.gov/3026014/) | 1986 | 報告 | Rev Infect Dis | 小児の急性喉頭蓋炎に対するスルバクタム/アンピシリンの治療 |
| [3322611](https://pubmed.ncbi.nlm.nih.gov/3322611/) | 1987 | 後ろ向き解析 | Clin Otolaryngol | 成人急性喉頭蓋炎 19 例の細菌学と治療原則 |
| [3290661](https://pubmed.ncbi.nlm.nih.gov/3290661/) | 1988 | 症例集積 | Monatsschr Kinderheilkd | 急性喉頭蓋炎で、アンピシリン耐性 Hib の出現により治療方針が変化 |
| [6881564](https://pubmed.ncbi.nlm.nih.gov/6881564/) | 1983 | 症例集積 | Anesth Analg | 喉頭蓋炎の小児 23 例（アンピシリンまたはクロラムフェニコール）の挿管期間と発熱 |
| [35923122](https://pubmed.ncbi.nlm.nih.gov/35923122/) | 2023 | レビュー | Ann Otol Rhinol Laryngol | 自然発症の喉頭膿瘍の症例報告と文献レビュー |
| [39879424](https://pubmed.ncbi.nlm.nih.gov/39879424/) | 2025 | ガイドライン評価 | CoDAS | 喉頭炎・咽頭炎の臨床ガイドラインの質を AGREE II で評価 |

<!-- review:begin jp-lt-20261225-ampicillin-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Ampicillin を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT06368102](https://clinicaltrials.gov/study/NCT06368102) | Prophylactic Effects for Preventing Surgical Site Infection in Third Molar Surgery | Phase 4 | Completed | 70 | Uji Takeda Hospital | 2024-05-02 – 2025-09-01 |
| [NCT01189487](https://clinicaltrials.gov/study/NCT01189487) | The Study of Unasyn-S 12g/Day for Community Acquired Pneumonia (CAP) | Phase 3 | Completed | 47 | Tosei General Hospital • Fukuoka Sanno Hospital • National Hospital Organization Kokura Medical Center ほか 19 施設 | 2010-10 – 2011-04 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 2 件のうち 2 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-ampicillin-1 -->

## 日本市販情報

<!-- review:begin jp-lic-20261201s-ampicillin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「## 日本市販情報／日本では21件の承認のうち21件が有効で、販売されています。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-ampicillin-1 -->

件数と状態はクイック概要と下表のとおりです。

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 621077501 | ビクシリン注射用２ｇ | 有効 |
| 621076801 | ビクシリン注射用０．５ｇ ５００ｍｇ | 有効 |
| 622764800 | アンピシリンナトリウム・スルバクタムナトリウム３ｇ静注用 | 有効 |
| 621130301 | ビクシリンＳ配合錠 （２５０ｍｇ） | 有効 |
| 622764700 | アンピシリンナトリウム・スルバクタムナトリウム１．５ｇ静注用 | 有効 |

上表はデータ上の 21 件のうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-ampicillin-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Ampicillin のデータには医薬品コードが 21 件あり、うち有効が 21 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 注用 | 3 |
| 規格・剤形 | 注用１．５ｇ | 3 |
| 規格・剤形 | 注用０．７５ｇ | 3 |
| 規格・剤形 | 注用３ｇ | 3 |
| 規格・剤形 | 注射用２ｇ | 1 |
| 規格・剤形 | 注射用０．５ｇ ５００ｍｇ | 1 |
| 規格・剤形 | 錠 （２５０ｍｇ） | 1 |
| 規格・剤形 | 注射用１ｇ | 1 |
| 規格・剤形 | ほか 5 種類 | 5 |
| 単剤／配合剤 | 単剤 | 20 |
| 単剤／配合剤 | 配合剤 | 1 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 21 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-ampicillin-1 -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連疾患**（ラベルの記載ではなく、TxGNN の知識グラフに基づく）：腎疾患、腎機能障害、血液疾患、消化性潰瘍、Clostridium difficile 腸炎、新生児壊死性腸炎、伝染性単核球症、慢性 EB ウイルス感染症、急性尿酸腎症、膿尿管症
- **薬物相互作用**：計 61 件が報告されています。主なものは以下のとおりです。
  - 中等度：ドキシサイクリン、ミノサイクリン、テトラサイクリン、バルサラジド、カナマイシン、ランソプラゾール、デクスランソプラゾール、ピコスルファート
  - 軽度：クラリスロマイシン

添付文書の警告・禁忌は今回のデータに含まれていないため、安全性の詳細は添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
喉頭炎に関する臨床試験はなく、文献も喉頭蓋炎などの細菌性病態に関する間接的なものが中心です。喉頭炎の多くはウイルス性です。

<!-- review:begin jp-lic-20261201s-ampicillin-2 -->

> **確認による訂正（2026-12-01）**：元の記載は「喉頭炎の多くはウイルス性であり、日本では21件の承認のうち21件が有効で、販売されています。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-ampicillin-2 -->

**進める場合に必要なもの：**
- PMDA の添付文書（警告・禁忌）の入手と確認
- 作用機序データの補充（DrugBank など）
- 細菌性喉頭炎・喉頭蓋炎に限定した対象集団の定義と、前向き試験の設計
- 耐性（ベータラクタマーゼ産生株など）を考慮した評価

### 参考：他の予測適応症の概況

| 予測適応症 | スコア | エビデンスレベル | 推奨 | 備考 |
|-----------|--------|----------------|------|------|
| 淋菌性尿道炎 | 0.9936 | L5 | Proceed with Guardrails | 歴史的な比較 RCT で有効性が示されていますが、現在は耐性が問題です |
| ウレアプラズマ尿道炎 | 0.9936 | L5 | Hold | 細胞壁を持たないため機序的に不適合で、予測は支持されません |
| 慢性副鼻腔炎 | 0.9934 | L4 | Hold | 急性増悪時の細菌学的データが中心です |
| 慢性篩骨洞炎 | 0.9933 | L5 | Research Question | 観察研究が中心です |
| 歯肉炎 | 0.9928 | L4 | Hold | 耐性や菌血症の報告が中心です |
| 副鼻腔腫瘍 | 0.9920 | L5 | Hold | 抗腫瘍の機序は考えにくく、文献もありません |
| 細菌性関節炎 | 0.9911 | L5 | Research Question | 症例報告、動物、in vitro が中心です |
| 結膜炎 | 0.9904 | L4 | Hold | 病原体・感受性の調査が中心です |
| 歯冠周囲炎 | 0.9904 | L4 | Research Question | 小規模な臨床評価による間接的な裏付けです |

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: ampicillin prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4134cd79-c895-4e6e-b1d5-8e01c38bf2d1) |
| 2026-12-01 | 「## 日本市販情報  日本では21件の承認のうち21件が有効で、販売されてい…」→## 日本市販情報  件数と状態はクイック概要と下表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 「喉頭炎の多くはウイルス性であり、日本では21件の承認のうち21件が有効で、販…」→喉頭炎の多くはウイルス性です。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 「承認されていました。」→承認されています。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：抗生物質→本剤感性菌による敗血症、感染性心内膜炎、表在性・深在性皮膚感染症、咽頭・喉頭炎、… | 訂正 | [添付文書（効能または効果）：ビクシリン注射用0.25g（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00057343）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00057343)；[添付文書（効能または効果）：ビクシリンドライシロップ10％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00057341）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00057341)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：抗生物質→本剤感性菌による敗血症、皮膚感染症、肺炎、尿路感染症、化膿性髄膜炎、中耳炎など | 訂正 | [添付文書（効能または効果）：ビクシリン注射用0.25g（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00057343）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00057343)；[添付文書（効能または効果）：ビクシリンドライシロップ10％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00057341）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00057341)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 21 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 2 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ビクシリン

**販売名（規格別）**：ビクシリンカプセル250mg、ビクシリンドライシロップ10% 100mg、ビクシリン注射用0.25g 250mg、ビクシリン注射用0.5g 500mg、ビクシリン注射用1g、ビクシリン注射用2g

**配合剤（この成分を含む）**：アンピシリンナトリウム・スルバクタムナトリウム0.75g静注用、アンピシリンナトリウム・スルバクタムナトリウム1.5g静注用、アンピシリンナトリウム・スルバクタムナトリウム3g静注用、スルバシリン静注用0.75g、スルバシリン静注用1.5g、スルバシリン静注用3g、ビクシリンS配合錠 (250mg)、ユナシン−Sキット、ユナシン−Sキット静注用1.5g (生理食塩液100mL付)、ユナシン−Sキット静注用3g (生理食塩液100mL付)
<!-- brand-names:end -->

