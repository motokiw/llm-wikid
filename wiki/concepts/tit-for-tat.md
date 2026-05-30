---
title: "Tit-for-Tat (TFT)"
tldr: "反復囚人のジレンマ ([[iterated-prisoners-dilemma|Iterated PD]]) の協力戦略の代表例。「初手で協力、以後は相手の前手をそのまま返す」というシンプルなルール。[[rapoport-anatol|Anatol Rapoport]] が [[axelrod-robert|Axelrod]] の 1980 第1回コンピュータ選手権に提出して優勝、1981 第2回でも再優勝。Nice/Retaliating/Forgiving/Clear の 4 特性を最小コードで体現することが、その堅牢性の源。[[axelrod-1984-evolution-of-cooperation|Axelrod 1984 書籍]] で世界的に普及。"
date_created: 2026-05-23
date_modified: 2026-05-23
type: concept
tags: [research, game-theory, evolutionary-game, strategy, prisoners-dilemma]
sources: ["[[axelrod-1984-evolution-of-cooperation]]", "[[motoki-2026-axelrod-ai-pd-tournament-research-idea]]"]
explored: false
confidence: high
---

# Tit-for-Tat (TFT)

## 一行定義

**「初手で協力、以後は相手の前手をそのまま返す」**という反復囚人のジレンマの協力戦略。

## アルゴリズム (擬似コード)

```text
function TFT(history):
  if history is empty:
    return COOPERATE
  else:
    return opponent's last move
```

これだけ。`if-else` 1 つ、内部状態なし、相手の前手 1 手の記憶のみ。

## 4 つの成功要因

[[axelrod-1984-evolution-of-cooperation|Axelrod (1984)]] が TFT の堅牢性を分析した 4 特性:

1. **Nice (善良)**: 先制裏切りをしない。初手 cooperate。
2. **Retaliating (応報)**: 裏切られたら次手で直ちに defect。
3. **Forgiving (寛容)**: 応報後すぐ協力に戻る (grudge を持たない)。
4. **Clear (明瞭)**: 自分の戦略を相手が読みやすい。学習・予測を容易にする。

## 歴史

- 1980 年: [[rapoport-anatol|Anatol Rapoport]] (Univ of Toronto) が Axelrod の第1回コンピュータ選手権に提出。14 戦略中で優勝。
- 1981 年: 第2回選手権 (62 戦略、多くが TFT 攻略目的) でも再優勝。
- 1984 年: [[axelrod-1984-evolution-of-cooperation|Axelrod *The Evolution of Cooperation*]] で世界的に普及。
- 1992 年以降: Nowak & Sigmund (1992 *Nature*) が Generous TFT (GTFT) と Win-Stay Lose-Shift (Pavlov) を提示。ノイズ下で TFT を凌駕。
- 2012 年: Press & Dyson が Zero-Determinant 戦略を発見、TFT 系の弱点を理論的に暴く。

## 弱点

- **ノイズ脆弱性**: 誤って defect と認識されると echo of defection が発生し、両者の得点が下がる。
- **Exploitation 脆弱性 (1人ゲーム想定)**: Always Defect に対して限界利得しか得られない (1回協力で損する分)。
- **Zero-Determinant 戦略**: Press & Dyson (2012) が、長期平均ペイオフを線形に支配する extortion 戦略を発見。TFT に有意に勝てる。

## 本Wiki での文脈

- [[motoki-2026-axelrod-ai-pd-tournament-research-idea]]: Motoki の LLM agent ベース再現研究で、TFT は baseline 戦略として配置される。
- [[yamagishi-2011-trust-evolutionary-game]]: Yamagishi は TFT を「assurance を生む構造」として再解釈し、信頼 vs 安心の理論的差別化に使用。
- [[hayashi-yamagishi-1998-selective-play]]: TFT ではなく Out-For-Tat (OFT、一度裏切られたら別の相手に乗り換える) が selective play paradigm で優勢、というハマヤギシリ系列の発展。

## Data gaps

- Press & Dyson (2012) Zero-Determinant 論文の本Wiki 未取り込み
- Nowak & Sigmund (1992) GTFT/Pavlov 論文の取り込み未着手
- ノイズ条件下の各 TFT 変種の正確な性能比較表
- 人間プレイヤー (vs computer) の TFT 使用率の実証研究
- LLM agent が TFT を spontaneously に発見するかの実験 (Motoki の研究案の核心)
