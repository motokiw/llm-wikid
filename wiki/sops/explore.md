---
title: "EXPLORE"
tldr: "既存ページの Data gaps を埋めるためにトピックを深掘りし、追加ソースで拡張する手順。"
date_created: 2026-05-23
date_modified: 2026-05-23
type: sop
tags: [sop, operations]
sources: []
explored: false
confidence: high
---

# EXPLORE

## When to Use

特定の概念・人物・企業について「もっと深く調べたい」と判断したとき。あるページの Data gaps セクションが目立ってきたとき。Active Research Threads の進捗を進めたいとき。

## Steps

1. トピック名・概念名を入力として受け取る。
2. 該当する `wiki/` ページが既にあれば読む。
3. ページの **Data gaps** セクションと未解決の Open Questions から、何を埋めるべきかを特定する。
4. 利用可能なツール（web search / `scrapling` / `yt-dlp` / X API）で追加情報を集める。
5. 新しい知見でページを拡張する。主張には必ずソース引用を付ける。
6. 外部から取り込んだ素材は `wiki/sources/` に新規 source ページを作る（[[ingest]] と同じ作法）。
7. 関連する concept / entity ページにクロスリファレンスを追加する。
8. `confidence` をソース品質と裏付け状況から更新する。
9. `explored: false` を必ず維持（人間の検証ゲート）。
10. `wiki/index.md` と `wiki/log.md` を更新する。

## Notes

- EXPLORE と [[ingest]] の違い: INGEST は raw 起点（「これを処理して」）、EXPLORE はトピック起点（「これを掘って」）。
- 深掘り時に新しいソースを掴んだら、そのソース処理自体は [[ingest]] / [[source-resolution]] / [[source-classification]] のフローを再利用する。
- 何度 EXPLORE しても Data gaps が埋まらないときは、問いの立て方を変えるか、より一次情報に近いソースに当たりにいくサインかもしれない。
