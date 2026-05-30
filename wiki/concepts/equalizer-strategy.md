---
title: "Equalizer Strategy"
tldr: "ZD 戦略の特殊ケース。プレイヤー X が選ぶことで、相手 Y の期待利得を P ≤ s_Y ≤ R の任意の固定値に強制できる戦略。X 自身の利得は相手戦略に依存して変動するため、自分の得点をコントロールできる側面も持つ。観測エラー下でも存在するがコントロール能力は低下する。"
date_created: 2026-05-28
date_modified: 2026-05-28
type: concept
tags: [game-theory, evolutionary-game, ipd, zero-determinant]
sources: ["[[press-dyson-2012-zd-strategies]]", "[[ichinose-et-al-2020-zd-comprehensive-summary]]", "[[mamiya-ichinose-2019-zd-observation-errors]]"]
explored: false
confidence: high
---

# Equalizer Strategy

## 一行定義

[[zero-determinant-strategy|ZD 戦略]] の特殊ケースで、プレイヤー X が選んだとき、**相手 Y の期待利得 s_Y を X の戦略によって決まる任意の固定値に強制できる戦略**。s_Y は P ≤ s_Y ≤ R の範囲で固定可能。X の利得は相手戦略に依存して変動する。

## 形式的定義

[[memory-one-strategy|記憶1戦略]] **p = (p_CC, p_CD, p_DC, p_DD)** が Equalizer であるとは、ZD 条件のうち α = 0 (s_X の係数が 0)、β ≠ 0 のものを指す。代数的には:

$$ s_Y = -\gamma / \beta = \text{const.} $$

つまり、線形利得関係 α s_X + β s_Y + γ = 0 で α = 0 とすると、s_X は消えて s_Y だけが定数に固定される。

## 具体例

(T, R, P, S) = (1.5, 1, 0, -0.5) という標準的な PD ペイオフのもとで、**p = (2/3, 1/3, 2/3, 1/3)** は Equalizer 戦略の一例。この戦略を取ると、相手 Y がどんな戦略をとっても、Y の期待利得は s_Y = 0.5 に固定される ([[ichinose-et-al-2020-zd-comprehensive-summary]] より)。

## 実用的解釈

- **メカニズム設計者の視点**: 「相手の得点を一定にしたい」設計者にとっては理想的なツール。Y が AllC でも AllD でも Tit-for-Tat でも、Y の得点は同じになる。
- **Y の視点**: 相手 X が Equalizer を取っていると気付けば、自分の戦略を変えても得点は変わらないので、戦略選択に意味がない。これは Y の戦略空間に「無差別」を強制する。

## 観測エラー下での挙動

[[mamiya-ichinose-2019-zd-observation-errors|Mamiya & Ichinose 2019]] は、観測エラー (相手の行動が確率 ε で誤認識される) がある反復囚人のジレンマでも Equalizer 戦略が存在することを示した。ただし:

- 相手の利得を固定する **コントロール能力はエラー率 ε の上昇とともに低下**
- 完全観測時の Equalizer と同じパラメータでは、エラー下では完全な固定は不可能
- エラー率を含めた p の補正により、新たな Equalizer 領域が代数的に特定される

これは Hao et al. 2015 *Phys. Rev. E* 91: 052803 でも示されている。

## 割引因子下での挙動

[[ichinose-2020-zd-discount-factor-qiita|Ichinose & Masuda 2018]] は、割引因子 δ < 1 でも Equalizer は存在することを示した。固定可能な s_Y の範囲は δ に依存する。

## 関連ページ

- [[zero-determinant-strategy]] (上位概念)
- [[extortioner-strategy]] (兄弟概念。線形関係を強いるが固定値ではなく傾きで支配)
- [[generous-zd-strategy]] (兄弟概念。Extortioner の鏡像)
- [[press-dyson-2012-zd-strategies]] (原典で発見)
- [[memory-one-strategy]] (前提となる戦略クラス)
- [[unconditional-strategy]] (Equalizer のサブクラスとして無条件戦略族 p = (r, r, r, r) も Equalizer 的)
- [[mamiya-ichinose-2019-zd-observation-errors]] (観測エラー下の挙動)
- [[ichinose-et-al-2020-zd-comprehensive-summary]] (具体例の出典)

## Counter-arguments

- **「Equalizer の実装は認知的に困難」**: 人間が (2/3, 1/3, 2/3, 1/3) のような精緻な確率を内的に再現するのは難しい。実用は AI / アルゴリズム実装に限られる。
- **「Equalizer は『相手の得点を固定する』が、自分の利得は最適化されない」**: 自分の得点を最大化したい場合は Equalizer は適切でない。Extortion か Generous が選ばれる。Equalizer は「メカニズム設計」用途。

## Data gaps

- Hao et al. 2015 *Phys. Rev. E* (観測エラー下 Equalizer の数値解析) 未収録。
- Equalizer 戦略の人間プレイヤーによる実装可能性を扱った行動実験論文は (本 Wiki 範囲では) 未収録。
- 信頼ゲーム上での Equalizer 類似戦略の存在は未検証 ([[motoki-2026-zd-trust-game-research-idea]] の TT 戦略との関係)。
