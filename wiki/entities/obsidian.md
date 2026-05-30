---
title: "Obsidian"
tldr: "ローカルファースト、Markdown ベースの PKM (パーソナル ナレッジ マネジメント) ノートツール。プレーンテキストの `.md` ファイル群を Vault と呼ばれる単一フォルダで管理し、[[wikilink]] 記法でノート間グラフを構築する。本Wiki そのものが Obsidian Vault として運用される。CEO は [[kepano|Kepano (Steph Ango)]]。2026年に入り Agent Skills を介した LLM 連携 (Claude Code / Codex) が公式化された。"
date_created: 2026-05-16
date_modified: 2026-05-16
type: entity
tags: [tool, pkm, engineering]
sources: ["[[ryu-2026-05-12-obsidian-n8n-trading-ai]]", "[[ryu-2026-05-13-15min-ai-readable-vault]]", "[[ryu-2026-05-15-codex-vs-claude-code-obsidian]]"]
explored: false
confidence: medium
---

# Obsidian

本Wiki が運用される基盤ツール。本Wiki の `wiki/`、`raw/`、`templates/` ディレクトリ群は Obsidian の Vault 構造に直接対応する。

## Key Properties

- **ローカルファイルベース**: ノートは `.md` ファイル、メディアは Vault 内に配置。クラウド非依存
- **[[wikilink]] 記法**: ノート間リンクをショート名で記述、Obsidian がパス解決
- **Graph View**: ノード = ノート、エッジ = リンクで Vault 全体を視覚化
- **Plugin エコシステム**: コミュニティプラグイン (Dataview, Templater, Bases 等) で機能拡張
- **CLI 連携**: 2026年に Agent Skills を介した [[claude-code|Claude Code]] / [[codex|Codex]] 接続が公式化

## 本Wiki での運用

CLAUDE.md で定義されるスキーマ (frontmatter、page types、命名規則) は Obsidian の Vault 慣行に乗っている。Obsidian 自体の機能 (Graph View、Dataview、Bases) は LLM エージェントの補助ではなく **人間側の閲覧 UI** として使用される。

## Data gaps

- 本Wiki が依存している具体的なプラグインリスト・バージョンの記録
- Obsidian Sync vs Git ベース運用の比較 (本Wiki は Git 採用)
- Bases (新型 Dataview 後継) の本Wiki Dashboard での活用度合いの記録は別途必要
