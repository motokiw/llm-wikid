---
title: "SDIUG (Symmetric Discrete Iterated Ultimatum Game)"
tldr: "2026-05-26 セッションで構成された反復対称二値版の最後通牒ゲーム。Press-Dyson 流の ZD 分析を適用可能。発見: PD と同じく ZD-extortion 戦略が存在し、長期動態が一発 UG に reduce する。これにより「UG は ZD-extortion の universal attractor か」という仮説が浮上。"
date_created: 2026-05-26
date_modified: 2026-05-26
type: concept
tags: [research, game-theory, ultimatum-game, iterated-game, zero-determinant, mathematical-modeling]
sources: ["[[zd-spectrum-as-yamagishi-axis]]"]
explored: false
confidence: low
---

# SDIUG (Symmetric Discrete Iterated Ultimatum Game)

> Stub. Press-Dyson 分析を UG に適用するために構成した修正反復ゲーム。詳細導出は MotokiOps 側 (`01 - PROJECTS/zd-trust-game/notes/sdiug-press-dyson-analysis.md`)。

## 定義

**SDIUG (Symmetric Discrete Iterated Ultimatum Game)** とは、標準的な one-shot [[ultimatum-game|Ultimatum Game]] に以下3つの修正を加えて構成される、Press-Dyson 流の ZD 分析が適用可能な反復ゲーム:

1. **反復化** (Iteration): 標準 UG を有限回反復
2. **離散化** (Discretization): Proposer の offer を {F (fair), U (unfair)} の2値に制限
3. **対称化** (Symmetrization): 役割スワップ反復、または Double UG (両者が同時に Proposer + Responder)

これにより 4状態構造 (F,A), (F,O), (U,A), (U,O) と memory-1 戦略空間 [0,1]^4 が定義され、Press-Dyson の代数的トリックが適用可能になる。

## 主要結果 (2026-05-26 暫定計算)

### SDIUG 固有の構造制約

状態 (F,A) と (F,O) が payoff 同一なため、ZD 戦略は **$p_1 = p_2$** の制約を自動的に満たす。ZD 戦略空間は $[0,1]^4$ の真部分集合 (3次元超平面) に縮約される。

### Extortion 戦略の存在

$\chi \in [13/7, 4] \approx [1.86, 4]$ の範囲で ZD-extortion 戦略が存在。PD と違い χ に上限がある (fair offer と unfair offer の payoff 差が構造的に制約する)。

### Extortion 線は (0, 0) を通る

$\gamma = 0$ の選択により、線形拘束は $s_X = \chi s_Y$ (原点を通り傾き $\chi$)。原点 (0, 0) は SDIUG の punitive 均衡 = 状態 (U, O) = unfair-rejected。これは PD で extortion 線が (P, P) を通るのと同型。

### 一発 UG への reduce

P2 (Responder) の最適応答は二者択一: acquiesce ($s_Y > 0$ on the line) か always-reject ($(0, 0)$)。これは一発 UG の Responder の状況と完全同型。**反復 SDIUG の ZD-extortion は一発 UG に reduce する**。

## ZD-attractor 仮説への含意

PD と SDIUG が両方とも ZD-extortion を介して一発 UG に reduce することから、**UG は punitive 均衡を持つ任意の反復ゲームの ZD-extortion attractor** という仮説が浮上 ([[zd-spectrum-as-yamagishi-axis]] 戦略 D 参照)。

[[sditg|SDITG]] は punitive 均衡を持たないため、この attractor の外にある。

## 関連ページ

- [[ultimatum-game]] (元ゲーム)
- [[zero-determinant-strategy]] (適用された分析手法)
- [[zd-spectrum-as-yamagishi-axis]] (中心 synthesis)
- [[sditg]] (対応する Trust Game の修正版)
- [[punitive-option]] (本ゲームが持つ構造)
- [[press-dyson-2012-zd-strategies]] (原論文)

## Data gaps

- 完全対称版 SDIUG (双方が同時に Proposer + Responder) での詳細計算 (本概念は One-sided 版に基づく)
- $\chi$ の上限 4 の一般化 (任意の fair/unfair payoff 設定での閉形式)
- SDIUG での Generous ZD と TFT analog の存在
- 心理学実験での SDIUG の実証研究の有無
