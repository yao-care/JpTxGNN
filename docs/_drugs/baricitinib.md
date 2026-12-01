---
layout: default
title: Baricitinib
parent: モデル予測のみ
nav_order: 38
evidence_level: L5
indication_count: 2
monitor_inn: "Baricitinib"
predicted_indications: ["colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachydactyly-syndactyly syndrome"]
last_modified_at: 2026-11-24
description: "Baricitinib：予測新適応症はコロボーマ性小眼球症-根性肢異形成症候群 (colobomatous microphthalmia-rhizomelic dysplasi…（エビデンスレベル L5）。既存適応症：関節リウマチ"
---

# Baricitinib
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

## バリシチニブ：関節リウマチからコロボーマ性小眼球症-根性肢異形成症候群（予測）へ
{: .text-alpha }

## 一言要約

バリシチニブは JAK1/JAK2 を選択的に阻害する薬で、元々は関節リウマチの治療に使用されていました。
TxGNN モデルは **コロボーマ性小眼球症-根性肢異形成症候群 (colobomatous microphthalmia-rhizomelic dysplasia syndrome)** に有効である可能性を予測していますが、関連する臨床試験や文献は **現時点で 0 件** で、モデル予測のみの段階です。

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 関節リウマチ |
| 予測新規適応症 | コロボーマ性小眼球症-根性肢異形成症候群 (colobomatous microphthalmia-rhizomelic dysplasia syndrome) |
| TxGNN 予測スコア | 0.9994 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 4 件／全 4 件） |
| 承認番号数 | 4 件（有効 4 件） |
| 推奨決定 | Hold |

なお、2 番目の予測候補は **合指趾症を伴う短指症症候群 (brachydactyly-syndactyly syndrome)**（スコア 0.9994）で、こちらも L5・Hold です。

## この予測が妥当である理由

米国 FDA が承認した Baricitinib の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「バリシチニブはヤヌスキナーゼ（JAK）阻害薬である。JAKは細胞内酵素であり、細胞膜上のサイトカイン又は成長因子と受容体との相互作用から生じるシグナルを伝達し、造血及び免疫細胞機能の細胞プロセスに影響を及ぼす。」英語原文："Baricitinib is a Janus kinase (JAK) inhibitor. JAKs are intracellular enzymes which transmit signals arising from cytokine or growth factor-receptor interactions on the cellular membrane to influence cellular processes of hematopoiesis and immune cell function."（[DailyMed: Olumiant (baricitinib) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=866e9f35-9035-4581-a4b1-75a621ab55cf)、版 2026-10-09、参照日 2026-11-19）。既知の情報では、バリシチニブは JAK1/JAK2 阻害薬であり、関節リウマチでの有効性が知られています。ただし、今回まとめたデータでは、この薬の作用経路と予測された希少な発生異常症候群を結ぶ根拠は確認できていません。

関節リウマチは自己免疫性の炎症性疾患です。一方、予測された疾患は先天性の発生異常で、病態の性質が大きく異なります。既存適応症との類似性は評価できていません。

TxGNN のスコアは高い値ですが、これは計算上の予測にすぎません。臨床試験や文献による裏付けはなく、妥当性は現時点で示されていません。

## 日本市販情報

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 622964801 | オルミエント錠１ｍｇ | 有効 |
| 622573701 | オルミエント錠４ｍｇ | 有効 |
| 622573801 | オルミエント錠２ｍｇ | 有効 |

上表はデータ上の 4 件のうち 3 件です。

<!-- licenses:end -->

## 安全性に関する考慮事項

- **薬物相互作用**（DDI 照会で 100 件を確認。主なものを記載）：
  - **Major**：ヒドロコルチゾン、トリアムシノロン（眼科用を含む）、ベタメタゾン、ブデソニド、デキサメタゾン、プレドニゾロン、プレドニゾン（いずれもコルチコステロイド）、デフェリプロン、イブリツモマブ チウキセタン、イオベングアン (I-131)、トシツモマブ (I-131)
  - **Moderate**：モルヒネ（リポソーム製剤を含む）、アセチルサリチル酸、ニチシノン、アヘン
  - **Minor**：酢酸亜鉛、グルコン酸亜鉛、硫酸亜鉛

その他の警告・禁忌については添付文書を参照してください。

## 結論と次のステップ

**決定：Hold**

**理由：**
予測はTxGNNモデル（深層学習）のみに基づき、臨床試験・文献がなく（L5）、作用機序と疾患を結ぶ根拠もありません。スコアはモデルが学習した関連疾患間の類似性を反映している可能性があり、生物学的な根拠ではありません。日本での件数と状態はクイック概要と日本市販情報の表にあります。添付文書の安全性情報は未取得のため、現時点で次の段階には進めません。

<!-- review:begin jp-lic-20261201s-baricitinib-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「日本では4件の承認がいずれも有効で販売されていますが、添付文書の安全性情報は未取得のため、現時点で次の段階には進めません。」でした。訂正：承認の件数や状態を書き込んだ記載は、医薬品マスター（薬価基準収載品目）の毎週の更新で変わるため、件数・状態を書かない形に改めました（2026-12-01 確認）。最新の件数と状態はクイック概要と日本市販情報の表にあります。出典：[医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201s-baricitinib-1 -->

**進める場合に必要なもの：**
- 添付文書（PMDA）から警告・禁忌情報を取得する
- DrugBank から作用機序（MOA）データを取得し、JAK-STAT 経路と予測疾患の関連を検討する
- 予測疾患の病態に関する前臨床・機序研究、症例報告を調査する
- 投与経路の適合性（経口剤での適用可否）を確認する

<!-- review:begin jp-lic-20261106-baricitinib-1 -->

> **確認による訂正（2026-11-06）**：元の記載は「投与経路の適合性（経口剤での適用可否）を確認する／日本での承認取消の経緯と現在の供給状況を確認する」でした。削除：国内未承認・未収載、または承認が取り消されたという記載が、医薬品マスター（薬価基準収載品目）の収載情報と一致しませんでした（2026-11-06）。最新の件数はクイック概要と日本市販情報にあります。出典：[医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/)。

<!-- review:end jp-lic-20261106-baricitinib-1 -->

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-06 | 削除：「日本での承認取消の経緯と現在の供給状況を確認する」 | 訂正（2026-11-24 改訂、旧版は記録に保存） | [医薬品マスター ダウンロードページ](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)；[医薬品医療機器総合機構（PMDA）](https://www.pmda.go.jp/) |
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Olumiant (baricitinib) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=866e9f35-9035-4581-a4b1-75a621ab55cf) |
| 2026-12-01 | 「日本では4件の承認がいずれも有効で販売されていますが、添付文書の安全性情報は…」→日本での件数と状態はクイック概要と日本市販情報の表にあります。添付文書の安全性情報は未取得のため… | 訂正 | [医薬品マスター（薬価基準収載品目、全件ファイル）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：オルミエント

**販売名（規格別）**：オルミエント錠1mg、オルミエント錠2mg、オルミエント錠4mg
<!-- brand-names:end -->

