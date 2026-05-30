---
title: "LINT"
tldr: "wiki/ 全体の健全性チェック。矛盾・孤立ページ・壊れた[[link]]・古い frontmatter を洗い出す。"
date_created: 2026-05-23
date_modified: 2026-05-23
type: sop
tags: [sop, operations]
sources: []
explored: false
confidence: high
---

# LINT

## When to Use

月 1 を目安に定期実行。または、ページ数が急に増えた直後・大規模 INGEST 後・スキーマ変更後など、「全体の整合性が崩れてそう」と感じたタイミング。

## Steps

1. ページ間の矛盾を探す（同じ事実に対して反対の記述がないか）。
2. 孤立ページを探す（inbound link が 0 のページ）。
3. 壊れた `[[wikilink]]` を探す（リンク先ファイルが存在しない）。
4. frontmatter の必須フィールド欠落を検出する（[[quality-standards]] 参照）。
5. 古いコンテンツをフラグする（`date_modified` から 6 ヶ月以上経過）。
6. 「頻繁に言及されているのにページ化されていない概念」をリストアップし、新規ページ作成を提案する。
7. 別名で重複している概念を見つけてマージする。
8. 自動修正できるものは修正する（タイポ・frontmatter 不備など）。
9. レポートを `wiki/outputs/lint-report-{YYYY-MM-DD}.md` として保存する。

## Notes

- マージ判断は機械的にやらず、ユーザーレビューを挟む（特に astrology / research など意味の取り違いが起きやすいドメイン）。
- レポートには「自動で直したもの」「ユーザー判断が要るもの」を分けて書く。
- スケール戦略（300/500 ページの閾値）はメインの CLAUDE.md を参照。
