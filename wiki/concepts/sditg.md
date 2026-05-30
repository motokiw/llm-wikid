---
title: "SDITG (Symmetric Discrete Iterated Trust Game)"
tldr: "2026-05-26 セッションで構成された反復対称二値版の信頼ゲーム。Press-Dyson の ZD 分析を TG に適用可能にするための舞台修正。標準 TG (one-shot, 連続戦略, 非対称) の3前提を覆して4状態構造を作る。ただし punitive 均衡が構造的に欠如するため、ZD-extortion による UG-attractor への reduce は起きないと予想。"
date_created: 2026-05-26
date_modified: 2026-05-26
type: concept
tags: [research, game-theory, trust-game, iterated-game, zero-determinant, mathematical-modeling]
sources: ["[[zd-spectrum-as-yamagishi-axis]]"]
explored: false
confidence: low
---

# SDITG (Symmetric Discrete Iterated Trust Game)

> Stub. Press-Dyson 分析を Trust Game に適用するために構成した修正反復ゲーム。詳細導出は MotokiOps 側 (`01 - PROJECTS/zd-trust-game/notes/zd-existence-in-trust-game.md`)。

## 定義

**SDITG (Symmetric Discrete Iterated Trust Game)** とは、標準的な one-shot [[trust-game|信頼ゲーム (Berg-Dickhaut-McCabe 1995)]] に以下3つの修正を加えて構成される、Press-Dyson 流の ZD 分析が定義可能な反復ゲーム:

1. **反復化** (Iteration): 標準 TG を有限回反復 (King-Casas et al. 2005 の multi-round TG を参照)
2. **離散化** (Discretization): Sender の送金を「全額 (S)」or「送らない (¬S)」の2値に、Receiver の返却を「均等 (R)」or「独占 (¬R)」の2値に制限
3. **対称化** (Symmetrization): 役割スワップ反復、または Double TG (両者が同時に Sender + Receiver)

これにより 4状態構造と memory-1 戦略空間 [0,1]^4 が定義され、Press-Dyson の代数的トリックが「動く」状態になる。

## 重要な構造的限界: punitive 均衡の欠如

標準 TG の本質的特徴は、Receiver に [[punitive-option|punitive option]] が存在しないこと。Receiver の y = 0 (独占) は Sender を損させるが Receiver は kx を全取り、罰として機能しない。

SDITG でもこの構造は保持される: Receiver が「独占」を選んでも自分は最大利得を得る。結果、SDITG には **両プレイヤーが同時に最低利得になる状態 (PD の DD、SDIUG の (U,O) の analog) が存在しない**。

## ZD 分析への含意

Press-Dyson の代数自体は SDITG で「動く」(同じ列演算 $\tilde{\mathbf{p}} = C_1 + C_2$ が q 非依存)。しかし:

- ZD-extortion 戦略を構成しても、Y の最適応答は「acquiesce か punitive 帰結か」の二者択一にならない
- ZD-extortion 線が通る「punitive 均衡点」が SDITG に存在しないため、UG-attractor への reduce が起きない
- これが「ZD は SDITG には作用するが、UG 化を生まない」という結論につながる

## A 問題と B 問題の区別

[[zd-spectrum-as-yamagishi-axis]] で議論したように、TG での ZD 関連問題は2つに分かれる:

| 問題 | 内容 | 状況 |
|------|------|------|
| **A 問題** | SDITG に ZD 戦略は存在するか | おそらく Yes (代数は動く) |
| **B 問題** | IPD 内の戦略で IPD を TG 様に変換できるか = [[tt-strategy]] の存在 | **未解決 (Motoki の研究)** |

SDITG は A 問題の舞台。Motoki の本研究は B 問題なので、SDITG は **中間ステップ** または **対比対象** として利用される。

## 関連ページ

- [[trust-game]] (元ゲーム)
- [[zero-determinant-strategy]] (適用される分析手法)
- [[zd-spectrum-as-yamagishi-axis]] (中心 synthesis)
- [[sdiug]] (対応する UG の修正版、対比対象)
- [[punitive-option]] (本ゲームが持たない構造)
- [[tt-strategy]] (B 問題の中心概念)

## Data gaps

- SDITG での完全な ZD 戦略空間の characterization
- 二値化 (S/¬S, R/¬R) の payoff 設定の標準化
- 対称化 (a) 役割スワップ vs (b) Double TG の選択の根拠
- King-Casas et al. (2005) や Cox (2004) の binary/iterated TG との具体的な比較
- 心理学実験での SDITG の実証可能性
