---
title: "Ichinose, Mamiya, Miyagawa & Iwakura 2020: ゼロ行列式戦略のまとめ (静岡大学グループ包括解説)"
tldr: "静岡大学一ノ瀬研究室による包括的な日本語 ZD 戦略解説。著者は一ノ瀬元喜・間宮安曇・宮川大樹・岩倉謙心。Press-Dyson 2012 から自グループの3本の論文 (Ichinose-Masuda 2018, Mamiya-Ichinose 2019, Mamiya-Ichinose 2020) までを系統的に整理。Equalizer / Extortioner / Generous の視覚的解説、ZD の名前の由来 (行列式 = 0)、経済学コミュニティへの参入呼びかけを含む。日本語で ZD を理解する最良の入口。"
date_created: 2026-05-28
date_modified: 2026-05-28
type: source
tags: [game-theory, evolutionary-game, ipd, zero-determinant, discount-factor, observation-error, research, expository]
sources: []
original_url: "https://wwp.shizuoka.ac.jp/ichinose/zd-strategies-summary/"
explored: false
confidence: high
---

# Ichinose et al. 2020: ゼロ行列式戦略のまとめ

## ソース情報

- **著者**: 一ノ瀬 元喜 (Genki Ichinose), 間宮 安曇 (Azumi Mamiya), 宮川 大樹 (Hiroki Miyagawa), 岩倉 謙心 (Kenshin Iwakura)、静岡大学
- **形式**: 包括的 Web 解説 (一ノ瀬研究室公式サイト)
- **公開**: 2020年頃 (Mamiya-Ichinose 2020 bioRxiv 投稿に併走)
- **元ファイル (Web Clipper)**: `raw/articles/ゼロ行列式戦略（Zero-determinant strategies）のまとめ.md`
- **言語**: 日本語
- **形式**: 自グループの ZD 研究系譜を一望できる包括解説 (日本人研究者向け参入ガイド)

## 主張の核

本記事は単一の論文を要約するものではなく、**静岡大学一ノ瀬グループによる ZD 戦略研究の系譜全体を整理した包括解説**。以下を含む。

### 1. ZD 戦略の基礎

[[zero-determinant-strategy|ZD 戦略]] とは「反復ゲームにおいて、相手がどのような戦略をとっても、相手に線形の利得関係を強いることができる戦略」。視覚的には、相手の戦略をランダム生成しても利得平均が直線上に並ぶ。

### 2. Equalizer と Extortioner の詳細解説

- **[[equalizer-strategy|Equalizer]]**: 相手の利得をある固定値に強制する戦略。(T, R, P, S) = (1.5, 1, 0, -0.5) で p = (2/3, 1/3, 2/3, 1/3) は相手の期待利得を s_Y = 0.5 に固定。相手の利得を P ≤ s_Y ≤ R の任意の値に固定可能。**自分の利得は相手戦略に依存して変動 → 自分のコントロール能力を持つ**。
- **[[extortioner-strategy|Extortioner]]**: 「(P, P) を始点として傾きが 1 より大きい ZD 戦略」(本記事の定義)。具体例 p = (0.9, 0.65, 0.25, 0) で傾き 2。相手より必ず多く得る (引き分けは AllD 相手のみ)。さらに、**相手が「自分の利得最大化」を目指す限り、相手の最適応答は AllC に向かう (Extortioner は相手を協力に向かわせる副次性質を持つ)**。
- **[[generous-zd-strategy|Generous ZD]]**: 後述。

### 3. ZD の名前の由来 (本記事のクライマックス)

- Press-Dyson の最初の重要発見: **利得の期待値が行列式の形で表せる** (Press-Dyson 論文の式 9, 10、行列 D は式 7)。
- 第二の重要発見: 2人の利得の線形結合 α s_X + β s_Y + γ も行列式で書ける (式 11 右辺)。
- 第三の重要発見: **その行列式 = 0 を満たす戦略 p を、相手戦略 q から独立に選べる** (行列式の2列目と4列目を操作することで実現)。
- これが「ゼロ行列式戦略」の名前の由来。Equalizer や Extortioner は ZD のパラメータ空間の特殊点として位置づけられる。

### 4. 自グループの研究成果の系統的紹介

著者らの ZD 研究を順に紹介:

1. **Ichinose & Masuda 2018** *J. Theor. Biol.* 438: 61-77、**割引因子 δ < 1** でも ZD 戦略が存在。Equalizer / Extortioner / Generous の δ-依存存在条件を解析的に示し、線形利得関係を強いる戦略は ZD 戦略と無条件戦略のみであることも証明。ALife 2018 / ゲーム理論ワークショップ 2018 で発表。
2. **Mamiya & Ichinose 2019** *J. Theor. Biol.* 477: 63-76、**観測エラー** ありでも ZD 戦略が存在 (式 33 が観測エラー下の ZD 戦略の閉形式)。Equalizer は存在するがコントロール能力低下、**Extortioner は消失** (contingent extortion のみ存在)。CCS 2019 / ALife 2019 / 数理生物学会 2019 で発表。
3. **Mamiya & Ichinose 2020** bioRxiv、**割引因子 + 観測エラー** 同時 (式 26 が両者ありの ZD 戦略)。

### 5. Python ツール

間宮・宮川による **GUI-RPD-Discounting-Observation Errors** (https://github.com/azm17/RPD) で、ZD 戦略の利得分布を視覚的に確認できる Python アプリ。スライダーで p を変えると、線形利得関係が成立する様子を観察可能。

### 6. 経済学コミュニティへの呼びかけ

> 「経済学のゲーム理論の方々は，『均衡』という視点から分析を進められると私は理解しているのですが，その視点からすると『ゼロ行列式戦略』はあまりピンとこないということでしょうか．このまとめが経済学のゲーム理論の研究者の方々の目にも留まれば幸いです．」

**著者は明示的に経済学者の参入を歓迎している**。Motoki (経営学・社会心理学側) がこの分野に踏み込む際の心理的ハードルを下げる材料になる。

## 既存知見への含意

### ZD 理論の「現実条件下での頑健性」を体系化した日本人グループ

静岡大学一ノ瀬グループは、**Press-Dyson の δ = 1 + 完全観測の単純化条件を、δ < 1 と観測エラーの両方向に系統的に拡張した世界唯一のグループ** (現時点で確認できる範囲)。研究系譜は:

- δ = 1 + 完全観測 (Press-Dyson 2012, 原典)
- → δ < 1 + 完全観測 (Ichinose-Masuda 2018)
- → δ = 1 + 観測エラー (Mamiya-Ichinose 2019)
- → δ < 1 + 観測エラー (Mamiya-Ichinose 2020)

この系統的拡張は、ZD 理論を「数学的好奇心の対象」から「実用的応用可能な理論」に変える役割を果たしている。

### 日本語圏での ZD 理論の体系化

本記事は、日本語で書かれた ZD 戦略の体系的解説として最も包括的。日本人研究者が ZD に参入する際の最良の入口。著者ら自身が「日本でまとまっているサイトは今のところ他にはない」と認識。

### Motoki の研究との接続点

[[motoki-2026-zd-trust-game-research-idea]] (信頼ゲーム変換研究案) に対して、本記事は以下を提供:

- ZD の代数構造の直感的理解 (TT 戦略を ZD 族のパラメータ空間で位置付けるための基盤)
- Equalizer / Extortioner / Generous の境界と、相互関係 (TT 戦略がどこに位置するかの予想)
- 割引因子と観測エラーが ZD 戦略にどう影響するかの全パターン (TT 戦略の頑健性検証の枠組み)
- 共同研究の候補者: **一ノ瀬元喜 (静岡大)** が経済学・社会心理学側の研究者の参入を歓迎している (連絡先 ichinose.genki@shizuoka.ac.jp 明示)

## 関連する既存ページ

### ZD 戦略本体
- [[zero-determinant-strategy]] (本記事を契機に大幅追記。Equalizer / Extortioner / Generous 節、Ichinose group 系譜節を追加)
- [[press-dyson-2012-zd-strategies]] (原典)
- [[stewart-plotkin-2013-extortion-to-generosity]] (Generous の進化動学)

### Ichinose グループ系譜
- [[mamiya-ichinose-2019-zd-observation-errors]] (観測エラー単独)
- [[mamiya-2020-zd-discount-factor-note]] (割引因子のみ、間宮著)
- [[ichinose-2020-zd-discount-factor-qiita]] (割引因子のみ、Qiita 版)

### 本記事から派生する新規 stub
- [[ichinose-genki]] (entity、静岡大、グループリーダー)
- [[mamiya-azumi]] (entity、静岡大)
- [[miyagawa-hiroki]] (entity、静岡大、Python ツール開発)
- [[iwakura-kenshin]] (entity、静岡大)
- [[masuda-naoki]] (entity、SUNY Buffalo、Ichinose-Masuda 2018 共著)
- [[equalizer-strategy]] (concept)
- [[extortioner-strategy]] (concept)
- [[generous-zd-strategy]] (concept)
- [[discount-factor]] (concept)
- [[observation-error]] (concept)
- [[memory-one-strategy]] (concept)
- [[unconditional-strategy]] (concept、AllC、AllD、RAND を含む)

### Motoki 研究案
- [[motoki-2026-zd-trust-game-research-idea]] (信頼ゲーム変換研究案。本記事の Generous ZD と TT 戦略の関係特定に直接関連)
- [[motoki-2026-axelrod-ai-pd-tournament-research-idea]] (LLM トーナメント。Python ツール azm17/RPD を予備実験に応用可能)

## 評価と限界

### Strengths

- **日本語で書かれた ZD 戦略解説として最も包括的**。Press-Dyson 原典から自グループの最新研究までを一望できる。
- 視覚資料 (利得分布図、Equalizer / Extortioner / WSLS の比較図) が豊富で、抽象的な代数を直感に落とし込める。
- 自グループの研究系譜が明確に整理されており、論文間の関係が一目で分かる。
- Python ツールへのリンクで、読者が手を動かして検証可能。
- **経済学・社会心理学コミュニティへのアウトリーチが明示的**。共同研究の窓口が開いている。
- Motoki の研究計画とのフィット度が極めて高い: 研究者個人 (一ノ瀬) が経済学・社会心理学側の参入を welcome している。

### Limitations

- 一般向け解説のため、技術的な代数操作の詳細は省略されている (元論文を参照する必要あり)。
- 2020 年時点でのまとめ。**Cheng & Li 2024 (STP + N 人 ZD 拡張)、Ueda & Tanaka 2020 (PLoS One)、Ueda 2022 (J. Phys. Soc. Japan) など直近の発展は含まれていない**。
- Stewart-Plotkin (2013) の Generous ZD の詳細解説は本記事では省略されている (「重要な戦略ですが、ここでは詳述しない」)。
- N 人ゲーム拡張 (Hilbe et al. 2014 PNAS, Cheng & Li 2024 等) には触れていない。

## Counter-arguments

- **「Web 解説は学術引用に不適切」**: 本記事は査読プロセスを経ていない。反論: 本記事は「自グループの論文への招待状」として位置付けるべきで、引用は元論文 (Ichinose-Masuda 2018 *JTB*、Mamiya-Ichinose 2019 *JTB*、Mamiya-Ichinose 2020 bioRxiv) に対して行う。本記事自体は理解促進の補助資料 + 共同研究の窓口。
- **「ZD 戦略の経済学的意義はまだ実証されていない」**: 著者が「経済学者に参入してほしい」と書くのは、逆に言えば現時点で経済学への影響が薄いことを示唆する。反論: それこそが研究機会。経済学・行動経済学・社会心理学側からの ZD 適用は未開拓領域で、Motoki の参入余地が大きい。
- **「日本人研究者グループだから日本人読者向けに書いただけ」**: 本記事の影響範囲は日本語圏に限定。反論: 著者らの元論文 (J. Theor. Biol. 等) は英語で世界的に読まれている。本記事は補助資料として、日本語圏の参入を促す役割を意図して書かれている。

## Data gaps

- 元の Web ページの URL (https://wwp.shizuoka.ac.jp/ichinose/) で本記事の正確なパスを確認していない。original_url がプレースホルダの可能性あり。
- Stewart-Plotkin (2013) の Generous ZD の詳細を本 Wiki に未収録。`zero-determinant-strategy.md` に概要はあるが、Generous の代数的定義の独立ページ ([[generous-zd-strategy]]) は要作成。
- Ichinose & Masuda 2018 *J. Theor. Biol.* 438: 61-77 の本文 PDF を `raw/papers/` に未収録。INGEST 優先度高。
- 本グループの Python ツール azm17/RPD を Motoki がローカルで動かした記録なし。インストールと実行ログを `wiki/sops/` に書き留める価値あり (LLM トーナメント研究案の前段)。
- 一ノ瀬元喜と Motoki の研究分野 (社会的ジレンマ、信頼研究) の接点を明示する synthesis ページ未作成。共同研究を真剣に検討するなら、両者の研究背景・志向の擦り合わせメモが必要。
- 本記事末尾の連絡先 (ichinose.genki@shizuoka.ac.jp) への Motoki からの初回コンタクトメール案を `wiki/outputs/` に下書きすることが、本記事の最も具体的な「次の一手」。

> [!info] 本ページの位置づけ
> 2026-05-28 INGEST。Active Research Threads「反復囚人のジレンマにおけるZD戦略の研究の最新動向」スレッドの中核ノード。`zero-determinant-strategy.md` の Data gaps を多角的に解消する。本記事は日本語で ZD を理解する最良の入口であり、同時に **一ノ瀬グループとの共同研究の窓口** でもある。次の一手は (1) 一ノ瀬研究室への初回コンタクト下書きを `wiki/outputs/` に起草、(2) Ichinose-Masuda 2018 *JTB* の PDF を Sunway 図書館経由で取得、(3) 一ノ瀬研究室の Python ツール (azm17/RPD) を Motoki のローカル環境にインストールしてテスト。
