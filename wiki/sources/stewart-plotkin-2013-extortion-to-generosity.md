---
title: "Stewart & Plotkin 2013: From extortion to generosity, evolution in the Iterated Prisoner's Dilemma"
tldr: "PNAS 2013 で発表された Press & Dyson 2012 の直接フォローアップ。ZD 戦略のうち extortion 部分集合は進化的に失敗するが、**generous ZD strategies** (寛容 ZD 戦略) は進化する個体群で支配的になることを証明。Generous ZD は forgive しつつも cooperation を引き出し、win-stay-lose-shift を含む既存の IPD 強戦略を凌駕する場面がある。"
date_created: 2026-05-26
date_modified: 2026-05-26
type: source
tags: [game-theory, evolutionary-game, prisoners-dilemma, ipd, zero-determinant, research]
sources: []
original_url: "https://www.pnas.org/doi/10.1073/pnas.1306246110"
explored: false
confidence: high
---

# Stewart & Plotkin 2013: From Extortion to Generosity

## ソース情報

- **著者**: Alexander J. Stewart, Joshua B. Plotkin (両者 University of Pennsylvania, Department of Biology)
- **掲載**: *PNAS* 110(38): 15348-15353
- **発行**: 2013年9月17日 (受理 2013-07-25)
- **Edited by**: William H. Press 自身 ([[press-dyson-2012-zd-strategies|Press]] が editorial review)
- **DOI**: 10.1073/pnas.1306246110
- **元ファイル**: `raw/papers/stewart-plotkin-2013-from-extortion-to-generosity-evolution-in-the-iterated-prisoner-s-dilemma.pdf` (6ページ)
- **言語**: 英語
- **形式**: Research article (analytical + Monte Carlo simulation)

## 主張の核

[[press-dyson-2012-zd-strategies|Press & Dyson 2012]] が発見した [[zero-determinant-strategy|zero-determinant (ZD) 戦略]] の進化動学的帰結を解明する。先行研究 (Adami & Hintze 2013, Hilbe et al. 2013) は **extortion ZD** 戦略が進化的に失敗 (淘汰される) ことを示していたが、Stewart & Plotkin は ZD 戦略の中に「generous ZD strategies」という別の部分集合が存在し、それは:

1. **協力的** (相手が cooperate するとき高確率で cooperate を返す)
2. **寛容 (forgiving)** (相手が defect しても完全な報復ではなく確率的に cooperate を残す)
3. **進化的にロバスト** (有限集団でも mutant strategy に侵入されない)

ことを analytical に証明し、Monte Carlo simulation で実証した。

### 数学的特徴

- Memory-1 戦略 p = (p_cc, p_cd, p_dc, p_dd) において、generous ZD は「extortion パラメータ χ > 0、bias λ > 0」で特徴付けられる。
- Tit-for-Tat (TFT)、Generous Tit-for-Tat (GTFT) は ZD かつ generous の交差点に位置する。
- Win-stay-lose-shift (WSLS, Pavlov) は good (κ = B-C を満たす) だが、χ = -C/B < 0 のため generous ではなく、長期進化では generous 戦略に置き換えられる。

### 主要結果

1. **Evolutionary robustness theorem**: 有限集団サイズ N で、戦略 p が mutant q に対し fixation probability ≤ 1/N (中立変異未満) を満たすための条件を線型不等式 (eq. 1) で導出。
2. **Good and generous strategies**: 「good strategy (mutual cooperation を生む)」かつ「generous (χ > 0)」を満たす ZD 部分集合 G_R を特定。
3. **Simulation**: Memory-1 全戦略空間 [0,1]^4 で weak mutation 動学を回し、generous ZD 近傍に費やされる時間がランダム期待値の **100倍以上** であることを示した。
4. **Population size dependence**: 小集団 (N < ~10) では extortion が侵入できる場合があるが、N ≥ 10 では generous が圧倒的に支配的。

## 既存知見への含意

### Press-Dyson 2012 の修正

[[press-dyson-2012-zd-strategies|Press & Dyson 2012]] の「ZD-extortion は any evolutionary opponent を支配する」は **2-player 静的解析** では正しいが、**population-level evolutionary dynamics** では逆になる。本論文は両者を橋渡し: extortion は短期局所最適、generous は長期大域最適。

> [!contradiction] Press-Dyson (extortion 勝つ) vs Stewart-Plotkin (generous 勝つ)
> [[press-dyson-2012-zd-strategies]] は ZD-extortion が「最強」と論じた。Stewart-Plotkin は population dynamics でこれを反証し、generous ZD が支配的になると示した。
> Resolution: 解析の前提が違う。Press-Dyson は2プレイヤー、Stewart-Plotkin は無限/有限集団進化動学。実際の生物・社会システムでは後者が relevant。

### Axelrod パラダイムの再評価

Stewart-Plotkin の generous strategies は本質的に Axelrod 1984 の「nice + retaliating + forgiving + clear」4特性を analytically に再発見している。**forgiving の数学的定式化 (χ > 0)** が初めて与えられた点が学術的貢献。

### Nowak-Sigmund 系列との接続

Generous TFT (Nowak & Sigmund 1992) を含む WSLS / Pavlov ファミリーは Stewart-Plotkin の枠組みでは「ZD ではないが good」と分類される。WSLS が generous ZD に淘汰される可能性が指摘された点は、Nowak-Sigmund の「WSLS が最強」結論を相対化する。

## 関連する既存ページ

- **直接の前駆**: [[press-dyson-2012-zd-strategies]] (本論文が直接フォローアップ)
- **ZD 概念**: [[zero-determinant-strategy]]
- **IPD 古典**: [[iterated-prisoners-dilemma]], [[tit-for-tat]], [[axelrod-1984-evolution-of-cooperation]]
- **進化的アプローチ**: [[evolution-of-cooperation]], [[reciprocal-altruism]]
- **Motoki 研究案との接続**: [[motoki-2026-axelrod-ai-pd-tournament-research-idea]] - LLM Axelrod 計画で「LLM が generous ZD を発見できるか」「extortion を発見するか」が新規 RQ
- **山岸系信頼研究との接続**: [[yamagishi-2011-trust-evolutionary-game]] (進化ゲーム視点)、[[shinada-yamagishi-2007-punishment-cooperation]] (罰と協力の進化)

## 評価と限界

### Strengths

- Press-Dyson 2012 を直接的に拡張する analytical 結果と numerical 結果の両立。
- "Generous" の数学的定式化 (χ > 0) は Axelrod 以来 30 年の直感を形式化した点で歴史的意義。
- 当の Press が editor として承認している点 (PNAS contributed pathway)。

### Limitations

- Memory-1 戦略に限定 (Press-Dyson も同様)。Longer-memory ZD 戦略は議論なし。
- Weak mutation 仮定 (集団が常に monomorphic)。Strong mutation 下の動態は別途検証必要。
- 2-player IPD のみ。N-person ZD 拡張は本論文の射程外。
- Stochastic strategy のみ扱う。離散的・条件付き戦略の進化は別問題。

## Counter-arguments

- **Adami & Hintze (2013, *Nature Communications*)**: 同年同テーマの先行論文。彼らは extortion 戦略が空間的構造を持つ集団 (spatial IPD) では局所的に成功すると示した。Stewart-Plotkin の well-mixed population 仮定は限界を持つ。
- **Hilbe, Nowak, Sigmund (2013, *PNAS*)**: Stewart-Plotkin と同時期に generous ZD の進化的支配を独立に示した姉妹論文。優先権は微妙だが、両論文が独立に同結論に到達したことが結果の頑健性を支持。
- **「Generous は本当に generous か」**: 寛容戦略の数学的定義 (χ > 0) は、相手の defect に対し確率的に C を返す戦略全般を含み、必ずしも人間直観の「許し」と一致しない。心理学的妥当性は別議論 (cf. [[shinada-yamagishi-2007-punishment-cooperation]] の punishment-cooperation 二重効果)。
- **実装の認知的非現実性**: ZD 戦略空間に正確に自分を置くには、相手のペイオフ構造の完全な知識が必要。実際の生物・人間の意思決定では達成困難 ([[social-exchange-heuristic]] が示すように現実は heuristic 駆動)。

## Data gaps

- Adami & Hintze (2013, *Nature Communications*) "Evolutionary instability of zero-determinant strategies demonstrates that winning is not everything" 未収録。spatial IPD の重要追加論文。
- Hilbe, Nowak, Sigmund (2013, *PNAS*) "Evolution of extortion in iterated prisoner's dilemma games" 未収録。本論文と並行の決定的フォローアップ。
- Hilbe et al. (2014, *Nat Communications*) "Cooperation and control in multiplayer social dilemmas" 未収録。N-person ZD 拡張。
- Akin (2015) "The iterated prisoner's dilemma: Good strategies and their dynamics" 未収録。Stewart-Plotkin の good strategy 概念の数学的拡張。
- 本論文を [[motoki-2026-axelrod-ai-pd-tournament-research-idea|Motoki の LLM Axelrod 計画]] に接続した研究は未存在。LLM が generous ZD を発見できるかは未検証の新規 RQ。
- 山岸系の「general trust = exit from commitment」枠組みと「generous ZD = exit option を持たない範囲での forgiveness」の理論的整理が未着手。
