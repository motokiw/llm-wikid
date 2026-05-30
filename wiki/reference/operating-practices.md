---
title: "Reference: Agent Operating Practices"
tldr: "How the agent should work in this vault: plan-first before multi-page edits, subagents for cross-domain research, phase gates, context hygiene, commit cadence, and the rule for editing CLAUDE.md itself. Split out of CLAUDE.md."
date_created: 2026-05-30
date_modified: 2026-05-30
type: meta
tags: [reference, schema]
explored: false
confidence: high
---

# Reference: Agent Operating Practices

> Source: [shanraisshan/claude-code-best-practice](https://github.com/shanraisshan/claude-code-best-practice).
> このVault特有のスキーマ運用に効く部分だけを抽出。CLAUDE.md からの分離ファイル。

## Before Acting

<important if="INGEST / QUERY / EXPLORE / LINT / COMPILE のいずれかを実行するとき">

- **Plan Mode で開始**。複数ページ更新や `wiki/index.md` の再生成が伴う作業は、必ず計画を先に提示してから着手する。
- 指示が曖昧なときは **AskUserQuestion** で先に確認する（特に「どのドメイン優先か」「explored を上書きしてよいか」など意思決定を要する論点）。
- 3 ステップ以上ある作業は TaskList で進行を可視化し、最後に **検証ステップ**（[[wikilinks]] の解決確認 / frontmatter 検証 / Counter-arguments と Data gaps の有無）を含める。

</important>

## Working Style

- **Subagents で文脈を分離**: ドメインをまたぐリサーチ（例: investment × research × astrology の横断 synthesis）は別エージェントに切る。メイン会話を汚さない。
- **Phase gates**: 大規模な INGEST / COMPILE はフェーズに分け、各フェーズ末に「変更件数 / 影響ファイル一覧 / 想定リスク」を一言報告してから次へ進む。
- **Context hygiene**: `/compact` は 50% 到達前に手動で実行。タスク切替時は `/clear`。脱線したら `Esc Esc` / `/rewind` で巻き戻す。
- **Commit cadence**: 1 セッションで複数ページを編集する場合、論理的なまとまりごとにコミットを切る（最低 1 時間に 1 回が目安）。

## Source of Truth

- このスキーマ自体が SSoT。**同じ事実を 2 箇所に書かない**（フロー = `raw/`、ストック = `wiki/`）。
- ユーザー指摘や繰り返しミスは、その作業に該当する `wiki/sops/` のページ末尾に「Gotchas」セクションを設けて 1 行追記する（過去にハマったケースの蓄積）。

## About CLAUDE.md (司令塔ファイルの編集ルール)

<important if="CLAUDE.md を編集するとき">

- CLAUDE.md は **司令塔（command center）**。薄く保つ。新規の詳細は **既存セクションへの追記** か、`wiki/reference/` 配下の reference ファイル、または `wiki/sops/` の SOP ページに切り出す。安易に CLAUDE.md へ新セクションを足さない。
- 絶対遵守ルールは `<important if="...">` で囲み、長文中での埋もれを防ぐ。
- 細則は `wiki/sops/` や `wiki/reference/` に置き、CLAUDE.md からは「どのファイルを参照すべきか」のポインタだけ残す。
- ツール非依存の文体・横断ルール（em dash 禁止など）は [[shared-conventions]] に集約し、Claude と Codex の両方から参照する。CLAUDE.md にはその要点だけを再掲する。

</important>
