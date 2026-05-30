---
title: "寺井・山岸・渡部 2003: 2次的ジレンマ問題に対する集団応報戦略の効果 (シミュレーション研究)"
tldr: "n人囚人のジレンマ上で「集団応報戦略 (Generalized TFT)」が2次的社会的ジレンマ (制裁制度の維持コストをだれが負担するか) を解決しうるかをコンピュータシミュレーションで検証。確率的行動者の集団でも侵入・拡散可能と結論。"
date_created: 2026-05-26
date_modified: 2026-05-26
type: source
tags: [research, social-dilemma, simulation, second-order-dilemma, tit-for-tat, japanese]
sources: []
original_url: ""
explored: false
confidence: high
---

## ソース情報

- **著者**: 寺井滋・山岸俊男 (北海道大学), 渡部幹 (京都大学人間・環境学研究科)
- **掲載誌**: 社会心理学研究 第19巻第2号, 94-103
- **年**: 2003
- **原著ファイル**: `raw/papers/03syasin94.md`

## 主張の核

[[second-order-public-good]] (2次的社会的ジレンマ; Yamagishi 1986a, 1986b; Heckathorn 1989; Oliver 1980) への解決策として、Axelrod (1984) の応報戦略 ([[tit-for-tat]]) を n 人ゲームへ拡張した「集団応報戦略 (Generalized TFT)」が原理的に成立可能かをコンピュータシミュレーションで検討。

**集団応報戦略の定義**: 「前回の社会的ジレンマで自分以外の k 人以上が協力していたら今回協力、未満なら非協力」という決定規則。

**問題設定**: 中央権力なしに[[selective-incentives]]で社会的ジレンマを解決しようとすると、制裁制度の維持コストを誰が負担するか = 2次的ジレンマが発生する。これを応報戦略の集団版でクリアできるか?

**シミュレーション結果**:
1. 全員が同じ閾値 k を共有すれば、初期協力者数が k 以上なら全員協力収束、未満なら全員非協力収束 (自明)。
2. 閾値 k_i が異なる場合でも、Generalized TFT 戦略を持つエージェントが「確率的行動者」(各時点で確率 p で協力) 集団に侵入・拡散可能。
3. Generalized TFT は2次的ジレンマを暗黙裡に解決する (協力者を見て協力するという行動自体が制裁機能を持つ)。

**理論的位置付け**: Pruitt & Kimmel (1977) の目標/期待理論と整合。「他者が協力するなら自分も協力する」の合理的拡張。

## 既存知見への含意

- [[axelrod-1984-evolution-of-cooperation]] の2者→n者拡張として、 [[group-heuristic]] (神-山岸 1997) の理論的基盤の一部を成す。
- [[peer-punishment]] の必要性論 (Fehr & Gachter 2000s) と対立する仮説: 明示的制裁なしでも、Generalized TFT の閾値ベース行動だけで2次的ジレンマは解消可能。
- 後続の [[shinada-yamagishi-2007-punishment-cooperation]] や [[hatano-horita-yamagishi-2013-consensus-punishment]] は明示的制裁を扱うので、本論文は「制裁不要派」の理論的基盤として位置付けられる。
- [[axelrod-1984-evolution-of-cooperation]] と [[motoki-2026-axelrod-ai-pd-tournament-research-idea]] の n 人拡張ベースラインとして直接的に意味を持つ。

## 関連する既存ページ

- [[hayashi-jin-yamagishi-1993-prisoners-dilemma-network-simulation]] - PDネットワーク版シミュレーション (本Vault同一バッチ)
- [[axelrod-1984-evolution-of-cooperation]] - TFTの原典
- [[social-dilemma]], [[second-order-public-good]], [[tit-for-tat]], [[selective-incentives]]
- [[yamagishi-toshio]], [[motoki-watabe]]

## Counter-arguments

- シミュレーションは初期条件 (協力者比率、k 分布、ノイズ) に強く依存する。実社会で観察される協力率がこのモデルで説明できるかは不明。
- 「閾値が個人ごとに異なる」設定は経験的データではなく仮定。閾値の分布形状や時間変化を考慮していない。
- Generalized TFT は実験室で観察された協力戦略 (渡部 1992) と整合的だが、実フィールドでの戦略採用率データは欠落。
- LLM tournament ([[motoki-2026-axelrod-ai-pd-tournament-research-idea]]) で再現するなら、Generalized TFT を ABM の比較ベンチマークとして使う意義あり。

## Data gaps

- パラメータスイープの詳細 (k_i 分布の形状ごとの結果、ノイズ感度) はOCR上完全には再構成できず。
- 確率的行動者の協力確率 p の値ごとの結果テーブルは本文サマリーレベル。
- 実証データとの照合 (実社会の制裁制度がGeneralized TFTで説明できる事例) は欠落。
