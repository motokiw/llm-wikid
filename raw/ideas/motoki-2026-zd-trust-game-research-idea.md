# Motoki 2026 - ZD 戦略を信頼ゲーム変換に拡張するアイディア

Captured: 2026-05-26 (07 - QUEUE/RESEACH-2026-5-26.txt から転記)

---

## 元の生メモ (Motoki の文)

> アクセルロッドの囚人のジレンマ選手権をAIでシミュレートする研究をしてみたいと思っていたが、少しスコープを変えたい。
> 反復囚人のジレンマにおけるZD戦略はある条件のもとで、ゲームを最後通牒ゲームに変換します。
> 同様にこの反復囚人のジレンマで、ある戦略が、ゲームを信頼ゲームに変換することを数学的に示し、
> それとZD戦略との関係を探る研究をしたい

## 経緯

2026-05-21 に「Axelrod IPD 選手権を AI (LLM) でシミュレートする」研究アイディアを QUEUE に投入 (旧版 RESEACH-2026-5-21.txt、本日 ARCHIVE 済み)。1週間で本人が再考し、5/26 に **スコープを ZD 戦略 × 信頼ゲーム変換の数学的研究に変更**。LLM シミュレーション部分は派生 (応用) 研究として後段に残す方針。

## 思考の骨格

1. Press & Dyson (2012, *PNAS*) で発見された **ZD 戦略 (Zero-Determinant strategies)** は、反復囚人のジレンマ (IPD) において、1人の戦略選択でゲーム構造を変換できる。特に extortion ZD は IPD を **最後通牒ゲーム (Ultimatum Game) と同型**にする。
2. 同様の論法で、IPD を **信頼ゲーム (Trust Game)** に変換する戦略は存在するか? 数学的に示せるか?
3. 仮に存在する場合、その戦略は ZD 戦略族の **内側** (ZD のサブクラス) か、**外側** (ZD と並列の別クラス) か?
4. 上記の数学的結果が、Yamagishi の emancipation theory of trust と理論的にどう繋がるか?
5. LLM 群で実装してトーナメント実験できるか?

## なぜ Motoki がやる価値があるか

- 信頼研究の社会心理学者 (山岸系譜) として、変換先ゲーム (Trust Game) の振る舞い・解釈に独自の解像度を持つ
- 同時に [[axelrod-robert|Axelrod]] 系の協力進化研究の文脈も把握
- LLM × ゲーム理論への参入意欲 ([[motoki-2026-axelrod-ai-pd-tournament-research-idea]] スレッド)
- これら3つを単一の数理問題に統合できる研究者は世界的にも稀少

## TODO

- [ ] Press & Dyson (2012) PDF を raw/papers/ に取り寄せ精読
- [ ] Stewart & Plotkin (2013) PDF を取り寄せ精読
- [ ] Hilbe et al. 2013-2015 系列 (3-5本) のサーベイ
- [ ] Akin (2015) の ZD 戦略 characterization 論文を確認
- [ ] 信頼ゲームの payoff 行列を Press-Dyson の証明フォーマットに乗せる試作
- [ ] 数学側の共著候補リスト (Sunway / 日本国内 / マレーシア国内の応用数学者)
- [ ] 6ヶ月中間ゴール: 11/30 までに proof of concept ノート

---

> Status: raw idea, not yet compiled to wiki/sources/. Compiled summary lives at [[motoki-2026-zd-trust-game-research-idea]] (sources page).
