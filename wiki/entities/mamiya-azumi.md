---
title: "間宮 安曇 (Mamiya Azumi)"
tldr: "静岡大学一ノ瀬研究室の研究者。反復囚人のジレンマにおける ZD 戦略の観測エラー・割引因子拡張を数理的に展開。Mamiya-Ichinose 2019 (観測エラー下 ZD)、Mamiya-Ichinose 2020 (割引因子 + 観測エラー) の筆頭著者。GitHub azm17 で Python ツール GUI-RPD-Discounting-Observation Errors を公開。"
date_created: 2026-05-28
date_modified: 2026-05-28
type: entity
tags: [research, game-theory, evolutionary-game, japanese-researcher]
sources: ["[[mamiya-ichinose-2019-zd-observation-errors]]", "[[mamiya-2020-zd-discount-factor-note]]", "[[ichinose-et-al-2020-zd-comprehensive-summary]]"]
explored: false
confidence: medium
---

# 間宮 安曇 (Mamiya Azumi)

## 一行紹介

静岡大学 [[ichinose-genki|一ノ瀬研究室]] の研究者。**反復ゲーム理論・ZD 戦略の数理拡張**を主要テーマとする。観測エラー単独・観測エラー + 割引因子の2本の主著論文で、Press-Dyson 2012 の現実条件下拡張に決定的な貢献。

## 所属

- **所属**: 静岡大学 大学院総合科学技術研究科 工学専攻 数理システム工学コース ([[ichinose-genki|一ノ瀬研究室]] 所属)
- **GitHub**: https://github.com/azm17 (Python ツール azm17/RPD を公開)
- **Web ノート**: https://azm17.github.io/ (技術解説ノートを複数公開)

## 主要研究業績 (筆頭著者)

### 第1論文: Mamiya & Ichinose 2019

- **タイトル**: "Strategies that enforce linear payoff relationships under observation errors in Repeated Prisoner's Dilemma game"
- **掲載**: *Journal of Theoretical Biology* 477: 63-76 (2019)
- **DOI**: 10.1016/j.jtbi.2019.06.009
- **共著**: [[ichinose-genki|一ノ瀬 元喜]]
- **貢献**: [[observation-error|観測エラー]] 下の ZD 戦略の体系的解析。**Extortioner の消失、線形戦略は ZD + 無条件のみ**という分類定理を提示。
- **本 Wiki 該当ページ**: [[mamiya-ichinose-2019-zd-observation-errors]]

### 第2論文: Mamiya & Ichinose 2020 (bioRxiv)

- **タイトル**: "Zero-determinant strategies under observation errors in repeated games"
- **掲載**: bioRxiv 2020.01.17.910190 (2020, under review)
- **DOI**: 10.1101/2020.01.17.910190
- **共著**: [[ichinose-genki|一ノ瀬 元喜]]
- **貢献**: **割引因子 + 観測エラー** を同時に扱う完全版。式 26 で両者ありの ZD 戦略の閉形式を提示。
- **本 Wiki 該当ページ**: [[mamiya-2020-zd-discount-factor-note]] (本人の Web 解説ノート)
- **査読版掲載先**: 確認未完 (Data gap)

## 技術解説の公開

[[mamiya-2020-zd-discount-factor-note]] で扱われる「Zero-determinant strategies in repeated game」 (azm17.github.io/ZD_Discount/) は本人が公開した日本語数理ノート。割引因子拡張の証明展開を一般読者向けに整理。第2論文 (bioRxiv) の研究内容を、観測エラーを省略して割引因子だけに集中させて解説。

その他の本人ノート:
- 観測エラー解析: azm17.github.io/ZD_Error/
- 割引因子解析: azm17.github.io/ZD_Discount/

## Python ツール (GitHub azm17/RPD)

**GUI-RPD-Discounting-Observation Errors** (https://github.com/azm17/RPD):

- 反復囚人のジレンマで割引因子と観測エラーをパラメータとして操作できる Python GUI アプリ
- スライダーで戦略 p = (p_CC, p_CD, p_DC, p_DD) を変えると、相手戦略をランダム1000戦略生成した時の利得分布が可視化される
- Equalizer や Extortioner の動作 (直線関係) を視覚的に確認できる
- 共同開発: [[miyagawa-hiroki|宮川 大樹]]

**Motoki の LLM トーナメント計画** ([[motoki-2026-axelrod-ai-pd-tournament-research-idea]]) の予備実験ツールとして再利用可能。

## 共著・包括解説

[[ichinose-et-al-2020-zd-comprehensive-summary]] (一ノ瀬研究室の包括的 ZD まとめ) の共著者の一人 (一ノ瀬・間宮・宮川・岩倉)。

## 研究スタイル・志向

- 数理証明の細部を Web 上に詳細公開する transparency 重視のスタイル (azm17.github.io)
- Python ツールの提供で「数式を式の世界に閉じ込めず、視覚的に確認できる」教育的姿勢
- 筆頭著者として、第2論文以降の主導役を担っている
- 「査読前の研究ノートや卒論の内容をほぼそのまま載せている」と本人が明示し、誤りの可能性を率直に認める誠実さ

## Motoki との接続点

- 本人公開の Python ツール azm17/RPD を Motoki のローカル環境で動かして、LLM トーナメント前の予備実験を行うのが直接的な接続
- 研究案 [[motoki-2026-zd-trust-game-research-idea]] (信頼ゲーム変換) の数学パートで、間宮の証明手順 (割引因子下での行列式トリック拡張) は直接借用可能
- 共同研究の窓口は [[ichinose-genki|一ノ瀬]] 経由が現実的だが、間宮も若手として参加候補

## 関連ページ

### 著作リスト
- [[mamiya-ichinose-2019-zd-observation-errors]]
- [[mamiya-2020-zd-discount-factor-note]]
- [[ichinose-et-al-2020-zd-comprehensive-summary]]

### 関連研究者
- [[ichinose-genki]] (主要共著、研究室リーダー)
- [[miyagawa-hiroki]] (Python ツール共同開発)
- [[iwakura-kenshin]] (包括解説共著)

### 関連概念
- [[zero-determinant-strategy]]
- [[observation-error]]
- [[discount-factor]]
- [[memory-one-strategy]]
- [[extortioner-strategy]] (観測エラー下の消失を主導的に証明)
- [[equalizer-strategy]] (観測エラー下でも存続を示した)

## Counter-arguments

- **「第3論文以降の活動が見えない」**: 2020 bioRxiv 以降の活動は本 Wiki 範囲では未確認。学位取得 (修士・博士) のタイミング、現所属が変わった可能性。反論: GitHub / researchmap で要確認 (Data gap)。

## Data gaps

- 学位取得 (修士・博士) のタイミングと、現所属の確定。2026 年現在も静岡大学にいるか要確認。
- 2021-2026 年の発表論文・研究テーマを未調査。
- 元論文 (Mamiya & Ichinose 2019 *JTB* 477: 63-76) の本文 PDF を `raw/papers/` に未収録。
- Mamiya & Ichinose 2020 bioRxiv の査読版掲載先未確認。
- Python ツール azm17/RPD を Motoki がローカルで動かした記録なし。インストール・動作確認は具体的な next action。
- 本人 SNS / Web プレゼンスの全体像 (Twitter / researchmap など) 未調査。

> [!info] エンティティページの位置づけ
> 2026-05-28 作成。一ノ瀬研究室の若手主導研究者として、Motoki の研究計画の協力候補。次の一手は (1) GitHub azm17/RPD をクローンしてローカル動作確認、(2) 2021-2026 の業績を Google Scholar / researchmap で確認、(3) [[ichinose-genki]] への初回コンタクトメールに「間宮先生の azm17/RPD を試したい」を含める。
