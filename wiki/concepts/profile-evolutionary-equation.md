---
title: "Profile Evolutionary Equation (PEE)"
tldr: "Cheng & Li 2024 が Semi-Tensor Product を用いて導出した、反復有限ゲームのプレイヤー行動プロファイルが Markov 的に進化するかを表す代数方程式。ZD 戦略の N 人非対称ゲーム拡張の出発点として機能。"
date_created: 2026-05-28
date_modified: 2026-05-28
type: concept
tags: [game-theory, mathematics, control-theory]
sources: ["[[cheng-li-2024-zd-networked-repeated-games]]"]
explored: false
confidence: low
---

# Profile Evolutionary Equation (PEE)

[[daizhan-cheng|Daizhan Cheng]] と [[changxi-li|Changxi Li]] が [[cheng-li-2024-zd-networked-repeated-games]] (Sci. China Inf. Sci. 2024) で提示した、**反復有限ゲームのプレイヤー行動プロファイルの Markov 進化を、[[semi-tensor-product|Semi-Tensor Product (STP)]] を使って単一の代数方程式に書き下したもの**。

## 役割

PEE は **N 人非対称行動空間** ([[zero-determinant-strategy|ZD 戦略]]) の N 人 / NRG 拡張の **出発点**。Press-Dyson 2012 の 2人 memory-one + Markov 行列 M(p, q) の枠組みを、STP を経由して任意の N 人非対称設定に一般化する役割を担う。

## Data gaps

- PEE の具体的な数式表現を本 concept ページに展開していない。Cheng-Li 2024 の本文 PDF を取得して、PEE の閉形式を書き出すことが next action。
- PEE と Press-Dyson の M(p, q) との対応関係 (2人対称ケースでは PEE が M に縮約されるはず) を整理していない。
- PEE が他の N 人ゲーム拡張 (Hilbe et al. 2014 PNAS, Ueda & Tanaka 2020) とどう関連するかは未整理。

## 関連ページ

- [[cheng-li-2024-zd-networked-repeated-games]] (PEE の出典)
- [[semi-tensor-product]] (PEE の数学的道具)
- [[zero-determinant-strategy]] (PEE が ZD 拡張に使われる)
- [[networked-repeated-games]] (PEE の応用先)
