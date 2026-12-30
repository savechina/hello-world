# 开放教材与补充文献核对

第一轮抽查六条路径的八对章节。M01、P02、S02、L03、C03、N04 修改了中英文正文。M12、M13 保留原文。下表前两列对应[证据表](sources.json)的编号和来源。OpenStax 提供十节教材，另用 ProbabilityCourse 核对收敛定义，用剑桥论文集核对出处。剑桥页面只用到目录和摘要。

目前的 [OpenStax 核对表](openstax.md)覆盖 100 个引用位置。下表保留首轮十二项的范围，P02 现用《当代数学》第 2.7 节开头的完整定义。

## 怎样复核 AI 写的段落

先遮住书中结论，写下要解释的现象、已知条件和可能推翻解释的观察。再打开原始出处，核对定义、条件和推理方向。教材里的定义、作者自拟的例子和对现实的判断要分开核实。教材若只给定义，就另算例子。涉及实际效果时，继续查研究对象、测量和相反证据。

| 记录 | 出处 | 核对内容 | 不能推出什么 |
|---|---|---|---|
| M01.frequency | [统计学 §3.1](https://openstax.org/books/introductory-statistics-2e/pages/3-1-terminology) | 区分模型概率和观测相对频率。 | 一次样本无法确定模型参数。 |
| M01.weak | [ProbabilityCourse §7.2.5](https://www.probabilitycourse.com/chapter7/7_2_5_convergence_in_probability.php) | 对独立同分布的正面指示变量用依概率收敛。 | 固定正误差，超出它的概率可以中途回升。 |
| M01.tails | [统计学 §4.3](https://openstax.org/books/introductory-statistics-2e/pages/4-3-binomial-distribution) | 固定次数、独立、成功概率相同，按二项分布累加。 | 尾概率不能给出硬币被动过手脚的概率。 |
| M01.small | [1971 年原刊](https://doi.org/10.1037/h0031322)与[剑桥论文集第 2 章](https://www.cambridge.org/core/books/abs/judgment-under-uncertainty/belief-in-the-law-of-small-numbers/BC22F08226B4BC58280BCCBA5DC9C312) | 分开 1971 年的期刊论文和 1982 年的论文集，核对作者与小样本直觉偏差的主题。 | 不能用论文集出版年推断首次发现年份。 |
| P02.sound | [当代数学 §2.7 开头](https://openstax.org/books/contemporary-mathematics/pages/2-7-logical-arguments) | 可靠的演绎论证要求推理有效且前提全真。 | 有效形式不能证实会员资格。 |
| S02.able | [经济学 §3.1](https://openstax.org/books/principles-economics-3e/pages/3-1-demand-supply-and-equilibrium-in-markets-for-goods-and-services) | 给定价格和时段下的购买意愿与能力。 | 实际成交还受供给限制。 |
| S02.shift | [经济学 §3.2](https://openstax.org/books/principles-economics-3e/pages/3-2-shifts-in-demand-and-supply-for-goods-and-services) | 其他条件固定时本品价格变化对应曲线上移动。 | 若收入等也变动，原表可能失效。 |
| L03.appraisal | [心理学 §14.1](https://openstax.org/books/psychology-2e/pages/14-1-what-is-stress) | 区分对事件意义和对可用应对资源的评价。 | 不能据此预测某个人的压力程度。 |
| C03.memory | [心理学 §8.1](https://openstax.org/books/psychology-2e/pages/8-1-how-memory-functions) | 回忆和再认都是提取。 | 选中现成答案不能证明能独立完成动作。 |
| N04.alleles | [生物学 §19.1](https://openstax.org/books/biology-2e/pages/19-1-population-evolution) | 等位基因频率按拷贝计数。 | 单基因完全显性是假设，不能据此认定岛上的遗传机制。 |
| M12.limit | [微积分卷一 §3.1](https://openstax.org/books/calculus-volume-1/pages/3-1-defining-the-derivative) | 差商在非零步长处化简，再求极限。 | 不能在原分式直接代入零。 |
| M13.ftc | [微积分卷一 §5.3](https://openstax.org/books/calculus-volume-1/pages/5-3-the-fundamental-theorem-of-calculus) | 连续性保证累积函数在区间内部的导数为被积函数。 | 此版本的充分条件不等于必要条件。 |

## 两个可以独立推翻误读的例子

- 只看一张越来越接近一半的频率表，很容易以为偏离的机会每次都变小。独立抛公平硬币，偏离一半超过 0.1 的概率在两次时为 1/2，三次时为 1。另算一百次时偏离**至少** 0.1 的概率，要把恰好 40 和 60 次都计入，得到约 5.69%。若改成正面至少 70 次，单侧约为 0.00003925。事先规定任一面至少 70 次才将它加倍。即使概率小，也得另查观察方式和记录。
- 四只假想甲虫的基因型是 AA、Aa、Aa、aa。假设一个 A 就显深色，深色有 3 只，A 有 4 份。分母从 4 只变成 8 份，两种比例分别为 3/4 和 1/2。观察到前者时，不能直接填入后者。比如三只 AA 和一只 aa 也有 3 只深色，A 却占 6/8。

[复算测试](../scripts/test_open_texts.py)检查部分数值、计数和错链。[证据检查](../scripts/check_evidence.py)比对两种语言的正文片段与书目。代码不读取远端内容，无法判断引文是否支持整段论证。编辑改动后，先重查出处和反例，再更新对应记录和版本指纹。独立复核、原稿保全与真实读者测试仍单独记录。

## 第二轮 · 观察能支持多强的结论

[统计章](../src/zh/math/02-statistics-judgment.md)的选班建议把当次成绩当成换班效果。按 [OpenStax 实验设计](https://openstax.org/books/introductory-business-statistics-2e/pages/1-4-experimental-design-and-ethics)拆开两类问题。描述已有成绩时数过线人数。检验教法时需要可比较的起点和分组过程。即使分组随机，也要考虑小样本碰巧失衡。

| 记录 | 复核结果 |
|---|---|
| M02.assignment、M02.variance | 两组各六人，总分 420，平方离差和 2100。按[总体方差](https://openstax.org/books/introductory-statistics-2e/pages/2-7-measures-of-the-spread-of-the-data)除以 6 得 350。人数、均值、极差和方差都不能合起来唯一确定及格率。 |
| M02.bayes、M02.format | 依[条件概率](https://openstax.org/books/principles-data-science/pages/3-4-probability-theory)比较 99/1098 与 990/1980。[1995 年论文](https://pure.mpg.de/rest/items/item_2543495_7/component/file_2562163/content)支持研究中的表述效果。本班练习是否有效仍是假说。 |
| M02.height、M02.fisher | [高尔顿原文](https://pdf.galton.org/essays/1880-1889/galton-1886-jaigi-regression-stature.pdf)按调整后的双亲身高分组。[247 页](https://pdf.galton.org/essays/1880-1889/galton-1886-jaigi-regression-stature.pdf#page=2)写 930 人，[248 页表一](https://pdf.galton.org/essays/1880-1889/galton-1886-jaigi-regression-stature.pdf#page=3)有 205 个家庭，子女人数按行合计和按列合计都得 928。两次加法能查抄数和计算，不能查明差额的来由。把“发现”和“确立”的年份改为论文和[著作](https://mathshistory.st-andrews.ac.uk/Extras/Fisher_Statistical_Methods/)的出版年。 |
| L07.doors | [原稿人生 01](../old/m1/src/zh/life/01-abz-planning.md)与[候选稿人生 07](../src/zh/life/07-life-strategy-under-uncertainty.md)对读[2016 年度股东信](https://www.aboutamazon.com/news/company-news/2016-letter-to-shareholders)。能归还乐器也可能错过报名。 |
| C07.memo | [原稿实践 04](../old/m1/src/zh/common-sense/04-collaboration.md)与[候选稿创造 07](../src/zh/craft/07-collaboration-and-coordination.md)对读[2017 年度股东信](https://www.aboutamazon.com/news/company-news/2017-letter-to-shareholders)。练习同时改变路径和版本信息，只能比较组合效果。快慢与出错率分别记录。 |

八条记录的双语原句见[证据表](sources.json)。两份信核对了作者自述。没有独立测量这些管理做法的效果，也未实施课堂实验。

### 两次看表

1. M02.height。核对两边合计同为 928 后，再看同一张表的两代人。70.5、65.5 是双亲组别的标记，69.5、66.7 是成年子女的估计中位数。两组间距从 5 英寸到 2.8 英寸。两个组的示例不等于对某个孩子身高的预测。
2. M04.napier。对照[苏格兰圣安德鲁斯大学的传记与构造](https://mathshistory.st-andrews.ac.uk/Biographies/Napier/)和[1614 年扉页](https://mathshistory.st-andrews.ac.uk/Bookpages/Napier10.jpeg)。纳皮尔那把尺长 10,000,000，起点处余长仍为 10,000,000，走过的距离为 0。换成常用对数，10 的零次方是 1。两张表不能只换标题。另查[两个独立构造的证据](https://ems.press/content/serial-article-files/45508#page=16)，其中 PDF 第 13 页还说明了当时怎样用三角表简化乘法。
