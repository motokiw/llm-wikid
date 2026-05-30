---
title: "ROE (自己資本利益率)"
tldr: "自己資本利益率 = 当期純利益 ÷ 自己資本。株主資本の収益性指標。DuPont 三要素分解で構造的に把握可能。"
date_created: 2026-05-11
date_modified: 2026-05-11
type: concept
tags: [investment, finmath, roe, valuation]
sources: ["[[motoki-2026-sony-nintendo-roe]]"]
explored: false
confidence: medium
---

# ROE (自己資本利益率, Return on Equity)

## 一行定義

**ROE = 当期純利益 ÷ 自己資本**

株主が拠出した資本に対して、企業がどれだけ純利益を生み出したかを示す収益性指標。

## 直感的理解

「株主の出したお金 100 円が、1 年で何円の純利益を生んだか」を示す比率。10% の ROE は、株主資本 1 円から年間 0.1 円の純利益を生んでいる状態。長期的には株主資本の複利成長率の上限を画す指標 (配当性向と再投資率次第)。

## 公式定義

$$
\text{ROE} = \frac{\text{当期純利益}}{\text{自己資本}}
$$

通常は連結ベース、期末自己資本または期中平均自己資本で計算する。

## DuPont 分解との関係

[[dupont-analysis|DuPont 三要素分解]] により ROE は次の3要素に解体できる:

$$
\text{ROE} = \underbrace{\frac{\text{純利益}}{\text{売上高}}}_{\text{純利益率}} \times \underbrace{\frac{\text{売上高}}{\text{総資産}}}_{\text{総資産回転率}} \times \underbrace{\frac{\text{総資産}}{\text{自己資本}}}_{\text{財務レバレッジ}}
$$

各要素の詳細は [[net-profit-margin]], [[asset-turnover]], [[financial-leverage]] を参照。

同じ ROE 水準でも、内訳の質は企業により大きく異なる。例えば [[sony]] は財務レバレッジ依存型、[[nintendo]] は純利益率依存型と仮説される ([[motoki-2026-sony-nintendo-roe]] 参照)。

## バリュエーションとの関係

恒等式: **PBR = [[per|PER]] × ROE**

- 高 ROE 企業は同じ [[per|PER]] でも高 [[pbr|PBR]] となる
- ROE が長期的に持続するか (モート) がバリュエーションの本質的論点
- [[pbr|PBR]] 1 倍割れは「市場が将来 ROE < WACC と見ている」サイン

## 適用例

- [[sony]]: 多角化コングロマリット型、レバレッジ高め
- [[nintendo]]: ゲーム専業、純利益率高、レバレッジ極小

## 限界・批判

- ROE は会計的指標であり、資本コスト ([[financial-leverage|レバレッジ]] 上昇による株主リスクプレミアム) を反映しない
- 自社株買いで分母 (自己資本) を縮小すると ROE は機械的に上昇するが、本質的な収益性向上ではない
- セグメント別 ROE が見えないと、コングロマリットでは「平均値の罠」が生じる

## Counter-arguments

- 投資判断に ROE は不十分で、ROIC (投下資本利益率) や EVA (経済的付加価値) の方が「資本コストを上回る価値創造か」を直接示すという見方 (Damodaran 等)。
- 高 ROE = 良い会社とは限らず、レバレッジで作った高 ROE は金利上昇局面で逆回転する。質を伴わない ROE への単純崇拝への警鐘 (Buffett 系)。
- 株主資本利益率という名称ながら、実際には経営者裁量 (配当、自社株買い、資本構成) で短期的に操作可能なため、長期トレンドで見ないと誤読する。

## Data gaps

- 業種別の標準的 ROE レンジ (銀行 vs 製造業 vs SaaS 等) の典拠データ未収集
- 日本企業の平均 ROE と海外企業 (米国 S&P500 等) との比較データ未収集
- ROE の持続性を測る指標 (継続率、ボラティリティ) の文献整理未着手
- ROIC、EVA との実証的相関関係の研究文献未参照
- 自己資本の定義 (期末 vs 期中平均、少数株主持分の扱い等) の実務的差異の整理未着手
