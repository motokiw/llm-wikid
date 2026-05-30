---
title: "Memory-One Strategy (記憶1戦略)"
tldr: "反復ゲームで、前回1ラウンドの結果のみに基づいて今回の行動を確率的に決める戦略クラス。プレイヤー X の戦略は p = (p_CC, p_CD, p_DC, p_DD; p_0) の5要素で完全に記述される。Press-Dyson 2012 の ZD 戦略の出発点であり、Axelrod 期の Tit-for-Tat、WSLS、AllC、AllD も memory-one に含まれる。"
date_created: 2026-05-28
date_modified: 2026-05-28
type: concept
tags: [game-theory, ipd, evolutionary-game]
sources: ["[[press-dyson-2012-zd-strategies]]", "[[ichinose-et-al-2020-zd-comprehensive-summary]]"]
explored: false
confidence: high
---

# Memory-One Strategy (記憶1戦略)

## 一行定義

反復ゲームにおいて、**前回1ラウンドの結果のみに基づいて、今回の行動を確率的に決定する戦略**。長期記憶や履歴依存を持たない最小限の戦略クラス。

## 形式的定義

2人プレイヤー反復囚人のジレンマで、プレイヤー X の memory-one strategy は **5要素確率ベクトル**:

$$ \mathbf{p} = (p_{CC}, p_{CD}, p_{DC}, p_{DD}; p_0) $$

各成分は:
- p_CC: 前回のラウンドで自分も相手も C だった場合の、今回 C 選択確率
- p_CD: 前回自分が C、相手が D だった場合の、今回 C 選択確率
- p_DC: 前回自分が D、相手が C だった場合の、今回 C 選択確率
- p_DD: 前回のラウンドで自分も相手も D だった場合の、今回 C 選択確率
- p_0: 初期ラウンド (前回がない) での C 選択確率

ただし 0 ≤ p_i ≤ 1。

## 代表的な memory-one 戦略

[[ichinose-et-al-2020-zd-comprehensive-summary]] の整理より:

- **AllC (常に協力)**: p = (1, 1, 1, 1; 1)
- **AllD (常に裏切り)**: p = (0, 0, 0, 0; 0)
- **RAND (ランダム)**: p = (1/2, 1/2, 1/2, 1/2; 1/2)
- **[[tit-for-tat|TFT]] (Tit-for-Tat)**: p = (1, 0, 1, 0; 1)。「相手が前回 C なら C、D なら D」
- **WSLS (Win-Stay-Lose-Shift、Pavlov)**: p = (1, 0, 0, 1; 1)。「同じ結果なら同じ行動、違う結果なら切替」
- **[[unconditional-strategy|無条件戦略]]**: p = (r, r, r, r; r)。前回の結果に依存せず常に確率 r で C
- **[[zero-determinant-strategy|ZD 戦略]]**: 特殊な代数条件を満たす p
- **[[equalizer-strategy|Equalizer]]**: 例 p = (2/3, 1/3, 2/3, 1/3)
- **[[extortioner-strategy|Extortioner]]**: 例 p = (0.9, 0.65, 0.25, 0)

## Press-Dyson の重要補題: 「メモリーが短い方がルールを決める」

[[press-dyson-2012-zd-strategies|Press & Dyson 2012]] が示した非自明な結果:

> "the player with the shortest memory in effect sets the rules of the game"

X が memory-one ZD 戦略を取った場合、Y がどんなに長期記憶戦略を取っても、X の視点からは **Y の memory-one marginalized strategy と完全に等価**。

これは Axelrod 期の「より長期記憶の戦略が有利」という直感を覆す。つまり、**memory-one での解析は longer-memory への拡張性を持つ** (少なくとも片方が memory-one なら)。

## 数学的性質

### Markov 性

両プレイヤーが memory-one なら、ゲーム状態 (前回の (a_X, a_Y) ∈ {CC, CD, DC, DD}) は Markov chain を成す。遷移行列 M(p, q) が定義でき、定常分布 v* が存在する (適切な条件下で)。

### 行列式表現

期待利得は v* · S_X (S_X は利得ベクトル) で計算でき、これは代数的に **D(p, q, S_X) / D(p, q, 1)** の比として書ける (D は4×4行列式)。この行列式表現が ZD 戦略の代数的特徴づけの出発点。

## 既存知見への含意

### Axelrod パラダイムとの関係

[[axelrod-robert|Axelrod]] 1980/1984 のトーナメント参加戦略は、多くが memory-one だった (TFT、WSLS、AllC、AllD、RAND、TFT2T 等)。**Axelrod の経験的発見 (TFT 優勝) は、memory-one 戦略空間の特定の点 (1, 0, 1, 0) が進化的に有利だったということ**。Press-Dyson 2012 は memory-one 戦略空間 *全体* を代数的に特徴づけ、ZD 領域を発見した。

### LLM トーナメントへの適用可能性

[[motoki-2026-axelrod-ai-pd-tournament-research-idea]] では、LLM エージェントを Axelrod 流トーナメントに参加させる構想。LLM 出力を memory-one 戦略の確率分布として近似することで、**人間 (or LLM) の戦略を memory-one ZD 領域に投影して可視化** できる可能性。

### Longer-memory への拡張

memory-one は最小単位だが、memory-two (前2ラウンド) や memory-n も研究されている (Hauert & Schuster 1997 など)。Press-Dyson の memory-one 結果は memory-n では微妙に変わる可能性があるが、Press-Dyson 自身が示した「短いメモリーがルールを決める」補題により、片方が memory-one なら memory-n 対 memory-one の解析が memory-one × memory-one に縮約される。

## 関連ページ

- [[iterated-prisoners-dilemma]] (memory-one が定義される主な舞台)
- [[zero-determinant-strategy]] (memory-one での代数的特殊点)
- [[tit-for-tat]] (代表的 memory-one)
- [[unconditional-strategy]] (memory-one の単純なサブクラス)
- [[equalizer-strategy]] / [[extortioner-strategy]] / [[generous-zd-strategy]] (memory-one ZD の3種類)
- [[press-dyson-2012-zd-strategies]] (memory-one ZD の発見)
- [[mamiya-ichinose-2019-zd-observation-errors]] (観測エラー下の memory-one)
- [[axelrod-robert]] (memory-one がトーナメントに参加)

## Counter-arguments

- **「memory-one は人間プレイヤーの実態と乖離」**: 人間は長期記憶を使うので memory-one では現実を捉えられない、という批判。反論: Press-Dyson の「短いメモリーがルールを決める」補題により、片方が memory-one なら長期記憶側も memory-one marginal に縮約される。理論的には十分強い。
- **「memory-one は ZD 戦略のために設計された人工概念」**: ZD 戦略を作るための代数的便宜であり、戦略の自然なクラスではない、という批判。反論: AllC、AllD、TFT、WSLS、RAND など、Axelrod 以前から研究されてきた直感的戦略の多くが memory-one。便宜ではなく、戦略空間の自然な basis。
- **「longer memory の方が情報を活用できる」**: 多くの情報を使えば必ず有利、という直感。反論: ZD 戦略の存在により、片方が memory-one でも他方の長期記憶を無効化できる。情報量と支配力は単調関係ではない。

## Data gaps

- Hauert & Schuster 1997 (memory-2 IPD 研究) を本 Wiki に未収録。
- memory-n の進化シミュレーション系列 (Lindgren 1991 等) 未収録。
- 行動経済学・心理学で「人間プレイヤーは実際にどの程度のメモリーで IPD をプレイするか」を実証した研究の系統的サーベイ未完。
- LLM エージェントの「実効的なメモリー長」を測定する方法論は未確立 ([[motoki-2026-axelrod-ai-pd-tournament-research-idea]] の方法論的課題)。
