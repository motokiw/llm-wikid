---
title: "Prisoner's Dilemma (囚人のジレンマ)"
tldr: "2人の意思決定者がそれぞれ協力/裏切りを選び、両者協力が集団最適、自分だけ裏切りが個人最適という非対称ペイオフ構造を持つゲーム。社会的ジレンマ・信頼研究の標準実験パラダイム。Watabe (1996) や Yamagishi 系列の信頼実験の中核設計。"
date_created: 2026-05-16
date_modified: 2026-05-16
type: concept
tags: [research, game-theory, social-dilemma, trust]
sources: ["[[yamagishi-2011-trust-evolutionary-game]]", "[[motoki-2026-trust-leadership-decks]]"]
explored: false
confidence: high
---

# Prisoner's Dilemma (囚人のジレンマ)

ゲーム理論の標準形ゲームの一つ。2人のプレイヤーが互いに独立に協力 (Cooperate) か裏切り (Defect) を選び、ペイオフ構造は: 両者協力が両者にとって2番目に良い結果、自分だけ裏切れば最良、両者裏切りが3番目、自分だけ協力すれば最悪、となるよう設計される。個人合理性 (defect) と集団合理性 (cooperate) が衝突する。

## Key Ideas

### 標準ペイオフ表

```
              Player B
              C       D
        C   (R,R)  (S,T)
Player A
        D   (T,S)  (P,P)
```

T > R > P > S かつ 2R > T + S を満たすパラメータで PD 構造が成立。

### Watabe (1996) 実験設計 (Motoki 博論期)

[[motoki-2026-trust-leadership-decks]] Slide 24 で紹介される [[motoki-watabe|Motoki]] 自身の博論期 PD 実験:

- 2人を実験室に呼び、PC 前に座らせる
- 各自に 30 RM を渡す
- 相手に渡すか否か独立に決定
- 渡した場合は 2 倍 (60 RM) になって相手に届く
- 両者協力: 各 60 RM
- 両者非協力: 各 30 RM
- 一方だけ協力: 協力者 0 RM、相手 90 RM
- 完全匿名、コミュニケーションなし

これは「信頼の有無が結果を分ける」古典的 PD 構造。

### Yamagishi 系列の実験的拡張

[[yamagishi-2011-trust-evolutionary-game|Yamagishi (2011)]] では PD を起点に多様な変形が用いられる:

- **Iterated PD** (Axelrod 1984): 繰り返しゲームで Tit-for-Tat が高成績
- **Network PD**: 相手選択可能な PD で、信頼水準と新規相手選択行動の関係を測定
- **Variable Dependence PD** (Ch.7): 高信頼者の情報感受性を測る設計
- **Cooperator/Defector Detection Experiments**: 高信頼者は相手の意図を当てるのが上手い

### 信頼研究との接続

- 個人差変数としての一般信頼 → PD 協力率に予測力あり (高信頼者の方が協力選択)
- Yamagishi の主要発見: 高信頼者は「無条件に協力する naive 者」ではなく「相手判別後に判断する戦略家」

### Axelrod's Tournament

Robert [[axelrod-robert|Axelrod]] (1984) の有名なコンピュータ・トーナメントで、Anatol Rapoport の Tit-for-Tat (初手協力、以降は相手の前手をコピー) が反復 PD で最高成績を収めた。Yamagishi の commitment 理論はこれを受けて「コミットメント関係の中ではコーパレーションが安定するが、それは関係外への信頼発達を抑える」という議論を展開する。

## How It Connects

- 主要応用領域: [[trust]] 研究全般
- 実験者: [[motoki-watabe]] (Watabe 1996)、[[yamagishi-toshio]] (1990s 以降の一連の実験)
- 理論支柱: [[axelrod-robert]] の Tit-for-Tat
- 上位枠組み: 社会的ジレンマ研究 (Yamagishi の出発点)
- 信頼概念との関係: PD は「リスクを取って相手を信じる」構造そのもの

## Counter-arguments

- **生態学的妥当性**: 実験室 PD のペイオフ構造が現実社会の協力問題を捉えるかは論争中。フィールド実験の重要性。
- **One-shot vs Iterated**: 一回限り PD と反復 PD では理論的予測も実証結果も大きく異なる。混同に注意。
- **金銭インセンティブの限界**: 文化により 30 RM の効用が異なり、日米/日マレーシア比較で paymarket 効果を考慮する必要。

## Data gaps

- マレーシアでの PD 実験データ ([[motoki-watabe]] が Sunway で実施した記録は本Wikiに未収集)。
- LLM エージェント間の PD 行動 (AI 同士の協力研究は [[motoki-watabe]] の関心領域)。
