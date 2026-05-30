---
title: "Graser, Fujiwara-Greve, García, van Veelen: Repeated games with partner choice"
tldr: "繰り返し囚人のジレンマに「partner choice (相手を選んで離脱できるオプション)」を加えると、協力率が標準モデル (固定マッチング) より substantially 高くなることをシミュレーションで実証。離脱は内部規律 (punishment by defection) を弱める一方で endogenous phenotypic assortment を生み、ネットでは協力進化を促進する。山岸-林の selective play 系列と独立に同結論に到達。"
date_created: 2026-05-26
date_modified: 2026-05-26
type: source
tags: [game-theory, evolutionary-game, prisoners-dilemma, ipd, selective-play, partner-choice, research]
sources: []
original_url: ""
explored: false
confidence: high
---

# Graser et al.: Repeated Games with Partner Choice

## ソース情報

- **著者**: Christopher Graser (Dana-Farber Cancer Institute, Harvard), **Takako Fujiwara-Greve** (慶應義塾大学経済学部), Julián García (Monash University, Data Science and AI), **Matthijs van Veelen** (University of Amsterdam, Economics and Business)
- **掲載**: 査読論文 (PLoS ONE 系の open-access publication と推定; 元ファイル名から)
- **発行**: 詳細未確認 (PDF 内に明示なし)
- **元ファイル**: `raw/papers/661289993-oa.pdf` (19ページ)
- **言語**: 英語
- **形式**: Research article (analytical + simulation)

## 主張の核

繰り返し囚人のジレンマ ([[iterated-prisoners-dilemma|IPD]]) の標準モデルは「同一の相手と外生的確率で反復」を仮定する。本論文は「**プレイヤーが任意のラウンド後にパートナーを離脱でき、新しい相手を探せる**」というオプション (partner choice) を加えると、進化動学にどんな変化が起きるかを系統的に解析する。

### 主要結果

1. **協力率の上昇**: シミュレーションで partner choice を加えた集団の平均協力率は、固定マッチングの標準モデルより substantially 高い。
2. **離脱の二面性**:
   - **下向き**: 内部規律 (defection による罰) が弱まる。離脱で罰を逃れる「defect-and-run mutant」が現れうる。
   - **上向き**: 非協力的な相手から離脱できるので、「相手を選ぶ罰 (punishment by leaving)」が機能する。
3. **Endogenous phenotypic assortment**: Partner choice は集団内に **自発的な同類マッチング** を生み出す。協力者は協力者と、defector は defector と長く残る傾向。これが kin selection や population structure に依存しない新しい assortment メカニズム。
4. **Trust-building phase**: 新しいパートナーシップ初期に **複数ラウンドの mutual defection** を経由する「信頼構築期」が、defect-and-run mutant の侵入を防ぐ進化的に安定な平衡を支える。本論文の Theorem 4 でこの最小期間が特定される。

### 数学的設計

- 利得構造: Equal gains from switching を仮定 (cooperating の cost c が相手の選択に依存しない簡略化)。
- 戦略空間: Memory-finite で leave/stay decision を含む拡張戦略空間。
- 進化動学: Replicator-mutator dynamics と Monte Carlo simulation の両用。

## 既存知見への含意

### 山岸-林系列との独立収束

[[hayashi-yamagishi-1998-selective-play|Hayashi & Yamagishi 1998]] の **selective play paradigm** は、まさに「PD 相手を選べる/離脱できる」状況下での戦略進化を 1990 年代から探求してきた。Yamagishi 派は OFT (Out-for-Tat: 一度裏切られたら別の相手) や DOG (general trust を持つ戦略) が selective play で優位と示していた。本論文は **進化経済学・ゲーム理論側からの独立収束** であり、両者は cross-pollinate される可能性が高い。

特に Graser et al. の「punishment by leaving」概念は [[selective-play-paradigm|selective play]] の **OFT** と本質的に同じ戦略を、別のフォーマリズムで再記述している。山岸らの行動実験と Graser らの進化モデルを統合すれば、selective play の **実証 + 進化動学** の完備なライン が成立する。

### Press-Dyson 系列との対比

[[press-dyson-2012-zd-strategies|Press-Dyson 2012]] と [[stewart-plotkin-2013-extortion-to-generosity|Stewart-Plotkin 2013]] は **固定マッチング** での IPD 進化を扱う。Graser et al. は **可変マッチング** での進化を扱う。両者は補完的: ZD 戦略の generous 部分集合が支配的になるのは固定マッチング下、partner choice 下では別の戦略族 (trust-building + cooperate-then-leave-if-defected) が安定。

### 山岸の信頼-安心理論との整合

[[yamagishi-2011-trust-evolutionary-game|山岸 2011]] の **emancipation theory of trust** は「general trust が高い人ほど閉鎖的 commitment から抜け出して機会費用を回避できる」と論じる。Graser et al. の「leaving option」を持つ集団で trust-building が均衡として成立する結果は、山岸理論の進化ゲーム的裏付けと読める。

### Indirect reciprocity / reputation との関係

本論文は意図的に **「新しいパートナーは過去の情報を持たない」** という設定にして、indirect reciprocity ([[indirect-reciprocity]]) や reputation ([[bounded-generalized-reciprocity]]) の効果を排除している。これにより partner choice の純粋効果を分離測定。実世界の協力進化では reputation も追加効果を持つはず。

## 関連する既存ページ

- **直接の理論先駆**: [[hayashi-yamagishi-1998-selective-play]] (selective play パラダイムの起源)
- **Selective play 概念**: [[selective-play-paradigm]], [[out-for-tat]]
- **IPD 古典**: [[iterated-prisoners-dilemma]], [[axelrod-1984-evolution-of-cooperation]], [[tit-for-tat]]
- **ZD 戦略 (固定マッチング側)**: [[press-dyson-2012-zd-strategies]], [[stewart-plotkin-2013-extortion-to-generosity]], [[zero-determinant-strategy]]
- **協力進化**: [[evolution-of-cooperation]], [[reciprocal-altruism]], [[bowles-gintis-2011-cooperative-species-preface]]
- **山岸信頼理論との接続**: [[yamagishi-2011-trust-evolutionary-game]], [[emancipation-theory-of-trust]]
- **Motoki 研究案**: [[motoki-2026-axelrod-ai-pd-tournament-research-idea]] - LLM agent に partner choice option を与えた tournament 設計が新規 RQ
- **新規 entity stub 候補**: Fujiwara-Greve, van Veelen, García (作成推奨)

## 評価と限界

### Strengths

- 単純なメカニズム (離脱オプション) が cooperation を促進することを analytically + simulation で示した
- Endogenous assortment が kin selection や population structure を経由せず生じる点が理論的重要性
- 慶應 Fujiwara-Greve は日本の経済学側からの貴重な貢献 (Yamagishi 派の心理学系列に対し)

### Limitations

- New partner についての情報がゼロという設定は人間社会には非現実的 (reputation, observation がある)
- Equal gains from switching の数学的単純化が結論の頑健性に影響しうる
- 集団サイズの大規模化 (生態学的に relevant) はシミュレーション計算上の制限

## Counter-arguments

- **Reputation を加えると結果は変わる**: 実世界では新規パートナーについて何らかの情報が流れる。本論文の「情報ゼロ」設定は理論的最小条件で、現実の協力促進効果は本論文より大きいはず (両方向で議論可能)。
- **Trust-building phase の認知的負担**: 「複数ラウンドの mutual defection を経て協力に入る」戦略は、行動経済学的には認知負担が高く、実際の人間が採用するかは未検証。
- **離脱 cost の無視**: 本モデルは離脱に cost を仮定しない。実社会では離脱に費用 (心理的・社会的) があり、cooperation 維持の calculus が変わる。
- **N=2 限定**: 多者集団での partner choice (例: グループ間移動) は本モデルの射程外。Public goods game への拡張は別問題。

## Data gaps

- 本論文を引用する後続研究 (2020年代) が未収集。
- Fujiwara-Greve, García, van Veelen 各氏の関連業績 (本人系列の他論文) 未収録。
- 本論文と Yamagishi-Hayashi 1998 系列の系統的比較レビューが未実施。両系列の cross-citation の有無を WoS / Scopus で要確認。
- N-person 拡張 (Hilbe et al. 2014 等) との接続未整理。
- Motoki の LLM Axelrod 計画への適用設計 (LLM agent が leave option を発見・行使できるか) 未着手。
