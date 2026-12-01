---
layout: default
title: Carboplatin
parent: モデル予測のみ
nav_order: 76
evidence_level: L5
indication_count: 9
monitor_inn: "carboplatin"
predicted_indications: ["rectum mucinous adenocarcinoma", "colon mucinous adenocarcinoma", "adult germ cell tumor", "cervical mucinous adenocarcinoma", "gallbladder mucinous adenocarcinoma", "endometrial mucinous adenocarcinoma", "villoglandular endometrial endometrioid adenocarcinoma", "endometrial mixed adenocarcinoma", "extrahepatic bile duct mucinous adenocarcinoma"]
last_modified_at: 2026-12-01
description: "Carboplatin：予測新適応症は直腸粘液腺癌 (rectum mucinous adenocarcinoma)（エビデンスレベル L5）。薬価基準の品目：20 件以上"
---

# Carboplatin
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

## カルボプラチン：白金系抗悪性腫瘍薬 → 直腸粘液腺癌 (rectum mucinous adenocarcinoma)
{: .text-alpha }

## 一言要約

カルボプラチンは、DNA 架橋によって腫瘍細胞の増殖を抑える白金系の抗悪性腫瘍薬です。
TxGNN モデルは**直腸粘液腺癌 (rectum mucinous adenocarcinoma)** に有効な可能性を予測しています（スコア 0.9928）。
ただし、この疾患を直接検討した臨床試験や文献は、今回まとめたデータには含まれておらず、エビデンスはモデル予測のみ（L5）です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 頭頸部癌、肺小細胞癌、睾丸腫瘍、卵巣癌、子宮頸癌、悪性リンパ腫、非小細胞肺癌、乳癌、子宮体癌／小児悪性固形腫瘍（神経芽腫・網膜芽腫・肝芽腫・中枢神経系胚細胞腫瘍、再発又は難治性のユーイング肉腫ファミリー腫瘍・腎芽腫）に対する他の抗悪性腫瘍剤との併用療法 |
| 予測新規適応症 | 直腸粘液腺癌 (rectum mucinous adenocarcinoma) |
| TxGNN 予測スコア | 0.9928 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 18 件以上） |
| 承認番号数 | 20 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-carboplatin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（パラプラチン注射液50mg）の効能又は効果は「頭頸部癌、肺小細胞癌、睾丸腫瘍、卵巣癌、子宮頸癌、悪性リンパ腫、非小細胞肺癌、乳癌、子宮体癌／小児悪性固形腫瘍（神経芽腫・網膜芽腫・肝芽腫・中枢神経系胚細胞腫瘍、再発又は難治性のユーイング肉腫ファミリー腫瘍・腎芽腫）に対する他の抗悪性腫瘍剤との併用療法」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：パラプラチン注射液50mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00052576、2026年7月 改訂（第9版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00052576)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-carboplatin-1 -->

## この予測が妥当である理由

米国 FDA が承認した Carboplatin の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「カルボプラチンは白金系薬剤であり、DNAに結合してDNA架橋を形成する。これらの架橋はDNAの複製及び転写を阻害し、細胞死に至る細胞傷害過程を誘発する。」英語原文："Carboplatin is a platinum-based drug that binds to DNA and forms DNA cross-links. These crosslinks inhibit DNA replication and transcription and trigger cytotoxic processes that lead to cell death."（[DailyMed: Kyxata (carboplatin) prescribing information, AVYXA Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f91c48da-68d1-4aa7-89b8-d84a3e8b629b)、版 2026-11-09、参照日 2026-11-19）。一般に、カルボプラチンは白金系薬剤として DNA 鎖間・鎖内に架橋を作り、細胞の複製を妨げてアポトーシスを誘導します。この細胞傷害作用は、増殖の速い腺癌であれば原理的に働きうると考えられます。

一方で、粘液性の組織型は一般に化学療法への感受性が低いとされています。そのため、機序上は成り立つとしても、実際の効果は未確認です。直腸粘液腺癌でのカルボプラチンの有効性を示す臨床データは、今回のデータにはありません。

## 臨床エビデンス

現在、関連する臨床試験の登録はありません。

## 文献エビデンス

現在、関連する文献はありません。

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 620004118 | カルボプラチン点滴静注液５０ｍｇ「サンド」 ５ｍＬ | 有効 |
| 620004120 | カルボプラチン点滴静注液１５０ｍｇ「サンド」 １５ｍＬ | 有効 |
| 620004122 | カルボプラチン点滴静注液４５０ｍｇ「サンド」 ４５ｍＬ | 有効 |
| 620004732 | パラプラチン注射液５０ｍｇ ５ｍＬ | 有効 |
| 620004733 | パラプラチン注射液１５０ｍｇ １５ｍＬ | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

日本では、カルボプラチンの単剤注射剤が複数の製造販売業者から承認されており、市販中です。承認一覧は一部の記録のみの可能性があります。件数と状態はクイック概要と上表のとおりです。個別の品目（医薬品コードと医薬品名・規格名）は上表のとおりです。

<!-- review:begin jp-lic-20261124b-carboplatin-1 -->

> **確認による訂正（2026-11-24）**：元の記載は「個別の承認番号・商品名・剤形の表はサイト側のプログラムが掲載します。」でした。訂正：品目の表は本ページに掲載しています（医薬品マスターのデータからプログラムで作成）。表の番号は医薬品マスターの医薬品コードで、承認番号ではありません。出典：[医薬品マスター（全件ファイル y_ALL20261112.zip）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261124b-carboplatin-1 -->

<!-- review:begin jp-lic-20261201s-carboplatin-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「承認一覧は 20 件が有効として記録されていますが、記録が一部のみの可能性があります。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-carboplatin-1 -->

## 細胞毒性

| 項目 | 内容 |
|------|------|
| 細胞毒性分類 | 従来型細胞毒性薬（白金系アルキル化様薬剤） |
| 骨髄抑制リスク | 高（血小板減少、好中球減少、貧血が用量制限毒性） |
| 催吐性分類 | 中等度（高用量では高度） |
| モニタリング項目 | CBC（分画を含む）、腎機能、肝機能、電解質、聴力・末梢神経症状 |
| 取り扱い防護 | 細胞毒性薬取り扱い規程に従った調製・投与・廃棄が必要 |

添付文書の警告および注意事項も参照してください。

## 安全性に関する考慮事項

- **薬物相互作用**：今回のデータでは 100 件の相互作用が記録されています。主なものは次のとおりです。
  - 中等度：プロトンポンプ阻害薬（オメプラゾール、エソメプラゾール、ランソプラゾール、パントプラゾール、ラベプラゾール、デクスランソプラゾール）
  - 中等度：アミノグリコシド系抗菌薬（カナマイシン、ネオマイシン、ストレプトマイシン）
  - 中等度：バンコマイシン
  - 中等度：メトロニダゾール、チニダゾール
  - 中等度：スタチン（ロスバスタチン、シンバスタチン）
  - 軽度：レボフロキサシン

腎毒性・聴器毒性を持つ薬剤との併用には、特に注意が必要です。

## 結論と次のステップ

**決定：Hold**

**理由：**
- 直腸粘液腺癌を直接検討した臨床試験・文献がなく、根拠はモデル予測（L5）にとどまります。
- 粘液性組織型は化学療法感受性が低い傾向があり、有効性を裏付ける情報が不足しています。

**進める場合に必要なもの：**
- 直腸粘液腺癌、または粘液性大腸腺癌でのカルボプラチン使用に関する臨床・前臨床データの収集
- 添付文書の警告・禁忌の確認（今回のデータでは未取得）
- 詳細な作用機序データの整備
- 既存の標準治療に対する位置づけの検討と、対象集団の安全性モニタリング計画の策定

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Kyxata (carboplatin) prescribing information, AVYXA Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f91c48da-68d1-4aa7-89b8-d84a3e8b629b) |
| 2026-11-24 | 訂正：品目の表は本ページに掲載済み | 訂正 | [医薬品マスター（全件ファイル y_ALL20261112.zip）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | 「承認一覧は 20 件が有効として記録されていますが、記録が一部のみの可能性が…」→承認一覧は一部の記録のみの可能性があります。件数と状態はクイック概要と上表のとおりです。 | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→頭頸部癌、肺小細胞癌、睾丸腫瘍、卵巣癌、子宮頸癌、悪性リンパ腫、非小細胞肺癌、乳癌、子宮体… | 訂正 | [添付文書（効能又は効果）：パラプラチン注射液50mg 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00052576、2026年7月 改訂（第9版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00052576)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：パラプラチン

**販売名（規格別）**：カルボプラチン150mg15mL注射液、カルボプラチン450mg45mL注射液、カルボプラチン注射液150mg 15mL、カルボプラチン注射液450mg 45mL、カルボプラチン注射液50mg 5mL、カルボプラチン点滴静注液150mg 15mL、カルボプラチン点滴静注液450mg 45mL、カルボプラチン点滴静注液50mg 5mL、パラプラチン注射液150mg 15mL、パラプラチン注射液450mg 45mL、パラプラチン注射液50mg 5mL
<!-- brand-names:end -->

