# 哪一种模型能让读者多做一步？

这份复核覆盖 53 个教学位置和 6 个末章，每行都能回到两种语言的正文。先从读者卡住的一步反推所需工具，再让另一种可行办法接受同一个问题。改动条件后若结论会变，正文就得交代这个条件。末列是本地编辑的演算或设计建议，题目已公开给编辑，不能用来测陌生迁移。

- **看第一列的两篇原文。** 遮住解法，先写出候选解释和会改变结论的记录。只算对结果时，再问依据能否推广。第二列给出可回看的具体章节，会做那一步就可跳过。
- **查第三列的含义。** 中文写本章实际承担的推理。相邻的英文标记对应书中模型索引的第一个入口。比如第一性原理提示“从哪些条件出发”，证明相似仍须说明角与边的关系。一个索引名不能替代定理、机制或价值前提。
- **找最强的替代办法。** 在第四列的条件下改用它，再核对第五列。若两种解释产生同一记录，保留不确定性。需要真人参与的地方只写如何观察，不能把演练冒充结果。

[原有对照](models.md)记录较早的一组题和编辑评分，其中 C08 扫码题仍检验误信建议。下面重新检查产品分工，不继承那道题的分数。[小节对照](reading/README.md)追查搬动的原文。[来源和适用范围](sources.json)登记文献支持的具体判断。[形式证明](proofs/README.md)只覆盖给定前提的命题。独立中英判断和学习效果另行留证。

## 数学 · [从已知条件推出什么](../src/zh/learning_path.md#math-route) · [EN](../src/en/learning_path.md#math-route)

先分清约定、假设和推论。基本概率规则没有替我们断定硬币公平或各次独立。画在纸上的三角形采用欧氏几何。相似、勾股、差商极限、积分与净变化各有条件。把“这张表符合”改成“每个输入都成立”需要另一步证明。新路径让测高回到倍数，让逻辑回到一组反例，让函数比较指数与二次。线性顺读依然可用。

核对[独立事件](https://openstax.org/books/introductory-statistics-2e/pages/3-2-independent-and-mutually-exclusive-events)、[对数的定义域和底](https://openstax.org/books/precalculus-2e/pages/4-3-logarithmic-functions)、[导数定义](https://openstax.org/books/calculus-volume-1/pages/3-1-defining-the-derivative)与[微积分基本定理](https://openstax.org/books/calculus-volume-1/pages/5-3-the-fundamental-theorem-of-calculus)。常用的连续性条件足以给出本书的结论。换成跳变或尖角时，逐点检查。

| 章 | 卡住时回看 | 这道题用的模型与索引 | 什么时候换办法 | 换一个条件，能查到哪一步 |
|---|---|---|---|---|
| [M01](../src/zh/math/01-probability-intuition.md) [EN](../src/en/math/01-probability-intuition.md) | 起点 | 条件概率与样本空间 `probabilistic-thinking` | 能知道生成规则就枚举。装置的偏差未知，需采集重复数据并查稳定性。 | 袋里两红一白，均匀抽到红后，放回再混匀得 2/3。留在手里再抽得 1/2。第一抽的记录相同，少一句操作规则就没有唯一答案。 |
| [M02](../src/zh/math/02-statistics-judgment.md) [EN](../src/en/math/02-statistics-judgment.md) | M01 | 分布、分母与汇总 `probabilistic-thinking` | 目标只问总供货量时，按天数加权的均值就够。问哪天断货要看次序。 | 两天分别到 3、7 件或 5、5 件。初存为零且每天先到货再取 5 件，前一种首日缺 2 件。均值相同不能推出满足情况相同。 |
| [M03](../src/zh/math/03-exponential-growth.md) [EN](../src/en/math/03-exponential-growth.md) | M02 | 固定倍数的递推 `compounding` | 每次固定增加三件时用加法，看到容量约束时需重查增长规则。 | 从 3 到 6，下一轮可为 9 或 12。若最多装 8，两种规则都显示 8。改用能装 12 的盒子再试，或记下没装进去的数量。 |
| [M04](../src/zh/math/04-logarithms.md) [EN](../src/en/math/04-logarithms.md) | M03 | 指数的逆运算 `compounding` | 问做满几轮才越过门槛，整数试算和相邻两项夹逼常更直接。 | 每轮翻倍，从 3 开始攒够 20。两轮 12，三轮 24，首次够用是第三轮。若须恰好 20，往后也达不到。底为 1 时所有轮数给同一倍数，逆向问题无唯一解。 |
| [M05](../src/zh/math/05-similar-triangles.md) [EN](../src/en/math/05-similar-triangles.md) | M03 | 相似与尺度 `scale-thinking` | 斜地、立杆倾斜或光线不同，先做现场测角或把地面坡度放进图。 | 两根竖杆立在同一水平地面，同时测影，日光近似平行。高 2 米的杆影长 3 米，另一影长 9 米。由两对等角得同一高影比，另一杆约高 6 米。相似图形对应边长比为 3 时，面积比为 9。 |
| [M06](../src/zh/math/06-pythagorean-theorem.md) [EN](../src/en/math/06-pythagorean-theorem.md) | M05 | 直角距离与逆命题 `first-principles` | 任意夹角下要知道角度或第三边。只测两条边不足以定形。 | 3、4、5 满足 9 + 16 = 25，长边对直角。第三边改为 6，三边仍能成三角形，平方和却不同。 |
| [M07](../src/zh/math/07-circles.md) [EN](../src/en/math/07-circles.md) | M06 | 圆心距、弦与半径 `first-principles` | 整圆能量直径时直接取半。只剩一段弧要加测弓高。 | 弦长 8、弓高 2，垂直平分弦。半径平方为 4² + (r − 2)²，消去 r² 得 4r = 20，半径 5。若只有长 8 的弦，半径还可取 4。 |
| [M08](../src/zh/math/08-rotation-projection.md) [EN](../src/en/math/08-rotation-projection.md) | M05 M07 | 旋转与正投影 `first-principles` | 近大远小的照片须有尺度参照，必要时再从侧面量。 | 长和高都为 2 厘米的长方体，宽可为 1 或 3 厘米。从正面看都是边长 2 厘米的正方形，体积却是 4 或 12 立方厘米。按同一比例尺画侧视图就能区分。 |
| [M09](../src/zh/math/09-logic-argumentation.md) [EN](../src/en/math/09-logic-argumentation.md) | M02 | 演绎有效性与反例 `first-principles` | 归纳能产生猜想。断言全体成立时，须穷尽有限范围或作一般证明。 | 两组数 1、5 和 3、3 都平均为 3。用它反驳“同均值必同分布”。这没有否定“同分布的有限数据均值相同”。 |
| [M10](../src/zh/math/10-quadratic-families.md) [EN](../src/en/math/10-quadratic-families.md) | M06 M09 | 二次关系与约束最优 `first-principles` | 只有少数离散选项时直接列举，定义域不能留到最后才看。 | 周长 16 的矩形，面积为 x(8 − x)。允许 4 得 16。只许 2 或 5，分别得 12 和 15，改选 5。 |
| [M11](../src/zh/math/11-functions-modeling.md) [EN](../src/en/math/11-functions-modeling.md) | M03 M10 | 输入、输出与定义域 `first-principles` | 要反查某个输出发生几次，用方程或分段反求。预测散乱观测要另建误差模型。 | 平方把 2 和 −2 都送到 4。反查时若输入限为非负，只剩 2。没有限制就不能套一个单值逆函数。 |
| [M12](../src/zh/math/12-calculus-rates.md) [EN](../src/en/math/12-calculus-rates.md) | M11 | 平均变化率与局部极限 `marginal-thinking` | 只有离散数据时先报区间平均率。要断言唯一瞬时率需额外的局部规律。 | 对位置 (2t + 1)²，t = 2 时非零间隔 h 的差商为 20 + 4h。两边趋近 20。三个整秒位置也能用折线连接，在接点没有同一斜率。 |
| [M13](../src/zh/math/13-calculus-accumulation.md) [EN](../src/en/math/13-calculus-accumulation.md) | M12 | 有向累积与初值 `compounding` | 问总吞吐量时分别累计两个方向。问净变化才相抵。 | 每分钟进 3 升，持续两分钟。随后只出水，一分钟出 2 升。净增 6 − 2 = 4 升。初存 4 升时，终存和流入流出总量碰巧都是 8 升。初存改成 5 升，终存变成 9 升，总流量仍是 8 升。 |
| [M14](../src/zh/math/14-comprehensive-self-check.md) [EN](../src/en/math/14-comprehensive-self-check.md) | M02 M04 M08 M13 | 综合复习，选择证据与运算 `probabilistic-thinking` | 只汇报最后存量时，直接量一次更快。问变化过程才需要时间记录。 | 终存都为 8 升，画两条不同的进出记录。要求给出中途一个读数，能区分自己画的两条曲线，并解释为何未必排除第三条。 |

## 思想 · [哪一条前提在支撑判断](../src/zh/learning_path.md#philosophy-route) · [EN](../src/en/learning_path.md#philosophy-route)

论证有效性、证据可信度和行动理由分开验。先重写一个明确命题。逻辑题尝试使前提全真而结论假，因果题尝试构造另一段可能的历史，价值题公开权衡标准并让受影响的人有机会拒绝。把“有效”和“结果好”混在一起，读者容易拿一次幸运替推理担保。

复核[逻辑后承](https://plato.stanford.edu/entries/logical-consequence/)、[决策理论](https://plato.stanford.edu/entries/decision-theory/)、[价值多元](https://plato.stanford.edu/entries/value-pluralism/index.html)和[斯多葛学派](https://plato.stanford.edu/entries/stoicism/)。这里用经典演绎检验具体论证。预期得分和预期效用的排序可能不同，取舍练习也不代表一个学派的全部主张。

| 章 | 卡住时回看 | 这道题用的模型与索引 | 什么时候换办法 | 换一个条件，能查到哪一步 |
|---|---|---|---|---|
| [P01](../src/zh/philosophy/01-problem-framing.md) [EN](../src/en/philosophy/01-problem-framing.md) | 起点 | 问题界定 `problem-framing` | 目标与边界已经约定时，直接测瓶颈更快。 | 分拣少 5 分钟，等车多 10 分钟，其他环节相同且依次进行。顾客晚收 5 分钟。先写清要缩短哪一段。 |
| [P02](../src/zh/philosophy/02-arguments-and-reasoning.md) [EN](../src/en/philosophy/02-arguments-and-reasoning.md) | P01 | 前提、结构与结论 `argument-anatomy` | 判断史料的真假还要查来源。形式有效无法替你辨伪。 | “若通过就贴蓝标”，不能由蓝标反推验收通过。给所有通过的产品和一台没通过的展示样机都贴蓝标，前提仍真。再补“只有通过验收才贴”才排除此例。 |
| [P03](../src/zh/philosophy/03-evidence-and-science.md) [EN](../src/en/philosophy/03-evidence-and-science.md) | P02 | 因果问题与对照 `causal-inference` | 若只需估计下一次成绩，可以预测。要分配训练时间还得查训练的净作用。 | 训练组多 6 分，对照组多 8 分，增幅差为 −2 分。先查分组、失访和试题是否可比。若按原班比较，还要问不训练时的进步趋势是否可比。不能仅凭这一个差给训练定性。 |
| [P04](../src/zh/philosophy/04-cognitive-biases.md) [EN](../src/en/philosophy/04-cognitive-biases.md) | P02 | 选择性注意与证据筛选 `heuristics-and-biases` | 支持性证据较多也可能确实因为它更常出现。 | 保存 6 条支持、2 条反对。可选各 10 条时两种保留率为 60% 和 20%。可选为 9 条和 3 条时同为 2/3。缺了可选集就不能判断偏选。 |
| [P05](../src/zh/philosophy/05-knowledge-and-expertise.md) [EN](../src/en/philosophy/05-knowledge-and-expertise.md) | P03 P04 | 证词、专长与校准 `epistemic-calibration` | 能低成本直接核查的事实，先查实物或原始记录。 | 预报把握均为七成的 20 次中对 14 次，观察频率吻合。还要比较基准、任务种类和未发表的预报。单次兑现和能教会别人都须另查。 |
| [P06](../src/zh/philosophy/06-ethics-and-values.md) [EN](../src/en/philosophy/06-ethics-and-values.md) | P02 | 价值冲突与行动理由 `value-pluralism` | 若已一致同意按某个总量排序，可以计算最优项。遇到承诺、权利和例外，先讨论规则。 | 甲已有预约，乙只有这一次演出机会。分别写守约与救急的最强理由，再加入甲同意改期的记录。哪条分歧消失，谁仍在承担代价？ |
| [P07](../src/zh/philosophy/07-decisions-under-uncertainty.md) [EN](../src/en/philosophy/07-decisions-under-uncertainty.md) | P03 P06 | 期望与下行风险 `expected-value-and-risk` | 若只关心过线，直接比较过线概率比平均分有用。 | 稳得 5，或各半概率得 0、12。平均 5 与 6，至少 4 分才能继续时过线概率为 1 与 1/2。先确定目标和能否承受出局。 |
| [P08](../src/zh/philosophy/08-stoicism-and-practical-wisdom.md) [EN](../src/en/philosophy/08-stoicism-and-practical-wisdom.md) | P01 P06 | 可控行动与外部条件 `dichotomy-of-control` | 能与场地方协调时，列出可影响的事情比一概放弃更有用。 | 可以发雨天通知，不能保证所有人读到。若承诺人人获知，应取得回复、追查遗漏。若无联络手段，改写承诺并预备现场告知。 |
| [P09](../src/zh/philosophy/09-comprehensive-review.md) [EN](../src/en/philosophy/09-comprehensive-review.md) | P05 P07 P08 | 综合复习，裁决有争议的建议 `problem-framing` | 指标冲突时，更多数据可能改进预测，不能自动决定优先级。 | 先把“每个人都应参加”拆成效果、外推和正当性。给出一条能推翻效果判断的记录和一个仍需本人同意的情形。 |

## 社会 · [规则变了，谁会跟着改变选择](../src/zh/learning_path.md#society-route) · [EN](../src/en/learning_path.md#society-route)

从稀缺资源出发。分工要算放弃的另一件事，分配要听见没入场的人，延期要兑现承诺。记账等式、给定可行集里的比较、对人会如何行动的猜测，分别用两边对账、枚举选项、观察行为来查。公共物品要查排他性和使用是否互相挤占，共用的一个球场会拥挤，不能照搬广播的假设。

核对[机会成本与比较优势](https://openstax.org/books/principles-economics-3e/pages/33-1-absolute-and-comparative-advantage)和[英格兰银行对信贷的解释](https://www.bankofengland.co.uk/quarterly-bulletin/2014/q1/money-creation-in-the-modern-economy)。前者比较给定技术下的相对成本，不保证换工后每个人都受益。后者分析现代银行体系中资产负债同时增加的情形，不能推出信贷没有约束。

| 章 | 卡住时回看 | 这道题用的模型与索引 | 什么时候换办法 | 换一个条件，能查到哪一步 |
|---|---|---|---|---|
| [S01](../src/zh/society/01-scarcity-and-choice.md) [EN](../src/en/society/01-scarcity-and-choice.md) | 起点 | 可行方案与机会成本 `opportunity-cost` | 要问能否付得起，先列当期现金，再谈放弃的价值。 | 空出的一小时可接价值 6 的长单，或接两份各值 4 的短单。若无衔接时间，两份正好一小时，放弃这小时的代价是 8。加十分钟路程就可能变成 6。 |
| [S02](../src/zh/society/02-markets-and-prices.md) [EN](../src/en/society/02-markets-and-prices.md) | S01 | 价格、供需与配给 `supply-and-demand` | 价格固定、供给已满时，排队和候补记录比销量更有用。 | 十二张票都售完，想买的可能有十二人，也可能有二十人。加开四个座，保持价格，记录原候补中能来几人。低到场还可能是通知太迟。 |
| [S03](../src/zh/society/03-market-failures.md) [EN](../src/en/society/03-market-failures.md) | S02 | 外部性与物品属性 `externalities` | 排队者挤占名额时可先按容量管理。波及周围居民时还要核算未入场者的处境。 | 场地方和顾客合计多得 5，邻居损失 8。若可用相同单位且只计这两项，合计少 3。赔款改变分配，噪声还在。隔音会改变损失本身。 |
| [S04](../src/zh/society/04-trade-and-growth.md) [EN](../src/en/society/04-trade-and-growth.md) | S01 | 相对成本与交换 `comparative-advantage` | 无法分割、技能要现学或运输费很高时，枚举可行的整套安排。 | 一小时甲能做六张卡或三个盒，乙能做四张卡或一个盒。线性可分时每张卡分别放弃半盒和四分之一盒。乙替甲做两张卡，合计节省 1 − 0.5 = 0.5 盒的产量。若这一批的运送要另花一盒，净损半盒。 |
| [S05](../src/zh/society/05-institutions-and-cooperation.md) [EN](../src/en/society/05-institutions-and-cooperation.md) | S03 | 激励、监督与集体行动 `collective-action` | 若是相互不知道对方在做什么，先共享排班表再讨论奖惩。 | 每报一条得一分，同一件事拆成三张单得三分。改为按解决的独立事件记分，检查重复提交，也抽查有没人把两件不同的事并成一件。 |
| [S06](../src/zh/society/06-money-credit-and-debt.md) [EN](../src/en/society/06-money-credit-and-debt.md) | S01 | 跨期承诺与双方账本 `credit-and-time-value` | 若只要确认今天到账多少，读当日流水。要判断能否履约就加到期表。 | 借款入账 100，存款和债务同增 100。忽略费用，借款人净值变化为零。若用 60 买了设备，现金少 60，要看设备价值才能算新净值。 |
| [S07](../src/zh/society/07-information-media-and-networks.md) [EN](../src/en/society/07-information-media-and-networks.md) | S05 | 信息来源与传播网络 `information-diffusion` | 估计触达面要数不同接收者。评估证据要追不同的观察。 | 三份海报抄自同一张表，十人看到。多一次转发可能多一位读者，仍只有一路记录。另一次现场清点才可能独立，还要查是否沿用同一份名单。 |
| [S08](../src/zh/society/08-financial-cycles.md) [EN](../src/en/society/08-financial-cycles.md) | S06 S07 | 杠杆、现金缺口与反馈 `financial-cycles` | 长期偿付能力先估资产和债务，短期支付看可动现金和时间。 | 资产 100、负债 80，资产跌 10，净值由 20 到 10。若其中现金只有 5、今天到期 20 且无流入，仍缺 15。买家很少时，急售还可能压低价格。 |
| [S09](../src/zh/society/09-comprehensive-review.md) [EN](../src/en/society/09-comprehensive-review.md) | S04 S05 S08 | 综合复习，改变资源分配规则 `opportunity-cost` | 若目标只问用满多少时段，按使用率比较。若还要扩大参与，得按队去重。 | 十个开放时段，原先订十段用八段，后来订六段用六段。预约兑现率从八成升到十成。分别画出六段给一队和给六队的表。再查没申请的原因，不从两周差直接推押金的效果。 |

## 人生 · [本人愿意继续吗，怎样知道前一次判断错了](../src/zh/learning_path.md#life-route) · [EN](../src/en/learning_path.md#life-route)

先把对自己的猜测写成带时间的预测。动机、疲劳、情绪、关系和价值是不同的问题。一张精力表可以帮人调整工作时段，却没有统一的生理刻度。带队时还得问同伴能不能拒绝，负责人走后谁有条件接手。个人小试只支持有限的下一步，不能越过本人替他判断意义或作诊断。

核对[自我决定理论](https://selfdeterminationtheory.org/theory/)、[健康行为的习惯形成研究综述](https://pubmed.ncbi.nlm.nih.gov/39685110/)和 [OECD 主观幸福感测量建议](https://www.oecd.org/en/publications/oecd-guidelines-on-measuring-subjective-well-being-2025-update_9203632a-en/full-report/measuring-subjective-well-being_b4b53f27.html)。理论提出可区分的需要。不同任务和个人之间的差异很大，不能借一个时间常数给读者定期限。题目顺序和问的时段也可能改变回答。

| 章 | 卡住时回看 | 这道题用的模型与索引 | 什么时候换办法 | 换一个条件，能查到哪一步 |
|---|---|---|---|---|
| [L01](../src/zh/life/01-self-knowledge-and-calibration.md) [EN](../src/en/life/01-self-knowledge-and-calibration.md) | 起点 | 预测校准与误差分布 `metacognitive-calibration` | 若要留出足够的车程，迟到的代价比平均误差更重要。 | 两趟都估 20 分钟，实际 15 和 25。有符号误差平均为零，绝对误差平均为五分钟。若多花五分钟就会误车，下一次先查时段再留余量。 |
| [L02](../src/zh/life/02-motivation-goals-and-habits.md) [EN](../src/en/life/02-motivation-goals-and-habits.md) | L01 | 动机、线索与重复行为 `self-determination` | 任务本身太难时先拆小，缺少自主选择时先问本人。 | 同样听到铃声，容易的曲子练了，难的没练。轮换曲目、难度和时段，分开记有没有开始、做了多久、自己愿不愿继续。一次顺利没证明已成习惯。 |
| [L03](../src/zh/life/03-emotions-stress-and-resilience.md) [EN](../src/en/life/03-emotions-stress-and-resilience.md) | L01 | 情绪解释与可支配精力 `emotion-regulation` | 真实的负担未变时，调整分工或休息可能比换一种解释更有效。 | 晚班接连漏抄两行，白班没有。核对总行数、难度、休息和被打断次数。先试减少打断，分别记漏抄率和疲劳自评，不能由错字推断态度。 |
| [L04](../src/zh/life/04-learning-from-experience.md) [EN](../src/en/life/04-learning-from-experience.md) | L01 | 经验、反馈与再试 `experiential-learning` | 目标明确且错误稳定时，直接练薄弱步骤，再用另一种题检查。 | 十份求助原来两份重开，后来十份中四份重开。首次回复可能更快。按相近难度比较直到解决的总时长，别遗漏仍未解决的件。 |
| [L05](../src/zh/life/05-relationships-and-communication.md) [EN](../src/en/life/05-relationships-and-communication.md) | L03 | 关系、发展与带队 `social-connection` | 对方已经能做时，退到随时可问可能比代办更有用。 | 新组长接任后少问三次，可能会了，也可能怕问。请他独立交一次班，留私下求助的入口，问哪一项仍缺权限。先征得同意，不把沉默当承诺。 |
| [L06](../src/zh/life/06-meaning-values-and-wellbeing.md) [EN](../src/en/life/06-meaning-values-and-wellbeing.md) | L01 L05 | 当下体验、生活评价与意义 `eudaimonic-wellbeing` | 若要决定当晚是否休息，先看当下感受和现实负担。 | 两人都说“累”，一周后只有一人愿再去。分开问当时感受、这件事值得在哪里和能否继续。固定问法和顺序，下一周仍可能有新约束。 |
| [L07](../src/zh/life/07-life-strategy-under-uncertainty.md) [EN](../src/en/life/07-life-strategy-under-uncertainty.md) | L04 L06 | 保留选择与信息价值 `real-options` | 若试用无论结果如何都不会改变选择，直接决定可能更省。 | 试用费 2 元，不能退。试用有一成机会避免 10 元损失，其他情况没有收益。只按平均金额算，预期省 1 元，扣费后净亏 1 元。机会增至一半时预期省 5 元，扣费后净省 3 元。 |
| [L08](../src/zh/life/08-choices-and-responsibility.md) [EN](../src/en/life/08-choices-and-responsibility.md) | L05 L07 | 承诺、责任与行动条件 `stakeholder-analysis` | 紧急事项可以预先指定代理人，仍须验证知情、同意和权限。 | 发出通知，有人回复“我到场”，却无人能开门。补门禁权限后试一次，再问若无人到场谁发现、谁联系候补。对方可以拒绝。 |
| [L09](../src/zh/life/09-comprehensive-review.md) [EN](../src/en/life/09-comprehensive-review.md) | L02 L04 L08 | 综合复习，可撤回的小决定 `metacognitive-calibration` | 若试行给他人造成不可逆损失，先改试验或停止。 | 把晚间练习移到早晨，同时改了任务。即使进步也分不清原因。先固定任务难度，约好撤回条件，再查次周换题时能否独做、是否还愿继续。 |

## 创造 · [怎样把承诺交给另一组人兑现](../src/zh/learning_path.md#craft-route) · [EN](../src/en/learning_path.md#craft-route)

从有人没办成的事往回走。问他要达成什么，再画功能、约束和失败后的补救。用原型暴露风险，用交班检验组织。AI 可参与生成候选、对照或提醒。谁持有生效的票、谁核实、谁能叫停，必须在多人同时行动时仍讲得清楚。纸、人工和自动化方案接受同一组试验。

核对[端到端服务](https://www.gov.uk/service-manual/service-standard/point-2-solve-a-whole-problem)、[自动化的四类功能](https://doi.org/10.1109/3468.844354)、[提取与间隔](https://ies.ed.gov/ncee/wwc/PracticeGuide/1)及[产品方案现场实验的表 2](https://pubsonline.informs.org/doi/pdf/10.1287/orsc.2025.20702#page=10)。服务原则属于设计建议。研究中的方案评分不等于用户办成率、维护成本或销量，不能用那一张表替本书的交付试验背书。

| 章 | 卡住时回看 | 这道题用的模型与索引 | 什么时候换办法 | 换一个条件，能查到哪一步 |
|---|---|---|---|---|
| [C01](../src/zh/craft/01-choosing-problems.md) [EN](../src/en/craft/01-choosing-problems.md) | 起点 | 目标、手段与服务全过程 `means-ends-analysis` | 已有可靠标准而瓶颈确定时，可先直接修复。 | 机台登记从 5 分钟降为 2 分钟，新流程要求另排 6 分钟且不能同时办理。总计多 3 分钟。先看谁走到一半就离开，再决定是否保留机台。 |
| [C02](../src/zh/craft/02-design-and-abstraction.md) [EN](../src/en/craft/02-design-and-abstraction.md) | C01 | 功能分解与接口约定 `functional-decomposition` | 若只有一个低成本环节，直接试完整实物更快。 | 把借用分成查空档、占票和通知。查到“有”后另一柜台先取走唯一的票。若通知只凭查到的结果就发，会出现两份承诺。 |
| [C03](../src/zh/craft/03-learning-and-mastery.md) [EN](../src/en/craft/03-learning-and-mastery.md) | C02 | 提取、反馈与迁移练习 `retrieval-practice` | 头一次完全不会时，先给一个做完的例子，再逐步撤走提示。 | 能照抄四行程序，合上后换成空表、重复名和末行才出现的名字。先手算预期，运行后定位第一处不符。隔天改计数口径再做。 |
| [C04](../src/zh/craft/04-writing-and-communication.md) [EN](../src/en/craft/04-writing-and-communication.md) | C02 | 按读者将要采取的行动写作 `audience-design` | 参与者共用现场信号时，约好一个简单记号可能更快。 | “周五前还”让一人在周四关门前来，另一人在周五中午来。先确定原意，补当地日期、几点、到柜还是寄出。换人读，只看他怎么安排。 |
| [C05](../src/zh/craft/05-making-and-engineering.md) [EN](../src/en/craft/05-making-and-engineering.md) | C04 | 原型与对照试验 `prototype-testing` | 若只问整件能否交付，可先做验收试验。追究哪项改动起作用需对照。 | 纸和胶一起换后封口牢了。交叉做旧旧、旧新、新旧、新新，在相同条件下重复。只有新新稳定时，要查两者配合，不单独归功于胶。 |
| [C06](../src/zh/craft/06-quality-and-taste.md) [EN](../src/en/craft/06-quality-and-taste.md) | C01 C05 | 硬约束、偏好与质量 `multi-criteria-decision` | 若所有方案都满足硬条件，再比表达、喜好与成本。 | 五次耗时 2、2、2、2、7 秒，平均 3 秒。另一方案次次 4 秒。要求每次不超 6 秒则只保留后者。放宽到 7 秒，两者都过这轮，仍须再验别的用户。 |
| [C07](../src/zh/craft/07-collaboration-and-coordination.md) [EN](../src/en/craft/07-collaboration-and-coordination.md) | C04 C06 | 协作、合并与交接 `team-coordination` | 一人可在期限内完整交付时，增加交接点可能只会加成本。 | 两人各自校对正确，合并时旧图盖掉新图。用交付件对批准版本，再让下一班从实际入口独取。记录谁可撤回、谁通知已取件的人。 |
| [C08](../src/zh/craft/08-tools-and-ai.md) [EN](../src/en/craft/08-tools-and-ai.md) | C02 C07 | 人机分工与独立核查 `function-allocation` | 单张实体票足以控制稀缺名额时，自动起草可以试，自动承诺未必值得。 | 两柜台先后收到同一请求，另有一位来客。让 AI 写回信，人核对原票、请求号和取消记录。缺记录就暂停。重复消息不能增加库存，也不能让已取消的旧申请复活。 |
| [C09](../src/zh/craft/09-deliver-and-review.md) [EN](../src/en/craft/09-deliver-and-review.md) | C03 C08 | 综合复习，可维护的交付 `means-ends-analysis` | 若仍须作者在旁解释，先缩小承诺并交回原型。 | 让下一班独自处理一次换站和一次迟来的确认。只有南站确实持票且确认匹配才能撤北站。丢信会占两张，要求下一班说明谁查账、谁通知和何时停止新申请。 |

<a id="function-allocation-trial"></a>

### 创造第八章换题后，谁能发出更正？

**先各自作答。** 剧社要发两场排练通知。周六和周日的戏同名，各有一张签过字的场地单。周六的单子刚从甲厅改为乙厅，周日没变。工具起草了“两场都改到乙厅”，周六有两个人已收过旧通知。你接这个班，交给下一班什么？每份只允许发经负责人核准的版本。若手写并核准每份需四分钟，用工具要一次设置十二分钟，每份连核准需两分钟，今天怎么选？下次有八份呢？两种做法的发送时间相同。

**Try it in English.** Two rehearsals have the same title. Each has a signed room slip. Only Saturday’s slip has changed from Hall A to Hall B. A tool drafts “Both rehearsals move to Hall B.” Two people already have Saturday’s old notice. What would you leave for the next shift? The lead must approve each version before it goes out. Writing and checking each by hand takes four minutes. The tool takes twelve minutes to set up for a batch, then two minutes per notice including approval. Sending takes the same time either way. What would you choose for two notices? For eight?

<details><summary>对照一种交接办法 · Compare one handoff</summary>

先把两张原单按日期分开，查哪一张有更新。草稿把一次变更写成了两次。仅凭错句，还不知道错误怎么来的。周六按乙厅改，周日照原单，题面没说周日在哪一厅。把日期、原单版本、核准人和实发版本写在一起。给已收旧稿的两人发更正，标出谁还没有回话。下一班从旧通知重放一次，若又把过期版本发了出去，就先停发并修复检查。

Separate the slips by date. The draft reports two changes where there was one. We cannot infer the cause from that error alone. Saturday moves to B. Keep Sunday’s signed room, which the question never names. Log the date, slip version, approver and version actually sent. Correct both old notices and track unconfirmed receipt. Have the next shift retry a stale notice. Stop sending if the old version still goes through.

两份手写用 8 分钟，工具要 12 + 4 = 16 分钟。八份分别要 32 和 12 + 16 = 28 分钟。每份省两分钟，做满六份才抵掉设置时间。设核准质量相同，八份时多花四分钟修错就打平。若版本对不上，即使能省时间，也不能发。

For two notices compare 8 minutes with 16, and for eight compare 32 with 28. Saving two minutes per notice covers setup at six. Four extra minutes correcting the eight drafts erase the saving, assuming equal final quality. No time saving authorizes a mismatched version.

</details>

**本轮编辑评分** `C08 function-allocation 3332232 / 24 / 11111`。C1 预约、排练通知和展签更正都有可撤回的草稿与已经生效的行动，隔年迁移仍待测。C2 换批量、换修错时间，工具逐份更快却可能整体更慢。C3 决定能否发出、何时停发。C4 [原论文](https://doi.org/10.1109/3468.844354)支持分开讨论四类功能，分钟数和签字规则是例题设定。C5 这一步让末章的换站和交班有了明确的检查点。C6 识别错误建议还要防止旧信息再次送达。C7 初学者先处理一张票，跨站恢复留给末章。本章不要求开发自动发送系统。

五项检验可分开复做。先按日期演一次，再把两份改成八份，看看更省时的办法有没有变。然后逐步分工。值班人取两张签过字的原单，工具可标出改动，负责人对照原单批准，发送程序只发与批准版本一致的通知。

最后检查边界和能推出的新判断。缺了周日的原单，值班人也不能猜厅名。旧版本曾经获得批准，重发时还要查批准是否仍然有效。两份时手写就够了。这次用同一组条件核对两种语言，没有观察真实交班，也没有改动研究试题或评分。

## 自然 · [什么观察能区分两种机制](../src/zh/learning_path.md#nature-route) · [EN](../src/en/learning_path.md#nature-route)

先画系统边界，另画观测过程。守恒量、观测读数与解释读数的模型要分开。局部规则可通向群体与网络，物质和能量的去向可通向生态。选择要查可遗传差异及后代，测量要有可追查的参照。判断临界转变还要看干扰撤走之后的过程。

核对[机械能的条件](https://openstax.org/books/university-physics-volume-1/pages/8-3-conservation-of-energy)、[自然选择与其他演化因素](https://openstax.org/books/biology-2e/pages/19-3-adaptive-evolution)、[测量误差术语](https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-d1-terminology)和 [IPCC 第一章 §1.4.4.3](https://www.ipcc.ch/report/ar6/wg1/chapter/chapter-1/)。系统发生突变、存在临界阈值、不可逆是不同主张。观测期短还可能把缓慢恢复看成没有恢复。

| 章 | 卡住时回看 | 这道题用的模型与索引 | 什么时候换办法 | 换一个条件，能查到哪一步 |
|---|---|---|---|---|
| [N01](../src/zh/nature/01-systems-and-feedback.md) [EN](../src/en/nature/01-systems-and-feedback.md) | 起点 | 存量、流量与反馈延迟 `feedback-loops` | 只有一次盘点差时，收支表足够。要预测补货后的起伏，得再写触发条件和到货延迟。 | 初存 9，每天进 2 出 3，按此三天剩 6。若到 7 就下单，问当天还是两天后入账，不能把订单当现货。 |
| [N02](../src/zh/nature/02-complexity-and-emergence.md) [EN](../src/en/nature/02-complexity-and-emergence.md) | N01 | 局部相互作用与涌现 `emergence` | 若有统一口令或共同刺激，也能形成整齐队形。 | 六人围成圈，铃响时都向右。可能每人都听铃，也可能每人跟前一人的上一次方向。下一步铃声不变，只让甲改向左。再走一步，前一种规则下乙仍向右，后一种规则下跟着甲的乙改向左。 |
| [N03](../src/zh/nature/03-energy-matter-and-transformation.md) [EN](../src/en/nature/03-energy-matter-and-transformation.md) | N01 | 系统边界与能量收支 `energy-conservation` | 只考察质量时可追物料。问温度还需材料、相变、热和功的数据。 | 密封的冰水只通过热交换吸收 60 焦耳、放出 15 焦耳，无外功、整体机械能无变化，内能增加 45 焦耳。冰可能在熔化，温度不必上升。 |
| [N04](../src/zh/nature/04-evolution-and-genetics.md) [EN](../src/en/nature/04-evolution-and-genetics.md) | N01 | 自然选择与可遗传差异 `natural-selection` | 偶然繁殖差异、迁入或取样改变也会改变记录。 | 甲乙起初各 10 只。后代与亲代同色。只数新一代，甲乙各留下 20、10 只且无漏记，甲占 2/3。一次比例变化不足以判断优势是否可遗传或跨环境保持。 |
| [N05](../src/zh/nature/05-ecology-and-earth-systems.md) [EN](../src/en/nature/05-ecology-and-earth-systems.md) | N03 N04 | 物质循环与多处存量 `earth-system-cycles` | 只问一处还剩多少可局部盘点。问整个系统就要抵消内部转移。 | 叶片碳少 4 份，土壤碳多 3 份。若还未测树干和外流，不能断言整片林地少 1 份。水分改变还会干扰称重。 |
| [N06](../src/zh/nature/06-networks-and-contagion.md) [EN](../src/en/nature/06-networks-and-contagion.md) | N02 | 网络结构、传递与阈值 `network-diffusion` | 若每轮确实随机混合，平均接触数才较有用。 | 六点环和两个互不相连的三角形每点都连两条边。从一点开始，每轮传给全部邻居，三轮后累计含起点为 6 和 3。跨圈补边后再问谁真的传。 |
| [N07](../src/zh/nature/07-models-and-uncertainty.md) [EN](../src/en/nature/07-models-and-uncertainty.md) | N01 | 测量偏差与随机波动 `measurement-error` | 重复测量适合估计波动，检测整把尺是否偏长需要另一参照。 | 已知 10 厘米物体总读 11。用 20 厘米参照，固定多 1 的预测是 21，按比例多一成则是 22。先排除摆放不同。 |
| [N08](../src/zh/nature/08-tipping-points-and-stability.md) [EN](../src/en/nature/08-tipping-points-and-stability.md) | N01 N07 | 恢复、阈值与多稳态 `tipping-points` | 单一稳定状态加上长延迟也能表现为迟迟不回。 | 撤掉同一干扰，保持外部条件相同，比较从高低两端出发的轨迹。有限时间内两组仍有差距，先延长观察、查外因，再谈长期稳定状态。 |
| [N09](../src/zh/nature/09-comprehensive-review.md) [EN](../src/en/nature/09-comprehensive-review.md) | N05 N06 N08 | 综合复习，跨尺度预测 `feedback-loops` | 若两机制在当前观察条件下预测相同，继续数相同的量所得有限。 | 把“蝴蝶少了”拆成人在何处看到几次、可能漏看几只和花园总量。两条路线同时复查能检验地段差异，仍不能找回缺失的历史观测。 |

## 用新结果检验旧方法

下面每项各查一件会影响本章判断的事。能复算一个结果不等于重复整个研究，其他来源及勘误按[文献记录](notices.md)继续查。资料复核至 2026 年 12 月 30 日。

| 路径 | 读原始资料时先看哪里 | 哪句话必须收住 |
|---|---|---|
| [数学](../src/zh/math/frontier.md) [EN](../src/en/math/frontier.md) | [2025 年团队报告](https://deepmind.google/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/)引述 IMO 评阅分数 35/42。另一个项目的[论文摘要](https://pubmed.ncbi.nlm.nih.gov/41225005/)讲用 Lean 检查形式化证明。 | 不能把两套系统拼成一次既获评阅高分又经过形式核验的作答。即便一个证明通过，也要查形式化时是否遗漏原题条件。 |
| [思想](../src/zh/philosophy/frontier.md) [EN](../src/en/philosophy/frontier.md) | [儿童哲学第二次评估表 14](https://d2tic4wvo1iusb.cloudfront.net/production/documents/projects/Philosophy_for_Children_report_-_final_-_pdf.pdf#page=38)的主要阅读比较是六年级特定子群，估计 0.02，区间 −0.09 到 0.13。全体学生比较另列。 | 不能把教师访谈、最初试验的平均进步和后一次的主要阅读结果当成同一个指标。区间含零没有证明效果为零。 |
| [社会](../src/zh/society/frontier.md) [EN](../src/en/society/frontier.md) | [国际清算银行 2025 年调查](https://www.bis.org/publications/cpmi-brief-14-setting-foundation-results-2025-bis-survey-tokenisation-retail-central-bank-digital.pdf)收回 104 家答复。82 家包括研究批发方向、零售方向或两者的机构。[2024 年经济学奖背景材料](https://www.nobelprize.org/uploads/2024/10/advanced-economicsciencesprize2024.pdf)另外讨论产权、机会和权力分布。 | 3/82 不能解释为零售项目的成功率。衡量是否有服务和谁有机会使用，也要另找各自的记录。 |
| [人生](../src/zh/life/frontier.md) [EN](../src/en/life/frontier.md) | [OECD 指南 Question placement](https://www.oecd.org/en/publications/oecd-guidelines-on-measuring-subjective-well-being-2025-update_9203632a-en/full-report/measuring-subjective-well-being_b4b53f27.html)建议控制题序，尤其留意会激起强烈情绪的问题。 | 当下情绪、生活评价和意义感可以同时测，不能把一题的变化说成三项都改善。先保留原题和问法。 |
| [创造](../src/zh/craft/frontier.md) [EN](../src/en/craft/frontier.md) | [团队实验表 2](https://doi.org/10.1287/orsc.2025.20702)第一列中，两种双人组相对同一单人基准的估计分别是 0.392 和 0.245。差约 0.147，直接比较的 p 值为 0.242。 | 单位是对照组的标准差。不能写成提升 39.2%。合交的方案数还要和参加人数分开。问复用率要等实际使用。 |
| [自然](../src/zh/nature/frontier.md) [EN](../src/en/nature/frontier.md) | 从[2025 年业务公告](https://www.ecmwf.int/en/about/media-centre/news/2025/ecmwfs-ensemble-ai-forecasts-become-operational)查并行预报，再按[2026 年 5 月 12 日更新](https://www.ecmwf.int/en/about/media-centre/news/2026/ifs-cycle-50r1-aifsv2-live)记录物理系统和 AI 系统的版本、地区、提前量与检验量。 | 上线日期不能说明某场活动的降雨预报谁最准。要在同一批时间地点用同一准则比，单次命中也不能比较概率校准。 |

## 读者离开章节以后还剩什么

| 两种语言 | 复核时留下的东西 | 怎样推翻一份过强的答案 |
|---|---|---|
| [导言](../src/zh/introduction.md) [EN](../src/en/introduction.md) | 给班群改一句话，把成绩变化和训练效果分开。 | 同一次考试若沿用旧方法可能是 40，也可能是 65。实得 50 与两种假设都相容。 |
| [学习路径](../src/zh/learning_path.md) [EN](../src/en/learning_path.md) | 自己选支路，把第一次预测与后来改动放在一起。 | 换一个数或规则，问原来的理由还能否给出结果。只勾读完无法区分记得答案与能重建。 |
| [世界内核](../src/zh/world_logic.md) [EN](../src/en/world_logic.md) | 食堂队伍从十二到八，画出两种流动图。 | 进六出十和四人换队都说得通。只查原队人数不够。另记换队、取餐和个人等待时间。 |
| [独立能力](../src/zh/independent_capability.md) [EN](../src/en/independent_capability.md) | 给一份 AI 建议留可追查的原话、预测、反例和改稿。 | 让两份回答都用同一张错表。第三次复述不能纠正分母，必须回到原始记录。 |
| [思维模型](../src/zh/mental_models.md) [EN](../src/en/mental_models.md) | 十个人分两组试拼。给每人的另一种安排留空。 | 新版完成二人，旧版三人。补出新版全体多四人和少六人两张可能表，查稳定条件，不能把空格当零。 |
| [价值观](../src/zh/values.md) [EN](../src/en/values.md) | 画查错工具的四格表，再写自己的改稿原则。 | 十万处里一百处真错。红圈中有 99 处真错、999 处误报。算出命中比例仍须权衡漏错与误改。 |
| [关于本书](../src/zh/about-hello.md) [EN](../src/en/about-hello.md) | 为两个读者群设计一张可试走的还书指示牌。 | 错路从两人到四人，走错比例却从两成到一成。换成第一次来的人再测，查同一分母。 |
| [常见问题](../src/zh/faq.md) [EN](../src/en/faq.md) | 用两套底表测试屏幕上的平均分，向校报追问原始精度。 | 两次都显示 60，原始均值可能在 60 的两侧。查取整顺序和单项成绩再断言有人过线。 |
| [术语表](../src/zh/glossary.md) [EN](../src/en/glossary.md) | 把统计表能还原的量与缺少的信息分列。 | 同一总数可以有不同次序。要说谁更容易发表，还得找未发表和没有投稿的那部分。 |

## 检验能否离开例题

遮住六条路径的名字，另给一个共同问题。学校图书交换日改为提前登记，公布“领到书的人多了一倍”。先问是哪两天、登记者还是到场者、同一个人多领是否重复计。再分别给出一批可能的原始记录和一条与之相反的解释。查谁因为不会登记没来。登记台承诺只给一次机会，就让两个帮手分别收同一个人的请求，看实物与记录能否对上。

例如旧表是五次领取，新表是十次。旧表每人一次，新表若只有两人各领五次，人数反而少三人。若新表十人各领一次，人数才翻倍。即使核实了后者，也得再查当天开放时间、可供挑选的书和人流，才能讨论提前登记的影响。拿一张只留领取次数的表去试另一班同学写的通告，标出哪一句必须撤回。

这个例子把计量、因果、参与机会、意愿与兑现连在一起。没有关于自然机制的问题就不必调用自然路径。对照只算平均数和照搬六个名词两种做法，检查多问的那一步究竟改变了哪句判断。此题和六个路径练习均已曝光。只有封存的陌生题、分组比较、间隔复测与真实作品，才能进一步考察读者能否自己想到这些步骤。见[研究与发布边界](../docs/specs/001-general-knowledge/quickstart.md#edition-decision)。
