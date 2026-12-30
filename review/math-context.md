# 原稿与候选稿怎样分工

`old/m1/src/` 留作迁移对照和 M1 试读基线。当前登记的是入组前修订版 `5d69619b1782`，详见[登记说明](../docs/specs/001-general-knowledge/spec.md)。Git 中较早的 T219 提交与这套内容有差异。核对时使用登记清单和原稿存档，不能通过恢复 HEAD 或重写清单来消除差异。

日常修订只进 `src/`。从旧稿找出读者原本能执行的动作，比较新版是否仍提供所需条件。能帮读者补上推理的材料，放回最需要它的地方。旧说法有误就留下纠错理由。新例子要有独立的适用范围和反例。已校对的章节数、篇幅和机器验证结果都不能替代独立审校。候选稿仅在本地评审，M1 成绩也不能直接归给改版后的章节。

## 核对公开稿

[公开目录](../old/published/src/SUMMARY.md)另有 20 个阅读页面。它早于登记试读稿。这里回看每一章开篇要读者做什么，另查容易被误抄的几段历史。[书签表](published-headings.json)只列另需接回的 50 处。对照原书与当前中文正文，不能替代双语逐条事实审校。

| 旧章和当前题面 | 合上答案后怎么查 |
|---|---|
| [01](../old/published/src/zh/math/01-probability-intuition.md) [掷完五次硬币，下一次会怎样？](../src/zh/math/01-probability-intuition.md#开篇) | 补出公平和独立两个假设。每次单看都公平也可以不独立。例如先掷一次，此后五次都照抄它，见过前五次后就知道第六次。 |
| [02](../old/published/src/zh/math/02-statistics-judgment.md) [两个班均分都是 70 分。](../src/zh/math/02-statistics-judgment.md#开篇) | 及格线定在 60。70、70、70 与 50、80、80 都合计 210，未及格人数分别为 0 和 1。 |
| [03](../old/published/src/zh/math/03-exponential-growth.md) [纸折到膝盖要几次？](../src/zh/math/03-exponential-growth.md#开篇) | 给定厚 0.1 毫米、目标 40 厘米。理想翻倍 11 次为 204.8 毫米，12 次为 409.6 毫米。结论依赖理想化。 |
| [04](../old/published/src/zh/math/04-logarithms.md) [震级高一级，能量多多少？](../src/zh/math/04-logarithms.md#开篇) | 按[美国地质调查局的近似关系](https://store.usgs.gov/assets/yimages/PDF/205515.pdf#page=31)，两级算 31.6 × 31.6，约一千倍。震级差本身推不出这个系数。 |
| [05](../old/published/src/zh/math/05-similar-triangles.md) [能否在地面量塔高？](../src/zh/math/05-similar-triangles.md#开篇) | 两物竖直、地面水平、同时测量且日光近似平行，影长比为 6 ÷ 2，塔高为 1.5 × 3＝4.5 米。换到近处一盏灯下要重画光线。 |
| [06](../old/published/src/zh/math/06-pythagorean-theorem.md) [斜穿场地省几步？](../src/zh/math/06-pythagorean-theorem.md#开篇) | 8²＋6²＝100，斜边为 10。沿两条边要走 14，省的是 4 步。原题给的 10 容易混淆路程与节省量。 |
| [07](../old/published/src/zh/math/07-circles.md) [方轮为什么使车轴起伏？](../src/zh/math/07-circles.md#开篇) | 边长 2 厘米，车轴到地面从 1 厘米变为 √2 厘米。还要固定平路、刚性和轮轴位置。偏心圆也能上下起伏。 |
| [08](../old/published/src/zh/math/08-rotation-projection.md) [杯子有没有把手？](../src/zh/math/08-rotation-projection.md#开篇) | 补上把手在正面轮廓内完全被遮住的条件。画有把和无把的两个杯子，指定一个能露出把手的观察位置。 |
| [09](../old/published/src/zh/math/09-logic-argumentation.md) [几个正例够不够？](../src/zh/math/09-logic-argumentation.md#开篇) | 公开稿把正例永远不能证明全称判断说得太满。只查四盏中的三盏，第四盏亮或灭都相容。逐盏查完有限集合，可以判断当时四盏是否全亮。 |
| [10](../old/published/src/zh/math/10-quadratic-families.md) [五个球高读数能定出一条曲线吗？](../src/zh/math/10-quadratic-families.md#开篇) | 按匀加速度模型，半秒高度为 20 × 0.5 − 5 × 0.5²＝8.75 米。把前两点连成直线，半秒高度为 7.5 米。两幅图符合五点，第二幅只为检验数据够不够。 |
| [11](../old/published/src/zh/math/11-functions-modeling.md) [十公里车费怎样估？](../src/zh/math/11-functions-modeling.md#开篇) | 起步价含前 3 公里，13＋(10−3) × 2.5＝30.5 元。另收等候费时，原来的输入不足。 |
| [12](../old/published/src/zh/math/12-calculus-rates.md) [能否算出第三秒末的快慢？](../src/zh/math/12-calculus-rates.md#开篇) | 路程规则给定为秒数的平方。3.1 和 3.0 的路程差为 0.61 米，除以 0.1 秒得每秒 6.1 米。换成非零间隔 h，差为 6h＋h²，除以 h 后才让 h 趋于零。 |
| [13](../old/published/src/zh/math/13-calculus-accumulation.md) [两次流速相加能否得到总量？](../src/zh/math/13-calculus-accumulation.md#开篇) | 两分钟内按每分钟 5 升和 8 升各流整分钟，共 13 升。每分钟前半停流，共 6.5 升。末端读数相同，合计可以不同。再试下方的矩形上下界。 |
| [14](../old/published/src/zh/math/14-comprehensive-self-check.md) [合上书能选出所需工具吗？](../src/zh/math/14-comprehensive-self-check.md#开篇) | 两车都走 2,000 米且都用 10 分钟。甲一直每分钟 200 米，乙前五分钟停着，后五分钟每分钟 400 米。两趟终点前的快慢不同。还可另加最后一分钟路程，检验旧反例是否仍合用。 |

### 哪几个旧说法需要改？

- 第 11 章须区分使用一个词、选择一套符号与给出定义。[圣安德鲁斯大学的函数概念史](https://mathshistory.st-andrews.ac.uk/HistTopics/Functions/)区分了 1673 年的日常用法、1748 年的分析学著作和 1829 年关于级数表示的工作。1837 年另有讨论，不能据此把今天的定义全归到那一年。
- 第 12 章把过去混排在 1660 年代的两件事拆开看。[微积分史](https://mathshistory.st-andrews.ac.uk/HistTopics/The_rise_of_calculus/)提到莱布尼茨 1675 年的记法。[柯西](https://mathshistory.st-andrews.ac.uk/Biographies/Cauchy/)的分析课程在 1821 年出版，[魏尔斯特拉斯](https://mathshistory.st-andrews.ac.uk/Biographies/Weierstrass/)生于 1815 年。不可把二人的严格化工作都放进 1820 年代。候选稿保留十九世纪的范围。
- 第 13 章[弓形求积](https://archimede.dimai.unifi.it/archimede/archimede_NEW_inglese/mostra_calcolo/guida/node2.html)第 24 命题逐次内接三角形。正文另用矩形算净流入量。流速从每分钟 2 升线性增加到 14 升，用四个一分钟的左端点得 2＋5＋8＋11＝26 升，右端点得 5＋8＋11＋14＝38 升。线性变化使两边的误差相等，恰得 32 升。只知两端时不能照搬取中点的办法。导数回看第 12 章，公开稿回指的第 7 章讲圆。

### 除了十四章，另六页怎么查？

从[首页](../src/README.md)进中文和数学首章，仍能从实际问题出发。[导言](../src/zh/introduction.md#怎么自己发明知识)把旧稿的思考动作、模型和价值选择放进同一条消息。读者在[学习路径](../src/zh/learning_path.md#math-route)能找十四章顺序、前置关系、补读办法与逐章清单。前置表和学习进度要分开查。

在[模型页](../src/zh/mental_models.md#模型总表)查找原来的七种思维工具，再用[诚实](../src/zh/values.md#integrity-诚实)核对能否从均分上升写出人人进步。最后到[数学前沿](../src/zh/math/frontier.md)区分工具表现、有工具时的练习、撤走工具后的成绩和数学素养要测的内容。三道前沿问题都保留，训练时的分数不能顶替独立作答。

## 数学比读

[逐节定位](context-diff.md)包括中英文开篇、历史、核心、实例和实践。下表记录本轮差异抽查，未覆盖全章每条事实。已有来源复核见[数学证据](math-evidence.md)。

| 章 | 原稿与候选稿的差别 | 判定与复核重点 |
|---|---|---|
| 01–02 | 硬币频率与概率、班级均值与波动的说法改写 | 保留频率实验。不能从几次频率更接近就推出每加一次必更接近。均值相同也不能保证风险相同 |
| 03–04 | 折纸与恒定增长的条件、对数的提问方向及声压级例子有改动 | 保留理想化计算。纸张不能无限对折，声压比和声压级之差的单位要分清 |
| 05–09、11 | 两种语言均有改写。相似题增补测量条件，勾股题区分两个推理方向，建模题追问未计入的收费 | 先按题意复算，再查投影方向与比例、模型省略的信息。只对整节文字做比较会漏掉原样保留的段落 |
| 10 | 顶点法补充取值限制，因式分解与配方的适用范围有修改 | 无约束最高点可能不在允许的整数范围，不能只报顶点 |
| 12 | 原稿速度表问题保留，候选稿增加两秒总路程相同的反例 | 补上三次式展开，检查换函数时能否从两次水量读数出发，不套平方函数口诀 |
| 13 | 原稿按件讨论连续成本率，候选稿改为连续长度。直线流速能画三角形，却不能说明怎样猜曲线的原函数 | 保留新例，追加曲线和端点平均失效的反例 |
| 14 | 自测举例和补救路线改写 | 复核时分清连续时间和完整轮数。读过的自测不能充当陌生题 |

### 忘了极限式，能从哪一步找回来？

在[四张卡](../src/zh/math/01-probability-intuition.md#score-cards)上保留原稿的列举。问同伴怎样让向两边偏的数都算数。有人会先试绝对值，用总分 0 和 2 的两张卡就能检验这条路。若改用平方，添一次后每一对的平均比原卡的平方多一。旧的三次展开仍能独立复查。让同伴只拿总分平方的平均去限制远处的卡数，先试百次，再试四百次。即使忘了字母，能解释为什么次数翻四倍时这个上限只剩四分之一，就是一次有用的重建。

最后把允许偏差改成 1/(4n)。逐次列出奇数次最接近一半的两种正面次数，指出刚才哪一步没有保证。对照[两条证明](proofs/real/Mathematics.lean)中的 fixedMargin 和 movingMargin，注意前一条先给定正的误差，再让次数增加。证明只检查给定模型内的计算。只做对这张题纸，也还不能判定能独立解决一个新问题。

## 核对数学章末的问题和答案

从左列打开原稿，先做一道题，再到右列找新题和折叠解答。表中计数按一种语言计算。两种语言各有 55 道编号题，其中 45 道保留整题文字，10 道改了问法。另有 13 道换条件题。第 12 章把水箱题列为第 3 问，没有另计。每章后加的第二轮重试见[复演记录](attempts.md)，不列入旧题数。

从开场要求一直查到第一份折叠解答末尾，排除折叠标记。每种语言有 75 个原稿块，37 个在同一章末能直接找回文字，38 个有[逐块改写理由](rewritten.tsv)和对应的新段落。一个段落可能包含多道问题。两种语言的弦长题解早先已各登记一次，这次没有重复计数。

| 原稿 | 融合稿 | 编号题数 | 题面变化与核对要点 | 旧换条件题如何检验 |
|---|---|---:|---|---|
| [M01](../old/m1/src/zh/math/01-probability-intuition.md#自己重新发明) · [EN](../old/m1/src/en/math/01-probability-intuition.md#reinvent-it-yourself) | [M01](../src/zh/math/01-probability-intuition.md#自己重新发明) · [EN](../src/en/math/01-probability-intuition.md#reinvent-it-yourself) | 2 | 第 1 问给出等可能、放回和混匀，仍要自举例。第 2 问用公平骰子区分长期比例与下一次机会。 | 白票留在桌上，三白两黑，下一张黑票是 2/5。放回才是 1/3。 |
| [M02](../old/m1/src/zh/math/02-statistics-judgment.md#自己重新发明) · [EN](../old/m1/src/en/math/02-statistics-judgment.md#reinvent-it-yourself) | [M02](../src/zh/math/02-statistics-judgment.md#自己重新发明) · [EN](../src/en/math/02-statistics-judgment.md#reinvent-it-yourself) | 2 | 第 1 问说清在问分散程度。两组极差同为 4 也可能只有一组有人拿到均值。第 2 问按题设分开数真阳性与假阳性。 | 同为九张废页，门槛从超过四张改为超过两张，逐批比较，选择会反过来。 |
| [M03](../old/m1/src/zh/math/03-exponential-growth.md#自己重新发明) · [EN](../old/m1/src/en/math/03-exponential-growth.md#reinvent-it-yourself) | [M03](../src/zh/math/03-exponential-growth.md#自己重新发明) · [EN](../src/en/math/03-exponential-growth.md#reinvent-it-yourself) | 2 | 第 1 问撤掉隐藏的翻倍前提。第十天半塘，翻倍与按全塘四分之一增加，分别预言第十一天和第十二天铺满。 | 第四轮 36 比 32，第五轮 42 比 64。须确认之前没有领先。 |
| [M04](../old/m1/src/zh/math/04-logarithms.md#自己重新发明) · [EN](../old/m1/src/en/math/04-logarithms.md#reinvent-it-yourself) | [M04](../src/zh/math/04-logarithms.md#自己重新发明) · [EN](../src/en/math/04-logarithms.md#reinvent-it-yourself) | 5 | 五题沿用。指数可以非整数。用幂的乘法推对数加法，再交换坐标画反函数。 | 96 平方厘米连续减半。第三次还有 12，第四次剩 6。核对是否允许等于上限。 |
| [M05](../old/m1/src/zh/math/05-similar-triangles.md#自己重新发明) · [EN](../old/m1/src/en/math/05-similar-triangles.md#reinvent-it-yourself) | [M05](../src/zh/math/05-similar-triangles.md#自己重新发明) · [EN](../src/en/math/05-similar-triangles.md#reinvent-it-yourself) | 5 | 第 1 问让读者自己提出测量前提。第 5 问把反射点两边的距离写成 8 比 2，楼高是眼高的四倍。 | 图上 6 厘米对应 15 千米。9 厘米对应 22.5 千米的水平直线距离。 |
| [M06](../old/m1/src/zh/math/06-pythagorean-theorem.md#自己重新发明) · [EN](../old/m1/src/en/math/06-pythagorean-theorem.md#reinvent-it-yourself) | [M06](../src/zh/math/06-pythagorean-theorem.md#自己重新发明) · [EN](../src/en/math/06-pythagorean-theorem.md#reinvent-it-yourself) | 5 | 五题沿用。三角形若有直角，最长边的平方必须等于另两边平方和。反向由等式判断直角时才用逆定理。 | 木条长 5 和 12，自由端若相距 14 就没有直角。换成精确的 13 再查。 |
| [M07](../old/m1/src/zh/math/07-circles.md#自己重新发明) · [EN](../old/m1/src/en/math/07-circles.md#reinvent-it-yourself) | [M07](../src/zh/math/07-circles.md#自己重新发明) · [EN](../src/en/math/07-circles.md#reinvent-it-yourself) | 5 | 五题沿用。车轴高度要规定路面与轴的位置。扇形弧长、面积要分别查量纲。 | 两端都在圆上的直杆，垂线平分弦。圆心距从 3 变成 4，半径仍为 5，杆长从 8 变为 6。 |
| [M08](../old/m1/src/zh/math/08-rotation-projection.md#自己重新发明) · [EN](../old/m1/src/en/math/08-rotation-projection.md#reinvent-it-yourself) | [M08](../src/zh/math/08-rotation-projection.md#自己重新发明) · [EN](../src/en/math/08-rotation-projection.md#reinvent-it-yourself) | 5 | 第 5 问补同一水平面和竖直条件。12 ÷ 1.6 = 7.5，影长为 2 × 7.5 = 15 米。 | 只看正面两图重合，俯视才能看到深度 2 和 5，先查画图比例。 |
| [M09](../old/m1/src/zh/math/09-logic-argumentation.md#自己重新发明) · [EN](../old/m1/src/en/math/09-logic-argumentation.md#reinvent-it-yourself) | [M09](../src/zh/math/09-logic-argumentation.md#自己重新发明) · [EN](../src/en/math/09-logic-argumentation.md#reinvent-it-yourself) | 5 | 第 4 问明确正整数范围，代 3 得 10。第 5 问把投影方向选在笔杆轴线上，两端重合。 | 教师可有权限却没有入团。改变权限的必要条件后重新推，权限不等于已进门。 |
| [M10](../old/m1/src/zh/math/10-quadratic-families.md#自己重新发明) · [EN](../old/m1/src/en/math/10-quadratic-families.md#reinvent-it-yourself) | [M10](../src/zh/math/10-quadratic-families.md#自己重新发明) · [EN](../src/en/math/10-quadratic-families.md#reinvent-it-yourself) | 5 | 第 5 问要求交代二次模型的条件，给出两侧等时间隔的检查。到顶的时间和最大高度各算一个数。 | 四边共 20 米，宽取 1 到 4 的整数，最大 24 平方米。倒推 25 会得到不允许的宽 5。 |
| [M11](../old/m1/src/zh/math/11-functions-modeling.md#自己重新发明) · [EN](../old/m1/src/en/math/11-functions-modeling.md#reinvent-it-yourself) | [M11](../src/zh/math/11-functions-modeling.md#自己重新发明) · [EN](../src/en/math/11-functions-modeling.md#reinvent-it-yourself) | 5 | 第 5 问保留地图类比。追查相同里程的车费差时，核对等候与夜间附加费。 | 每盒最多六枚，二十枚至少装四盒。恰好十八枚时只需三盒。 |
| [M12](../old/m1/src/zh/math/12-calculus-rates.md#自己重新发明) · [EN](../old/m1/src/en/math/12-calculus-rates.md#reinvent-it-yourself) | [M12](../src/zh/math/12-calculus-rates.md#自己重新发明) · [EN](../src/en/math/12-calculus-rates.md#reinvent-it-yourself) | 3 | 第 3 问限定水箱只有流入。第六秒末瞬时每秒 12 升，接下来一秒平均每秒 13 升。 | 用原题内的补救步骤。改变底水不改导数，改到第八秒末得到每秒 16 升。 |
| [M13](../old/m1/src/zh/math/13-calculus-accumulation.md#自己重新发明) · [EN](../old/m1/src/en/math/13-calculus-accumulation.md#reinvent-it-yourself) | [M13](../src/zh/math/13-calculus-accumulation.md#自己重新发明) · [EN](../src/en/math/13-calculus-accumulation.md#reinvent-it-yourself) | 3 | 第 2 问要求先写第一条和末条矩形的高度。用平均高度乘总宽，得到 32 加 24/n。 | 小车向东 12 米、向西 6 米，净移 6 米，路程 18 米。另题水箱原有 7 升，新增 16 升。 |
| [M14](../old/m1/src/zh/math/14-comprehensive-self-check.md#自己重新发明) · [EN](../old/m1/src/en/math/14-comprehensive-self-check.md#reinvent-it-yourself) | [M14](../src/zh/math/14-comprehensive-self-check.md#自己重新发明) · [EN](../src/en/math/14-comprehensive-self-check.md#reinvent-it-yourself) | 3 | 三题沿用。由平方展开重建差商，认出定义中的分子。自拟问题要说出哪条记录会使自己改口。 | 从第零秒数起，第四秒由容量截为 30，下一秒仍是 30。改成上限 80，才会亮 64 个。 |

三处参考答案可以换个角度再查。第 1 章区分[大量重复中的比例](https://openstax.org/books/introductory-statistics-2e/pages/3-1-terminology)和[独立事件](https://openstax.org/books/introductory-statistics-2e/pages/3-2-independent-and-mutually-exclusive-events)。第 5 章按[反射定律](https://openstax.org/books/physics/pages/16-1-reflection)重新标角，再用相似三角形。第 14 章用[有序数据的中位数](https://openstax.org/books/introductory-statistics-2e/pages/2-5-measures-of-the-center-of-the-data)核对两列等候时间。三天的数字是练习条件，不是对今后排队情况的预测。

[非数学自测](practice-transfer.md)另有 129 道编号题和 40 道换条件题。两处合计每种语言 184 道基础题和 53 道换条件题。社会篇有一道原来没编号的复习题，现在也单独编号。不要把这个 53 当作教学模型的覆盖数，也不要把练过的题拿去测陌生迁移。

## 从导数算回积分

第十二章假设水量为 5 加时间的三次方。第 2 分钟末的水量为 13 升，第 2.1 分钟末为 14.261 升。差商是每分钟 12.61 升，取极限是每分钟 12 升。第十三章换了条件，流速是原来的两倍。第 1 到第 2 分钟的增量是 2 × (8 − 1) = 14 升。端点平均会得到 15 升。另从第 1 分钟已有 7 升出发，终值为 21 升。两章的初始条件不共用。增量与终值要分别核查。

依据为 [OpenStax §3.1](https://openstax.org/books/calculus-volume-1/pages/3-1-defining-the-derivative) 和 [§5.3](https://openstax.org/books/calculus-volume-1/pages/5-3-the-fundamental-theorem-of-calculus)。例题由本书构造。测试定位章末参考要点，防止把正文折叠推导当成章末解答。

## 数学前沿

- [Bastani 等的研究摘要](https://pubmed.ncbi.nlm.nih.gov/40560616/)区分使用工具完成练习和撤去工具后的独立考试。17% 是 GPT Base 组相对对照组的差异。60 与 49.8 为演算示例。
- [Walkington 的综述](https://onlinelibrary.wiley.com/doi/10.1111/ssm.18356)转述跨学科研究。不能把跨学科汇总和一次高中数学考试当成同一测量。未用它证明长期迁移。
- [OECD PISA 数学框架](https://www.oecd.org/en/publications/pisa-2022-assessment-and-analytical-framework_dfe0bf9c-en/full-report/component-3.html)支持建模和评价的描述。删去各国题型趋势、教法最优比例及公式普遍过时的断言。未逐篇复核延伸阅读。
