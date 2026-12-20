# 思维模型：跨路径格栅

七个模型撑起整条数学路径：每一篇都在其中一两个模型上用力，读得多了你会发现它们反复出现。这些模型不是别人告诉你的——每一章你都在用"先猜再验证、推向极端、找反例、拆假设、回到经验"这五个思考动作，亲手把它们发明出来。这一页把它们集中成一张跨路径的格栅，方便你随时回来查。

本切片只做数学路径，其余五条路径已排入后续计划。格栅的设计是开放的：每条新路径接入时，在总表里加几行即可，已有内容不用改动。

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

## 接下来

带着这张模型表去读[学习路径](learning_path.md)，你会更容易认出每章在练哪一个模型。模型和[价值观](values.md)是一体两面：模型管方法，价值观管方向。回到总入口，见[导言](introduction.md)。
