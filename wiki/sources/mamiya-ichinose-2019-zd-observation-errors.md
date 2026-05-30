---
title: "Mamiya & Ichinose 2019: Strategies that enforce linear payoff relationships under observation errors in Repeated Prisoner's Dilemma game"
tldr: "Journal of Theoretical Biology 2019。観測エラー (相手の行動が確率 ε で誤認識される) が入った反復囚人のジレンマでも ZD 戦略が存在することを数理証明。さらに「自分と相手の利得を線形関係に強いる戦略」は ZD 戦略と無条件戦略 (AllC, AllD, RAND 等) の2種類のみに限られることを示した。著者は静岡大学の間宮安曇 (Mamiya Azumi) と一ノ瀬元喜 (Ichinose Genki)。"
date_created: 2026-05-28
date_modified: 2026-05-28
type: source
tags: [game-theory, evolutionary-game, ipd, zero-determinant, observation-error, research]
sources: []
original_url: "https://doi.org/10.1016/j.jtbi.2019.06.009"
explored: false
confidence: high
---

# Mamiya & Ichinose 2019: 観測エラー下での線形利得関係を強いる戦略

## ソース情報

- **著者**: 間宮 安曇 (Azumi Mamiya), 一ノ瀬 元喜 (Genki Ichinose)、静岡大学 大学院総合科学技術研究科 工学専攻 数理システム工学コース
- **掲載**: *Journal of Theoretical Biology*, 477: 63-76
- **発行**: 2019年9月
- **DOI**: 10.1016/j.jtbi.2019.06.009
- **元ファイル (Web Clipper)**: `raw/papers/Strategies that enforce linear payoff relationships under observation errors in Repeated Prisoner's Dilemma game.md` (本人による日本語解説、卒論ベースの研究ノートを Web 上で公開したもの。査読前ノートを著者自身が「誤りを含む場合があります」と明記)
- **言語**: 解説日本語 / 元論文英語
- **形式**: Research article (theoretical / mathematical biology)

## 主張の核

反復囚人のジレンマ ([[iterated-prisoners-dilemma|IPD]]) に **観測エラー** (相手の行動が確率 ε で逆のシグナルとして観測される、または両者に確率 ξ で同時にエラーが起きる) を導入したモデルで、以下を証明。

1. **観測エラー下でも ZD 戦略が存在する**: Press & Dyson (2012) のエラーなし設定で発見された [[zero-determinant-strategy|ZD 戦略]] は、観測エラー設定でも一般化可能。具体的には、エラー率を含む遷移行列 M を用いて Press-Dyson の行列式トリックを再走させると、相手の戦略 q に無関係に線形利得関係 αs_X + βs_Y + γ = 0 を強いる戦略 p が代数的に存在することを示した。
2. **線形利得関係を強いる戦略は2種類のみ**: 観測エラー下で「相手の戦略によらず自分と相手の利得を線形関係にする」戦略は、(a) **ZD 戦略**、(b) **無条件戦略** (前回の結果に無関係に確率 r で協力する戦略族。AllC、AllD、RAND を含む)、この2種類に限定される。これは "Only two types of strategies enforce linear payoff relationships" として CCS 2019 / ALIFE 2019 で発表された主要結果。
3. **Equalizer / Extortioner / Generous 戦略の存在条件と性質**: ZD 戦略の特殊ケースである [[equalizer-strategy|Equalizer]] (相手の利得を固定する戦略) は観測エラーありでも存在するが、相手の利得コントロール能力はエラー率上昇とともに低下する。一方、**[[extortioner-strategy|Extortioner]] (相手より常に多く得る戦略) は、観測エラー下では消失する**。代わりに、より弱い条件である **contingent extortion** のみが存在することを Hao らの先行研究と整合的に確認した。

## 数学的構造の骨格 (本人の解説ノートより)

- プレイヤー X の戦略は記憶1戦略 **p = (p_1, p_2, p_3, p_4)**。前回ラウンドの自分の行動 ∈ {C, D} と観測したシグナル ∈ {g, b} の組 (Cg, Cb, Dg, Db) に対する次回 C 選択確率。
- 期待利得ベクトルはエラー混合の影響で **S_X = (R_E, S_E, T_E, P_E)** に変形 (R_E = (1−ε−ξ)R + (ε+ξ)S、等)。
- 遷移行列 **M** はエラー率 ε, ξ, τ = 1 − 2ε − ξ を含む4×4行列。
- Press-Dyson と同様の代数操作 (v·f = D(p, q, f) の行列式表現) を経由して、ZD 条件 D(p, q, αS_X + βS_Y + γ1) = 0 を満たす p を q から独立に決められる範囲を特定。

## 既存知見への含意

### Press-Dyson 結果の頑健性証明

[[press-dyson-2012-zd-strategies|Press & Dyson 2012]] は完全観測下での結果だった。本論文は **「相手の行動が見えにくい現実世界 (カルテル、長距離通信、ノイズのある社会的相互作用) でも ZD 戦略は機能する」** を示した点で、ZD 理論の実用範囲を大きく拡げた。

### Extortion の脆弱性

Press-Dyson の最大の主張は extortion (相手より常に多く得る戦略) の存在だったが、**観測エラーがあると extortion は dominant strategy ではなくなる**。これは ZD 理論の「現実世界での意味」を考える上で決定的に重要な制約。Motoki の信頼研究との接続点でもある (人間が ZD-extortion に対抗できる理由として「観測がノイジー」が一つの説明軸になる)。

### Equalizer は生き残る

一方、Equalizer (相手の利得をある値に固定する戦略) はエラー下でも存在する。**コントロール能力は低下する**が、原理的には機能し続ける。これは「外部から相手の得点を制御したい設計者 (mechanism designer)」にとっては良いニュース。

### 線形性を強いる戦略の完全分類

「ZD 戦略 + 無条件戦略 = 線形利得関係を強いる戦略のすべて」という結果は、ZD 戦略空間の **代数的閉性** を示す重要な分類定理。これにより、「他にもっと良い線形支配戦略があるかも」という探索余地が closed になる。

## 関連する既存ページ

### ZD 戦略本体
- [[zero-determinant-strategy]] (本論文を契機に observation error 節を追加)
- [[press-dyson-2012-zd-strategies]] (原典、本論文の出発点)
- [[stewart-plotkin-2013-extortion-to-generosity]] (進化動学。本論文と相補的)

### IPD 周辺
- [[iterated-prisoners-dilemma]]
- [[prisoners-dilemma]]
- [[tit-for-tat]] (memory-one 戦略の代表)

### 本論文から派生する新規 stub
- [[mamiya-azumi]] (entity、静岡大)
- [[ichinose-genki]] (entity、静岡大)
- [[observation-error]] (concept)
- [[memory-one-strategy]] (concept)
- [[equalizer-strategy]] (concept)
- [[extortioner-strategy]] (concept)

### Motoki 研究案との接続
- [[motoki-2026-zd-trust-game-research-idea]] (信頼ゲーム変換研究案。本論文の「観測エラー下では extortion 消失」は、信頼ゲームの「相手の意図が観測できない」構造と数学的に近い)

## 評価と限界

### Strengths

- ZD 戦略の **頑健性検証 (robustness check)** として理論的に重要。観測エラーは現実世界の標準的フリクションなので、その下での結果は応用上の意味が大きい。
- 「線形利得関係を強いる戦略の完全分類」という分類定理は ZD 戦略空間の代数的構造を理解する基盤。
- Equalizer / Extortioner / Generous の細分化と、それぞれのエラー下での生存条件を個別に明らかにした。

### Limitations

- 著者自身が解説の冒頭で「査読前の研究ノートや卒論の内容をほぼそのまま載せているだけなので，誤りを含む場合があります．ご容赦ください」と明記。**正式な記述は J. Theor. Biol. 掲載版を参照すべき**。本ページの細かい技術的記述には保留が必要。
- 2人ゲーム + memory-one 戦略に限定。N 人化、longer memory は本論文では扱わない (Cheng & Li 2024 など別系統で拡張)。
- 観測エラーは独立かつ対称的に定式化されている (片方に確率 ε、両方に同時 ξ)。**現実の相互作用では非対称・相関的なエラー** がありうるが、その一般化は本論文では扱われていない。

## Counter-arguments

- **「観測エラーモデルが過度に単純化」**: 実世界の観測エラーは、シグナルの種類によって ε が変わる (例: defect は目立つので低 ε、cooperation はわかりにくく高 ε)、あるいは時間相関がある (連続して誤認識する)。本論文の i.i.d. エラー仮定はこれらを捨象している。反論: 数理モデル化のためには i.i.d. が出発点として妥当で、後続研究で拡張可能。
- **「Extortion の消失は理論的にではなく定義的に当然」**: Extortion の定義は「相手より常に多く得る」だが、エラー下では「常に」が確率1で成立しないことから定義上消失するのは自明、という批判もありうる。反論: 著者は単に消失を主張しているのではなく、より弱い contingent extortion なら存在することを示し、それと dominant extortion の境界を代数的に特定している。
- **「ZD 戦略は人間が実装できないので応用価値がない」**: ZD 戦略を取るには相手の戦略構造を理解した上で自分の (p_1, p_2, p_3, p_4) を高精度に置く必要がある。人間の認知ではこれは不可能。反論: ZD 戦略の応用は人間プレイではなく、メカニズム設計 (オンラインアルゴリズム、マルチエージェントシステム、AI vs AI) にある。観測エラー下でも ZD が機能することは、現実の AI システム設計に直接の含意を持つ。

## Data gaps

- 元論文 (J. Theor. Biol. 477: 63-76) の本文 PDF を `raw/papers/` に未収録 (本ページは著者本人の Web 解説ノートに依存)。
- Hao, Rong, Zhou 2015 *Phys. Rev. E* 91: 052803「Extortion under uncertainty: zero-determinant strategies in noisy games」を未収録。本論文と直接の先行研究。
- Mamiya & Ichinose 2020 bioRxiv「Zero-determinant strategies under observation errors in repeated games」(割引因子 + 観測エラーの両方を扱う後続論文) も同時 INGEST が望ましい (`mamiya-2020-zd-discount-factor-note.md` で扱う)。
- 「観測エラー下で extortion が消失」が、Motoki の信頼研究 (Yamagishi 2011 系列) や [[selective-play-paradigm]] とどう接続するかは未整理。

> [!info] 本ページの位置づけ
> 2026-05-28 INGEST。Active Research Threads「反復囚人のジレンマにおけるZD戦略の研究の最新動向」スレッドに追加。`zero-determinant-strategy.md` の Data gaps「観測エラー下での ZD 戦略の挙動」(暗黙) を解消。次の一手は (1) 元論文 PDF を Sunway 図書館経由で取得、(2) Hao et al. 2015 を INGEST、(3) [[motoki-2026-zd-trust-game-research-idea]] と本論文を接続する synthesis ページを作成。
