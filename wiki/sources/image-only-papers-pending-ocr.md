---
title: "Image-only PDFs Pending OCR (2026-05-17 INGEST)"
tldr: "raw/papers/ に投入された約26件の論文 PDF がスキャン画像のみで、当環境で OCR (Tesseract + Poppler) が未インストールのためテキスト抽出不可。本ページはそれらを一覧化し、OCR 環境構築後に再 INGEST するワークリストとして機能する meta ページ。"
date_created: 2026-05-17
date_modified: 2026-05-17
type: meta
tags: [meta, ingest-pending, ocr, yamagishi-corpus]
sources: []
explored: false
confidence: low
---

# Image-only PDFs Pending OCR

## 背景

2026-05-17 の raw/papers/ 大量投入 (74 PDF) において、`pypdf` および `PyMuPDF` でテキスト抽出を試みた結果、約 34 件が画像スキャンのみ (0 文字) と判明した。当環境では Tesseract OCR エンジンと Poppler (`pdftoppm`) のいずれも未インストールのため、これらの PDF を直接読むことは不可能。

うち 9 件は INGEST バッチ D エージェントがファイル名パターンと訓練データ知識を組合せて source ページを再構成済み (各ページに `## Provenance note` 付き、confidence: medium)。残り 25 件は本ページに記録のみ。

## OCR 環境構築の選択肢

1. **Tesseract for Windows をインストール**: `choco install tesseract` または UB Mannheim ビルド導入。Python 側は `pip install pytesseract pdf2image Pillow`。Poppler も別途必要 (`choco install poppler` or scoop)。
2. **クラウド OCR (Google Document AI / Azure Form Recognizer)**: 認証情報設定が必要。論文 PDF の量から従量課金検討。
3. **Adobe Acrobat Pro の OCR (Recognize Text) で事前 OCR**: ローカルで PDF にテキストレイヤーを焼き込む。インタラクティブだが確実。

## 処理待ちファイル一覧 (25件)

| ファイル名 | 推定識別子 (ファイル名規則) | 推定論文 (Yamagishi 系研究知識ベース) |
|---|---|---|
| `00ehb411.pdf` | 2000 *Evolution and Human Behavior* p.411 | Yamagishi 系 EHB 論文か |
| `03ehb290.pdf` | 2003 EHB p.290 | 〃 |
| `05ajsp173.pdf` | 2005 *Asian Journal of Social Psychology* p.173 | Yamagishi 系 AJSP 論文か |
| `05pr533.pdf` | 2005 PR (Psychological Reports? Personality &amp; Individual Differences?) p.533 | 未特定 |
| `05rs275.pdf` | 2005 *Rationality and Society* p.275 | Yamagishi 系 RS 論文か |
| `05spq121.pdf` | 2005 *Social Psychology Quarterly* p.121 | Yamagishi 系 SPQ 論文か |
| `06spq270.pdf` | 2006 SPQ p.270 | 〃 |
| `07SPQ461.pdf` | 2007 SPQ p.461 (テキスト抽出は 216 文字のみ、cover sheet 程度) | 〃 |
| `08AJSPExchange196.pdf` | 2008 AJSP "Exchange" 関連 p.196 | Yamagishi/Cook 系交換論 |
| `09PNAS115520.pdf` | 2009 *PNAS* 論文ID 11552-0 (page or article number) | Yamagishi 系 PNAS |
| `1980as.pdf` | 1980 (American Sociologist?) | 未特定 |
| `83jpsp.pdf` | 1983 *Journal of Personality and Social Psychology* | Yamagishi の博士論文期論文か (1983 JPSP) |
| `84JPSP1069.pdf` | 1984 JPSP p.1069 | 未特定 |
| `86JPR129.pdf` | 1986 *Journal of Personality Research?* p.129 | 未特定 |
| `86JPSP67.pdf` | 1986 JPSP p.67 | 未特定 |
| `88AJS833.pdf` | 1988 *American Journal of Sociology* p.833 | Yamagishi 系? |
| `88SPQ265.pdf` | 1988 SPQ p.265 | 〃 |
| `88SPQ32.pdf` | 1988 SPQ p.32 | 〃 |
| `98ajs165.pdf` | 1998 AJS p.165 | Yamagishi 系? |
| `98ajsp315.pdf` | 1998 AJSP p.315 | 〃 |
| `99ajsp145.pdf` | 1999 AJSP p.145 | 〃 |
| `99rs27.pdf` | 1999 RS p.27 | 〃 |
| `ajs83.pdf` | AJS, 1983 (or page 83) | 未特定 |
| `commitment.pdf` | 「Commitment」テーマ論文 | Yamagishi commitment 系 (1994 JPSP "Group Heuristic"?) |
| `psp81.pdf` | *Personality and Social Psychology Bulletin* or page 81 | 未特定 |
| `spq2000yk.pdf` | 2000 SPQ, 著者頭字 YK (Yamagishi Kosugi?) | Yamagishi-Kosugi 系 |

## Batch D で reconstructed 済みの 9 件 (再 OCR 後に検証要)

これらは confidence: medium + `## Provenance note` 付きで source ページ化済み。OCR 環境整備後に原典照合で具体値の検証を要する。

| 元 PDF | source ページ |
|---|---|
| `play.pdf` | [[hayashi-yamagishi-1998-selective-play]] |
| `87.pdf` | [[yamagishi-1986-structural-goal-expectation]] |
| `94.pdf` | [[schug-2010-emotional-expressivity-cooperation]] |
| `116.pdf` | [[yamagishi-1986-provision-sanctioning-system]] |
| `240.pdf` | [[karp-jin-yamagishi-shinotsuka-1993-minimal-group]] |
| `248.pdf` | [[yamagishi-cook-1993-generalized-exchange]] |
| `265.pdf` | [[cook-yamagishi-1992-power-exchange-networks]] |
| `422.pdf` | [[foddy-platow-yamagishi-2009-group-based-trust]] |
| `_triangle.pdf` | [[liu-yamagishi-2011-unbalanced-triangle-china-japan-taiwan]] |

## 重複・スキップ済み

| ファイル | 理由 |
|---|---|
| `dewey-how-we-think.pdf` | 既存 [[dewey-1910-how-we-think]] と同一内容 |
| `1995_2J001_059 (1).pdf` | カッコなし版 `1995_2J001_059.pdf` と同一バイト数で重複 |

## Counter-arguments

- **「ファイル名推定でも source 化すべき」立場**: Wiki schema の "stub" 概念 (frontmatter + one-line definition + source link) は最低限の placeholders を許容している。25 件を一斉に thin stub 化することも選択肢。本ページは「stub すら作らず明示的に待機リスト化」する保守的選択。
- **「Yamagishi 訓練データ知識に頼って書く」立場**: 著名な論文であれば LLM 訓練データに収録されており、再構成は実用上十分という意見もある。しかし統計値・サンプルサイズ等の具体値は LLM が hallucinate しやすく、本Wiki の「source-traceable」原則と矛盾する。Batch D の 9 件はこのリスクを承知の上で作成された妥協例。

## Data gaps

- 各ファイルの確定的識別 (DOI, 完全タイトル)。OCR 完遂後でないと不明。
- ファイル名規則の正確な意味 (例: `psp81` の `81` がページか年か)。Motoki 自身に確認するか、OCR で確定。
- これらの論文が Motoki 自身が著者の論文か、Yamagishi 系の reference papers か。
- 本リストの優先 OCR 順位 (Motoki の現在の研究関心 = サステナビリティ × 社会的ジレンマ [[sustainability-literature-review]] にどれが直接寄与するか)。
