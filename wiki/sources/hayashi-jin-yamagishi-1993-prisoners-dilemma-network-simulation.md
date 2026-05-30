---
title: "林・神・山岸 1993: ネットワーク型囚人のジレンマ (戦略のシミュレーション)"
tldr: "2者PDが集団内でネットワーク状に連結された場合、相手指名戦略 (designation strategy) が行動戦略 (behavior strategy) より大きく総得点を左右することをシミュレーションで示した先駆的研究。"
date_created: 2026-05-26
date_modified: 2026-05-26
type: source
tags: [research, prisoners-dilemma, simulation, network, selective-play, japanese]
sources: []
original_url: ""
explored: false
confidence: high
---

## ソース情報

- **著者**: 林直保子・神信人・山岸俊男 (北海道大学)
- **掲載誌**: 社会心理学研究 第8巻第1号, 33-43
- **年**: 1993
- **原著ファイル**: `raw/papers/93sya33.md`

## 主張の核

PD研究と社会的ジレンマ研究の伝統に、「2者間PD関係のネットワーク」という視点を新たに導入したシミュレーション。28名の人工エージェントが各自2種類の戦略 (相手指名戦略 + 行動戦略) を持ち、相互作用する。

**戦略**:
- **指名戦略 (designation strategy, 4種)**: 誰をゲーム相手として選ぶか。
- **行動戦略 (behavior strategy, 7種)**: 選んだ相手に協力 / 非協力どちらを取るか。うち5つは [[tit-for-tat]] 変種。

**結果**:
1. **指名戦略の影響 > 行動戦略の影響** (総得点に与える効果として)。
2. 行動戦略の有効性は、採用された指名戦略に依存する (相互作用効果)。
3. 上記2点はゲームの利得行列の性質にさらに依存。

**意義**: Axelrod (1984) のTFT優位性議論は固定対戦相手を前提としていた。実際の社会では誰と取引するかを選べる。「相手を選ぶ」次元を独立に扱うべきだという主張の実証。

## 既存知見への含意

- [[selective-play-paradigm]] の理論的源流の一つ。 [[hayashi-yamagishi-1998-selective-play]] や [[hayashi-yamagishi-1997-irrational-cooperation-selective-play]] への系譜。
- [[axelrod-1984-evolution-of-cooperation]] のTFT結果を「相手選択」の文脈で再評価。固定相手前提の限界を提示。
- [[motoki-2026-axelrod-ai-pd-tournament-research-idea]] の LLM トーナメントを設計する際、固定相手版だけでなく相手選択を許す版もテストする意義の理論的根拠。
- Press-Dyson 2012 の zero-determinant 戦略議論とは焦点が異なる (本論文はトポロジー、Press-Dysonは利得操作)。

## 関連する既存ページ

- [[hayashi-yamagishi-1998-selective-play]] - 同じ著者陣の発展研究
- [[hayashi-yamagishi-1997-irrational-cooperation-selective-play]]
- [[terai-yamagishi-watabe-2003-generalized-tft-second-order]] - n人ジレンマでの応報戦略 (本Vault同一バッチ)
- [[axelrod-1984-evolution-of-cooperation]]
- [[prisoners-dilemma]], [[tit-for-tat]], [[selective-play-paradigm]]
- [[hayashi-nahoko]], [[jin-nobuhito]], [[yamagishi-toshio]]

## Counter-arguments

- シミュレーションのパラメータ (集団サイズ28、戦略の数) は恣意的。スケール感度の検討が限定的。
- 指名戦略 4種・行動戦略 7種の組み合わせ (28通り) は探索的だが網羅的ではない。Axelrod 競技会のような第三者投稿型シミュレーションではない。
- 人工エージェント間相互作用は人間の社会的認知 (例: 評判形成、感情) を捨象している。

## Data gaps

- 利得行列パラメータごとの結果の詳細表はOCR上で完全には読みきれず。
- 学習・適応プロセス (戦略変更ルール) が含まれているかは本文からは限定的にしか確認できず。固定戦略のラウンドロビン的設定の可能性が高い。
- 後続のセレクティブプレイ実験 (実被験者) との具体的予測整合は本論文では未提示。
