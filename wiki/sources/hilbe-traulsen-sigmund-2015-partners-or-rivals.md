---
title: "Hilbe, Traulsen & Sigmund 2015: Partners or rivals? Strategies for the iterated prisoner's dilemma"
tldr: "GEB 92:41-52。memory-one 戦略を partner / competitive / ZD の3クラスに整理。partner 戦略は社会的最適 R を公平に分け合い、不公平を望む相手は罰せられる。competitive 戦略は相手より下回らない。ZD は任意の相手に線形関係を強制。Akin の good strategy を partner として再定式化し、extortion=competitive 側、generous=partner 側に位置づける統一像。"
date_created: 2026-05-29
date_modified: 2026-05-29
type: source
tags: [game-theory, prisoners-dilemma, ipd, zero-determinant, research, mathematical-modeling]
sources: []
original_url: "https://doi.org/10.1016/j.geb.2015.05.005"
explored: false
confidence: high
---

# Hilbe, Traulsen & Sigmund 2015: Partners or rivals?

## ソース情報

- **著者**: Christian Hilbe, Arne Traulsen, Karl Sigmund
- **掲載**: *Games and Economic Behavior*, 92: 41-52 (Elsevier)
- **発行**: 2015-07-01
- **DOI**: 10.1016/j.geb.2015.05.005
- **元ファイル**: `raw/papers/2015_GEB_Hilbe_Traulsen_Sigmund_partners_or_rivals.pdf`
- **アクセス**: hybrid OA

## 主張の核

memory-one 戦略空間を3つの規範的クラスに整理した characterization 論文。

- **partner 戦略**: 使えば両者が社会的最適 $R$ を公平に分け合える。しかし相手が不公平な解を選ぶと、その相手は利得を減らされる(= [[akin-2015-good-strategies-ipd|Akin の good strategy]] の言い換え)。
- **competitive 戦略**: 使う者は決して相手を下回らない(extortion を含む rival 側)。
- **ZD 戦略**: 相手の戦略(memory-one か否かを問わず)に関わらず、2者の利得間に線形関係を一方的に強制する。

これらの性質は **相手のどんな戦略に対しても成立**する(robust)点が新しい。Press-Dyson の ZD、Akin の good strategy、Stewart-Plotkin の generous をひとつの分類軸(partner ↔ rival)に統合する。

### 本研究との接続

「partner ↔ rival」軸は、本研究の **assurance ↔ trust(山岸軸)** および 3 ゲーム梯子と並走する。partner = 協力を公平に支える側、rival/competitive = extortion 側。EIOC で PD → Stag Hunt → Harmony と reorder したとき、partner/competitive/ZD の3分類が各ゲーム型でどう化けるか(特に Harmony で competitive/extortion が消えるか)の対応表作成が、本研究の単独貢献の一部([[zd-extortion-decay]])。

## 関連する既存ページ

- [[press-dyson-2012-zd-strategies]] / [[stewart-plotkin-2013-extortion-to-generosity]] / [[hilbe-nowak-sigmund-2013-evolution-of-extortion]] / [[akin-2015-good-strategies-ipd]]
- [[zero-determinant-strategy]] / [[zd-extortion-decay]]
- [[eioc]] / [[zd-spectrum-as-yamagishi-axis]]
- [[assurance]] / [[trust]] / [[general-trust]](partner/rival 軸の山岸的対応)

## Counter-arguments

- **memory-one への限定**: 3分類は memory-one 空間内の characterization。longer-memory 戦略では境界が変わりうる(本文も robust 性は相手側の任意戦略に対してであり、自分側は memory-one)。
- **規範ラベルの解釈**: 「partner」「rival」は数学的クラスであって動機ではない。山岸の trust/assurance(動機・心理)へ写すには別途の橋渡しが要る(本 Wiki の synthesis が担う部分)。

## Data gaps

- 本文(ScienceDirect)の partner/competitive 境界条件の代数を抽出し、3ゲーム梯子の各領域(PD/Stag Hunt/Harmony)での対応表を作成(6/15 Press-Dyson 精読タスク3)。
- partner 戦略の baseline が reorder ゲームでどう動くか未検討。
