# 在原文里核对，再关掉书试一次

截至 2026-12-29 查阅 OpenStax 的 84 个页面。其中 82 页对应目前[来源表](sources.json)中 101 个引用位置，每个位置都连到中英文的说法和适用条件。同一小节合并列出。表中书名用中文简写，链接保留原版和版次。

用左栏编号回到来源表，核对正文中的一句话。读到第三栏先停下来，用纸挡住最右栏，自己换一个条件，看原来的推理还能走几步。右栏是本书的复算、反例或追问，不能引用成教材做过的实验。教材讲清一个定义，也不能代替实地观察、历史考证或读者测试。

## 哪些出处需要换

- P05 的证言原先指向[讨论知识的例子](https://openstax.org/books/introduction-philosophy/pages/7-1-what-epistemology-studies)。法院证言容易让人把范围理解得太窄。改用下表第 7.3 节关于依靠他人陈述获取知识的论述。
- N06 和学习路径原先引用[静力平衡](https://openstax.org/books/university-physics-volume-1/pages/12-1-conditions-for-static-equilibrium)。原来的力矩公式仍可用。现在直接指向第 10.6 节，便于沿作用线画出垂线。
- P02 与 M09 共用《当代数学》第 2.7 节开头的完整定义。M09 另用《哲学导论》讲推理有效性。把形式和前提分开检查，可以分清推理失败和事实错误。
- L05 把研究的对象与研究方法分开给出处。N03 把两种教材取值放回同一题，分别重算，保留两种相反的初步判断。

## 数学与推导

| 位置 | 原文 | 核对的定义和条件 | 另做一次检验 |
|---|---|---|---|
| M01.frequency | [统计学导论第2版 §3.1](https://openstax.org/books/introductory-statistics-2e/pages/3-1-terminology) | 相对频率按实际次数统计，概率模型描述重复试验。 | 十次有七次正面，先填观测栏。下一次的机会还取决于模型。 |
| M01.tails | [统计学导论第2版 §4.3](https://openstax.org/books/introductory-statistics-2e/pages/4-3-binomial-distribution) | 二项分布的试验次数固定，各次独立、成功概率相同。 | 先约定只看正面偏多。公平模型下十次中至少七次有 176 种序列，共 1,024 种。改查两头时重列范围。 |
| M02.assignment | [商业统计导论第2版 §1.4](https://openstax.org/books/introductory-business-statistics-2e/pages/1-4-experimental-design-and-ethics) | 随机分配决定受试者进入哪组。 | 高分的几人仍有可能恰好抽中同一组。查分组方法后，还需看本次基线。 |
| M02.variance | [统计学导论第2版 §2.7](https://openstax.org/books/introductory-statistics-2e/pages/2-7-measures-of-the-spread-of-the-data) | 分清描述全部数据的总体方差与常用样本方差，两者分母不同。 | 六个数的离差平方和为 2,100。除以六得 350，除以五得 420。先说在描述谁。 |
| M02.bayes、S07.alerts | [数据科学原理 §3.4](https://openstax.org/books/principles-data-science/pages/3-4-probability-theory) | 条件概率的分母是已知条件发生的概率，还须保证分母大于零。 | 圈出所有收到的提醒。十次真实改期占十九次提醒，与五十次占五十五次，分母各是什么？ |
| M03.compound | [大学代数第2版 §6.1](https://openstax.org/books/college-algebra-2e/pages/6-1-exponential-functions) | 复利让本期利息成为下期计算的基数之一。 | 100 到 110 还容许每轮加 10。第二轮算出 120 或 121，才有机会区分这两个假设。 |
| M04.domain | [大学代数第2版 §6.3](https://openstax.org/books/college-algebra-2e/pages/6-3-logarithmic-functions) | 实数对数的底数大于零且不等于一，真数大于零。 | 若底数取一，任意实指数都给出一，怎样从结果倒推唯一指数？ |
| M04.rules | [大学代数第2版 §6.5](https://openstax.org/books/college-algebra-2e/pages/6-5-logarithmic-properties) | 同底的对数把正数相乘转成相加，依据是同底幂相乘时指数相加。 | 试两个 1。先加再取以 2 为底的对数得 1，各取对数再加得 0。 |
| M05.mirror | [物理 §16.1](https://openstax.org/books/physics/pages/16-1-reflection) | 镜面反射的入射角和反射角相等，角度都对着法线量。 | 在水平镜面和平地上再用相似三角形，10 ÷ 2 × 1.5 得 7.5 米。镜面倾斜就得重画。 |
| M06.trig | [代数与三角第2版 §7.2](https://openstax.org/books/algebra-and-trigonometry-2e/pages/7-2-right-triangle-trigonometry) | 给定直角三角形中的一个锐角，用对边、邻边和斜边的比定义三角函数。 | 换看另一个锐角，斜边不动，原来的对边变成邻边。正弦和余弦如何交换？ |
| M08.unit | [代数与三角第2版 §7.3](https://openstax.org/books/algebra-and-trigonometry-2e/pages/7-3-unit-circle) | 单位圆上，横坐标给出余弦，纵坐标给出正弦。 | 从 60 度再逆时针转 90 度，终点在左上方。先定符号，再核对横坐标为 −√3/2。 |
| M08.tangent | [代数与三角第2版 §7.4](https://openstax.org/books/algebra-and-trigonometry-2e/pages/7-4-the-other-trigonometric-functions) | 图 1 下方的正切定义以横坐标为分母，必须排除零。 | 四个轴端中，两个商为零，两个无定义。各转半圈再查一次。 |
| M09.valid | [哲学导论 §5.4](https://openstax.org/books/introduction-philosophy/pages/5-4-types-of-inferences) | 演绎有效性排除了前提全真、结论假的组合。 | 让甲假、乙真。“若甲则乙”和“乙”都真，甲却假。把肯定前件倒过来会出错。 |
| P02.sound、M09.sound | [当代数学 §2.7](https://openstax.org/books/contemporary-mathematics/pages/2-7-logical-arguments) | 只取本节开头对可靠演绎论证的完整说明。形式有效和各前提为真两项缺一不可。 | 校刊八点发电子版，九点发纸版。至少出一种、出了电子版都真，仍可出纸版。若推理有效，另查它的前提。 |
| M10.motion | [物理 §5.3](https://openstax.org/books/physics/pages/5-3-projectile-motion) | 忽略空气阻力、取恒定重力加速度，可把抛射运动水平竖直分开算。 | 多取整秒之间的一帧。即使原来几个时刻都合得上，也不能排除别的曲线。 |
| M10.velocity | [大学物理Ⅰ 第3章公式](https://openstax.org/books/university-physics-volume-1/pages/3-key-equations) | 恒加速度下，平均速度等于初末速度的算术平均。 | 保持两端速度相同，改成前半秒降完、后半秒匀速。再算两段位移，比较总位移。 |
| M10.radical | [大学代数 §1.3](https://openstax.org/books/college-algebra/pages/1-3-radicals-and-rational-exponents) | 实数中的算术平方根取非负值。 | 根号 9 取 3。解平方等于 9 的方程还得把 −3 代回去。 |
| M10.solve | [大学代数辅导 §2.5](https://openstax.org/books/college-algebra-corequisite-support/pages/2-5-quadratic-equations) | 二次项系数非零时可配方，实数解还取决于判别式的符号。 | 先看变形成平方后右边能否为负。若改用因式分解，直接除掉一个可能为零的因子会漏解。 |
| M10.vertex | [代数Ⅰ §9.9.2](https://openstax.org/books/algebra-1/pages/9-9-2-different-forms-of-quadratics) | 二次式的顶点形式能读出顶点和开口方向。 | 把飞行时间截短，顶点可能落在允许时段外。还须比较端点。 |
| M11.mapping | [大学代数 第3章概念](https://openstax.org/books/college-algebra/pages/3-key-concepts) | 函数为每个允许的输入指定唯一输出。 | 两段不同里程可以落在同一收费档。若倒查车费，能唯一还原里程吗？ |
| M11.inverse | [微积分预备 §3.9](https://openstax.org/books/precalculus/pages/3-9-modeling-using-variation) | 反比例变化对应非零常数乘积，输入不能为零。 | 固定面积时两边长取正。若去掉长度背景，代数关系还可能允许两个负数。 |
| M11.cooling | [代数与三角第2版 §6.7](https://openstax.org/books/algebra-and-trigonometry-2e/pages/6-7-exponential-and-logarithmic-models) | 牛顿冷却模型在环境温度恒定等条件下描述温差的指数衰减。 | 等间隔记录水温和室温。比较温差比值，再看直接用水温相除会怎样。 |
| M12.gravity、glossary.fall | [大学物理Ⅰ §3.5](https://openstax.org/books/university-physics-volume-1/pages/3-5-free-fall) | 近地表忽略空气阻力、忽略高度引起的重力变化时，重力加速度大小常取约 9.8 米每二次方秒。 | 心算取 10 会改变数值。比较实测时先还原这一近似，并约定坐标正方向。 |
| M12.limit、faq.rate | [微积分Ⅰ §3.1](https://openstax.org/books/calculus-volume-1/pages/3-1-defining-the-derivative) | 用非零间隔上的平均变化率取极限，得到一点的导数。 | 对平方函数在 3 处，先约去非零的 h，得到 6+h。只有两次读数时，谁能保证中间按平方变化？ |
| M12.marginal | [微积分Ⅰ §3.4](https://openstax.org/books/calculus-volume-1/pages/3-4-derivatives-as-rates-of-change) | 边际成本可由连续成本函数的导数近似描述。 | 平方成本在 3 处斜率为 6，从 3 件到 4 件却多 7。整件增量还须直接相减。 |
| M13.sums | [微积分Ⅰ §5.2](https://openstax.org/books/calculus-volume-1/pages/5-2-the-definite-integral) | 闭区间上连续时，各小段最大宽度趋于零，任选取样点的黎曼和有共同极限。 | 前两分钟不切，只把后面切得很碎。两个和仍差 12 升。两端读数相同还可画出中间凸起。 |
| M13.ftc | [微积分Ⅰ §5.3](https://openstax.org/books/calculus-volume-1/pages/5-3-the-fundamental-theorem-of-calculus) | 微积分基本定理第一部分，式 5.16。在闭区间上连续的被积函数，可由从固定起点累积的函数在内点求导得到。 | 积分给出净变化。若开始已有一桶水，求最后存量要加上它。端点另查单侧变化。 |
| M13.constant | [微积分Ⅰ §4.4](https://openstax.org/books/calculus-volume-1/pages/4-4-the-mean-value-theorem) | 中值定理的推论。在闭区间连续、内部可导，导数处处为零才可按该推论断定函数为常数。 | 停表一瞬若另跳一个数，内部斜率仍为零。查哪一端失去了连续性。 |

## 思想与证据

| 位置 | 原文 | 核对的定义和条件 | 另做一次检验 |
|---|---|---|---|
| P01.reason | [哲学导论 §5.1](https://openstax.org/books/introduction-philosophy/pages/5-1-philosophical-methods-for-discovering-truth) | 提出支持结论的理由，才有一段可供审查的论证。 | 排队少两分钟，办手续却多两分钟。理由能支持哪一段变短，能推出总时长变短吗？ |
| P03.random | [统计学导论第2版 §1.4](https://openstax.org/books/introductory-statistics-2e/pages/1-4-experimental-design-and-ethics) | 抽样和随机分配解决不同的设计问题。 | 给志愿者抽签分组，愿意来的人仍可能与没来的人不同。把两次选择分开画。 |
| P05.testimony | [哲学导论 §7.3](https://openstax.org/books/introduction-philosophy/pages/7-3-justification) | 证言在知识论中包括借他人陈述获取信息，使用范围不限于法庭。 | 请对方分别说明亲眼看见了什么、据此推断了什么。看见桥没倒，能判断它能承多大重量吗？ |
| P06.ethics | [哲学导论 第9章小结](https://openstax.org/books/introduction-philosophy/pages/9-summary) | 本章小结区分看后果、义务和品格等不同伦理进路。 | 两人都主张把钥匙给甲，一个看等待时间，一个看承诺。让这两个理由冲突再问一次。 |
| P06.straw | [哲学导论 §5.5](https://openstax.org/books/introduction-philosophy/pages/5-5-informal-fallacies) | 歪曲对方的论点再攻击，会造成稻草人谬误。 | 把排班异议和被反驳的话并排写。反驳后，原来那条异议还在吗？ |
| P07.mean | [统计学导论第2版 §4.2](https://openstax.org/books/introductory-statistics-2e/pages/4-2-mean-or-expected-value-and-standard-deviation) | 离散随机变量的期望按概率加权。 | 一次只可能得零枚或十枚，各占一半。期望是五枚，有哪一次能拿到五枚？ |
| P09.wisdom | [哲学导论 §1.1](https://openstax.org/books/introduction-philosophy/pages/1-1-what-is-philosophy) | 希腊词源可以帮助理解“爱智慧”这个说法。 | 会说词源还缺哪一步？请举出一个愿意让证据改变自己想法的具体决定。 |

## 社会与选择

| 位置 | 原文 | 核对的定义和条件 | 另做一次检验 |
|---|---|---|---|
| S01.scarcity | [经济学原理第3版 §1.1](https://openstax.org/books/principles-economics-3e/pages/1-1-what-is-economics-and-why-is-it-important) | 资源面对相互竞争的用途时会有稀缺，时间也可以成为限制。 | 把同一小时内的两项安排都画到日程上。增加经费后，时间冲突自动消失吗？ |
| S01.choice、S01.margin、S01.sunk | [经济学原理第3版 §2.1](https://openstax.org/books/principles-economics-3e/pages/2-1-how-individuals-make-choices-based-on-their-budget-constraint) | 机会成本要找放弃的最佳可行替代项。边际分析比下一步的得失，已经无法改变的成本与新选择分开。 | 若退票能拿回一半，哪一半仍受当前决定影响？若另一个场地关门，它还算可选项吗？ |
| S02.able、S02.balance | [经济学原理第3版 §3.1](https://openstax.org/books/principles-economics-3e/pages/3-1-demand-supply-and-equilibrium-in-markets-for-goods-and-services) | 同一价格、单位和时期下，需求量要兼看意愿和购买能力。核对供需数量相等的那一行。 | 两列都填七包，只找到表中一个均衡点。成交多少、分得公平吗，还需别的记录。 |
| S02.shift | [经济学原理第3版 §3.2](https://openstax.org/books/principles-economics-3e/pages/3-2-shifts-in-demand-and-supply-for-goods-and-services) | 保持其余条件不变，商品自身价格的变化对应沿曲线移动。买家人数等因素可能使整条曲线移动。 | 价格不变却多了一批买家，再沿原表找一行就会漏掉变化。 |
| S03.spill | [经济学原理第3版 §12.1](https://openstax.org/books/principles-economics-3e/pages/12-1-the-economics-of-pollution) | 交易双方之外的人也可能承担成本，构成负外部性。 | 把没参加预约却受影响的人列出来。若只有预约者自己付出时间，还能用这一理由吗？ |
| S03.good、learning_path.light | [经济学原理第3版 §13.3](https://openstax.org/books/principles-economics-3e/pages/13-3-public-goods) | 公共品要兼查非排他性和非竞争性。 | 路灯下多一个人通常不挤占别人的光。画笔即便免费借，也可能只能一人用。 |
| S04.compare | [经济学原理第3版 §33.1](https://openstax.org/books/principles-economics-3e/pages/33-1-absolute-and-comparative-advantage) | 绝对优势看同样投入的产量，比较优势看生产一单位要放弃多少别的产物。 | 算完制卡的机会成本，再给出交换比价和运输成本。分工后双方都得益吗？ |
| S04.capacity | [经济学原理第3版 §2.2](https://openstax.org/books/principles-economics-3e/pages/2-2-the-production-possibilities-frontier-and-social-choices) | 生产可能性边界依赖现有资源和技术。 | 人数和工时不变，工具换了。用原来的边界判断新产量前，先查每小时能做多少。 |
| S06.double、learning_path.double | [财务会计 §3.5](https://openstax.org/books/principles-financial-accounting/pages/3-5-use-journal-entries-to-record-transactions-and-post-to-t-accounts) | 复式分录涉及至少两个账户，借方总额与贷方总额相等。 | 存货借 50，现金贷 20，应付账款贷 30。一借两贷仍平衡，欠款要另记。 |
| S06.functions、learning_path.medium | [经济学原理第3版 §27.1](https://openstax.org/books/principles-economics-3e/pages/27-1-defining-money-by-its-functions) | 交换媒介、计价单位和储藏价值是可以分别检查的用途。 | 代币今天能买东西，过夜就失效。哪一种用途明天有问题？ |
| S08.simple、learning_path.simple | [代数预备 §6.4](https://openstax.org/books/prealgebra/pages/6-4-solve-simple-interest-applications) | 单利只按原本金计息。利率和期数须用相同时间单位。 | 本金 1,000，年利率 5%，两年利息 100。问期末余额还要加回本金。 |
| S08.compound | [当代数学 §6.7](https://openstax.org/books/contemporary-mathematics/pages/6-7-investments) | 复利把已计入本金的利息也放进下一期基数。 | 一年一结，两年后余额 1,102.50。与同利率的单利相比，多出的 2.50 从哪里来？ |

## 人生与创造

| 位置 | 原文 | 核对的定义和条件 | 另做一次检验 |
|---|---|---|---|
| L01.patterns | [心理学第2版 §11.1](https://openstax.org/books/psychology-2e/pages/11-1-what-is-personality) | 人格特质用相对持久的想法、感受或行为模式来描述。 | 只见到同学有一天没说话。换时间、换场合还出现吗？原因也相同吗？ |
| L03.appraisal | [心理学第2版 §14.1](https://openstax.org/books/psychology-2e/pages/14-1-what-is-stress) | 面对压力时，对威胁的判断和对可用资源的判断可以分开。 | 事情没变，多了一位可求助的人。哪一项判断可能改变？还得问当事人。 |
| L03.attribution | [心理学第2版 §12.1](https://openstax.org/books/psychology-2e/pages/12-1-what-is-social-psychology) | 解释他人行为时可能高估个人特质，忽略情境。研究也讨论文化差异。 | 同一人换个场合再观察。知道这种偏差存在，并不能把这一次的原因直接判给环境。 |
| L05.development | [心理学第2版 §9.1](https://openstax.org/books/psychology-2e/pages/9-1-what-is-lifespan-development) | 毕生发展研究身体、认知和社会心理等方面。本节还给出追踪观察的例子。 | 出现新表现先记发生场合。比较横断和纵向研究的设计，再看 L05.methods。 |
| L05.methods | [毕生发展 §1.5](https://openstax.org/books/lifespan-development/pages/1-5-lifespan-development-as-a-science-research-methods) | 横断研究在某时点比较不同年龄组，纵向研究按时间追踪同一批人。 | 改成追踪同一个人，老师和家庭的支持也会变。年龄增长能单独解释全部差异吗？ |
| C03.memory、P05.memory | [心理学第2版 §8.1](https://openstax.org/books/psychology-2e/pages/8-1-how-memory-functions) | 识别和回忆都涉及提取。知道如何描述与会执行一项技能也要分别观察。 | 拿走选项再问步骤，然后换根绳子请对方打结。三个成绩各能说明什么？ |
| C04.inertia | [基础物理 §4.2](https://openstax.org/books/college-physics/pages/4-2-newtons-first-law-of-motion-inertia) | 惯性参考系中，合外力为零时速度不变，静止也在其中。 | 车一刹，乘客还向前。先找改变乘客速度的外力，别凭空画一支叫惯性的力。 |

## 自然与模型

| 位置 | 原文 | 核对的定义和条件 | 另做一次检验 |
|---|---|---|---|
| N01.temperature | [化学第2版 第5章小结](https://openstax.org/books/chemistry-2e/pages/5-summary) | 温度属于强度性质，热描述因温差而传递的能量。 | 两杯 24 摄氏度的水混合，忽略其他能量交换和相变。水量加倍，温度也加倍吗？ |
| N01.conduction | [基础物理 §14.5](https://openstax.org/books/college-physics/pages/14-5-conduction) | 同一平板稳定导热时，材料性质和尺寸不变，传热速率与两侧温差成正比。 | 温差和厚度都加倍，比例中的两个倍数会怎样抵消？ |
| N03.mass | [化学 §1.2](https://openstax.org/books/chemistry/pages/1-2-phases-and-classification-of-matter) | 普通物理变化中的质量守恒要对着同一批物质检查。 | 冰化成水，称整杯还是捞出余冰称？若蒸气跑出边界，再查漏掉了什么。 |
| N03.melt、mental_models.melt | [大学物理Ⅱ §1.5](https://openstax.org/books/university-physics-volume-2/pages/1-5-phase-changes) | 图 1.15 中冰水共存的平台。在熔点附近，传入的热量可以用于相变。 | 看见温度不变，能推出冰的质量没变吗？还得称剩余的冰，或另记传入的热量。 |
| N03.latent | [物理 §11.3](https://openstax.org/books/physics/pages/11-3-phase-change-and-latent-heat) | 图 11.10 附近取冰的熔化潜热约 334 千焦每千克，折合 334 焦耳每克。另一教材取约 333。 | 50 克冰要 16,700 或 16,650 焦耳。16,675 落在两者之间。这两个近似值没有给出误差界，要查更精细的数据或观察余冰。 |
| N03.warm | [物理 §11.2](https://openstax.org/books/physics/pages/11-2-heat-specific-heat-and-heat-transfer) | 比热容联系质量、温差与吸收的热量。水每千克升高一度约需 4,186 焦耳。 | 按每克每度约 4.2 焦耳，原有 50 克水加 50 克融水，共需约 420 焦耳升高一度。 |
| N03.work | [大学物理Ⅱ §3.3](https://openstax.org/books/university-physics-volume-2/pages/3-3-first-law-of-thermodynamics) | 物质不进出的系统，取向外做功为正时，内能变化等于吸热减去对外做功。 | 把功改成外界对系统做功为正，符号也要一起换。只数吸热可能漏掉什么？ |
| N03.motion | [物理 §9.2](https://openstax.org/books/physics/pages/9-2-mechanical-energy-and-conservation-of-energy) | 运动、重力势能与其他形式的能量可以相互转化。 | 倒下的骨牌若撞到别的物体，不能只量这一块的速度。还要追查碰撞和发热。 |
| N03.turn | [物理 §6.1](https://openstax.org/books/physics/pages/6-1-angle-of-rotation-and-angular-velocity) | 角速度量的是单位时间内角度的变化，还要约定转动方向。 | 记录一块牌转过的角度，再量整排倒下的前沿走过的距离。两个速率的单位相同吗？ |
| N04.alleles、N04.drift、mental_models.drift | [生物学第2版 §19.1](https://openstax.org/books/biology-2e/pages/19-1-population-evolution) | 等位基因频率按基因拷贝数计。有限群体会出现随机漂变，也可同时受到选择作用。 | 两个 Aa 个体都带 A，四份拷贝中 A 却只占两份。只数颜色分不出漂变和选择。 |
| N04.selection | [生物学第2版 §19.3](https://openstax.org/books/biology-2e/pages/19-3-adaptive-evolution) | 影响繁殖成功的可遗传差异，可能使相应性状在后代中更常见。 | 两代颜色比例不同。若新来一群同色个体，选择还足以解释观察吗？ |
| N05.carbon、mental_models.carbon | [微生物学 §8.7](https://openstax.org/books/microbiology/pages/8-7-biogeochemical-cycles) | 图 8.24 的碳循环。固定碳和呼吸让碳在不同物质间转移。 | 把树和地面都圈在里面，叶子落下只换了位置。湿叶增重还要另查水分。 |
| N05.light | [生物学第2版 §46.2](https://openstax.org/books/biology-2e/pages/46-2-energy-flow-through-ecosystems) | 营养级之间的能量传递有限，一部分散为热。初级生产也可有化学能源。 | 热依然在能量账上，能直接让同一片叶子重新长出来吗？换到无光的环境还得查能源。 |
| N05.lynx、learning_path.neighbors | [生物学第2版 §45.6](https://openstax.org/books/biology-2e/pages/45-6-community-ecology) | 雪兔与猞猁的例子可以用来讨论捕食者和猎物数量的变化及滞后。同节还区分物种之间的竞争与互利。 | 观察到一先一后，再查食物供应与其他捕食者。曲线本身不能判定唯一原因。另看林地幼苗。相邻可能来自同样适宜的水分，先查两种植物各自的生长差异。 |
| N06.torque、learning_path.torque | [大学物理Ⅰ §10.6](https://openstax.org/books/university-physics-volume-1/pages/10-6-torque) | 力矩大小等于力的大小乘力臂。力臂是转轴到力的作用线的垂直距离。 | 重力竖直时看水平距离。重心恰在支点上方，重心和支点仍相隔一段，重力的力臂却为零。 |
| N07.signal、mental_models.signal | [心理学第2版 §5.1](https://openstax.org/books/psychology-2e/pages/5-1-sensation-versus-perception) | 感觉接收器把物理刺激转换成信号。对信号的解释另有环节。 | 两人报告的亮度不同。仅凭这两句话，能把差异定位在感光细胞上吗？ |
| N07.classical | [物理 §1.1](https://openstax.org/books/physics/pages/1-1-physics-definitions-and-applications) | 经典物理近似的适用范围要看尺度和速度等条件。 | 地面上缓慢倒下的骨牌与接近光速的物体，沿用相同近似前要先查哪一项？ |
| N07.choices | [微观经济学原理第3版 §6.3](https://openstax.org/books/principles-microeconomics-3e/pages/6-3-behavioral-economics-an-alternative-framework-for-consumer-choice) | 行为经济学研究实际选择与某些标准模型预测之间的偏离。 | 把信息、时间和偏好都写成假设。选择变化时，先查哪一项也变了。 |
| N08.ridge | [大学物理Ⅰ §8.4](https://openstax.org/books/university-physics-volume-1/pages/8-4-potential-energy-diagrams-and-stability) | 在机械能守恒的简化情形，势能高于总能量的位置无法到达。 | 只滑不转且无损耗时，差一焦耳也越不过去。能量够高仍要查途中有没有更高的坎、起始方向如何。 |
| Nfr.genetics | [生物学概念 §11.2](https://openstax.org/books/concepts-biology/pages/11-2-mechanisms-of-evolution) | 突变、迁移带来的基因流、漂变与选择都可能改变基因频率。 | 若迁入者更常携带某个版本，群体比例就能变。还要查原来群体的繁殖记录。 |

## 入口、学习路径与世界内核

| 位置 | 原文 | 核对的定义和条件 | 另做一次检验 |
|---|---|---|---|
| introduction.toss | [统计学 §3.2](https://openstax.org/books/statistics/pages/3-2-independent-and-mutually-exclusive-events) | 独立性表示得知前面结果后，指定事件的条件概率不变。 | 公平给出反面概率为一半，和过去结果独立让这个值在已知前五次后保持。只说公平还缺什么？ |
| introduction.rate | [代数Ⅰ §5.4.3](https://openstax.org/books/algebra-1/pages/5-4-3-exponential-change-the-growth-factor) | 指数增长模型在相等步长下有固定倍率。 | 12 ÷ 8 和 18 ÷ 12 同为 1.5。若前后经过的时间不相等，能据此推断每小时的倍率吗？ |
| independent_capability.cause | [心理学第2版 第2章术语](https://openstax.org/books/psychology-2e/pages/2-key-terms) | 混杂因素可能同时影响两个考察对象。 | 新老师既动员报名又另加全班练习。若只知道到任的日期，哪两条影响都还没有证实？ |
| learning_path.influence | [组织行为学 §12.1](https://openstax.org/books/organizational-behavior/pages/12-1-the-nature-of-leadership) | 领导可以从影响他人、协调行动与共同目标等方面观察。 | 材料缺货后谁找到了替代品，谁让各组愿意试用？只见签名不能还原过程。 |
| learning_path.heat | [解剖与生理学第2版 §24.6](https://openstax.org/books/anatomy-and-physiology-2e/pages/24-6-energy-and-heat-balance) | 汗水蒸发时能带走热量，潮湿空气会限制蒸发散热。 | 出汗一样多，一处汗滴落下，另一处汗水蒸发。查什么才能比较散热？ |
| mental_models.ball | [大学物理Ⅰ §15.2](https://openstax.org/books/university-physics-volume-1/pages/15-2-energy-in-simple-harmonic-motion) | 图 15.13 中势能谷底与峰顶附近，微小位移后的受力方向不同。 | 小球偏离最低点后会往哪边滚？若没有能量耗散，往回运动能保证最后停在最低点吗？ |
| world_logic.energy | [基础物理第2版 §7.6](https://openstax.org/books/college-physics-2e/pages/7-6-conservation-of-energy) | 守恒关系要包括系统边界内的各种能量和跨边界的传递。 | 机械能减少时，补查发热和对外做功。把环境也圈进来，哪些传递变成了内部转移？ |
| world_logic.drift | [生物学第2版 第19章小结](https://openstax.org/books/biology-2e/pages/19-chapter-summary) | 群体中基因版本比例变化的机制包括自然选择、基因流与遗传漂变等。 | 群体的比例变了，哪一条记录能区分迁入和原个体留下后代数的变化？ |
