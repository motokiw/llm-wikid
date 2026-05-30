---
title: "Motoki 2026: ZD 戦略を信頼ゲーム変換に拡張する研究案"
tldr: "Motoki の研究アイデア (2026-05-26、5/21 旧版を上書き)。Press & Dyson (2012) の ZD 戦略が反復囚人のジレンマを最後通牒ゲームに変換することの拡張として、IPD を信頼ゲームに変換する戦略の存在を数学的に示し、ZD 戦略族との関係を探る。Yamagishi emancipation theory of trust の数学的フォーマライズと、LLM 群でのトーナメント実証を派生研究として持つ。"
date_created: 2026-05-26
date_modified: 2026-05-26
type: source
tags: [research, game-theory, evolutionary-game, zero-determinant, trust-game, prisoners-dilemma, ai, llm, mathematical-modeling]
sources: []
explored: false
confidence: medium
---

# Motoki 2026: ZD 戦略を信頼ゲーム変換に拡張する研究案

## ソース情報

- **作者**: Motoki Watabe (自作アイデアメモ)
- **作成日**: 2026-05-26 (5/21 の Axelrod LLM 研究案からスコープ変更)
- **言語**: 日本語
- **元ファイル**: `raw/ideas/motoki-2026-zd-trust-game-research-idea.md` (Vault 内 raw) / `MotokiOps/08 - ARCHIVE/RESEACH-2026-5-26.txt` (QUEUE 由来)
- **形式**: 4行アイデアノート + 経緯メモ
- **先行アイデア**: [[motoki-2026-axelrod-ai-pd-tournament-research-idea]] (5/21 版、本案にスコープ吸収)

## 原文 (引用)

> アクセルロッドの囚人のジレンマ選手権をAIでシミュレートする研究をしてみたいと思っていたが、少しスコープを変えたい。
> 反復囚人のジレンマにおけるZD戦略はある条件のもとで、ゲームを最後通牒ゲームに変換します。
> 同様にこの反復囚人のジレンマで、ある戦略が、ゲームを信頼ゲームに変換することを数学的に示し、
> それとZD戦略との関係を探る研究をしたい

## 研究の核

「**1人の戦略選択がゲームの相互作用構造そのものを別のゲームに変換する**」という Press & Dyson (2012) の発見の射程を、Ultimatum Game から Trust Game に拡張する。

具体的には3つの問いに答える:

1. **存在問題**: IPD において、相手の最適応答が信頼ゲームの第2プレイヤーの最適応答と同型になるような戦略 (本案では仮に **TT 戦略 = Trust-Transforming strategy** と呼ぶ) は存在するか?
2. **同定問題**: 存在するなら、その戦略は ZD 戦略族のパラメータ空間でどう特徴づけられるか?
3. **進化問題**: TT 戦略が他の戦略 (TFT、ZD-extortion、ZD-generous、AllD、AllC) と総当たり対戦したとき、どのような条件で進化的に安定 (ESS) になるか?

## 理論的背景

### Press & Dyson (2012) の核心

[[prisoners-dilemma|反復囚人のジレンマ]] において、プレイヤー X の混合戦略を 4-tuple **p = (p_CC, p_CD, p_DC, p_DD)** で書く (前ラウンドの結果に対する C 選択確率)。Press & Dyson は、X が以下を満たすパラメータを選ぶと、相手 Y の長期利得 s_Y を X の長期利得 s_X の **線形関数として固定** できることを示した:

$$
\alpha s_X + \beta s_Y + \gamma = 0
$$

これは **Zero-Determinant strategy** と呼ばれる。特に α > 0, β < 0 の組み合わせ (**extortion ZD**) では、X が自分の取り分を増やすほど Y の取り分が比例的に増えるが、Y の最適応答は「協力するか永続的 defect で AllD に堕ちるか」の二者択一になり、これは Ultimatum Game の構造と同型。

### Berg-Dickhaut-McCabe (1995) 信頼ゲームの核心

[[trust-game|信頼ゲーム]] は二段階。第1プレイヤー (Sender, S) が手元の元手 e から x を送り、k 倍 (典型 k=3) に増幅して相手 (Receiver, R) の手元に渡る。R は受け取った kx の一部 y を S に返す。S の利得 = e - x + y、R の利得 = kx - y。鍵となる構造的性質は **(a) S の利得は R の善意の選択 (y) に完全依存、(b) R には punitive option が無い (y を低くするのは「裏切り」だが、その自然な「reciprocate しない」選択でも S は損する側、(c) S の戦略空間は連続 (x ∈ [0, e]) で、IPD の {C, D} 二択より広い**。

### 数学的予想

TT 戦略を構成するには、ZD 戦略のパラメータ空間 (p_CC, p_CD, p_DC, p_DD) に、以下の条件を強制すれば良いと予想:

- 自分の利得が **相手の協力率に対して線形・単調増加**
- ただし相手が defect しても **自分は punitive な反応をしない** (= p_CD と p_CC の差が小さい)
- **相手の punitive 行動は自分の利得を下げない** (= p_DC が高い)

この3条件はおそらく ZD のパラメータ多様体の **境界、もしくは外側** に位置する。検証は Press-Dyson の証明手順を Trust Game の payoff matrix で再走させて確認可能。

## 研究設計のドラフト

### Phase 1 — 数学パート (主、6ヶ月)

Press & Dyson (2012) の証明 (PNAS supplementary materials、特に式 4-7) を読解し、Trust Game payoff 構造に置き換えて再走させる。Output:

1. TT 戦略の存在/非存在の証明
2. 存在する場合の閉形式パラメータ表現
3. ZD 戦略族との関係 (同一クラスか、disjoint か、partial overlap か)

候補ジャーナル: *PNAS* (Press & Dyson 1st outlet), *Journal of Theoretical Biology*, *Games and Economic Behavior*。

### Phase 2 — 理論社会心理学との接続 (副、3ヶ月)

TT 戦略を、Yamagishi の emancipation theory of trust とどう接続するか。仮説: **TT 戦略を採用するプレイヤーは、相手にとって「機会費用が高いコミットメントから自由になっても損しない」状態を構造的に作り出す**。これは emancipation theory の数学的フォーマライズの第一歩。

候補ジャーナル: *Journal of Mathematical Psychology*, *Rationality and Society*, *Behavioral and Brain Sciences* (target article として)。

### Phase 3 — LLM 実証 (派生、9ヶ月)

[[motoki-2026-axelrod-ai-pd-tournament-research-idea]] と統合。TT 戦略を実装した LLM エージェント vs ZD-extortion、TFT、AllC、AllD、Free-form LLM の総当たり戦。観察項目:

- TT 戦略は他 LLM の協力率を上げるか
- TT 戦略の自然言語ログに「信頼語彙」(trust, faith, vulnerability, expose) が頻出するか
- ZD-extortion との対決で TT 戦略は搾取されるか共存するか

候補ジャーナル: *Nature Human Behaviour*, *PNAS Nexus*, *Cognitive Science*。

## 関連する既存ページ

### 中心 synthesis (2026-05-26 セッションで生成、2026-05-28 拡張)
- [[zd-spectrum-as-yamagishi-axis]] - **本研究の理論的中心仮説**。ZD 戦略族のパラメータ空間が Yamagishi の assurance-trust 連続体と数学的に等価という仮説。2026-05-28 に EIOC 拡張アイディアを追加

### 新規 concept (2026-05-26 セッションで生成)
- [[tt-strategy]] - Trust-Transforming strategy、本研究の核心概念
- [[punitive-option]] - Press-Dyson 分析の隠れた前提条件、PD/UG には存在し TG には不存在
- [[sdiug]] - Symmetric Discrete Iterated UG、ZD 適用可能な反復 UG
- [[sditg]] - Symmetric Discrete Iterated TG、ZD 適用可能な反復 TG

### 新規 concept (2026-05-28 セッションで生成、研究の potential breakthrough)
- [[eioc]] - **Extended IPD with Opportunity Cost**。stake 選択を追加した16状態拡張 IPD。「TT 戦略は標準 IPD には存在しないが EIOC には存在する」という存在定理が期待できる構造

### 古典理論
- [[axelrod-robert]] (1980/1984 トーナメント)
- [[prisoners-dilemma]] (ゲーム本体)
- [[yamagishi-2011-trust-evolutionary-game]] (Axelrod を Yamagishi 信頼理論で再解釈)

### 既存 concept (本案で参照)
- [[zero-determinant-strategy]] (Press & Dyson 2012 由来の戦略族)
- [[trust-game]] (Berg-Dickhaut-McCabe 1995 由来のゲーム)

### 信頼研究との接続
- [[trust]] / [[assurance]] (Yamagishi 概念分離)
- [[emancipation-theory-of-trust]] (Yamagishi 中核理論。TT 戦略の数学的解釈と接続予想)
- [[trust-for-intention]] / [[trust-for-competence]]
- [[general-trust]] (Yamagishi 日米比較。LLM 比較に応用可能性)
- [[commitment-relationships]] (TT 戦略が emancipation する対象)

### 協力進化との接続
- [[bowles-gintis-2011-cooperative-species-preface]] (multi-level selection)
- [[shinada-yamagishi-2007-punishment-cooperation]] (罰の協力促進効果。TT 戦略は punitive 反応を構造的に無効化する点で対比)
- [[yamagishi-1986-structural-goal-expectation]] (sanctioning 構造論)
- [[strong-reciprocity]] (TT 戦略は strong reciprocity の対極にある協力構造の可能性)

### Motoki 自身の関連研究
- [[motoki-2026-axelrod-ai-pd-tournament-research-idea]] (本案の旧版、5/21 投入、5/26 スコープ吸収)
- [[motoki-2026-trust-leadership-decks]] (信頼概念の実務リーダー向け解釈)

### AI / LLM ツール
- [[claude-code]] / [[codex]] (実装候補)

## 主要文献 (要 INGEST)

1. **Press, W. H., & Dyson, F. J. (2012)**. Iterated Prisoner's Dilemma contains strategies that dominate any evolutionary opponent. *PNAS* **109**(26), 10409-10413. — ZD 戦略の発見論文 (**最優先 INGEST**)
2. **Berg, J., Dickhaut, J., & McCabe, K. (1995)**. Trust, reciprocity, and social history. *Games and Economic Behavior* **10**(1), 122-142. — 信頼ゲームの実験プロトコル原典
3. **Stewart, A. J., & Plotkin, J. B. (2013)**. From extortion to generosity, evolution in the Iterated Prisoner's Dilemma. *PNAS* **110**(38), 15348-15353. — ZD 戦略の進化動学
4. **Hilbe, C., Nowak, M. A., & Sigmund, K. (2013)**. Evolution of extortion in iterated prisoner's dilemma games. *PNAS* **110**(17), 6913-6918.
5. **Hilbe, C., Wu, B., Traulsen, A., & Nowak, M. A. (2014)**. Cooperation and control in multiplayer social dilemmas. *PNAS* **111**(46), 16425-16430.
6. **Akin, E. (2015)**. What you gotta know to play good in the Iterated Prisoner's Dilemma. *Games* **6**(3), 175-190. — ZD 戦略の数学的 characterization
7. **(LLM 実証パート)** Akata et al. (2023) *PNAS Nexus*, Park et al. (2023) UIST など (5/21 案の文献マップ流用)

## Counter-arguments

- **「TT 戦略は単に Generous ZD の言い換えではないか」**: Stewart & Plotkin (2013) の Generous ZD は協力的なサブクラスとして既に同定されている。本案の TT 戦略がそれと数学的に同一だった場合、本案の新規性は失われる。反論: Generous ZD は「双方協力率を高める」性質を持つが、Trust Game の「第1プレイヤーの脆弱性 + 第2プレイヤーの非懲罰性」という非対称構造を担保しているかは別問題。証明前に断定できないが、おそらく Generous ZD のサブクラスではあるが proper subset であろう、というのが現時点の予想。
- **「IPD と Trust Game は戦略空間の濃度が違うので変換不能」**: IPD は {C, D} の離散2択、Trust Game は連続戦略空間 ([0, e] の x、[0, kx] の y)。表面的には「IPD → Trust Game 変換」は ill-defined に見える。反論: ここでの「変換」は戦略空間の同型ではなく、**長期利得の関係構造の同型**を指す。Press-Dyson が UG への変換と呼んでいるものも、IPD と UG の戦略空間自体は同型でないことに注意。
- **「ZD 戦略の現実的意義への批判」**: ZD 戦略は理論上強力だが、現実のヒトはこれを採用しない/できない (Hilbe et al. 2014 等で実証)。「TT 戦略の数学的存在」を示しても、それが応用上意味を持つかは別問題。反論: 数学的フォーマライズは「実装可能性」とは別の理論的価値を持つ。山岸の emancipation theory の数学的根拠を与えるなら、それ自体で意義がある。
- **「学際的すぎて誰のホームグラウンドでもない」**: 数理ゲーム理論者、進化生物学者、社会心理学者、AI研究者のいずれにとっても「自分の本流からズレた領域」になりやすく、査読・引用が伸びないリスク。反論: 学際領域は確かに不利だが、Motoki の信頼研究歴 + LLM 実証パートを持つ強みは他に類を見ない。共著者を数理側から1名確保すれば、各方面で読まれる構造を作れる。

## Data gaps

- Press & Dyson (2012) の supplementary materials を未確認 (本Wiki の `raw/papers/` に未収録、INGEST 最優先)
- Stewart & Plotkin (2013) の Generous ZD の正確な数学的定義を未確認 (本案の TT 戦略との関係特定の前提)
- Hilbe et al. 系列 (2013-2015、計5本程度) 未収集
- Akin (2015) の ZD characterization 未収集
- Trust Game の最新理論研究 (2020-2025) のサーベイ未実施
- 数学側の共著候補リスト未作成 (Sunway 数理サイエンス学部 / 日本国内 / マレーシア国内の応用数学者)
- 本研究計画を投稿する preprint server の選定未定 (arXiv `q-bio.PE` / `cs.GT` / `math.OC` のいずれか)
- 倫理審査の必要性未確認 (数学パートは不要、LLM 実証パートでは IRB 要否を要確認)
- 6ヶ月中間ゴールの具体的 KPI 未設定 (proof of concept ノートの形式、長さ、対象読者)

---

> [!info] 本ページの位置づけ
> 2026-05-26 に MotokiOps Vault の QUEUE 経由で Motoki がスコープ変更を投入。raw idea は [[motoki-2026-zd-trust-game-research-idea]] (raw/ideas/) に転記済み、本ページは source として要約・展開した版。CLAUDE.md の Active Research Threads「山岸 trust theory の現代的拡張」直下のスレッドに追加予定。次の一手は Press & Dyson (2012) の PDF 取り寄せと精読。
