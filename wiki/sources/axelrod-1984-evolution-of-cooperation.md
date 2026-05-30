---
title: "Axelrod (1984): The Evolution of Cooperation"
tldr: "[[axelrod-robert|Robert Axelrod]] の古典 *The Evolution of Cooperation* (1984, Basic Books / 2006 reprint, Perseus Books)。2 回のコンピュータ・トーナメントを通じて、反復囚人のジレンマで [[rapoport-anatol|Anatol Rapoport]] 提出の Tit-for-Tat (TFT) 戦略が最高成績を収めることを示した。成功する戦略の 4 特性 (nice / retaliating / forgiving / clear)、第一次世界大戦の塹壕戦における自然発生的協力 (Live-and-let-live system)、William D. Hamilton との共著章による生物進化への適用などを通じて、協力進化研究の現代的基盤を確立した。[[motoki-2026-axelrod-ai-pd-tournament-research-idea|Motoki の Axelrod AI シミュレーション研究案]] の核心一次資料。"
date_created: 2026-05-23
date_modified: 2026-05-23
type: source
tags: [research, game-theory, evolutionary-game, cooperation, prisoners-dilemma, classic-text]
sources: []
explored: false
confidence: high
---

# Axelrod (1984): The Evolution of Cooperation

## 書誌情報

- **著者**: Robert Axelrod (University of Michigan、政治学者)
- **原書**: *The Evolution of Cooperation*. New York: Basic Books, 1984.
- **本Wiki 取り込み版**: 2006 reprint (Perseus Books)。原書 1984 と内容は同一。著者前書きの追加が新版にはある可能性。
- **共著章**: Ch. 5 は William D. Hamilton (Oxford 大、進化生物学) との共同論文 (Axelrod & Hamilton 1981 *Science* の拡張版)
- **書評抜粋**: Lewis Thomas (SUNY Stony Brook), James L. Gould & Carol Grant Gould (*The Sciences*), Daniel Kornstein (*Wall Street Journal*) など多数が好意的書評

## 全体構造 (5部 + 7章)

| Part | Ch | タイトル | 主題 |
|------|----|----------|------|
| I | 1 | The Problem of Cooperation | 反復囚人のジレンマ ([[iterated-prisoners-dilemma|Iterated PD]]) の理論的提示 |
| II | 2 | The Success of TIT FOR TAT in Computer Tournaments | **2 回のコンピュータ選手権の結果**。本書の実証的中核 |
| II | 3 | The Chronology of Cooperation | 協力の発生・維持・崩壊の時系列分析 |
| III | 4 | The Live-and-Let-Live System in Trench Warfare in WW1 | 第一次世界大戦塹壕戦における自然発生的協力 |
| III | 5 | The Evolution of Cooperation in Biological Systems (with W.D. Hamilton) | 進化生物学への適用、kin selection と reciprocal altruism |
| IV | 6 | How to Choose Effectively | プレイヤー向け実践指針 |
| IV | 7 | How to Promote Cooperation | 制度設計者向け指針 |
| V | (8) | The Robustness of Cooperation | 結論 |

## コンピュータ・トーナメント (Ch. 2)

### 第1回トーナメント (1980)

- **参加**: ゲーム理論専門家を中心に 14 戦略 + ALLD ベンチマーク
- **設計**: 200 ラウンドの反復囚人のジレンマで総当たり戦
- **優勝**: [[rapoport-anatol|Anatol Rapoport]] (University of Toronto) 提出の **Tit-for-Tat (TFT)** 戦略
  - 「初手で協力、以後は相手の前手をそのまま返す」のみ
  - 最もシンプルな戦略でありながら全 14 戦略中で最高得点
- **発表**: *Journal of Conflict Resolution* (1980)

### 第2回トーナメント

- **参加**: 第1回結果を公表した上で改良戦略を募集 → 62 戦略が集まる
- **多くの戦略が「TFT に勝つ」ことを目的に設計された** が、依然として TFT が再優勝
- **再度 Rapoport が提出した同じ TFT** が最高成績

## 成功する戦略の 4 特性

Axelrod が tournament 結果から抽出した、成功する戦略の必要条件:

1. **Nice (善良である)**: 先に裏切らない (= initiation of defection をしない)
   - Top 8 戦略すべてが nice。Tournament avg 472-504 vs 非 nice の上位 < 472。
2. **Retaliating (報復する)**: 相手の defection に対して即座に応報する
   - Pure cooperation (ALLC) は exploit され続ける。Retaliating 無き nice は脆弱。
3. **Forgiving (寛容である)**: 報復後は協力に戻る (grudge を持ち続けない)
   - 一度のミス・ノイズで関係を破壊する戦略は echo of defection で総合得点を下げる。
4. **Clear (明瞭である)**: 自分の戦略が相手に予測可能である
   - 相手が learn して cooperate に来やすい。Random / 複雑な戦略は exploit のターゲットになる。

TFT はこの 4 性質を最小コードで体現している。

## 第一次世界大戦塹壕戦の事例 (Ch. 4)

協力理論の現実世界での自然実験として、1914-18 年の西部戦線塹壕戦における **Live-and-let-live system** を分析:

- 両軍の前線部隊は、戦略目標が低い区間で「お互いに本気で攻撃しない」暗黙の協定を発達させた。
- 食事時に砲撃しない、ライフル射撃を明らかに外す、定時に交代する等の慣行が観察される (Ashworth 1980)。
- 司令部はこれを抑圧しようとしたが、tour rotation と offensive operation で強制的に協力構造を破壊する必要があった。
- **理論的含意**: 反復・継続的相互作用があれば、敵対関係においても協力が emerge する。

## 生物進化への適用 (Ch. 5, with Hamilton)

- [[bowles-gintis-2011-cooperative-species-preface|Bowles & Gintis 2011]] が後に拡張する系譜の出発点。
- Reciprocal altruism (Trivers 1971) を game-theoretic に定式化。
- Kin selection 不要の「友情・先見性なしの協力」が、十分な w (discount parameter) があれば evolutionary stable strategy (ESS) になる。
- 影響: 進化生物学・行動生態学・霊長類学に広範な影響。

## 含意 (Ch. 6-7)

### プレイヤー向け

- Nice / retaliating / forgiving / clear を意識せよ。
- 相手の前手だけを見れば良い (TFT の minimalism)。
- 長期関係 (高 w) ほど協力が optimal。

### 制度設計者向け

- 相互作用の **永続性** (continuity) を保証する制度を作る。
- **観察可能性** (transparency) を高める (相手の前手が見える)。
- 報酬構造を変えて defection を不合理化する (これは Yamagishi 1986 [[yamagishi-1986-structural-goal-expectation]] の structural change と接続)。

## 本Wiki での文脈

### Motoki の研究系譜での位置

- **[[yamagishi-toshio|Yamagishi 信頼理論]]の理論的下敷き**: Yamagishi (2011) [[yamagishi-2011-trust-evolutionary-game]] は Axelrod TFT を assurance game の文脈で再解釈。
- **[[motoki-2026-axelrod-ai-pd-tournament-research-idea|Motoki の Axelrod AI シミュレーション研究案]]の核心一次資料**: Motoki の研究案は本書の 14 戦略 + 62 戦略のトーナメントを LLM agent ベースで再現することを構想。本ページが研究実装の baseline 定義。
- **[[rapoport-anatol]] の歴史的位置**: 本書を通じて Rapoport の TFT が世界的に普及。

### 関連既存ページ

- [[axelrod-robert]] (entity)、[[rapoport-anatol]] (entity)
- [[prisoners-dilemma]] (concept)
- [[yamagishi-2011-trust-evolutionary-game]] (Yamagishi の応用書)
- [[yamagishi-cook-1993-generalized-exchange]] (N-person 拡張への系譜)
- [[bowles-gintis-2011-cooperative-species-preface]] (進化生物学への深化)
- [[nowak-martin]], [[sigmund-karl]] (Axelrod 系列の進化シミュレーション継承者)
- [[hayashi-yamagishi-1998-selective-play]] (selective play paradigm — Axelrod tournament の Out-For-Tat 戦略を発見した日本の継承研究)

## Concepts & Entities Mentioned

**Entities (新規)**: [[hamilton-william]] (William D. Hamilton、進化生物学者)
**Entities (既存)**: [[axelrod-robert]], [[rapoport-anatol]], [[motoki-watabe]] (研究系譜)
**Concepts (新規)**: [[tit-for-tat]], [[iterated-prisoners-dilemma]], [[reciprocal-altruism]] (Trivers 1971 経由)
**Concepts (既存)**: [[prisoners-dilemma]], [[social-dilemma]], [[evolution-of-cooperation]] (stub のはず、要確認)、[[selective-play-paradigm]]

## Counter-arguments

- **Tournament 設計の人為性**: 14 戦略 / 62 戦略は研究者が *書いた* もので、生態学的に妥当な戦略分布を反映していない。実際の生物進化や人間社会で立ち上がる戦略空間とは異なる可能性。
- **TFT の脆弱性**: ノイズ (誤って defect として認識) があると TFT 同士は echo of defection で得点を下げる。後続研究 (Nowak & Sigmund 1992 *Nature* "Tit for Tat in Heterogeneous Populations") では Generous Tit-for-Tat (GTFT) や Win-Stay Lose-Shift (Pavlov) が TFT を凌駕することが示された。本書はこの後続発展を扱わない。
- **2 人ゲームの限界**: 反復囚人のジレンマは 2 人ゲーム。実社会の社会的ジレンマは N 人 ([[n-person-prisoners-dilemma]], public goods dilemma) で構造的に異なる。Yamagishi-Cook 1993 [[yamagishi-cook-1993-generalized-exchange]] や Ostrom 系列が指摘するように、N 人化すると協力誘発の機構が大きく変わる。
- **動機の単純化**: 戦略を「協力 / 裏切り」の 2 値選択に還元しすぎ。実世界では信頼の度合、コミットメントの強度、伝達される感情シグナル ([[schug-2010-emotional-expressivity-cooperation]]) など連続変数が支配的。
- **政治・歴史への含意の過剰一般化**: Ch. 4 の塹壕戦事例は印象的だが、Ashworth (1980) 原典の歴史的解釈とも乖離する側面あり (戦略目標の差、ローテーション制度、補給線、士官団の役割等を簡略化)。

## Data gaps

- **本書取り込み版は 2006 reprint**: 1984 原書との内容差分 (新しい preface 等) は未確認。原書版を別途取り込む必要があるかは要判断。
- **14 戦略 + 62 戦略の正確なコード**: 本書の Appendix に擬似コードがあるはずだが、本Wiki に未抽出。Motoki の Axelrod AI 研究案実装のために必要。
- **後続研究との接続**: Nowak & Sigmund 系列、Imhof, Fudenberg & Nowak (2007) の Win-Stay Lose-Shift 拡張、Press & Dyson (2012) の Zero-Determinant 戦略 (TFT 系を支配できる戦略) などは本書発刊後の進展で、Motoki の現代的研究案にとって critical。
- **Hamilton と Axelrod の共著の経緯**: Ch. 5 共著は Axelrod & Hamilton (1981) *Science* の拡張だが、両者の研究交流の経緯は本Wiki に未収録。
- **日本の Yamagishi 系列への受容**: Yamagishi (1981) [[yamagishi-1981-path-analytic-integration]] 時点では Axelrod 未引用、Yamagishi (1986) [[yamagishi-1986-structural-goal-expectation]] で本格的引用開始の系譜整理が未着手。
