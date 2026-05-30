# Shared AI Conventions (tool-agnostic)

> このファイルは **Claude Code と Codex の両方が読む共通ヘッダー**です。ツールに依存しない「書き方・横断ルール・進め方」だけを置きます。
> MotokiWiki 固有のページ構造（frontmatter / page type / ディレクトリ）は `MotokiWiki/wiki/reference/page-schema.md` を参照。
> このファイルが置き場所の正本（single source of truth）。CLAUDE.md / AGENTS.md からはここを指すだけにし、同じ規約を二重に書かないこと。

## 1. Writing style (文体)

- **em dash (—) は使わない**。通常のハイフン (-) か読点で代用する。これは絶対ルール。
- 箇条書きは過剰にしない。説明・レポートは原則として散文（paragraph）で書く。
- 強調 (bold) の乱用を避ける。
- 日本語ソースは日本語、英語ソースは英語で本文を書く（ページ本文は source の native language）。
- ユーザーへの応答は、ユーザーが使った言語に合わせる。

## 2. Naming (命名)

- ファイル名は **kebab-case の英語**。日本語由来トピックはローマ字転写する（例: `shichu-suimei.md`、`四柱推命.md` ではない）。
- バイリンガル概念は相互リンクする（例: `[[roe]]` と `[[jiko-shihon-rieki-ritsu]]` を双方向に張る）。

## 3. Wikilinks (リンク)

- Wikilink は **ファイル名のみ**で書く（Obsidian の shortest-path 設定で解決）。
- 空ターゲットの `[[wikilink]]` を残さない。リンク先が無ければ **stub ページを作る**。
- Wikilink は「そのページが言及・引用しているもの」を指す。トピック分類は tag で行う（[[page-schema]] の Tag Policy 参照）。

## 4. Bias hygiene (バイアス対策)

- 知識ページでは **Counter-arguments / Data gaps セクションを省略しない**。
- 矛盾するソースがある場合は `[!contradiction]` callout で明示する。
- 確信度は誇張しない。`confidence` frontmatter に正直に反映する。

## 5. Source of truth (二重管理の禁止)

- **同じ事実を 2 箇所に書かない**。フロー情報は `raw/`、ストック情報は `wiki/`。
- この conventions と各ツールの司令塔ファイル（CLAUDE.md / AGENTS.md）で規約が重複したら、**正本はこのファイル**。司令塔側は要点の再掲とポインタに留める。

## 6. Process (進め方)

- 複数ファイルを編集する作業、または index 再生成を伴う作業は **計画を先に提示してから**着手する。
- 指示が曖昧なときは、勝手に進めず **先に確認する**（特に「どのプロジェクト/ドメイン優先か」「explored を上書きしてよいか」）。
- 3 ステップ以上の作業は進行を可視化し、最後に **検証ステップ**（wikilink 解決確認 / frontmatter 検証 / Counter-arguments と Data gaps の有無）を入れる。

## 7. Hard rules (絶対遵守・再掲)

1. `explored: true` を AI が設定することは禁止。常に `false`（人間だけが true にできる）。
2. 空ターゲットの `[[wikilink]]` を残さない（stub を作る）。
3. Counter-arguments / Data gaps を省略しない。
4. em dash (—) は使わない。

---

_運用ルール（棚卸し頻度・新規スキルの置き場所判断など）は `_shared-ai/README.md` を参照。_
