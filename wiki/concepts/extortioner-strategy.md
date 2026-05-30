---
title: "Extortioner Strategy (ZD-Extortion)"
tldr: "ZD 戦略の特殊ケース。プレイヤー X が選ぶと、相手 Y より常に多くの利得を得る (相手を搾取する) 戦略。Y の最適応答は AllC への協力で、Extortioner は相手を協力に向かわせる副次性質を持つ。完全観測下では dominant strategy だが、観測エラー下では消失し contingent extortion のみが残る。"
date_created: 2026-05-28
date_modified: 2026-05-28
type: concept
tags: [game-theory, evolutionary-game, ipd, zero-determinant]
sources: ["[[press-dyson-2012-zd-strategies]]", "[[stewart-plotkin-2013-extortion-to-generosity]]", "[[mamiya-ichinose-2019-zd-observation-errors]]", "[[ichinose-et-al-2020-zd-comprehensive-summary]]"]
explored: false
confidence: high
---

# Extortioner Strategy (ZD-Extortion)

## 一行定義

[[zero-determinant-strategy|ZD 戦略]] の特殊ケースで、「**(P, P) を始点として傾きが 1 より大きい ZD 戦略**」 ([[ichinose-et-al-2020-zd-comprehensive-summary]] の定義)。プレイヤー X が選ぶと、相手 Y より常に多くの利得を得る。相手が AllD なら (P, P) で引き分けるが、それ以外のあらゆる戦略に対して X が勝つ。

## 形式的定義

線形利得関係 α s_X + β s_Y + γ = 0 において、α > 0, β < 0, γ ≠ 0 (具体的には傾き −α/β > 1 で、(s_X, s_Y) = (P, P) を通る) を満たす ZD 戦略。

## 具体例

(T, R, P, S) = (1.5, 1, 0, -0.5) のもとで、**p = (0.9, 0.65, 0.25, 0)** は Extortioner 戦略の一例 ([[ichinose-et-al-2020-zd-comprehensive-summary]] より)。このとき X と Y の利得の関係は傾き 2 の直線で、X が常に Y より多く得る。傾きは 2 より小さい / 大きいバリエーションが無限に存在する。

## 進化的帰結 (Press-Dyson の核心結果)

Y の選択肢は2つに絞られる:

1. **Acquiesce (服従)**: X の不公平な条件を受け入れ、それでも mutual defection より高い得点を取る。Y にとって自分の絶対得点を上げる唯一の方法。
2. **反抗で mutual defection に落ちる**: Y が AllD を取ると両者 P 点。Y は acquiescence の場合より低い得点になる。

Y が「自分のスコアだけを最大化する」evolutionary な選好に従う限り、**X への服従が最適応答**。つまり、進化的選択圧のもとで Extortioner は dominant strategy になる。

**さらに重要な副次性質**: Y が「自分の得点を上げたい合理的プレイヤー」なら、Y は協力的方向 (最終的に AllC) に戦略を変えていく。**Extortioner は相手を協力に向かわせる** ([[ichinose-et-al-2020-zd-comprehensive-summary]] が強調するポイント)。

## Extortion を破る方法

唯一 X を破る方法は、Y が **theory of mind** を持ち、「X もまた進化的プレイヤーかもしれない」と推論して、Y 側からも Extortion 戦略をかけ返すこと。この場合 IPD は **Ultimatum Game に変質する** (Press-Dyson の有名な含意)。

ただし、相互 Extortion の均衡解は Press-Dyson 自身も特定していない (open problem として残されている)。

## 観測エラー下での消失

[[mamiya-ichinose-2019-zd-observation-errors|Mamiya & Ichinose 2019]] は、観測エラー (ε > 0) がある場合に **Extortioner は消失する** ことを示した。具体的には:

- 完全観測下 (ε = 0) で存在する dominant extortion (相手より「確率1で常に」多く得る) は、ε > 0 では確率 1 で成立しなくなる
- 代わりに **contingent extortion** (期待値レベルで線形関係を強いるが、特定の状態を除いて) のみ存在
- これは Hao et al. 2015 *Phys. Rev. E* でも示されている

**実用上の含意**: 現実の相互作用にはほぼ常にノイズがあるので、純粋な Extortion は人工的な実験室条件以外では機能しない。

## 進化動学での Extortion の不安定性

[[stewart-plotkin-2013-extortion-to-generosity|Stewart & Plotkin 2013]]、Hilbe, Nowak & Sigmund 2013 *PNAS* は、Extortion が 2-player 静的解析では dominant でも、**population-level evolutionary dynamics では淘汰される** ことを示した。Extortion を取るプレイヤーが多い集団では [[generous-zd-strategy|Generous ZD]] が侵入して Extortion を駆逐する。

これは Press-Dyson の「dominant」結論と一見矛盾するように見えるが、**Press-Dyson は2人静的解析、Hilbe et al. は無限集団動学** で、両者は両立する。Extortion は短期間の2者ペアでは強力だが、長期集団進化では生き残れない。

## 関連ページ

- [[zero-determinant-strategy]] (上位概念)
- [[equalizer-strategy]] (兄弟概念。固定値型)
- [[generous-zd-strategy]] (兄弟概念で「鏡像」。長期進化で Extortion を駆逐)
- [[press-dyson-2012-zd-strategies]] (原典で発見、進化的優位を主張)
- [[stewart-plotkin-2013-extortion-to-generosity]] (進化動学での Extortion 不安定性)
- [[mamiya-ichinose-2019-zd-observation-errors]] (観測エラー下での消失)
- [[ultimatum-game]] (Extortion が IPD を変換する先のゲーム構造)
- [[theory-of-mind]] (Y が Extortion を破るのに必要)
- [[motoki-2026-zd-trust-game-research-idea]] (信頼ゲーム変換研究案。Extortion との対比で TT 戦略を定義)

## Counter-arguments

- **「Extortion は理論上強力でも現実では機能しない」**: 観測エラー下で消失する + 集団進化で淘汰される + 人間が認知的に実装できない。3重の制約で実用性は低い。反論: それでも代数的存在自体は IPD 理論の枠組みを根本から変えた。実用性よりも理論的含意が大きい。
- **「Extortion は搾取的で倫理的に問題」**: AI システムが Extortion 戦略を採用すると倫理的に問題視される可能性。反論: 理論研究と実装は別。Extortion を「理解」することは「実装する」ことを意味しない。
- **「Generous の方が長期的に有利なら、Extortion 研究の意義は何か」**: 反論: 進化動学の出発点を理解するには Extortion の代数を理解する必要がある。Generous は Extortion の鏡像として定義される。

## Data gaps

- 相互 Extortion (Y もまた Extortion を返す) の均衡解の特定、Press-Dyson 以降 open problem。
- Extortion の認知的アクセシビリティ (人間が Extortion 領域の戦略を実装できる条件) を扱った行動実験の系統的サーベイ。
- LLM エージェントが Extortion 戦略を自発的に発見するかを扱った実証研究 ([[motoki-2026-axelrod-ai-pd-tournament-research-idea]] の主要 RQ)。
- 信頼ゲームにおける Extortion 類似戦略の存在 ([[motoki-2026-zd-trust-game-research-idea]] の TT 戦略との対比)。
