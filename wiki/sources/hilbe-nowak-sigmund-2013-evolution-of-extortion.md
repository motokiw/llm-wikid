---
title: "Hilbe, Nowak & Sigmund 2013: Evolution of extortion in Iterated Prisoner's Dilemma games"
tldr: "PNAS 2013。Press-Dyson の ZD-extortion を進化動学で再検証。extortion は2者対戦では強いが集団では進化的に不安定で、協力の触媒 (catalyst) にしかならない。extortion を「maximin 値 P 上の surplus が χ 倍」と定義し、reactive 表現で extortioner は p_P=0 (=p4=0)。非PDゲームへの拡張は open と明記。"
date_created: 2026-05-29
date_modified: 2026-05-29
type: source
tags: [game-theory, evolutionary-game, prisoners-dilemma, ipd, zero-determinant, extortion, research]
sources: []
original_url: "https://doi.org/10.1073/pnas.1214834110"
explored: false
confidence: high
---

# Hilbe, Nowak & Sigmund 2013: Evolution of extortion in IPD

## ソース情報

- **著者**: Christian Hilbe, Martin A. Nowak, Karl Sigmund
- **掲載**: *Proceedings of the National Academy of Sciences* (PNAS), 110(17): 6913-6918
- **発行**: 2013-04-09
- **DOI**: 10.1073/pnas.1214834110
- **元ファイル**: `raw/papers/2013_PNAS_Hilbe_Nowak_Sigmund_extortion.pdf`
- **形式**: Research article (evolutionary game theory)

## 主張の核

[[press-dyson-2012-zd-strategies|Press-Dyson 2012]] が示した [[zero-determinant-strategy|ZD]]-extortion 戦略を、**集団進化動学**の文脈で再検証した直接フォローアップ。問いは Stewart-Plotkin が提起した「ZD 戦略は突然変異で生じ、侵入し、集団で支配的であり続けられるか」。

結論は明快: **extortion は2者の古典ゲームでは強力だが、進化的には不安定**。理由は、extortioner が成功して増えるほど同類と対戦する頻度が上がり、extortioner 同士は互いを surplus ゼロに抑え込むため、協力へ逸脱した方が得になる。よって単一集団では extortion は淘汰される。ただし extortioner は AllC を最適応答として引き出すため、**協力進化の触媒 (catalyst)** として TFT 様の役割を果たしうる。

例外は2つ: (1) **非常に小さい集団**では相対利得が効くため extortioner が生き残る。(2) **異なる時間スケールで進化する2集団**の共進化(host-symbiont 等)では、ゆっくり進化する側が extortion で優位に立つ(Red King 効果)。

### 本研究で照合上重要な定義・構造

- extortion の定義: 「プレイヤー I は、自分の **maximin 値 $P$ 上の surplus** が相手の surplus の $\chi$ 倍になることを保証できる」。アンカーは mutual-defection 値 $P$ = PD の maximin。
- reactive 戦略 $(p,q)$ の言葉で、ZD のうち extortion 戦略は 'Miser' と TFT$(1,0)$ の間の線分上にあり、いずれも **$q=p_P=0$**(= DD 後は裏切り = $p_4=0$)。equalizer / extortion / compliant は ZD の部分族として整理される(ZD は4次元立方体内の3次元部分集合、EQ と EX は2次元)。
- Discussion で明示: 「(10) で述べられたように、いくつかの結果は **非PDゲームでも成立する。これは further investigation を要する**」。これは本 Wiki の [[eioc]] / [[zd-extortion-decay]] が扱う Stag Hunt / Harmony reorder への拡張が、文献が自ら open と認める領域であることを示す。

## 関連する既存ページ

- [[press-dyson-2012-zd-strategies]](本論文が再検証する原典)
- [[stewart-plotkin-2013-extortion-to-generosity]](並行する generous ZD のフォローアップ)
- [[zero-determinant-strategy]] / [[prisoners-dilemma]] / [[iterated-prisoners-dilemma]]
- [[zd-extortion-decay]](本論文の extortion 定義を reorder ゲームへ拡張した本研究の概念)
- [[eioc]] / [[zd-spectrum-as-yamagishi-axis]](本研究の中心モデル・synthesis)
- [[akin-2015-good-strategies-ipd]] / [[hilbe-traulsen-sigmund-2015-partners-or-rivals]](同系列の characterization)

## Counter-arguments

- **「触媒に過ぎない」結論への留保**: 集団構造(空間構造・タグ・partner choice)を入れると extortion の運命は変わりうる。well-mixed 無限集団という前提が効いている。
- **donation game への特化**: 主結果は donation game($R+P=T+S$)で導かれる。一般 PD でも成立するとするが、本研究の EIOC のように $2R \neq T+S$ や reorder した payoff では再検証が要る。
- **maximin=P の前提**: extortion を maximin 上 surplus と定義するが、これは PD で maximin$=P$ だから成り立つ。reorder ゲーム(Harmony で maximin$=S'>P'$)では定義の再アンカーが必要(本研究 [[zd-extortion-decay]] の核心)。

## Data gaps

- 本論文の Appendix A/B の extortion $\chi$ feasible 範囲の代数を、[[eioc-three-game-ladder|EIOC 三ゲーム梯子]] の自前導出 $\chi_{\max}=(T'-P')/(S'-P')$ と逐一照合(6/15 Press-Dyson 精読タスク)。
- 「非PDゲームでも成立する結果」の具体的範囲が本文では未特定。Harmony/Stag Hunt reorder での extortion 可否は本研究の貢献余地。
- 2集団共進化(Red King)を EIOC の stake 選択層に接続できるか未検討。
