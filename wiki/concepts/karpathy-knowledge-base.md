---
title: "Karpathy 式 LLM コンパイル型ナレッジベース"
tldr: "[[andrej-karpathy]] が2026年春に X で提唱した「使うほど賢くなるパーソナル ナレッジ ベース」コンセプト。LLM を『コンパイラ (raw → 構造化 wiki) 兼 司書 (横断クエリ応答)』として使い、Markdown ベースの個人 Vault を継続的に育てる運用パターン。本Wiki 自体がこのフレームの実装であり、CLAUDE.md スキーマ・raw/wiki 2フォルダ・Ingest/Compile/Query/Lint 4サイクルはすべてこの系譜。日本語圏では [[ryu-obsidian]] が普及の中心。"
date_created: 2026-05-16
date_modified: 2026-05-16
type: concept
tags: [engineering, pkm]
sources: ["[[ryu-2026-05-12-obsidian-n8n-trading-ai]]", "[[ryu-2026-05-13-15min-ai-readable-vault]]", "[[ryu-2026-05-15-codex-vs-claude-code-obsidian]]"]
explored: false
confidence: medium
---

# Karpathy 式 LLM コンパイル型ナレッジベース

## コンセプトの起源

[[andrej-karpathy]] が2026年春に X で発信した一連の論考が起点。中核ツイートのうち本Wiki が確認しているもの:

> [!quote] Andrej Karpathy (2026-04-03)
> A large fraction of my recent token throughput is going less into manipulating code, and more into manipulating markdown.
> 
> (最近のトークン消費の大部分は、コードをいじることより、マークダウンをいじることに使われている)

このツイートは [[ryu-2026-05-15-codex-vs-claude-code-obsidian]] でも象徴的に引用される。LLM の用途が「コード生成器」から「知識を整理する道具」へシフトする兆候として位置づけられる。

別ツイート (2026-04-14頃、41,000ブクマと言われる) で Karpathy は「Obsidian で作る第2の脳」のセットアップ手順を公開しており、これが日本語圏で [[ryu-obsidian]] による解説記事を生んだ。**本Wiki もこのフレームの実装** として2026-05に立ち上がった ([[CLAUDE]])。

## アーキテクチャ要素

3 つのソースに共通する構造要素:

| 層 | 役割 | 本Wikiでの実装 |
|---|---|---|
| `raw/` | 未加工素材 (URL、PDF、ノート、トランスクリプト) のインボックス | `raw/clippings/`、`raw/articles/`、`raw/papers/`、`raw/x-archive/` |
| `wiki/` | 構造化された知識層 (concept / entity / source / synthesis 等) | `wiki/concepts/`、`wiki/entities/`、`wiki/sources/` 他 |
| `schema` | LLM 向けのスキーマ・命名規則・タグ規約 | `CLAUDE.md` |
| `skills` | LLM の自動発動可能な手続き | `.claude/skills/`、将来的に `~/.codex/skills/` 並走 |

## 「コンパイラ兼司書」分業モデル

[[ryu-2026-05-15-codex-vs-claude-code-obsidian]] が定式化した分業:

- **コンパイラ役**: raw/ の素材 (記事・論文・YouTube 書き起こし・PDF) を構造化 wiki にコンパイル。要約・分類・タグ付け・既存 index への接続生成。**軽量で頻度の高い処理**。
- **司書役**: Wiki に対する問い合わせ ("X と Y の関連性は?")。横断検索・引用付き回答・未解決論点抽出。**重量で品質クリティカルな処理**。

この役割名は Karpathy 自身の言葉ではなく、[[ryu-obsidian]] が記事内で命名している ("ナレッジ工房の主任技師" とも呼び替えている)。

## 4 サイクル運用 (本Wiki標準)

CLAUDE.md で定義された4オペレーション:

- **INGEST**: raw/ をスキャン → 各源を resolve → 分類 → 要約 → 概念/エンティティ pages を更新 → index/log 反映
- **COMPILE**: 全ノートをスキャン → index を再生成 → 壊れた wikilink を発見 → stub を補充
- **QUERY**: index TLDR を読み → 関連 pages を full read → 引用付きで合成 → outputs/ に保存
- **LINT**: 矛盾検出 → 孤立ノート発見 → 重複検出 → stale 検出 → 自動修正 + report

[[ryu-2026-05-15-codex-vs-claude-code-obsidian]] の主張は「INGEST + COMPILE は Codex 自動化に寄せ、QUERY (司書) は Claude Code で品質担保」。

## 思想的に区別すべき類似概念

> [!warning] 「Second Brain (Tiago Forte)」とは別物
> Karpathy 式は **LLM-native compile + query** が中核で、人間が直接ノートを書く比重が小さい。
> Tiago Forte の "Building a Second Brain" (BASB) は CODE (Capture / Organize / Distill / Express) という **人間中心** のメソドロジー。
> [[ryu-obsidian]] の発信は両者を「第2の脳」という同一名称で混用しがちなため、本Wikiでは Karpathy 系を `karpathy-knowledge-base` と明示分離する。

## 本Wiki での適用状況

| 構成要素 | 採用状況 |
|---|---|
| `raw/` + `wiki/` 2層 | 採用済み |
| CLAUDE.md スキーマ | 採用済み |
| INGEST / QUERY / LINT サイクル | 採用済み |
| COMPILE オペレーション | 定義済み、運用未本格化 |
| Claude Code skill 発動 | 部分採用 ([[CLAUDE]] 参照) |
| Codex 並走 | 未採用 |
| `obsidian-skills` ([[kepano]]) 導入 | 未採用 |
| Junction による `_shared-ai/skills/` | 未採用 |

## 課題 (本Wiki スケールに伴う想定リスク)

[[ryu-2026-05-15-codex-vs-claude-code-obsidian]] が「Before の限界」として挙げる5項目は、本Wiki でも将来同じ形で顕在化しうる:

1. **コンテキスト枯渇**: Vault 全体把握型クエリで context window を一度に大量消費
2. **5時間制限**: Claude Code 料金プランの rolling limit と運用リズムの噛み合わせ
3. **モデル更新で挙動変化**: Opus 4.7 でツール呼び出し頻度が変わるなど、半年単位の運用ロジック組み直しが必要
4. **Skill 発動の不安定さ**: 複数 skill 間の干渉、自動発動ロジックのブラックボックス性
5. **「コード生成」前提の思想とのズレ**: Markdown manipulation 主体の運用でツールが最適化されていない

本Wikiは現在 300ノード以下なので顕在化していないが、CLAUDE.md の Scale Plan に従い 300-500 ノードで再評価予定。

## Counter-arguments

- **「LLM が知識を勝手に整理してくれる」は誇張**: スキーマ設計、命名規則、bias check のすべては結局人間が初期設計する必要がある。本Wiki の CLAUDE.md も Motoki が方針を決定している
- **「使うほど賢くなる」の検証性**: ノート数の増加 = 賢さの増加ではない。リンク密度、横断利用頻度、誤情報の混入率などの方が本質的だが、これらを定量化する SOP は本Wikiにもまだない
- **コンパイル時の劣化**: LLM 要約は不可避的に情報量を削る。「raw → wiki」のたびに失われる情報を許容できるドメインと、許容できないドメイン (法律・医療・財務原文) の境界は曖昧

## Data gaps

- Karpathy 自身の元ツイート (2026-04-03, 2026-04-14頃) の正確な URL と本文
- 「41,000ブクマ」されたとされる Karpathy 元ポストの一次確認
- Karpathy が PKM について書いた他の論考 (Twitter スレッド、Eureka Labs ブログ等)
- 「コンパイラ兼司書」というメタファーを最初に使った人物 ([[ryu-obsidian]] か Karpathy 本人か)
