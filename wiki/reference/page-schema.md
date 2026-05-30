---
title: "Reference: Page Schema & Directory Structure"
tldr: "Frontmatter schema, validation gate, page types, tag policy, and the wiki/raw directory layout. The MotokiWiki-specific data structure that any tool (Claude or Codex) must follow when editing pages."
date_created: 2026-05-30
date_modified: 2026-05-30
type: meta
tags: [reference, schema]
explored: false
confidence: high
---

# Reference: Page Schema & Directory Structure

> CLAUDE.md からの分離ファイル。MotokiWiki 固有の「ページの構造」を定義する。文体・横断ルールなどツール非依存の規約は [[shared-conventions]] を参照。

## Frontmatter Schema

Every wiki page MUST have YAML frontmatter:

```yaml
---
title: "Page Title"
tldr: "One to two sentence TLDR - used for index scanning to save tokens"
date_created: YYYY-MM-DD
date_modified: YYYY-MM-DD
type: concept | entity | source | project | sop | synthesis | output | meta
tags: [topic-tag, another-tag]
sources: ["[[source-page]]"]
original_url: "https://..." # For source pages - link to the original content
explored: false # Validation gate. Only a human sets this to true. AI always sets false.
confidence: high | medium | low | uncertain # How confident is the content? Be honest.
---
```

## Validation Gate

`explored` defaults to **false** on every AI-created or AI-updated page. Only the user can set it to `true` after reviewing the content. This prevents blind trust in AI-generated knowledge. The agent must never set `explored: true`.

`confidence` signals how well-supported the content is:

- **high** - multiple corroborating sources, well-established topic
- **medium** - single source or limited evidence, reasonable synthesis
- **low** - speculative, early-stage idea, thin evidence
- **uncertain** - contradictory sources or insufficient information

## Page Types

| Type | What it is |
|------|-----------|
| concept | An idea, framework, or topic |
| entity | Person, company, tool, protocol |
| source | Summary of one raw source |
| project | Active project with goals and context |
| sop | Repeatable process or workflow |
| synthesis | Cross-cutting analysis across sources |
| output | Filed answer to a query |
| meta | Infrastructure file (index, log, dashboard, hot). Excluded from default knowledge filters. |

### Page Type Extension

- `meta` type is used for infrastructure files (index.md, log.md, dashboard.md, hot.md). These are not knowledge content and should be excluded from default Dataview/Bases filters that scan knowledge pages.

## Tag Policy

- Tags describe what a page is **about** (topical themes, domain).
- Wikilinks reference what a page **mentions or cites** (specific entities).
- Do not include entity names (companies, people, tools) as tags; use wikilinks instead. Entity discovery is done via backlinks, not tag search.

## Directory Structure

### Wiki

- `wiki/index.md` - Master index linking every page with TLDR for fast scanning
- `wiki/log.md` - Append-only changelog of all operations
- `wiki/concepts/` - Concept pages (ideas, frameworks, topics)
- `wiki/entities/` - Entity pages (people, companies, tools, protocols)
- `wiki/sources/` - Source summary pages (one per raw source)
- `wiki/syntheses/` - Cross-cutting analysis across sources
- `wiki/outputs/` - Filed answers to queries
- `wiki/sops/` - Repeatable processes and workflows
- `wiki/reference/` - Schema reference detail split out of CLAUDE.md (this folder)
- `templates/` - Starter templates per page type (for Obsidian Templater)

### Raw

- `raw/ideas/` - Idea notes and brainstorms
- `raw/bookmarks/` - Bookmarked tweet and article sources
- `raw/x-archive/` - X archive tweets (exported from X/Twitter)
- `raw/clippings/` - Obsidian Web Clipper inbox. Everything lands here. During INGEST, files get sorted to the correct subfolder and removed from clippings.
- `raw/articles/` - Long-form articles and blog posts (sorted from clippings)
- `raw/papers/` - Research papers and PDFs (sorted from clippings)
- `raw/assets/` - Images, videos, and other media

New wiki pages go in the subfolder matching their `type` frontmatter field. Wikilinks use filename only (Obsidian resolves via shortest-path setting).
