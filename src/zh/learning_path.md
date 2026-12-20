# 学习路径：数学

这一页是数学路径的总览，作用相当于一张可以打印的地图。十四章每一篇都从一个真实的问题出发——连输五把该赢了吗、折纸能到珠峰吗、为什么车轮是圆的——你在解决问题的过程中自己发明数学工具。表格告诉你每篇的难度、预计阅读时间和前置章节，清单则帮你记录读到了哪里。

## 十四章总览

下表是十四章的完整数据，难度和预计阅读时间只是参考，真正的标准在最后一列：检查点写明了读完这一章你应该能做到什么，自测时对着它逐条核对就行。

| 章 | 问题 | 你发明的工具 | 难度 | 预计阅读 | 前置 | 检查点 |
|---|---|---|---|---|---|---|
| [01](math/01-probability-intuition.md) | 连输五把该赢了吗 | 概率与独立性 | 基础 | 4 分钟 | 无 | 能解释赌徒谬误，并给出反例 |
| [02](math/02-statistics-judgment.md) | 平均数能信吗 | 分布与基础比率 | 基础 | 4 分钟 | [01](math/01-probability-intuition.md) | 能解释离散程度；能指出被忽略的基础比率 |
| [03](math/03-exponential-growth.md) | 折纸能到珠峰吗 | 指数增长 | 中等 | 4 分钟 | [02](math/02-statistics-judgment.md) | 能用数值比较线性与指数增长 |
| [04](math/04-logarithms.md) | 地震差1级差多少 | 对数与数量级 | 中等 | 4 分钟 | [03](math/03-exponential-growth.md) | 能从增长倍数反推所需时间 |
| [05](math/05-similar-triangles.md) | 怎么不爬就测出塔高 | 相似与比例 | 中等 | 5 分钟 | [04](math/04-logarithms.md) | 能用相似三角形测高，分清面积比与相似比 |
| [06](math/06-pythagorean-theorem.md) | 走对角线近多少 | 勾股定理与锐角三角函数 | 中等 | 5 分钟 | [05](math/05-similar-triangles.md) | 能用勾股定理算距离，并用边长比表示锐角 |
| [07](math/07-circles.md) | 为什么车轮是圆的 | 圆周率、弧长与扇形 | 中等 | 5 分钟 | [06](math/06-pythagorean-theorem.md) | 能分清弧长与弦长，解释 π 从哪里来 |
| [08](math/08-rotation-projection.md) | 转着看世界 | 旋转与投影三视图 | 中等 | 4 分钟 | [07](math/07-circles.md) | 能说出旋转三要素，按规则读懂三视图 |
| [09](math/09-logic-argumentation.md) | 他的话哪里站不住 | 论证分析与反例 | 中等 | 5 分钟 | [08](math/08-rotation-projection.md) | 能区分前提与结论；能构造反例 |
| [10](math/10-quadratic-families.md) | 抛物线从哪里来 | 二次根式、方程与二次函数 | 中等 | 5 分钟 | [09](math/09-logic-argumentation.md) | 能用判别式判断根的情况，找出顶点与对称轴 |
| [11](math/11-functions-modeling.md) | 打车该花多少钱 | 函数与建模（含反比例） | 中等 | 5 分钟 | [10](math/10-quadratic-families.md) | 能指出模型的定义域与关键假设；能解释反比例图像 |
| [12](math/12-calculus-rates.md) | 此刻到底有多快 | 极限与导数 | 进阶 | 5 分钟 | [11](math/11-functions-modeling.md) | 能结合图像解释导数的含义 |
| [13](math/13-calculus-accumulation.md) | 一天累积了多少 | 积分 | 进阶 | 5 分钟 | [12](math/12-calculus-rates.md) | 能说明面积如何表示累积，并联系导数 |
| [14](math/14-comprehensive-self-check.md) | 你能自己走下去吗 | 独立思考本身 | 进阶 | 5 分钟 | [01](math/01-probability-intuition.md) 到 [13](math/13-calculus-accumulation.md) | 能不套公式，重述全路径的核心直觉 |

难度分三档，方便你安排阅读节奏：

- **基础**：01、02，从日常直觉起步，不需要任何预备知识。
- **中等**：03 到 11，从增长、形状一路走到论证、二次与建模，需要前面章节的直觉打底。
- **进阶**：12 到 14，进入微积分与整合，前面各章的内容都会被用到。

每一章都在练五个思考动作——先猜再验证、推向极端、找一个反例、拆出隐藏前提、回到经验。章末的"思考动作"小结会告诉你这一章练了哪几个。这五个动作不只在数学里有用，遇到任何新领域都能拿来用。

## 前置链

下图的前置关系来自 `math/graph.json`；虚线表示第 14 篇综合自测需要回看全部章节。它告诉你先读什么、后读什么。

```mermaid
flowchart TD
    A["01 概率直觉"] --> B["02 统计判断"]
    B --> C["03 指数增长"]
    C --> D["04 对数"]
    D --> E["05 相似"]
    E --> F["06 勾股定理"]
    F --> G["07 圆"]
    G --> H["08 旋转与投影"]
    H --> I["09 逻辑与论证"]
    I --> J["10 二次"]
    J --> K["11 函数与建模"]
    K --> L["12 变化率与导数"]
    L --> M["13 累积与积分"]
    M --> N["14 综合自测"]
    A -.-> N
    B -.-> N
    C -.-> N
    D -.-> N
    E -.-> N
    F -.-> N
    G -.-> N
    H -.-> N
    I -.-> N
    J -.-> N
    K -.-> N
    L -.-> N
```

链条是单向的，跳读不算错，但补课时要沿链往回走：哪一章没达标，就回到它的前置章重读，一节一节往前补，直到最弱的那一环扎实为止。

## 掌握标准

每读完一篇，用下面三条标准自问，三条都做到才算过关：

1. 不看笔记，能用自己的话把核心概念讲一遍
2. 能把关键公式推一遍
3. 能举一个书里没讲过的新例子

这三条是通用的自检动作，总览表里的检查点就是它们在每一章的具体化：检查点告诉你这一章该推什么、该举哪类例子，核对起来比笼统地问「我懂了吗」可靠。

## 没达标时怎么补

补课沿前置链走，别乱跳；下表给出从每章往回退的路线：先回到紧邻的前置章重读，还不够就继续往前一章回溯。

| 卡在哪一章 | 先回去读 | 再回读 |
|---|---|---|
| [02](math/02-statistics-judgment.md) | [01](math/01-probability-intuition.md) | 无 |
| [03](math/03-exponential-growth.md) | [02](math/02-statistics-judgment.md) | [01](math/01-probability-intuition.md) |
| [04](math/04-logarithms.md) | [03](math/03-exponential-growth.md) | [02](math/02-statistics-judgment.md) |
| [05](math/05-similar-triangles.md) | [04](math/04-logarithms.md) | [03](math/03-exponential-growth.md) |
| [06](math/06-pythagorean-theorem.md) | [05](math/05-similar-triangles.md) | [04](math/04-logarithms.md) |
| [07](math/07-circles.md) | [06](math/06-pythagorean-theorem.md) | [05](math/05-similar-triangles.md) |
| [08](math/08-rotation-projection.md) | [07](math/07-circles.md) | [06](math/06-pythagorean-theorem.md) |
| [09](math/09-logic-argumentation.md) | [08](math/08-rotation-projection.md) | [07](math/07-circles.md) |
| [10](math/10-quadratic-families.md) | [09](math/09-logic-argumentation.md) | [08](math/08-rotation-projection.md) |
| [11](math/11-functions-modeling.md) | [10](math/10-quadratic-families.md) | [09](math/09-logic-argumentation.md) |
| [12](math/12-calculus-rates.md) | [11](math/11-functions-modeling.md) | [10](math/10-quadratic-families.md) |
| [13](math/13-calculus-accumulation.md) | [12](math/12-calculus-rates.md) | [11](math/11-functions-modeling.md) |
| [14](math/14-comprehensive-self-check.md) | 最弱检查点对应的那一章 | 按上表继续回溯 |

实际操作只有三步：

1. 找到没达标的检查点。
2. 沿上表回到前置篇。
3. 补读后再回本篇自测。

[01](math/01-probability-intuition.md) 是链条的起点，没有前置章节，篇幅也最短，适合随时重读来校准状态。

## 进度清单（可打印）

下面这份清单和总览表的检查点一一对应。打印这一页，读完一篇、确认自己能达到对应检查点之后，再在那一行打勾；没达到就先别勾，按上一节的路线回去补。

- [ ] 01 概率直觉：能解释赌徒谬误
- [ ] 02 统计判断：能解释离散与基础比率
- [ ] 03 指数增长：能比较线性与指数
- [ ] 04 对数：能反推增长时间
- [ ] 05 相似：能用相似测高、分清面积比
- [ ] 06 勾股定理：能算距离、说出锐角边比
- [ ] 07 圆：能分清弧长与弦长、解释 π
- [ ] 08 旋转与投影：能说三要素、读三视图
- [ ] 09 逻辑与论证：能评估论证、构造反例
- [ ] 10 二次：能判根的情况、找顶点与对称轴
- [ ] 11 函数与建模：能说明定义域、假设与反比例
- [ ] 12 变化率与导数：能解释导数含义
- [ ] 13 累积与积分：能联系变化率与累积
- [ ] 14 综合自测：能重述全路径核心直觉

十四个勾都打上，路径就走完了。这时再去看[数学前沿与专家视角](math/frontier.md)，你会认出里面讨论的问题正是这十四章练过的，感受和第一次翻完全不同。

想复习各篇用到的模型，见[思维模型](mental_models.md)；想回看贯穿全书的思考约定，见[价值观](values.md)。回到总入口，见[导言](introduction.md)。
