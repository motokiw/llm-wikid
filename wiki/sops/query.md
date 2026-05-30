---
title: "QUERY"
tldr: "ユーザーの質問に対して wiki/ から証拠ベースで回答を組み立て、output ページとして filed する手順。"
date_created: 2026-05-23
date_modified: 2026-05-23
type: sop
tags: [sop, operations]
sources: []
explored: false
confidence: high
---

# QUERY

## When to Use

ユーザーから具体的な質問・調べ物が来たとき。「教えて」「比較して」「まとめて」「○○について何が分かってる？」などのリクエストはこのフローに乗せる。

## Steps

1. `wiki/index.md` を読む。本文ではなく **TLDR だけ** をスキャンする（トークン節約）。
2. TLDR から関連ページを絞り込む。関係なさそうなものはここで切る。
3. 絞り込んだページの本文を読む。
4. 回答を組み立てる。主張には必ず `[[wiki page]]` への引用を付ける。
5. 回答を `wiki/outputs/{question-slug}.md` として保存する。`type: output`、`explored: false`、`confidence` は証拠の強さに従って正直に設定。
6. `wiki/index.md` と `wiki/log.md` を更新する。

## Notes

- 質問のスラッグはケバブケース英数字（例: `roe-comparison-japan-asean.md`）。
- ソースが対立しているときは [[bias-check]] の `[!contradiction]` callout を使って両論併記する。
- 出力に対する [[quality-standards]] の語数・引用ルールも遵守する。
- ユーザーが Socratic 学習モード（「教えてほしい」「理解したい」など）を要求している場合は、答えを出す前に問い返す形で進める。
