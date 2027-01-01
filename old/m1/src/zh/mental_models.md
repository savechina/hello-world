# 思维模型：跨路径格栅

七个模型撑起整本书的六条路径：每一篇都在其中一两个模型上用力，读得多了你会发现它们反复出现。这些模型不是别人告诉你的——每一章你都在用"先猜再验证、推向极端、找反例、拆假设、回到经验"这五个思考动作，亲手把它们发明出来。这一页把它们集中成一张跨路径的格栅，方便你随时回来查。

格栅的设计是开放的：每条路径都会在总表里留下自己的例子。数学路径从概率、增长、几何与微积分里把它们推出来；思想、社会、人生、生活与自然路径则把它们带进判断、制度、选择、日常系统与复杂现象。

## 模型总表

总表把七个模型压成一行一个：第二列是它的一句话含义，第三列是它在哪几章正式登场，第四列是它迁移到其他领域之后的用法。读某一章之前先扫一眼这一行，能帮你带着问题进正文。

| 模型 ID | 一句话含义 | 出处章 | 跨领域用法 |
|---|---|---|---|
| `probabilistic-thinking` | 把不确定写成分布，不给唯一答案 | [01](math/01-probability-intuition.md)、[02](math/02-statistics-judgment.md) | 医学检查、天气预报、投资风险 |
| `compounding` | 小的持续变化，重复作用出大结果 | [03](math/03-exponential-growth.md)、[07](math/07-circles.md)、[10](math/10-quadratic-families.md)、[13](math/13-calculus-accumulation.md) | 利息、习惯复利、知识积累 |
| `scale-thinking` | 在数量级之间移动，看相对变化 | [04](math/04-logarithms.md)、[03](math/03-exponential-growth.md)、[05](math/05-similar-triangles.md) | 地震震级、声音分贝、字节单位 |
| `first-principles` | 回到定义与约束，重建结论 | [05](math/05-similar-triangles.md)–[10](math/10-quadratic-families.md)、[11](math/11-functions-modeling.md)、[09](math/09-logic-argumentation.md) | 工程设计、成本拆解、论证审查 |
| `inversion` | 从反面出发，检验哪里会失败 | [08](math/08-rotation-projection.md)、[09](math/09-logic-argumentation.md)、[14](math/14-comprehensive-self-check.md) | 反证法、风险排查、目标倒推 |
| `map-is-not-territory` | 模型只留有用关系，不等于现实 | [11](math/11-functions-modeling.md)、[02](math/02-statistics-judgment.md) | 地图、报表、任何简化假设 |
| `marginal-thinking` | 只看再加一单位的变化 | [12](math/12-calculus-rates.md)、[13](math/13-calculus-accumulation.md) | 定价决策、时间分配、边际成本 |

## 逐个拆开

### `probabilistic-thinking` 概率思维

直觉喜欢确定的答案，现实却常常给不出。概率思维的做法是把结果写成一组可能，再给每种可能一个权重，用分布去代替唯一答案。你在 [01](math/01-probability-intuition.md) 会从频率出发建立这个习惯，在 [02](math/02-statistics-judgment.md) 会看到它如何救回被直觉带偏的误判。

### `compounding` 复利与累积

一次翻倍并不稀奇，持续的小增长反复作用，才会滚出惊人的结果。它在 [03](math/03-exponential-growth.md) 首次登场，[07](math/07-circles.md) 用它看圆面积与扇形的累积，[10](math/10-quadratic-families.md) 用它看平方关系和最值，到 [13](math/13-calculus-accumulation.md) 变成面积与积分；读到后面你会看到，这些算法说的其实是同一件事。

### `scale-thinking` 尺度思维

同样差 90，放在 100 里很大，放在 1 亿里就几乎可以忽略。比较之前先问差几个数量级，这是尺度思维的起点。[04](math/04-logarithms.md) 教你用对数移动尺度，[03](math/03-exponential-growth.md) 让你看见尺度翻转的时刻，[05](math/05-similar-triangles.md) 让你用影子把高度的尺度搬到地面上。

### `first-principles` 第一性原理

别急着套现成结论，先把定义写清楚、把约束列完整，再从头推一遍。[11](math/11-functions-modeling.md) 用它搭模型，[09](math/09-logic-argumentation.md) 用它审论证，[05](math/05-similar-triangles.md) 到 [10](math/10-quadratic-families.md) 的几何与二次各章也都靠它把定义与约束写清楚。

### `inversion` 逆向思考

正着想容易一顺到底，反着问「怎样一定会失败」往往更快暴露问题。把失败条件一条条排掉，剩下的路才稳。[08](math/08-rotation-projection.md) 用它把“看不见的背面”翻出来，[09](math/09-logic-argumentation.md) 的反例就是它的近亲，[14](math/14-comprehensive-self-check.md) 用它做全路径的总检查。

### `map-is-not-territory` 地图不是疆域

地图为了好用会省略地形，模型也一样：它保留对目标有用的关系，却会丢掉别的东西。知道省略了什么，才不会把模型当成现实本身。[11](math/11-functions-modeling.md) 谈定义域与假设，[02](math/02-statistics-judgment.md) 谈平均数掩盖的风险，讲的都是这个道理。

### `marginal-thinking` 边际思维

问「平均多少」容易迷路，问「再多一个会怎样」就清楚了。[12](math/12-calculus-rates.md) 把它变成导数，[13](math/13-calculus-accumulation.md) 把它累积成总量；边际和总量在这里接上了头。

## 逆向思考与检查清单

每个模型都有反面用法，先想反面，再用正面，能少踩很多坑。下面的清单建议读每篇前后各过一遍：读之前用它提醒自己别犯这些错，读完之后再用它检查刚才有没有犯。

- [ ] `probabilistic-thinking`：我是否把不确定硬说成了确定？
- [ ] `compounding`：我是否低估了长期重复的威力？
- [ ] `scale-thinking`：我是否在错误的数量级上比较？
- [ ] `first-principles`：我是否在套用没检验过的结论？
- [ ] `inversion`：我是否找出过「怎样会失败」？
- [ ] `map-is-not-territory`：我是否把模型当成了现实？
- [ ] `marginal-thinking`：我是否该问「再多一个」而非「平均多少」？

## 六条路径里的同一批模型

同一个模型换一条路径，会换一种说法，但动作没有变。下面这些入口可以帮你把模型迁移到别的领域：

- 思想路径：[思维框架](philosophy/01-thinking-frameworks.md) 用 `first-principles` 拆问题，[认知偏见](philosophy/03-cognitive-biases.md) 用 `inversion` 检查直觉的漏洞。
- 社会路径：[金融周期](society/03-financial-cycles.md) 用 `compounding` 看信贷扩张，[信息素养](society/06-information-literacy.md) 用 `probabilistic-thinking` 判断噪声。
- 人生路径：[ABZ 理论](life/01-abz-planning.md) 用 `inversion` 准备备选计划，[复盘](life/04-after-action-review.md) 用 `compounding` 积累经验。
- 实践路径：[平衡生活](common-sense/01-balanced-life.md) 用 `marginal-thinking` 判断再投入一小时值不值，[第二大脑](common-sense/02-second-brain.md) 用 `map-is-not-territory` 管理外部记忆，[生活系统](common-sense/07-life-systems.md) 用 `compounding` 设计习惯。
- 自然路径：[系统之美](nature/01-systems-beauty.md) 用 `map-is-not-territory` 看反馈回路，[网络科学](nature/04-network-science.md) 用 `scale-thinking` 看传播。

## 七模型与 5+1 内核的归属图

如果你在想“为什么一件事会越做越快”，可以从复利与累积入手，再去[世界内核与思维地图](world_logic.md)找反馈回路。想检验自己的解释，就用[独立能力](independent_capability.md)里的核对卡。下表把七个模型和它们能帮你回答的问题放在一起。

| 思维模型 | 从哪里入手 | 还可以检查什么 |
|---|---|---|
| `probabilistic-thinking` | 不变量 5「信息、模型与意义」（不确定性、基率与概率判断） | 求证循环的独立预测与置信校准 |
| `compounding` | 不变量 2「因果与反馈」（正反馈与累积回路） | 求证循环的间隔重测与长期迭代 |
| `scale-thinking` | 求证循环的预测/检验步（尺度与量级检查） | 不变量 1「约束与流动」、不变量 3「变异与选择」 |
| `first-principles` | 求证循环的框定与独立建模步（拆出假设与约束） | 不变量 1「约束与流动」、不变量 5「信息、模型与意义」 |
| `inversion` | 求证循环的检验步（反问、反例、逆向检验） | 不变量 2「因果与反馈」 |
| `map-is-not-territory` | 不变量 5「信息、模型与意义」（模型是地图，不是现实） | 求证循环的修正步 |
| `marginal-thinking` | 求证循环的预测/检验步（小步变化与边际取舍） | 不变量 1「约束与流动」 |


拿路灯举例。先问装灯要花多少钱，能看清资源约束。再问每家都等邻居出钱会怎样，就能看见人与人之间的影响。同一个问题，换个角度就多了一项可以检查的条件。

## 接下来

带着这张模型表去读[学习路径](learning_path.md)，你会更容易认出每章在练哪一个模型。模型和[价值观](values.md)是一体两面：模型管方法，价值观管方向。回到总入口，见[导言](introduction.md)。
