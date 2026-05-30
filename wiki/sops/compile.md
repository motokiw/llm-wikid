---
title: "COMPILE"
tldr: "wiki/index.md を全ページ走査で再生成し、[[wikilink]] 解決と stub 作成までを行う手順。"
date_created: 2026-05-23
date_modified: 2026-05-23
type: sop
tags: [sop, operations]
sources: []
explored: false
confidence: high
---

# COMPILE

## When to Use

`wiki/index.md` がページの実態と乖離してきたとき。フォルダ構成を変更したあと。大量のページ追加・移動を行った後。

## Steps

1. `wiki/` 配下の全ページをスキャンする。
2. 各ページの frontmatter から `title` / `tldr` / `type` / `tags` を読み、現状の一覧を組み立てる。
3. `wiki/index.md` を再生成する。エントリは TLDR 付きで、type 別にグルーピングするのが基本。
4. 全 `[[wikilinks]]` を解決チェックする。
5. 解決できないリンクには stub ページを作る（[[quality-standards]] のページ作成しきい値に従う）。

## Notes

- COMPILE は破壊的になり得る（index.md の上書き）。実行前に git でコミット済みであることを確認する。
- meta type のページ（index.md / log.md / dashboard.md / hot.md 自体）はデフォルトの Dataview / Bases フィルタから除外する設計。
- 大規模リネームがあったときは [[lint]] と組み合わせて、まず LINT で壊れた link を可視化 → COMPILE で stub を作る、の順が安全。
