---
layout: default
title: Bimatoprost
parent: モデル予測のみ
nav_order: 45
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-01
description: "Bimatoprost：予測新適応症は歯・歯周組織の異常を伴う奇形症候群 (malformation syndrome with odontal and/or periodon…（エビデンスレベル L5）。既存適応症：緑内障、高眼圧症"
monitor_inn: "bimatoprost"
predicted_indications: ["malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "Ambras type hypertrichosis universalis congenita", "hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "diffuse alopecia areata", "alopecia", "genetic alopecia", "pulmonary arteriovenous malformation (disease)"]
---

# Bimatoprost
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

## ビマトプロスト：緑内障から歯・歯周組織の異常を伴う奇形症候群へ
{: .text-alpha }

## 一言要約

ビマトプロストは、プロスタマイド系（FP受容体作動薬）の点眼薬で、元々は**緑内障**の治療と睫毛の発毛に使われていました。
TxGNN モデルは、最上位の予測として**歯・歯周組織の異常を伴う奇形症候群 (malformation syndrome with odontal and/or periodontal component)** への有効性を挙げています。ただし、この予測を支持する**臨床試験は 0 件、文献も 0 編**で、モデル予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 緑内障、高眼圧症 |
| 予測新規適応症 | 歯・歯周組織の異常を伴う奇形症候群 (malformation syndrome with odontal and/or periodontal component) |
| TxGNN 予測スコア | 1.0000 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 7 件／全 8 件） |
| 承認番号数 | 8 件（有効 7 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201o-bimatoprost-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／緑内障（抗緑内障薬、睫毛発毛薬）」でした。訂正：添付文書（ルミガン点眼液0.03％）の効能・効果は「緑内障、高眼圧症」です。「緑内障（抗緑内障薬、睫毛発毛薬）」は効能・効果の一部しか載せていないか、薬効分類名を含んでいます（2026-12-01 確認）。出典：[添付文書（効能または効果）：ルミガン点眼液0.03％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00057364）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00057364)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-bimatoprost-1 -->

## この予測が妥当である理由

ビマトプロストはプロスタグランジン F2α 類似のプロスタマイドで、FP 型受容体を介して作用します。緑内障では眼圧を下げ、毛包では成長期を延長して毛包を大きくすることが知られています。米国 FDA が承認した Bimatoprost の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「ビマトプロストはプロスタグランジン類縁体であり、眼圧下降作用を有するプロスタグランジンの合成構造類縁体である。ビマトプロストは、線維柱帯（主経路）及びぶどう膜強膜経路（副経路）の両方を介した房水流出を増加させることにより、ヒトにおいて眼圧を下降させると考えられている。」英語原文："Bimatoprost, a prostaglandin analog, is a synthetic structural analog of prostaglandin with ocular hypotensive activity. Bimatoprost is believed to lower IOP in humans by increasing outflow of aqueous humor through both the trabecular meshwork (conventional) and uveoscleral routes (unconventional)."（[DailyMed: Durysta (bimatoprost) prescribing information, Allergan, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3f59da84-0bcc-4c84-b3e2-e215681ef341)、版 2024-10-16、参照日 2026-11-19）。以下は公表されている薬理知識に基づく説明です。

最上位の予測疾患は、歯・歯周組織の形成に関わる先天性の発生異常です。ビマトプロストの薬理作用とは、機序的につながる根拠が見つかっていません。このスコアはTxGNNモデル（ディープラーニング）によるもので、毛髪や低毛症の表現型など関連疾患間でモデルが学習した類似性を反映した可能性があり、生物学的な裏付けではありません。したがって、この予測は妥当とは言えません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

<!-- review:begin jp-lt-20261225-bimatoprost-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Bimatoprost を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT01391273](https://clinicaltrials.gov/study/NCT01391273) | Safety and Efficacy Study of Bimatoprost in Japanese Patients With Eyelash Hypotrichosis | Phase 3 | Completed | 173 | Tokyo | 2011-07-01 – 2012-05-19 |
| [NCT01391286](https://clinicaltrials.gov/study/NCT01391286) | Safety and Efficacy Study of Bimatoprost in Japanese Patients With Chemotherapy-Induced Eyelash Hypotrichosis | Phase 3 | Completed | 36 | Chiba | 2011-07-01 – 2012-05-25 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 2 件のうち 2 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-bimatoprost-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622658601 | ビマトプロスト点眼液０．０３％「日新」 | 有効 |
| 621933101 | ルミガン点眼液０．０３％ | 有効 |
| 622646901 | ビマトプロスト点眼液０．０３％「ＳＥＣ」 | 有効 |
| 622663401 | ビマトプロスト点眼液０．０３％「ニットー」 | 有効 |
| 622938601 | ビマトプロスト点眼液０．０３％「日点」 | 有効 |

上表はデータ上の 8 件のうち 5 件です。

<!-- licenses:end -->

上表にない品目として「TS」とルミガン（選）もあります。「わかもと」は 2026-03-31 に薬価基準から削除されています。

<!-- review:begin jp-lic-20261112-bimatoprost-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「残りの 3 件（「TS」「わかもと」、ルミガン（選））も取消済みです。」でした。訂正：医薬品マスター（薬価基準収載品目）では、上表にない「TS」（622661201）とルミガン（選）（671933101）は有効（収載中）です。「わかもと」（622650401）は 2026-11-05 のデータでは有効でしたが、2026-11-12 の全件ファイルでは廃止年月日 2026-03-31 で薬価基準から削除されています（薬価基準からの削除は承認の取消しを意味するものではありません）。最新の件数はクイック概要と日本市販情報にあります。 2026-12-01 更新：件数・状態を書き込んだ記載を除き、最新の件数と状態はクイック概要と日本市販情報の表に記載しています。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261112-bimatoprost-1 -->

## 補足：エビデンスのある他の予測候補（脱毛症）

最上位の予測には根拠がありません。一方、予測 8 位の**脱毛症 (alopecia)**（スコア 1.0000）には、実際の研究が存在します。

**臨床試験（主なもの）**

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT01325337](https://clinicaltrials.gov/study/NCT01325337) | Phase 2 | 完了 | 307 | 男性型脱毛症で、ビマトプロスト 3 用量をプラセボおよびミノキシジル 5% と比較 |
| [NCT01325350](https://clinicaltrials.gov/study/NCT01325350) | Phase 2 | 完了 | 306 | 女性の female pattern hair loss で、ビマトプロストをプラセボおよびミノキシジル 2% と比較 |
| [NCT01904721](https://clinicaltrials.gov/study/NCT01904721) | Phase 2 | 完了 | 244 | 男性型脱毛症における安全性と有効性 |
| [NCT05600673](https://clinicaltrials.gov/study/NCT05600673) | Phase 1/2 | 完了 | 30 | 円形脱毛症で、炭酸ガス（CO2）フラクショナルレーザーとビマトプロスト 0.03% を併用（併用デザインのため効果の切り分けは困難） |
| [NCT01023841](https://clinicaltrials.gov/study/NCT01023841) | Phase 4 | 完了 | 71 | 小児の睫毛脱落・低毛症に対するビマトプロスト 0.03% の安全性と有効性 |

**文献（主なもの）**

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [28264599](https://pubmed.ncbi.nlm.nih.gov/28264599/) | 2017 | Review | Expert Opin Investig Drugs | 睫毛、眉毛、頭皮の脱毛症に対するビマトプロストの総説 |
| [38794131](https://pubmed.ncbi.nlm.nih.gov/38794131/) | 2024 | Review | Pharmaceuticals (Basel) | 眼科用薬から発毛への応用までの総説 |
| [37089845](https://pubmed.ncbi.nlm.nih.gov/37089845/) | 2023 | 非ランダム化試験 | Indian Dermatol Online J | 頭皮の円形脱毛症で、ビマトプロストとクロベタゾールを比較 |
| [35278027](https://pubmed.ncbi.nlm.nih.gov/35278027/) | 2022 | 前向きオープンラベル研究 | Dermatol Ther | 全頭・汎発性円形脱毛症の睫毛脱落に対する外用ビマトプロスト |

脱毛症では、完了した Phase 2 試験が複数あり、エビデンスレベルは L2 です。推奨は Proceed with Guardrails に相当します。ただし、円形脱毛症は自己免疫性で、ビマトプロストは免疫学的な毛包攻撃には作用しません。

同様に、予測 3〜7 位（毛幹異常、頭皮の低毛症、先天性低毛症、びまん性円形脱毛症など）は、毛髪関連の予測です。いずれも疾患特異的な臨床エビデンスがなく、L5 です。Ambras 型汎発性先天性多毛症は、発毛を促す作用が逆効果となるため、有害となる可能性があります。

<!-- review:begin jp-lf-20261225-bimatoprost-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Bimatoprost のデータには医薬品コードが 8 件あり、うち有効が 7 件、薬価基準から削除済みが 1 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 液０．０３％「日新」 | 1 |
| 規格・剤形 | 液０．０３％ | 1 |
| 規格・剤形 | 液０．０３％「ＳＥＣ」 | 1 |
| 規格・剤形 | 液０．０３％「ニットー」 | 1 |
| 規格・剤形 | 液０．０３％「日点」 | 1 |
| 規格・剤形 | 液０．０３％「ＴＳ」 | 1 |
| 規格・剤形 | 液０．０３％（選） | 1 |
| 単剤／配合剤 | 単剤 | 7 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 7 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-bimatoprost-1 -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連疾患**：肝疾患、胆嚢疾患、ぶどう膜炎、虹彩疾患、毛様体疾患、汎ぶどう膜炎、黄斑浮腫、嚢胞様黄斑浮腫、虹彩炎。添付文書の記載ではなく、関連疾患として整理されたものです。
- **薬物相互作用**：66 件が報告されています（カルシトリオール、オメプラゾール、メトホルミン、プレドニゾンなど）。いずれも相互作用の重要度は不明です。

その他の安全性情報は、添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 最上位の予測（歯・歯周組織の異常を伴う奇形症候群）には、臨床試験も文献もありません。ビマトプロストの作用機序とのつながりも見いだせず、モデル予測のみの L5 です。
- 日本の販売承認には有効なものと薬価基準から削除済みのものがあり（件数はクイック概要を参照）、現在市販されています。

<!-- review:begin jp-lic-20261117-bimatoprost-1 -->

> **確認による訂正（2026-11-17）**：元の記載は「日本の販売承認は 8 件すべてが有効で、現在市販されています。」でした。訂正：医薬品マスター（薬価基準収載品目）の 2026-11-12 全件ファイルでは、次の承認が経過措置期間満了などにより薬価基準から削除されています（622650401（廃止年月日 2026-03-31））。薬価基準からの削除は承認の取消しを意味するものではなく、承認状況はこのデータでは確認できません。出典：[医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx)。

<!-- review:end jp-lic-20261117-bimatoprost-1 -->

**進める場合に必要なもの：**
- 予測の優先順位の見直し：エビデンスのある脱毛症（男性型・女性型脱毛症、円形脱毛症）を、新規適応症の評価対象として検討します。
- 作用機序データ（MOA）の補充。
- 添付文書の警告・禁忌の確認（PMDA の添付文書を取得して解析）。

<!-- review:begin jp-lic-20261106-bimatoprost-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「添付文書の警告・禁忌の確認（PMDA の添付文書を取得して解析）。／外用（頭皮）剤形での開発可否の検討：日本で現在有効な承認がなく、剤形・投与経路の適合性も未評価です。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-bimatoprost-1 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「外用（頭皮）剤形での開発可否の検討：日本で現在有効な承認がなく、剤形・投与経路の適合性も未評価です」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-12-01 | 訂正：「TS」「わかもと」、ルミガン（選）は「取消済み」ではない（「わかもと」はのちに薬価基準から削除） | 訂正（2026-12-01 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-17 | 訂正：承認の件数・状態を医薬品マスターの最新収載状況に合わせました | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター（全件ファイル y_ALL20261112.zip・改定分ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[経過措置年月日又は商品名医薬品コード使用期限一覧（令和8年度分）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.files/keikasoti_R08_20261112.xlsx) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Durysta (bimatoprost) prescribing information, Allergan, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3f59da84-0bcc-4c84-b3e2-e215681ef341) |
| 2026-12-01 | クイック概要「既存適応症」：緑内障（抗緑内障薬、睫毛発毛薬）→緑内障、高眼圧症 | 訂正 | [添付文書（効能または効果）：ルミガン点眼液0.03％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00057364）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00057364)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：緑内障（抗緑内障薬、睫毛発毛薬）→緑内障、高眼圧症 | 訂正 | [添付文書（効能または効果）：ルミガン点眼液0.03％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00057364）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00057364)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 7 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 2 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：グラッシュビスタ、ルミガン

**販売名（規格別）**：ビマトプロスト点眼液0.03%、ルミガン点眼液0.03%
<!-- brand-names:end -->

