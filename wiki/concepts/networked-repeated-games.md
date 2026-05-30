---
title: "Networked Repeated Games (NRG)"
tldr: "グラフ上のプレイヤーが隣接プレイヤーとペアワイズに反復ゲームをプレイする設定。多人数の社会的ジレンマを扱う標準的枠組み。Cheng & Li 2024 は ZD 戦略をネットワーク化し、fictitious opponent player という概念で各プレイヤーを単純化解析できる手法を提示した。"
date_created: 2026-05-28
date_modified: 2026-05-28
type: concept
tags: [game-theory, evolutionary-game, complex-networks]
sources: ["[[cheng-li-2024-zd-networked-repeated-games]]"]
explored: false
confidence: low
---

# Networked Repeated Games (NRG)

**グラフ上のプレイヤーが、グラフ構造で定義された隣接プレイヤーと、ペアワイズに反復ゲームをプレイする** 設定。多人数 (N 人) の社会的ジレンマを扱う標準的フレームワーク。

## モデルの基本

- プレイヤー集合 V を頂点とするグラフ G = (V, E)
- エッジ E で結ばれた隣接ペア間で反復ゲーム (典型は反復囚人のジレンマ) を実行
- 各プレイヤーの利得は、すべての隣接相手とのゲームの累積
- グラフ構造 (regular network, scale-free, small-world など) によって協力の進化パターンが変わる

## 既存研究の系譜

- **Nowak & May 1992 *Nature*** (Spatial games): 格子上の IPD で協力進化を観察
- **Szabo & Toke 1998** (Evolutionary PD on lattice): 進化動学の系統的研究
- **Santos & Pacheco 2005 *PRL***: scale-free network での協力進化
- **Cheng & Li 2024**: ZD 戦略を NRG に持ち込む新枠組み

## Cheng & Li 2024 の貢献

[[cheng-li-2024-zd-networked-repeated-games]] は **fictitious opponent player** の概念を提示:

- 各プレイヤー i は、自分の周囲にいる隣接プレイヤー全員を「1人の仮想敵」に縮約して扱う
- これにより、N 人 NRG が各プレイヤーから見れば 1 対 1 + 仮想敵の問題に簡略化される
- [[semi-tensor-product|STP]] 代数を使って、各プレイヤーが自分の ZD 戦略を設計できる
- 同時に、frontier strategies の数を減らすモデル簡約技術を提示

## [[social-dilemma|社会的ジレンマ]] との接続

NRG は N 人公共財ゲーム、ostracism、評判システムなど、N 人協力進化の標準的舞台。**Motoki の研究テーマ** (cultured meat × halal regulation、社会的ジレンマ、Sikh Langar) は本質的に N 人問題なので、NRG 枠組みの援用は将来の研究設計で有用。

## 関連ページ

- [[cheng-li-2024-zd-networked-repeated-games]] (本 Wiki への入口)
- [[zero-determinant-strategy]] (NRG への ZD 拡張の対象)
- [[iterated-prisoners-dilemma]] (NRG の基本要素)
- [[n-person-prisoners-dilemma]] (NRG の標準的応用)
- [[social-dilemma]] (NRG の理論的文脈)
- [[semi-tensor-product]] (Cheng-Li 2024 の解析道具)
- [[profile-evolutionary-equation]] (PEE)

## Data gaps

- Nowak & May 1992 *Nature* (spatial games の原典) を本 Wiki に未収録。
- Santos & Pacheco 2005 *PRL* (scale-free network での協力進化) 未収録。
- NRG の主要結果 (どのグラフ構造で協力が進化しやすいか) のサーベイは本 Wiki に未整理。
- LLM トーナメント ([[motoki-2026-axelrod-ai-pd-tournament-research-idea]]) を NRG 上で実行する設計は未着手。
- Sikh Langar の N 人協力問題を NRG として定式化できるかは未検証 ([[motoki-2026-sikh-papers-index]] と接続予想)。
