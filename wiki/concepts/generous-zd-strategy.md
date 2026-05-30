---
title: "Generous ZD Strategy"
tldr: "ZD 戦略の特殊ケースで Extortioner の鏡像。X は Y より少なく得るが、集団進化動学では Extortioner を駆逐する。Stewart & Plotkin 2013、Hilbe et al. 2013 で発見・特徴づけ。Tit-for-Tat と Generous Tit-for-Tat が Generous ZD の境界に位置する。協力進化を促進する戦略族。"
date_created: 2026-05-28
date_modified: 2026-05-28
type: concept
tags: [game-theory, evolutionary-game, ipd, zero-determinant]
sources: ["[[stewart-plotkin-2013-extortion-to-generosity]]", "[[press-dyson-2012-zd-strategies]]", "[[ichinose-et-al-2020-zd-comprehensive-summary]]"]
explored: false
confidence: medium
---

# Generous ZD Strategy

## 一行定義

[[zero-determinant-strategy|ZD 戦略]] の特殊ケースで、**[[extortioner-strategy|Extortioner]] の鏡像**。プレイヤー X が選んでも、相手 Y のほうが多くの得点を得る (X は譲歩する) が、**集団進化動学で Extortioner を駆逐する** 性質を持つ。

## 形式的定義

線形利得関係 α s_X + β s_Y + γ = 0 において、X 側に不利な比率を強制する戦略族。Extortioner の (P, P) 始点・傾き > 1 に対し、Generous は **(R, R) 始点・傾き < 1** などの条件を持つ (詳しい代数は [[stewart-plotkin-2013-extortion-to-generosity]] 参照)。

## 進化動学での優位性

[[stewart-plotkin-2013-extortion-to-generosity|Stewart & Plotkin 2013]] と Hilbe, Nowak & Sigmund 2013 *PNAS* が独立に示した重要結果:

- Extortion を取るプレイヤーが多数派の集団に **Generous ZD** が侵入すると、Generous が Extortion を駆逐する
- これは Generous 同士の相互作用では双方が高得点を取り合えるが、Generous vs Extortioner ではどちらも妥協が必要になり Generous の長期適応度が上回るため
- 結果として、長期進化のアトラクタは Generous (or 協力的戦略) になる

## Tit-for-Tat との境界関係

[[ichinose-et-al-2020-zd-comprehensive-summary]] と [[zero-determinant-strategy]] にあるように、**[[tit-for-tat|Tit-for-Tat]] (TFT) と Generous Tit-for-Tat (GTFT) は Generous ZD の境界に位置する**。TFT は Axelrod 1980 で発見された協力進化の象徴的戦略で、Generous ZD の枠組みでその性質が代数的に再解釈される。

## 観測エラー下での挙動

Generous ZD は、観測エラー下では Equalizer と同様に存続する (Extortion とは異なる)。これは [[mamiya-ichinose-2019-zd-observation-errors]] の「線形利得関係を強いる戦略は ZD + 無条件のみ」結果と整合的。詳しい代数的特徴づけは [[ichinose-2020-zd-discount-factor-qiita]] と [[mamiya-2020-zd-discount-factor-note]] の文献 [4] (Mamiya-Ichinose 2020 bioRxiv) で展開される予定。

## 既存知見への含意

### Axelrod パラダイムとの整合性

[[axelrod-robert|Axelrod]] 1980/1984 のトーナメントで TFT が優勝した理由を、Generous ZD の枠組みは代数的に再解釈する。TFT は単なる「相手のしっぺ返し」ではなく、**Generous ZD の境界として、長期進化で生き残る代数構造を持つ**。

### Yamagishi 信頼理論との接続

[[yamagishi-2011-trust-evolutionary-game]] の信頼進化の議論において、「信頼するが裏切られたら反応する」は Generous の構造に近い。**Generous ZD は Yamagishi の emancipation theory of trust を数学的にフォーマライズする際の中核戦略候補** ([[motoki-2026-zd-trust-game-research-idea]] の研究核心)。

### Motoki の TT 戦略予想

[[motoki-2026-zd-trust-game-research-idea]] が定義する仮称 **TT 戦略 (Trust-Transforming strategy)** は、現時点の予想では Generous ZD のサブクラス (proper subset) と推測される。TT 戦略は Generous の「協力促進」性質に加えて、**信頼ゲームの非対称構造 (第1プレイヤーの脆弱性 + 第2プレイヤーの非懲罰性)** を担保する追加条件を持つ可能性が高い。

## 関連ページ

- [[zero-determinant-strategy]] (上位概念)
- [[extortioner-strategy]] (鏡像。Generous が長期進化で駆逐する対象)
- [[equalizer-strategy]] (兄弟概念)
- [[stewart-plotkin-2013-extortion-to-generosity]] (発見論文)
- [[press-dyson-2012-zd-strategies]] (ZD 戦略の原典)
- [[tit-for-tat]] (Generous ZD の境界に位置)
- [[axelrod-robert]] (TFT 優勝の文脈)
- [[yamagishi-2011-trust-evolutionary-game]] (信頼進化との接続)
- [[motoki-2026-zd-trust-game-research-idea]] (TT 戦略の予想スーパークラス)
- [[evolution-of-cooperation]] (協力進化の文脈)

## Counter-arguments

- **「Generous は短期的には Extortion に劣る」**: 2-player 静的解析では Extortion が dominant で、Generous は搾取される。反論: 短期 vs 長期の時間スケール、2-player vs population の解析枠の違い。両方とも事実。
- **「Generous の代数的特徴づけは Extortion ほどクリーンではない」**: Press-Dyson の Extortion は厳密に「(P, P) 始点・傾き > 1」と書けるが、Generous の境界条件はやや複雑。反論: Stewart-Plotkin 2013 で代数的特徴づけは完了している。
- **「LLM や人間プレイヤーが Generous を内発的に発見するか」**: open empirical question。Motoki の LLM トーナメント計画の主要 RQ。

## Data gaps

- Hilbe, Nowak & Sigmund 2013 *PNAS* 110: 6913-6918「Evolution of extortion in iterated prisoner's dilemma games」未収録。Generous の発見論文の片方。
- Generous ZD の精確な代数的特徴づけを `wiki/concepts/` 内に書き出していない (本ページは概念紹介に留まり、Stewart-Plotkin 2013 の Theorem を技術的に展開していない)。
- Generous ZD と [[tit-for-tat]]、Win-Stay-Lose-Shift (WSLS) の数学的関係をクリーンに比較した synthesis ページが未作成。
- 信頼ゲームにおける Generous 類似戦略の存在を扱った先行研究は (本 Wiki 範囲では) 未収録。
- LLM エージェントが Generous 戦略を自発的に学習するかの実証研究 ([[motoki-2026-axelrod-ai-pd-tournament-research-idea]] と [[motoki-2026-zd-trust-game-research-idea]] の派生 RQ)。
