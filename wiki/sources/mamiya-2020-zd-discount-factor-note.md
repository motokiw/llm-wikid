---
title: "Mamiya 2020: Zero-determinant strategies in repeated games (割引因子モデル数理解説ノート)"
tldr: "間宮安曇による日本語数理解説ノート。Mamiya & Ichinose (2020) bioRxiv「Zero-determinant strategies under observation errors in repeated games」で示された、割引因子 δ がある反復囚人のジレンマでも ZD 戦略が存在することの導出を整理。観測エラーを除いて割引因子のみに集中。Press-Dyson の行列式トリックを (1-δ) Σ δ^t v(t) S^T 形式に拡張可能であることが鍵。"
date_created: 2026-05-28
date_modified: 2026-05-28
type: source
tags: [game-theory, evolutionary-game, ipd, zero-determinant, discount-factor, research]
sources: []
original_url: "https://azm17.github.io/ZD_Discount/"
explored: false
confidence: medium
---

# Mamiya 2020: ZD 戦略を割引因子付き反復ゲームに拡張する数理ノート

## ソース情報

- **著者**: 間宮 安曇 (Azumi Mamiya)、静岡大学 大学院総合科学技術研究科 工学専攻 数理システム工学コース
- **形式**: 著者本人の Web 解説ノート (azm17.github.io/ZD_Discount/)
- **公開時期**: 2020年頃 (Mamiya & Ichinose 2020 bioRxiv 投稿に併走)
- **対象論文**: A. Mamiya and G. Ichinose, "Zero-determinant strategies under observation errors in repeated games", bioRxiv 2020.01.17.910190, 2020 (under review)
  - 元論文 DOI: 10.1101/2020.01.17.910190
- **元ファイル (Web Clipper)**: `raw/papers/Zero-determinant strategies in repeated game.md`
- **言語**: 日本語
- **形式**: 技術解説ノート (本人による証明展開、観測エラーは省略して割引因子のみに焦点)

## 主張の核

[[zero-determinant-strategy|ZD 戦略]] を **割引因子 (discount factor) δ ∈ (0, 1)** がある反復囚人のジレンマに拡張する。割引因子は「将来の利得を割り引いて現在価値で評価する」設定で、経済学・意思決定論で標準的な前提。Press & Dyson (2012) は δ = 1 (将来利得を割引なし) の単純化条件で ZD 戦略を導出していたが、本ノートは **δ < 1 でも ZD 戦略が同じ機械的手順で導けることを示す**。

### 著者自身の最重要主張 (本人の冒頭引用)

> 「この論文で，私が最も重要だと考えている結果は，今回説明するように，割引因子を仮定した繰り返しゲームにおいても， **利得の期待値を行列式という数式で記述できた** いうことです．このことによって，割引因子付繰り返しゲームでも，Press と Dyson らが示した ZD 戦略の導出ができるようになりました．」

つまり、**Press-Dyson の代数的トリック (行列式 = 0 を満たす p の特定) が、割引因子モデルでも構造的に同じ形で書ける** ことを示した点が核心。

## 数学的構造の骨格

### モデル

- 2人プレイヤー X, Y、各ラウンドで {C, D} を選択。利得行列 (R, S, T, P) は標準的な PD ペイオフ (T > R > P > S, 2R > T + S)。
- プレイヤー戦略は memory-one strategy: **p = (p_CC, p_CD, p_DC, p_DD; p_0)** (5要素、p_0 は初期協力確率)。
- ゲーム状態 v(t) = (v_CC(t), v_CD(t), v_DC(t), v_DD(t)) は4要素確率ベクトル。Markov 遷移は v(t+1) = v(t) M。
- 割引平均利得: **s_X = (1 − δ) Σ_{t=0}^∞ δ^t v(t) S_X^T**

### Press-Dyson 代数の δ 拡張

Press-Dyson は v が定常分布 v* に収束する条件で v* · f = D(p, q, f) という行列式表現を導いた。本ノートでは、**割引平均利得が定常分布に直接帰着しないが、別の行列式表現が成立する** ことを示す。具体的には、(1 − δ) Σ δ^t v(t) S_X^T 形式の有限和が、(I − δM) の逆行列を経由して別の代数構造に書き直せる。これにより、ZD 条件「α s_X + β s_Y + γ = 0」を q から独立に成立させる p の集合が、δ-依存の領域として代数的に特定される。

### Equalizer / Extortioner / Generous の δ-依存存在条件

割引因子 δ がある場合、ZD 戦略の特殊ケース (Equalizer、Extortioner、Generous) はそれぞれ存在条件が δ に依存する。本ノートで具体的な不等式条件が与えられている (式 18 で割引因子ありの ZD 戦略の閉形式が提示)。Ichinose & Masuda 2018 *J. Theor. Biol.* (Mamiya グループの前駆研究) と整合的。

## 既存知見への含意

### 経済学・行動経済学への接続

割引因子 δ は経済学 (Samuelson 1937 以降) と行動経済学 (hyperbolic discounting、Frederick et al. 2002) の中心概念。**ZD 戦略が δ < 1 でも機能することは、ZD 理論を経済学的応用 (寡占競争、長期契約、評判システム) に持ち込むための前提条件**。本ノートはその前提を満たした上での導出を提供する。

### Press-Dyson の頑健性証明

[[press-dyson-2012-zd-strategies|Press-Dyson 2012]] の結果は δ = 1 (将来利得を完全に重視) の前提に縛られていた。これは「現実離れしている」という批判の一つの根拠だった。本ノート (および Ichinose-Masuda 2018, Mamiya-Ichinose 2020) は **「ZD 戦略は δ = 1 という不自然な仮定なしでも機能する」** を示し、Press-Dyson の理論的射程を実用領域まで拡張した。

### 観測エラーとの統合可能性

Mamiya & Ichinose の本流論文 (2020 bioRxiv) は **割引因子 + 観測エラー** の両方を同時に扱う。本ノートは観測エラー部分を意図的に省略して割引因子だけに集中したもの。両者を統合した完全版の結論は、観測エラー単独 ([[mamiya-ichinose-2019-zd-observation-errors|Mamiya-Ichinose 2019]]) や割引因子単独の結果と整合的に拡張される。

## 関連する既存ページ

### ZD 戦略本体
- [[zero-determinant-strategy]] (本ノートを契機に discount factor 節を追加)
- [[press-dyson-2012-zd-strategies]] (原典、δ = 1 限定)
- [[mamiya-ichinose-2019-zd-observation-errors]] (姉妹論文、観測エラー単独)

### IPD 周辺
- [[iterated-prisoners-dilemma]]
- [[prisoners-dilemma]]
- [[memory-one-strategy]] (本ノートの設定)

### 本ノートから派生する新規 stub
- [[mamiya-azumi]] (entity、共通)
- [[ichinose-genki]] (entity、共通)
- [[discount-factor]] (concept)

### Motoki 研究案との接続
- [[motoki-2026-zd-trust-game-research-idea]] (信頼ゲームを ZD 経由で扱う際、割引因子は信頼の長期性とどう関係するかが論点)

## 評価と限界

### Strengths

- Press-Dyson の代数を **δ < 1 拡張する具体的手順を日本語で開示**。日本語コミュニティへの ZD 普及に大きく貢献。
- 著者自身が「最も重要だと考えている結果」を明示し、結論を読み手に明確に伝えている。
- 観測エラーを意図的に省略することで、割引因子の効果を分離して見せている。
- GitHub に Python アプリ (azm17/RPD) を公開しており、視覚的に Equalizer / Extortioner の動作を確認できる。

### Limitations

- **査読前ノート**: 著者自身が「研究ノートや卒論の内容をほぼそのまま載せているだけ」と明記。技術的記述には微小な誤りの可能性。正式版は元論文 (現状 bioRxiv) を参照。
- bioRxiv 2020 当時 "under review"。**現時点 (2026-05) で査読版がどこに掲載されたか要確認** (J. Theor. Biol. か別の数理生物学系ジャーナルか)。
- 観測エラーが省略されているため、本ノート単独では Mamiya-Ichinose の完全な貢献は見えない。

## Counter-arguments

- **「割引因子は単に Press-Dyson の代数を機械的にスケール変換しただけ」**: δ を入れても代数構造が同じなら、結果も自明に拡張されるだけで本質的な貢献ではない、という見方もありうる。反論: 著者自身が指摘するように、δ < 1 では v(t) が定常分布に帰着しないので、Press-Dyson の行列式トリックが直接は適用できない。**「δ ありでも行列式表現が成立する」を示すこと自体が技術的貢献**。
- **「δ < 1 の経済学的解釈と数理生物学的解釈は別物」**: 経済学では δ は時間選好を表すが、生物学では生存確率 (毎ラウンドで生き残る確率) を表す。同じ数式でも解釈は異なる。反論: 著者は数理を中立に展開しており、解釈は応用文脈に委ねている。これは妥当な姿勢。
- **「memory-one 制限が現実離れ」**: 人間プレイヤーは長期記憶を持つので memory-one 戦略は実用的でない。反論: Press-Dyson が示したように、X が memory-one ZD を取れば、Y がいかに長期記憶を持っても効果的には memory-one marginal に縮約される (「メモリーが短い方がルールを決める」)。memory-one での結果は実用的にも一般性を持つ。

## Data gaps

- Mamiya & Ichinose 2020 bioRxiv の本文を `raw/papers/` に未収録 (PDF が公開されているはず)。
- 2020 bioRxiv 以降、本論文が査読版でどこに掲載されたか確認未完。
- Ichinose & Masuda 2018 *J. Theor. Biol.* 438: 61-77 「Zero-determinant strategies in finitely repeated games」未収録。本ノートの前駆研究として要 INGEST。
- 割引因子モデルでの ZD 戦略の **進化的安定性** (population dynamics 下で生存するか) を扱う後続研究 (Govaert & Cao 2020 IEEE TAC 等) 未収録。
- 行動経済学・hyperbolic discounting と ZD 戦略の接続を扱う研究は (本 Wiki 範囲では) 確認できず。理論的ギャップ。

> [!info] 本ページの位置づけ
> 2026-05-28 INGEST。Active Research Threads「反復囚人のジレンマにおけるZD戦略の研究の最新動向」スレッドに追加。`zero-determinant-strategy.md` の Data gaps「割引因子下の ZD 戦略」(暗黙) を解消。本ノートは [[ichinose-2020-zd-discount-factor-qiita]] (同じ著者グループの Qiita 解説、より平易) と相補的に読むのが推奨される。
