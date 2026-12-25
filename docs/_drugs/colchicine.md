---
layout: default
title: Colchicine
parent: モデル予測のみ
nav_order: 79
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Colchicine：予測新適応症は熱帯熱マラリア (Plasmodium falciparum malaria)（エビデンスレベル L5）。既存適応症：痛風発作、家族性地中海熱"
monitor_inn: "Colchicine"
predicted_indications: ["Plasmodium falciparum malaria", "dermatofibrosarcoma protuberans"]
---

# Colchicine
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **2** 件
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

## コルヒチン：痛風発作・家族性地中海熱から熱帯熱マラリア (Plasmodium falciparum malaria) へ
{: .text-alpha }

## 一言要約

コルヒチンは微小管重合を阻害する薬で、元々痛風発作と家族性地中海熱の治療に使用されていました。
TxGNN モデルは**熱帯熱マラリア (Plasmodium falciparum malaria)** に有効である可能性を予測していますが、現在、臨床試験はなく、裏付けは **2 編の間接的な in vitro 文献**のみです。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 痛風発作、家族性地中海熱 |
| 予測新規適応症 | 熱帯熱マラリア (Plasmodium falciparum malaria) |
| TxGNN 予測スコア | 0.9960 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 1 件／全 1 件） |
| 承認番号数 | 1 件（有効 1 件） |
| 推奨決定 | Hold |

## この予測が妥当である理由

米国 FDA が承認した Colchicine の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「コルヒチンの痛風治療薬としての有効性は、滑液中の尿酸一ナトリウム結晶により誘発される好中球介在性の炎症反応を遮断する能力によるものと推定されている。コルヒチンはβ-チューブリンの微小管への重合を阻害し、それにより好中球の活性化、脱顆粒および炎症部位への遊走を阻止する。」英語原文："Colchicine’s effectiveness as a treatment for gout has been postulated to be due to its ability to block neutrophil-mediated inflammatory responses induced by monosodium urate crystals in synovial fluid. Colchicine disrupts the polymerization of β-tubulin into microtubules, thereby preventing the activation, degranulation, and migration of neutrophils to sites of inflammation."（[DailyMed: Mitigare (colchicine) prescribing information, Hikma Specialty USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cb5f9d85-6b81-49f8-bcd6-17b7bfbc10f2)、版 2026-10-16、参照日 2026-11-19）。ただし、コルヒチンは微小管重合阻害薬かつ白血球（好中球）遊走阻害薬に分類されており、この分類に基づく機序的な関連性は考えられます。

熱帯熱マラリア原虫は、分裂や形態維持に微小管を利用します。そのため、微小管を標的とする薬が原虫の増殖に影響する可能性が理論上あります。

ただし、現時点の根拠は間接的なものに限られます。クルクミンが原虫の微小管を乱すという研究と、pfmdr1 遺伝子とクロロキン感受性に関する研究があるだけで、コルヒチン自体を用いた臨床データや安全性データはありません。

## 臨床試験エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [23505424](https://pubmed.ncbi.nlm.nih.gov/23505424/) | 2013 | In vitro | PloS one | クルクミンが熱帯熱マラリア原虫の微小管を乱すことを示した研究。コルヒチン自体の検討ではない |
| [7511206](https://pubmed.ncbi.nlm.nih.gov/7511206/) | 1994 | In vitro | Molecular and cellular biology | 原虫の pfmdr1 遺伝子を哺乳類細胞で発現させるとクロロキン感受性が高まることを示した研究。コルヒチンの抗マラリア作用の直接的根拠ではない |

<!-- review:begin jp-lt-20261225-colchicine-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Colchicine を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT02939573](https://clinicaltrials.gov/study/NCT02939573) | A Randomized Multicenter Study for Isolated Skin Vasculitis | Phase 2 | Recruiting | 90 | Tohoku Medical and Pharmaceutical University Hospital | 2017-01-01 – 2028-12-31 |
| [NCT03376698](https://clinicaltrials.gov/study/NCT03376698) | Dose-finding Study of Colchicine in Type 2 Diabetic Patients With Coronary Artery Disease | Phase 2 | Completed | 54 | Hiroshima University Hospital • Kitasato University Hospital • Urasoe Sogo Hospital ほか 2 施設 | 2017-06-15 – 2022-04-01 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 2 件のうち 2 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-colchicine-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 621973601 | コルヒチン錠０．５ｍｇ「タカタ」 | 有効 |

<!-- licenses:end -->

## 細胞毒性

コルヒチンは抗腫瘍薬ではありませんが、微小管重合阻害による抗有糸分裂作用を持ちます。このため、骨髄抑制関連の注意が必要です。添付文書の警告および注意事項を参照してください。

<!-- review:begin jp-lf-20261225-colchicine-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Colchicine のデータには医薬品コードが 1 件あり、うち有効が 1 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠０．５ｍｇ「タカタ」 | 1 |
| 単剤／配合剤 | 単剤 | 1 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 1 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-colchicine-1 -->

## 安全性に関する考慮事項

- **知識グラフ上の禁忌関連疾患**（添付文書の記載ではなく、TxGNN の知識グラフによる）：肝不全、腎機能障害、血液疾患（血小板減少症、白血球減少症、無顆粒球症、好中球減少症、再生不良性貧血）、消化性潰瘍、下痢性疾患、ミオパチー・筋疾患・横紋筋融解症、急性尿酸腎症など。
- **薬物相互作用**（100 件を検出。主なもの）：
  - 重大 (Major)：クラリスロマイシン、コビシスタット、アプレピタント、ロラピタント、エリグルスタット、デフェリプロン、ロスバスタチン、シンバスタチン
  - 中等度 (Moderate)：シメチジン、メトロニダゾール、チニダゾール、ミコナゾール、クロロキン、チカグレロル、デフェラシロクス、ジスルフィラムなど
  - 特にクロロキンとの併用はマラリア領域で想定されるため、注意が必要です。

添付文書の警告・禁忌の情報は今回のデータにないため、添付文書で確認してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
熱帯熱マラリアに対する根拠は間接的な in vitro 研究 2 編のみで、臨床試験はありません。

<!-- review:begin jp-lic-20261106-colchicine-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「熱帯熱マラリアに対する根拠は間接的な in vitro 研究 2 編のみで、臨床試験はありません。日本では有効な承認もなく、添付文書の安全性情報も未確認です。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-colchicine-1 -->

**進める場合に必要なもの：**
- 添付文書の警告・禁忌情報の取得（現時点で安全性評価に進めない状態）
- 詳細な作用機序データ（DrugBank からの取得）
- コルヒチン自体の抗マラリア活性を調べる前臨床データ（in vitro / in vivo）
- 抗マラリア薬（特にクロロキン）との相互作用および治療域の安全性評価

---

**補足：** 予測順位 2 位の家族性地中海熱は、すでに承認されている適応症です。新規の再利用ではなく既存用途の再確認にあたります。順位 3 位の隆起性皮膚線維肉腫は、臨床試験も文献もなく、モデル予測のみ（L5、Hold）です。

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本では有効な承認もなく、添付文書の安全性情報も未確認です」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Mitigare (colchicine) prescribing information, Hikma Specialty USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cb5f9d85-6b81-49f8-bcd6-17b7bfbc10f2) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 1 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 2 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**販売名（規格別）**：コルヒチン錠0.5mg
<!-- brand-names:end -->

