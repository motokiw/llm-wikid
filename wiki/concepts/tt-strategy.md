---
title: "TT 戦略 (Trust-Transforming Strategy)"
tldr: "Motoki Watabe の研究仮説概念 (2026-05-26)。反復囚人のジレンマ (IPD) において、相手 Y の最適応答が信頼ゲーム (TG) の Receiver の最適応答と payoff 構造的に同型になるような X の memory-1 戦略。Press & Dyson (2012) の ZD-extortion が IPD を UG に変換するのに対し、TT 戦略は IPD を TG に変換することを目標とする。存在の有無は未解決問題。"
date_created: 2026-05-26
date_modified: 2026-05-26
type: concept
tags: [research, game-theory, prisoners-dilemma, trust-game, zero-determinant, mathematical-modeling]
sources: ["[[motoki-2026-zd-trust-game-research-idea]]"]
explored: false
confidence: low
---

# TT 戦略 (Trust-Transforming Strategy)

> Stub. Motoki Watabe の研究仮説概念。詳細な理論的位置づけは [[zd-spectrum-as-yamagishi-axis]] 参照。

## 定義

**TT 戦略 (Trust-Transforming strategy)** とは、反復囚人のジレンマ ([[iterated-prisoners-dilemma|IPD]]) において、X の memory-1 戦略のうち以下を満たすもの:

- 相手 Y の最適応答が、[[trust-game|信頼ゲーム]] の Receiver の最適応答と payoff 構造的に同型になる
- ただし、X 自身は punitive option (相互最低利得状態を生む構造) に依存しない
- すなわち、$p_4 = 1$ (相互裏切り後も C を出す) を含む特殊な ZD 戦略族の極限

## 位置づけ

[[press-dyson-2012-zd-strategies|Press & Dyson (2012)]] が発見した [[zero-determinant-strategy|ZD-extortion 戦略]] は、IPD を Ultimatum Game (UG) に変換する。TT 戦略は同様の論法で、**IPD を Trust Game (TG) に変換する** ことを目標とする。

[[zd-spectrum-as-yamagishi-axis]] の枠組みでは、TT 戦略は ZD-spectrum (Extortion → TFT → Generous → TT) の右端に位置し、Yamagishi の [[emancipation-theory-of-trust|emancipation theory]] における「[[assurance|assurance]] からの解放」の数学的等価物候補。

## 存在問題

**TT 戦略は存在するか?** これが Motoki Watabe の研究の中心問題 ([[motoki-2026-zd-trust-game-research-idea]])。

### 困難の本質

[[trust-game|TG]] には [[punitive-option|punitive option]] (両プレイヤーが同時に最低利得になる状態) が存在しない。Press-Dyson の代数的トリックは、IPD の (P, P) 均衡を活用して二者択一構造を強制することに本質的に依存する。したがって、TT 戦略の存在を示すには Press-Dyson の枠を本質的に越える数学が必要。

### 3つの研究戦略

1. **直接攻略**: punitive option なしで TT 戦略を構成する新数学
2. **橋頭堡攻略**: TG with optional rejection を経由
3. **逆方向**: TT 戦略の **非存在** を impossibility theorem として証明

詳細は [[zd-spectrum-as-yamagishi-axis]] 参照。

## 関連ページ

- [[zero-determinant-strategy]] (TT 戦略はその拡張仮説)
- [[trust-game]] (変換先のゲーム)
- [[prisoners-dilemma]] / [[iterated-prisoners-dilemma]] (変換元のゲーム)
- [[punitive-option]] (TT 戦略が依存しない構造)
- [[zd-spectrum-as-yamagishi-axis]] (本研究の中心 synthesis)
- [[emancipation-theory-of-trust]] (心理学的等価物)
- [[sditg]] (修正 TG 構成、戦略 B 関連)

## Data gaps

- TT 戦略の存在/非存在の証明
- TT 戦略のパラメータ空間 (存在する場合) の幾何的特徴づけ
- TT 戦略と Stewart-Plotkin Generous ZD の関係 (proper subset か別クラスか)
- TG with optional rejection での ZD 戦略の構造
