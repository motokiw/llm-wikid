---
title: "Emancipation Theory of Trust"
tldr: "Yamagishi の中核理論。一般信頼は「コミットメント関係からの解放装置」として機能し、機会費用が高まる社会ほど効用が大きい。集団主義社会は安心を生むが、それが信頼の発達を抑え、機会費用増大時代に不利になる、という命題の理論的支柱。"
date_created: 2026-05-16
date_modified: 2026-05-16
type: concept
tags: [research, trust, social-psychology, evolutionary-game]
sources: ["[[yamagishi-2011-trust-evolutionary-game]]"]
explored: false
confidence: high
---

# Emancipation Theory of Trust

[[yamagishi-toshio|Yamagishi]] が 1990年代後半から展開する信頼理論の中核。中心命題は「[[general-trust|一般信頼]] は、人々が [[commitment-relationships|コミットメント関係]] の閉じた束縛から解放されて新しい関係に踏み出すことを可能にする心理的資源である」というもの。

## Key Ideas

### 出発点: コミットメント関係のコスト構造

集団主義社会や閉じた商取引関係 (Yamagishi の例: Yakuza 型関係) は、内部の取引費用を劇的に下げる代わりに、外部の機会への access コストを高める。

| 戦略 | 取引費用 | 機会費用 |
|---|---|---|
| コミットメント関係維持 | 低 | 高 |
| 開放的取引 (高一般信頼) | 高 | 低 |

社会全体の効率は、両費用の合計を最小化する戦略の分布に依存する。

### Emancipation: 信頼 = 解放装置

一般信頼が高い人は、現行のコミットメント相手より良い相手が現れた時、関係を組み替える心理的・認知的コストが低い。これは「不忠実」ではなく、効率的なリソース再配分。

[[yamagishi-2011-trust-evolutionary-game|Yamagishi (2011)]] Ch.4 のキー文:

> Trust as Emancipator from Relational Confinement

### 機会費用と信頼の社会進化

社会全体の機会費用が低い時代 (前近代の村落共同体、停滞期の業界) では、コミットメント関係 + assurance 戦略が均衡。機会費用が上がる時代 (グローバル化、産業転換) では、高一般信頼戦略が個人にも社会にも効率的になる。

→ 日本社会は前者から後者への移行期にあり、この移行に苦しんでいる、というのが Yamagishi の現代日本論。

### コミットメント形成の実験

[[yamagishi-2011-trust-evolutionary-game|Yamagishi (2011)]] Ch.6 で報告される一連の実験 ([[motoki-watabe|Motoki Watabe]] 等が共同) は、低信頼者ほど commitment 関係を選ぶ傾向を示す。低信頼者にとっては「裏切られないように同じ相手と固定取引」が合理的戦略であり、それが結果として一般信頼の発達を抑えるフィードバック・ループを作る。

### 実務インプリケーション

- **個人**: 機会費用が高い時代に、コミットメント関係への過剰な依存はキャリアの停滞をもたらす
- **組織**: [[motoki-2026-trust-leadership-decks|PROSPEK 2026]] が公的部門リーダー向けに翻訳した含意 — 統制ベースの assurance 文化は短期的安定を生むが、新規機会の取り込み (innovation) を阻害する
- **政策**: 一般信頼の育成には「信頼を説く」のではなく「社会的知性を育てる機会」を提供する必要がある

## How It Connects

- 中核変数: [[general-trust]], [[trust]], [[assurance]]
- 対立構造: [[commitment-relationships]]
- 実験基盤: [[prisoners-dilemma]], Network PD experiments
- 機会費用ロジック: 経済学 (Williamson) との接続

## Counter-arguments

- **「信頼の選択」モデルの過度な合理性仮定**: 関係組み替えのコストには感情・アイデンティティが絡み、純粋な機会費用比較では捉えきれない。
- **集団主義/個人主義の二分法批判**: Oyserman et al. (2002) のメタ分析は日本の集団主義性を過大評価する通念を疑問視。
- **Putnam vs Yamagishi**: Putnam 系の bonding social capital 肯定論とは緊張関係。閉鎖関係には benefit も明確にあるが、Yamagishi の枠組みでは過小評価されている。

## 2026-05-26 セッションで派生した数学的フォーマライズ仮説

[[zd-spectrum-as-yamagishi-axis]] で、本理論の中心命題 (emancipation = assurance/commitment からの解放) が、Press-Dyson の ZD 戦略族のパラメータ空間内の運動として **数学的等価に書き換え可能** ではないかという仮説が提示された。具体的には:

- ZD-spectrum の左端 (Extortion) = 強い assurance
- 中央 (TFT) = 対称 assurance / commitment
- 右端 ([[tt-strategy|TT 戦略仮説]]) = assurance 構造の溶解 = emancipation 状態

これが正しければ、本理論は数理ゲーム理論の言葉で完全にフォーマライズされる。Motoki Watabe の研究プロジェクト ([[motoki-2026-zd-trust-game-research-idea]]) の中心仮説。

## Data gaps

- マレーシア・東南アジアでの理論適用データなし ([[motoki-watabe]] の現拠点での今後の検証可能性)。
- LLM エージェント間の commitment 形成への拡張は未整理。
- 個人レベルでの emancipation 行動 (実際の関係組み替え) の縦断データは薄い。
- 本理論の数学的等価物 ([[zd-spectrum-as-yamagishi-axis]] 仮説) の formal 証明は未着手。Press-Dyson (2012) + Stewart-Plotkin (2013) + Akin (2015) の精読が前提条件。
- 「[[punitive-option|punitive option]] の有無」が assurance vs trust の数学的区別の本体である、という解釈の心理学的妥当性検証は未着手。
