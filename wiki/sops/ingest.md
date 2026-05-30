---
title: "INGEST"
tldr: "raw/ にある未処理ソースを fetch・分類・要約し、wiki/ ページに昇格する標準手順。"
date_created: 2026-05-23
date_modified: 2026-05-23
type: sop
tags: [sop, operations]
sources: []
explored: false
confidence: high
---

# INGEST

## When to Use

`raw/` 配下に未処理のクリッピング・PDF・URL・メモが溜まったとき。`raw/clippings/` に Obsidian Web Clipper で投入したものはここで処理する。

## Steps

1. `raw/` を走査し、`wiki/` 内の対応 source ページがまだないファイルを抽出する。
2. **RESOLVE**: 各ファイルに URL や未解決参照が残っていれば、[[source-resolution]] の対応ツール（`yt-dlp` / X API / `scrapling` / 直接 Read など）で本文を取得し、`original_url` を frontmatter に保ったまま in-place で更新する。
3. [[source-classification]] のテーブルに従って種別（transcript / paper / report / article / tweet / reddit / notes）を確定し、型別の抽出フォーカスを適用する。
4. `wiki/sources/{author-or-source}-{year}-{short-title}.md` として source 要約ページを作成する（200-500 words、コピペ禁止、必ず synthesize）。
5. 本文中に登場する concepts / entities / projects を洗い出す。
6. 2 つ以上のソースに登場する概念は full page を作成。1 つだけならフロントマター＋一行定義の stub にする（[[quality-standards]] のページ作成しきい値参照）。
7. 既存ページは **上書きせず追記**。新情報を末尾に足す形にする。
8. 関連箇所に `[[wikilinks]]` を付け、既存ページとの繋がりを明示する（最初の出現のみ）。
9. [[bias-check]] を実行：Counter-arguments と Data gaps セクションを必ず追加する。
10. `wiki/index.md` を更新（新規ページ追加、TLDR 更新）。
11. `wiki/log.md` に日付・operation・触ったページ一覧を append する。

## Notes

- `raw/clippings/` の Obsidian Web Clipper inbox は、Phase 0 で URL を見て正しい `raw/{articles,papers,bookmarks,...}/` に移動し、`clippings/` からは取り除く。
- `explored: true` を AI が設定することは禁止。常に `false`。
- 画像つきソースは [[source-resolution]] の Media Extraction セクションに従って必ず画像を `raw/assets/images/` に保存し、要約に含める。
