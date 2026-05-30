---
title: "Motoki 2026: Sony × Nintendo ROE 比較メモ"
tldr: "Motoki 自作の思考メモ。Sony と Nintendo の ROE 構造を DuPont 分解で比較する枠組みを整理。具体数値は未検証、後日決算PDFで充填予定。"
date_created: 2026-05-11
date_modified: 2026-05-11
type: source
tags: [investment, roe, dupont]
sources: []
explored: false
confidence: medium
---

# Motoki 2026: Sony × Nintendo ROE 比較メモ

## ソース情報

- **作者**: Motoki Watabe (自作思考メモ)
- **作成日**: 2026-05-11
- **状態**: 草案 (数値検証前)
- **言語**: 日本語
- **元ファイル**: `raw/ideas/sony-nintendo-roe-comparison.md`

外部 URL は無い。これは Motoki 自身による思考の枠組み整理メモであり、自社決算データでの数値検証は別 INGEST で行う前段階。

## 目的

両社の収益性とビジネスモデルの違いを [[roe]] 分解 ([[dupont-analysis]]) で構造的に把握する。後日、決算書PDFを投入して具体的な数値検証を行う前段の「思考枠組み」整理。

## 分析フレームワーク

ROE = 当期純利益 ÷ 自己資本

[[dupont-analysis|DuPont 三要素分解]]:

```
ROE = 純利益率 × 総資産回転率 × 財務レバレッジ
    = (純利益 ÷ 売上高) × (売上高 ÷ 総資産) × (総資産 ÷ 自己資本)
```

各要素の詳細は [[net-profit-margin]], [[asset-turnover]], [[financial-leverage]] を参照。

## 比較ポイント

### [[sony|Sony]] (TSE: 6758)

- 多角的コングロマリット: エレクトロニクス、ゲーム (PlayStation)、音楽、映画、金融、半導体イメージセンサー
- [[net-profit-margin|純利益率]]: 中程度 (セグメント間で大きく異なる)
- [[asset-turnover|総資産回転率]]: 低〜中 (ソニーフィナンシャルが大きなバランスシートを抱える)
- [[financial-leverage|財務レバレッジ]]: 高 (金融子会社の影響でレバレッジ指標が膨らむ)
- 収益の質: 多角化によるディフェンシブ性 vs 各セグメントの個別リスク

### [[nintendo|Nintendo]] (TSE: 7974)

- 単一事業フォーカス: ゲーム機ハード + 自社IPソフトウェア
- [[net-profit-margin|純利益率]]: 高 (プラットフォーム × 強力なIPモートの両立)
- [[asset-turnover|総資産回転率]]: 低 (極めて潤沢な現金ポジションが分母を膨らませる)
- [[financial-leverage|財務レバレッジ]]: 極めて低 (実質無借金経営)
- 収益の質: ハードサイクル (本体世代交代) の影響を強く受ける

## 解釈仮説

- Nintendo の ROE は主に「純利益率の高さ」で駆動されているはず
- Sony の ROE は「レバレッジ」と「セグメント分散効果」で説明される可能性が高い
- 同じ ROE 水準でも、その質的な内訳は両社で根本的に異なる
- 金利上昇局面: Sony の財務コスト負担が増す (レバレッジは諸刃の剣)
- Nintendo は金利感応度が低いが、Switch 後継機の成否に業績が極めて集中している

## 検証が必要な数値 (プレースホルダ)

直近通期での値を後日確認:

- [[roe|ROE]] (連結)
- [[net-profit-margin|純利益率]]
- [[asset-turnover|総資産回転率]]
- 自己資本比率
- 配当性向

これらは `raw/papers/` に有価証券報告書PDFを投入した INGEST で充填予定。

## 関連する分析の発展

- [[per|PER]] との関係: PBR = [[per|PER]] × [[roe|ROE]] という恒等式から、両社の [[pbr|バリュエーション特性]] が見えるはず
- 横比較対象: Bursa Malaysia の [[maybank|Maybank]]、[[sunway-berhad|Sunway Berhad]] と「異業種・異市場での ROE 構造」を比較すると視野が広がる
- セクター内比較: Sony は Samsung Electronics (現在 wiki 未追跡)、Nintendo は [[sega-sammy|Sega Sammy]] との比較も検討余地あり

## オープンクエスチョン

1. Sony の金融セグメントを除外した「コアエレキ事業のみ」の ROE を別途試算すべきか? それともコングロマリットとして総合評価すべきか?
2. Nintendo の巨額現金ポジションは「実質的な ROE 押し下げ要因 (余剰資本)」と見るか、「ハードサイクル下振れ時のクッション (リスク低減要素)」と見るか?
3. ESG / コーポレートガバナンス観点を加えると、ROE 単体の比較は何を見落とすか?

## Counter-arguments

- ROE 単体の比較自体に対する反論: 業種 (BS構造)、規模、成熟度が異なる企業の ROE を直接比較しても意思決定には繋がらない、というアカデミックな立場 (Damodaran 等) がある。リスク調整後の ROE - WACC スプレッド (経済的付加価値) を見るべきという主張。
- DuPont 分解への反論: 三要素は会計的恒等式であり「説明」はできても「予測」はできない。ROE の持続性を見るには競争優位 (モート) 分析が必須、という Buffett 系の見方。
- Nintendo の「現金ポジション = 余剰資本」批判への反論: 経営側はハードサイクル下振れ時のクッションと位置付けており、株主還元方針とのトレードオフは経営判断。

## Data gaps

- Sony / Nintendo それぞれの直近通期実績数値 (ROE, 純利益率, 総資産回転率, 自己資本比率, 配当性向) が未充填。`raw/papers/` への有報PDF投入で補充予定。
- セグメント別 ROE (特に Sony の金融セグメント除外ベース) は未試算。
- WACC、ROIC、EVA 等の資本コスト調整指標は本メモに含まれていない。
- ESG / ガバナンス観点が完全に欠落。
- 競合他社 (Samsung Electronics、Microsoft Xbox 部門、Sony Music vs Universal 等) との横比較データなし。
