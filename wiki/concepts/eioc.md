---
title: "EIOC (Extended IPD with Opportunity Cost)"
tldr: "Motoki Watabe の研究仮説モデル (2026-05-28)。反復囚人のジレンマに「stake 選択 (低 stake = 現在のペイオフ空間 / 高 stake = 機会費用先の高ペイオフ空間)」を追加した拡張ゲーム。Press-Dyson の ZD 分析を16状態に拡張すると、TT 戦略 (PD を TG 様に変換する戦略) が EIOC では具体的に存在可能になる。Yamagishi emancipation theory of trust の数学的等価物としての中心モデル候補。"
date_created: 2026-05-28
date_modified: 2026-05-28
type: concept
tags: [research, game-theory, prisoners-dilemma, trust-game, zero-determinant, opportunity-cost, mathematical-modeling]
sources: ["[[zd-spectrum-as-yamagishi-axis]]"]
explored: false
confidence: low
---

# EIOC (Extended IPD with Opportunity Cost)

> Stub. Motoki Watabe の研究仮説モデル。詳細導出は MotokiOps 側 (`01 - PROJECTS/zd-trust-game/notes/eioc-opportunity-cost-extension.md`)。

## 定義

**EIOC (Extended IPD with Opportunity Cost)** とは、標準的な [[iterated-prisoners-dilemma|反復囚人のジレンマ]] に「stake 選択」を追加した拡張反復ゲーム。

各ラウンドで、各プレイヤーは2つの選択を同時に行う:

- **行動選択** $a_X \in \{C, D\}$ (従来通り)
- **stake 選択** $c_X \in \{0, 1\}$
  - $c_X = 0$ = 低 stake = 現在のペイオフ空間
  - $c_X = 1$ = 高 stake = 機会費用先の高ペイオフ空間

1ラウンドの joint action は16状態、memory-1 戦略は16-dim ベクトル。

## ペイオフ構造

- **低 stake (c_X = c_Y = 0)**: 標準 IPD ペイオフ $(R, S, T, P)$
- **高 stake 両者選択 (c_X = c_Y = 1)**: 拡張ペイオフ $(R+\delta, S-\sigma, T+\tau, P)$
  - $\delta > 0$: trust dividend
  - $\sigma > 0$: 高 stake で裏切られたときの深刻な損失
  - $\tau > 0$: 裏切りの誘惑増加
- **Stake mismatch**: 高 stake に飛び込んだ側は upgrade コスト $\kappa$ を支払うが利得は得られない

## 機会費用の本体

$$\Delta_{OC} = R' - R = \delta$$

この差が「現在の (低 stake) ペイオフ空間に留まることのもったいなさ」を構成する。

## なぜ IPD ⇒ TG 変換を可能にするか

EIOC で $c_X = 1$ を選ぶ行為は、信頼ゲームの Sender が x を送る行為と **構造的に同型**:

- 高 stake へのコミットは脆弱性の露出
- 相手も $c = 1$ を選ぶことに賭ける (信頼)
- 高 stake で裏切られたら $S'$ の深刻な損失 (punishment 機構なし)
- 成功すれば $\delta$ の dividend

そして重要な構造: 高 stake 側に罰機構が無くてもいい (「裏切られたら低 stake に戻る」だけ)。これが [[trust-game|TG]] の Sender 構造と完全に同型。

## ZD-spectrum の拡張

[[zero-determinant-strategy|ZD]] 戦略の Press-Dyson 同一性は16次元拡張で成立する (列演算自体は次元非依存)。EIOC での線形拘束は新規の幾何を持つ:

- 標準 ZD-extortion 風: $(P, P)$ を通る → 低 stake assurance
- TFT 風: 対角線 → 対称、両者高 stake 協力が optimum
- **新規 (EIOC 固有)**: $(R, R)$ を通り $(R', R')$ を指す線 → 低 stake assurance を放棄して高 stake trust に Y を誘導 = **[[tt-strategy|TT 戦略]] の具体的実体**

## Yamagishi emancipation theory との対応

[[emancipation-theory-of-trust|Yamagishi emancipation theory]] の中心命題「機会費用が高まる社会ほど一般信頼の効用が大きい」を、EIOC では:

$$\Delta_{OC} \text{ が大きい設定で、ZD 戦略が } (R, R) \to (R', R') \text{ への upgrade を Y の optimum にする}$$

として完全に formal 化できる。

## 既存研究との接続

EIOC は以下の既存モデルを統合する数学的フレーム:

- [[hayashi-yamagishi-1998-selective-play]] (selective play): OFT 戦略は EIOC の特殊ケース
- [[graser-fujiwara-greve-garcia-vanveelen-repeated-games-partner-choice]] (partner choice): endogenous phenotypic assortment が EIOC の dynamics に対応
- [[nakayachi-watabe-2005-restoring-trustworthiness]] (hostage posting): upgrade コスト $\kappa$ の心理学的実装

## 関連ページ

- [[zd-spectrum-as-yamagishi-axis]] (本 concept が更新する中心 synthesis)
- [[tt-strategy]] (EIOC で具体的に存在可能になる戦略族)
- [[zero-determinant-strategy]] (拡張される基底)
- [[trust-game]] (EIOC の高 stake 層が構造的同型)
- [[prisoners-dilemma]] / [[iterated-prisoners-dilemma]] (拡張元)
- [[punitive-option]] (EIOC では新たに「低 stake DD」と「unilateral upgrade」の2種類が登場)
- [[emancipation-theory-of-trust]] (本 concept の心理学的等価物)
- [[motoki-2026-zd-trust-game-research-idea]] (本研究プロジェクトの source)

## Data gaps

- EIOC の完全な formal 定義 (現状は骨子のみ)
- Press-Dyson の代数的トリックが16次元で具体的にどう動くかの検算
- Akin (2015) の ZD 戦略 characterization が EIOC に拡張可能か
- Stewart-Plotkin の Generous ZD が EIOC でどう振る舞うか
- $\delta, \sigma, \kappa$ の標準的な選び方 (パラメータ空間の正規化)
- EIOC を実装した LLM トーナメントの設計
- 心理学実験での EIOC の実証可能性
- 山岸俊男 (1998, 2011) の「機会費用」の operational definition と本モデルの $\Delta_{OC}$ の対応
- Nakayachi-Watabe (2005) の hostage posting の数学的定式化 ($\kappa$ との対応)

---

## 2026-05-29 更新: 主題を PD⇒TG から PD⇒Harmony へ転換

> [!warning] 上記「なぜ IPD⇒TG 変換を可能にするか」「TT 戦略」節は旧枠組み
> 研究主題を **PD ⇒ Harmony Game 変換** に転換した。対称 stake 拡張の自然な終点は [[trust-game|TG]] ではなく [[harmony-game|Harmony]] であり、構成的に存在定理が書ける(TT 戦略の存在に賭けるリスクを回避)。

### 致命的訂正: 現行 σ>0 では Harmony に届かない

高 stake stage game の型は2条件で決まる:

- 条件α: $R'>T' \iff \delta>(T-R)+\tau$(協力者を裏切る誘惑が消える → PD→[[stag-hunt-game|Stag Hunt]])
- 条件β: $S'>P' \iff \sigma<S-P\ (<0)$(裏切られても踏み倒し均衡を上回る → Stag Hunt→[[harmony-game|Harmony]])

上の「ペイオフ構造」は $\sigma>0$(裏切り=深刻な損失)なので $S'<P'$、条件βが永久に不成立。到達するのは **Stag Hunt(=安心)止まり**で Harmony ではない。**罰均衡 $(D,D)$ を溶かす主役は dividend $\delta$ ではなく下方リスク $\sigma$**。

### 3ゲーム梯子と ZD-extortion 減衰

機会費用上昇は $(\delta,\sigma)$ 平面上で **PD → Stag Hunt → Harmony** の相転移軌道を描く。Harmony で罰均衡が消えると ZD-extortion も無力化する([[zd-extortion-decay]]、$\chi_{\max}=(T'-P')/(S'-P')$)。「信頼」は行動層が Harmony 化しても **stake 選択層**(入る賭け)に再配置され、信頼閾値 $p^*=(R-S+\sigma)/(R-S+\sigma+\delta)$ がそこで作動。

詳細は [[eioc-three-game-ladder]]、文献照合は [[akin-hilbe-zd-anchor-verification]]。新規 source: [[hilbe-nowak-sigmund-2013-evolution-of-extortion]] / [[akin-2015-good-strategies-ipd]] / [[hilbe-traulsen-sigmund-2015-partners-or-rivals]]。
