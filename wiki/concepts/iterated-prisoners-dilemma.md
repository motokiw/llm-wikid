---
title: "Iterated Prisoner's Dilemma (反復囚人のジレンマ, IPD)"
tldr: "同じ 2 人プレイヤーが [[prisoners-dilemma|囚人のジレンマ]] を複数回繰り返すゲーム。1 回限りのジレンマと異なり、未来のラウンドが現在の defection を抑止する 'shadow of the future' が働き、協力が均衡解として成立しうる。[[axelrod-1984-evolution-of-cooperation|Axelrod 1984]] の 2 トーナメントを通じて、[[tit-for-tat|TFT]] が代表的協力戦略として確立された。"
date_created: 2026-05-23
date_modified: 2026-05-23
type: concept
tags: [research, game-theory, prisoners-dilemma, repeated-game]
sources: ["[[axelrod-1984-evolution-of-cooperation]]", "[[press-dyson-2012-zd-strategies]]"]
explored: false
confidence: high
---

# Iterated Prisoner's Dilemma (反復囚人のジレンマ)

## 一行定義

**同じ 2 人プレイヤーが [[prisoners-dilemma|PD]] を複数回繰り返すゲーム**。1 回限りの PD では defect が支配戦略だが、IPD では将来のラウンドが現在の判断に影響を与える (shadow of the future)。

## 標準ペイオフ構造

各ラウンドのペイオフ:
- T (Temptation): 1 人だけ defect、最高得点
- R (Reward): 両者 cooperate
- P (Punishment): 両者 defect
- S (Sucker): 1 人だけ cooperate、最低得点

制約: **T > R > P > S** かつ **2R > T + S** (双方協力が交互裏切りより良い)

## 重要パラメータ: w (discount parameter)

将来ラウンドの現在価値割引率。
- w = 0: 1 回限り → defect が支配戦略
- w → 1: 無限反復 → 多様な均衡 (folk theorem)
- **w が十分大きいとき、[[tit-for-tat|TFT]] は ESS (進化的安定戦略) になりうる**。

## ゲーム設計のバリエーション

- **Fixed length**: ラウンド数を事前公開 → 最終ラウンドから逆induction で全 defect (Selten 1978)。本Wiki 既存 [[prisoners-dilemma]] 参照。
- **Probabilistic continuation**: 各ラウンド後に確率 w で続行 → folk theorem 適用、協力均衡可能。Axelrod 1984 はこの設計を採用。
- **Noise**: 意図しない miscoordination (誤認識・誤実行) の確率 → TFT の脆弱性が顕在化。

## Axelrod トーナメントの設計

[[axelrod-1984-evolution-of-cooperation|Axelrod (1984) Ch.2]]:
- ラウンド数: 200 ラウンド (公表)
- ペイオフ: T=5, R=3, P=1, S=0 (標準値)
- 総当たり戦
- 第1回 14 戦略、第2回 62 戦略

## 後続発展

- **Nowak & Sigmund (1992)** *Nature*: ノイズ下では Generous TFT と Win-Stay Lose-Shift (Pavlov) が TFT を凌駕。
- **Press & Dyson (2012)** *PNAS*: [[zero-determinant-strategy|Zero-Determinant 戦略]]の発見。TFT を支配可能。詳細は [[press-dyson-2012-zd-strategies]]。
- **Imhof, Fudenberg & Nowak (2007)**: Evolution of preferences in IPD。
- **LLM agent 時代 (2023-)**: Akata et al. 2023, Aher et al. 2023 が LLM 同士の IPD 行動を分析開始。[[motoki-2026-axelrod-ai-pd-tournament-research-idea|Motoki の研究案]] はこの系譜上。

## 本Wiki での文脈

[[axelrod-robert]] / [[rapoport-anatol]] / [[hamilton-william]] / [[nowak-martin]] / [[sigmund-karl]] らが構築した協力進化研究の標準ゲーム。[[yamagishi-toshio|Yamagishi]] 系列は IPD を「assurance game」と解釈し直し、[[yamagishi-cook-1993-generalized-exchange|N-person assurance game]] への拡張を行った。

## Data gaps

- N-person 拡張 ([[n-person-prisoners-dilemma]]) との理論的差異の整理
- Spatial IPD (Nowak & May 1992 *Nature*) の取り込み
- 連続戦略空間 IPD (continuous action) の取り込み
- LLM IPD 実証研究の系統的レビュー (Motoki 研究案の前提整理)
