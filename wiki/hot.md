---
title: "Hot Cache"
tldr: "Rolling summary of recent Claude sessions. Read at SessionStart, rewritten at Stop. Not a replacement for log.md - this is short-term memory."
date_created: 2026-04-21
date_modified: 2026-05-17
type: meta
tags: [meta, session-memory]
explored: false
confidence: medium
---

# Hot Cache

## Last session (2026-05-17): 大規模 INGEST 完遂

**目的**: `raw/` 配下 (3 ideas + 74 papers) の一括 INGEST。

**最終状態**:
- **Sources**: 81 (+ 1 meta tracking) = 既存 8 + 今回新規 73
- **Concepts**: 102 = 既存 33 + 今回新規 69
- **Entities**: 76 = 既存 23 + 今回新規 53
- **Projects**: 1 (new) = [[sustainability-literature-review]]

**Phase 別実績**:
1. **Phase 1 (ideas)**: 2026-5-17.txt → project ページ化、その他 2件 NOOP (空/既存重複)
2. **Phase 2-3 (papers, text-extractable)**: Batches D/E/F で 47 sources (Batch D 14 + Batch E 20 + Batch F 12 + 既存重複1)
3. **Phase 5 (OCR)**: EasyOCR (Pure-Python, PyTorch, CPU) で 35 画像 PDF を 90 分で 0 fail OCR 化。Tesseract は admin 不要のため EasyOCR を採用。
4. **Phase 6 (OCR後 INGEST + 検証)**: Batches G/H で 26 新規 sources、Batch I で Batch D 再構成 9 件を OCR と照合 → **全件 MATCH** → confidence: medium → high にアップグレード。
5. **Phase 4 (統合)**: stub 大量生成 (120件 + 1) 経由で broken wikilink 解消、index.md 再生成、log/hot 更新。

## Recent decisions

- **OCR 戦略**: Tesseract が Windows admin 必要だったため EasyOCR (PyTorch 系) を採用。CPU 動作、Japanese 対応、180 DPI / 4 pages/PDF で ~150s/件。品質はジャーナルタイトル・abstract・本文ともに高品質。
- **再構成の妥当性**: 著名 Yamagishi 論文では LLM 訓練データ知識 (Batch D の 9 件) が OCR と完全一致。journal/issue/page/著者/サンプルサイズ/key statistics いずれも誤りなし。この知見は今後の image-only PDF 処理の confidence 設計に影響。
- **stub 大量生成方針**: schema の `[[wikilink]] を broken にしない` 要求を満たすため `scripts/create-missing-stubs.py` で 120 stub を一括生成。stub には `tags: [research, stub]` + `confidence: low` で明示マーク、後続 EXPLORE での昇格を予定。
- **Index 自動再生成**: 全 page frontmatter から `scripts/regen-index.py` で機械生成に切替。手編集は frontmatter 側のみ → スクリプト実行で同期。

## Open threads

- **broken wikilink 5件**: YAML フィールド (`source_file: [[ryu-2026-05-XX]]` 3件) と obsidian.md の illustrative `[[wikilink]]` 例示 2件。実用上問題なし。
- **[[image-only-papers-pending-ocr]] meta ページの整理**: OCR 完了したので "pending" 状態でなくなった。次セッションで OCR 完遂を反映するか、ページ自体を archived 化するか検討。
- **[[sustainability-literature-review]] Phase A 着手**: Motoki が "UserAskQuestion で進めて" と指示済。サステナビリティ定義論文の本格 survey は次セッション以降。Yamagishi 系 [[social-dilemma]] 文献 (大量蓄積済み) との接続が貢献軸。
- **EXPLORE 候補**: 新規 concept stub 69件のうち、3+ sources で言及されている重要度高い概念から full ページに昇格させる作業。特に [[indirect-reciprocity]], [[strong-reciprocity]], [[social-value-orientation]], [[dual-process-model]] は既に full だがソース引用は要追加。
- **Tag 二次分類**: 大量 stub の `tags: [research, stub]` を研究領域 (cooperation / trust / neuroscience / cross-cultural / etc.) で二次分類すると Bases dashboard の絞り込みが効く。

## Reusable scripts (`scripts/`)

- `ocr-image-pdfs.py` - EasyOCR で `raw/papers/*.pdf` (image-only) を `.ocr.txt` 化
- `create-missing-stubs.py` - 全 wiki から broken wikilink を検出して stub 一括生成
- `regen-index.py` - 全 page frontmatter から `wiki/index.md` を再生成
