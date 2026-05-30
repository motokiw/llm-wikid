この記事は最終更新日から5年以上が経過しています。

- [ゲーム理論](https://qiita.com/tags/%e3%82%b2%e3%83%bc%e3%83%a0%e7%90%86%e8%ab%96)
- [囚人のジレンマ](https://qiita.com/tags/%e5%9b%9a%e4%ba%ba%e3%81%ae%e3%82%b8%e3%83%ac%e3%83%b3%e3%83%9e)
- [繰り返しゲーム](https://qiita.com/tags/%e7%b9%b0%e3%82%8a%e8%bf%94%e3%81%97%e3%82%b2%e3%83%bc%e3%83%a0)
- [数理解析](https://qiita.com/tags/%e6%95%b0%e7%90%86%e8%a7%a3%e6%9e%90)
- [ZD戦略](https://qiita.com/tags/zd%e6%88%a6%e7%95%a5)

3

最終更新日 投稿日 2020年07月06日

## 概要

ゼロ行列式戦略（Zero-determinant strategies）（以下，ZD戦略）は，PressとDyson\[1\]によって2012年に発見されたゲーム理論の繰り返しゲームにおける新しいクラスの戦略です．

ZD戦略は， **相手がどんな戦略をとっても相手に線形の利得関係を強いることができる戦略** です．この性質から，ZD戦略は， **相手の得点を固定したり** （図左）， **相手に絶対負けなかったり** （図右）する戦略をその特殊ケースとして含みます．詳しくは私の別の記事（ [ゼロ行列式戦略（Zero-determinant strategies）のまとめ（Qiita）](https://qiita.com/igenki/items/1f977e842134b3ace7c7) ）をご覧ください．

[![zd-768x515.jpg](https://qiita-image-store.s3.ap-northeast-1.amazonaws.com/0/663791/180c5677-ccb5-c083-5e6b-510579438185.jpeg)](https://qiita-user-contents.imgix.net/https%3A%2F%2Fqiita-image-store.s3.ap-northeast-1.amazonaws.com%2F0%2F663791%2F180c5677-ccb5-c083-5e6b-510579438185.jpeg?ixlib=rb-4.0.0&auto=format&gif-q=60&q=75&s=1dd865af0d7727ad1d19eb9425e7a1e0)

PressとDysonによるZD戦略は，いくらゲームを繰り返しても利得（ゲームで得られる得点）が\_\_割り引かれない\_\_設定で発見されたものでした．この設定は，いますぐもらえる100万円が10年後にもらえる100万円と同じ価値を持つことに相当します．しかし、現実的には，いますぐ100万円をもらえたほうが，10年後にもらえるよりも嬉しいものですから， **将来の利得を割り引いて考える** ことは，より妥当と考えられます．

我々の論文では，そういう **将来の利得を割り引いて考える（割引因子がある）繰り返しゲームでもZD戦略が存在する** ことを数理的に示しました\[2\]．本記事では，この内容について解説します．

## モデル

いきなりモデルと言っても伝わらないかもしれません．考える対象（ここでは2人のプレイヤーが繰り返しゲームをしている状況）を数理的に表現するということです．まだ良くわかりませんので，具体的に記していきます．

## 囚人のジレンマゲーム

- 2人のプレイヤー $X$ と $Y$ は，以下の利得行列で表される囚人のジレンマゲームを無限回繰り返します [^1] ．ただし，将来の利得は割り引かれます（後述）．各プレイヤーは，各ラウンドで協力（ $C$: Cooperate）または裏切り（ $D$: Defect）の行動（戦略と呼びます）が取れます．
	- プレイヤー $X$ と $Y$ がお互い $C$ を選べば，プレイヤー $X$ は $R$ の得点を得る．
		- プレイヤー $X$ が $C$ ， $Y$ が $D$ を選べば，プレイヤー $X$ は $S$ の得点を得る．
		- プレイヤー $X$ が $D$ ， $Y$ が $C$ を選べば，プレイヤー $X$ は $T$ の得点を得る．
		- プレイヤー $X$ と $Y$ がお互い $D$ を選べば，プレイヤー $X$ は $P$ の得点を得る．
$$
\begin{matrix}C & D\end{matrix} \\ \begin{matrix}C \\ D\end{matrix} & \left(\right. \begin{matrix}R & S \\ T & P\end{matrix} \left.\right)
$$
- 得点の大小関係は， $T > R > P > S$ となります． $T > R$ ， $P > S$ なので， $X$ は， $Y$ が $C$ と $D$ のどちらを選んでも $D$ を選ぶほうが得点が高いです．
- また $2 R > T + S$ とします．これは繰り返しゲームで，お互い $C$ を選ぶ方が，交互に相手と違う戦略を出し続けるよりも得点が高いことを保証するためです．

## 戦略

2人のプレイヤーは，それぞれある戦略を持って囚人のジレンマゲームをします．ここでは，プレイヤーは記憶1戦略（Memory-one strategy）を用いるものとします．記憶1戦略とは，前回のラウンドでの自分と相手の戦略に従って，今回のラウンドでの自分の戦略を決定するということです．記憶1戦略は具体的には以下のように表現されます．

- $X$ の戦略： $\mathbf{\mathit{p}} = \left(\right. p_{C C} , p_{C D} , p_{D C} , p_{D D} ; p_{0} \left.\right)$
	- $p_{C C}$ ：前回の戦略が自分も相手も $C$ だった時に今回 $C$ を出す確率
		- $p_{C D}$ ：前回の自分の戦略が $C$ ，相手の戦略が $D$ だった時に今回 $C$ を出す確率
		- $p_{D C}$ ：前回の自分の戦略が $D$ ，相手の戦略が $C$ だった時に今回 $C$ を出す確率
		- $p_{D D}$ ：前回の戦略が自分も相手も $D$ だった時に今回 $C$ を出す確率
		- $p_{0}$ ：初回の0ラウンド目で協力する確率
- $Y$ の戦略： $\mathbf{\mathit{q}} = \left(\right. q_{C C} , q_{C D} , q_{D C} ; q_{D D} , q_{0} \left.\right)$
	- $\mathbf{\mathit{q}}$ も $\mathbf{\mathit{p}}$ と同様に各状態の時に協力する確率を表します．

## 遷移確率行列と期待利得

2人のプレイヤーがゲームをした時の遷移確率は次の行列で与えられます．

$$
M = \left(\right. p_{C C} q_{C C} & p_{C C} \left(\right. 1 - q_{C C} \left.\right) & \left(\right. 1 - p_{C C} \left.\right) q_{C C} & \left(\right. 1 - p_{C C} \left.\right) \left(\right. 1 - q_{C C} \left.\right) \\ p_{C D} q_{D C} & p_{C D} \left(\right. 1 - q_{D C} \left.\right) & \left(\right. 1 - p_{C D} \left.\right) q_{D C} & \left(\right. 1 - p_{C D} \left.\right) \left(\right. 1 - q_{D C} \left.\right) \\ p_{D C} q_{C D} & p_{D C} \left(\right. 1 - q_{C D} \left.\right) & \left(\right. 1 - p_{D C} \left.\right) q_{C D} & \left(\right. 1 - p_{D C} \left.\right) \left(\right. 1 - q_{C D} \left.\right) \\ p_{D D} q_{D D} & p_{D D} \left(\right. 1 - q_{D D} \left.\right) & \left(\right. 1 - p_{D D} \left.\right) q_{D D} & \left(\right. 1 - p_{D D} \left.\right) \left(\right. 1 - q_{D D} \left.\right) \left.\right)
$$
- 1行1列目が示すのは，お互いに $C$ という状態から，またお互いに $C$ へと遷移する確率です．1行2列目が示すのは，お互いに $C$ という状態から， $X$ が $C$ ， $Y$ が $D$ へと遷移する確率です．他の要素も同様にして見ます．
- ラウンド $t$ $\left(\right. t \geq 0 \left.\right)$ での2人のプレイヤーの状態の確率分布を以下のように表します．
$$
\mathbf{\mathit{v}} \left(\right. t \left.\right) = \left(\right. v_{C C} \left(\right. t \left.\right) , v_{C D} \left(\right. t \left.\right) , v_{D C} \left(\right. t \left.\right) , v_{D D} \left(\right. t \left.\right) \left.\right)
$$
- $\mathbf{\mathit{v}} \left(\right. 0 \left.\right)$ は， $\mathbf{\mathit{v}} \left(\right. 0 \left.\right) = \left(\right. p_{0} q_{0} , p_{0} \left(\right. 1 - q_{0} \left.\right) , \left(\right. 1 - p_{0} \left.\right) q_{0} , \left(\right. 1 - p_{0} \left.\right) \left(\right. 1 - q_{0} \left.\right) \left.\right)$ と表すことができます．
- $\mathbf{\mathit{S}}_{X} = \left(\right. R , S , T , P \left.\right)$ とすると，ラウンド $t$ での $X$ の利得の期待値 $\pi_{X} \left(\right. t \left.\right)$ は， $\pi_{X} \left(\right. t \left.\right) = \mathbf{\mathit{v}} \left(\right. t \left.\right) \mathbf{\mathit{S}}_{S}^{\top}$ となります．
- ここで，やっと **割引因子 $w$ ($0 < w < 1$)が登場** します． $w = 1$ なら将来の利得が全く割り引かれないケースで文献\[1\]の状況． $w = 0$ なら，初回（ラウンド $t = 0$ ）以外の利得が0のケースなので，繰り返しのない，1回限り（One-shot）のゲームと同じです． $w$ は次ラウンドもゲームが継続する確率と考えることもできます．我々が考えるのは， $0 < w < 1$ のケースです．
- 以上より， $X$ の1回のラウンドあたりでの利得の期待値は，以下で表せます．  
	$$
	\pi_{X} = \left(\right. 1 - w \left.\right) \sum_{t = 0}^{\infty} w^{t} \mathbf{\mathit{v}} \left(\right. t \left.\right) \mathbf{\mathit{S}}_{X}^{\top}
	$$
- これに， $\mathbf{\mathit{v}} \left(\right. t \left.\right) = \mathbf{\mathit{v}} \left(\right. t - 1 \left.\right) \mathbf{\mathit{M}} = \mathbf{\mathit{v}} \left(\right. 0 \left.\right) \mathbf{\mathit{M}}^{t}$ を代入すると以下が得られます．ここで， $I$ は $4 \times 4$ の単位行列です．
$$
\pi_{X} & = \left(\right. 1 - w \left.\right) \mathbf{\mathit{v}} \left(\right. 0 \left.\right) \sum_{t = 0}^{\infty} \left(\right. w M \left.\right)^{t} \mathbf{\mathit{S}}_{X}^{\top} \\ = \left(\right. 1 - w \left.\right) \mathbf{\mathit{v}} \left(\right. 0 \left.\right) \left(\right. I - w M \left.\right)^{- 1} \mathbf{\mathit{S}}_{X}^{\top}
$$
- 同様に， $\mathbf{\mathit{S}}_{Y} = \left(\right. R , T , S , P \left.\right)$ とすると $Y$ の1回のラウンドあたりの利得の期待値は以下で得られます．
$$
\pi_{Y} = \left(\right. 1 - w \left.\right) \mathbf{\mathit{v}} \left(\right. 0 \left.\right) \left(\right. I - w M \left.\right)^{- 1} \mathbf{\mathit{S}}_{Y}^{\top}
$$

## ZD戦略の発見

やっと準備が整いました．割引因子 $w$ ありの状態でZD戦略があるかどうかを探していきます．ZD戦略とは，具体的には，相手の戦略に関わらず，以下の式を満たす戦略です．プレイヤー $X$ が以下の式を満たす戦略をとれば，相手に線形の利得関係を強いることができます．

$$
\alpha \pi_{X} + \beta \pi_{Y} + \gamma = 0
$$

ここで $\alpha , \beta , \gamma$ は適当な係数です．

$\pi_{X} = - \frac{\beta}{\alpha} \pi_{Y} - \frac{\gamma}{\alpha}$ となり，利得の関係が直線となります．相手の戦略に関係なく，この式を満たすような戦略 $\mathbf{\mathit{p}}$ はあるのか？　が知りたいことです．この問題に対して，我々は以下のようなシンプルな方法で挑みました．

1. $\mathbf{\mathit{p}}$ がZD戦略だと仮定する．そうすると， $Y$ のいくつかの代表的な戦略 $\mathbf{\mathit{q}}$ （例えば，ALLC： $\mathbf{\mathit{q}} = \left(\right. 1 , 1 , 1 , 1 \left.\right)$ ，ALLD： $\mathbf{\mathit{q}} = \left(\right. 0 , 0 , 0 , 0 \left.\right)$ ，TFT： $\mathbf{\mathit{q}} = \left(\right. 1 , 0 , 1 , 0 \left.\right)$ など）に対して $\pi_{X}$ と $\pi_{Y}$ は，以下の図のように直線関係を満たさなければならない．これは， $X$ の戦略 $\mathbf{\mathit{p}}$ に課されるべき必要条件を与えます． [![ZD-DerivationIdea.png](https://qiita-image-store.s3.ap-northeast-1.amazonaws.com/0/663791/2275ebe7-ee1c-4a84-822f-9758a4081eeb.png)](https://qiita-user-contents.imgix.net/https%3A%2F%2Fqiita-image-store.s3.ap-northeast-1.amazonaws.com%2F0%2F663791%2F2275ebe7-ee1c-4a84-822f-9758a4081eeb.png?ixlib=rb-4.0.0&auto=format&gif-q=60&q=75&s=e22edf39eca44c9ff43525452ebd8c27)
2. 得られた $\mathbf{\mathit{p}}$ を用いて，必要条件がさらに十分条件であるかも計算した．その結果，実際そうだったので，得られた $\mathbf{\mathit{p}}$ がALLC： $\mathbf{\mathit{q}} = \left(\right. 1 , 1 , 1 , 1 \left.\right)$ ，ALLD： $\mathbf{\mathit{q}} = \left(\right. 0 , 0 , 0 , 0 \left.\right)$ ，TFT： $\mathbf{\mathit{q}} = \left(\right. 1 , 0 , 1 , 0 \left.\right)$ などに対してだけでなく， $Y$ のあらゆる戦略 $\mathbf{\mathit{q}}$ に対して線形の利得関係を強いることができるZD戦略であるということがわかりました．

1と2の計算は大変（難しいという意味ではなく，変数が多くてややこしいという意味．Mathematicaの力を借りました）だったのですが，なんとか無事にZD戦略が見つかってよかったです．

得られた割引因子ありでのZD戦略は，

$$
w p_{C C} - 1 + p_{0} \left(\right. 1 - w \left.\right) = \alpha R + \beta R + \gamma w p_{C D} - 1 + p_{0} \left(\right. 1 - w \left.\right) = \alpha S + \beta T + \gamma w p_{D C} + p_{0} \left(\right. 1 - w \left.\right) = \alpha T + \beta S + \gamma w p_{D D} + p_{0} \left(\right. 1 - w \left.\right) = \alpha P + \beta P + \gamma
$$

となりました． $w = 1$ の時，これはPressとDyson\[1\]のZD戦略と一致します．

この時は，必要条件から十分条件を確かめるという方法で見つけましたが，後にPressとDysonがやったように「行列式を0にする」という条件（それが，ゼロ行列式戦略という名の由来）からも同じように割引因子ありでのZD戦略を見つけることができるということがわかりました\[3\] [^2] ．

割引因子ありでのZD戦略の数値例を示しておきます．これは，ZD戦略の特殊ケースであるEqualizer戦略で，相手の得点を固定することができます．割引因子が $w = 4 / 5$ で $\left(\right. T , R , P , S \left.\right) = \left(\right. 5 , 3 , 1 , 0 \left.\right)$ の時， $\mathbf{\mathit{p}} = \left(\right. 4 / 5 , 1 / 10 , 3 / 5 , 1 / 4 ; 1 \left.\right)$ というEqualizer戦略は，ランダムに生成した1,000戦略，ALLC（青点），ALLD（赤点）で設定された相手 $Y$ （合計1,002戦略）に対して，その得点を $\pi_{Y} = 17 / 7 \approx 2.42857$ に固定できていることが分かります．  
[![discountZD.png](https://qiita-image-store.s3.ap-northeast-1.amazonaws.com/0/663791/8d01bb2d-c325-7270-8af8-8bce905a987a.png)](https://qiita-user-contents.imgix.net/https%3A%2F%2Fqiita-image-store.s3.ap-northeast-1.amazonaws.com%2F0%2F663791%2F8d01bb2d-c325-7270-8af8-8bce905a987a.png?ixlib=rb-4.0.0&auto=format&gif-q=60&q=75&s=610dddef22527035158bda6f2c8bceb9)

## その他の結果

\[2\]の論文では，割引因子ありのZD戦略の発見だけではなく，以下の2つも解析的に示しました．

1. ZD戦略だけでなく $\mathbf{\mathit{p}} = \left(\right. r , r , r , r \left.\right)$ $\left(\right. 0 \leq r \leq 1 \left.\right)$ で表される無条件戦略（ $r = 1$ ならALLCで $r = 0$ ならALLDなので，無条件戦略はこれらを含みます）も相手に線形の利得関係を強いれること，さらに言うと線形の利得関係を強いれるのはZD戦略と無条件戦略の2種類のみであること．
2. ZD戦略の代表的な部分戦略であるEqualizer，Extortioner，Generous戦略の3種類について，それらが存在できる $w$ の閾値を導出したこと．

## 関連情報

本記事との関連情報は以下をご覧ください．

- 「ZD戦略とは何か」など，この戦略に関する一般的な情報については以前私が書いた以下のまとめをご参照ください．
	- [ゼロ行列式戦略（Zero-determinant strategies）のまとめ（Qiita）](https://qiita.com/igenki/items/1f977e842134b3ace7c7)
		- （より詳しい情報） [ゼロ行列式戦略（Zero-determinant strategies）のまとめ](https://wwp.shizuoka.ac.jp/ichinose/research/zero-determinant-strategies/)
- ZD戦略に関するPythonプログラムに興味がある方は， [@azumi17](https://qiita.com/azumi17 "azumi17") さんの以下の2記事をご覧ください．
	- [囚人のジレンマゲームの相手を搾取する戦略（Qiita）](https://qiita.com/azumi17/items/7f02e13020a9639e290e)
		- [見間違えのある囚人のジレンマゲームをPythonで実装してみた（Qiita）](https://qiita.com/azumi17/items/8513107c24b467f3f99d)

## 参考文献

1. W. H. Press, F. J. Dyson, [Iterated Prisoner’s Dilemma contains strategies that dominate any evolutionary opponent](https://doi.org/10.1073/pnas.1206569109), Proc. Natl. Acad. Sci. USA 109, 10409–10413, 2012.
2. G. Ichinose, N. Masuda, [Zero-determinant strategies in finitely repeated games](https://doi.org/10.1016/j.jtbi.2017.11.002), J. Theor. Biol. 438, 61-77, 2018.
3. A. Mamiya and G. Ichinose, [Zero-determinant strategies under observation errors in repeated games](https://doi.org/10.1101/2020.01.17.910190), bioRxiv, 2020 (under review).

[0](#comments)

コメント一覧へ移動

X（Twitter）でシェアする

Facebookでシェアする

はてなブックマークに追加する

新規登録して、もっと便利にQiitaを使ってみよう

1. あなたにマッチした記事をお届けします
2. 便利な情報をあとで効率的に読み返せます
3. ダークテーマを利用できます
[ログインすると使える機能について](https://help.qiita.com/ja/articles/qiita-login-user)

[^1]: ここでは，プレイヤー $X$ の得点を示します． $X$ と $Y$ の文字を入れ替えれば，それが $Y$ の得点となります．

[^2]: 文献\[3\]に関する [日本語の情報](https://azm17.github.io/ZD_Discount/) もあります．