---
layout: default
title: Sotalol
parent: モデル予測のみ
nav_order: 285
evidence_level: L5
indication_count: 6
monitor_inn: "Sotalol"
predicted_indications: ["sick sinus syndrome 2, autosomal dominant", "Wildervanck syndrome", "sarcoglycanopathy", "stroke disorder", "manic bipolar affective disorder", "macrocephaly, dysmorphic facies, and psychomotor retardation"]
last_modified_at: 2026-12-01
description: "Sotalol：予測新適応症は洞不全症候群 2 型、常染色体優性 (sick sinus syndrome 2, autosomal dominant) (sick sinus syndrome 2, autosomal dominant)（エビデンスレベル L5）。薬価基準の品目：7 件（現在収載 2 件）"
---

# Sotalol
{: .fs-9 }

エビデンスレベル: **L5** | 予測適応症: **6** 件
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

## Sotalol: 洞不全症候群 2 型、常染色体優性 (sick sinus syndrome 2, autosomal dominant) (sick sinus syndrome 2, autosomal dominant)
{: .text-alpha }

## 一言要約

ソタロールは β 遮断作用とカリウムチャネル（IKr）遮断作用を併せ持つ抗不整脈薬で、元々は不整脈の治療に使われていました。
TxGNN モデルの予測上位は洞不全症候群 2 型（常染色体優性）ですが、機序的には妥当性が低く、むしろ安全性上の懸念があります。そのため本レポートでは、臨床試験と文献が存在する**脳卒中 (stroke disorder)** も併せて評価しました。
脳卒中については **1 件の臨床試験**と **20 編の文献**がありますが、いずれも心房細動の治療に関するもので、ソタロールが脳卒中そのものを減らすという直接的な証拠はありません。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 生命に危険のある再発性不整脈（心室頻拍、心室細動）で他の抗不整脈薬が無効か、又は使用できない場合 |
| 予測新規適応症 | 洞不全症候群 2 型、常染色体優性 (sick sinus syndrome 2, autosomal dominant) (sick sinus syndrome 2, autosomal dominant) |
| TxGNN 予測スコア | 0.9976 |
| エビデンスレベル | L5（予測順位 1 位）／L4（脳卒中） |
| 日本市販状況 | 販売中（有効な承認 2 件／全 7 件） |
| 承認番号数 | 7 件（有効 2 件） |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201n-sotalol-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／日本の承認情報に適応症の記載なし」でした。訂正：添付文書（ソタロール塩酸塩錠40mg「TE」）の効能又は効果は「生命に危険のある再発性不整脈（心室頻拍、心室細動）で他の抗不整脈薬が無効か、又は使用できない場合」です。元の記載「日本の承認情報に適応症の記載なし」は本サイトのデータ（医薬品マスター）に適応症の欄がないために書かれたもので、添付文書の効能・効果ではありません（2026-12-01 確認）。出典：[添付文書（効能又は効果）：ソタロール塩酸塩錠40mg「TE」 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00070036、2025年10月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00070036)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201n-sotalol-1 -->

## この予測が妥当である理由

米国 FDA が承認した Sotalol の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「ソタロールは、β-アドレナリン受容体遮断作用(Vaughan Williams分類クラスII)及び心筋活動電位持続時間延長作用(Vaughan Williams分類クラスIII)の両方の抗不整脈特性を有する。ソタロールの2つの異性体は同様のクラスIII抗不整脈作用を有するが、β遮断活性のほぼすべてはl体が担っている。」英語原文："Sotalol has both beta-adrenoreceptor blocking (Vaughan Williams Class II) and cardiac action potential duration prolongation (Vaughan Williams Class III) antiarrhythmic properties. The two isomers of sotalol have similar Class III antiarrhythmic effects, while the l-isomer is responsible for virtually all of the beta-blocking activity."（[DailyMed: Betapace (sotalol hydrochloride) prescribing information, Legacy Pharma USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a6a7702f-36c9-45db-b640-453dc324baee)、版 2024-12-16、参照日 2026-11-19）。既知の情報によると、ソタロールは非選択的 β 遮断作用とクラス III（IKr カリウムチャネル遮断）作用を併せ持つ抗不整脈薬です。

予測順位 1 位の洞不全症候群 2 型は、HCN4 に関連する洞結節のチャネル異常症です。ソタロールの徐拍化作用・陰性変時作用は洞結節機能をさらに悪化させるおそれがあります。したがってこの予測は薬理学的に妥当とは言えず、むしろ禁忌に近い関係と考えられます。

脳卒中については、心房細動のリズムコントロールを介した間接的な関連があります。心房細動は心原性脳塞栓の主要な危険因子だからです。ただし、ソタロール自体が脳卒中の発症を減らしたという証拠は示されていません。

その他の予測（Wildervanck 症候群、サルコグリカン異常症、双極性障害の躁状態、大頭症を伴う顔貌異常と精神運動発達遅滞、旧称の虚血性脳卒中感受性）には、機序的な裏付けも臨床的な裏付けもありません。モデルのスコアのみに基づく予測です。

## 臨床試験エビデンス

脳卒中 (stroke disorder) について、関連する臨床試験は 1 件です。

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT00007605](https://clinicaltrials.gov/study/NCT00007605) | Phase 3 | 完了 | 706 | 心房細動における洞調律維持を目的とした抗不整脈療法（アミオダロンとソタロール）の安全性と有効性を検討。主要評価項目はリズム維持で、脳卒中アウトカムではない |

他の予測疾患については、現在、関連する臨床試験の登録はありません。

## 文献エビデンス

脳卒中 (stroke disorder) に関連する文献のうち、主要なものを示します。大半は心房細動に関するレビューで、ソタロールが脳卒中を予防するという直接の証拠ではありません。

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [37485722](https://pubmed.ncbi.nlm.nih.gov/37485722/) | 2023 | Cohort | Circ Arrhythm Electrophysiol | 抗不整脈薬未使用の退役軍人の心房細動で、ドロネダロンとソタロールの有効性・安全性を後ろ向きに比較 |
| [29954667](https://pubmed.ncbi.nlm.nih.gov/29954667/) | 2019 | 不明 | Int J Cardiol | 先天性心疾患の成人におけるソタロールの有効性と有害事象（催不整脈作用に注意） |
| [1281807](https://pubmed.ncbi.nlm.nih.gov/1281807/) | 1992 | Cohort | Int J Cardiol | 複雑な心室性不整脈でソタロールにより心室期外収縮が中央値 76% 減少 |
| [38011245](https://pubmed.ncbi.nlm.nih.gov/38011245/) | 2023 | Review | Circulation | 肥大型心筋症に伴う心房細動の最新管理。脳卒中リスクと治療の進歩を概説 |
| [37777295](https://pubmed.ncbi.nlm.nih.gov/37777295/) | 2023 | ガイドライン解説 | Am J Cardiol | 心房細動ガイドラインにおける抗不整脈薬の選択と催不整脈リスクの最小化 |
| [25430048](https://pubmed.ncbi.nlm.nih.gov/25430048/) | 2014 | Review | BMJ Clin Evid | 急性発症の心房細動。脳卒中や心不全のリスクを増加させる |
| [37676022](https://pubmed.ncbi.nlm.nih.gov/37676022/) | 2024 | Review | J Cardiovasc Electrophysiol | 心室期外収縮誘発性心筋症における抗不整脈薬の適応 |

双極性障害の躁状態については、文献 2 編（[39179332](https://pubmed.ncbi.nlm.nih.gov/39179332/)、[32124390](https://pubmed.ncbi.nlm.nih.gov/32124390/)）が見つかりました。いずれも β 遮断薬と抗精神病薬の併用による QT 延長・torsades de pointes のリスクを扱っており、有効性を支持する証拠ではなく安全性上の懸念です。

<!-- review:begin jp-lic-20261106-sotalol-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「現在、日本で有効な承認はなく、7 件すべてが取消となっています。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-sotalol-1 -->

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622878601 | ソタロール塩酸塩錠８０ｍｇ「ＴＥ」 | 有効 |
| 610421340 | ソタコール錠８０ｍｇ | 薬価削除（2026-03-31） |
| 622981400 | ソタロール塩酸塩８０ｍｇ錠 | 薬価削除（2026-03-31） |
| 670421340 | ソタコール錠８０ｍｇ（選） | 薬価削除（2026-03-31） |
| 622878501 | ソタロール塩酸塩錠４０ｍｇ「ＴＥ」 | 有効 |

上表はデータ上の 7 件のうち 5 件です。

<!-- licenses:end -->

<!-- review:begin jp-lf-20261225-sotalol-1 -->

## 日本の収載品目の事実サマリー

この表は、本レポートで使用している医薬品マスター（薬価基準収載品目）のデータからプログラムが集計したものです。Sotalol のデータには医薬品コードが 7 件あり、うち有効が 2 件、薬価基準から削除済みが 5 件です。表の件数は有効な収載品目のみを数えています。「項目」欄の文字は医薬品マスターの原文のままで、書き換えていません。

| 区分 | 項目（医薬品マスターの原文） | 収載品目数（有効） |
|------|------|------|
| 規格・剤形 | 錠８０ｍｇ「ＴＥ」 | 1 |
| 規格・剤形 | 錠４０ｍｇ「ＴＥ」 | 1 |
| 単剤／配合剤 | 単剤 | 2 |

出典：医薬品マスター（薬価基準収載品目）。本レポートで使用しているデータの有効な収載品目 2 件を集計。データが更新されるたびにプログラムが集計し直します。参照日：2026-12-25

<!-- review:end jp-lf-20261225-sotalol-1 -->

## 安全性に関する考慮事項

- **禁忌となりうる疾患（知識グラフ上の情報。添付文書の記載ではありません）**：QT 延長症候群（先天性を含む）、torsades de pointes、気管支喘息（内因性・アレルギー性）、気管支疾患、低カリウム血症、糖尿病・糖尿病性ケトアシドーシス、低血圧、腎機能障害、房室ブロック、洞不全症候群（家族性を含む）、アナフィラキシー。予測順位 1 位の洞不全症候群 2 型は、この禁忌リストと直接重なります。
- **薬物相互作用**：100 件の相互作用が確認されています。重大（Major）なものは次のとおりです。
  - エピネフリン
  - クラリスロマイシン
  - ピコスルファート
  - ポリエチレングリコール（電解質配合）

  中等度（Moderate）にはファモチジン、アトロピン、モルヒネ、ブプロピオン、カナグリフロジン、ダパグリフロジン、シメチジン、クロルプロパミドなどがあります。

添付文書の警告・禁忌の詳細は未取得のため、PMDA の添付文書で確認が必要です。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測順位 1 位の洞不全症候群 2 型は、ソタロールの徐拍化作用により悪化する可能性があり、安全性上不適切です。脳卒中については心房細動治療を介した間接的な関連しかなく、ソタロール単独で脳卒中を減らす証拠もありません。

<!-- review:begin jp-lic-20261106-sotalol-2 -->

> **確認による訂正（2026-11-06）**：元の記載は「脳卒中については心房細動治療を介した間接的な関連しかなく、ソタロール単独で脳卒中を減らす証拠もありません。さらに日本では現在有効な承認がありません。」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-sotalol-2 -->

**進める場合に必要なもの：**
- PMDA 添付文書の警告・禁忌の取得（安全性スクリーニングに必須）
- DrugBank からの作用機序（MOA）データの取得
- 脳卒中予防を主要評価項目とした、ソタロールと他の抗不整脈薬の比較データ
- 日本での販売状況と供給可能性の確認
- 洞不全症候群 2 型の予測は、禁忌との重複を踏まえて除外を検討

<!-- review:begin jp-lic-20261106-sotalol-3 -->

> **確認による訂正（2026-11-06）**：元の記載は「日本での販売状況（承認取消の経緯）と供給可能性の確認」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-sotalol-3 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「現在、日本で有効な承認はなく、7 件すべてが取消となっています」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「さらに日本では現在有効な承認がありません」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-06 | 削除：「承認取消の経緯」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Betapace (sotalol hydrochloride) prescribing information, Legacy Pharma USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a6a7702f-36c9-45db-b640-453dc324baee) |
| 2026-12-01 | クイック概要「既存適応症」：日本の承認情報に適応症の記載なし→生命に危険のある再発性不整脈（心室頻拍、心室細動）で他の抗不整脈薬が無効か、又は使用できな… | 訂正 | [添付文書（効能又は効果）：ソタロール塩酸塩錠40mg「TE」 他（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00070036、2025年10月 改訂（第3版））](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00070036)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-25 | 日本の収載品目の事実サマリー（有効な収載品目 2 件を集計） | 出典付きの節を追加 | [医薬品マスター（薬価基準収載品目）](https://www.iryohoken.go.jp/shinryohoshu/downloadMenu/) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：ソタコール

**販売名（規格別）**：ソタコール錠40mg、ソタコール錠80mg、ソタロール塩酸塩80mg錠、ソタロール塩酸塩錠40mg、ソタロール塩酸塩錠80mg
<!-- brand-names:end -->

