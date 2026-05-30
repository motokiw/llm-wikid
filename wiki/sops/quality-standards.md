---
title: "Quality Standards"
tldr: "wiki/ 全ページに適用する語数・引用・命名・リンクの品質基準。ページ作成しきい値もここに集約。"
date_created: 2026-05-23
date_modified: 2026-05-23
type: sop
tags: [sop, quality]
sources: []
explored: false
confidence: high
---

# Quality Standards

## When to Use

ページを新規作成・更新する前後の品質チェックポイント。[[ingest]] / [[query]] / [[explore]] のいずれでも、最後にこの基準を満たしているか確認する。

## Page Creation Threshold

- **Full page**: 同一主題が 2 つ以上のソースに登場する場合に作成。
- **Stub page**: 言及が 1 ソースだけ → frontmatter ＋ 一行定義 ＋ ソースリンクだけの最小ページ。
- **Never**: `[[wikilink]]` を空ターゲットのまま放置しない。必ず stub を作るかリンクを外す。

## Word Counts

- **Source summaries**: 200-500 words。コピペ禁止、必ず synthesize する。
- **Concept articles**: 500-1500 words。明確な lead section から始める。

## Citation & Linking

- 主張は **必ず** ソースページに紐付ける。`[[source-page]]` で引用する。
- 内部相互参照には `[[wikilinks]]` を使う（生 URL や手書きパスは使わない）。
- 同じ概念へのリンクは、各 section の **最初の出現のみ**。
- 重要語句は **最初の使用時に bold** で強調する。

## Conflicts & Recency

- 矛盾を発見したら散文で流さず、[[bias-check]] の `[!contradiction]` callout を使う。
- ソースが衝突したら直近性（recency）を優先する。ただし古い一次理論より新しい解説記事を優先する理由にはならない。
- ソースで明示的に支持されていない connection は作らない。

## Style

- em dash（—）は使わない。regular dash か読点・カンマで代用する。
- ファイル名は **kebab-case の英数字**、すべて lowercase。
- Source summary のファイル名: `{author-or-source}-{year}-{short-title}.md`（例: `bowles-gintis-2011-cooperative-species-preface.md`）。
- 日本語起源のトピックは英数字に transliterate する（`shichu-suimei.md`、`四柱推命.md` ではない）。
- ページ本文は **ソースのネイティブ言語**で書く。日英コンセプトはクロスリンクで繋ぐ（例: `[[roe]]` と `[[jiko-shihon-rieki-ritsu]]`）。

## Frontmatter Hygiene

- 全ページに [[#Frontmatter Schema]] 準拠の YAML を付ける（→ メイン `CLAUDE.md` の Frontmatter Schema 節参照）。
- `explored: true` を AI が設定することは **禁止**。ユーザーレビュー後にのみ true になる。
- `confidence` は正直に：high / medium / low / uncertain。多ソース裏付けがないのに high を付けない。

## Notes

- ここに書かれた数値（語数 / 月数）はガイドラインで、超えていても問題が起きていなければ無理に圧縮しない。
- 機械的に検知できるルール（フロントマター欠落・em dash 含む・kebab-case 違反など）は [[lint]] でチェック対象にする。
