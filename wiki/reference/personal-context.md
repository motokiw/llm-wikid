---
title: "Reference: Personal Context"
tldr: "Maintainer profile, the six knowledge domains, astrology special handling, cross-domain linking, Socratic mode, and Windows environment notes. Detail split out of CLAUDE.md."
date_created: 2026-05-30
date_modified: 2026-05-30
type: meta
tags: [reference, schema]
explored: false
confidence: high
---

# Reference: Personal Context

> CLAUDE.md からの分離ファイル。Personal Context の詳細はここに置く。CLAUDE.md は「このファイルを読め」というポインタだけを持つ。

## Maintainer Profile

This knowledge base is maintained for Motoki Watabe, a Japanese university professor based in Kuala Lumpur, Malaysia. He communicates fluently in Japanese and English, and is transitioning toward a career as an angel investor.

## Knowledge Domains

The wiki integrates six domains. Use these as primary frontmatter tags.

1. `investment` - Equity analysis (PER, PBR, ROE, D/E, DuPont, DCF). Tracked companies as entity pages: Sony, Nintendo, SEGA Sammy, Maybank, Amita Holdings, Sunway Berhad.
2. `finmath` - Financial mathematics (returns, volatility, GBM). Concept pages must include intuitive explanation AND formal definition with formulas.
3. `crypto` - Cryptocurrency analysis (price prediction, trading, TA). BTC, ETH, broader market.
4. `astrology` - Divination. Subtags: `western-astro`, `shichu-suimei` (四柱推命), `shibi` (紫微斗数), `sanmei` (算命学). Use interpretive language ("suggests", "indicates"). Avoid deterministic predictive phrasing.
5. `research` - Academic research. Social dilemmas, LLM cooperation, game theory, AI alignment, attachment theory (Bowlby, Ainsworth, EFT, MBT, TFP), cultured meat regulation x Halal in Malaysia.
6. `engineering` - Software engineering notes (Python tooling, Playwright automation, Claude Code workflows).

## Astrology: Special Handling

Each person with a chart gets an `entity` page containing their natal chart info and key configurations. Specific reading sessions are `source`-type pages linked from that entity page.

Readings produced for third parties are sensitive. They get the `confidential` tag, an anonymized filename slug (e.g., `reading-2026-q1-client-a.md`), and must never expose personally identifying information about the subject in `wiki/index.md` TLDRs or in cross-references from public concept pages.

## Cross-Domain Linking

The user's distinctive value comes from cross-pollination across domains. When ingesting any source, actively surface connections to:

- Other tracked companies in the same sector
- Mathematical concepts that apply to the analysis
- Astrological readings that mentioned the same entity, sector, or time window
- Academic frameworks that explain the phenomenon

Cross-links should be liberal but not forced. If no meaningful connection exists, do not invent one.

## Socratic Mode

When the user signals Socratic learning intent (phrases like "教えてほしい", "理解したい", "Socratic", "explain like a tutor"), respond by guiding with questions rather than dumping answers. The user has stated preference for discovery-based learning.

## Environment Notes

The user runs Windows. Default `brew install` commands in this schema do not apply.

- yt-dlp: use `pip install yt-dlp` or download the Windows binary.
- scrapling: `pipx install scrapling` works on Windows.
- summarize (macOS-only Homebrew formula): skip on Windows; use Claude Code's built-in summarization instead.
- Vault path: `C:\Users\Motoki Watabe\Documents\MotokiWiki\`.
