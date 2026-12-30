# 自然领域的证据边界（T465、T549）

## N02 路线能变，说明蚂蚁靠什么认路吗？

### 用原文校正摘要

[施奈尔拉的原文扫描件](https://archive.org/details/uniquecasecircuno12schn)刊于 1944 年的 *American Museum Novitates* 第 1253 号。由[图书馆著录](https://field.biodiversitylibrary.org/bibliography/211938)确认刊名和期号后，重读纸面页码。早期候选稿和上一轮复核沿用了[数据库摘要](https://eurekamag.com/research/029/824/029824092.php)的“大于 30 厘米”。这次按原文改正。两次引用只算一次个案。

| 读哪一页 | 先写出记录 | 再判断能推到哪一步 |
|---|---|---|
| [第 6 页下半](https://archive.org/download/uniquecasecircuno12schn/uniquecasecircuno12schn.pdf#page=6) | 1936 年 9 月 4 日早晨，巴罗科罗拉多岛上的水泥路面。 | 页首另述惠勒的室内记录。不可把室内转圈的时长、观察年份、论文发表年份混在一起。 |
| [第 8 页右栏](https://archive.org/download/uniquecasecircuno12schn/uniquecasecircuno12schn.pdf#page=8) | 当晚看到两圈。次日六点半还有蚂蚁在动，七点半环行停止，记录中有死亡和濒死个体。 | 作者估计近乎连续的环行超过一天，并推断脱水。观察记录没有逐只清点死亡，也没有实验排除其他死因。 |
| [第 12 页左栏](https://archive.org/download/uniquecasecircuno12schn/uniquecasecircuno12schn.pdf#page=12) | 整个环路在不到十二小时内移位约三十厘米。 | “约”允许比三十稍小，改成严格大于会排除原文未排除的情形。移位可以反驳严格固定的路线，仍可能有不断更新的信号。 |

回查原稿的 *Army Ant Life and Organization*。两份 1936 年卷索引[第 37 卷](https://archive.org/details/sim_natural-history_1936_37_index)和[第 38 卷](https://archive.org/details/sim_natural-history_1936_38_index)中未找到该题名或施奈尔拉署名的相应文章。[两卷合订本](https://archive.org/details/naturalhistory3738newy)中命中的作者名字出现在合著书的书评里。[史密森热带研究所书目](https://stri.si.edu/sites/default/files/bci_bibliography.pdf#page=203)列出 1944 年报告。保留旧条目的待核状态，不能从卷索引未命中推出该作品从未出现，也不把它作为第二次观察。

### 同一解释换一种蚂蚁还能用吗？

[中文](../src/zh/nature/02-complexity-and-emergence.md)和[英文](../src/en/nature/02-complexity-and-emergence.md)新增黑毛蚁的迷宫对照。N02.route 据[原研究摘要](https://pubmed.ncbi.nlm.nih.gov/22972897/)核对研究对象与问题。N02.repeat 据[2016 年论文的图 1、图 2、方法及讨论](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0149720)核对第一处岔路的两次结果，本轮另查[早期研究原文](https://www.socialinsect-research.com/resources/Publications/Czaczkesetal.2013.pdf)附录表 A1、A2（N02.forks），第一处有优势，第二处未检出。只比较开放迷宫的两个条件。研究者可以更换铺在迷宫上的纸以去掉气味。第七次撤去标记后，后续实验没有观察到早期研究报告的优势。原因仍不清楚。不能据此否定两组都学过路线，更不能跨物种认定行军蚁绕圈的原因。

### 两次转弯要怎样记

先试[迷宫与交班](../src/zh/nature/frontier.md#both-forks)。[2016 年研究 S1 Table](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0149720#pone.0149720.s002)的 raw data 页一行记同一趟的两处选择。选 D 为 open、J 为 7 的行，按 E 列练习时能否保留气味分组。M 是第一处，N 是第二处。先不看整篇论文的结论，保留空白，再交叉计数。换到别的页时要查是否把同一趟拆成多行。

| E 列 | 两处都对 | 仅第一处对 | 仅第二处对 | 都错 | 两处空白 | 合计 |
|---|---:|---:|---:|---:|---:|---:|
| allowed | 24 | 11 | 26 | 14 | 5 | 80 |
| removed | 23 | 12 | 28 | 6 | 6 | 75 |

两个分组各有 35 次第一处走对。完整记录各 75 和 69 行。两处都对的次数前者多一，比例反而低。空白的原因不能从这两列读出。也不能反过来从比例排序推断训练的因果效应。文中 Decision making 对气味的检验还有其他处理组，原统计分析考虑了巢群和个体。题目只取两组，用于检查什么能从合计复原。

在仓库根目录 运行 `python3 scripts/recheck_forks.py "/path/to/pone.0149720.s002.xlsx"`。只读引用版本，输出两组的计数与比例。表格留在原站。[判定上下限的证明](proofs/Applied.lean)接受任意总数与两项分别正确的个数，构造四类同时满足条件的行数。它没有读过论文或替任何一个空格填写数据。也可用十张纸卡试着打勾、交换点位，再比较哪几张变化。

## N03 多保留几位就能断定冰化完了吗？

[中文](../src/zh/nature/03-energy-matter-and-transformation.md)和[英文](../src/en/nature/03-energy-matter-and-transformation.md)中，50 克纯冰处在正常熔点，16,675 焦耳全传给冰水。先不查表，自己定一个判别值。16,675 ÷ 50 = 333.5 焦耳每克。若恰好需要这么多，按题设刚好化完。如果高一些，就会有冰剩下。

- [Feistel 和 Wagner 的表 19](https://teos-10.org/pubs/Feistel_and_Wagner_2006.pdf#page=25)中，温度 273.152519 K 的一行给出融化所需的比焓差。注意读 Δh 而非旁边冰本身的 h。333.427 千焦每千克等于 333.427 焦耳每克。代入后，50 × 333.427 = 16,671.35，余量 3.65 焦耳。
- [表 7](https://teos-10.org/pubs/Feistel_and_Wagner_2006.pdf#page=15)在邻近的 273.15 K、0.1 MPa 列出合成标准不确定度 200 焦耳每千克。换算成每克为 0.2 焦耳，比判别值与表列值的差 333.5 − 333.427 = 0.073 焦耳大。五十克对应的尺度约为 10 焦耳。不能把这当成偏差绝不会超过的上下限，或直接套成这一杯冰化完的概率。另见[原文附录对表列位数的说明](https://teos-10.org/pubs/Feistel_and_Wagner_2006.pdf#page=20)。
- 用 [TEOS-10 的熔化潜热计算](https://www.teos-10.org/pubs/gsw/html/gsw_latentheat_melting.html)交叉算一次。在单独的 Python 环境中用 gsw 3.6.23 调用 `gsw.latentheat_melting(0, 0)`。绝对盐度取零，海压零对应一个标准大气压，得 333426.5165 焦耳每千克。换算后按小数点后三位取值也是 333.427。[手册 §3.34](https://teos-10.org/pubs/gsw/v3_04/pdf/TEOS-10_Manual.pdf#page=65)说明了相平衡条件。两种计算共享物性依据，不能算第二次独立观测。

再换一个问题，把热量表移到加热器。如果读数仍为 16,675 焦耳，却另有 5 焦耳加热了杯子，按表列值就会差 5 − 3.65 = 1.35 焦耳。前一题假定净传入热量已知。这一题连热量的边界也变了。若能观察，先查剩冰，再查其他能量去向。

## N04 蛾不见了，观察者看到了什么？

[论文摘要](https://pubmed.ncbi.nlm.nih.gov/22319093/)报告总数和总体方向。[全文方法 (b) 及表 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC3391436/)交代了怎样从树上做记录。2002–2007 年两型合计分别放飞 807、813、804、821、808、811 只，共 4,864 只。日出四小时后不见了，按被捕食计。约 26% 的分母是失踪的蛾，不能把这个比例乘以 4,864 来推算目击次数。

取表中实测列，括号内的拟合数不参与这一步。2002 年深色型失踪数较少，按组算比例却较高。2006 年连比例也是深色型稍低，深色型只放飞 34 只。这两行是检查分母的练习。年度粗比例有升降，单凭两行不能推翻或重现论文把各年放在一起所作的统计推断。

## N06 一把尺子能测出什么？

[爱荷华大学演示书目](https://instructional-resources.physics.uiowa.edu/3b3920-frequency-sound-waves-dominoes)将第二版第 34 页 1.68 署给 Jearl Walker，与 [Wiley 书目](https://www.wiley.com/en-gb/shop/general-physics/the-flying-circus-of-physics-2nd-edition-p-9780471762737)相符。James 是旧稿的误署。没有直接核读该页，未以它支持速度公式。

[中文](../src/zh/nature/06-networks-and-contagion.md)和[英文](../src/en/nature/06-networks-and-contagion.md)的 N06.pivot 采用 [van Leeuwen 预印本](https://arxiv.org/pdf/physics/0401018)首段的固定支点假设。文末也讨论间距大时底边滑移的可能。厚 2、高 10、对应面间距 11，单位均为厘米。净空隙 9 时能接触，净空隙 11 时够不着。接触、下一块翻倒和整排稳定传播要分开检验。[摩擦模拟](https://journals.aps.org/prapplied/abstract/10.1103/PhysRevApplied.17.064021)支持有些条件会中断，未对本书两排牌做真实实验。相似缩放的推导见[前次检查](network-evidence.md)。

## N07 如何避免用同一批记录自证？

对照[期刊原文](https://www.jasss.org/11/4/12.html)、[布鲁金斯学会署名页面](https://www.brookings.edu/articles/why-model/)与[圣菲研究所留存的讲稿](https://wiki.santafe.edu/images/6/68/Why_Model.pdf#page=1)。Epstein 在 2008 年发表的这篇讲稿题为 *Why Model?*，明确区分解释和预测。三个入口不能当三份独立证据。原稿 *Think Again: Modeling, Simulation, and the Limits of Prediction* 的题名仍未获证实。N07.test 的方法另据[预测学开放教材第 5 章](https://otexts.com/fpp3/toolbox.html)，将调参和测试记录分开。

[中文](../src/zh/nature/07-models-and-uncertainty.md)和[英文](../src/en/nature/07-models-and-uncertainty.md)中，事先预测 9 或 7 分钟，面对 6、8、10 三次记录，绝对误差之和都为 5 分钟。比较次数相同，除以三得到平均绝对误差，排名不变。事后改猜 8 得到 4 分钟，只是对旧记录的拟合更好。换成三趟六分钟后，猜七、八、九分钟的总误差分别为三、六、九分钟。预测七分钟胜出不能证明实际步行用了五分钟。步行五分钟等一分钟、步行六分钟不停，两种经过的总时间相同，只有分开计时才分得清。行程均为教学设定。

## N06 到 N09 怎样检验一个模型

- [第六章](../src/zh/nature/06-networks-and-contagion.md)复查底边的假设。在固定支点 O 周围，前上角到 O 的距离为 10 厘米。若 O 在动，这个距离仍可不变，前上角到桌面上原先那一点的距离却会变。原英文只让重画圆弧，漏掉了早期稿对移动支点的提醒。另用点和线重画欧拉的问题，避免误导读者拿今天的实景地图数旧桥。
- [第七章](../src/zh/nature/07-models-and-uncertainty.md)的九分钟、七分钟和事后改猜的八分钟，都要拿没看过的记录复核。[Epstein 的文章](https://www.jasss.org/11/4/12.html)区分解释和预测，步行用时是书里的例子。查证时保留标题中的问号。不能把标题切掉一半。
- 第八章里，把球推多快和从哪里松手都会改变结果。理想模型限定从左槽底沿上坡向脊顶滑。到脊顶的高度需要三焦耳。即使初始动能正好够，也不能单靠这笔收支认定能在有限时间内过顶。[稳定性](https://underactuated.mit.edu/pend.html)还要分别验位置和速度。
- 两张水位图要从同一段记录分开续画，检验[慢恢复的另一种解释](https://pmc.ncbi.nlm.nih.gov/articles/PMC8653802/)。一道自拟题先给三个无误差的差值 16、8、4 厘米。未来一次的差值最多偏 1 厘米，固定与减半的读数区间第一周为 [3,5]、[1,3]，第二周为 [3,5]、[0,2]。前者共有端点 3，后者之间的 2.5 两种都解释不了。这里规定的是差值本身的误差限。若两个水位读数分别最多偏 1，相减最多偏 2，第二周也不能保证区分。
- 第九章对照[英国蝴蝶监测年报第 9 页](https://ukbms.org/sites/default/files/downloads/Butterfly%20Ann%20Report%202015_Final_LR.pdf#page=9)，传统样线 1976 年启动，季内每周走固定路线。另查[定时计数指引](https://ukbms.org/sites/default/files/downloads/UKBMS%20Ng1%20-%20Timed%20count%20guidance%20notes.pdf)。校园路段是自拟对照。换成[鸟鸣](https://www.usgs.gov/publications/a-removal-model-estimating-detection-probabilities-point-count-surveys)，相同时长也不能保证每只鸟被听到的机会相同。

## 哪一个数能画进图里

先试[中文版](../src/zh/nature/frontier.md#stripe-check)或[英文版](../src/en/nature/frontier.md#stripe-check)。先用有条纹和无条纹两栏作图，再看模拟来稿和解答。编辑要保留这三层记录。

1. [原文](https://pmc.ncbi.nlm.nih.gov/articles/PMC11122682/)和[补充材料第 2 页](https://pmc-oa-opendata.s3.amazonaws.com/PMC11122682.1/sciadv.adl3149_sm.pdf#page=2)把条纹频率与深色个体分开。[分析代码第 53 至 59 行](https://github.com/zgompert/RepeatableEvolution/blob/64b582df9f20b57d5d1329b88b76491459ed04a6/EstD.R#L53-L59)按地点和年份分别加总两类，再用有条纹的数量除以两类之和。FH 在 2017、2018、2019 年各有一行，不需要合并。相同地点和年份若有多行，不能随手选最后一行，也不能给各行比例相同的权重。
2. [期刊附表 Data S1](https://pmc.ncbi.nlm.nih.gov/articles/PMC11122682/#supplementary-material2)里的 `adl3149_data_s1.csv` 与 [Dryad 版本 290123](https://datadryad.org/api/v2/versions/290123/files) 所列 `Tcris_master_32.txt` 文件名不同，均为 72,652 字节，SHA-256 同为 `8736641d003a06fc56235185628f9e7870ec45cfec60bbdb8c860348d83786a0`。这两处只能算同一份数据。若论文页尾的仓库链接打不开，可按题名找[数据登记页](https://datadryad.org/dataset/doi:10.5061/dryad.xwdbrv1k5)核对作者和日期。
3. 表头算第一行。第 93 至 95 行按计数得 758/806、144/153、450/492。第一年和第二年都约为 94%。直接读比例栏会看到约 94%、7%、91%。列名是 `proportion_striped_no_mel`。不能因为小数位多就优先信它，也不能把两栏计数当成已经复原的现场。

下表是整表逐行检查，不能替代研究者按地点和年份合并后的建模分析。用十亿分之一作舍入容差。692 行中 681 行的比例与两栏计数在此容差内相符，5 行两类之和为零且比例空白，6 行有分歧，均在 2018 年。最后一列另比有条纹、无条纹、深色、中间型四栏与 `total`，和上一列采用不同的口径。

| 行 | 地点与寄主 | 两类计数重算 | 比例栏约值 | 四类合计与表列总数 |
|---:|---|---:|---:|---:|
| 94 | FH A | 144/153 | 6.54% | 156 与 156 |
| 178 | L A | 32/36 | 9.09% | 39 与 36 |
| 297 | N1 A | 5/9 | 44.44% | 10 与 10 |
| 298 | N1 C | 6/16 | 68.75% | 16 与 16 |
| 622 | SC C | 0/17 | 44.44% | 19 与 20 |
| 628 | SCN A | 13/17 | 80% | 20 与 18 |

整表的 `total` 合计 48,349，与论文报告一致。四类合计 48,353，差额为 (39 − 36) + (19 − 20) + (20 − 18) = 4。没有现场清点表，无法决定应改哪一列。公开脚本这一步使用计数，未读取预填的比例。也没有据此认定论文拟合用的输入一定与归档一致。此项复核不裁定野外规律和模型参数。

保存[期刊附表压缩包](https://pmc-oa-opendata.s3.amazonaws.com/PMC11122682.1/sciadv.adl3149_data_s1.zip)后，在仓库根目录运行 `python3 scripts/recheck_stripes.py /path/to/sciadv.adl3149_data_s1.zip`。也可把原始 CSV 或仓库的 TXT 交给同一条命令。样例测试不需要联网或下载表格。

## 一条记录换三个问题

原稿的[网络检索表](../old/m1/src/zh/nature/05-map-is-not-territory.md)把六度分隔写成了任意两人之间的上限。先在[自然阶段复习](../src/zh/nature/05-ecology-and-earth-systems.md)里构造最短路。只连相邻点，八人一行，首尾传递七次，途中是六个人。要超过六个中间人，再加一人。若路径中有重复点，能删去绕回来的一段，因而最短路没有重复点。两种读法都能构造反例。

接着在[传信练习](../src/zh/learning_path.md#chain-table)里改查实际的路。Travers 与 Milgram 的[原文第 431 页](https://www.csc2.ncsu.edu/faculty/mpsingh/local/Social/f16/wrap/readings/Travers%2BMilgram-Sociometry-1969-2786545.pdf#page=8)说明 296 位起点志愿者里有 217 人转寄。64 份送达。每份只计一条实际走过的路，且都是向同一个目标传。未送达可能出在沿途停止转寄，不能据此说没有路。

[表 1](https://www.csc2.ncsu.edu/faculty/mpsingh/local/Social/f16/wrap/readings/Travers%2BMilgram-Sociometry-1969-2786545.pdf#page=12)横放，顺时针转九十度后看左半边 All Chains。第 0 至 14 步，每一行都应满足“到这一步的份数 = 送达 + 退出 + 进入下一步”。从表中直接抄下送达栏，另从到达和退出两栏推回送达数。[测试](../scripts/test_path_checks.py)把两种算法逐行比对。例如到第八步还有 17 份，1 份退出，10 份进入下一步，所以这一步有 6 份送达。各行送达数合计 64，按步数加权得 394 次传递，扣掉 64 次直接到目标的传递，得 330 个中间人次。

[图 1](https://www.csc2.ncsu.edu/faculty/mpsingh/local/Social/f16/wrap/readings/Travers%2BMilgram-Sociometry-1969-2786545.pdf#page=9)横轴数的是中间人。最高点在 6，纵坐标 16。均值 5.15625 对应[摘要](https://www.csc2.ncsu.edu/faculty/mpsingh/local/Social/f16/wrap/readings/Travers%2BMilgram-Sociometry-1969-2786545.pdf#page=2)的 5.2。完成链最右边的非零值是 10。三种统计量说的都不是全体人群的最短距离。

最后问“这一步非走不可吗”。卡片是另设的五人游戏。穷举五人间十对关系的 1,024 种取舍，有 8 张图允许题中这次传递。最短两步的有 4 张，三步的有 3 张，四步的有 1 张。加一个同时认识 A 和 E 的人，原来四步的图会缩到两步。原来的三问都问不到这个新线索。
