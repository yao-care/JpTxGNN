---
layout: default
title: Haloperidol
parent: モデル予測のみ
nav_order: 154
evidence_level: L5
indication_count: 9
monitor_inn: "Haloperidol"
predicted_indications: ["congenital disorder of glycosylation with defective fucosylation", "retinal dystrophy with or without extraocular anomalies", "hydranencephaly (disease)", "myopia X-linked", "Charcot-Marie-Tooth disease, demyelinating, type 1G", "myopia 26, X-linked, female-limited", "syndromic myopia", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "atypical glycine encephalopathy"]
last_modified_at: 2026-12-01
description: "Haloperidol：予測新適応症はフコシル化欠損を伴う先天性グリコシル化異常症 (congenital disorder of glycosylation with defective fucosylation)（エビデンスレベル L5）。薬価基準の品目：20 件以上"
---

# Haloperidol
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **9** 件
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

## Haloperidol: フコシル化欠損を伴う先天性グリコシル化異常症 (congenital disorder of glycosylation with defective fucosylation)
{: .text-alpha }

## 一言要約

ハロペリドールはドパミン D2 受容体拮抗薬で、元々統合失調症と躁病の治療に使用されてきました。
TxGNN モデルは**フコシル化欠損を伴う先天性グリコシル化異常症 (congenital disorder of glycosylation with defective fucosylation)** に有効である可能性を予測していますが、この予測を支持する臨床試験や文献は **0 件**で、モデル予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 統合失調症、躁病 |
| 予測新規適応症 | フコシル化欠損を伴う先天性グリコシル化異常症 (congenital disorder of glycosylation with defective fucosylation) |
| TxGNN 予測スコア | 0.9991 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 18 件以上） |
| 承認番号数 | 20 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-haloperidol-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（セレネース錠0.75mg）の効能又は効果は「統合失調症、躁病」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：セレネース錠0.75mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00049483、2026年7月 改訂（第5版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00049483)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-haloperidol-1 -->

## この予測が妥当である理由

米国 FDA が承認した Haloperidol の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「成人の統合失調症の治療におけるハロペリドールデカン酸エステルの作用機序は明らかではない。しかし、統合失調症におけるその効果は、中枢のドパミン2型受容体に対する拮抗薬としての作用を介している可能性がある。」英語原文："The mechanism of action of haloperidol decanoate for the treatment of schizophrenia in adults is unclear. However, its effect in schizophrenia could be mediated through its activity as an antagonist at central dopamine type 2 receptors."（[DailyMed: haloperidol decanoate prescribing information, BluePoint Laboratories](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3d011250-a517-4c27-8ce3-d59d441ea61c)、版 2026-11-03、参照日 2026-11-19）。既知の情報によると、ハロペリドールはブチロフェノン系の神経遮断薬で、ドパミン D2 受容体を拮抗します。統合失調症や躁病など、ドパミン系の過活動が関わる精神疾患で有効性が確認されています。

一方、糖鎖修飾（フコシル化）の異常を本態とする先天性グリコシル化異常症は、ドパミン D2 遮断との間に妥当な機序的関連が見当たりません。今回のデータでは、この予測を裏付ける試験や文献もありません。TxGNN のスコアは非常に高いものの、現時点ではモデル出力にとどまり、機序的な妥当性は確認できていません。

### 参考：他の予測候補

上位 10 件の予測のうち、エビデンスがあるのは次の 2 件だけです。

- **網膜ジストロフィー（順位 2）**：ラットモデルでの網膜神経節細胞の視覚応答に関する動物研究が 2 件（2016 年、2019 年）あります。これは生理学的な反応を示したもので、治療効果を示したものではありません。
- ただし躁病はすでに既存適応症に含まれており、新たな再利用シグナルではありません。

近視関連の候補（順位 4、6、7）は、網膜ドパミンが近視進行を抑える方向に働くと考えられているため、D2 拮抗は逆効果になる可能性があります。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

<!-- review:begin jp-lt-20261225-haloperidol-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Haloperidol を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT00129220](https://clinicaltrials.gov/study/NCT00129220) | Trial of Olanzapine in Patients With Manic or Mixed Episode of Bipolar I Disorder | Phase 3 | Completed | 224 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2005-07 – 2009-01 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 1 件のうち 1 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-haloperidol-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 611170192 | セレネース錠１ｍｇ | 有効 |
| 610453064 | セレネース錠１．５ｍｇ | 有効 |
| 621508801 | ハロペリドール錠１．５ｍｇ「アメル」 | 有効 |
| 622888700 | ハロペリドール０．７５ｍｇ錠 | 有効 |
| 610461209 | ハロペリドール１％細粒 | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

件数と状態はクイック概要と上表のとおりです。

<!-- review:begin jp-lic-20261201s-haloperidol-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「上記を含む 20 件の承認が有効です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-haloperidol-1 -->

<!-- review:begin jp-lf-20261225-haloperidol-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Haloperidol のデータには医薬品コードが 20 件あり、うち有効が 18 件、薬価基準から削除済みが 2 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠 | 3 |
| 規格・剤形 | 錠１ｍｇ | 1 |
| 規格・剤形 | 錠１．５ｍｇ | 1 |
| 規格・剤形 | 錠１．５ｍｇ「アメル」 | 1 |
| 規格・剤形 | 錠１ｍｇ「アメル」 | 1 |
| 規格・剤形 | 錠１ｍｇ「タカタ」 | 1 |
| 規格・剤形 | 錠１．５ｍｇ「ヨシトミ」 | 1 |
| 規格・剤形 | 錠１．５ｍｇ「ツルハラ」 | 1 |
| 規格・剤形 | ほか 8 種類 | 8 |
| 単剤／配合剤 | 単剤 | 18 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 18 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-haloperidol-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：100 件の相互作用情報があり、重大（Major）なものには次の薬剤が含まれます。
  - ブプロピオン
  - モルヒネ
  - クラリスロマイシン
  - ドラセトロン

  中等度（Moderate）のものとしては、ファモチジン、エピネフリン、ヒドロコルチゾン、アムホテリシン B、アトロピンなどがあります。
- **ナレッジグラフ上の禁忌関連疾患**（添付文書の記載ではなく、TxGNN の知識グラフに基づく情報）：
  - QT 延長症候群、トルサード・ド・ポワント
  - てんかん
  - 好中球減少症、無顆粒球症、白血球減少症
  - 神経遮断薬悪性症候群
  - 肝疾患
  - 低血圧
  - 甲状腺機能低下症
  - 大脳基底核疾患

警告・禁忌の正式な記載は未取得のため、添付文書で確認してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
最上位の予測（フコシル化欠損を伴う先天性グリコシル化異常症）には、臨床試験も文献もなく、機序的な関連も見当たりません。エビデンスレベルは L5 です。

<!-- review:begin jp-lic-20261201s-haloperidol-2 -->

> **確認による訂正（2026-12-01）**：元の記載は「エビデンスレベルは L5 です。また、日本では有効な承認がすべて失われています。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-haloperidol-2 -->

**進める場合に必要なもの：**
- 添付文書の警告・禁忌情報の取得（現状では安全性評価に進めない）
- 詳細な作用機序データ（MOA）の取得と、予測疾患との機序的関連の検討
- 予測疾患に関する前臨床研究（糖鎖修飾やフコシル化への影響を調べる機序研究など）
- 他の候補（網膜ジストロフィーなど）を優先するかどうかの再評価
- 日本での供給状況の確認

<!-- review:begin jp-lic-20261106-haloperidol-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「日本での供給状況（承認整理済み）の確認」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-haloperidol-1 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「承認整理済み」 | 訂正 | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: haloperidol decanoate prescribing information, BluePoint Laboratories](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3d011250-a517-4c27-8ce3-d59d441ea61c) |
| 2026-12-01 | 「上記を含む 20 件の承認が有効です。」→件数と状態はクイック概要と上表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 「エビデンスレベルは L5 です。また、日本では有効な承認がすべて失われていま…」→エビデンスレベルは L5 です。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→統合失調症、躁病… | 訂正 | [添付文書（効能又は効果）：セレネース錠0.75mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00049483、2026年7月 改訂（第5版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00049483)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 18 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 1 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：セレネース、セレネース内服

**販売名（規格別）**：セレネース内服液0.2%、セレネース注5mg 0.5%1mL、セレネース細粒1%、セレネース錠0.75mg、セレネース錠1.5mg、セレネース錠1mg、セレネース錠3mg、ハロペリドール0.75mg錠、ハロペリドール1%細粒、ハロペリドール1.5mg錠、ハロペリドール1mg錠、ハロペリドール2mg錠、ハロペリドール3mg錠、ハロペリドール注5mg 0.5%1mL、ハロペリドール細粒1%、ハロペリドール錠0.75mg、ハロペリドール錠1.5mg、ハロペリドール錠1mg、ハロペリドール錠2mg、ハロペリドール錠3mg
<!-- brand-names:end -->

