---
title: "Stag Hunt game (鹿狩りゲーム / assurance game / 安心ゲーム)"
tldr: "2×2 ゲームで (C,C) と (D,D) がともに Nash 均衡となる協調ゲーム。順序 R>T>P>S。協力は「相手も協力すると信じるとき」のみ最適 = 信念依存。山岸の assurance (安心) の数学的等価物で、EIOC 三ゲーム梯子の中間段 (PD と Harmony の間)。"
date_created: 2026-05-29
date_modified: 2026-05-29
type: concept
tags: [game-theory, prisoners-dilemma, mathematical-modeling, research, trust, assurance]
sources: ["[[eioc-three-game-ladder]]", "[[zd-spectrum-as-yamagishi-axis]]"]
explored: false
confidence: medium
---

# Stag Hunt game (鹿狩り / assurance game / 安心ゲーム)

## 一行定義

2×2 対称ゲームのうち、$(C,C)$ と $(D,D)$ がともに純粋戦略 Nash 均衡となる協調ゲーム。協力 $(C,C)$ は payoff-dominant だが、$(D,D)$ が risk-dominant になりうる。**協力は「相手も協力する」という信念に依存**する。

## 定義(順序条件)

順序 **$R>T>P>S$**。[[prisoners-dilemma|PD]]($T>R>P>S$)との違いは $R>T$(協力者を裏切る誘惑が消えた)。一方 $P>S$ は維持されるため、相手が D のときは D が最適 → $(D,D)$ は依然 Nash。すなわち「裏切り者から身を守る動機」は残る。

replicator 動学では協力頻度に**双安定**の basin 境界 $x^*=\dfrac{P-S}{(R-T)+(P-S)}$ が現れ、$x>x^*$ なら協力が固定、$x<x^*$ なら裏切りが固定。

## 山岸軸での意味

Stag Hunt = **assurance game(安心ゲーム)** で、まさに [[assurance|安心]] の数学的等価物。$(D,D)$ という罰均衡が残り、協力が相互抑止と信念に支えられる構造は [[commitment-relationships|commitment relationship]] の代表例。[[general-trust|一般信頼]] とは区別される(信頼は構造的保護なしに脆弱性を引き受ける)。

## EIOC 三ゲーム梯子での位置

[[eioc]] の高 stake stage game が **$\delta>(T-R)+\tau$(条件α)だが $\sigma>S-P$(条件β不成立)** のとき Stag Hunt になる。現行 EIOC の $\sigma>0$ 設定はここに留まる。さらに $\sigma<S-P$ まで下方リスクを下げると [[harmony-game|Harmony]] へ相転移し $(D,D)$ が消滅する。詳細は [[eioc-three-game-ladder]]。

## 関連ページ

- [[prisoners-dilemma]](梯子の起点、$T>R$)/ [[harmony-game]](梯子の終点、$(D,D)$ 消滅)
- [[eioc]] / [[eioc-three-game-ladder]] / [[zd-spectrum-as-yamagishi-axis]]
- [[assurance]] / [[commitment-relationships]] / [[general-trust]]
- [[zd-extortion-decay]](Stag Hunt では extortion がまだ可能、Harmony で消滅)

## Counter-arguments

- **risk-dominance vs payoff-dominance**: $(C,C)$ が payoff-dominant でも risk-dominant とは限らず、進化的に $(D,D)$ へ落ちうる。「安心があれば協力する」は basin 条件付き。
- **assurance との同一視の限界**: ゲーム型の一致は構造のレベル。山岸の安心は心理・制度的概念で、写像は synthesis が担う。

## Data gaps

- basin $x^*$ が EIOC パラメータ $(\delta,\sigma,\tau)$ でどう動くかの感度(部分的に [[eioc-three-game-ladder]] §6.5 で数値化済み)。
- stake 選択層が Stag Hunt 型である点と行動層の型の相互作用。
