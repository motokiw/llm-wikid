---
title: "ZD-extortion 減衰定理 (extortion decay across the game-type ladder)"
tldr: "Motoki Watabe の研究仮説 (2026-05-29)。高 stake stage game で実行可能な Press-Dyson extortion 係数の上限が χ_max=(T'-P')/(S'-P') となり、PD/Stag Hunt で無制限、Harmony 境界で消滅する。「一般信頼 = extortion 力が消える領域」の数学的実体。p4=0 アンカー仮定は Akin/Hilbe の文献標準定義と照合済み。"
date_created: 2026-05-29
date_modified: 2026-05-29
type: concept
tags: [game-theory, zero-determinant, prisoners-dilemma, extortion, trust, mathematical-modeling, research]
sources: ["[[eioc-three-game-ladder]]", "[[akin-hilbe-zd-anchor-verification]]"]
explored: false
confidence: medium
---

# ZD-extortion 減衰定理

## 一行定義

[[eioc|EIOC]] の高 stake stage game において、実行可能な [[zero-determinant-strategy|ZD]]-extortion 係数 $\chi$ の上限が

$$\chi_{\max}=\frac{T'-P'}{S'-P'}$$

となり、ゲーム型が [[prisoners-dilemma|PD]] → [[stag-hunt-game|Stag Hunt]] → [[harmony-game|Harmony]] と上るにつれ extortion 力が無制限 → 消滅へ減衰する、という定理(仮説、要 formal 完成)。

## 導出の骨子

extortion(線 $s_X-P'=\chi(s_Y-P')$, $\chi>1$、アンカー $(P',P')$、$p_4=0$)を Press-Dyson 同一性に代入すると、$\mathbf p\in[0,1]^4$ の実行可能性から

$$\frac{S'-P'}{T'-P'}\le \chi \le \frac{T'-P'}{S'-P'}=\chi_{\max}.$$

- **PD・Stag Hunt**($S'<P'$): 上限の分母が負 ⇒ 拘束不働、$\chi\in[1,\infty)$ で extortion 無制限。
- **Harmony 内部**($P'<S'<T'$): $\chi_{\max}$ 有限、$S'\uparrow T'$ で $\chi_{\max}\to1$ ⇒ extortion 窓 $(1,\chi_{\max}]$ が消滅。

数値検算済み($R'{=}8,T'{=}6,P'{=}1$: $S'{=}{-}2$→無制限、$S'{=}2$→$\chi_{\max}{=}5$、$S'{=}5$→$1.25$)。図 `eioc-extortion-decay.png`。

## 二重の論拠

1. **威嚇の崩壊**: extortion は Y を maximin 値 $P'$ へ押し込む威嚇に依存。Y の security level は PD/SH で $P'$、Harmony で $S'(>P')$ へ上昇 ⇒ $P'$-アンカー extortion は無力化。これは [[hilbe-nowak-sigmund-2013-evolution-of-extortion|Hilbe-Nowak-Sigmund]] の「maximin 上 surplus」定義そのものを reorder ゲームへ適用したもの。
2. **代数的窓**: 上記 $\chi_{\max}$ がパリティ($\chi=1$)へ収束。

## 文献照合(p4=0 アンカー仮定)

$p_4=0$ は ad hoc でなく **extortion 部分族の文献標準の定義**。[[hilbe-nowak-sigmund-2013-evolution-of-extortion]] は extortioner を $p_P=0$ と parametrize、[[akin-2015-good-strategies-ipd]](および Akin 2016)は ZDS の baseline $o\in[P,R]$ のうち $o=P$(DD終端 $v_4=1$)を extortion と特定。既存 characterization は全て PD 順序前提で、Hilbe らは「非PD拡張は further investigation を要する」と明記 ⇒ 本定理は新規。詳細: [[akin-hilbe-zd-anchor-verification]]。

## 残務

アンカーを maximin$=\max(P',S')=S'$(Harmony)に取り直す一般化(D-ii)を、Akin の $\delta=0$ ZDS strip 幾何を reorder ペイオフで書き直して導く(6/15 Press-Dyson 精読)。

## 関連ページ

- [[eioc]] / [[eioc-three-game-ladder]] / [[zd-spectrum-as-yamagishi-axis]]
- [[zero-determinant-strategy]] / [[press-dyson-2012-zd-strategies]]
- [[harmony-game]] / [[stag-hunt-game]] / [[prisoners-dilemma]]
- [[hilbe-nowak-sigmund-2013-evolution-of-extortion]] / [[akin-2015-good-strategies-ipd]] / [[hilbe-traulsen-sigmund-2015-partners-or-rivals]]
- [[general-trust]] / [[assurance]]

## Counter-arguments

- **$p_4=0$ アンカー固定への留保**: maximin 再アンカー版(D-ii)では結論が「窓が即消滅」へ強まる可能性。現行は $P'$-アンカーに限定した結果。
- **16次元 EIOC での Press-Dyson 同一性の具体的動作**は未検算(列演算は次元非依存だが feasibility は要確認)。
- **stage game 限定**: 本定理は高 stake stage game の話。反復・stake 選択層を含む全体での extortion 可否は別途。

## Data gaps

- maximin 再アンカー一般化(D-ii)の formal 導出。
- Akin (2016) arXiv:1211.0969 の ZDS strip 境界条件の抽出。
- [[hilbe-traulsen-sigmund-2015-partners-or-rivals]] の partner/competitive 境界が reorder で消える代数的確認。
