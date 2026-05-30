---
title: "ZD ノート 2019-05-08: zero-determinant 戦略の数学的導出"
tldr: "2019-05-08 付の日本語個人ノート (著者不明、Motoki 自身または学生の可能性)。Press & Dyson 2012 の ZD 戦略を 4×4 Markov 行列の代数から段階的に導出した約 2 ページの学習メモ。adj(M-I) と固有ベクトル v の関係から zero-determinant 条件まで展開。"
date_created: 2026-05-26
date_modified: 2026-05-26
type: source
tags: [game-theory, mathematical-derivation, ipd, zero-determinant, study-notes, japanese]
sources: []
original_url: ""
explored: false
confidence: medium
---

# ZD ノート 2019-05-08

## ソース情報

- **著者**: 不明 (個人学習ノート。Motoki Watabe 本人または彼の学生・研究グループ内の誰かが作成した可能性)
- **作成日**: 2019年5月8日 (PDF 内冒頭に明記)
- **掲載**: 未公開個人ノート (publication なし)
- **元ファイル**: `raw/papers/zd_note.pdf` (2ページ、78KB)
- **言語**: 日本語 (一部 OCR / フォント表示が破損)
- **形式**: LaTeX 形式の数学ノート

## 主張の核

本ノートは [[press-dyson-2012-zd-strategies|Press & Dyson 2012 PNAS]] の zero-determinant (ZD) 戦略の **数学的導出を独立に再演** した学習メモ。新規主張はなく、原論文の数式展開を以下のステップで再現:

### 導出の流れ

1. **Markov 行列の設定**: 2人プレイヤー X, Y のメモリー 1 戦略を p = (p1, p2, p3, p4)、q = (q1, q2, q3, q4) と表現し、状態遷移確率行列 M を 4×4 で書き下す (各行は前回ラウンド CC/CD/DC/DD からの遷移)。
2. **定常分布の固有ベクトル方程式**: vᵀ M = vᵀ より vᵀ(M - I) = 0、すなわち M' = M - I の左零空間が定常分布 v。
3. **det(M-I) と adj(M-I)**: det(M') = 0 (M' が rank deficient) から、adjugate 行列 adj(M') が v に比例することを導く。
4. **D(p, q, f) の定義**: adj(M') の特定の組み合わせを D(p, q, f) = det 形式に圧縮。これが Press-Dyson の核心的な構成。
5. **ZD 条件**: D(p, q, αS_X + βS_Y + γ) = 0 となる p を X が選べれば、αs_X + βs_Y + γ = 0 が q に依存せず成立する。これが ZD 戦略。
6. **代数的に「自由に選べる」理由**: D の 2列目は p のみ、3列目は q のみに依存するので、X か Y のどちらかがその列を 0 にできる。これが unilateral ZD の根拠。

## 既存知見への含意

### 学習ツールとしての価値

Press-Dyson 2012 原論文の数式展開はやや圧縮されていて、読者が adj(M') と固有ベクトルの関係を理解するには線形代数の経由が必要。本ノートは **その経由を明示的に書き下した日本語の教育的版** として価値がある。

### Motoki の研究案との直接接続

[[motoki-2026-axelrod-ai-pd-tournament-research-idea|Motoki の Axelrod LLM 計画]] では ZD 戦略を実装する必要がある。本ノートは、その実装に必要な数学的基礎を Motoki が既に勉強している証拠 (もし Motoki が作成者なら) または、彼の研究環境に流通している学習資料 (もし学生作成なら)。

## 関連する既存ページ

- **原論文**: [[press-dyson-2012-zd-strategies]] (本ノートが解説対象)
- **ZD 概念**: [[zero-determinant-strategy]]
- **IPD 古典**: [[iterated-prisoners-dilemma]]
- **進化的フォローアップ**: [[stewart-plotkin-2013-extortion-to-generosity]] (本ノートでは触れられていない 2013 年の重要進展)
- **研究案接続**: [[motoki-2026-axelrod-ai-pd-tournament-research-idea]]

## 評価と限界

### Strengths

- 線形代数の各ステップを明示する教育的価値
- 日本語で書かれた数少ない ZD 戦略の数学ノート

### Limitations

- 著者不明 (引用や帰属が困難)
- OCR / フォント問題で本文の一部が読みにくい (PDF を再生成すれば解消)
- ZD 戦略の進化動学 (Stewart-Plotkin 2013, Hilbe et al. 2013) は議論されていない (2019 年作成だが原論文時点で止まっている可能性)
- N人ゲーム拡張、partner choice ([[graser-fujiwara-greve-garcia-vanveelen-repeated-games-partner-choice|Graser et al.]]) も範囲外

## Counter-arguments

- **教育的版が原論文の代替になるか**: 数学的厳密性では本ノートは原論文に劣る (証明の細部、feasibility 条件、appendix の議論が欠落)。原論文の理解には併用が必要。
- **ZD 戦略を「数式で理解する」ことの限界**: 数学的構造を追えても、それが進化動学・人間心理・実装でどう振る舞うかは別問題 ([[stewart-plotkin-2013-extortion-to-generosity]] の generous ZD の発見が示すように)。

## Data gaps

- **著者の特定**: Motoki Watabe 本人作成か、学生/共同研究者作成かを確認。本人なら personal study log として位置付け、他者作成なら出典を明示。
- **作成文脈**: 2019-05-08 に何の研究プロジェクトでこれが必要だったか。当時の Motoki の研究テーマと突合。
- **続編ノート**: Stewart-Plotkin 2013 や Hilbe et al. 2013 の数式版が同様にあるか要確認。
- **PDF の OCR 品質**: 一部文字が破損しているので、可能なら .tex source か LaTeX 再コンパイル版を入手すべき。
