# AGENTS.md — Codex entry point for MotokiWiki

> Codex CLI 用の司令塔ファイル。Claude Code 用の `CLAUDE.md` と **同じ思想の別実装**です。
> 詳細は二重に書かず、共通規約と reference を指すだけにしています。

## このリポジトリは何か

Motoki Watabe の個人ナレッジベース（LLM Wiki）。生ソースは `raw/`、コンパイル済みの wiki は `wiki/`。
AI が wiki の内容を維持し、人間が戦略とソース収集を担う。これは RAG ではなく、知識を事前にページへコンパイルする方式。

## 最初に読むもの（順番）

1. **共通規約（必読・正本）**: `_shared-ai/conventions/shared-conventions.md`
   文体・命名・wikilink・バイアス対策・進め方・Hard Rules。Claude と Codex で共通。
2. **ページ構造**: `wiki/reference/page-schema.md`
   frontmatter スキーマ / page type / validation gate / ディレクトリ構成。
3. **個人コンテキスト**: `wiki/reference/personal-context.md`
   6ドメイン / astrology 取り扱い / 横断リンク / 環境メモ。
4. **作業手順 (SOP)**: `wiki/sops/` 配下（ingest / query / explore / lint / compile ほか）。
5. **今の優先順位**: `CLAUDE.md` の Current Focus セクション（動的。週次更新）。

## Hard Rules（絶対遵守・詳細は shared-conventions）

- `explored: true` を AI が設定するのは禁止。常に `false`。
- 空ターゲットの `[[wikilink]]` を残さない（stub を作る）。
- Counter-arguments / Data gaps を省略しない。
- em dash (—) は使わない。

## 共有スキル

両ツール共通の汎用スキルは `_shared-ai/skills/` に集約。
Codex は `~/.codex/skills/shared`（junction 経由）でこの実体を読む。設定は `_shared-ai/SETUP-junction.md` を参照。

## フォルダ優先ルール

MotokiWiki 以外のフォルダ（Nakama, Kosugi 等）が同時に開かれていて、具体的な論文プロジェクトを指定しない曖昧な指示を受けたときは、**MotokiWiki 以外のフォルダにある論文を優先**する。判断がつかなければ確認する。
