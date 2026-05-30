---
title: "Press & Dyson 2012: Iterated Prisoner's Dilemma contains strategies that dominate any evolutionary opponent"
tldr: "PNAS 2012 で発表された zero-determinant (ZD) 戦略の発見論文。反復囚人のジレンマで、片方のプレイヤーが相手の戦略に依存せず一方的に得点比を強制できる「extortionate strategy」が存在することを代数的に証明。Axelrod 以来の IPD 理論に決定的な修正を加えた。"
date_created: 2026-05-26
date_modified: 2026-05-26
type: source
tags: [game-theory, evolutionary-game, prisoners-dilemma, ipd, zero-determinant, research]
sources: []
original_url: "https://www.pnas.org/doi/10.1073/pnas.1206569109"
explored: false
confidence: high
---

# Press & Dyson 2012: ZD Strategies in IPD

## ソース情報

- **著者**: William H. Press (UT Austin, Computer Science / Biological Sciences), Freeman J. Dyson (Institute for Advanced Study, Princeton)
- **掲載**: *Proceedings of the National Academy of Sciences* (PNAS), 109(26): 10409-10413
- **発行**: 2012年6月 (受理 April 19, 2012)
- **DOI**: 10.1073/pnas.1206569109
- **元ファイル**: `raw/papers/Iterated Prisoner's Dilemma.pdf` (5ページ)
- **言語**: 英語
- **形式**: Research article (theoretical / mathematical)

## 主張の核

二人プレイヤーの反復囚人のジレンマ (Iterated Prisoner's Dilemma, [[iterated-prisoners-dilemma|IPD]]) において、これまで「存在しない」と仮定されてきた **一方的に相手の得点を支配する戦略 (unilateral ultimatum strategy)** が、実は代数的に存在する。具体的には、プレイヤー X は以下のいずれも可能:

1. **相手の得点を自由に設定 (set Y's score)**: Y がどの戦略を取ろうと、X は Y のスコアを mutual-defection (P) から mutual-cooperation (R) の任意の値に固定できる。
2. **線形関係を強制 (extortionate linear relation)**: X のスコアと Y のスコアの間に αsX + βsY + γ = 0 という線形拘束を強制できる。X はこの式を使って自分が常に有利な比率 (X が +n 点取るたび Y は +1 点) を維持できる。

これらを Press と Dyson は **zero-determinant strategies (ZD 戦略)** と命名した。なぜなら戦略 p を選んだとき、ある2×2のステーショナリー行列式が恒等的に 0 になる条件を満たすからである。

### 数学的構造の骨格

- 各プレイヤーは memory-one strategy をとる。X の戦略は4次元確率ベクトル p = (p1, p2, p3, p4)、p_i は直前ラウンドの結果 (CC, CD, DC, DD) に対する次回 C 確率。
- 定常確率分布 v は Markov 行列 M(p, q) の左固有ベクトル (固有値 1)。各プレイヤーの期待スコアは sX = v·SX / v·1、sY = v·SY / v·1。
- 重要な代数的恒等式: D(p, q, αSX + βSY + γ1) = 0 となるような戦略 p を X が選べば、αsX + βsY + γ = 0 が **Y の戦略 q に依存せず** 成立する。これが ZD の語源。
- 帰結として: T > R > P > S という標準的な PD ペイオフ構造のもとで、feasible な ZD 戦略の存在領域が代数的に特定される。p1 を 1 近く、p4 を 0 近くに置く戦略族が core。

### Extortion (恐喝) 戦略の進化的帰結

進化的に強い意味を持つのは extortion。X が ZD-extortion 戦略を取ると、Y の選択肢は2つに絞られる:

1. **Acquiesce (服従)**: X の不公平な条件を受け入れ、それでもなお mutual defection より高い得点を取る。
2. **Mutual defection に落ちる**: Y が反抗的に AllD を取ると、両者 P 点。Y は acquiescence の場合より低い得点。

Y が「自分のスコアだけを最大化する」という evolutionary な選好に従う限り、X への服従が最適応答になる。つまり、進化的選択圧のもとで extortion は無敵 (dominant)。

唯一 X を破る方法は、Y が **theory of mind** を持ち、「X もまた進化的プレイヤーかもしれない」と推論して、相互的に extortion 戦略をかけ返すこと。この場合 IPD は Ultimatum Game に変質する。

## 既存知見への含意

### Axelrod パラダイムの修正

[[axelrod-robert|Axelrod]] 1980/1984 のトーナメントで Tit-for-Tat ([[tit-for-tat|TFT]]) が優勝したのは、参加戦略がすべて「相手と対等」を仮定していたから。ZD 戦略は明示的に「相手を不利な比率に縛る」ことを目的とする初の戦略族で、Axelrod 期の戦略空間には欠落していた。本論文以降、Stewart & Plotkin (2012, 2013) ら多数のフォローアップが ZD 戦略の進化的安定性を検証している。

### Memory length に関する重要補題

X が memory-one ZD 戦略を取った場合、Y がどんなに長期記憶戦略を取っても、それは X の視点からは Y の memory-one marginalized strategy と完全に等価。すなわち **「メモリーが短い方がゲームのルールを決める」** ([!quote] "the player with the shortest memory in effect sets the rules of the game")。これは Axelrod 系の「より長期記憶の戦略が有利」という直感を覆す結果。

### Markov 平衡を経由しない場合の頑健性

Appendix B で、X が固定 ZD 戦略を取れば、Y が短いタイムスケールで戦略を変動させても (任意の毎手変動も含む) ZD の線形拘束は破れないことが証明されている。これは ZD 戦略が **オフ平衡で実装可能** な実用的戦略であることを示す。

## 関連する既存ページ

- **古典トーナメント**: [[axelrod-robert]], [[tit-for-tat]], [[evolution-of-cooperation]], [[rapoport-anatol]]
- **IPD 概念**: [[iterated-prisoners-dilemma]], [[prisoners-dilemma]]
- **進化的アプローチ**: [[bowles-gintis-2011-cooperative-species-preface]]
- **Motoki の研究案との接続**: [[motoki-2026-axelrod-ai-pd-tournament-research-idea]] - Axelrod LLM 再現に ZD 戦略を組み込めば「LLM が ZD-extortion を発見できるか」「LLM 同士の ZD 戦略空間で何が進化的に安定か」が新規 RQ になる
- **Theory of mind の議論**: [[theory-of-mind]] (X を破るには Y 側に必要)
- **新規 stub**: [[zero-determinant-strategy]] (本論文を契機に作成)

## 評価と限界

### Strengths

- 代数的に厳密。「ZD 戦略が存在する」は反証不可能な定理。
- 結論が IPD 文献全体に retroactive に作用する (Axelrod 1980 以降の全ての進化的 IPD 研究の前提を更新する必要がある)。
- Dyson の参加 - 物理数学の大家が晩年に IPD を扱ったこと自体が学術的事件。

### Limitations (本文中で著者自身が言及または推論)

- Memory-one 戦略に限定。Longer-memory ZD 戦略の理論は本論文では扱っていない (後の Stewart-Plotkin 系列で展開)。
- T > R > P > S の標準ペイオフのみ。Stag Hunt や Chicken など他の 2×2 ゲームへの拡張は (代数的にはすべて成立するが) feasible 領域の特定は別途必要。
- ZD 戦略を「人間がプレイ可能か」は別問題。代数的存在 ≠ 認知的到達可能性。
- 「Y が theory of mind を持てば extortion を破れる」とは言ったが、theory of mind を持ったプレイヤー同士の均衡解は本論文では特定していない。

## Counter-arguments

- **ZD-extortion は進化的に安定でない可能性**: Hilbe, Nowak, Sigmund (2013, *PNAS*) は、ZD-extortion 戦略を取るプレイヤーが多数派の集団では、「寛容な ZD 戦略 (generous ZD)」が侵入して extortion 戦略を駆逐することを示した。すなわち、Press-Dyson の結果は「2人ゲーム」では成立するが、population-level evolutionary dynamics では extortion は不安定。
- **直感の批判**: Stewart と Plotkin (2013) は、ZD 戦略のうち extortion は実は「自殺的」(self-destructive) で、長期的には populations of generous strategies に淘汰される、と主張。Press-Dyson は2人静的解析の結果であり、進化動学の結果とは別物。
- **理論の現実適用範囲**: 実際の生物進化や人間社会で、プレイヤーが「相手の戦略をモニタリングして自分の memory-one 戦略を ZD 領域に正確に置く」ことは認知的に不可能に近い。代数的存在と認知的アクセシビリティのギャップが大きすぎ、本論文の結果は「IPD は実は extortion ゲームでもある」を示すよりも「IPD の解空間は Axelrod 期に思われていたよりはるかに広い」というメタ的含意の方が大きい。
- **2人プレイヤーへの限定**: 本論文の代数は 2-player iterated 2×2 game に閉じている。社会的ジレンマの本質である N 人公共財ゲームへの拡張は非自明 ([[n-person-prisoners-dilemma]], [[social-dilemma]])。

> [!contradiction] Press-Dyson 2012 vs Hilbe-Nowak-Sigmund 2013
> [[press-dyson-2012-zd-strategies]] は ZD-extortion が「any evolutionary opponent を支配する」と主張する。Hilbe et al. 2013 (*PNAS*) はこれを population-level で再検証し、generous ZD strategies が extortion を駆逐すると示した。
> Resolution: 両者は両立する。Press-Dyson は2プレイヤー静的解析、Hilbe et al. は無限集団進化動学。後者の結果は「extortion は短期間で他プレイヤーを搾取できるが、長期的には淘汰される」とまとめられる。

## Data gaps

- Hilbe-Nowak-Sigmund (2013, *PNAS*) 「Evolution of extortion in iterated prisoner's dilemma games」を本 Wiki に未収録。Press-Dyson 直接フォローアップとして必須。
- ~~Stewart-Plotkin (2012/2013) の「Extortion and cooperation in the Prisoner's Dilemma」シリーズも未収録。~~ **2026-05-26 解消**: [[stewart-plotkin-2013-extortion-to-generosity]] を INGEST 済み。generous ZD strategies が進化動学では支配的になる結果が示された。
- Akin (2013, 2015) の「The iterated prisoner's dilemma: Good strategies and their dynamics」も未収録。ZD 戦略の数学的拡張。
- 山岸系列の信頼研究と ZD 戦略を接続した先行研究は (本 Wiki 範囲では) 確認できず。理論的ギャップ。**2026-05-26 部分的進展**: [[graser-fujiwara-greve-garcia-vanveelen-repeated-games-partner-choice]] が partner choice (= selective play) 経由で IPD 進化と山岸-林 [[selective-play-paradigm]] を架橋しうる可能性を示した。
- 本論文を LLM agent ベースのトーナメント ([[motoki-2026-axelrod-ai-pd-tournament-research-idea]]) に接続した先行研究は知る限り無し。研究機会あり。
- ZD 戦略を実装した教育用シミュレータ (Python パッケージ axelrod-python に ZD strategies は実装済み) を Motoki の Axelrod LLM 計画に取り込む工程が未設計。
- ZD 戦略の数学的導出を日本語で展開した教育ノート [[zd-note-2019-mathematical-derivation]] が 2019-05-08 に存在することが判明 (著者未特定)。Motoki の学習履歴の一部か要確認。
