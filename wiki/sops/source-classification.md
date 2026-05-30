---
title: "Source Classification"
tldr: "Resolution 済みコンテンツを種別ごとに分類し、フォーマット固有の抽出フォーカスを適用する手順。"
date_created: 2026-05-23
date_modified: 2026-05-23
type: sop
tags: [sop, ingest]
sources: []
explored: false
confidence: high
---

# Source Classification

## When to Use

[[source-resolution]] が完了した直後。本文が手元にある状態で、source 要約ページを書く前。Generic な要約をやってしまうと、フォーマットごとに違う「価値の核」を取りこぼす。

## Steps

1. 本文の型を判定する（transcript / paper / report / article / tweet / reddit / notes）。
2. 下表の Extraction Focus に従って、該当型の特性に合わせて抽出する。
3. 結果を `wiki/sources/{author-or-source}-{year}-{short-title}.md` として保存する。
4. [[bias-check]] を必ず通す（Counter-arguments / Data gaps を入れる）。

## Classification Table

| Source Type | Extraction Focus |
|------------|-----------------|
| **Transcript** (YouTube, meeting) | Speaker attribution, decisions made, action items, key quotes |
| **Paper/Research** | Method, findings, limitations, how it connects to existing knowledge |
| **Report** | Executive summary first, key metrics, recommendations |
| **Article/Blog** | Core thesis, supporting arguments, author's perspective |
| **Tweet/Thread** | Core claim, context, engagement signals, author credibility |
| **Reddit thread** | Original post thesis, top arguments for/against, consensus vs outliers |
| **Notes/Ideas** | Key ideas, questions raised, connections to other topics |

## Notes

- Generic extraction misses what makes each format valuable. 例えば論文を「articles」と同じ扱いで要約すると、method と limitations が抜け落ちる。
- 1 ソースが複数の型を兼ねる場合（例: paper を解説した YouTube 動画）は、主たる型で要約しつつ副次情報を補足する。
- 言語規約: 日本語ソースは日本語のまま要約、英語ソースは英語のまま要約。
