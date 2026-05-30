---
title: "りゅう (2026-05-15) — Codex × Obsidian は Claude Code × Obsidian を上回るか"
tldr: "[[ryu-obsidian|@obsidianstudio9]] の X 長文ポスト。Claude Code × Obsidian で1年運用してきた著者が、Codex × Obsidian の1ヶ月並走検証を経て「単一AI依存を卒業し用途別道具箱に持ち替える」結論を出した記事。Karpathy の「使うほど賢くなる PKM」フレームを下敷きに、コンテキスト枯渇・5時間制限・Skill 発動不安定など5つのモヤモヤを起点として、Terminal-Bench 2.0 などのベンチマーク数字と棲み分け運用フローを提示。本Wiki と raw/ + wiki/ 構成・Ingest/Compile/Query/Lint 4サイクルを共有する内容のため、Motoki の運用設計に直接接続する。"
date_created: 2026-05-16
date_modified: 2026-05-16
type: source
tags: [engineering, pkm]
source_type: tweet-longform
source_file: "[[ryu-2026-05-15]]"
sources: ["[[motoki-2026-x-urls-w20]]"]
original_url: "https://x.com/obsidianstudio9/status/2054849745248776318"
explored: false
confidence: low
---

# りゅう (2026-05-15) — Codex × Obsidian は Claude Code × Obsidian を上回るか

## Summary

[[ryu-obsidian|@obsidianstudio9 (りゅう@Obsidianガチ勢)]] が2026-05-15に投稿した X 長文ポスト (推定6,000字超)。著者は「Claude Code × Obsidian で第2の脳を構築する」というテーマで1年間アカウントを運営してきた立場から、ここ2ヶ月で蓄積した運用上の不満を5項目挙げ、Codex × Obsidian への並走移行を1ヶ月試した結果を比較記事として整理している。

中核主張は **「単一AI依存を卒業して用途別道具箱に持ち替える時代」** であり、Claude Code を捨てるべきとは主張していない。むしろ「品質クリティカルなクエリは Claude Code、軽量・自律実行系は Codex」という棲み分けを推奨する。

[[andrej-karpathy]] の「LLMコンパイラ兼司書」フレーム (本Wikiの基盤と同一) を下敷きに、Karpathy 自身の2026-04-03 ツイート "going less into manipulating code, and more into manipulating markdown" を引用して「LLM 用途のマークダウンシフト」を強調。

Codex 側の優位を裏付ける数字として、Terminal-Bench 2.0 (Codex 82.7% vs Claude Opus 4.7 69.4%)、npm DL 177倍増、トークン効率 72%優位を提示。Claude Code 優位は SWE-Bench (Claude 80.8% vs Codex Pro 56.8%)、日本語品質。

[[kepano]] (Obsidian CEO) の `obsidian-skills` リポジトリ (GitHub 12,900スター超) を「公式統合フェーズ」の象徴として位置づける。

## Key Takeaways

- **「コンパイラ兼司書」分業**: コンパイラ役 (raw/ → wiki/ への構造化) は Codex の自動化に寄せ、司書役 (横断クエリ・引用回答) は Claude Code に残す
- **`_shared-ai/skills/` パターン**: 共通スキルを1箇所に集約し、Codex `~/.codex/skills/shared/` に junction 接続。両ツールから同じスキルを呼ぶ
- **1日4フェーズ運用**: 朝 Codex `/update` → 昼 Claude Code クエリ → 夕方 Codex 並列リサーチ → 夜 Claude Code 記事化
- **5時間制限への対処**: Codex は ChatGPT Plus 内で実質追加課金なし、マルチデイ自動化可能
- **「密閉型ナレッジ工房」 (著者造語)**: 重い建築物として Vault を維持する発想を捨て、AI と人間が並走しながら作り直し続ける工房型に再定義

## Concepts & Entities Mentioned

- [[ryu-obsidian]] - 著者本人
- [[andrej-karpathy]] - "manipulating markdown" 引用、「使うほど賢くなる PKM」フレームの提唱者
- [[kepano]] - Obsidian CEO、`obsidian-skills` リポジトリ
- [[obsidian]] - ベースツール
- [[claude-code]] - 比較対象A
- [[codex]] - 比較対象B、本記事の推奨
- [[karpathy-knowledge-base]] - 中核フレーム

外部人物 (本Wikiでは未エンティティ化):
- Robert Cincotta (4,663ファイル/16GB Vault 検証者)
- sutero, 山岡敏夫, FastDoctor, wakachikooo, tenkei (Note/Zenn 記事著者として引用)

## 本Wikiでの示唆

本Wiki は CLAUDE.md 内で `raw/` + `wiki/` 2フォルダ構造、Ingest/Compile/Query/Lint 4サイクル、Karpathy フレームを基盤に運用されている。**本記事が論じる「Before の Vault」は本Wiki と構造的に同型**。記事の5つのモヤモヤ (コンテキスト枯渇、5時間制限、Opus 4.7 のツール呼び出し減、Skill 発動不安定、コード生成思想とのズレ) はすべて本Wikiでも将来発生しうる課題として記録に値する。

## Counter-arguments

> [!warning] 販促色が強い文書
> 末尾の「フォロー推奨👆」「中の人はコンテキスト総量100億字規模」「有益だと思います！」など CTA セクションが大きく、ベンチマーク数字とアフィリエイト的誘導が混在する。数字の出典確認は必須。

- **Terminal-Bench 2.0 / SWE-Bench Pro の比較は条件統制が不明**: Codex GPT-5.5 と Claude Opus 4.7 を「同等タスクで 72% トークン効率優位」と書くが、トークン定義 (入力/出力区別)、温度設定、リトライ条件は記事に明示されない。
- **「54〜70,000倍改善」(Robert Cincotta) は4桁の幅**: 「Obsidian CLI + Claude Code」で大規模ファイル扱いが改善という主張だが、最小値 54倍と最大値 70,000倍は意味のレンジが違いすぎる。元検証の対象指標を確認しないと引用不可。
- **「3.2-4.2倍のトークン消費」(DataCamp / MorphLLM)**: Claude Code 不利のベースライン主張だが、両ベンダーが独立した第三者検証かは未確認。
- **「Opus 4.7 でツール呼び出しが減った」は著者主観**: 本Wiki視点では「Opus 4.7 1M context」「fast モードでも Opus 維持」がむしろ強化として明文化されており、観測条件が違う可能性。
- **「Codex は ChatGPT Plus サブスク内で実質無料」は契約条件次第**: 推論レート制限・利用量上限の記載なし。

## Data gaps

- npm DL 177倍増、12,900スター、$120 月額などの数値の **一次ソース URL** は記事内に提示されていない (リンクは2件のみ: OpenAI 公式ブログ)
- Robert Cincotta の検証ノートの所在 (GitHub repo, Substack post?)
- 著者の「1ヶ月の Codex 並走検証」の具体的な Vault サイズ、操作ログ、コスト集計
- 引用された他者 (sutero / 山岡敏夫 / FastDoctor 等) の Note/Zenn 記事 URL
- `obsidian-mcp-tools` の actual install/auth フロー (記事内では1行のコマンド例のみ)
- Codex CLI 側で `obsidian-skills` を junction 接続する具体的な OS別手順 (Windows での `mklink /J` 動作確認は本Wiki保守者にとって不可欠)
