---
title: "Unconditional Strategy (無条件戦略)"
tldr: "反復ゲームで、前回の結果に依存せず常に確率 r で協力する戦略族 p = (r, r, r, r)。AllC (r=1)、AllD (r=0)、RAND (r=0.5) を特殊ケースとして含む。Mamiya-Ichinose 2019 の分類定理により、ZD 戦略と並んで「自分と相手の利得を線形関係に強いる戦略」の2種類のうちの1つ。"
date_created: 2026-05-28
date_modified: 2026-05-28
type: concept
tags: [game-theory, ipd, evolutionary-game]
sources: ["[[mamiya-ichinose-2019-zd-observation-errors]]", "[[ichinose-et-al-2020-zd-comprehensive-summary]]"]
explored: false
confidence: high
---

# Unconditional Strategy (無条件戦略)

## 一行定義

反復ゲームの[[memory-one-strategy|記憶1戦略]] のうち、**前回のゲーム結果に依存せず、常に同一確率 r ∈ [0, 1] で協力する戦略族**:

$$ \mathbf{p} = (r, r, r, r) $$

## 代表的サブクラス

- **AllC**: r = 1 (常に協力)
- **AllD**: r = 0 (常に裏切り)
- **RAND**: r = 0.5 (50/50 でランダム)
- 任意の r ∈ (0, 1) で連続的な無条件戦略族が成立

## 重要性: Mamiya-Ichinose 2019 の分類定理

[[mamiya-ichinose-2019-zd-observation-errors|Mamiya & Ichinose 2019]] は、反復囚人のジレンマで **「自分と相手の利得を q から独立に線形関係に強いる」戦略は、(a) [[zero-determinant-strategy|ZD 戦略]] か (b) 無条件戦略 (= 本 concept) のいずれかに限定される** という分類定理を証明した。

これは観測エラー下を含めて成立する。**無条件戦略は ZD 戦略と並んで「線形利得関係を強いる戦略の全集合」を構成する**。

## 数学的性質

- AllD vs AllC: AllD が常に勝つ (P, P と P, P の差を見るまでもなく、相互裏切りは AllD にとって最適)
- AllC vs Extortioner: AllC が搾取される
- 無条件戦略は相手戦略 q とは独立に動くため、自分の戦略空間としては「学習しない」最も単純な戦略
- RAND は (1/2, 1/2, 1/2, 1/2) で、長期的にはコインフリップの利得期待値に収束

## 既存知見への含意

### 「線形性を強いる戦略」の閉性

ZD 戦略は代数的に複雑な構造を持つ一方、無条件戦略は **「全パラメータが同じ値」** という極端に単純な構造。この両極が、線形利得関係を強いる戦略の全クラスを尽くす、というのは数学的に美しい結果。

### Axelrod パラダイムとの関係

AllC、AllD、RAND は [[axelrod-robert|Axelrod]] のトーナメント参加戦略の基準ベースライン。Tit-for-Tat は AllC や AllD と異なり「条件付き戦略」(前回結果に依存) なので、無条件戦略とは別カテゴリ。

## 関連ページ

- [[memory-one-strategy]] (上位概念)
- [[zero-determinant-strategy]] (線形利得関係を強いる戦略のもう片方)
- [[mamiya-ichinose-2019-zd-observation-errors]] (分類定理の出典)
- [[tit-for-tat]] (対比: 条件付き戦略の代表)
- [[axelrod-robert]] (トーナメントで AllC, AllD, RAND が基準)

## Counter-arguments

- **「無条件戦略は『戦略』と呼ぶには単純すぎる」**: 反論: 単純さこそが特徴。線形性を強いる戦略空間の境界としての役割が重要。
- **「現実プレイヤーは前回結果を参照するので無条件戦略は非現実的」**: 反論: ベースライン・参照点として使う価値はある。

## Data gaps

- 無条件戦略と「学習なしエージェント」の理論的関係を扱う研究は本 Wiki 未収録。
- AllC、AllD、RAND を超えた連続的な r (例: r = 0.3 や 0.7) の戦略が経験的・進化的にどのように選ばれるかの研究は未収録。
