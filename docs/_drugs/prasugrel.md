---
layout: default
title: Prasugrel
parent: モデル予測のみ
nav_order: 251
evidence_level: L5
indication_count: 9
monitor_inn: "Prasugrel"
predicted_indications: ["pulmonary hypertension", "migraine disorder", "migraine with brainstem aura", "kyphoscoliotic heart disease", "rheumatoid arthritis", "homozygous familial hypercholesterolemia", "hypoalphalipoproteinemia", "brachydactyly-syndactyly syndrome", "leprosy"]
last_modified_at: 2026-12-01
description: "Prasugrel：予測新適応症は肺高血圧症 (Pulmonary Hypertension)（エビデンスレベル L5）。既存適応症：PCIが適用される虚血性心疾患（急性冠症候群、安定狭心症、陳旧性心筋梗塞）、虚血性脳血管障害後の再発抑制"
---

# Prasugrel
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

## プラスグレル：狭心症・心筋梗塞から肺高血圧症へ
{: .text-alpha }

## 一言要約

プラスグレルは P2Y12 阻害薬（血小板凝集抑制薬）で、元々狭心症・心筋梗塞の治療に使用されていました。
TxGNN モデルは**肺高血圧症 (Pulmonary Hypertension)** に有効である可能性を予測していますが、この疾患を直接検証した臨床試験や文献はなく、**モデル予測のみ（L5）**の段階です。
一方、予測順位 2 位の**片頭痛 (Migraine Disorder)** には 2 件の臨床試験と複数の文献があり、PFO（卵円孔開存）を伴う片頭痛に関する研究が進んでいます。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 経皮的冠動脈形成術（PCI）が適用される虚血性心疾患（急性冠症候群、安定狭心症、陳旧性心筋梗塞）、虚血性脳血管障害（大血管アテローム硬化又は小血管の閉塞に伴う）後の再発抑制（脳梗塞発症リスクが高い場合に限る） |
| 予測新規適応症 | 肺高血圧症 (Pulmonary Hypertension) |
| TxGNN 予測スコア | 0.9988 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 15 件／全 15 件） |
| 承認番号数 | 15 件（有効 15 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201o-prasugrel-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／狭心症、心筋梗塞（血小板凝集抑制薬、P2Y12 阻害薬）」でした。訂正：添付文書（エフィエント錠2.5mg）の効能・効果は「経皮的冠動脈形成術（PCI）が適用される虚血性心疾患（急性冠症候群、安定狭心症、陳旧性心筋梗塞）、虚血性脳血管障害（大血管アテローム硬化又は小血管の閉塞に伴う）後の再発抑制（脳梗塞発症リスクが高い場合に限る）」です。「狭心症、心筋梗塞（血小板凝集抑制薬、P2Y12 阻害薬）」は効能・効果の一部しか載せていないか、薬効分類名を含んでいます（2026-12-01 確認）。出典：[添付文書（効能または効果）：エフィエント錠2.5mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00068335）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00068335)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-prasugrel-1 -->

## この予測が妥当である理由

米国 FDA が承認した Prasugrel の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「プラスグレルは、その活性代謝物が血小板上のADP受容体のP2Y 12 クラスに不可逆的に結合することにより、血小板の活性化及び凝集を阻害する。」英語原文："Prasugrel is an inhibitor of platelet activation and aggregation through the irreversible binding of its active metabolite to the P2Y 12 class of ADP receptors on platelets."（[DailyMed: Effient (prasugrel hydrochloride) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=69ea2d58-5353-4222-b61f-cab976fa7e5e)、版 2022-09-07、参照日 2026-11-19）。既知の情報によると、プラスグレルは P2Y12 受容体を不可逆的に阻害するチエノピリジン系薬剤で、狭心症・心筋梗塞での有効性が確認されています。

肺高血圧症との関連は、血小板活性化が肺血管の血栓形成やリモデリングに関与し得るという仮説に基づきます。ただしこれは推測の域を出ず、今回取得した 2 編の文献はいずれもプラスグレルを肺高血圧症で検証したものではありません（1 編はクロピドグレルの使用・服薬継続性に関するコホート研究、もう 1 編は COVID-19 患者の背景治療に関するレジストリ解析です）。

参考として、予測順位 2 位の片頭痛には、より具体的な根拠があります。PFO を伴う一部の患者で、チエノピリジン系薬剤（クロピドグレル、プラスグレル）により片頭痛症状が軽減したと報告されており、微小塞栓や血小板由来の血管作動性物質の関与が仮説とされています。ただし根拠は小規模な観察研究と非盲検試験が中心で、プラスグレルのランダム化試験データはありません。

## 臨床試験エビデンス

肺高血圧症（予測順位 1 位）については、現在、関連する臨床試験の登録はありません。

参考：片頭痛（予測順位 2 位）の関連試験

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT07629635](https://clinicaltrials.gov/study/NCT07629635) | Phase 3 | 募集中 | 32 | PFO を伴う片頭痛に対する PFO 標的治療の検討。プラスグレルなどの血小板抑制薬で片頭痛が減少した報告に言及。介入は PFO 閉鎖が中心で、プラスグレル単独の検証ではない |
| [NCT04100135](https://clinicaltrials.gov/study/NCT04100135) | 該当なし | 中止 | 7 | 経カテーテル PFO 閉鎖デバイスによる片頭痛軽減の試験。7 例で中止となり、プラスグレルの根拠としては乏しい |

## 文献エビデンス

肺高血圧症（予測順位 1 位）：

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [21241206](https://pubmed.ncbi.nlm.nih.gov/21241206/) | 2011 | Cohort | Curr Med Res Opin | PCI 後の急性冠症候群患者におけるクロピドグレルの使用・服薬継続性の関連因子。肺高血圧症への効果は未検証 |
| [34713782](https://pubmed.ncbi.nlm.nih.gov/34713782/) | 2021 | Cohort | Kardiologiia | COVID-19 前の背景治療と致死的転帰の関連を検討したレジストリ解析。プラスグレルの肺高血圧症への効果は未検証 |

参考：片頭痛関連（予測順位 2・3・8 位）：

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [30478067](https://pubmed.ncbi.nlm.nih.gov/30478067/) | 2018 | Cohort（非盲検パイロット） | Neurology | 難治性片頭痛/PFO に対するチカグレロルの検討。チエノピリジン（クロピドグレル、プラスグレル）で症状が軽減した患者がいたことが背景 |
| [30478066](https://pubmed.ncbi.nlm.nih.gov/30478066/) | 2018 | Cohort（後ろ向き） | Neurology | PFO を伴う片頭痛患者へのチエノピリジン系薬剤のオフラベル使用の後ろ向きレビュー |
| [42722054](https://pubmed.ncbi.nlm.nih.gov/42722054/) | 2026 | Animal | Eur J Pharmacol | マウスのペンチレンテトラゾール誘発キンドリングモデルでプラスグレルの神経保護作用を示唆。てんかんモデルであり片頭痛ではない |

<!-- review:begin jp-lt-20261225-prasugrel-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Prasugrel を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT02642419](https://clinicaltrials.gov/study/NCT02642419) | Atrial Fibrillation and Ischemic Events With Rivaroxaban in Patients With Stable Coronary Artery Disease Study | Phase 4 | Unknown | 2200 | Japan Cardiovascular Research Foundation | 2015-01 – 2017-12 |
| [NCT05117866](https://clinicaltrials.gov/study/NCT05117866) | Acetyl Salicylic Elimination Trial JAPAN: The ASET JAPAN Pilot Study | N/A | Unknown | 307 | Fujita Health University, Okazaki Medical Centre • Fujita Health University • Sapporo Higashi Tokushukai Hospital ほか 9 施設 | 2020-09-15 – 2025-12-31 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 2 件のうち 2 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-prasugrel-1 -->

## 日本市販情報

件数と状態はクイック概要と下表のとおりです。主な承認：

<!-- review:begin jp-lic-20261201s-prasugrel-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「販売承認は 15 件すべてが有効です。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-prasugrel-1 -->

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622336701 | エフィエント錠５ｍｇ | 有効 |
| 622336601 | エフィエント錠３．７５ｍｇ | 有効 |
| 622452301 | エフィエント錠２．５ｍｇ | 有効 |
| 623000001 | プラスグレル錠５ｍｇ「トーワ」 | 有効 |
| 623001501 | プラスグレル錠５ｍｇ「ＤＳＥＰ」 | 有効 |

上表はデータ上の 15 件のうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-prasugrel-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Prasugrel のデータには医薬品コードが 15 件あり、うち有効が 15 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠２０ｍｇ | 1 |
| 規格・剤形 | 錠２．５ｍｇ「ＤＳＥＰ」 | 1 |
| 規格・剤形 | 錠３．７５ｍｇ「トーワ」 | 1 |
| 規格・剤形 | 錠５ｍｇ | 1 |
| 規格・剤形 | 錠２．５ｍｇ | 1 |
| 規格・剤形 | 錠３．７５ｍｇ「ＤＳＥＰ」 | 1 |
| 規格・剤形 | 錠２．５ｍｇ「トーワ」 | 1 |
| 規格・剤形 | 錠５ｍｇ「ＤＳＥＰ」 | 1 |
| 規格・剤形 | ほか 7 種類 | 7 |
| 単剤／配合剤 | 単剤 | 15 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 15 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-prasugrel-1 -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連疾患**（添付文書の記載ではなく、TxGNN 知識グラフ由来）：肝不全、低血圧性障害、血液凝固疾患、脳卒中・脳血管障害、脳梗塞、血小板減少性紫斑病、頭蓋内出血、一過性脳虚血発作、椎骨脳底動脈不全、外傷など
- **薬物相互作用**（100 件中、主なもの）：
  - **Major**：デフェラシロクス、イブリツモマブ チウキセタン
  - **Moderate**：アセチルサリチル酸、モルヒネ、アヘン、フェンフルラミン、デクスフェンフルラミン、シブトラミン
  - **Minor**：プロトンポンプ阻害薬（オメプラゾール、ランソプラゾール、エソメプラゾール、パントプラゾール、ラベプラゾールなど）、H2 受容体拮抗薬（ファモチジン、ラニチジン、シメチジンなど）、ブプロピオン

警告・禁忌の詳細については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 肺高血圧症については、臨床試験も直接的な文献もなく、モデル予測のみ（L5）で、機序的な根拠も推測の域を出ません。さらに出血リスクを伴う薬剤でもあるため、現時点で進める根拠は不十分です。
- 予測順位 2 位の片頭痛（PFO 合併）は L3 で、観察研究と進行中の Phase 3 試験があるため、「研究課題 (Research Question)」として別途検討する価値があります。

**進める場合に必要なもの：**
- 添付文書の警告・禁忌情報の取得（PMDA）
- 詳細な作用機序データ（DrugBank）の補充
- 肺高血圧症に関する前臨床データまたは観察研究による機序検証
- 片頭痛（PFO 合併）を優先候補とする場合は、プラスグレルを直接評価するランダム化試験の確認と、出血リスクを含む安全性評価計画

<!-- review:begin jp-lic-20261106-prasugrel-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「片頭痛（PFO 合併）を優先候補とする場合は、プラスグレルを直接評価するランダム化試験の確認と、出血リスクを含む安全性評価計画／日本で承認が取消されている経緯の確認と、供給体制の検討」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-prasugrel-1 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本で承認が取消されている経緯の確認と、供給体制の検討」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Effient (prasugrel hydrochloride) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=69ea2d58-5353-4222-b61f-cab976fa7e5e) |
| 2026-12-01 | 「販売承認は 15 件すべてが有効です。」→件数と状態はクイック概要と下表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：狭心症、心筋梗塞（血小板凝集抑制薬、P2Y12 阻害薬）→経皮的冠動脈形成術（PCI）が適用される虚血性心疾患（急性冠症候群、安定狭心症、… | 訂正 | [添付文書（効能または効果）：エフィエント錠2.5mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00068335）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00068335)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：狭心症、心筋梗塞（血小板凝集抑制薬、P2Y12 阻害薬）→PCIが適用される虚血性心疾患（急性冠症候群、安定狭心症、陳旧性心筋梗塞）、虚血… | 訂正 | [添付文書（効能または効果）：エフィエント錠2.5mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00068335）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00068335)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 15 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 2 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：エフィエント

**販売名（規格別）**：エフィエントOD錠20mg、エフィエント錠2.5mg、エフィエント錠3.75mg、エフィエント錠5mg、プラスグレルOD錠20mg、プラスグレル錠2.5mg、プラスグレル錠3.75mg、プラスグレル錠5mg
<!-- brand-names:end -->

