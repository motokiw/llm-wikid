---
title: "Zero-Determinant (ZD) Strategy"
tldr: "反復囚人のジレンマで、相手の戦略に依存せず一方的に得点関係を支配できる戦略族。Press & Dyson 2012 で発見。Axelrod 期の IPD 理論を根本から拡張した。割引因子・観測エラー・N人ネットワークへの拡張も Ichinose 系 (2018-2020) と Cheng-Li 2024 で確立。"
date_created: 2026-05-26
date_modified: 2026-05-28
type: concept
tags: [game-theory, evolutionary-game, ipd]
sources: ["[[press-dyson-2012-zd-strategies]]", "[[stewart-plotkin-2013-extortion-to-generosity]]", "[[zd-note-2019-mathematical-derivation]]", "[[mamiya-ichinose-2019-zd-observation-errors]]", "[[mamiya-2020-zd-discount-factor-note]]", "[[ichinose-2020-zd-discount-factor-qiita]]", "[[ichinose-et-al-2020-zd-comprehensive-summary]]", "[[cheng-li-2024-zd-networked-repeated-games]]"]
explored: false
confidence: high
---

# Zero-Determinant (ZD) Strategy

## 一行定義

反復囚人のジレンマ ([[iterated-prisoners-dilemma|IPD]]) において、プレイヤー X が memory-one 戦略 p を特定の代数的条件を満たすように選ぶことで、相手 Y の戦略 q とは無関係に、両者の期待得点間に固定的な線形関係 αsX + βsY + γ = 0 を強制できる戦略族。発見者 [[press-dyson-2012-zd-strategies|Press & Dyson]] が 2012年に PNAS で命名・証明した。

## 主要派生戦略

- **Equalizer strategy**: Y のスコアを X の手で任意の値 (P ≤ sY ≤ R) に固定する。
- **Extortionate ZD strategy**: X と Y のスコア比を X 有利に固定する (例: X が +5、Y が +1 の比率)。Y の進化的最適応答は「服従して X の搾取を受け入れる」になる。
- **Generous ZD strategy** ([[stewart-plotkin-2013-extortion-to-generosity|Stewart & Plotkin 2013]], Hilbe et al. 2013 で発見): extortion の鏡像。X が Y より少なく得るが、population 全体の協力を引き出す。長期進化では generous ZD が extortionate ZD を駆逐する。Tit-for-Tat と Generous Tit-for-Tat は generous ZD の境界に位置する。

## 理論的位置づけ

ZD の発見以前、[[axelrod-robert|Axelrod]] 1980/1984 のトーナメント以降の文献は、IPD の戦略空間を「相互的戦略 ([[tit-for-tat|TFT]]、Win-Stay-Lose-Shift、GRIM 等)」と「無条件戦略 (AllC, AllD)」の組み合わせとして扱っていた。Press-Dyson はこれが戦略空間の真部分集合に過ぎないことを示し、「相手の戦略を完全に無視して自分の都合で得点関係を決める」というクラスが存在することを示した。これは進化的ゲーム理論の根本的拡張。

## Counter-arguments

- ZD 戦略の「存在」は代数的事実だが、その「進化的安定性」は別問題。Hilbe-Nowak-Sigmund 2013 は extortion ZD が population dynamics で淘汰されると示した。
- 認知的アクセシビリティ: 人間や動物のプレイヤーが ZD 領域に自分の戦略を置けるかは未検証。代数的存在と行動的到達は別。

## 主要派生戦略 (拡張)

### Equalizer / Extortioner / Generous (再掲・整理)

- **[[equalizer-strategy|Equalizer strategy]]**: Y のスコアを X の手で任意の値 (P ≤ s_Y ≤ R) に固定する。具体例: (T, R, P, S) = (1.5, 1, 0, -0.5) で **p = (2/3, 1/3, 2/3, 1/3)** は相手の利得を s_Y = 0.5 に固定。観測エラー下でも存在するがコントロール能力は低下 ([[mamiya-ichinose-2019-zd-observation-errors]])。
- **[[extortioner-strategy|Extortionate ZD strategy]]**: X と Y のスコア比を X 有利に固定する (例: X が +5、Y が +1)。Y の最適応答は「服従して X の搾取を受け入れる」。**観測エラー下では dominant extortion は消失し、より弱い contingent extortion のみ存在** ([[mamiya-ichinose-2019-zd-observation-errors]])。
- **[[generous-zd-strategy|Generous ZD strategy]]** ([[stewart-plotkin-2013-extortion-to-generosity|Stewart & Plotkin 2013]], Hilbe et al. 2013 で発見): extortion の鏡像。X が Y より少なく得るが、population 全体の協力を引き出す。長期進化では generous ZD が extortionate ZD を駆逐する。Tit-for-Tat と Generous Tit-for-Tat は generous ZD の境界に位置する。

### 線形利得関係を強いる戦略の完全分類

[[mamiya-ichinose-2019-zd-observation-errors]] は、観測エラー下を含めて **「自分と相手の利得を線形関係に強いる戦略は ZD 戦略と無条件戦略 ([[unconditional-strategy]]、AllC/AllD/RAND を含む) の2種類のみ」** という分類定理を証明した。これは ZD 戦略空間の代数的閉性を示し、「他にもっと良い線形支配戦略があるかも」という探索余地を closed にする。

## 現実条件下での拡張系譜

Press-Dyson 2012 の原典は **「割引因子なし (δ = 1) + 完全観測」** の単純化条件だった。これは批判の的になりやすかったが、後続研究で全方向に拡張された。

| 設定 | 主要論文 | 主要結果 |
|---|---|---|
| δ = 1 + 完全観測 | [[press-dyson-2012-zd-strategies\|Press & Dyson 2012]] *PNAS* | ZD 戦略の発見、Equalizer / Extortioner |
| δ < 1 + 完全観測 | Ichinose & Masuda 2018 *J. Theor. Biol.* (本 Wiki 解説: [[ichinose-2020-zd-discount-factor-qiita]]) | 割引因子下でも ZD 戦略は存在。Equalizer / Extortioner / Generous の δ-依存存在条件 |
| δ = 1 + 観測エラー | [[mamiya-ichinose-2019-zd-observation-errors\|Mamiya & Ichinose 2019]] *J. Theor. Biol.* | 観測エラー下でも ZD 戦略は存在。**Extortioner は消失**、Equalizer はコントロール能力低下、線形戦略は ZD + 無条件のみ |
| δ < 1 + 観測エラー | Mamiya & Ichinose 2020 bioRxiv (本 Wiki 解説: [[mamiya-2020-zd-discount-factor-note]]) | 両方の摩擦下でも ZD 戦略は存続 (式 26 で閉形式) |
| N 人非対称ネットワーク | [[cheng-li-2024-zd-networked-repeated-games\|Cheng & Li 2024]] *Sci. China Inf. Sci.* | Semi-Tensor Product を用いた N 人 ZD の設計公式と存在条件。Networked Repeated Games への応用 |

包括的日本語解説は [[ichinose-et-al-2020-zd-comprehensive-summary]]。

## 関連研究グループ

- **Press & Dyson** (UT Austin / IAS Princeton): 原典発見グループ
- **Stewart & Plotkin** (UPenn): 進化動学、Generous ZD の発見
- **Hilbe, Nowak, Sigmund 系** (Harvard PED / Vienna): population dynamics、ZD-extortion の進化的不安定性、N 人公共財拡張
- **静岡大学 一ノ瀬研究室** ([[ichinose-genki]], [[mamiya-azumi]], [[miyagawa-hiroki]], [[iwakura-kenshin]]): 割引因子 + 観測エラーの全方向拡張、日本語コミュニティへの普及。経済学・社会心理学側との共同研究を welcoming
- **Cheng / Li (中国系)** ([[daizhan-cheng]], [[changxi-li]], Shandong / CAS / 北京大): Semi-Tensor Product による N 人非対称化、Networked Repeated Games への応用

## Counter-arguments

- ZD 戦略の「存在」は代数的事実だが、その「進化的安定性」は別問題。Hilbe-Nowak-Sigmund 2013 は extortion ZD が population dynamics で淘汰されると示した。
- 認知的アクセシビリティ: 人間や動物のプレイヤーが ZD 領域に自分の戦略を置けるかは未検証。代数的存在と行動的到達は別。**観測エラー下では人間の認知制約と整合する形で extortion が消失する** という新たな観察 ([[mamiya-ichinose-2019-zd-observation-errors]]) もあり、ZD 理論の現実適用範囲は条件依存的に再評価される必要がある。

## Data gaps

- ~~本 Wiki に Press-Dyson 2012 以外の ZD 戦略文献 (Hilbe et al., Stewart & Plotkin, Akin) 未収録。~~ **2026-05-26 部分解消**: [[stewart-plotkin-2013-extortion-to-generosity]] と [[zd-note-2019-mathematical-derivation]] を INGEST。
- ~~割引因子下の ZD 戦略の挙動 (暗黙的ギャップ)~~ **2026-05-28 解消**: [[mamiya-2020-zd-discount-factor-note]] と [[ichinose-2020-zd-discount-factor-qiita]] を INGEST。
- ~~観測エラー下での ZD 戦略の挙動 (暗黙的ギャップ)~~ **2026-05-28 解消**: [[mamiya-ichinose-2019-zd-observation-errors]] を INGEST。
- ~~N 人ゲームへの拡張理論未収録 (Hilbe et al. 2014 等)。~~ **2026-05-28 部分解消**: [[cheng-li-2024-zd-networked-repeated-games]] (STP + N 人 + NRG) を INGEST。Hilbe et al. 2014 PNAS (公共財 ZD) は依然未収録。
- **Hilbe et al. 2013 *PNAS*「Evolution of extortion in iterated prisoner's dilemma games」** 未収録 (extortion の進化的不安定性)。
- **Akin 2015 *Games* 6:175-190「What you gotta know to play good in the Iterated Prisoner's Dilemma」** 未収録 (ZD 戦略の数学的 characterization)。
- **Ichinose & Masuda 2018 *J. Theor. Biol.* 438:61-77** 元論文 PDF 未収録 (本 Wiki 解説のみ存在)。
- **Mamiya & Ichinose 2019 *J. Theor. Biol.* 477:63-76** 元論文 PDF 未収録 (著者本人の Web ノートのみ)。
- **Mamiya & Ichinose 2020 bioRxiv** の査読版掲載先未確認。
- **Ueda & Tanaka 2020 *PLoS One*「Linear algebraic structure of zero-determinant strategies」** 未収録 (Cheng-Li 2024 STP との比較に必要)。
- **Ueda 2022 *J. Phys. Soc. Japan* 91:084801「Necessary and sufficient condition for the existence of zero-determinant strategies」** 未収録。
- [[graser-fujiwara-greve-garcia-vanveelen-repeated-games-partner-choice|Graser et al.]] が partner choice 下の進化を扱うが、ZD 戦略との直接接続は未整理。
- [[motoki-2026-axelrod-ai-pd-tournament-research-idea|Motoki の LLM Axelrod 計画]] に ZD 戦略を組み込む設計は未着手。
- [[motoki-2026-zd-trust-game-research-idea|Motoki の ZD-Trust 研究案]] と本 concept ページの「Generous ZD」「観測エラー下での Extortion 消失」の数学的関係は未整理。**次の研究案実装の起点**。**2026-05-26 部分進展**: [[zd-spectrum-as-yamagishi-axis]] で ZD 戦略族のパラメータ空間を Yamagishi の assurance-trust 連続体と対応させる中心仮説を提示。新規 concept [[tt-strategy]] / [[sdiug]] / [[sditg]] / [[punitive-option]] を派生 stub 化。本 concept ページとの数学的関係 (特に Generous ZD と TT 戦略の境界) は精読後に refine 予定。
- **一ノ瀬研究室との共同研究の可能性**: 著者らが明示的に経済学・社会心理学側との連携を welcoming。Motoki から ichinose.genki@shizuoka.ac.jp への初回コンタクトメール下書きが next action。
