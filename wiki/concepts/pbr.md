---
title: "PBR (株価純資産倍率)"
tldr: "株価純資産倍率 = 株価 / BPS。簿価対比のバリュエーション指標。PBR<1 は市場が将来 ROE < WACC と見ているサイン。"
date_created: 2026-05-11
date_modified: 2026-05-11
type: concept
tags: [investment, finmath, valuation]
sources: ["[[motoki-2026-sony-nintendo-roe]]"]
explored: false
confidence: medium
---

# PBR (株価純資産倍率, Price-to-Book Ratio)

> Stub. **PBR = 株価 / 1株当たり純資産 (BPS)** (= P/B)

株価が 1 株当たり簿価純資産の何倍で取引されているかを示すバリュエーション指標。「市場が支払う対価 ÷ 株主に帰属する簿価」。

[[per|PER]] と [[roe|ROE]] との恒等式: **PBR = [[per|PER]] × [[roe|ROE]]**。高 [[roe|ROE]] 企業は同じ [[per|PER]] でも高 PBR となる構造 ([[motoki-2026-sony-nintendo-roe]])。

PBR < 1 (株価が簿価割れ) は「市場が将来の [[roe|ROE]] を WACC 未満と見ている」ことを示唆。日本市場では東証が PBR 1 倍割れ企業に資本効率改善要請 (2023〜) を出している。

## Counter-arguments

- 簿価ベースのため、無形資産 (ブランド、IP、人材、データ) を多く持つ企業では PBR の解釈が難しい。SaaS や IP ビジネスでは PBR は構造的に高くなる。
- 国際会計基準の差 (のれん償却の有無等) で国際比較に注意が必要。
- 自社株買いで分母 (純資産) を縮小すると PBR は機械的に上昇するが、本質的なバリュエーション改善ではない。

## Data gaps

- 業種別、市場別の典型レンジ未収集
- 東証の「PBR 1 倍割れ改善要請」の詳細と各社の対応事例未追跡
- Tobin's Q との理論的関係未整理
- マレーシア市場 (Bursa) における PBR の業種別分布データ未収集
