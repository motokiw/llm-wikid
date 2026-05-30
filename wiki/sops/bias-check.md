---
title: "Bias Check"
tldr: "全 concept / synthesis / source ページに Counter-arguments と Data gaps を必須化し、矛盾は callout で明示する手順。"
date_created: 2026-05-23
date_modified: 2026-05-23
type: sop
tags: [sop, quality]
sources: []
explored: false
confidence: high
---

# Bias Check

## When to Use

concept / synthesis / source 型のページを新規作成・更新するすべての場面。AI が echo chamber を作らないための最後の門番。

## Steps

1. ページ末尾に下記 2 セクションが存在するか確認する。なければ追加。

   ```markdown
   ## Counter-arguments
   [このページの主張に反する見方・反証]

   ## Data gaps
   [分かっていないこと・足りないソース・要追跡事項]
   ```

2. ページ本文中で 2 ソースが対立しているところを探す。
3. 対立は **Obsidian の callout 構文** で必ず明示する：

   ```markdown
   > [!contradiction] Source A vs Source B
   > [[source-a]] claims X, but [[source-b]] claims Y.
   > Resolution: {取った立場、または "unresolved - flagged for review"}.
   ```

4. 「however, some argue...」のような散文での流し方は使わない。スキャナビリティが落ちる。

## Notes

- callout の `[!contradiction]` は Obsidian で視覚的に目立つブロックになる。
- Resolution 欄が `unresolved - flagged for review` のままになっている矛盾は、[[lint]] 実行時に集計されるべきターゲット。
- Counter-arguments / Data gaps が空のページは [[lint]] で警告を出す（健全性指標）。
- ソースが対立しているときの一般則：直近性（recency）を優先するが、それは「より深い理論ソース＞古い概説書」を覆す根拠にはならない。
