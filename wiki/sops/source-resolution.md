---
title: "Source Resolution"
tldr: "raw/ の URL・添付ファイルを、種別ごとに正しいツールで本文化する標準手順（Resolve Before Classify）。"
date_created: 2026-05-23
date_modified: 2026-05-23
type: sop
tags: [sop, ingest]
sources: []
explored: false
confidence: high
---

# Source Resolution

## When to Use

`raw/` は messy inbox。[[ingest]] の Phase 2（RESOLVE）で、各入力ファイルを実コンテンツに「展開」してから分類フローに渡す必要がある。リンクだけ／メタデータだけの状態で classification に渡してはいけない。

## Steps

1. ファイルが何の型かを判定する（URL なのか、PDF なのか、生メモなのか）。
2. 下表の Resolution Tool Mapping に従い、対応ツールで本文を取得する。
3. 添付メディア（画像・動画）があれば Media Extraction 節の手順で必ず保存・解析する。
4. 取得結果で `raw/` のファイルを in-place 更新する。`original_url` / `fetched` / `source_tool` は frontmatter に残す。
5. これで [[source-classification]] に渡せる状態になる。

## Resolution Tool Mapping

| Input Pattern | Tool | What It Extracts |
|--------------|------|-----------------|
| YouTube URL (youtube.com, youtu.be) | `yt-dlp` | Transcript (auto-subs), title, description, metadata |
| X/Twitter URL (x.com, twitter.com) | X API (OAuth) | Tweet text, thread, author, metrics. 動画/画像があれば `yt-dlp` 併用＋画像 DL |
| Web URL / Reddit URL | `scrapling` | Page content, title, author, date |
| PDF file (.pdf) | Read directly / `summarize` CLI | Full text extraction |
| Bookmark dump (list of URLs) | 各 URL を個別解決 | URL ごとに 1 ファイル |
| Plain text / notes / ideas | そのまま読む | 解決不要 |

## Media Extraction

### Images

- `raw/assets/images/` に kebab-case の説明的な名前で保存。
- 画像内容（diagrams / screenshots / infographics / memes / charts）を解析し、source 要約に含める。
- raw ファイルの frontmatter に `media: ["raw/assets/images/filename.png"]` を記録。
- wiki source ページに `![[raw/assets/images/filename.png]]` で embed。

### Videos

- `yt-dlp --write-auto-sub --skip-download` で字幕を抽出。
- サムネイルを `raw/assets/images/` にダウンロード。
- 2 分未満の短尺動画は、視覚的な内容も要約に書く。
- raw frontmatter に `media_transcript: "raw/assets/filename-transcript.txt"`。

画像は本体情報を持っていることが多い。「フレームワークを共有する」とだけ書いてあって肝心の図がない状態の wiki は使い物にならない。**視覚情報をテキスト要約に翻訳する** ことが Resolution の本質。

## Resolved File Frontmatter

```markdown
---
original_url: https://example.com/article
fetched: 2026-05-23
source_tool: scrapling
---

[Full fetched content here]
```

## Tool Dependencies

| Tool | Install | Auth |
|------|---------|------|
| `yt-dlp` | `pip install yt-dlp` (Windows) | None |
| `scrapling` | `pipx install scrapling` | None |
| X API | Official API (OAuth 2.0) | Bearer token + client credentials in `.env` |
| `summarize` (optional) | macOS 限定 Homebrew formula。**Windows ではスキップ**し Claude の組み込み要約を使う | None |

## Notes

- Environment Notes: ユーザーは Windows 環境。`brew install` のサンプルは読み替える。
- ツールが取得失敗しても勝手に推測で本文を作らない。失敗ログを残して次に進む。
