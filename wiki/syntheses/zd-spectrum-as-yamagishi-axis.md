---
title: "ZD spectrum as Yamagishi axis: assurance-trust 連続体の数学的フォーマライズ仮説"
tldr: "2026-05-26 セッションの理論的到達点。ZD 戦略族 (Press-Dyson 2012) のパラメータ空間が、Yamagishi の assurance ↔ trust 連続体と数学的に対応するという中心仮説。Extortion (UG 化) → TFT (対称協力) → Generous (寛容) → TT 戦略仮説 (TG 化) という連続体上で、emancipation theory の数学的フォーマライズが可能性として浮上。"
date_created: 2026-05-26
date_modified: 2026-05-26
type: synthesis
tags: [research, game-theory, trust, assurance, zero-determinant, prisoners-dilemma, ultimatum-game, trust-game, mathematical-modeling]
sources: ["[[motoki-2026-zd-trust-game-research-idea]]", "[[press-dyson-2012-zd-strategies]]", "[[stewart-plotkin-2013-extortion-to-generosity]]", "[[yamagishi-2011-trust-evolutionary-game]]"]
explored: false
confidence: medium
---

# ZD spectrum as Yamagishi axis: assurance-trust 連続体の数学的フォーマライズ仮説

## 中心仮説 (1行)

**ZD 戦略族 ([[press-dyson-2012-zd-strategies|Press-Dyson 2012]]) のパラメータ空間 ($\alpha:\beta$ 比 + $\gamma$ の2次元) は、[[yamagishi-2011-trust-evolutionary-game|Yamagishi]] の [[assurance|assurance]] ↔ [[trust|trust]] 連続体と数学的に等価である**。

これが正しければ、Yamagishi が40年来構築してきた [[emancipation-theory-of-trust|emancipation theory of trust]] が、数理ゲーム理論の言葉で完全にフォーマライズされる。

---

## 1. ZD 戦略族の構造

Press-Dyson の同一性: X の memory-1 戦略 $\mathbf{p}$ が以下を満たすとき、ZD 戦略となる。

$$\alpha \mathbf{S}_X + \beta \mathbf{S}_Y + \gamma \mathbf{1} = \kappa \tilde{\mathbf{p}}$$

ここで $\tilde{\mathbf{p}} = (p_1 - 1, p_2 - 1, p_3, p_4)$ は $\mathbf{q}$ 非依存ベクトル。これにより X は $\mathbf{q}$ の値に関わらず線形拘束 $\alpha s_X + \beta s_Y + \gamma = 0$ を強制可能。

パラメータ ($\alpha:\beta$ の比、$\gamma$) は2自由度を持ち、これが ZD 戦略族の2次元パラメータ空間を構成する。

## 2. ZD-spectrum: 4つの特徴的配置

| 配置 | パラメータ | 拘束線 | 配置の意味 |
|------|-----------|--------|----------|
| **Extortion ZD** | $\alpha > 0$、$\beta = -\chi\alpha$ ($\chi > 1$)、$\gamma$ で $(P,P)$ 通る | $s_X - P = \chi(s_Y - P)$、傾き $\chi > 1$ | X が assurance 利益を独占。Y は acquiesce か punitive かの二択 → **PD → UG 化** |
| **TFT** | $\alpha > 0$、$\beta = -\alpha$、$\gamma = 0$ | $s_X = s_Y$ (対角線) | assurance 利益を X と Y で均等分配。**対称的相互抑止** |
| **Generous ZD** | $\chi < 1$ または $p_4 > 0$ | $(P, P)$ をずれる、Y 側に傾く | X が punitive option を弱める。**Y への寛容** |
| **TT 戦略 (仮説)** | $p_4 = 1$ (punitive 完全放棄) | (存在すれば) punitive 線から外れる | assurance 利益そのものを放棄。**PD → TG 化を目指す** |

## 3. Yamagishi 軸との対応

| Yamagishi の概念 | 数学的等価物 (ZD-spectrum 上の位置) |
|------------------|-----------------------------------|
| [[assurance\|Assurance (安心)]] | PD の punitive 均衡 (DD) + ZD-spectrum の左寄り (extortion-TFT) |
| [[commitment-relationships\|Commitment relationship]] | TFT 等の対称 assurance 配置 |
| [[general-trust\|一般信頼]] | ZD-spectrum の右端 (TT 戦略仮説)、assurance 構造の溶解状態 |
| [[emancipation-theory-of-trust\|Emancipation]] | ZD パラメータ空間内での、左端 → 右端の運動 |

特に最後の対応 **「emancipation = ZD パラメータ空間内での運動」** が、Yamagishi の社会心理学的記述に **数学的な動的構造** を与える。

---

## 4. なぜ ZD は assurance を「再編成」するのか (「進める」のではなく)

### Point 1: PD には既に assurance 構造が内蔵

PD の (D, D) = (P, P) という [[punitive-option|punitive 均衡]] そのものが assurance 機構の本体。「裏切ったら相手も D を返す → 両者損する」という相互抑止構造は、IPD の繰り返し性なしには成立しない、まさに Yamagishi の言う commitment relationship の代表例。

ZD 戦略はこの **既存の (D, D) 均衡を利用して** 線形拘束を強制する。つまり ZD は assurance を **作り出すのではなく exploit する**。

### Point 2: ZD は assurance 利益の分配を変える

ZD の2自由度は、(P, P) を起点とする assurance 利益を X と Y にどう分配するかを変える。Extortion は X 独占、TFT は均等、Generous は Y 側に傾く。

### Point 3: PD → UG は assurance の一方向極端化

ZD-extortion をかけると、PD の対称 assurance が破れて X だけが assurance 利益を享受、Y は acquiesce か punitive かの二択になる。これは UG の構造そのもの (Proposer 設計側 / Responder 受け手側)。

なので **PD → UG 変換は「対称 assurance」→「非対称 assurance」の再編成**。assurance の総量が増えるのではなく、配置が偏るだけ。

---

## 5. TG が ZD の射程外にある理由

[[trust-game|TG]] には punitive 均衡 (X も Y も同時に最低利得になる状態) が **存在しない**。Receiver の y = 0 (独占) は Sender に損させるが Receiver は kx を全取り、罰として機能しない。

これが ZD が TG に作用できない根本的理由:

- ZD は assurance 構造の再編成装置
- TG には再編成すべき assurance が無い
- だから ZD は TG に作用できない

そして、もし [[tt-strategy|TT 戦略]] が存在するなら、それは「assurance 構造を再編成する戦略」ではなく「**assurance 構造そのものを溶解する戦略**」である必要がある。これは Press-Dyson の枠を本質的に越える数学。

---

## 6. PD ⇒ UG の代数的本質

詳細導出は MotokiOps 側 (`01 - PROJECTS/zd-trust-game/notes/press-dyson-mechanism-derivation.md`) 参照。要点のみ:

- 列演算 $\tilde{\mathbf{p}} = C_1 + C_2$ が $\mathbf{q}$ 非依存
- 同様に $\tilde{\mathbf{q}} = C_1 + C_3$ が $\mathbf{p}$ 非依存
- $\mathbf{v} \cdot \tilde{\mathbf{p}} = 0$ が $\mathbf{q}$ に依存せず常に成立
- これから X が線形拘束を一方的に強制できる代数的仕掛けが導かれる

DD 状態のペイオフ $(\alpha + \beta) P + \gamma$ が両プレイヤーで対称 ($\mathbf{S}_X$ と $\mathbf{S}_Y$ の DD 成分が共に $P$) なため、extortion 線が $(P, P)$ を通る。これが UG-化の代数的根拠。

---

## 7. UG = universal ZD-attractor 仮説

[[sdiug|SDIUG (Symmetric Discrete Iterated UG)]] に Press-Dyson 同一性を適用すると、ZD-extortion が存在 ($\chi \in [13/7, 4]$ の範囲)、extortion 線が punitive 均衡 (0, 0) を通る、P2 の最適応答が二者択一 (一発 UG 構造) になる、という結果が出る。

つまり **反復 SDIUG の ZD-extortion も一発 UG に reduce する**。

これは PD だけでなく **「punitive 均衡を持つ任意の反復ゲーム」が ZD-extortion を介して一発 UG に変換される** という、より一般的な現象の示唆。**UG は ZD-extortion の universal attractor** か。

| 元のゲーム | ZD-extortion 後 |
|-----------|----------------|
| 反復 PD | 一発 UG (Press-Dyson 既証) |
| 反復 SDIUG | 一発 UG (本仮説) |
| 反復 [[sditg|SDITG]] | **TG attractor 不在** (punitive 均衡が無いため) |

---

## 8. TFT は assurance、TG ではない

TFT は $\chi = 1$ の ZD 戦略の特殊ケース ($\mathbf{p}^{\text{TFT}} = (1, 0, 1, 0)$)。線形拘束 $s_X = s_Y$ を強制。

Motoki の観察「TFT で長期 (C,C) か (D,D) に収束」は代数的に正しい。しかし、この「二択構造」は TG ではなく assurance 機構の効果:

| 観点 | TG | IPD with TFT |
|------|----|-------------|
| Y の動機 | 善意・規範 | 罰の回避 |
| 保護メカニズム | **なし** | **TFT による相互罰** |
| 構造 | **信頼 (trust)** | **安心 (assurance)** |

観察される行動 (Y が C を選ぶ) は同じでも、心理学的・理論的に全く別物。これが trust vs assurance の Yamagishi 区別の数学的等価物。

---

## 9. PD / UG / TG の三角関係

```
        PD
        /  \
   近い /    \ 中距離
       /      \
     UG ────── TG
        最も遠い
```

| 辺 | 関係性 | 構造的共通点 |
|----|--------|------------|
| PD ↔ UG | **近い** | punitive option を共有、ZD で互換 |
| PD ↔ TG | **中距離** | payoff matrix の対称性で関係 |
| UG ↔ TG | **最も遠い** | 構造的に最も遠い、橋渡し未確立 |

Motoki の研究戦略3選択肢:

- **戦略 A 直接攻略**: punitive option なしで TT 戦略を構成 (最も野心的)
- **戦略 B 橋頭堡攻略**: TG with optional rejection を経由 (最も現実的)
- **戦略 C 逆方向**: ZD applicability の characterization (TG 研究への独立貢献)
- **戦略 D 派生**: UG = universal ZD-attractor の formal 証明 (副産物として書ける)

---

## 10. 研究の単独貢献の3層

本仮説が正しければ、Motoki さんの研究は以下の3層を同時に達成:

1. **数理ゲーム理論への単独貢献**: ZD 戦略族の新規 characterization (Yamagishi 軸での再パラメータ化)
2. **社会心理学への単独貢献**: emancipation theory of trust の数学的等価物の提示
3. **両分野の架橋**: 30年以上独立に発展してきた2分野の構造的等価性の証明

---

## 11. 投稿先候補の精密化

| ジャーナル | フィット度 | 角度 |
|-----------|-----------|------|
| *PNAS* | 高 | Press-Dyson の直接続編 + Yamagishi 接続 |
| *Journal of Theoretical Biology* | 高 | ZD spectrum の formal characterization |
| *Games and Economic Behavior* | 高 | 反復ゲーム理論への新規寄与 |
| **Behavioral and Brain Sciences (target article)** | **新規高** | **「assurance vs trust の数学的等価物」は BBS の commentary 構造に最適** |
| *Rationality and Society* | 中 | 社会理論への含意 |

特に **BBS target article** は、本研究の学際性と論争性に強くマッチする。共著者を数理側から1名確保すれば十分に狙えるレベル。

---

## 12. 関連する既存ページ

### 直接基盤

- [[motoki-2026-zd-trust-game-research-idea]] (本研究の source ページ)
- [[press-dyson-2012-zd-strategies]] (ZD の発見原典)
- [[stewart-plotkin-2013-extortion-to-generosity]] (Generous ZD の同定)
- [[zd-note-2019-mathematical-derivation]] (日本語数学ノート)

### 新規概念 stub (本 synthesis から派生)

- [[tt-strategy]] (Trust-Transforming strategy = 本研究の核心概念)
- [[sdiug]] (Symmetric Discrete Iterated UG)
- [[sditg]] (Symmetric Discrete Iterated TG)
- [[punitive-option]] (両プレイヤーが同時に最低利得になる選択肢の存在/不在)

### 古典理論

- [[prisoners-dilemma]] / [[iterated-prisoners-dilemma]]
- [[zero-determinant-strategy]]
- [[trust-game]]
- [[axelrod-robert]] / [[tit-for-tat]] / [[evolution-of-cooperation]]

### Yamagishi 系信頼研究

- [[yamagishi-2011-trust-evolutionary-game]] (核心ソース)
- [[trust]] / [[assurance]] / [[general-trust]] / [[trustworthiness]]
- [[emancipation-theory-of-trust]] (本仮説の心理学的等価物)
- [[commitment-relationships]] (TFT の社会心理学的等価物)
- [[trust-for-intention]] / [[trust-for-competence]]

### 関連研究系列

- [[bowles-gintis-2011-cooperative-species-preface]] (multi-level selection)
- [[shinada-yamagishi-2007-punishment-cooperation]] (罰と協力)
- [[motoki-2026-axelrod-ai-pd-tournament-research-idea]] (5/21 旧版、本案に統合)

---

## Counter-arguments

- **「ZD-spectrum 仮説は速断」**: 4配置 (Extortion / TFT / Generous / TT) からの帰納で得た仮説。formal な証明には全 ZD 戦略空間の characterization が必要。**Akin (2015) を取り寄せて確認すべき**
- **「Yamagishi 軸への対応は心理学的に妥当か」**: 数学的な ZD パラメータが「assurance ↔ trust」軸に1対1対応するかは別途実証研究が必要 (Phase 3 の LLM 実証パートの役割)
- **「emancipation = ZD 空間内運動」はメタファーに過ぎないか**: 数学的構造の対応が完全に formal でない可能性。`p_4 = 1` 以外の条件 (例: $\gamma$ の符号、特定の $\chi$ 範囲) も追加で必要かもしれない
- **「TT 戦略の非存在こそが結論」の可能性**: 本研究は TT 戦略の **存在** を仮定して進めているが、結果として **「TT 戦略は存在しない」が定理** になる可能性も高い。その場合でも research outcome として価値はある (「assurance なしで cooperation 引き出しは不可能」という impossibility 定理)
- **「ZD は assurance を exploit するのか作り出すのか曖昧」**: Extortion 側 (exploit) と Generous 側 (modify/弱化) を統一する言葉として「再編成」を採用したが、より精密な用語が必要かもしれない

---

## Data gaps

- **Akin (2015)** "The iterated prisoner's dilemma: Good strategies and their dynamics" 未取得。ZD 戦略空間の完全 characterization があれば、本 spectrum 仮説の数学的根拠を補強できる
- **Hilbe, Nowak, Sigmund (2013)** PNAS 論文未取得。Stewart-Plotkin と並行の決定的フォローアップ
- **Hilbe et al. (2014)** "Cooperation and control in multiplayer social dilemmas" 未取得。N-person ZD で本仮説が拡張可能かを確認すべき
- **Yamagishi (1998)** *Trust* の英語原典での operational definition 抽出が未完
- **TG with optional rejection** (戦略 B の橋頭堡ゲーム) の先行研究調査未着手
- 数学側の共著候補リスト未作成 (BBS target article 投稿には必須)
- 本仮説の中心命題「ZD パラメータ空間 = Yamagishi 軸」の心理学的妥当性検証実験の設計未着手 (Phase 3 への接続)

---

## 13. 2026-05-28 派生拡張: EIOC モデル (研究の potential breakthrough)

2026-05-28 セッションで Motoki さんが提示した研究アイディア:

> Opportunity Cost を導入すると IPD ⇒ TG 変換への道筋ができないか?

これに対する暫定回答が **EIOC (Extended IPD with Opportunity Cost) モデル** として formal 化された ([[eioc]] / `MotokiOps/01 - PROJECTS/zd-trust-game/notes/eioc-opportunity-cost-extension.md`)。

### EIOC の核心

標準 IPD に「stake 選択 $c \in \{0, 1\}$ (低 stake / 高 stake)」を追加し、両者が高 stake を選んだとき機会費用先の高ペイオフ空間 $(R', S', T', P')$ で対戦する設定。16状態への拡張。

### 中心仮説への影響

本 synthesis の元の中心仮説では「TT 戦略の存在は標準 IPD では不可能かもしれない」という結論に向かっていた。EIOC 拡張により:

> **TT 戦略は標準 IPD では存在しないが、EIOC では具体的に存在する** (存在定理が期待できる)

ZD-spectrum の4配置 (Extortion / TFT / Generous / TT) に **新次元 (機会費用軸)** が追加される。EIOC の ZD 戦略族には、$(R, R)$ を経由して $(R', R')$ を Y の optimum にする「**$(R, R) \to (R', R')$ upgrade 線**」を持つ戦略が含まれる。これが TT 戦略の具体的実体。

### Yamagishi emancipation theory との完全対応

Yamagishi (2011) の「機会費用が高まる社会ほど一般信頼の効用が大きい」が、EIOC では:

$$\Delta_{OC} = R' - R \text{ が大きい設定で、ZD 戦略が } (R, R) \to (R', R') \text{ への upgrade を Y の optimum にする}$$

として完全に formal 化される。

### 既存研究との統合 (重要)

EIOC は MotokiWiki に既に INGEST 済みの3つの素材を ZD 言語で統合する:

- [[hayashi-yamagishi-1998-selective-play]] (OFT = EIOC の特殊ケース)
- [[graser-fujiwara-greve-garcia-vanveelen-repeated-games-partner-choice]] (partner choice = EIOC dynamics)
- [[nakayachi-watabe-2005-restoring-trustworthiness]] (hostage posting = upgrade コスト $\kappa$)

Motoki さん自身が既に持っている素材を、新しい数学的フレームで再編成する研究。

### 研究戦略への影響: 戦略 E の追加

これまでの3戦略 (A 直接攻略 / B 橋頭堡攻略 / C 逆方向) に **戦略 E (Opportunity Cost 拡張)** を追加:

1. Phase 1a: EIOC の formal 定義 + Press-Dyson 同一性の16次元検算 (3ヶ月)
2. Phase 1b: EIOC の ZD 戦略空間で TT 戦略の具体的存在証明 (3ヶ月)
3. Phase 2: Yamagishi emancipation theory の EIOC での formal 化 (3ヶ月)
4. Phase 3: EIOC を LLM トーナメントで実装、$\Delta_{OC}$ の感度分析 (9ヶ月)

**これは最も現実的かつ最も野心的な戦略パス**。

### BBS target article のテーマ更新

EIOC モデルにより、BBS target article のタイトル候補が具体化:

> **"Trust as opportunity-cost-driven assurance dissolution: A mathematical formalization of Yamagishi's emancipation theory"**

論争的命題: **「Trust is mathematically reducible to ZD strategies in opportunity-cost-extended games」**

### 一ノ瀬研究室との共同研究案の更新

[[ichinose-genki]] / [[mamiya-azumi]] への初回コンタクトメールに、EIOC モデルを中心テーマとして据える改訂を行う。一ノ瀬グループの観測エラー・割引因子・N人拡張系列と EIOC は強い親和性を持つ。

---

## 本 synthesis の出自と位置づけ

> [!info] 本ページの出自
> 2026-05-26 の Cowork セッションで、Motoki さんが MotokiOps Vault の QUEUE 経由で投入した「ZD 戦略を信頼ゲーム変換に拡張する」研究案 ([[motoki-2026-zd-trust-game-research-idea]]) を起点に、対話的に展開された6本の作業ノート (`01 - PROJECTS/zd-trust-game/notes/`) を統合した理論的到達点。
> 
> 個別ノート:
> - `zd-existence-in-trust-game.md` (A 問題 vs B 問題の区別)
> - `ug-and-three-game-triangle.md` (PD/UG/TG 三角関係)
> - `press-dyson-mechanism-derivation.md` (PD ⇒ UG の数学的本質)
> - `sdiug-press-dyson-analysis.md` (UG への分析、universal attractor 仮説)
> - `tft-as-zd-assurance-not-trust.md` (TFT = assurance、Yamagishi 接続)
> - `zd-as-assurance-reorganization.md` (ZD = assurance 再編成、中心仮説)
> 
> 本 synthesis は精読前の暫定的理論統合。Press-Dyson (2012) + Stewart-Plotkin (2013) + Akin (2015) + Hilbe et al. 系列 + Yamagishi (1998, 2011) の精読を経て refine 予定。confidence: medium。

---

> **次の作業**: Press-Dyson 原論文の精読 (6/15 期限) で本 synthesis の中心仮説を検証。特に (1) TFT が χ=1 ZD と明示されているか、(2) ZD パラメータ空間の幾何が議論されているか、(3) UG = attractor 主張に近い言及があるか、の3点。Stewart-Plotkin 精読 (6/30 期限) で Generous ZD の連続パラメータ化が「assurance 弱化軸」と対応するかを確認。

---

## 14. 2026-05-29 更新: PD⇒Harmony 転換・3ゲーム梯子・extortion 減衰

研究主題を **PD⇒TG / TT 戦略** から **PD⇒Harmony Game** に転換(§3・§5・§13 の TT/TG 記述は旧枠組み)。

### 3ゲーム梯子

[[eioc|EIOC]] の高 stake stage game $(R+\delta, S-\sigma, T+\tau, P)$ の型は2条件で決まる:

- 条件α $R'>T' \iff \delta>(T-R)+\tau$: PD → [[stag-hunt-game|Stag Hunt(安心)]]
- 条件β $S'>P' \iff \sigma<S-P$: Stag Hunt → [[harmony-game|Harmony(一般信頼)]]

機会費用上昇は $(\delta,\sigma)$ 平面で **PD → Stag Hunt → Harmony** の emancipation trajectory を描く。罰均衡 $(D,D)$ を溶かす(= 安心→信頼の相転移)主役は dividend $\delta$ ではなく**下方リスク $\sigma$**。これにより §3 の「assurance ↔ trust 連続体」がゲーム型の相転移として具体化。

### ZD-extortion 減衰定理(新規核心)

[[zd-extortion-decay]]: 実行可能 extortion 係数の上限 $\chi_{\max}=(T'-P')/(S'-P')$ が PD/Stag Hunt で無制限、Harmony 境界で消滅。本 synthesis §5・§7 の「punitive 均衡なき所に ZD は作用せず」を対称・連続パラメータで再証明。「一般信頼 = extortion 力が消える領域」。

### 文献照合済

$p_4=0$ アンカーは extortion の文献標準定義と確認([[hilbe-nowak-sigmund-2013-evolution-of-extortion]] / [[akin-2015-good-strategies-ipd]] / [[hilbe-traulsen-sigmund-2015-partners-or-rivals]])。security-level 論証は Hilbe らの「maximin 上 surplus」定義そのもの。非PD reorder は文献が open と認める射程外 = 新規貢献。詳細: [[akin-hilbe-zd-anchor-verification]] / [[eioc-three-game-ladder]]。
