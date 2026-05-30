---
title: "Claude Code"
tldr: "Anthropic 公式の CLI ベース AI コーディングエージェント。ターミナル、デスクトップアプリ (Mac/Windows)、web (claude.ai/code)、IDE 拡張 (VS Code / JetBrains) で利用可能。本Wiki の主たる運用エージェントであり、CLAUDE.md のスキーマ・MEMORY 機構・skills を通じて [[obsidian|Obsidian]] Vault の Ingest / Compile / Query / Lint サイクルを実行する。2026-05時点のモデル系列は Opus 4.7 (1M context)、Sonnet 4.6、Haiku 4.5。"
date_created: 2026-05-16
date_modified: 2026-05-16
type: entity
tags: [tool, ai, engineering]
sources: ["[[ryu-2026-05-12-obsidian-n8n-trading-ai]]", "[[ryu-2026-05-13-15min-ai-readable-vault]]", "[[ryu-2026-05-15-codex-vs-claude-code-obsidian]]", "[[motoki-2026-x-urls-w20]]"]
explored: false
confidence: medium
---

# Claude Code

Anthropic が提供する AI コーディングエージェント。本Wiki の運用主体。

## 本Wiki での役割

- `CLAUDE.md` をプロジェクト指示として読み込み、スキーマ駆動でファイル操作する
- `.claude/skills/` 配下の skill 定義に基づいて INGEST / EXPLORE / QUERY / LINT / SAVE などのオペレーションを実行
- MEMORY ディレクトリ (`~/.claude/projects/.../memory/`) でセッション横断のユーザープリファレンスを保持
- Bash, Read, Write, Edit, Glob, Grep, Agent, WebFetch などのツール群を統合

## モデル系列 (2026-05-16時点)

| モデル | 用途 |
|---|---|
| Claude Opus 4.7 (1M context) | 本Wiki の主モデル。fast mode 対応 |
| Claude Sonnet 4.6 | 中量級タスク |
| Claude Haiku 4.5 | 軽量・低レイテンシ |

## 既知の比較ベンチマーク (出典確認推奨)

[[ryu-2026-05-15-codex-vs-claude-code-obsidian]] が引用する数字 (一次出典未検証):

- Terminal-Bench 2.0: Opus 4.7 = 69.4% (Codex GPT-5.5 = 82.7%)
- SWE-Bench Verified: 80.8% (Codex SWE-Bench Pro = 56.8%)
- 「日本語処理品質」は Claude Code 優位 (sutero, Note)

## Related

- [[CLAUDE]] - 本Wikiのスキーマ定義
- [[codex]] - 主たる比較対象
- [[obsidian]] - 連携先 Vault
- [[andrej-karpathy]] - LLM 教育的論考の発信源

## Data gaps

- 本Wiki が現在使用している Claude Code のバージョン記録
- `.claude/skills/` 配下の skill 一覧と発動条件の整理 (現状は `obsidian-skills` パターンの導入有無も含めて未整理)
- 「5時間ローリング制限」「fast mode」など料金プランの最新仕様の本Wiki側記録
