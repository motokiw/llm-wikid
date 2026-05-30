---
title: "Semi-Tensor Product (STP)"
tldr: "Daizhan Cheng が開発した行列演算の拡張。次元の異なる行列同士の積を定義し、Boolean ネットワーク・有限ゲーム・論理動力学などの離散系を通常の線形代数で扱える形に変換する。Cheng & Li 2024 はこれを使って ZD 戦略を N 人非対称ネットワーク反復ゲームに拡張した。"
date_created: 2026-05-28
date_modified: 2026-05-28
type: concept
tags: [mathematics, linear-algebra, control-theory, game-theory]
sources: ["[[cheng-li-2024-zd-networked-repeated-games]]"]
explored: false
confidence: low
---

# Semi-Tensor Product (STP)

[[daizhan-cheng|Daizhan Cheng]] が 2007 年以降開発してきた、**次元の異なる行列同士の積を定義する** 行列代数の拡張。STP により、Boolean ネットワーク、有限ゲーム、論理動力学などの離散系を通常の線形代数の操作で扱える形に変換できる。

## 主要教科書

- Cheng, Qi & Li 2011, *Analysis and Control of Boolean Networks: A Semi-tensor Product Approach* (Springer)
- Cheng, Qi & Zhao 2012, *An Introduction to Semi-tensor Product of Matrices and its Applications* (World Scientific)
- Cheng, Wu & Zhao 2021, "A comprehensive survey on STP approach to finite games" (*J. Syst. Sci. Complex.* 34: 1666-1680)

## ZD 戦略への応用

[[cheng-li-2024-zd-networked-repeated-games]] (Sci. China Inf. Sci. 2024) で、STP を用いて以下を導出:

1. **Profile Evolutionary Equation (PEE)**: 反復有限ゲームのプレイヤー行動プロファイルが Markov 的にどう進化するかを単一の代数方程式で表現
2. **N 人非対称行動空間での ZD 戦略の設計公式と存在条件**
3. **Networked Repeated Games への応用** (fictitious opponent player 概念)

## 直感的な解説

通常の行列積 A · B は A の列数 = B の行数を要求する。STP は次元が違っても、最小公倍数を使って拡張・縮約することで積を定義する。これにより、Boolean 状態 (∈ {0, 1}^n) の遷移を線形代数で書ける形に変換できる。

## 関連ページ

- [[cheng-li-2024-zd-networked-repeated-games]] (本 Wiki への入口)
- [[daizhan-cheng]] (主要研究者)
- [[changxi-li]] (Cheng の協力者)
- [[zero-determinant-strategy]] (本 concept の応用先)
- [[networked-repeated-games]] (応用領域)
- [[profile-evolutionary-equation]] (STP から導出される ZD 拡張の出発点)

## Data gaps

- Cheng の STP 教科書 (Springer 2011 / World Scientific 2012) を本 Wiki に未収録。理論的背景として読む価値あるが優先度は中程度。
- STP の数学的定義 (具体的な積の規則) を本 concept ページに展開していない。Cheng-Li 2024 を理解するなら最小限の数式を本ページに足す価値あり。
- STP が他分野 (人工生命、遺伝子制御、社会ネットワーク) でどう使われているかの広がりは未整理。
