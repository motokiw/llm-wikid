---
title: "Discount Factor (割引因子)"
tldr: "反復ゲームで将来の利得を割り引く係数 δ ∈ (0, 1)。経済学では時間選好、生物学では生存確率を表す。Press-Dyson 2012 は δ = 1 で ZD 戦略を発見したが、Ichinose-Masuda 2018、Mamiya-Ichinose 2020 が δ < 1 でも ZD 戦略が存在することを示し、ZD 理論を実用領域まで拡張した。"
date_created: 2026-05-28
date_modified: 2026-05-28
type: concept
tags: [game-theory, economics, ipd]
sources: ["[[ichinose-2020-zd-discount-factor-qiita]]", "[[mamiya-2020-zd-discount-factor-note]]", "[[ichinose-et-al-2020-zd-comprehensive-summary]]"]
explored: false
confidence: high
---

# Discount Factor (割引因子)

## 一行定義

反復ゲームにおいて、**将来の利得を現在価値に割り引く係数** δ ∈ (0, 1)。第 t ラウンドの利得は δ^t 倍されて累積される。0 < δ < 1 のとき、(1 − δ) Σ_{t=0}^∞ δ^t × u_t が割引平均利得。

## 解釈

### 経済学的解釈 (時間選好)

「いますぐ 100 万円もらえるほうが、10 年後の 100 万円より嬉しい」という人間の時間選好を表す。δ が大きいほど将来重視 (将来の 100 万円を高く評価)、δ が小さいほど現在重視。**Samuelson 1937** 以降、経済学の標準前提。

### 数理生物学的解釈 (生存確率)

「毎ラウンド δ の確率で次のラウンドが訪れる (1 − δ で関係が終わる)」と読み替えると、δ は **個体の生存確率** または **相互作用継続確率** を表す。進化生物学・行動生態学で広く使われる定式化。

### 行動経済学的拡張

- **Hyperbolic discounting** (Laibson 1997, Frederick et al. 2002): 指数 δ^t ではなく双曲型で割り引く。人間の時間選好の実証データに整合的。
- **Quasi-hyperbolic (β-δ model)**: 現在 vs 将来の段差を別途モデル化。

これらの拡張は ZD 戦略との接続研究はまだ薄い (Data gap)。

## 数式

- **割引平均利得**: $s_X = (1 - \delta) \sum_{t=0}^{\infty} \delta^t \, u_X(t)$
- **無限期反復ゲームの正規化**: (1 − δ) の係数で正規化することで、δ → 1 の極限で平均利得 (Press-Dyson の δ = 1 ケース) に一致する。
- **Markov 表現**: 状態遷移行列 M に対して、(I − δM)^{-1} が割引累積の代数構造を担う。

## ZD 戦略との関係

[[press-dyson-2012-zd-strategies|Press & Dyson 2012]] は δ = 1 (将来利得を割引なしで完全評価) という単純化条件で ZD 戦略を発見した。これは現実離れした前提だったが、代数を簡潔にする利点があった。

[[ichinose-2020-zd-discount-factor-qiita|Ichinose & Masuda 2018]] *J. Theor. Biol.* と [[mamiya-2020-zd-discount-factor-note|Mamiya & Ichinose 2020]] bioRxiv は、**δ < 1 でも ZD 戦略が存在することを示し、Press-Dyson 理論の実用範囲を経済学・進化生物学の標準的枠組みに拡張した**。

### 技術的な貢献の核

Press-Dyson の代数 (v* · f = D(p, q, f) の行列式表現) は δ = 1 で定常分布 v* が存在する性質に依存していた。**δ < 1 では v(t) が定常に帰着しない**が、(I − δM)^{-1} を経由して別の行列式構造が成立することを Ichinose 系列が示した。

### 割引因子下の派生戦略

- **[[equalizer-strategy|Equalizer]]**: δ-依存で存在範囲が変わる
- **[[extortioner-strategy|Extortioner]]**: δ < 1 でも存在
- **[[generous-zd-strategy|Generous]]**: δ-依存で存在条件が決まる

## 関連ページ

- [[zero-determinant-strategy]] (適用先)
- [[iterated-prisoners-dilemma]] (Discount factor を持つ反復ゲームの代表)
- [[ichinose-2020-zd-discount-factor-qiita]] (Ichinose-Masuda 2018 の解説)
- [[mamiya-2020-zd-discount-factor-note]] (Mamiya-Ichinose 2020 の解説)
- [[observation-error]] (姉妹概念。両方を統合した完全版は Mamiya-Ichinose 2020)
- [[memory-one-strategy]] (前提となる戦略クラス)

## Counter-arguments

- **「δ は単なる数学的パラメータで、実証的に同定できない」**: δ の実測は難しく、論文ごとに仮定する値が異なる。反論: δ の感度分析で結果の頑健性を示すのが標準。Mamiya-Ichinose 系列はこの感度分析を行っている。
- **「Hyperbolic discounting の方が現実的」**: 反論: 双曲型は人間個人の時間選好には適切だが、企業や AI システムの長期最適化には指数型が妥当。ZD 戦略の応用先は後者寄り。
- **「δ < 1 拡張は単なる Press-Dyson の機械的拡張」**: 反論: 著者自身が指摘するように、代数的に自明ではない (定常分布に帰着しないため)。技術的貢献は実質的。

## Data gaps

- Samuelson 1937 (時間選好理論の原典) を本 Wiki に未収録。
- Laibson 1997 *QJE* (hyperbolic discounting) を未収録。
- Frederick, Loewenstein & O'Donoghue 2002 *JEL* (time discounting レビュー) を未収録。
- δ と ZD 戦略の感度分析 (どの δ で戦略性質が大きく変わるか) の系統的記述を本 Wiki に未収録。
- 信頼ゲームでの δ の役割を扱った先行研究 ([[motoki-2026-zd-trust-game-research-idea]] の前提) 未整理。
- Hyperbolic / quasi-hyperbolic discounting と ZD 戦略の接続研究は (本 Wiki 範囲では) 未確認。理論的ギャップ。
