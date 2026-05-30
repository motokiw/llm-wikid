---
title: "Motoki 2026: マレーシア銀行株 投資先選定アイデア"
tldr: "Motoki の一行アイデアメモ (2026-05-18)。マレーシアの銀行株のうちどれに投資するかを決めたい、というリサーチの起点。Maybank を含む Bursa Malaysia 主要行の比較が次アクション。"
date_created: 2026-05-18
date_modified: 2026-05-19
type: source
tags: [investment, malaysia, banking]
sources: []
explored: false
confidence: medium
---

# Motoki 2026: マレーシア銀行株 投資先選定アイデア

## ソース情報

- **作者**: Motoki Watabe (自作アイデアメモ)
- **作成日**: 2026-05-18
- **言語**: 日本語
- **元ファイル**: `raw/ideas/2026-5-18.txt`
- **形式**: 1行アイデアノート

外部 URL 無し。Motoki 自身による短い宣言文。

## 原文 (引用)

> マレーシアの銀行株のどれに投資するかを決めたい

## 解釈

エンジェル投資家への転身を進めている Motoki の流れ ([[sustainability-literature-review]] と並行する投資準備) において、マレーシア在住という地の利を活かした「現地市場の理解できる金融セクター」を投資ユニバースに加える意思表明。CLAUDE.md の Investment Watchlist には既に [[maybank]] が含まれているが、本メモは「Maybank 一択ではなく、銀行セクター内のクロス比較で意思決定したい」という拡張を示唆する。

## 候補銘柄 (Bursa Malaysia 主要行)

現時点で wiki 内エンティティが存在するのは [[maybank]] のみ。比較対象として一般に挙げられる以下は未トラック (要 stub 化候補):

- **Public Bank Berhad (PBBANK)**: マレーシア大手、リテール強い、保守的経営
- **CIMB Group (CIMB)**: ASEAN 広域展開
- **RHB Bank (RHBBANK)**: 中堅、企業向け強い
- **Hong Leong Bank (HLBANK)**: ファミリー系コングロマリット傘下
- **AmBank Group (AMBANK)**: 中堅
- **Bank Islam Malaysia (BIMB)**: イスラム金融特化

これらは本 INGEST 段階では stub 化しない (1ソース基準を満たさないため)。将来的に有報 PDF 等が `raw/papers/` に投入された時点で stub → full ページに昇格させる。

## 比較フレームワーク (草案)

[[motoki-2026-sony-nintendo-roe]] で整理した [[dupont-analysis|DuPont 三要素分解]] を銀行業向けに調整して適用する想定:

- [[roe|ROE]] と [[net-profit-margin|純利益率]]: 銀行業特有の NIM (Net Interest Margin), Cost-to-Income Ratio, Loan-to-Deposit Ratio との関係
- [[asset-turnover|総資産回転率]]: 銀行は本質的に低い。代わりに RoA, RWA (Risk-Weighted Assets) ベースで評価
- [[financial-leverage|財務レバレッジ]]: 銀行業は構造的に高い。CET1 / Tier 1 比率 (BNM 規制) で適正水準を判定
- 配当利回り、配当性向 (マレーシア銀行は配当が魅力的なケースが多い)
- イスラム金融セグメント比率 (マレーシア固有要因)

## 次アクション

1. `raw/papers/` に主要銀行の Annual Report PDF を投入 → 銀行業向け DuPont 適用 INGEST
2. BNM (Bank Negara Malaysia) の規制環境概要を [[bnm]] 等の stub で整理
3. マレーシア銀行業の競争構造、シェア推移、ASEAN クロスボーダー展開を比較
4. シャリア準拠の [[islamic-finance]] / [[halal-finance]] スレッドとの接続を検討 ([[cultured-meat-halal-malaysia]] 等の研究軸とのクロスドメイン化候補)

## Concepts & Entities Mentioned

**Entities**: [[maybank]]
**Concepts (既存)**: [[roe]], [[dupont-analysis]], [[net-profit-margin]], [[asset-turnover]], [[financial-leverage]]

## Counter-arguments

- **マレーシア銀行株への投資自体への反論**: マレーシア金融セクターは BNM 規制が厳格で資本効率が低く、ASEAN 域内でも成長率はインドネシア・ベトナムに劣る。リテール投資家が GLC (政府連結) 銘柄に組み込まれるリスク (政府方針による配当・経営判断への介入) が高い。
- **DuPont を銀行に適用することへの限界**: 銀行業の収益構造は金利スプレッド・信用コスト・規制資本の3要素で決まり、製造業向けの DuPont 分解は形式的にしか機能しない。Bank Performance Model (NIM × Asset Yield × Equity Multiplier) や RoRWA (Return on Risk-Weighted Assets) の方が銀行業の本質に即している。
- **「マレーシア在住=情報優位」前提への反論**: ローカル情報優位は個人投資家には限定的。むしろ機関投資家がカバーしていない small-cap や非上場の方が情報優位が立ちやすい (Motoki の angel pipeline と整合)。

## Data gaps

- 候補銀行 (Public Bank, CIMB, RHB, Hong Leong, AmBank, BIMB) いずれも wiki にエンティティページなし
- 各行の直近通期業績、配当履歴、株価パフォーマンス、シェア構成すべて未収集
- BNM 規制環境 ([[bnm]] 未作成) の整理が未着手
- ASEAN 域内クロスボーダー展開 (CIMB ASEAN, Maybank Singapore/Indonesia) の比較未整理
- イスラム金融セグメント (Maybank Islamic, Bank Islam, CIMB Islamic) の収益貢献データ未収集
- マレーシア銀行株の歴史的 ROE 推移、長期株主リターンの統計なし
