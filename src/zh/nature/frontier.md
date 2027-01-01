---
title: "自然 · 前沿与专家视角"
path: nature
lang: zh
kind: frontier
as_of: "2026-12-28"
sources:
  - "Gompert, EstD.R, lines 53–59 https://github.com/zgompert/RepeatableEvolution/blob/64b582df9f20b57d5d1329b88b76491459ed04a6/EstD.R#L53-L59"
  - "Nosil et al. (2024), Data S1, FH, 2017–2019 https://pmc.ncbi.nlm.nih.gov/articles/PMC11122682/#supplementary-material2"
  - "Czaczkes et al. (2016), Trail pheromone and route memory, S1 Table, raw data https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0149720#pone.0149720.s002"
  - "Bo-Hua Sun (2020), Scaling law for the propagation speed of domino toppling, Table IV and eq. (11). https://doi.org/10.1063/5.0017928"
  - "Tinbergen’s four questions, Evolution, Medicine, and Public Health. https://pmc.ncbi.nlm.nih.gov/articles/PMC6343817/"
  - "Meadows (1999), Leverage Points, the structure of information flows. https://donellameadows.org/wp-content/userfiles/Leverage_Points.pdf"
  - "Federal Reserve, 2026 Stress Test Scenarios. https://www.federalreserve.gov/publications/2026-stress-test-scenarios.htm"
  - "ECMWF, Verification of probability forecasts, the Brier score. https://www.ecmwf.int/sites/default/files/elibrary/2007/15489-verification-probability-forecasts.pdf#page=15"
  - "ECMWF, IFS 50r1 and AIFS v2 (12 May 2026). https://www.ecmwf.int/en/about/media-centre/news/2026/ifs-cycle-50r1-aifsv2-live"
  - "Lorenz (1963), Deterministic Nonperiodic Flow. https://journals.ametsoc.org/abstract/journals/atsc/20/2/1520-0469_1963_020_0130_dnf_2_0_co_2.xml"
  - "Nosil et al. (2024), Evolution repeats itself in replicate long-term studies in the wild. https://doi.org/10.1126/sciadv.adl3149"
  - "Grant and Grant (2002), Unpredictable evolution in a 30-year study of Darwin’s finches. https://pubmed.ncbi.nlm.nih.gov/11976447/"
  - "ECMWF, Ensemble AI forecasts become operational (2025). https://www.ecmwf.int/en/about/media-centre/news/2025/ecmwfs-ensemble-ai-forecasts-become-operational"
  - "Barabási, Network Science, ch. 2, Graph Theory. https://www.networksciencebook.com/chapter/2/"
  - "Holme & Saramäki, Temporal networks, Time-respecting paths and reachability. https://arxiv.org/pdf/1108.1780"
  - "OpenStax, Concepts of Biology 11.2. https://openstax.org/books/concepts-biology/pages/11-2-mechanisms-of-evolution"
  - "ECMWF, Quantifying forecast uncertainty. https://www.ecmwf.int/en/research/modelling-and-prediction/quantifying-forecast-uncertainty"
  - "Meadows, Donella H., Thinking in Systems: A Primer (2008)"
  - "Barabási, Albert-László, Network Science (2016)"
  - "Anderson, Roy M. & May, Robert M., Infectious Diseases of Humans (1991)"
---

# 自然 · 前沿与专家视角

园丁问下周三要不要浇花，校长问下个月的雨天会不会多。你会给他们同一张预报表吗？读完自然路径九章，试着给下面每个预测加上期限和允许的误差。

## 前沿学术问题

### 复杂系统能预测吗？

下周三几点下雨，与下个月有多少个雨天，检验方法不同。洛伦茨在 1963 年研究的一组方程中发现，即使从很接近的状态出发，后来也可能相差很远。这是混沌现象的一条线索，起初量错一点，预测具体走向时就可能越差越远。还能不能估计较长时段的统计规律，得另外检验。

试着从十和十一出发，每轮都乘二。差距从一变二、四、八，十轮后就是 1,024。每一轮，画出这一轮的数和下一轮的数，点都落在同一条直线上。这样简单的线性规则也能放大误差。只看到两组数越离越远，还不能断定是混沌。

给差距加一道反馈。拿一粒豆子代表起初相差一格。每轮先数手里的豆子，把数量翻倍，再拿走刚才数到的那么多。另试两次，一次每轮只拿走刚才数到的一半，另一次按上一轮开头的数拿走，第一轮没记录就不拿。半粒可以画在纸上。三轮后，哪一堆最大？

<details><summary>核对每轮开头和结尾的数</summary>

数多少就拿走多少，第一轮剩 1 × 2 − 1 = 1，每轮都剩一粒。只拿走一半，第一轮剩 2 − 0.5 = 1.5，第二轮剩 3 − 0.75 = 2.25，第三轮剩 4.5 − 1.125 = 3.375。

晚一轮动手，第一轮剩两粒。第二轮拿走的是第一轮开头的一粒，剩 2 × 2 − 1 = 3。第三轮拿走两粒，剩 3 × 2 − 2 = 4。三轮后这一堆最大。再算两轮，次序还一样吗？回去查你画的图，反馈有多强，又要等多久才到？

</details>

这些豆子只能帮你看清规则。若有人说，多收集数据能让天气预报多准一天，先约好误差多小才算准。给新旧模型留出同一批没用来调模型的日期，按提前一天、两天、三天分别查。哪种结果会让你撤回原先的预测？

十次预报都说当天降雨概率四成。同一地点，每次都按同一标准记雨，一共四天下雨。若只保留这个总数，能查到星期三到底下没下雨吗？

<details><summary>核对雨天</summary>

4/10 = 40%，这组记录的降雨比例和预报数字相符。把四个雨天全挪到另一组日期，总数仍然相同。仅有总数，无法核对某天的实况。十次记录对长期比例的估计还很粗，还要收集更多同类预报，另查三成和七成的那些天。要查出门那一刻，还得有当天分时段的记录。

</details>

### 网络科学的下一个突破在哪里？

甲、乙、丙、丁排成一行，只有相邻两人见面，每一对只见一次。早上只有甲知道消息。知道消息的人见面就会告诉对方，听过的人当天不会忘。把三次见面分别排在九点、十点、十一点。你能排出一种让丁听到的顺序，再排一种让丁听不到的吗？

<details><summary>核对三次见面的顺序</summary>

先甲乙，再乙丙，最后丙丁。九点乙知道，十点丙知道，十一点丁也知道。倒过来，丙丁先见面时都不知道消息，直到十一点乙才听到，已来不及传给丙。

把每人画成一个点，见过面就连一条线。一个点连着几个邻居，就说它的度是几。两次画出的图完全一样，四人的度依次是 1、2、2、1，甲到丁都隔着三条边。只看这些数，不能判断丁听没听到。

</details>

要让消息沿这条路传下去，接触必须按传递的先后发生。现实中，即使顺序合适，也不能断定每个人都愿意转告。若记录只精确到天，你会在哪两次见面之间补查时间？

把三次见面排成一张小表。第一场有三种选法，第二场剩两种，最后一场只一种。六种排法中，只有甲乙、乙丙、丙丁这个次序能让丁听到。能说丁听到的概率是六分之一吗？若六种排法等可能，才可以直接用一种除以六种。若每天都按同一张课表见面，该查课表。

给四个点编号。连上 1 和 2、1 和 3、2 和 3、2 和 4，每条线只画一次。请先在纸上给每个点记下它的度，再算总和。有人把最后一条线记在了 1 号和 4 号头上。只查总和，能发现这笔错吗？

<details><summary>沿每条线查两头</summary>

顺着线摸过去，1 号连着 2、3，2 号连着 1、3、4。四个点的度依次是 2、3、2、1。每条线有两个端点，所以四条线一共记八次。下一张图哪怕有一百条线，也可以这样数。

要是把最后一条线的一个端点记错，结果就成了 3、2、2、1，总和还是八。现在有人想找邻居最多的点先发消息。两张表会让他去找同一个人吗？再读巴拉巴西《网络科学》图 2.2 附近的例句，把线的两个端点和被记了一次的两个点逐一配对。

</details>

### 演化的可预测性

深色甲虫留下更多后代，能据此预测下一代颜色吗？先看差异能否遗传，还要查迁入和随机变动。持续的选择可能使某种可遗传特征更常见。新环境、可供选择的差异和偶然事件都会影响预测能维持多久。对照[甲虫照片](04-evolution-and-genetics.md#看见三只深色就能数出几份-a-吗)。看得见颜色，能数出每种基因版本有几份吗？

在两类野外记录里找找这条界线。格兰特夫妇跟踪了两种达尔文雀，环境不断变化，选择的方向也会变。他们无法从起点预知三十年后的体型和喙形。诺西尔等人报告，他们在十组长期竹节虫记录中，发现已有条纹类型的比例会反复升降。每一组记录都跨越至少十年。预测现有类型的比例和预言未来会出现什么新类型，难处不同。

<span id="stripe-check">校刊想配一张图，画出有条纹的竹节虫占多少。</span>这是[公开附表](https://pmc.ncbi.nlm.nih.gov/articles/PMC11122682/#supplementary-material2)里编号为 FH 的一个地点。这里只比较有条纹和无条纹的绿色竹节虫，深色的另记。先把三年的比例标在纸上，给自己的图写一句说明。分母里都有谁？

| 年份 | 有条纹 | 无条纹 | 深色 |
|---|---:|---:|---:|
| 2017 | 758 | 48 | 98 |
| 2018 | 144 | 9 | 3 |
| 2019 | 450 | 42 | 47 |

<details><summary>再看一份来稿，决定能不能刊登</summary>

假设 AI 写道，“2018 年有条纹的比例骤降到约 6.54%，次年又反弹。”查到附表第 94 行，比例栏的确写着 0.06535947712。用你的图复核一下。要查清两幅图为什么不同，下一步想翻什么？

</details>

<details><summary>对照记录和研究者公开的算法</summary>

[分析代码](https://github.com/zgompert/RepeatableEvolution/blob/64b582df9f20b57d5d1329b88b76491459ed04a6/EstD.R#L53-L59)先按地点和年份分别加总有条纹、无条纹的只数，再用有条纹的只数除以这两类的合计。这三年在 FH 各有一行。以 2018 年为例，分母是 144 + 9 = 153，算出 144 ÷ 153 ≈ 94.12%。若把三只深色的也算进去，会得到 144 ÷ 156 ≈ 92.31%，仍然解释不了 6.54%。

2017 年是 758 ÷ 806 ≈ 94.04%，2019 年是 450 ÷ 492 ≈ 91.46%。按两栏计数，前两年比例很接近，第三年稍低。若只看有条纹的只数，从 758 降到 144 的同时，拿来比较的总只数也大幅减少了。

我会先搁下这份图注，请记录者找出当年的清点表。能按计数重画折线，还不能确定现场究竟记对了哪一栏。这三行的核对也裁定不了十个地点的长期规律。请你设计一行空表，交给同伴照着图填。哪些栏他还得回头去找原始记录？

</details>

## 行业与实践最新进展

欧洲中期天气预报中心让同一个地点、同一时刻有多次预报。把起始状态和模型设定稍作变动，再把各种预报放在一起看，这叫集合预报。结果相差很大，提示细节可能对这些差异敏感。若几乎一致，也可能大家都漏掉了同一个因素。

2025 年 7 月，欧洲中期天气预报中心把人工智能集合预报投入业务，与基于物理的系统并行运行。并行运行不等于其中一套在每个地方都更准。2026 年 5 月 12 日，两套系统都发布了更新。比较记录时，为什么还要留一栏记版本？

换一场校运会。甲、乙两套系统都提前两天给出操场的降雨概率。周六和周日，甲依次报八成、两成，乙依次报两成、八成。两套系统平均都报五成。倘若只看两天里下了几天雨，能选出哪一套报得更好吗？

先约好算法。事先定好雨量标准。当天达到标准记 1，没达到记 0。每天用报的概率减这个数，把差乘它自己，让正负误差不至于抵消。把两天的结果相加再除以二，越小越好。假设只有周六达到标准，你会选谁？若改成只有周日呢？

<details><summary>核对两天的降雨预报</summary>

只有周六下够了雨。甲周六差 0.8 − 1 = −0.2，乘自己得到 0.04。周日差 0.2 − 0 = 0.2，乘自己仍是 0.04。平均是 (0.04 + 0.04) ÷ 2 = 0.04。乙两天各差负的零点八和正的零点八，平均是 (0.64 + 0.64) ÷ 2 = 0.64。这两天甲得分更低。若对调雨天，两套系统的分数也对调。

把这些误差的平方取平均，就是只有两种结果时的布里尔评分。再算一套每天都报五成的预报，平均得几分？达到标准和没达到都差半个单位，两天平均是 0.5 × 0.5 = 0.25。把它当作比较的起点。两天只能核算法，评判实际系统还得在很多个没用来改模型的日子里按同一规则比较。

</details>

把运动会的任务再改一次。即使预报员说不准雨有多大，你仍能问，假如大雨持续一小时，大家能不能及时转到室内？金融里的压力测试也会这样问。美联储 2026 年的银行测试设想了严重衰退，考察损失和剩余资本，也就是还能用来承受损失的本钱。这种设问没有预言衰退会发生。

研究消息传递时，分别用每天和每小时的接触记录预测到达时刻，拿实际回执核对。研究演化时，即便直接数出了每代的基因版本，比例改变仍可能来自自然选择、迁入或随机漂变。回到[甲虫的亲代图](04-evolution-and-genetics.md#同样四十只后代能说明同一件事吗)，还需要哪种记录？

## 专家如何学习与判断

**盖住最后一行，先做预测。** [骨牌那一节](06-networks-and-contagion.md#把整排放大四倍速度也变成四倍吗)把所有长度放大了四倍。如果牌的大小不变，只改空隙，会怎样？孙博华 2020 年论文表 4 里，牌高 5.58 厘米、厚 0.85 厘米。空隙 1 厘米时，前沿每秒走 66.4 厘米。空隙 2 厘米时，每秒走 77 厘米。这两行先留给你用。

如果每多 1 厘米，速度就增加同样多，空隙 3 厘米时你会报多少？再试试论文的近似关系，保持牌高、厚度和系数不变，速度随空隙的平方根变化。用第一行定起点，三倍的空隙让速度乘以约 1.73，因为 1.73 × 1.73 约等于 3。写下两个数，约好按离实测值多少厘米每秒来比较。

<details><summary>打开表 4 的第三行</summary>

第三行记录的是每秒 93 厘米。按相同增量，先算 77 − 66.4 = 10.6，再算 77 + 10.6 = 87.6，少了 5.4。按第一行起算的平方根关系，66.4 × 1.73 约为 115，多了约 22。这一行上，第一种猜法更近。

两种猜法用到的资料还不一样。第一种用了两行，第二种只用第一行定速度的倍数。论文拟合时已经看过第三行，只有你先把它盖住了。要公平再比，可以让两种猜法都用前两行定规则，写清误差算法，再请别人另测几个两边都没见过的间距。传不到末端的那一排该怎么记？可以先记是否传到底，只有传到底的才比全程速度。

</details>

<a id="choose-gap"></a>

**只能再摆一排，空隙选多少？** 这批骨牌留 1 厘米空隙时，倒下去的那一波每秒走 66.4 厘米。留 2 厘米时，每秒走 77 厘米。桌上有两块量间距的纸板，宽 1.5 厘米和 2.5 厘米。假设选哪块都能传到底，测速的误差也差不多。你想让一次测量尽可能分清两种猜法。先选一块，再用下面的约定检查自己的选择。

这次两种猜法都用前两行。第一种仍按每多 1 厘米就每秒快 10.6 厘米算。第二种得先估出空隙 1 厘米时的速度。第一行直接给了 66.4。按平方根关系，第二行的 77 是这个速度的 $\sqrt{2}$ 倍，倒推就是 $77÷\sqrt{2}$，约 54.4。这次让两行各占一半，算出 $(66.4+54.4)÷2=60.4$ 厘米每秒。两行各占一半，是我们自己选的办法。

<details><summary>核对两种预测相差多少</summary>

空隙 1.5 厘米。第一种报 $66.4+10.6×0.5=71.7$，第二种报 $60.4×\sqrt{1.5}≈74.0$，相差约 2.3 厘米每秒。

空隙 2.5 厘米。第一种报 $77+10.6×0.5=82.3$，第二种报 $60.4×\sqrt{2.5}≈95.5$，相差约 13.2 厘米每秒。我会先选 2.5 厘米。两边猜得更不一样，还不知道哪边更准。

</details>

拿自己的牌试，先用同一张桌子、同一批牌重测前两行。把两种预测写在纸背，请同伴在正面记录间距、量了哪一段、用了多久、有没有传到底。若他只写了“第八张停了”，你能判哪一种速度猜得更准吗？留好这一次，另外查什么条件会让它停下。

梅多斯把改变信息流列为改变系统的一种办法。假如丙每天先见丁再见乙，试着让甲提早把通知写在丙见丁之前会经过的板上。事先写明，若丙根本没看板，这项改动会卡在哪里。再问谁能改见面次序，改了以后怎样核查。找到一个能动手改的地方，还得用结果检验。

给乙加一位新邻居，叫小林。乙的三位邻居甲、丙、小林，两两之间最多有三条边。若只有甲和小林相连，实际占了三分之一。这就是乙的局部聚类系数，用来量邻居之间连得多密。它不告诉你三个朋友星期几能见面。先圈出甲、乙、小林这个三角形，再圈出丙、丁。两圈之间靠哪条线相连？

听见一只鸟在唱，先写下你想知道哪件事。它怎样发出声音？假如这段歌要学，它从小到大怎样学会？这两问查眼前的机制和个体发育，常叫近因。再问近缘物种的歌怎么变来，以及这种唱法在什么条件下有助于留下后代。这两问查演化历史和可能的适应作用。要查学习过程，找同一只鸟不同年龄的录音。要查唱法与繁殖的关系，还要找不同唱法和后代的记录，排查年龄等差别。

<span id="both-forks">黑毛蚁在迷宫里遇到两处岔路。究竟有多少趟两处都走对了？</span> 拿这份[公开记录](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0149720#pone.0149720.s002)试试。只取练习时两处岔路都能自由选择的两组。一组练习时可以留下气味标记，另一组每次都清掉。第七趟都没有标记。

先看练习时能留标记的那组。第七趟有 80 行记录，其中 5 行两处都空着。余下 75 行里，第一处走对 35 次，第二处走对 50 次。一个同伴说“两处都对的一定有 35 次”。你能把这些勾排成两张不同的表吗？试试最少和最多各有几行能打两个勾。

<details><summary>把两列勾尽量错开，再尽量对齐</summary>

第二列有 50 个勾，留下 75 − 50 = 25 行没打勾。先把第一列的勾放在这 25 行，剩下 35 − 25 = 10 个就只能和第二列重叠。反过来，把第一列的 35 个勾全放进第二列打了勾的行里。两种排法都用完了勾，两处都对的可以少到 10 次，多到 35 次。

要知道实际有几次，得把同一趟的两个选择留在同一行。原表 M、N 两列同时是 1 的有 24 行。只对第一处的有 35 − 24 = 11 行，只对第二处的有 50 − 24 = 26 行。余下 75 − 24 − 11 − 26 = 14 行两处都错。另有 5 行空白，不能算作两处都错。

</details>

再看练习时就清掉标记的那组。同样取第七趟，75 行中有 6 行两处都空着。第一处也是 35 次对，第二处 51 次对，同一趟两处都对的有 23 次。把两组按两处都走对的次数排名，换成按比例排，名次还一样吗？先选好分母，再给校刊写一句话。

<details><summary>核对分母，再给下一次观察制表</summary>

只算两处都有记录的，前一组是 24 ÷ 75 = 32%。后一组有 75 − 6 = 69 行，23 ÷ 69 = 1/3，约 33.3%。第一处同是 35 次对，除以 75 和 69 也不同。我们只比较了这两组有记录的行。蚂蚁可能来自同一巢，这些比例还不足以断定气味妨碍记路。

换到[还书台](../learning_path.md#desk-swap)。十次交班，八次把书分对箱，七次把书号记对。你能保证至少几次两步都对？最多呢？给接班人画张小表，让他下次不用猜。试着把两列各自排一次序，看看自己刚才要查的东西还在不在。

</details>

<details><summary>拿两份交班记录试表</summary>

在十行里，先给前八行的分箱栏打勾。书号栏若勾最后七行，第 4 到第 8 行重叠，共五次。若勾最前七行，就有七次。最多只有七个书号对，最少也有 8 − (10 − 7) = 5 次两步都对。每行写上同一次交班的编号，分列记对、错或没看见。把第一张表里书号对的七个勾单独挪到最上面，五次就变成七次。这样会把两次交班拼成一次。

</details>

## 来源

- [Nosil et al. (2024), Data S1, FH, 2017–2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC11122682/#supplementary-material2)
- [Gompert, EstD.R, lines 53–59](https://github.com/zgompert/RepeatableEvolution/blob/64b582df9f20b57d5d1329b88b76491459ed04a6/EstD.R#L53-L59)
- [Czaczkes et al. (2016), Trail pheromone and route memory, S1 Table, raw data](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0149720#pone.0149720.s002)
- [Bo-Hua Sun (2020), Scaling law for the propagation speed of domino toppling, Table IV and eq. (11)](https://doi.org/10.1063/5.0017928)
- [Tinbergen’s four questions, Evolution, Medicine, and Public Health](https://pmc.ncbi.nlm.nih.gov/articles/PMC6343817/)
- [Meadows (1999), Leverage Points, the structure of information flows](https://donellameadows.org/wp-content/userfiles/Leverage_Points.pdf)
- [Federal Reserve, 2026 Stress Test Scenarios](https://www.federalreserve.gov/publications/2026-stress-test-scenarios.htm)
- [ECMWF, Verification of probability forecasts, the Brier score](https://www.ecmwf.int/sites/default/files/elibrary/2007/15489-verification-probability-forecasts.pdf#page=15)
- [ECMWF, IFS 50r1 and AIFS v2 (12 May 2026)](https://www.ecmwf.int/en/about/media-centre/news/2026/ifs-cycle-50r1-aifsv2-live)
- [Lorenz (1963), Deterministic Nonperiodic Flow](https://journals.ametsoc.org/abstract/journals/atsc/20/2/1520-0469_1963_020_0130_dnf_2_0_co_2.xml)
- [Nosil et al. (2024), Evolution repeats itself in replicate long-term studies in the wild](https://doi.org/10.1126/sciadv.adl3149)
- [Grant and Grant (2002), Unpredictable evolution in a 30-year study of Darwin’s finches](https://pubmed.ncbi.nlm.nih.gov/11976447/)
- [ECMWF, Ensemble AI forecasts become operational (2025)](https://www.ecmwf.int/en/about/media-centre/news/2025/ecmwfs-ensemble-ai-forecasts-become-operational)
- [Barabási, Network Science, ch. 2, Graph Theory.](https://www.networksciencebook.com/chapter/2/)
- [Holme & Saramäki, Temporal networks, Time-respecting paths and reachability.](https://arxiv.org/pdf/1108.1780)
- OpenStax, Concepts of Biology 11.2. https://openstax.org/books/concepts-biology/pages/11-2-mechanisms-of-evolution
- ECMWF, Quantifying forecast uncertainty. https://www.ecmwf.int/en/research/modelling-and-prediction/quantifying-forecast-uncertainty
- Meadows, Donella H., *Thinking in Systems: A Primer* (Chelsea Green, 2008) [出版资料](https://www.chelseagreen.com/product/thinking-in-systems/) 消息迟到一次，改传递顺序和增加一条联系会各改变什么？
- Barabási, Albert-László, *Network Science* (Cambridge University Press, 2016) [在线全书](https://www.networksciencebook.com/) 同样多的连接，集中到一个人和分散到几个人，断去一条后结果会一样吗？
- Anderson, Roy M. & May, Robert M., *Infectious Diseases of Humans: Dynamics and Control* (Oxford University Press, 1991) [出版资料](https://academic.oup.com/book/53038) 把一条联系画成箭头以前，你已经知道什么，还缺哪一种观察？
- Strogatz, Steven, *Sync: The Emerging Science of Spontaneous Order* (Hyperion, 2003)

---

回到[导言](../introduction.md)看全书结构，或到[学习路径](../learning_path.md)查看进度清单。
