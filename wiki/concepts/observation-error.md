---
title: "Observation Error (観測エラー)"
tldr: "反復ゲームで、相手の行動が確率 ε で誤認識されるノイズ。完全観測ではなく不完全観測の標準的定式化。Mamiya-Ichinose 2019 は観測エラー下でも ZD 戦略は存在するが、Extortioner は消失し contingent extortion のみが残ることを示した。線形利得関係を強いる戦略は ZD と無条件戦略の2種類に限定される。"
date_created: 2026-05-28
date_modified: 2026-05-28
type: concept
tags: [game-theory, evolutionary-game, ipd, mathematical-modeling]
sources: ["[[mamiya-ichinose-2019-zd-observation-errors]]", "[[mamiya-2020-zd-discount-factor-note]]", "[[ichinose-et-al-2020-zd-comprehensive-summary]]"]
explored: false
confidence: high
---

# Observation Error (観測エラー)

## 一行定義

反復ゲームにおいて、**相手の行動 a ∈ {C, D} が確率 ε で逆のシグナル ∈ {g, b} として観測される** ノイズ。完全観測 (perfect monitoring) ではなく、不完全観測 (imperfect monitoring) の標準的定式化。

## モデル化

### 基本定式 (Mamiya-Ichinose 2019)

- 相手の行動 a ∈ {C, D} を直接見るのではなく、シグナル ω ∈ {g, b} を観測する (g = good, b = bad)
- 確率 ε で「片方のプレイヤーにエラーが起きる」(相手が C なのに b を観測する、あるいは D なのに g を観測する)
- 確率 ξ で「両方のプレイヤーに同時にエラーが起きる」
- 残り τ = 1 − 2ε − ξ で「両方のプレイヤーが正しく観測する」
- 利得もシグナル依存に変形: R_E = (1 − ε − ξ) R + (ε + ξ) S、等

### 戦略の再定義

観測エラー下では、プレイヤーの記憶1戦略は **「前回のシグナル観測結果」** に基づく:

- p_1: 前回 Cg (自分が C、g 観測) の場合の次回 C 確率
- p_2: 前回 Cb の場合の次回 C 確率
- p_3: 前回 Dg の場合の次回 C 確率
- p_4: 前回 Db の場合の次回 C 確率

## 現実世界のアナロジー

[[mamiya-ichinose-2019-zd-observation-errors]] の解説より、**カルテルの例**:

- 自分がカルテルを破ったとしても、相手は自分の行動を直接観測できない
- 相手には「利益が下がった」(b のシグナル) が伝わる
- しかし利益低下はカルテル破壊が原因か、景気悪化 (ノイズ) が原因かは区別できない
- これが観測エラーの典型例

他のアナロジー:
- **長距離通信のノイズ**: メッセージが化ける
- **囚人の対面尋問**: 相手の表情を誤読する
- **生物学**: 捕食者・被食者の警戒シグナル誤認識
- **AI システム**: センサーノイズ

## ZD 戦略への影響 (主要結果)

[[mamiya-ichinose-2019-zd-observation-errors|Mamiya & Ichinose 2019]] *J. Theor. Biol.* の3大結果:

### (1) ZD 戦略は存在する

エラー率を含む遷移行列 M を用いて Press-Dyson の行列式トリックを再走させると、観測エラー下でも相手戦略 q に無関係に線形利得関係 α s_X + β s_Y + γ = 0 を強いる戦略 p が代数的に存在する。

### (2) 線形利得関係を強いる戦略は2種類のみ

**ZD 戦略 + [[unconditional-strategy|無条件戦略]] (AllC, AllD, RAND を含む) のみが、線形利得関係を強いる戦略の全て**。これは ZD 戦略空間の代数的閉性を示す重要な分類定理。

### (3) Equalizer / Extortioner の挙動

- **[[equalizer-strategy|Equalizer]]**: 観測エラー下でも存在するが、相手の利得コントロール能力は ε とともに低下
- **[[extortioner-strategy|Extortioner]]**: **dominant extortion は消失**。代わりに contingent extortion (期待値レベルでの線形関係) のみ存続
- **[[generous-zd-strategy|Generous]]**: 観測エラー下でも存続 (Extortion と異なる代数構造)

## 既存知見への含意

### 信頼研究との理論的接続

観測エラーは、信頼ゲーム ([[trust-game]]) の「相手の意図が観測できない」構造と数学的に近い。**信頼研究の中核問題 (なぜ人間は不完全観測下で他者を信頼するか) を、観測エラー付き反復ゲームの代数構造で形式化する道筋**がある ([[motoki-2026-zd-trust-game-research-idea]] と接続)。

### Yamagishi 信頼理論との対応

[[yamagishi-2011-trust-evolutionary-game]] の議論で、「信頼が成立するのは制度的サンクションがあるから (assurance)」vs「信頼は制度に依存しない別の機構で進化する (trust)」という対比がある。**観測エラー下で Extortion が消失するのは、Yamagishi の言う「制度的サンクションが効きにくい状況」と対応する**可能性。これは TT 戦略の数学的特徴づけ ([[motoki-2026-zd-trust-game-research-idea]]) の主要な接続点。

### 実用システム設計への含意

- **メカニズム設計**: AI システムが ZD 戦略を採用する場合、観測エラーが避けられない (センサーノイズ、ネットワーク遅延)。Extortioner ではなく Equalizer や Generous を設計選択肢として優先すべき
- **マルチエージェント協調**: LLM 同士の協調プロトコルでも、観測 (相手出力の解釈) はノイジー。観測エラー下の代数を持ち込む必要

## 関連ページ

- [[zero-determinant-strategy]] (主な適用先)
- [[mamiya-ichinose-2019-zd-observation-errors]] (主要結果の論文)
- [[mamiya-2020-zd-discount-factor-note]] (観測エラー + 割引因子の統合版)
- [[discount-factor]] (姉妹概念)
- [[memory-one-strategy]] (前提となる戦略クラス)
- [[equalizer-strategy]] (観測エラー下でも存続)
- [[extortioner-strategy]] (観測エラー下で消失)
- [[generous-zd-strategy]] (観測エラー下でも存続)
- [[trust-game]] (観測エラー類似の構造)
- [[yamagishi-2011-trust-evolutionary-game]] (信頼理論との接続)
- [[motoki-2026-zd-trust-game-research-idea]] (TT 戦略との接続)

## Counter-arguments

- **「i.i.d. エラー仮定が現実離れ」**: 実世界の観測エラーは時間相関や状態依存性を持つ (連続して誤認識する、シグナルの種類によってエラー率が変わる)。本 concept の i.i.d. 仮定は単純化。反論: i.i.d. が出発点として代数を扱いやすくする。後続研究で拡張可能。
- **「エラー率 ε はどう実測するか」**: 反論: 行動実験では明示的にノイズを注入する操作変数として扱える (例: 「相手の選択を ε の確率でランダムに反転する」と被験者に通知)。
- **「Extortion 消失の結論は ε に強く依存」**: 反論: Mamiya-Ichinose 2019 は ε の連続範囲で結果が成立することを示している。「ε = 0 で存在、ε > 0 で即消失」というシャープな遷移ではない。

## Data gaps

- Hao, Rong & Zhou 2015 *Phys. Rev. E* 91: 052803「Extortion under uncertainty: zero-determinant strategies in noisy games」未収録。観測エラー + ZD の独立な先行研究。
- Cheng, Chen & Hong 2022 *Scientific Reports* 12「Misperception influence on zero-determinant strategies in iterated prisoner's dilemma」未収録。観測エラーの異なる定式化。
- 非対称エラー (片方のプレイヤーだけがエラーを受ける) や状態依存エラーのモデルを扱う論文は未収録。
- 行動実験で「観測エラーを明示的に注入した IPD」を扱った論文を体系的にサーベイ未完。
- Yamagishi 系の trust experiment (信頼を行動実験で測る系列) と観測エラーモデルを直接接続する synthesis ページ未作成 ([[motoki-2026-zd-trust-game-research-idea]] の核心)。
- LLM エージェントの「観測エラー耐性」を扱う実証研究は (本 Wiki 範囲では) 未確認。Motoki の LLM トーナメント計画 ([[motoki-2026-axelrod-ai-pd-tournament-research-idea]]) の派生 RQ。
