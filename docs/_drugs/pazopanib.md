---
layout: default
title: Pazopanib
parent: 高エビデンスレベル
nav_order: 237
evidence_level: L2
indication_count: 6
last_modified_at: 2026-12-01
monitor_inn: "Pazopanib"
predicted_indications: ["liposarcoma", "ovarian myxoid liposarcoma", "heart fibrosarcoma", "fibroblastic neoplasm", "kidney fibrosarcoma", "dermatofibrosarcoma protuberans"]
description: "Pazopanib：予測新適応症は脂肪肉腫 (liposarcoma)（エビデンスレベル L2）。薬価基準の品目：1 件（現在収載 1 件）"
---

# Pazopanib
{: .fs-9 }

エビデンスレベル: **L2** | 予測適応症: **6** 件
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

## Pazopanib: 脂肪肉腫 (liposarcoma)
{: .text-alpha }

## 一言要約

パゾパニブは VEGFR・PDGFR のシグナルを阻害するマルチキナーゼ阻害薬で、日本の品目は「ヴォトリエント錠200mg」です（状態はクイック概要と日本市販情報の表にあります）。
TxGNN モデルは**脂肪肉腫 (liposarcoma)** に有効である可能性を予測しています。
現在 **6 件の臨床試験**と **20 編の文献**が関連しており、脂肪肉腫を対象とした第 2 相試験が 2 件あるため、エビデンスレベルは **L2** です。

<!-- review:begin jp-lic-20261201s-pazopanib-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「で、日本では「ヴォトリエント錠200mg」として市販されています。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-pazopanib-1 -->

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 悪性軟部腫瘍／根治切除不能又は転移性の腎細胞癌 |
| 予測新規適応症 | 脂肪肉腫 (liposarcoma) |
| TxGNN 予測スコア | 0.9959 |
| エビデンスレベル | L2 |
| 日本市販状況 | 販売中（有効な承認 1 件／全 1 件） |
| 承認番号数 | 1 件（有効 1 件） |
| 推奨決定 | Proceed with Guardrails |

<!-- review:begin jp-lic-20261201n-pazopanib-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（ヴォトリエント錠200mg）の効能又は効果は「悪性軟部腫瘍／根治切除不能又は転移性の腎細胞癌」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ヴォトリエント錠200mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00060782、2024年2月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00060782)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-pazopanib-1 -->

## この予測が妥当である理由

現在、詳細な作用機序データは取得できていません。ただし、パゾパニブは VEGFR と PDGFR を阻害するチロシンキナーゼ阻害薬で、血管新生と腫瘍増殖を抑えることが知られています。軟部肉腫ではこの 2 つの経路が腫瘍の増殖を支えています。

脂肪肉腫は軟部肉腫の一種で、同じ経路を標的にできる可能性があります。脂肪肉腫を直接対象とした第 2 相試験が 2 件完了しており、活性のシグナルが報告されています。

ただし、有効性は限定的とみられます。軟部肉腫の登録試験では脂肪細胞性の組織型が除外されていたため、この予測は慎重に扱う必要があります。

## 臨床試験エビデンス

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT01506596](https://clinicaltrials.gov/study/NCT01506596) | Phase 2 | 完了 | 42 | 切除不能または転移性脂肪肉腫に対するパゾパニブ単剤の有効性と安全性を評価 |
| [NCT01692496](https://clinicaltrials.gov/study/NCT01692496) | Phase 2 | 完了 | 52 | 標準治療後に再発した進行・転移性脂肪肉腫などでの活性と忍容性を評価 |
| [NCT02357810](https://clinicaltrials.gov/study/NCT02357810) | Phase 2 | 完了 | 178 | 転移性・切除不能な軟部肉腫および骨肉腫に対するパゾパニブとトポテカン経口剤の併用 |
| [NCT02180867](https://clinicaltrials.gov/study/NCT02180867) | Phase 2/3 | 完了 | 140 | 非横紋筋肉腫性軟部肉腫に対する術前化学放射線療法または放射線療法へのパゾパニブ上乗せ（ランダム化） |
| [NCT01532687](https://clinicaltrials.gov/study/NCT01532687) | Phase 2 | 完了 | 54 | 難治性軟部肉腫に対するゲムシタビン単独とパゾパニブ併用の比較（二重盲検ランダム化） |
| [NCT06239272](https://clinicaltrials.gov/study/NCT06239272) | Phase 1/2 | 募集中 | 139 | 非横紋筋肉腫性軟部肉腫でのパゾパニブ維持療法とリスク適応型治療 |

## 文献エビデンス

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [31010343](https://pubmed.ncbi.nlm.nih.gov/31010343/) | 2019 | Phase 2 に関する総説 | Expert Opin Investig Drugs | 進行中・高悪性度脂肪肉腫におけるパゾパニブの位置づけを検討 |
| [28844815](https://pubmed.ncbi.nlm.nih.gov/28844815/) | 2017 | Review | Lancet Oncol | 進行脂肪肉腫に対するパゾパニブを解説 |
| [34050255](https://pubmed.ncbi.nlm.nih.gov/34050255/) | 2021 | 第 2 相試験 | Br J Cancer | 軟部肉腫・骨肉腫でのパゾパニブと経口トポテカンの併用。パゾパニブは難治性軟部肉腫で活性があると記載 |
| [32026050](https://pubmed.ncbi.nlm.nih.gov/32026050/) | 2020 | Review | Curr Treat Options Oncol | 脱分化型脂肪肉腫の全身療法の選択肢が近年拡大していることを整理 |
| [35609512](https://pubmed.ncbi.nlm.nih.gov/35609512/) | 2022 | Review | Oncol Res Treat | 進行脂肪肉腫の標準的および試験的な全身治療を概説 |
| [37298520](https://pubmed.ncbi.nlm.nih.gov/37298520/) | 2023 | Review | Int J Mol Sci | 免疫療法時代の脱分化型脂肪肉腫の治療を概説 |
| [28547734](https://pubmed.ncbi.nlm.nih.gov/28547734/) | 2017 | Review | Adv Ther | 軟部肉腫に対するパゾパニブ、トラベクテジン、エリブリンの最適使用を提案 |
| [27434055](https://pubmed.ncbi.nlm.nih.gov/27434055/) | 2016 | Review | Cancer | 軟部肉腫の化学療法を概説 |
| [24555529](https://pubmed.ncbi.nlm.nih.gov/24555529/) | 2014 | Review | Expert Rev Anticancer Ther | 成人軟部肉腫の新規治療を概説 |
| [30060824](https://pubmed.ncbi.nlm.nih.gov/30060824/) | 2018 | 前臨床 | Tissue Cell | ドキソルビシン抵抗性の多形型脂肪肉腫を移植したマウスモデルで、パゾパニブにより腫瘍が縮小 |

<!-- review:begin jp-lt-20261225-pazopanib-1 -->

## 日本で登録されている臨床試験

この表は、ClinicalTrials.gov に登録された介入試験（interventional）のうち、Pazopanib を介入として用い、かつ実施医療機関が少なくとも 1 施設日本にある試験を示しています。本ページの「臨床試験エビデンス」の節とは別のものです。あちらはモデルが予測した適応症の試験を国を限定せずに扱いますが、この表は「この薬は日本で登録された試験があるか」に答えるものです。試験名と実施医療機関名は登録原文のままで、翻訳していません。試験が登録されていることは有効性の証拠ではなく、本ページのエビデンスレベルや推奨は変わりません。

| 登録番号 | 試験名 | 試験相 | ステータス | 目標症例数 | 日本の実施医療機関 | 期間 |
|------|------|------|------|------|------|------|
| [NCT01235962](https://clinicaltrials.gov/study/NCT01235962) | A Study to Evaluate Pazopanib as an Adjuvant Treatment for Localized Renal Cell Carcinoma (RCC) | Phase 3 | Completed | 1538 | Novartis Investigative Site | 2010-11-30 – 2019-04-15 |
| [NCT00720941](https://clinicaltrials.gov/study/NCT00720941) | Pazopanib Versus Sunitinib in the Treatment of Locally Advanced and/or Metastatic Renal Cell Carcinoma | Phase 3 | Completed | 1110 | Novartis Investigative Site | 2008-08-14 – 2021-03-24 |
| [NCT00866697](https://clinicaltrials.gov/study/NCT00866697) | Efficacy and Safety of Pazopanib Monotherapy After First Line Chemotherapy in Ovarian, Fallopian Tube, or Primary Peritoneal Cancer | Phase 3 | Completed | 940 | Novartis Investigative Site | 2009-05-26 – 2017-08-24 |
| [NCT00753688](https://clinicaltrials.gov/study/NCT00753688) | Pazopanib Versus Placebo in Patients With Soft Tissue Sarcoma Whose Disease Has Progressed During or Following Prior Therapy | Phase 3 | Completed | 369 | GSK Investigational Site | 2008-10 – 2012-12 |
| [NCT03260894](https://clinicaltrials.gov/study/NCT03260894) | Pembrolizumab (MK-3475) Plus Epacadostat vs Standard of Care in mRCC (KEYNOTE-679/ECHO-302) | Phase 3 | Completed | 129 | Nagoya University Hospital • National Cancer Center Hospital East • Sapporo Medical University Hospital ほか 11 施設 | 2017-12-07 – 2025-06-04 |
| [NCT01134055](https://clinicaltrials.gov/study/NCT01134055) | Dose Ranging Study of Pazopanib to Treat Neovascular Age-Related Macular Degeneration | Phase 2 | Completed | 510 | GSK Investigational Site | 2010-06-01 – 2012-10-01 |
| [NCT00516672](https://clinicaltrials.gov/study/NCT00516672) | Phase I Study of Pazopanib Alone and In Combination With Lapatinib in Japanese Patients With Solid Tumors | Phase 1 | Completed | 30 | GSK Investigational Site | 2007-09-10 – 2015-10-14 |

出典：ClinicalTrials.gov（絞り込み条件 AREA[LocationCountry]Japan AND AREA[StudyType]INTERVENTIONAL）。該当 7 件のうち 7 件を試験相と目標症例数の順に表示。参照日：2026-12-25

<!-- review:end jp-lt-20261225-pazopanib-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622201801 | ヴォトリエント錠２００ｍｇ | 有効 |

<!-- licenses:end -->

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 分子標的薬（マルチキナーゼ阻害薬） |
| 骨髄抑制リスク | 添付文書の警告および注意事項を参照してください |
| 催吐性分類 | 添付文書の警告および注意事項を参照してください |
| モニタリング項目 | 添付文書の警告および注意事項を参照してください |
| 取り扱い防護 | 添付文書の警告および注意事項を参照してください |

<!-- review:begin jp-lf-20261225-pazopanib-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Pazopanib のデータには医薬品コードが 1 件あり、うち有効が 1 件、薬価基準から削除済みが 0 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠２００ｍｇ | 1 |
| 単剤／配合剤 | 単剤 | 1 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 1 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-pazopanib-1 -->

## 安全性に関する考慮事項

- **薬物相互作用**：100 件の相互作用が記録されています。重大（Major）とされる主なものは次のとおりです。
  - 胃酸分泌抑制薬：ファモチジン、ラニチジン、シメチジン、オメプラゾール、エソメプラゾール、ラベプラゾール、デクスランソプラゾール
  - その他：クラリスロマイシン、ドラセトロン
  - 中等度（Moderate）の例：ピオグリタゾン、ロペラミド、アプレピタント、デキサメタゾン、ブデソニド

警告・禁忌については、添付文書を参照してください。

## 結論と次のステップ

**決定：Proceed with Guardrails**

**理由：**
- 脂肪肉腫を直接対象とした第 2 相試験が 2 件完了しており（エビデンスレベル L2）、機序面の妥当性もあります。
- 一方で有効性は限定的とみられ、登録試験で脂肪細胞性の組織型が除外されていたため、条件付きで進めるのが妥当です。

**進める場合に必要なもの：**
- 脂肪肉腫を対象とした第 2 相試験（NCT01506596、NCT01692496）の結果を詳しく確認する（奏効率、無増悪生存期間）
- 組織型（脱分化型、粘液型など）ごとの有効性の整理
- 添付文書の警告・禁忌の確認と、安全性スクリーニングの実施
- 作用機序データの補充
- 胃酸分泌抑制薬など、重大な相互作用がある併用薬の管理計画

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-12-01 | 「で、日本では「ヴォトリエント錠200mg」として市販されています。」→で、日本の品目は「ヴォトリエント錠200mg」です（状態はクイック概要と日本市販情報の表にありま… | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→悪性軟部腫瘍／根治切除不能又は転移性の腎細胞癌… | 訂正 | [添付文書（効能又は効果）：ヴォトリエント錠200mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00060782、2024年2月 改訂（第2版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00060782)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 1 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |
| 2026-12-25 | 日本で登録されている臨床試験 7 件（ClinicalTrials.gov を実施医療機関の国で絞り込み） | 出典付きの節を追加 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ヴォトリエント

**販売名（規格別）**：ヴォトリエント錠200mg
<!-- brand-names:end -->

