---
title: "Reference: Integrations, Hot Cache, Briefings & Scale Plan"
tldr: "External integrations (Git, Obsidian, Web Clipper), the session hot-cache mechanism, the cron-scheduled research-lab briefings, and the page-count scale plan. Operational detail split out of CLAUDE.md."
date_created: 2026-05-30
date_modified: 2026-05-30
type: meta
tags: [reference, schema]
explored: false
confidence: high
---

# Reference: Integrations, Hot Cache, Briefings & Scale Plan

> CLAUDE.md からの分離ファイル。外部連携・セッションキャッシュ・自動配信・スケール計画をまとめる。

## External Integrations

- **Git**: Version control for the vault. Every change is reversible.
- **Obsidian**: Browse and read the wiki. Graph view for connections. Dataview for queries.
- **Obsidian Web Clipper**: Save location set to `raw/clippings/`. Clip anything - tweets, articles, Reddit, YouTube, GitHub. During INGEST Phase 0, files get sorted to the correct raw/ subfolder based on source URL, then removed from clippings/.

## Session Memory (Hot Cache)

`wiki/hot.md` is a rolling short-term cache of recent sessions. It exists so new conversations don't need a recap.

- **Read it**: auto-injected at SessionStart via hook in `.claude/settings.json`. No action needed.
- **Write it**: auto-regenerated at Stop via `scripts/update-hot-cache.sh` (calls `claude -p` one-shot in the background, 90s timeout, fails silently so it never blocks session shutdown).
- **Scope**: last session + recent decisions + open threads. NOT a replacement for `log.md` (permanent) or `index.md` (structural). If you find yourself writing long-form content into `hot.md`, that belongs in a concept/synthesis page instead.
- **Editing**: You can edit `hot.md` manually to correct the cache or seed context for the next session. The Stop hook preserves edits because the regeneration prompt passes previous hot.md contents as input.

## Automated Briefings (research-lab plugin)

研究室AI社員のうち、cron で自動起動するものをここで一覧管理する。各社員の詳細は research-lab プラグインの SKILL.md を参照。

| Cadence | Employee | Time (KL) | Purpose | Delivery |
|---------|----------|-----------|---------|----------|
| 平日朝 | `daily-brief` (社員16) | 月〜金 6:00 | 過去24h × 直近7日 × 直近30日 の接続・繰り返しテーマ・今日の問いを surface | Slack DM + Gmail (motokiw@gmail.com, motokiw@sunway.edu.my) + `wiki/reports/daily-brief/{YYYY-MM-DD}.md` |
| 週次（月） | `idea-scout` (社員1) | 月 7:00 | Current Focus を起点に1〜3個の研究アイディア候補を提案 | Slack DM + Gmail |
| 週次（金） | `weekly-review` (社員12) | 金 16:00 | 過去1週間の社員出力を5軸ルーブリックで採点、SKILL.md 改善案を提示 | `/research/_weekly-reviews/{YYYY-WW}.md` |

<important if="自動配信の出力を読むとき / when reading auto-delivered briefings">

- `wiki/reports/daily-brief/` 配下のページは `type: output` で `explored: false`。気付きが新しければ手動で深掘りし、`wiki/concepts/` や `wiki/syntheses/` に昇格させる。
- 自動配信が「自明な内容」「励まし」「一般論」を返してきたら、それは禁止事項違反。該当社員の SKILL.md を archivist 経由で改訂する。
- 鮮度警告（Current Focus が14日以上更新なし）が出たら、まず Current Focus を更新してから次の自動配信を待つ。

</important>

## Scale Plan

| Pages | Strategy |
|-------|----------|
| 0-300 | File-based, `index.md` TLDR scanning. Current approach. |
| 300-500 | Add `qmd` - local markdown search with hybrid BM25/vector + LLM re-ranking. CLI and MCP server. |
| 500+ | Consider structured DB (PostgreSQL/Supabase). |
