---
title: "Codex (OpenAI)"
tldr: "OpenAI の CLI / 汎用エージェント。2026-04 のアップデート以降「Codex for (almost) everything」として、コンピュータ操作、90+ プラグイン連携、画像生成、メモリ、マルチデイ自動化を担う汎用エージェントに格上げされた。GPT-5.5 系統。本Wikiでは [[claude-code|Claude Code]] との対比対象として登場し、[[ryu-obsidian]] がコンパイラ役 (raw → wiki 自動化) として推奨。本Wiki では未導入。"
date_created: 2026-05-16
date_modified: 2026-05-16
type: entity
tags: [tool, ai, engineering]
sources: ["[[ryu-2026-05-12-obsidian-n8n-trading-ai]]", "[[ryu-2026-05-13-15min-ai-readable-vault]]", "[[ryu-2026-05-15-codex-vs-claude-code-obsidian]]"]
explored: false
confidence: low
---

# Codex (OpenAI)

OpenAI の CLI ベース AI コーディングエージェント。本Wikiでは未導入。比較対象としてのみ参照。

## 既知の特徴 ([[ryu-2026-05-15-codex-vs-claude-code-obsidian]] 経由、一次検証推奨)

- **2026-04-16 "Codex for (almost) everything" ブログ**: 90+ プラグイン、メモリ、マルチデイ自動化が公式に組み込まれた
- **`~/.codex/skills/` 配下に skill を配置**、`AGENTS.md` で Vault 内にルール記述可能
- **Terminal-Bench 2.0**: 2026-04 時点 GPT-5.5 搭載 Codex で 82.7% ([[claude-code|Claude Code]] Opus 4.7 = 69.4%)
- **トークン効率**: 同等タスクで Claude Code に対し 72% 効率優位 (DataCamp / MorphLLM 比較)
- **npm DL**: 2026-03 時点で月次 1,453万 (12ヶ月で 177倍増)
- **`codex mcp add obsidian-mcp-tools`** で Obsidian Vault に CLI 接続可能 (本Wikiでは未実装)

## 弱み

- 日本語処理品質は [[claude-code|Claude Code]] より劣る (sutero, Note)
- SWE-Bench Pro (56.8%) は SWE-Bench Verified の Claude (80.8%) より大幅に下

## 本Wikiでの位置付け

現時点では概念上の比較対象。本Wikiが Codex を並走運用するかどうかは未決定。並走する場合の主な検討点:

- `_shared-ai/skills/` ディレクトリパターン (両ツールから junction 経由で同一 skill を呼ぶ) の Windows 環境での実装可能性
- `obsidian-skills` リポジトリ ([[kepano]] 公開) を本Wikiに導入するメリット
- ChatGPT Plus サブスクとの併用コスト

## Data gaps

- 「Codex CLI」のインストール方法・Windows 対応状況
- `obsidian-mcp-tools` の実態 (パッケージ名、保守体制、認証手順)
- 「90+ プラグイン」の一覧と本Wiki で関連性のあるもの
- 引用される他者検証 (FastDoctor, wakachikooo, tenkei) の一次記事 URL
