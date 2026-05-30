---
title: "Akin 2015: What You Gotta Know to Play Good in the Iterated Prisoner's Dilemma"
tldr: "Games 6(3):175-190。非対称 PD における全 memory-one 'good strategy' を特徴づけ。good strategy は協力均衡を安定化させ、相手が協力水準 R を下回らせると自分も損をする。ZD の baseline は [P, R] を掃き、baseline=P (p_4=0) が extortion、baseline=R (p_1=1) が generous/good。Press-Dyson 分解の幾何 (ZDS strip) を提供。"
date_created: 2026-05-29
date_modified: 2026-05-29
type: source
tags: [game-theory, prisoners-dilemma, ipd, zero-determinant, research, mathematical-modeling]
sources: []
original_url: "https://doi.org/10.3390/g6030175"
explored: false
confidence: high
---

# Akin 2015: What You Gotta Know to Play Good in the IPD

## ソース情報

- **著者**: Ethan Akin (City College of New York, Mathematics)
- **掲載**: *Games*, 6(3): 175-190 (MDPI, CC-BY)
- **発行**: 2015-06-25
- **DOI**: 10.3390/g6030175
- **元ファイル**: `raw/papers/2015_Games_Akin_what_you_gotta_know.pdf`
- **関連**: より詳細な数学版は Akin (2016) "The iterated Prisoner's Dilemma: good strategies and their dynamics"(De Gruyter ch. / arXiv:1211.0969、未格納)

## 主張の核

長期平均利得に注目したとき、反復 PD には協力を安定化させる **good strategy** が存在する(folk theorem の構成的・memory-one 版、原型は Grim)。good strategy の定義: 両者が使えば協力利得 $R$ を確保し(agreeable)、相手が一方的に逸脱して相手の利得を $R$ 未満に下げると、その相手自身の利得も $R$ 未満になる(protection condition)。本論文は **非対称版** PD(利得が各プレイヤーの個別効用単位)で memory-one good strategy を**すべて**特徴づける。

### 本研究で照合上重要な構造

- **Press-Dyson 分解**: X の Press-Dyson ベクトル $\tilde p = p - e_{12}$($e_{12}=(1,1,0,0)$)を $\tilde p = \alpha S_X + \beta S_Y + \gamma \mathbf 1 + \delta e_{23}$ と分解。**ZDS(zero-determinant strategy)$\iff \delta=0$**。
- **ZDS strip と baseline**: ZD 戦略は $(\bar\alpha,\beta)$ 平面の「strip」を成す。enforced line の対角不動点(baseline)$o$ が $[P, R]$ を掃き、equalizer は $\bar\alpha=0$ の縦線。extortion 線が $(P,P)$ を通ることは DD 終端重み $v_4=1$ に対応(= $p_4=0$)。good/generous は baseline=$R$ 側($p_1=1$)。
- これにより **$p_4=0$ は extortion 部分族(baseline=$P$)の定義**であり、generous は $p_1=1$(baseline=$R$)、両端の内点が equalizer/compliant、と一望できる。本研究の [[zd-extortion-decay]] の $p_4=0$ アンカー仮定の正当化根拠。
- 正規化は $S=0, R=1, P<1/2$ で、$P$ は $\tfrac12(S_X+S_Y)$ の最小成分・$R$ は最大成分という **PD 順序前提**の strip 幾何。

## 関連する既存ページ

- [[press-dyson-2012-zd-strategies]] / [[stewart-plotkin-2013-extortion-to-generosity]] / [[hilbe-nowak-sigmund-2013-evolution-of-extortion]]
- [[hilbe-traulsen-sigmund-2015-partners-or-rivals]](partner/competitive/ZD の3分類で good strategy を再整理)
- [[zero-determinant-strategy]] / [[zd-extortion-decay]]
- [[eioc]] / [[zd-spectrum-as-yamagishi-axis]]
- [[tit-for-tat]](Grim / TFT は good strategy の特例)

## Counter-arguments

- **長期平均利得への限定**: 割引や有限反復では good strategy の安定性が変わりうる(Akin 自身が long-run average に限定)。
- **PD 順序への依存**: strip 幾何は $T>R>P>S$ 正規化に依存。本研究の Stag Hunt/Harmony reorder には strip の feasibility 境界の書き直しが必要。
- **good strategy ≠ 進化的勝者**: good strategy は Nash 安定だが、進化動学での支配は別問題([[hilbe-nowak-sigmund-2013-evolution-of-extortion]] の generous ZD 結果と接続)。

## Data gaps

- Akin (2016) De Gruyter 章 / arXiv:1211.0969 の本文(ZDS strip の $(\bar\alpha,\beta)$ 境界条件)未格納。reorder 版 extortion 減衰(maximin 再アンカー、[[zd-extortion-decay]] の D-ii)の導出に必須(6/15 精読タスク2)。
- 非対称 good strategy の characterization を EIOC の非対称 stake 選択層へ接続できるか未検討。
