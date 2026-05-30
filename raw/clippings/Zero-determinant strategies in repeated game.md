**繰り返しゲームにおけるZero-determinant戦略**

Zero-determinant strategies in repeated games

間宮 安曇  
静岡大学 大学院総合科学技術研究科 工学専攻 数理システム工学コース

本稿の内容は，A. Mamiya and G. Ichinose, [Zero-determinant strategies under observation errors in repeated games](https://doi.org/10.1101/2020.01.17.910190), 2020（Under Review）で示したZero-determinant（ZD）戦略の導出方法について解説していきます．上の論文では，割引因子（Discount factor）と観測エラー（Observation error）を仮定し，いろいろ解析していますが，本題とはあまり関係ないので，ここでは観測エラーは考えないこととします．観測エラーを仮定する場合でも，遷移行列 $M$ が変わるだけなので，すぐに適用可能です．この論文で，私が最も重要だと考えている結果は，今回説明するように，割引因子を仮定した繰り返しゲームにおいても， **利得の期待値を行列式という数式で記述できた** いうことです．このことによって，割引因子付繰り返しゲームでも，PressとDysonらが示したZD戦略の導出ができるようになりました．また，その後の研究でPressらの行列式を使って，研究されてきたものがいくつかあります．最近の私たちの研究では，観測エラーを仮定した場合（割引因子なし）で，その行列式を使って，解析を行ってきました（ [https://doi.org/10.1016/j.jtbi.2019.06.009](https://doi.org/10.1016/j.jtbi.2019.06.009) ）．今回の割引因子付繰り返しゲームにおける私たちの発見で，この解析をさらに観測エラー＆割引因子付繰り返しゲームにも適用することができました．したがって，今回解説する内容は，ZD戦略の研究をより発展させることができると考えています．

## 1 繰り返し囚人のジレンマゲーム

２人プレイヤーi $\in \left{\right. X , Y \left.\right}$ の繰り返し囚人のジレンマゲームを考える．ゲームのそれぞれのラウンドで，プレイヤーは，協力（C）か裏切り（D）の行動を選ぶ．プレイヤーの利得は，自分と相手の行動によって決まる．利得行列は

|  | C | D |
| --- | --- | --- |
| C | R | S |
| D | T | P |

で与えられる．繰り返し囚人のジレンマゲームを考えているので， $T > R > P > S$ と $2 R > T + S$ を仮定する．このゲームを無限期にわたって繰り返す． プレイヤーの戦略は，Memory-one戦略であると仮定する．この戦略は，前回の自分と相手の行動から今回の行動を確率的に決定する．したがって，プレイヤー $X$ の戦略は， 
$$
(\text{1}) \mathbf{\mathit{p}} = \left(\right. p_{C C} , p_{C D} , p_{D C} , p_{D D} ; p_{0} \left.\right)
$$
 と定義する（ $0 \leq p_{i} \leq 1 , \in \left{\right. 0 , C C , C D , D C , D D \left.\right}$ ）． $p_{C C}$ は前回のラウンドで $X$ と $Y$ が協力したとき，今回， $X$ が協力する確率である． $p_{C D}$ は前回のラウンドで $X$ が協力で， $Y$ が裏切りのとき，今回， $X$ が協力する確率である． $p_{D C}$ は前回のラウンドで $X$ が裏切り， $Y$ が協力したとき，今回， $X$ が協力する確率である． $p_{D D}$ は前回のラウンドで $X$ と $Y$ が裏切りであったとき，今回， $X$ が協力する確率である． $p_{0}$ は初期ラウンドで協力する確率である．同様に，プレイヤー $Y$ の戦略は， 
$$
(\text{2}) \mathbf{\mathit{q}} = \left(\right. q_{C C} , q_{C D} , q_{D C} , q_{D D} ; q_{0} \left.\right)
$$
 と定義する．

## 2 Zero-determinant戦略の導出

繰り返しゲームの初期ラウンドを $t = 0$ とする．また，プレイヤーの戦略はMemory-one戦略を使っているので， $t \left(\right. t \geq 0 \left.\right)$ 期目の2人プレイヤーのゲームの状態は， 
$$
(\text{3}) \mathbf{\mathit{v}} \left(\right. t \left.\right) = \left(\right. v_{C C} \left(\right. t \left.\right) , v_{C C} \left(\right. t \left.\right) , v_{C C} \left(\right. t \left.\right) , v_{C C} \left(\right. t \left.\right) \left.\right)
$$
 で与えられる． $v_{C C} \left(\right. t \left.\right)$ は， $t$ 期目で， $X$ と $Y$ が両方ともCであった確率， $v_{C D} \left(\right. t \left.\right)$ は， $X$ がC， $Y$ がDであった確率， $v_{D C} \left(\right. t \left.\right)$ は， $X$ がD， $Y$ がCであった確率， $v_{D D} \left(\right. t \left.\right)$ は， $X$ がD， $Y$ がDであった確率である．また，初期状態は式 $(\text{3})$ より 
$$
(\text{4}) \mathbf{\mathit{v}} \left(\right. 0 \left.\right) = \left(\right. p_{0} q_{0} , p_{0} \left(\right. 1 - q_{0} \left.\right) , \left(\right. 1 - p_{0} \left.\right) q_{0} , \left(\right. 1 - p_{0} \left.\right) \left(\right. 1 - q_{0} \left.\right) \left.\right)
$$
 で与えられる．プレイヤー $X$ の利得行列を $\mathbf{\mathit{S}}_{X} = \left(\right. R , S , T , P \left.\right)$ とする（プレイヤー $X$ の利得行列を $\mathbf{\mathit{S}}_{Y} = \left(\right. R , T , S , P \left.\right)$ とする）と， $t$ 期目での利得は， $\mathbf{\mathit{v}} \left(\right. t \left.\right) \mathbf{\mathit{S}}_{X}^{T}$ で計算できる．したがって，プレイヤー $X$ の割引平均利得は， 
$$
(\text{5}) s_{X} = \left(\right. 1 - \delta \left.\right) \sum_{t = 0}^{\infty} \delta^{t} \mathbf{\mathit{v}} \left(\right. t \left.\right) \mathbf{\mathit{S}}_{X}^{T}
$$
 となる（ $0 < \delta < 1$ ）．また，ゲームの状態遷移行列は， 
$$
(\text{6}) M = \left(\right. \begin{matrix}p_{C C} q_{C C} & p_{C C} \left(\right. 1 - q_{C C} \left.\right) & \left(\right. 1 - p_{C C} \left.\right) q_{C C} & \left(\right. 1 - p_{C C} \left.\right) \left(\right. 1 - q_{C C} \left.\right) \\ p_{C D} q_{D C} & p_{C D} \left(\right. 1 - q_{D C} \left.\right) & \left(\right. 1 - p_{C D} \left.\right) q_{D C} & \left(\right. 1 - p_{C D} \left.\right) \left(\right. 1 - q_{D C} \left.\right) \\ p_{D C} q_{C D} & p_{D C} \left(\right. 1 - q_{C D} \left.\right) & \left(\right. 1 - p_{D C} \left.\right) q_{D C} & \left(\right. 1 - p_{D C} \left.\right) \left(\right. 1 - q_{C D} \left.\right) \\ p_{D D} q_{D D} & p_{D D} \left(\right. 1 - q_{D D} \left.\right) & \left(\right. 1 - p_{D D} \left.\right) q_{D D} & \left(\right. 1 - p_{D D} \left.\right) \left(\right. 1 - q_{D D} \left.\right)\end{matrix} \left.\right)
$$
 である．遷移行列 $M$ のそれぞれの行と列は，前回のゲームの状態と次の状態を表している．よって， $t$ 期目でのゲームの状態は，遷移行列 $M$ を使うと， 
$$
(\text{7}) \mathbf{\mathit{v}} \left(\right. t \left.\right) = \mathbf{\mathit{v}} \left(\right. 0 \left.\right) M^{t}
$$
 と表せる．これを式 $(\text{5})$ に代入すると， 
$$
(\text{8}) \begin{matrix}s_{X} & = \left(\right. 1 - \delta \left.\right) \mathbf{\mathit{v}} \left(\right. 0 \left.\right) \sum_{t = 0}^{\infty} \left(\right. \delta M \left.\right)^{t} \mathbf{\mathit{S}}_{X}^{T} \\ = \left(\right. 1 - \delta \left.\right) \mathbf{\mathit{v}} \left(\right. 0 \left.\right) \left(\right. I - \delta M \left.\right)^{- 1} \mathbf{\mathit{S}}_{X}^{T}\end{matrix}
$$
 が得られる．ここで， 
$$
(\text{9}) \mathbf{\mathit{v}}^{T} \equiv \left(\right. v_{1} , v_{2} , v_{3} , v_{4} \left.\right) = \left(\right. 1 - \delta \left.\right) \mathbf{\mathit{v}} \left(\right. 0 \left.\right) \left(\right. I - \delta M \left.\right)^{- 1}
$$
 とおく．これは，平均分布と呼ばれる．また，以下のように行列を定義する． 
$$
(\text{10}) \mathbf{\mathit{M}}_{0} \equiv \left(\right. \begin{matrix}p_{0} q_{0} & p_{0} \left(\right. 1 - q_{0} \left.\right) & \left(\right. 1 - p_{0} \left.\right) q_{0} & \left(\right. 1 - p_{0} \left.\right) \left(\right. 1 - q_{0} \left.\right) \\ p_{0} q_{0} & p_{0} \left(\right. 1 - q_{0} \left.\right) & \left(\right. 1 - p_{0} \left.\right) q_{0} & \left(\right. 1 - p_{0} \left.\right) \left(\right. 1 - q_{0} \left.\right) \\ p_{0} q_{0} & p_{0} \left(\right. 1 - q_{0} \left.\right) & \left(\right. 1 - p_{0} \left.\right) q_{0} & \left(\right. 1 - p_{0} \left.\right) \left(\right. 1 - q_{0} \left.\right) \\ p_{0} q_{0} & p_{0} \left(\right. 1 - q_{0} \left.\right) & \left(\right. 1 - p_{0} \left.\right) q_{0} & \left(\right. 1 - p_{0} \left.\right) \left(\right. 1 - q_{0} \left.\right)\end{matrix} \left.\right)
$$
 $v_{1} + v_{2} + v_{3} + v_{4} = 1$ であるので， $\mathbf{\mathit{v}} \left(\right. 0 \left.\right) = \mathbf{\mathit{v}}^{T} M_{0}$ が成り立つ．式 $(\text{9})$ について， $\mathbf{\mathit{v}} \left(\right. 0 \left.\right) = \mathbf{\mathit{v}}^{T} M_{0}$ を代入し，両辺に右から $\left(\right. I - \delta M \left.\right)$ をかけると， 
$$
(\text{11}) \mathbf{\mathit{v}}^{T} \left(\right. I - \delta M \left.\right) = \mathbf{\mathit{v}}^{T} M_{0}
$$
 が得られる\\cite{MamiyaIchinose2020bioRxiv}．式 $(\text{11})$ と $M^{′} \equiv \delta M + \left(\right. 1 - \delta \left.\right) M_{0} - I$ とする． $A d j \left(\right. M^{′} \left.\right)$ の4行目をベクトルとして， $\mathbf{\mathit{u}}$ とおくと，Press-Dysonが行った操作によって， $\mathbf{\mathit{u}}$ と任意のベクトル $\mathbf{\mathit{f}} = \left(\right. f_{1} , f_{2} , f_{3} , f_{4} \left.\right)$ の内積は， 
$$
(\text{12}) \mathbf{\mathit{u}} \cdot \mathbf{\mathit{f}} = \left|\right. \begin{matrix}\delta p_{1} q_{1} - 1 + p_{0} q_{0} \left(\right. 1 - \delta \left.\right) & \delta p_{1} - 1 + p_{0} \left(\right. 1 - \delta \left.\right) & \delta q_{1} - 1 + q_{0} \left(\right. 1 - \delta \left.\right) & f_{1} \\ \delta p_{2} q_{3} + p_{0} q_{0} \left(\right. 1 - \delta \left.\right) & \delta p_{2} - 1 + p_{0} \left(\right. 1 - \delta \left.\right) & \delta q_{3} + q_{0} \left(\right. 1 - \delta \left.\right) & f_{2} \\ \delta p_{3} q_{2} + p_{0} q_{0} \left(\right. 1 - \delta \left.\right) & \delta p_{3} + p_{0} \left(\right. 1 - \delta \left.\right) & \delta q_{2} - 1 + q_{0} \left(\right. 1 - \delta \left.\right) & f_{3} \\ \delta p_{4} q_{4} + p_{0} q_{0} \left(\right. 1 - \delta \left.\right) & \delta p_{4} + p_{0} \left(\right. 1 - \delta \left.\right) & \delta q_{4} + q_{0} \left(\right. 1 - \delta \left.\right) & f_{4}\end{matrix} \left|\right. \equiv D \left(\right. \mathbf{\mathit{p}} , \mathbf{\mathit{q}} , \mathbf{\mathit{f}} \left.\right)
$$
 と書ける．さらに，式 $(\text{12})$ を正規化すると，平均分布 $\mathbf{\mathit{v}}$ と $\mathbf{\mathit{f}}$ の内積が得られる．したがって，プレイヤーXの期待利得は 
$$
(\text{13}) s_{X} = \mathbf{\mathit{v}} \cdot \mathbf{\mathit{S}}_{X} = \frac{\mathbf{\mathit{u}} \cdot \mathbf{\mathit{S}}_{X}}{\mathbf{\mathit{u}} \cdot 1} = \frac{D \left(\right. \mathbf{\mathit{p}} , \mathbf{\mathit{q}} , \mathbf{\mathit{S}}_{X} \left.\right)}{D \left(\right. \mathbf{\mathit{p}} , \mathbf{\mathit{q}} , 1 \left.\right)}
$$
 となる．同様に，プレイヤーYでは， 
$$
(\text{14}) s_{Y} = \mathbf{\mathit{v}} \cdot \mathbf{\mathit{S}}_{Y} = \frac{\mathbf{\mathit{u}} \cdot \mathbf{\mathit{S}}_{Y}}{\mathbf{\mathit{u}} \cdot 1} = \frac{D \left(\right. \mathbf{\mathit{p}} , \mathbf{\mathit{q}} , \mathbf{\mathit{S}}_{Y} \left.\right)}{D \left(\right. \mathbf{\mathit{p}} , \mathbf{\mathit{q}} , 1 \left.\right)}
$$
 となる． $s_{X}$ と $s_{Y}$ を線形結合すると，行列式の性質から 
$$
(\text{15}) \alpha s_{X} + \beta s_{Y} + \gamma = \frac{D \left(\right. \mathbf{\mathit{p}} , \mathbf{\mathit{q}} , \alpha \mathbf{\mathit{S}}_{X} + \beta \mathbf{\mathit{S}}_{Y} + \gamma 1 \left.\right)}{D \left(\right. \mathbf{\mathit{p}} , \mathbf{\mathit{q}} , 1 \left.\right)}
$$
 と表せる．ここで，相手の戦略にかかわらず， $D \left(\right. \mathbf{\mathit{p}} , \mathbf{\mathit{q}} , \alpha \mathbf{\mathit{S}}_{X} + \beta \mathbf{\mathit{S}}_{Y} + \gamma 1 \left.\right) = 0$ を成り立たせることができたとき， 
$$
(\text{16}) \alpha s_{X} + \beta s_{Y} + \gamma = 0
$$
 の関係を強いることができる．つまり，自分と相手の利得の期待値の関係が線形にさせることができる．また，式 $(\text{15})$ の右辺の分子は以下の行列式の形で与えられる． 
$$
(\text{17}) \begin{matrix}D \left(\right. \mathbf{\mathit{p}} , \mathbf{\mathit{q}} , \alpha \mathbf{\mathit{S}}_{X} + \beta \mathbf{\mathit{S}}_{Y} + \gamma 1 \left.\right) = \\ \left|\right. \begin{matrix}\delta p_{1} q_{1} - 1 + p_{0} q_{0} \left(\right. 1 - \delta \left.\right) & \delta p_{1} - 1 + p_{0} \left(\right. 1 - \delta \left.\right) & \delta q_{1} - 1 + q_{0} \left(\right. 1 - \delta \left.\right) & \alpha R + \beta R + \gamma \\ \delta p_{2} q_{3} + p_{0} q_{0} \left(\right. 1 - \delta \left.\right) & \delta p_{2} - 1 + p_{0} \left(\right. 1 - \delta \left.\right) & \delta q_{3} + q_{0} \left(\right. 1 - \delta \left.\right) & \alpha S + \beta T + \gamma \\ \delta p_{3} q_{2} + p_{0} q_{0} \left(\right. 1 - \delta \left.\right) & \delta p_{3} + p_{0} \left(\right. 1 - \delta \left.\right) & \delta q_{2} - 1 + q_{0} \left(\right. 1 - \delta \left.\right) & \alpha T + \beta S + \gamma \\ \delta p_{4} q_{4} + p_{0} q_{0} \left(\right. 1 - \delta \left.\right) & \delta p_{4} + p_{0} \left(\right. 1 - \delta \left.\right) & \delta q_{4} + q_{0} \left(\right. 1 - \delta \left.\right) & \alpha P + \beta P + \gamma\end{matrix} \left|\right.\end{matrix}
$$
 よって，Zero-determinant戦略は， 
$$
(\text{18}) \begin{matrix}\delta p_{1} - 1 + p_{0} \left(\right. 1 - \delta \left.\right) & = \alpha R + \beta R + \gamma \\ \delta p_{2} - 1 + p_{0} \left(\right. 1 - \delta \left.\right) & = \alpha S + \beta T + \gamma \\ \delta p_{3} + p_{0} \left(\right. 1 - \delta \left.\right) & = \alpha T + \beta S + \gamma \\ \delta p_{4} + p_{0} \left(\right. 1 - \delta \left.\right) & = \alpha P + \beta P + \gamma\end{matrix}
$$
 で与えられる．