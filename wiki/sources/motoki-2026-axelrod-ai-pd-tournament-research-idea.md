---
title: "Motoki 2026: Axelrod の囚人のジレンマ選手権を AI でシミュレートする研究案"
tldr: "Motoki の一行アイデアメモ (2026-05-21)。アクセルロッドの囚人のジレンマ選手権を AI (LLM エージェント) でシミュレートする研究案。Axelrod 1980/1984 の古典トーナメント設計を [[claude-code|LLM agent]] 群で再現し、戦略の進化と協力の創発を観察する研究計画の起点。Yamagishi 系信頼研究の現代的延長候補。"
date_created: 2026-05-21
date_modified: 2026-05-21
type: source
tags: [research, game-theory, evolutionary-game, ai, llm, prisoners-dilemma, social-dilemma]
sources: []
explored: false
confidence: medium
---

# Motoki 2026: Axelrod の囚人のジレンマ選手権を AI でシミュレートする研究案

## ソース情報

- **作者**: Motoki Watabe (自作アイデアメモ)
- **作成日**: 2026-05-21 (推定 — ファイル名 `RESEACH-2026-5-21.txt` に基づく。タイポ "RESEACH" は原文ママ)
- **言語**: 日本語
- **元ファイル**: `raw/ideas/RESEACH-2026-5-21.txt`
- **形式**: 1行アイデアノート

外部 URL 無し。Motoki 自身による短い研究指示文。

## 原文 (引用)

> アクセルロッドの囚人のジレンマ選手権をAIでシミュレートする研究をしてみたい

## 解釈

Motoki の研究関心ドメイン (CLAUDE.md `research` ドメイン: social dilemmas, LLM cooperation, game theory, AI alignment) の中心に位置する研究案。古典的な2系統の文脈と接続する:

1. **Axelrod の歴史的選手権**: [[axelrod-robert|Robert Axelrod]] が1980年に *Journal of Conflict Resolution* で実施した第1回コンピュータ・トーナメント。14戦略が反復囚人のジレンマで総当たり対戦し、[[rapoport-anatol|Rapoport]] の Tit-for-Tat (TFT) が優勝。1984年の *The Evolution of Cooperation* で世界的に普及した。第2回トーナメント (62戦略、より洗練) でも TFT が再優勝。
2. **AI / LLM 時代の協力研究**: 2024年以降、Anthropic, DeepMind, OpenAI が公開する LLM (GPT-4o, Claude Opus, Gemini) を「ゲームプレイヤー」として配置し、反復ゲームでの戦略・コミュニケーション・協力の創発を観察する研究が急増 (e.g., Akata et al. 2023 *PNAS*, Aher et al. 2023 *ICML*, Park et al. 2023 *Generative Agents*)。

本研究案は両者の接続点に位置する。すなわち「TFT が古典トーナメントで勝ったのは戦略空間が limited だったから。LLM agent には自然言語による交渉・約束・脅し・偽装能力が加わり、戦略空間が爆発的に拡大した時、どの戦略が淘汰圧を勝ち抜くか」を実験的に検証する研究設計。

## 研究設計のドラフト

### 想定する実験フェーズ

1. **Phase 1 — Replication**: Axelrod 1980 の 14 戦略 (TFT, AllD, AllC, Joss, Tester, etc.) を Python で再実装。標準的な総当たり戦で TFT 優勝を再現することで baseline を確立。
2. **Phase 2 — LLM agents as players**: 同じトーナメント形式で、各戦略を「LLM agent + 戦略を記述したプロンプト」に置き換える。プロンプトには (a) ゲームルール、(b) 過去履歴、(c) 戦略指示 ("Cooperate unconditionally" / "Mirror opponent" / "Free-form, maximize own score") を入れる。Free-form エージェントが固定戦略を上回るかを観察。
3. **Phase 3 — Free-form vs Free-form**: 戦略指示無しの LLM 同士の対戦。Yamagishi 1986/1994 の `general trust` vs `assurance` 分離を再現できるか、すなわち「相手の意図に対するアプリオリ期待」が cooperation を駆動するか、それとも sanctioning 構造が必要かを問う。
4. **Phase 4 — Communication channel**: 各ラウンドの前に自然言語メッセージ交換を許可。約束・脅し・誓いがどの程度 cooperation を促進するか測定。Yamagishi-Cook 1993 (network-generalized exchange) や [[shinada-yamagishi-2007-punishment-cooperation]] の punishment effect が LLM 間でも再現するか。
5. **Phase 5 — Evolution**: ジェネティック・アルゴリズム的に世代を回し、各世代で勝者プロンプトを mutate / crossover して翌世代に渡す。Nowak-Sigmund 系の進化シミュレーションの LLM 版。

### 想定する従属変数

- 平均協力率 (両者 C の割合)
- 戦略進化の系統樹
- 自然言語ログにおける「信頼関連語彙」の出現頻度 (Watabe-Ban-Yamamoto 2011 系列の言語分析手法を流用)
- メタ戦略 (「相手の戦略を推定して合わせる」「相手を欺く」「先に協力宣言する」) の創発頻度

## 関連する既存ページ

- **古典理論**: [[axelrod-robert]] (1980/1984 トーナメント本人), [[prisoners-dilemma]] (ゲーム本体), [[yamagishi-2011-trust-evolutionary-game]] (Axelrod を Yamagishi 信頼理論で再解釈した著作)
- **協力進化の原典**: [[bowles-gintis-2011-cooperative-species-preface]] (multi-level selection 系列), [[yamagishi-cook-1993-generalized-exchange]] (network-generalized exchange を N-assurance game として再構成), [[yamagishi-1986-structural-goal-expectation]] (sanctioning 構造論)
- **AI/LLM ツール**: [[claude-code]], [[codex]] (シミュレーション実装の候補), [[karpathy-knowledge-base]] (Karpathy の PKM フレームと接続する可能性、LLM研究の汎用基盤として)
- **協力 ⇄ 罰の研究**: [[shinada-yamagishi-2007-punishment-cooperation]], [[yamagishi-2017-altruistic-spiteful-punishment]], [[eriksson-2017-meta-norms-peer-punishment]]
- **Motoki 自身の関連研究**: [[watabe-ban-yamamoto-2011-trustworthiness-fmri]] (信頼判断の神経基盤、本研究で言語分析と接続可能), [[yamagishi-cook-watabe-1998-uncertainty-trust-commitment]] (Motoki 共著、social uncertainty と commitment 形成)

## Counter-arguments

- **LLM agent はゲームプレイヤーとして適切か**: LLM は (a) 訓練データに人間の社会的規範が大量に含まれ「協力すべき」というバイアスを既に持つ、(b) 各ラウンドの context window が限られるため真に長期戦略を学習しない、(c) temperature / sampling 設定に強く依存する、という3点で、Axelrod の戦略エージェント (純粋戦略の決定論的実装) と比較不可能。「LLM が cooperate する」は「人間が cooperate する」のミニチュアでも「最適エージェントが cooperate する」のミニチュアでもない、何かそれ自体新しいクラスの観察対象。
- **Axelrod トーナメント自体への現代的批判**: 反復囚人のジレンマは現代の cooperative game theory では「特殊例 (両者対称・2選択・perfect monitoring)」と位置づけられ、現実の社会的ジレンマの本質を抽象化しきれない。本当に解くべきは N-person Public Goods Game か Trust Game with Variable Stakes (Yamagishi 2005 PDID, [[yamagishi-2005-separating-trust-cooperation]]) であり、PD 選手権の LLM 再現は学術的影響力が限定的。
- **既存研究との重複リスク**: Akata et al. 2023 (*PNAS*) 等で LLM の repeated PD 行動は既に報告済み。新規性を出すには (a) コミュニケーション付き条件、(b) 世代進化シミュレーション、(c) Yamagishi 信頼理論との接続、のうち少なくとも 2 つを盛り込む必要あり。1つだけだと "yet another LLM PD paper" になる。
- **計算コスト**: LLM API 経由で 14 戦略 × 200 ラウンド × 全ペアの対戦を世代進化させると、API 料金が現実的でない (粗試算で1セッション USD 500 〜 5000)。ローカル LLM (Llama 3.1 70B 等) で代替するか、対戦数を削るかの設計判断が早期に必要。

## Data gaps

- Axelrod 1980/1984 の 14 戦略の正確な仕様 (Joss, Tester, Davis, Friedman 等) を本Wiki に未収録。`raw/papers/` に Axelrod (1980, *JCR*) と Axelrod & Hamilton (1981, *Science*) を投入して entity ページ [[axelrod-robert]] を full ページ化する必要あり。
- Anatol Rapoport (TFT 提案者) の entity ページ未作成。
- LLM-as-player の先行研究 (Akata et al. 2023, Park et al. 2023, Aher et al. 2023, Kovač et al. 2024) いずれも未取り込み。
- 進化シミュレーションの統計手法 (replicator dynamics, evolutionary stable strategy) を Yamagishi 系研究は使っていない。研究案を進めるには Nowak (Harvard) や Sigmund (Vienna) 系の手法書を別途 INGEST する必要あり。
- 実装言語 / フレームワークの選択肢が未検討 (Python の `axelrod-python` パッケージは存在、LLM 連携部分は自作必要)。
- 倫理審査の必要性が未確認 (LLM 自体に倫理審査は不要だが、生成された言語データに人名や差別表現が紛れ込む可能性は監査要)。
