---
title: "Punitive Option (両プレイヤー同時最低利得状態の存在)"
tldr: "2026-05-26 セッションで抽出された分析概念。反復ゲームにおいて「両プレイヤーが同時に最低利得を取る状態」が存在し、それが自然な punitive 均衡として機能すること。Press-Dyson の ZD 戦略分析が成立するための隠れた前提条件であり、PD と UG はこれを持ち、TG はこれを持たない。Yamagishi の assurance / commitment relationship の数学的本体。"
date_created: 2026-05-26
date_modified: 2026-05-26
type: concept
tags: [research, game-theory, prisoners-dilemma, ultimatum-game, trust-game, assurance, mathematical-modeling]
sources: ["[[zd-spectrum-as-yamagishi-axis]]"]
explored: false
confidence: medium
---

# Punitive Option (両プレイヤー同時最低利得状態)

> Stub. 反復ゲームの分析概念。Press-Dyson の ZD 戦略が機能するための隠れた前提条件として、2026-05-26 セッションで抽出された。

## 定義

**Punitive option** とは、反復ゲームにおいて、joint action の特定状態において **両プレイヤーが同時に自分の payoff 最低値を取る** 状態。すなわち $(\pi_X^{\min}, \pi_Y^{\min})$ という payoff pair が、ある joint action $(a_X^*, a_Y^*)$ で実現される状態。

## 各ゲームでの存在/不在

| ゲーム | Punitive option | 該当状態 |
|--------|-----------------|----------|
| [[prisoners-dilemma\|PD]] | **存在** | (D, D) で両者 $P$ |
| [[ultimatum-game\|UG]] / [[sdiug\|SDIUG]] | **存在** | (U, Reject) で両者 0 |
| [[trust-game\|TG]] / [[sditg\|SDITG]] | **不在** | Receiver の y=0 では Sender 損だが Receiver は得 |

## Press-Dyson 分析における役割

[[press-dyson-2012-zd-strategies|Press & Dyson (2012)]] の ZD-extortion 戦略は、(P, P) という punitive 均衡を起点として線形拘束 $s_X - P = \chi(s_Y - P)$ を強制する。Y の最適応答は acquiesce か punitive 帰結 ((P, P) に落ちる) かの二者択一になり、これが [[ultimatum-game|UG]] の Responder の選択構造と同型。

つまり **punitive option の存在が、ZD-extortion を UG 化する代数的機構の本体**:

- PD は punitive option を持つ → ZD-extortion で UG 化可能 (Press-Dyson)
- SDIUG も punitive option を持つ → ZD-extortion で一発 UG に reduce ([[sdiug]] 分析)
- TG / SDITG は punitive option を持たない → ZD は適用できるが意味のある変換を生まない

これが [[zd-spectrum-as-yamagishi-axis]] の中心仮説 (ZD は assurance 構造の再編成演算子) の根拠。

## Yamagishi 理論との対応

Yamagishi (1998, 2011) の [[assurance|assurance (安心)]] の数学的本体は、まさに punitive option の存在:

- Assurance = 相手の裏切りが costly になっているから安全 → punitive 帰結が制度的に保証されている
- [[commitment-relationships|Commitment relationship]] = punitive option を活用した相互抑止構造
- [[general-trust|一般信頼]] = punitive option **なし** に協力期待を持つ能力

したがって、本概念は **assurance の数学的等価物**として機能する。

## 関連ページ

- [[zd-spectrum-as-yamagishi-axis]] (中心 synthesis、本概念が key role)
- [[zero-determinant-strategy]] (本概念に依存する戦略族)
- [[press-dyson-2012-zd-strategies]] (本概念が暗黙に活用されている原論文)
- [[assurance]] / [[trust]] / [[commitment-relationships]] (Yamagishi 概念)
- [[emancipation-theory-of-trust]] (punitive option からの解放)
- [[prisoners-dilemma]] (代表的な punitive option を持つゲーム)
- [[trust-game]] (代表的な punitive option を持たないゲーム)

## Data gaps

- 「Punitive option」の概念が反復ゲーム文献 (Mailath-Samuelson 系列 / Folk theorem 系列) でどう扱われているか
- 形式定義の精密化 (「同時最低利得」の数学的記述、unique か否か、Pareto 順序との関係)
- Punitive option を持つ全ゲームクラスの characterization
- N-person 拡張 (3人以上で「全員同時最低」をどう定義するか)
- Stag Hunt や Chicken など他の 2×2 ゲームでの punitive option の有無の分類
