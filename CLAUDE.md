# LLM Knowledge Base - Schema (Command Center)

## Overview

Personal knowledge base maintained by an LLM agent.
Raw sources live in `raw/`. The compiled wiki lives in `wiki/`.
You (the AI) maintain all wiki content. The user directs strategy and source
collection; you execute compilation, maintenance, and queries.

This is NOT RAG. Knowledge is pre-compiled into wiki pages. The agent reads
structured pages, not raw chunks. Every query compounds the system.

This file is the **command center**: kept thin on purpose. The static detail
(schema, domains, practices, conventions) lives in the files indexed below. Read
the relevant one when the task needs it. Only the **Current Focus** section
changes weekly; everything above and below it is stable structure.

## Reference Index

詳細はここから各ファイルへ飛ぶ。CLAUDE.md には要点とポインタだけを置く（細則は二重に書かない）。

| 読むべき場面 | ファイル |
|------|------|
| 文体・命名・wikilink・バイアス対策・進め方（ツール非依存・正本） | `_shared-ai/conventions/shared-conventions.md` |
| frontmatter スキーマ / page type / validation gate / ディレクトリ構成 | `wiki/reference/page-schema.md` |
| Maintainer profile / 6ドメイン / astrology / 横断リンク / 環境メモ | `wiki/reference/personal-context.md` |
| 外部連携 / hot cache / 自動配信(briefings) / scale plan | `wiki/reference/integrations.md` |
| エージェントの作業作法（plan-first / subagents / phase gates ほか） | `wiki/reference/operating-practices.md` |
| Codex 用の入口（同じ思想の別実装） | `AGENTS.md` |
| 共有レイヤーの運用ルール・L1/L2/L3 判断・棚卸し | `_shared-ai/README.md` |

セッション開始時の短期キャッシュは `wiki/hot.md`（SessionStart hook で自動注入）。仕組みは `wiki/reference/integrations.md` 参照。

## Operations & Detailed SOPs

詳細手順は `wiki/sops/` 配下に切り出してある。CLAUDE.md からはポインタのみ。

| Operation | SOP page | What it covers |
|-----------|----------|----------------|
| **INGEST** | [[ingest]] | raw/ の未処理ソースを fetch・分類・要約し wiki/ に昇格 |
| **QUERY** | [[query]] | 質問に対する回答を組み立て output ページとして filed |
| **EXPLORE** | [[explore]] | 既存ページの Data gaps を埋める深掘り |
| **LINT** | [[lint]] | 矛盾・孤立ページ・壊れたリンクの定期検知 |
| **COMPILE** | [[compile]] | index.md の再生成と stub 作成 |
| Resolve before classify | [[source-resolution]] | URL・PDF・添付メディアをツール別に本文化 |
| Classify after resolve | [[source-classification]] | 型別の抽出フォーカス（paper / tweet / transcript ...） |
| Bias hygiene | [[bias-check]] | Counter-arguments / Data gaps / `[!contradiction]` callout |
| Page quality bar | [[quality-standards]] | 語数・命名・引用・ページ作成しきい値・em dash 禁止など |

<important if="Operations / 抽出ロジック / 品質基準のいずれかを実行するとき">

- このテーブル経由で対応する SOP ページを **必ず開いてから着手**する。CLAUDE.md の要約だけで動かない。
- SOP を改定したら、変更を `wiki/log.md` に記録する。

</important>

## Current Focus

> **動的セクション (Dynamic)**: このセクションだけが「今の優先順位」。上下の構造ルールとは別物として扱う。
> **更新頻度**: 毎週月曜の朝5分でこのセクション全体を書き換える。書き換えないと AI は古い優先度のまま動き続ける。
> **AIへの効き方**: エージェントは起動時に Overview の次にここを読み、QUERY / EXPLORE / INGEST / 回答生成の判断に重みを付ける。
> **鮮度チェック**: `Last Updated` が 14 日以上前のとき、AI は応答の冒頭で「Current Focus の鮮度が落ちている (last updated: YYYY-MM-DD)」と必ず警告すること。

### This Week's Focus
今週もっとも重要な 3 つ。「研究 or 投資」「教育」「私生活」から 1 つずつ書くと、AI が領域横断で判断できる。
-  Leadership Quarterlyに投稿予定の論文を完成、投稿
- エンジェル投資家としての勉強を開始
- 自分の知識を利用して、副業としてお金を稼ぐ案を検討
- KosugiとのMonitoring論文を完成、投稿
- Rodneyの採点自動化を完成


### Active Projects
複数セッションをまたぐ進行中プロジェクトと、次のマイルストーン。完了したら `wiki/projects/` に残しつつ、このリストからは除外する。


### Investment Watchlist
重点追跡対象。AI は QUERY / EXPLORE 時にここを最優先する。網羅リストではなく「今ホットな subset」を入れる。
- **Listed equities**: [[rhb]], [[public-bank]], [[ionq]], [[maybank]], [[sunway-berhad]], [[ibm]], [[cimb]], [[amita-holdings]]
- **Private / angel pipeline**: 特になし
- **Sectors of interest**: — (cultured meat × halal regulation / KL-listed mid-cap)

### Active Research Threads
深掘り中の学術テーマ。新規 paper の INGEST 時にここのスレッドへ紐付ける。各スレッドの中核 wiki ページにリンクして、AI が QUERY/EXPLORE 時に正しい起点を選べるようにする。

- **山岸 trust theory の現代的拡張(LLM cooperation / cross-cultural)** — 中核ページ: [[yamagishi-2011-trust-evolutionary-game]], [[trust]], [[assurance]], [[emancipation-theory-of-trust]]。直近の派生スレッド: [[motoki-2026-axelrod-ai-pd-tournament-research-idea|Axelrod 選手権を LLM エージェントで再現]]。
- **Sustainability と社会的ジレンマの関係** — 中核プロジェクト: [[sustainability-literature-review]]。Brundtland 1987 系譜 / Ostrom 1990 系譜を [[social-dilemma]] 視点で再分類することがゴール。
- **Sikh Langar の社会的ジレンマ観点からの分析** — 中核アイデア: [[motoki-2026-research-ideas-hiphop-langar]]。一次資料カタログ: [[motoki-2026-sikh-papers-index]] (HIGH 関連度 8件特定済み、Malaysia 現地論文 [Gill et al. 2015] が最重要)。鍵概念: [[sikh-langar]], [[sikhism]], [[gurdwara]], [[free-rider-problem]], [[social-niche-construction]]。理論的下敷き: [[bowles-gintis-2011-cooperative-species-preface]], [[yamagishi-2011-trust-evolutionary-game]]。
- **Hip-hop の米日受容過程の対比研究** — 中核アイデア: [[motoki-2026-research-ideas-hiphop-langar]] (共通アイデアメモ)。鍵概念: [[hip-hop]], [[cultural-reception]]。現時点で文献収集未着手 — raw/papers/ への投入が次アクション。
- 反復囚人のジレンマにおけるZD戦略の研究の最新動向を追いかける、さらに人間がなぜ信頼と公正感を重視するかを解き明かす研究にツつなげたい


### Open Questions
解像度を上げたい未解決の問い。QUERY / EXPLORE の起点になる。問いが3か月以上 open なら、source 不足か frame の作り直しが必要なサイン。
- (例) 東アジア企業の ROE を DuPont 分解したとき、sector 別に再現するパターンはあるか
- マレーシア在住 Sikh コミュニティの Langar 運営は、印パの伝統と何が異なるか (規模・財源・参加者構成・diaspora identity 維持機能)。[[motoki-2026-sikh-papers-index]] の Gill et al. 2015 と Shamsul & Kaur 2011 が起点。
- LLM 同士の反復囚人のジレンマで、人間の協力規範 (Tit-for-Tat、許し、罰) のうちどれが訓練データ由来でどれが真に creative emergent か。[[motoki-2026-axelrod-ai-pd-tournament-research-idea]] が起点。

### Personal / Family
仕事以外で今週重要なこと(家族イベント・健康・KL生活)。astrology の reading 結果でこの週に注意すべき事項があればここに転記する。
- 5-21　妻の誕生日

### Last Updated
2026-05-28

## Hard Rules（絶対遵守・詳細は shared-conventions）

- `explored: true` を AI が設定することは禁止。常に `false`。
- 空ターゲットの `[[wikilink]]` を残さない（stub を作る）。
- Counter-arguments / Data gaps セクションを省略しない。
- em dash (—) は使わない（regular dash / 読点で代用）。

> 上の4つはツール非依存の共通ルール。完全版・背景は `_shared-ai/conventions/shared-conventions.md`。
> このスキーマ自体が SSoT。同じ事実を 2 箇所に書かない（フロー = `raw/`、ストック = `wiki/`）。

## Folder Priority Rule (project-folder takes precedence)

<important if="Motoki が MotokiWiki 以外のフォルダ（例: Nakama, Kosugi 等）を同時に mount している場合">

- 「論文を扱って」「投稿用にして」「レビューして」など **具体的な論文プロジェクトを指定しない曖昧な指示** を受けたとき、AI は **MotokiWiki 以外の mounted フォルダにある論文を最優先する**。
- 理由: MotokiWiki は Motoki の knowledge base 全体（複数論文が並存）。一方、追加 mount されているフォルダ（Nakama, Kosugi など）は「今ホットに作業している論文プロジェクト」だから。
- 複数の追加フォルダが mount されている場合は、`Active Projects` セクションで「Next」が最も近い、または最近 date_modified が新しい論文を優先する。判断がつかない場合は **AskUserQuestion で確認**。
- 例: Nakama フォルダが mount されている時に「OS にレビューして」と言われたら、Nakama 内の論文（fluidity-longitudinal 等）を対象とする。Kosugi の monitoring-trust 論文は対象としない。

</important>
