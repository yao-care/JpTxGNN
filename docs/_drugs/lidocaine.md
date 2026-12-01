---
layout: default
title: Lidocaine
parent: モデル予測のみ
nav_order: 187
evidence_level: L5
indication_count: 10
monitor_inn: "Lidocaine"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "papillary conjunctivitis", "rosacea conjunctivitis", "exposure keratitis", "atopic conjunctivitis", "conjunctival disorder", "nephrotic syndrome", "non-human animal disease", "tinea corporis", "sporadic idiopathic steroid-resistant nephrotic syndrome"]
last_modified_at: 2026-12-01
description: "Lidocaine：予測新適応症は点状表層角結膜炎 (punctate epithelial keratoconjunctivitis)（エビデンスレベル L5）。既存適応症：硬膜外・伝達・浸潤・表面麻酔、期外収縮・発作性頻拍など（静注用）、静脈留置針穿刺時などの疼痛緩和（テープ）"
---

# Lidocaine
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

## リドカイン：局所麻酔・抗不整脈から 点状表層角結膜炎 へ
{: .text-alpha }

## 一言要約

リドカインは、局所麻酔薬・表面麻酔薬、抗不整脈薬、ナトリウムチャネル遮断薬として日本で広く使われてきた薬です。
TxGNN モデルは**点状表層角結膜炎 (punctate epithelial keratoconjunctivitis)** に有効である可能性を予測していますが、この疾患を直接調べた臨床試験・文献は、今回まとめたデータには **0 件** でした。
現時点の根拠はモデル予測のみ（エビデンスレベル L5）です。

---

## クイック概要

| 項目 | 内容 |
|------|------|
| 既存適応症 | 注射液：硬膜外麻酔、伝達麻酔、浸潤麻酔、表面麻酔など／静注用：心室性・上室性の期外収縮、発作性頻拍、急性心筋梗塞時及び手術に伴う心室性不整脈の予防／ゼリー・ビスカス・スプレー・点眼液：表面麻酔／テープ：静脈留置針穿刺時などの疼痛緩和 |
| 予測新規適応症 | 点状表層角結膜炎 (punctate epithelial keratoconjunctivitis) |
| TxGNN 予測スコア | 0.9999 |
| エビデンスレベル | L5 |
| 日本市販状況 | 販売中（有効な承認 23 件以上） |
| 承認番号数 | 25 件以上 |
| 推奨決定 | Hold |

<!-- review:begin jp-lic-20261201o-lidocaine-1 -->

> **確認による訂正（2026-12-01）**：元の記載は「既存適応症／表面麻酔薬、抗不整脈薬、ナトリウムチャネル遮断薬（局所麻酔薬としての記載もあり）」でした。訂正：添付文書（キシロカイン注ポリアンプ0.5％、静注用キシロカイン2％、キシロカインゼリー2％ほか）の効能・効果は「注射液：硬膜外麻酔、伝達麻酔、浸潤麻酔、表面麻酔など／静注用：心室性・上室性の期外収縮、発作性頻拍、急性心筋梗塞時及び手術に伴う心室性不整脈の予防／ゼリー・ビスカス・スプレー・点眼液：表面麻酔／テープ：静脈留置針穿刺時などの疼痛緩和」です。「表面麻酔薬、抗不整脈薬、ナトリウムチャネル遮断薬（局所麻酔薬としての記載もあり）」は効能・効果ではなく薬効分類の名称（KEGG の薬効分類）です（2026-12-01 確認）。出典：[添付文書（効能または効果）：キシロカイン注ポリアンプ0.5％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00055052）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00055052)；[添付文書（効能または効果）：静注用キシロカイン2％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00052270）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00052270)；[添付文書（効能または効果）：キシロカインゼリー2％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00051594）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00051594)；[添付文書（効能または効果）：キシロカインビスカス2％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00051593）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00051593)；[添付文書（効能または効果）：キシロカインポンプスプレー8％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00051596）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00051596)；[添付文書（効能または効果）：キシロカイン点眼液4％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00051595）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00051595)；[添付文書（効能または効果）：ペンレステープ18mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00055660）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00055660)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html)。

<!-- review:end jp-lic-20261201o-lidocaine-1 -->

---

## この予測が妥当である理由

米国 FDA が承認した Lidocaine の添付文書（Prescribing Information）の「Mechanism of Action」の項によると（非公式訳）、「リドカイン塩酸塩は、拡張期における心室の電気刺激閾値を上昇させることにより抗不整脈作用を発揮する。通常の治療用量では、リドカイン塩酸塩は心筋収縮力、体動脈圧又は絶対不応期に変化をもたらさない。」英語原文："Lidocaine hydrochloride exerts an antiarrhythmic effect by increasing the electrical stimulation threshold of the ventricle during diastole. In usual therapeutic doses, lidocaine hydrochloride produces no change in myocardial contractility, in systemic arterial pressure, or in absolute refractory period."（[DailyMed: Lidocaine Hydrochloride And Dextrose (lidocaine hydrochloride) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f21512ea-c7c3-4766-b976-b2c0b5616bf0)、版 2026-02-20、参照日 2026-11-19）。既知の情報によると、リドカインはナトリウムチャネル遮断薬に分類され、局所麻酔と抗不整脈の用途で有効性が確立しています。

点状表層角結膜炎に対しては、電位依存性ナトリウムチャネルの遮断により、角膜・結膜の痛覚神経の信号伝達が弱まる可能性があります。ただしこれは症状の緩和にとどまり、病態そのものを改善する根拠はありません。この疾患に関する臨床試験も文献もなく、支持材料は TxGNN の予測だけです。

参考として、他の予測疾患の中には、ナトリウムチャネル遮断との関連が理論上考えられるものがあります。

- **乳頭性結膜炎**：感覚神経が関わる眼表面の炎症を抑える可能性がありますが、裏付けはモデル予測のみです。
- **アトピー性結膜炎**：前臨床研究で、感覚神経と杯細胞の関連が抗原の通過を促すことが示されています。リドカインの神経遮断が有効かもしれませんが、未検証です。
- **結膜疾患**：結膜手術（翼状片切除など）での麻酔効果は示されていますが、疾患の治療効果ではありません。

---

## 臨床試験エビデンス

予測第 1 位の点状表層角結膜炎に関する臨床試験の登録は、現在ありません。

参考までに、結膜疾患（予測第 6 位）に関連する試験を示します。いずれも点状表層角結膜炎を直接調べたものではありません。

| 試験番号 | フェーズ | 状態 | 被験者数 | 主な知見 |
|---------|--------|------|----------|---------|
| [NCT05978687](https://clinicaltrials.gov/study/NCT05978687) | Phase 4 | 完了 | 41 | 翼状片切除における、リドカイン点眼ゲルと結膜下キシロカイン注射の比較。評価項目は手術時の麻酔で、疾患治療ではない |
| [NCT01350024](https://clinicaltrials.gov/study/NCT01350024) | 該当なし | 完了 | 34 | 眼瞼下垂手術における 2 種類の局所麻酔法の術後疼痛の比較。結膜疾患ではなく、麻酔機序の裏付けのみ |

---

## 文献エビデンス

点状表層角結膜炎に関する文献は、現在ありません。

参考として、結膜疾患（予測第 6 位）に関連する主な文献を示します。いずれも点状表層角結膜炎を直接調べたものではありません。

| PMID | 年 | タイプ | ジャーナル | 主な知見 |
|------|-----|------|------|---------|
| [18989343](https://pubmed.ncbi.nlm.nih.gov/18989343/) | 2009 | RCT | Eye (Lond) | 初発翼状片手術で、リドカイン 2% ゲルとテトラカイン 1% 点眼の麻酔効果を比較 |
| [29135709](https://pubmed.ncbi.nlm.nih.gov/29135709/) | 2018 | パイロット研究 | Cornea | 翼状片手術で、結膜下注射と 2%・5% リドカインゲルの麻酔効果を比較 |
| [15799734](https://pubmed.ncbi.nlm.nih.gov/15799734/) | 2005 | 臨床研究 | Acta Ophthalmol Scand | 翼状片手術における 2% リドカインゲルの有効性を検討 |
| [16954710](https://pubmed.ncbi.nlm.nih.gov/16954710/) | 2006 | 臨床研究 | Ophthalmologica | 翼状片手術後の疼痛に対する粘稠リドカインの効果を検討 |
| [37819721](https://pubmed.ncbi.nlm.nih.gov/37819721/) | 2023 | 動物研究 | JCI Insight | 神経と杯細胞の関連がアレルギー性結膜炎で抗原の急速な通過を促す |
| [8039024](https://pubmed.ncbi.nlm.nih.gov/8039024/) | 1994 | コホート | Clin Exp Allergy | 鼻の局所麻酔が、鼻アレルゲン負荷後の涙液分泌に与える影響 |
| [33361408](https://pubmed.ncbi.nlm.nih.gov/33361408/) | 2021 | コホート | J Neurol Neurosurg Psychiatry | SUNCT/SUNA（結膜充血を伴う頭痛症候群）の薬物治療の前向き研究 |

---

## 日本市販情報

日本でリドカインの単剤として有効な承認が、少なくとも 20 件あります（一覧は一部のみの可能性があります）。以下は主なものです。

<!-- licenses:begin -->

| 医薬品コード | 医薬品名・規格名 | 状態 |
|------|------|------|
| 641210093 | キシロカイン注射液０．５％ | 有効 |
| 621395101 | リドカインポンプスプレー８％「日新」 | 有効 |
| 620003539 | キシロカインビスカス２％ | 有効 |
| 622770600 | リドカイン（１８ｍｇ）３０．５ｍｍ×５０．０ｍｍ貼付剤 | 薬価削除（2026-03-31） |
| 621537304 | リドカイン塩酸塩注射液２％「ＶＴＲＳ」 ５ｍＬ | 有効 |

データには承認の一部のみが含まれています。上表はそのうち 5 件です。

<!-- licenses:end -->

---

## 安全性に関する考慮事項

- **禁忌**：高血圧、肝不全、てんかん、腎疾患、肝疾患、肝硬変、副腎皮質機能不全、甲状腺機能低下症、開放隅角緑内障、精神疾患など多数の疾患との禁忌関係が挙げられています。これは添付文書の記載ではないため、実際の禁忌は添付文書で確認が必要です。
- **薬物相互作用**：合計 100 件の相互作用が確認されています。主なものは次のとおりです。
  - **重大 (Major)**：ブプロピオン
  - **中等度 (Moderate)**：アプレピタント、シメチジン、リポソーム型モルヒネ、オベチコール酸、ポリエチレングリコール（3350・電解質配合）、ピコスルファート、硫酸ナトリウム
- **文献から得られた安全性の知見**：
  - 外用リドカインなど複数薬剤の併用で、メトヘモグロビン血症を起こした小児症例の報告があります。
  - 静脈内リドカインでは、神経精神系および心血管系の副作用が高頻度で報告されています。
  - 局所麻酔薬は瞬目反射と角膜上皮の治癒を妨げるため、露出性角膜炎などでは悪化の恐れがあります。

---

## 結論と次のステップ

**決定：Hold**

**理由：**
点状表層角結膜炎を直接調べた臨床試験・文献がなく、根拠は TxGNN の予測のみ（L5）です。リドカインの作用は症状緩和にとどまると考えられ、疾患そのものを改善する根拠はありません。眼表面への局所麻酔薬の使用は、角膜上皮の治癒を妨げる懸念もあります。

**進める場合に必要なもの：**
- 点状表層角結膜炎での有効性を検討する前臨床・臨床研究
- 詳細な作用機序データ（MOA）
- 添付文書にもとづく警告・禁忌の確認
- 眼科用剤形（点眼など）と投与経路の適合性評価
- 眼表面への繰り返し投与における安全性評価

<!-- review:begin log -->

## 確認記録

以下はこのページの確認記録です。内容は医薬品マスター（薬価基準収載品目）の収載情報と照合しました。訂正は基本的な事実の記載に限り、モデルの予測、エビデンスレベル、結論は書き換えていません。作用機序データがないとする記述は、引用した公式の添付文書またはデータベースの抜粋（非公式訳つき）に置き換えました。

| 確認日 | 項目 | 対応 | 出典 |
|------|------|------|------|
| 2026-11-19 | 「作用機序データはありません」の記述を米国添付文書の抜粋に置き換え | 作用機序データがないとする記述を、出典付きの抜粋に置き換え | [DailyMed: Lidocaine Hydrochloride And Dextrose (lidocaine hydrochloride) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f21512ea-c7c3-4766-b976-b2c0b5616bf0) |
| 2026-12-01 | クイック概要「既存適応症」：表面麻酔薬、抗不整脈薬、ナトリウムチャネル遮断薬（局所麻酔薬としての記載もあり）→注射液：硬膜外麻酔、伝達麻酔、浸潤麻酔、表面麻酔など／静注用：心室性・上室性の期… | 訂正 | [添付文書（効能または効果）：キシロカイン注ポリアンプ0.5％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00055052）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00055052)；[添付文書（効能または効果）：静注用キシロカイン2％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00052270）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00052270)；[添付文書（効能または効果）：キシロカインゼリー2％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00051594）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00051594)；[添付文書（効能または効果）：キシロカインビスカス2％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00051593）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00051593)；[添付文書（効能または効果）：キシロカインポンプスプレー8％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00051596）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00051596)；[添付文書（効能または効果）：キシロカイン点眼液4％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00051595）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00051595)；[添付文書（効能または効果）：ペンレステープ18mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00055660）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00055660)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |
| 2026-12-01 | ページ説明（description）の既存適応症：表面麻酔薬、抗不整脈薬、ナトリウムチャネル遮断薬（局所麻酔薬としての記載もあり）→硬膜外・伝達・浸潤・表面麻酔、期外収縮・発作性頻拍など（静注用）、静脈留置針穿刺… | 訂正 | [添付文書（効能または効果）：キシロカイン注ポリアンプ0.5％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00055052）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00055052)；[添付文書（効能または効果）：静注用キシロカイン2％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00052270）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00052270)；[添付文書（効能または効果）：キシロカインゼリー2％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00051594）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00051594)；[添付文書（効能または効果）：キシロカインビスカス2％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00051593）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00051593)；[添付文書（効能または効果）：キシロカインポンプスプレー8％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00051596）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00051596)；[添付文書（効能または効果）：キシロカイン点眼液4％（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00051595）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00051595)；[添付文書（効能または効果）：ペンレステープ18mg（KEGG MEDICUS 医療用医薬品情報、JAPIC 添付文書 00055660）](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00055660)；[医薬品マスター（薬価基準収載品目、全件ファイル 2026-11-12）](https://www.hpdx.or.jp/seikyushiharai/tensuhyo/kihonmasta/kihonmasta_04.html) |

<!-- review:end log -->

## 免責事項

本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。
臨床応用の前に臨床的検証が必要です。

---

<!-- brand-names:start -->
## 日本での販売名

同じ成分を含む日本の医薬品です。以下の名称でも検索できます。

**商品名**：キシロカインゼリー、キシロカインビスカス、キシロカインポンプスプレー、ペンレス

**販売名（規格別）**：キシロカイン0.5%筋注用溶解液 3mL、キシロカインゼリー2%、キシロカインビスカス2%、キシロカインポンプスプレー8%、キシロカインポンプスプレー8%(OA1/3顎)、キシロカインポンプスプレー8%(OA1〜2歯)、キシロカイン注シリンジ0.5% 10mL、キシロカイン注シリンジ1% 10mL、キシロカイン注ポリアンプ0.5% 10mL、キシロカイン注ポリアンプ0.5% 5mL、キシロカイン注ポリアンプ1% 10mL、キシロカイン注ポリアンプ1% 5mL、キシロカイン注ポリアンプ2% 10mL、キシロカイン注ポリアンプ2% 5mL、キシロカイン注射液0.5%、キシロカイン注射液1%、キシロカイン注射液2%、キシロカイン注射液エピレナミン1:100,000含有、キシロカイン注射液エピレナミン(1:100,000)含有、キシロカイン注射液エピレナミン(1:80,000)含有、キシロカイン液、キシロカイン点眼液4%、ペンレステープ18mg 30.5mm×50.0mm、リドカイン(18mg)30.5mm×50.0mm貼付剤、リドカインテープ18mg 30.5mm×50.0mm、リドカインポンプスプレー8%、リドカイン塩酸塩ゼリー2%、リドカイン塩酸塩ビスカス2%、リドカイン塩酸塩注0.5% 10mL、リドカイン塩酸塩注0.5% 5mL、リドカイン塩酸塩注1% 10mL、リドカイン塩酸塩注1% 5mL、リドカイン塩酸塩注2% 10mL、リドカイン塩酸塩注2% 5mL、リドカイン塩酸塩注射液0.5% 10mL、リドカイン塩酸塩注射液0.5% 5mL、リドカイン塩酸塩注射液1% 10mL、リドカイン塩酸塩注射液1% 5mL、リドカイン塩酸塩注射液2% 10mL、リドカイン塩酸塩注射液2% 5mL、リドカイン注0.5%、リドカイン注1%、リドカイン注2%、リドカイン注射液 0.5%、リドカイン注射液 0.5%3mL、リドカイン注射液 1%、リドカイン注射液 10%10mL、リドカイン注射液 2%、リドカイン注射液 2%5mL、リドカイン点滴静注液1% 200mL、リドカイン静注液2% 5mL、リドカイン静注用2%シリンジ 5mL

**配合剤（この成分を含む）**：ネイサート坐剤、ネリザ坐剤、ネリザ軟膏、歯科用キシロカインカートリッジ 1.8mL
<!-- brand-names:end -->

