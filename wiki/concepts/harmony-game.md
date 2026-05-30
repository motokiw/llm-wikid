---
title: "Harmony game (協調ゲーム)"
tldr: "2×2 ゲームで協力 C が両者の支配戦略となり、(D,D) が Nash 均衡ですらない「ジレンマなき」ゲーム。順序は R>T かつ S>P (例 R>T>S>P)。EIOC 三ゲーム梯子の終点で、罰均衡 (D,D) の消滅 = 山岸の一般信頼の数学的実体。"
date_created: 2026-05-29
date_modified: 2026-05-29
type: concept
tags: [game-theory, prisoners-dilemma, mathematical-modeling, research, trust]
sources: ["[[eioc-three-game-ladder]]", "[[zd-spectrum-as-yamagishi-axis]]"]
explored: false
confidence: medium
---

# Harmony game (協調ゲーム)

## 一行定義

2×2 対称ゲームのうち、協力 $C$ が両者にとって**支配戦略**で、$(C,C)$ が唯一の Nash 均衡かつ Pareto 最適となる「社会的ジレンマが存在しない」ゲーム。

## 定義(順序条件)

利得 $(R,S,T,P)$(自分が C の行で相手 C/D に $R/S$、D の行で $T/P$)について、$C$ が $D$ を支配する条件は **$R>T$ かつ $S>P$**。典型順序は $R>T>S>P$。

[[prisoners-dilemma|PD]]($T>R>P>S$)と対比すると、PD は2つの不等号が逆。Harmony では:

- 相手が C なら C が得($R>T$): 協力者を裏切る誘惑が消える。
- 相手が D でも C が得($S>P$): 裏切り者から身を守る動機が消える。$(D,D)$ は $D$ への最適応答が $C$ となるため **Nash 均衡でなくなる**。

## EIOC 三ゲーム梯子での位置

[[eioc]] の高 stake stage game $(R',S',T',P')=(R+\delta, S-\sigma, T+\tau, P)$ が Harmony になる条件は **$\delta>(T-R)+\tau$(条件α)かつ $\sigma<S-P$(条件β)**。$\sigma>0$(裏切り=深刻な損失)のままだと条件βが破れ、到達するのは [[stag-hunt-game|Stag Hunt(安心)]] 止まり。Harmony 化 = 罰均衡 $(D,D)$ の消滅 = [[general-trust|一般信頼]] の数学的実体。詳細は [[eioc-three-game-ladder]]。

罰均衡が消えるため、そこに作用していた [[zero-determinant-strategy|ZD]]-extortion も無力化する([[zd-extortion-decay]])。

## 関連ページ

- [[stag-hunt-game]](梯子の中間。$(D,D)$ がまだ Nash)
- [[prisoners-dilemma]] / [[iterated-prisoners-dilemma]](梯子の起点)
- [[eioc]] / [[eioc-three-game-ladder]] / [[zd-spectrum-as-yamagishi-axis]]
- [[general-trust]] / [[assurance]] / [[trust-game]]
- [[harmony-seeking]](別概念。文化心理学の harmony 志向であり本ゲーム型とは無関係 — 混同注意)

## Counter-arguments

- **「ジレンマなき = つまらない」**: 行動層は自明だが、研究上の関心は (a) stake 選択層に残る信頼問題、(b) そこへ至る相転移軌道、(c) extortion の消滅。Harmony 自体でなく「PD からそこへ至る道」が主題。
- **TG ではなく Harmony**: 対称 stake 拡張の自然な終点は Harmony であって [[trust-game|TG]] ではない。真の TG は役割非対称が必要。

## Data gaps

- 行動層 Harmony と stake 選択層(依然 Stag Hunt 型)を結合した2層ゲームの均衡分析。
- Harmony 到達の2経路(Stag Hunt 経由 / Chicken 経由)の進化動学的選好([[eioc-three-game-ladder]] §6.5)。
