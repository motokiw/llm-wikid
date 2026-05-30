"""Create stub pages for all missing wikilinks + fix typos."""
import os

DATE = "2026-05-17"

# Fix typos in existing files
fixes = [
    ('wiki/sources/eriksson-2017-meta-norms-peer-punishment.md',
     '[[altruistic punishment]]', '[[altruistic-punishment]]'),
    ('wiki/sources/mifune-hashimoto-yamagishi-2010-ingroup-altruism-eyes.md',
     '[[karp-jin-yamagishi-shinotsuka-1993-minimal-group-interdependence]]',
     '[[karp-jin-yamagishi-shinotsuka-1993-minimal-group]]'),
]
for path, old, new in fixes:
    if os.path.exists(path):
        with open(path, encoding='utf-8') as f:
            content = f.read()
        if old in content:
            with open(path, 'w', encoding='utf-8') as f:
                f.write(content.replace(old, new))
            print(f'FIX {path}: {old} -> {new}')

concepts_full = {
    'social-exchange-heuristic': {
        'title': 'Social Exchange Heuristic (SEH)',
        'tldr': 'Yamagishi et al. 2007 の認知ヒューリスティック。社会交換場面で fast cognition がデフォルトで協力を出力する。Deliberation はむしろ抑制し戦略的選択を増やす。',
        'tags': ['research', 'trust', 'dual-process', 'social-dilemma'],
        'body': '''## 起源

Yamagishi, Terai, Kiyonari, Mifune & Kanazawa (2007, *Rationality and Society*) が提唱。Cosmides & Tooby の進化心理学的「ドメイン特定的推論モジュール」フレームを社会交換領域に適用。

## 中核命題

人間は社会交換場面で「自動的・速・協力」のデフォルトを出す認知バイアスを進化させた。理由は適応的: 評判ベースの長期的利得が交換ネットワーク内では大きいため、誤って利己的に振る舞うコストの方が高い ([[error-management]] 的論理)。

## 経験的支持

- 認知負荷をかける (時間圧 / Stroop 干渉) と協力率が上がる: deliberation が SEH を抑制する証拠。
- [[yamagishi-2017-response-time-economic-games]]: prosocials が遅くなるのは社会的リスク回避、proselfs が遅くなるのは戦略的評判計算という非対称。
- [[yamagishi-2014-search-homo-economicus]]: HE-fit な 7% は CRT 高得点・低 trust・高 Machiavellianism という SEH 抑制側プロファイル。

## Connection

[[dual-process-model]] の社会的領域版、[[intuitive-prosociality]] と整合、[[bounded-generalized-reciprocity]] の認知メカニズム候補。[[strong-reciprocity]] (joint preference) とは説明ロジックが異なる。''',
    },
    'bounded-generalized-reciprocity': {
        'title': 'Bounded Generalized Reciprocity (BGR)',
        'tldr': 'Yamagishi & Kiyonari 2000 のモデル。in-group 協力は集団境界内での indirect reciprocity (評判ベース) への適応として進化的に説明される。SIT の in-group love モデルとは別系。',
        'tags': ['research', 'cooperation', 'in-group', 'evolutionary'],
        'body': '''## 起源

Yamagishi & Kiyonari (2000) が提唱。

## 中核命題

- 一般的な [[indirect-reciprocity]] では集団全体で reputation 情報が回るが、現実には情報流通は集団境界で切れる
- 結果: 「自集団内では協力、他集団には協力しない」が ESS 戦略
- これは「他集団への敵意」(parochial altruism) ではなく「自集団内 conditional cooperation」が本体

## 経験的支持

- [[yamagishi-mifune-2009-social-exchange-solidarity]]
- [[mifune-2017-intergroup-fear-aggression]]
- [[platow-2012-trust-ingroup-strangers]]
- [[romano-balliet-yamagishi-liu-2017-parochial-trust]]

## Connection

[[parochial-altruism]] の競合仮説。[[strong-reciprocity]] とも別系統。''',
    },
    'dual-process-model': {
        'title': 'Dual-Process Model',
        'tldr': 'System 1 (fast/automatic) と System 2 (slow/deliberate) の二層認知モデル。Kahneman *Thinking, Fast and Slow* で一般語彙化。社会的・道徳的判断研究で広く援用。',
        'tags': ['research', 'cognition', 'decision-making'],
        'body': '''## 起源

Chaiken (1980) heuristic-systematic model、Petty & Cacioppo (1981) ELM を経由して Kahneman (2011) で一般化。

## 社会・道徳判断への適用

- [[fermin-2016-svo-amygdala-dlpfc]]: prosocials の amygdala は速い感情処理、proselfs の DLPFC は遅い制御を反映
- [[yamagishi-2017-response-time-economic-games]]: 反応時間で dual-process を読み取る
- [[social-exchange-heuristic]]: SEH は System 1 的、deliberation は System 2 的
- [[intuitive-prosociality]] 仮説

## 反論

- System 1/2 独立性は neuroscience で支持薄い
- fast = prosocial は普遍的でない (Capraro 2019)

## Connection

[[social-exchange-heuristic]], [[intuitive-prosociality]], [[cognitive-reflection-test]]''',
    },
    'social-value-orientation': {
        'title': 'Social Value Orientation (SVO)',
        'tldr': 'Messick & McClintock 1968 起源、Murphy & Ackermann 2014 で標準化された個人差変数。自他配分での prosocial / individualistic / competitive 3型に分類。',
        'tags': ['research', 'cooperation', 'individual-differences'],
        'body': '''## 概念

自他配分の複数選択肢から相手取り分への重みを推定。

## 3型

- **Prosocial**: joint outcome を最大化
- **Individualistic**: own outcome を最大化
- **Competitive**: own minus other の差を最大化

分布: prosocial 60-70%, individualistic 20-30%, competitive 5-10%。

## 経験的発見

- [[yamagishi-2013-behavioral-prosociality-cross-game]]: 5ゲーム間の一貫性は generalized expectation を経由
- [[fermin-2016-svo-amygdala-dlpfc]]: prosocials = 左 amygdala 大、proselfs = 右 DLPFC 大
- [[yamagishi-2017-response-time-economic-games]]: 一貫した prosocial / proself 両者とも遅い、conflict 種別が異なる

## Connection

[[strong-reciprocity]] と独立、[[homo-economicus-search]] と関連。''',
    },
    'indirect-reciprocity': {
        'title': 'Indirect Reciprocity',
        'tldr': 'Nowak & Sigmund 1998 *Nature* で形式化。「A が B に協力 → C が A の reputation を観察 → C が A に協力」という間接的見返り構造。Image scoring モデルが核。',
        'tags': ['research', 'cooperation', 'evolutionary'],
        'body': '''## 起源

Alexander (1987) で概念化、Nowak & Sigmund (1998 *Nature* 393:573) で agent-based model 化。

## 中核メカニズム

- 各個人に reputation スコア (image) が紐づく
- 協力で +、非協力で - (各種スコアリング規則)
- 戦略: 相手の image が + なら協力
- 結果: 直接見返りなしで協力が安定 (group-selection 不要)

## 派生

- Standing rule: 悪い相手に非協力は image を下げない
- Image scoring: 文脈無視

## 経験的支持

- [[yamagishi-terai-kiyonari-mifune-kanazawa-2007-social-exchange-heuristic]]
- [[bowles-gintis-2011-cooperative-species-preface]]

## Connection

[[strong-reciprocity]] と別系、[[bounded-generalized-reciprocity]] の前駆体。''',
    },
    'strong-reciprocity': {
        'title': 'Strong Reciprocity',
        'tldr': 'Gintis 2000, Fehr & Gachter 2002 の進化的協力モデル。positive (報いる) と negative (罰する) reciprocity を joint preference として持つ個人を仮定し、group selection と組み合わせて大規模協力を説明。',
        'tags': ['research', 'cooperation', 'evolutionary'],
        'body': '''## 起源

Gintis (2000), Fehr & Gachter (2002 *Nature*), Bowles & Gintis (2011)。

## 中核命題

- 個人は (a) 協力的相手には協力、(b) 裏切り相手には罰、の preference を持つ
- One-shot anonymous でも観察される
- multi-level selection と組み合わせると進化的に安定

## 経験的反論 (Yamagishi 派)

- [[yamagishi-2012-rejection-ug-not-strong-reciprocity]]: UG 拒否は positive reciprocity と相関しない、assertiveness とは相関する
- [[yamagishi-2013-reply-egloff]]: negative reciprocity を envy/vengeance/assertiveness/righteousness に分解
- [[yamagishi-2017-altruistic-spiteful-punishment]]: 拒否者を altruistic punisher と spiteful punisher に二分
- [[eriksson-2017-meta-norms-peer-punishment]]: peer punisher 評価が文化差を持つ

## Connection

[[altruistic-punishment]], [[spiteful-punishment]], [[bounded-generalized-reciprocity]] (代替仮説)''',
    },
    'minimal-group-paradigm': {
        'title': 'Minimal Group Paradigm',
        'tldr': 'Tajfel, Billig, Bundy & Flament (1971) の実験パラダイム。被験者を恣意的基準で2群に分けるだけで in-group 優遇配分が生じる。Social Identity Theory の経験的基盤。',
        'tags': ['research', 'in-group', 'social-identity'],
        'body': '''## 起源

Tajfel et al. (1971) *EJSP*。Realistic Conflict Theory (Sherif) の競合資源要件を反駁。

## 標準実験

1. 恣意的基準で 2 群分け (Klee/Kandinsky など)
2. 集団間配分の選択肢提示 (自分への影響なし)
3. in-group 優遇配分が出る

## 解釈論争

- **SIT** (Tajfel & Turner 1979): 自己評価動機
- **BGR** ([[bounded-generalized-reciprocity]]): 自集団内 indirect reciprocity 期待
- BGR 支持: [[karp-jin-yamagishi-shinotsuka-1993-minimal-group]] が「集団間 interdependence なしでは偏好出ない」を示す

## Connection

[[bounded-generalized-reciprocity]], [[parochial-altruism]], [[mifune-2017-intergroup-fear-aggression]], [[yamagishi-mifune-2009-social-exchange-solidarity]]''',
    },
    'selective-play-paradigm': {
        'title': 'Selective Play Paradigm',
        'tldr': 'Yamagishi & Hayashi 1996 起源の実験設計。PD 相手を選べる/離脱できる条件で戦略評価。Tit-for-Tat は劣化し、Out-for-Tat や trustfulness が勝つ。',
        'tags': ['research', 'cooperation', 'experimental-game'],
        'body': '''## 起源

Yamagishi & Hayashi (1996), Hayashi (1995) のコンピューター・トーナメント。[[hayashi-yamagishi-1998-selective-play]] 参照。

## 設計

repeated PD + 各ラウンド前に「相手を続けるか乗り換えるか」選択可能。

## 主な発見

- [[out-for-tat]] (OFT) が機会費用なし条件で最強
- 機会費用が高い条件では trustfulness が勝つ
- Axelrod の Tit-for-Tat 結果は forced play 前提に依存

## 含意

[[commitment-relationships]] と [[general-trust]] の関係を実験的に支持。[[emancipation-theory-of-trust]] の起点。

## Connection

[[out-for-tat]], [[axelrod-robert]] tournaments, [[hayashi-yamagishi-1998-selective-play]], [[emancipation-theory-of-trust]]''',
    },
}

concepts_stub = {
    'social-niche-construction': 'Yamagishi & Hashimoto らの枠組。文化・制度をゲーム理論的インセンティブ集合として捉え、その集合に適応的な心理が形成されると論じる。biological niche construction の社会版。',
    'cultural-individualism': 'Hofstede 文化次元の1軸。個人の権利・自律性が集団への所属より優先される程度。[[hofstede-cultural-dimensions]] 参照。',
    'cultural-collectivism': 'Hofstede 文化次元 IDV の逆軸。Yamagishi の研究では制度的サンクションへの依存と再解釈される ([[cultural-institutional-view]])。',
    'error-management': 'Haselton & Buss (2000) の進化的意思決定モデル。誤検出と見逃しのコスト非対称があるとき進化はコスト小さい誤りに偏ったバイアスを形成する。[[social-exchange-heuristic]] の理論基盤。',
    'error-management-theory': 'See [[error-management]].',
    'cognitive-reflection-test': 'Frederick (2005) の3項目数学問題テスト。System 2 関与の代理指標。略称 CRT。',
    'crt': 'See [[cognitive-reflection-test]].',
    'generalized-exchange': 'Ekeh (1974) の概念。直接の一対一見返りなしに循環する交換構造。[[indirect-reciprocity]] と近接。',
    'goal-expectation-theory': 'Pruitt & Kimmel (1977)。協力には目標と期待の両方が必要。Yamagishi (1986) が structural change と統合 → [[structural-goal-expectation-theory]]。',
    'structural-goal-expectation-theory': 'See [[yamagishi-1986-structural-goal-expectation]]。Yamagishi の社会的ジレンマ協力理論。',
    'conditional-cooperation': '「他者が協力するなら自分も協力する」型の戦略。Public goods game で広く観察される反応パターン。',
    'group-generalized-exchange': 'Pool 型 generalized exchange。Chain 型と対比。[[yamagishi-cook-1993-generalized-exchange]] 参照。',
    'network-generalized-exchange': 'Chain 型 generalized exchange。Group 型より cooperation が高い (Cook & Yamagishi)。',
    'theory-of-mind': '他者の信念・意図・知識を推論する能力。誤信念課題で測定。[[takagishi-2014-perspective-taking-ug]] で UG fair offer の予測因子。',
    'cultural-institutional-view': 'Yamagishi の collectivism 再解釈。集団主義文化とは制度的サンクション (mutual monitoring, exit penalty) の構造である、という立場。[[yamagishi-1988-free-rider-us-japan]] の核。',
    'cultural-individualistic-view': 'Cultural-institutional-view の反対立場。文化差を内面化された価値観で説明 (Markus & Kitayama 1991 等)。',
    'homo-economicus-search': '[[yamagishi-2014-search-homo-economicus]] のパラダイム。実際の人口で純粋利己的個人がどの程度存在するかを behaviorally 同定。',
    'experimental-economics': '経済学の実験的方法論。Vernon Smith 起源。Deception の倫理規範が心理学と異なる ([[cook-yamagishi-2008-defense-deception]] 論争点)。',
    'rejection-avoidance': 'Hashimoto & Yamagishi (2016) の self-construal 4軸の1つ。他者から拒絶されないように振る舞う傾向。日米差で日本が高い。',
    'self-expression': 'Hashimoto & Yamagishi (2016) の self-construal 4軸の1つ。自分を積極的に表現する傾向。米国が高い。',
    'distinctiveness-of-self': 'Hashimoto & Yamagishi (2016) の self-construal 4軸の1つ。自己を他者と区別する傾向。',
    'harmony-seeking': 'Hashimoto & Yamagishi (2016) の self-construal 4軸の1つ。集団内調和を志向する傾向。',
    'out-for-tat': '[[selective-play-paradigm]] で発見された協力戦略。一度でも裏切られたら別の相手に乗り換える。略 OFT。',
    'peer-punishment': '集団内メンバーが他メンバーをコストを払って罰する行動。Fehr & Gachter (2002) で altruistic punishment として実験的に示された。',
    'altruistic-punishment': 'Fehr & Gachter (2002) の概念。コストを払って規範違反者を罰する行動。[[strong-reciprocity]] の経験的支柱。Yamagishi 派は spiteful punishment との混同を指摘。',
    'spiteful-punishment': 'Yamagishi らの概念。自分が損しても他者により大きな損を与えたい動機で行う罰。[[altruistic-punishment]] と神経基盤が異なる。',
    'parochial-altruism': 'Choi & Bowles (2007) *Science* の進化モデル。in-group 愛着と out-group 敵意の共進化仮説。[[bounded-generalized-reciprocity]] の競合モデル。',
    'power-dependence-theory': 'Richard Emerson (1962) の社会的交換理論。A の B への依存度 = B からの (報酬 / 代替先)。',
    'equi-dependence-principle': 'Emerson power-dependence の延長。交換比率は二者間の依存度均等化方向にシフト。',
    'commitment-model': 'Frank (1988) の概念。感情的シグナル (恥・怒り・愛着) が裏切れないコミットメントを生むという進化心理学的モデル。',
    'realistic-threat': '集団間関係理論で in-group cohesion を予測する変数。外集団から自集団への実害の認知。',
    'selective-incentives': 'Olson (1965) "Logic of Collective Action"。public good 提供を動機づける私的便益。',
    'temporal-difference-learning': 'O Doherty et al. (2003) 等の強化学習モデル。期待報酬と実際報酬の差 (prediction error) でドーパミン系シグナルを説明。',
    'n-person-assurance-game': 'Public goods game の特殊形。誰か一人でも defect すると全員の便益が消える構造。',
    'group-heuristic': 'Yamagishi らの概念。in-group メンバーへの cooperation を heuristic としてデフォルト出力する適応的傾向。',
    'intuitive-prosociality': 'Rand et al. (2012 *Nature*) "Spontaneous giving and calculated greed"。協力が System-1 default、利己が System-2 deliberation の産物という仮説。',
    'meta-norms': '規範違反者を罰するというメタレベルの規範。Axelrod (1986) 起源。文化差あり ([[eriksson-2017-meta-norms-peer-punishment]])。',
    'moral-bargain-hunter': '[[yamagishi-2016-moral-bargain-hunters]] の発見。被験者は monetary stake が小さいほど morally righteous な選択を増やす。',
    'inclusive-general-trust-scale': '[[yamagishi-2015-two-component-trust]] の尺度。general trust を trustworthiness 信念と preference の2成分に分解。略 IGTS。',
    'hyperbolic-discounting': '将来報酬の主観価値が双曲関数で減衰するモデル。早期報酬の過剰選好を捉える。',
    'preemptive-strike-game': 'Mifune らの集団間ゲーム。相手集団が先に攻撃する前に防衛のため攻撃する構造を測定。',
    'third-party-punishment-game': 'Fehr & Fischbacher (2004) のゲーム。第三者観察者がコストを払って規範違反者を罰せる構造。略 TPPG。',
    'dictator-game': '提案者が固定額を被提案者に一方的に分配する一回ゲーム。交渉力なし配分実験。',
    'ultimatum-game': 'Guth, Schmittberger & Schwarze (1982)。提案者の分配を被提案者が拒否すると両者0。不公平拒否が Homo Economicus 仮説を反駁する経験的支柱。',
    'faith-game': '[[yamagishi-2013-behavioral-prosociality-cross-game]] の game family。trustor の選択が trustee の outcome に影響を与えない構造。',
    'social-dilemma': 'Dawes (1980) のレビュー概念群。個人合理が集合非合理を生む構造の総称。[[prisoners-dilemma]], [[public-goods-dilemma]] の上位カテゴリ。本Wiki [[sustainability-literature-review]] の中核接続点。',
    'public-goods-dilemma': '社会的ジレンマの一形態。非競合的・非排除的な共通便益への貢献が個別合理性で過小供給される構造。N-person PD と等価。',
    'second-order-public-good': 'Public goods dilemma の「サンクション機構を誰が提供するか」というメタ層。Yamagishi (1986) の課題提起。',
    'n-person-prisoners-dilemma': '2人 PD を n 人に拡張した social dilemma の基本形。public goods game と等価。',
    'social-rank': '霊長類社会で進化した相対順位認知系。テストステロン等のホルモンが補強する。',
    'coalitional-psychology': 'Tooby & Cosmides の進化心理学概念。同盟形成と敵対集団認知のための domain-specific cognition。',
    'display-of-solidarity-hypothesis': 'Yamagishi & Mifune の仮説。In-group 行動は out-group hate ではなく自集団内結束 signaling として進化した。男性で顕著。',
    'male-warrior-hypothesis': 'McDonald, Navarrete & Van Vugt (2012)。男性は集団間競争への適応として coalitional psychology が女性より強く発達。',
    'acquiescence-strategic-submission': 'Inoue et al. 2017 の発見。テストステロン高 = 順位主張は単純化。社会的順位下位者では戦略的服従で発現することがある。',
    'moral-default-strategy': 'Hashimoto & Yamagishi の概念。集団主義環境では規範違反回避の default が個人の道徳判断を支配する。',
    'cultural-game-player': 'Yamagishi の用語。文化的価値を内面化した個人ではなく、特定の社会的ゲーム内で合理的に振る舞う個人として人間を捉えるアプローチ。',
    'cultural-agent': 'Cultural-game-player と対比される伝統的人間観。文化を内面化して行動する agent モデル (Markus & Kitayama 1991 等)。',
    'city-air-hypothesis': '中世ドイツの諺 Stadtluft macht frei (都市の空気は人を自由にする) を社会生態学に転用。都市住民は監視ネットワークから自由化される仮説。[[yamagishi-2011-stadtluft-macht-frei]] 参照。',
    'do-not-offend-others': 'Hashimoto & Yamagishi の default strategy。集団主義環境では「他者の感情を害さない」が支配的選択ルールとなる。',
}

entities_stub = {
    'hokkaido-university': ('org', '北海道大学。Yamagishi 俊男が長年所属し信頼研究の拠点となった機関。本Wikiの大半の Yamagishi 系論文の所属機関。'),
    'hashimoto-hirofumi': ('person', '橋本博文。社会心理学者。Yamagishi 派の cultural game player フレームの主導者の一人。'),
    'mifune-nobuhiro': ('person', '三船恒裕。高知工科大学。Yamagishi 派の in-group reciprocity / minimal group 研究。'),
    'cook-karen': ('person', 'Karen S. Cook。Stanford 大学。社会的交換理論の Emerson 系継承者。Yamagishi との長年の共同研究者。'),
    'liu-james': ('person', 'James H. Liu。cross-cultural / political psychology。Yamagishi 派と中国・台湾・日本 trust 比較研究で連携。'),
    'horita-yutaka': ('person', '堀田結孝。社会心理学者。Yamagishi 派の cooperation / emotional expressivity 研究。'),
    'fehr-ernst': ('person', 'Ernst Fehr。Zurich 大学、behavioral economics。Altruistic punishment, strong reciprocity の代表的研究者。'),
    'adams-glenn': ('person', 'Glenn Adams。Kansas 大学。West African contexts における文化心理学。'),
    'takagishi-haruto': ('person', '高岸治人。発達心理学者、玉川大学。Yamagishi 系で UG / dictator game の発達研究。'),
    'fukuyama-francis': ('person', 'Francis Fukuyama。Stanford 政治学者。Trust (1995) で日米信頼比較を主張。'),
    'ostrom-elinor': ('person', 'Elinor Ostrom (1933-2012)。2009年ノーベル経済学賞。Governing the Commons (1990) で community-based resource management 理論を確立。本Wikiの [[sustainability-literature-review]] プロジェクトの中核接続点。'),
    'gachter-simon': ('person', 'Simon Gachter。Nottingham 大学、behavioral economics。Fehr との altruistic punishment 共同研究で著名。'),
    'tajfel-henri': ('person', 'Henri Tajfel (1919-1982)。Social Identity Theory と [[minimal-group-paradigm]] の創始者。'),
    'olson-mancur': ('person', 'Mancur Olson (1932-1998)。経済学者。The Logic of Collective Action (1965) で free-rider 問題と [[selective-incentives]] を理論化。'),
    'emerson-richard': ('person', 'Richard M. Emerson (1925-1982)。社会学者。Power-dependence theory と社会的交換ネットワーク理論の創始者。'),
    'ekeh-peter': ('person', 'Peter P. Ekeh。Social Exchange Theory: The Two Traditions (1974) で [[generalized-exchange]] を定式化した社会学者。'),
    'hobbes-thomas': ('person', 'Thomas Hobbes (1588-1679)。Leviathan で「制度的サンクションが協力を支える」古典的論証。Yamagishi 1986 の理論先駆。'),
    'hayashi-nahoko': ('person', '林直保子。社会心理学者。Yamagishi との [[selective-play-paradigm]] 共同研究で著名。'),
    'tanida-shigehito': ('person', '谷田林士。社会心理学者。Yamagishi 系の eye-tracking PD 研究。'),
    'schug-joanna': ('person', 'Joanna Schug。William & Mary。cross-cultural emotion / cooperation 研究。'),
    'matsumoto-david': ('person', 'David Matsumoto。San Francisco State。facial expression / FACS 研究。'),
    'shinada-mizuho': ('person', '品田瑞穂。JSPS / 北海道大学。Yamagishi 系の punishment / cooperation 研究。'),
    'karp-david': ('person', 'David Karp。UW 社会心理学者。minimal-group / interdependence 研究。'),
    'jin-nobuhito': ('person', '神信人。北海道大学。Yamagishi 系の selective-play / 戦略研究。'),
    'shinotsuka-hiromi': ('person', '篠塚博美。北海道大学。Yamagishi 系の minimal-group 研究。'),
    'foddy-margaret': ('person', 'Margaret Foddy。Carleton University。group-based trust 研究。'),
    'platow-michael': ('person', 'Michael Platow。Australian National University。social identity 研究。'),
    'ban-hiroshi': ('person', 'Ban Hiroshi。Birmingham 大学。fMRI / vision 研究、Watabe の共著者。'),
    'yamamoto-hiroki': ('person', '山本洋紀。京都大学。視覚認知・fMRI 研究。Watabe-Ban-Yamamoto 2011 共著。'),
    'bowles-samuel': ('person', 'Samuel Bowles。Santa Fe Institute。Parochial altruism / cooperative species モデルの提唱者。'),
    'gintis-herbert': ('person', 'Herbert Gintis。Santa Fe Institute。Strong reciprocity 理論の代表的研究者。'),
    'nowak-martin': ('person', 'Martin A. Nowak。Harvard。Indirect reciprocity / image-scoring モデル創始者。'),
    'sigmund-karl': ('person', 'Karl Sigmund。Vienna 大学。Nowak と共同で indirect reciprocity をモデル化。'),
    'markus-hazel-rose': ('person', 'Hazel Rose Markus。Stanford。Markus & Kitayama 1991 で independent vs interdependent self-construal を提示した文化心理学者。'),
    'kitayama-shinobu': ('person', '北山忍。Michigan 大学。文化心理学、frontier-spirit hypothesis。'),
    'baron-cohen-simon': ('person', 'Simon Baron-Cohen。Cambridge。Extreme male brain / autism 研究。'),
    'kiyonari-toko': ('person', '清成透子。青山学院大学。Yamagishi 系の cooperation / culture 研究。'),
    'kanai-ryota': ('person', '金井良太。Araya Inc 神経科学者。意識・社会神経科学の Yamagishi 系コラボ。'),
    'eriksson-kimmo': ('person', 'Kimmo Eriksson。Stockholm/Mardalen。Cultural evolution / norms 研究。'),
    'strimling-pontus': ('person', 'Pontus Strimling。Institute for Futures Studies。Cultural evolution 数理モデル。'),
    'van-lange-paul': ('person', 'Paul Van Lange。VU Amsterdam。SVO / interdependence theory の代表的研究者。'),
    'kuhlman-david': ('person', 'D. Michael Kuhlman。Delaware。SVO 古典研究者。'),
    'brewer-marilynn': ('person', 'Marilynn Brewer。Ohio State。depersonalized-trust と optimal distinctiveness 理論。'),
    'aoyama-gakuin-university': ('org', '青山学院大学。Kiyonari 透子の所属機関。Yamagishi 系の cooperation 研究拠点の一つ。'),
    'tamagawa-university-brain-science-institute': ('org', '玉川大学脳科学研究所。Yamagishi 系の 2014-2017 神経経済学研究の主拠点。fMRI と被験者プール。'),
    'hitotsubashi-university': ('org', '一橋大学 (国際企業戦略研究科)。Yamagishi の北大退職後の所属。'),
    'stanford-university': ('org', 'Stanford 大学。Karen Cook の所属。'),
    'kyoto-university': ('org', '京都大学。Yamagishi 系の心理学・精神医学コラボの一拠点。'),
    'kochi-university-of-technology': ('org', '高知工科大学。三船恒裕の所属。'),
    'australian-national-university': ('org', 'ANU。Platow Michael の所属。'),
    'university-of-sydney': ('org', 'Sydney 大学。Foddy Margaret の元所属。'),
    'university-of-washington': ('org', 'UW Seattle。Yamagishi が 1980年代に滞在、Cook の元所属。本Wikiの 1980-90 年代 Yamagishi 論文の所属機関。'),
    'waseda-university': ('org', '早稲田大学。Motoki Watabe の元所属。Watabe-Ban-Yamamoto 2011 fMRI 研究時の所属。'),
}

created = []
for slug, info in concepts_full.items():
    path = f'wiki/concepts/{slug}.md'
    if os.path.exists(path):
        continue
    tags = info["tags"]
    body = f'''---
title: "{info["title"]}"
tldr: "{info["tldr"]}"
date_created: {DATE}
date_modified: {DATE}
type: concept
tags: {tags}
sources: []
explored: false
confidence: medium
---

# {info["title"]}

{info["body"]}

## Counter-arguments

(要追加 - 後続 EXPLORE で論争点を整理する)

## Data gaps

各論文への精密な page-level 参照は未整備。OCR 完遂後の verification 要。
'''
    with open(path, 'w', encoding='utf-8') as f:
        f.write(body)
    created.append(('concept-full', slug))

for slug, desc in concepts_stub.items():
    path = f'wiki/concepts/{slug}.md'
    if os.path.exists(path):
        continue
    title = slug.replace('-', ' ').title()
    body = f'''---
title: "{title}"
tldr: "{desc[:200]}"
date_created: {DATE}
date_modified: {DATE}
type: concept
tags: [research, stub]
sources: []
explored: false
confidence: low
---

# {title}

{desc}

## Data gaps

スタブページ。出典精査と他概念とのクロスリンクが今後の EXPLORE 課題。
'''
    with open(path, 'w', encoding='utf-8') as f:
        f.write(body)
    created.append(('concept-stub', slug))

for slug, (etype, desc) in entities_stub.items():
    path = f'wiki/entities/{slug}.md'
    if os.path.exists(path):
        continue
    title = slug.replace('-', ' ').title()
    body = f'''---
title: "{title}"
tldr: "{desc[:200]}"
date_created: {DATE}
date_modified: {DATE}
type: entity
tags: [research, stub, {etype}]
sources: []
explored: false
confidence: low
---

# {title}

{desc}

## Data gaps

スタブページ。本人 (or 組織) の primary profile, 主要業績の Wiki 内位置付け、Motoki との接点が要整理。
'''
    with open(path, 'w', encoding='utf-8') as f:
        f.write(body)
    created.append((etype, slug))

print(f'\nTotal created: {len(created)}')
from collections import Counter
c = Counter(t for t, _ in created)
for k, v in c.items():
    print(f'  {k}: {v}')
