# 看到勘误，该改书里的哪一句

2026-12-28 复查，2026-12-29 补入分组计数未决项。下表按[来源编号](sources.json)追到双语正文。先分清哪一列改了，再重算引用该列的例题。只找到登记的地方保留未决项。

| 位置 | 查到的变化 | 对书稿的处理 |
|---|---|---|
| [Pfr.first 与 Pfr.school](philosophy-context.md#多两个月算的是谁的成绩) | 首轮项目网页合说两个年级，评估报告的阅读表限一个年级。第二次评估给出了跨零的区间。 | 按表修正本书的范围，分开两种测验和两批人。这里记录书稿纠错，没有认定项目发布过勘误。 |
| [C09.rating](craft-review.md#为什么算出-66-却读到-68) | [作者所存稿件](https://users.wfu.edu/masicaej/MasicampoBaumeister2011JPSP.pdf#page=4)写 69 人分三组，总体检验和单项比较分别列出 68 与 66。 | 书中保留评分与量表单位。按通常三组算法核算自由度，两个数都可得到四舍五入后的 p = .013。反过来，[按固定效应核算偏 η²](craft-review.md#换一个数整行就对了吗)，即使计入 F 的舍入范围，两者也都得不到同一行的 .13。差异待核，未登记为期刊勘误。 |
| [Cfr.threshold](../src/zh/craft/frontier.md#proof-calendar) | [论文](https://pmc.ncbi.nlm.nih.gov/articles/PMC11834938/)结果部分按天写，方法部分按关闭次数写。公开草稿另有总分钟限制。公开代码的两个日期范围含 14 和 15 个日期。 | [核对记录](frontier-questions.md#同一张表能判出几个结果)。不能据此改写 119 人，或认定主要分析按这条规则删人。 |
| [Nfr.rows](../src/zh/nature/frontier.md#stripe-check) | [数据 S1](https://pmc.ncbi.nlm.nih.gov/articles/PMC11122682/#supplementary-material2)第 94 行列出的比例和两栏计数不一致。按[公开脚本](https://github.com/zgompert/RepeatableEvolution/blob/64b582df9f20b57d5d1329b88b76491459ed04a6/EstD.R#L53-L59)的分母重算这一行，得到约 94.12%，表列数约为 6.54%。 | [整表复核](nature-recheck.md#哪一个数能画进图里)保留六处分歧，其中三行的四项合计也须复查。此为本地复算发现，非期刊勘误，未认定论文模型使用过该比例栏。 |
| [Lfr.scores](../src/zh/life/frontier.md#score-sheet) | [论文](https://doi.org/10.1371/journal.pone.0222351)讨论段称对照组 24/28 进步。[公开计分表](https://osf.io/vmnz6/)有 23 人提高、1 人持平。 | [逐项复算](table-tennis.md)。说明“没有退步”也能得到 24。原计数方法仍待查，不据此指认原因。 |
| [Lfr.couples](../src/zh/life/frontier.md) | [原文](https://doi.org/10.1037/a0019087)第 424–425 页，47 对伴侣中 43 对已婚。电话访问平均完成 7.6 次，计算清醒时间中的相处占比。第 427 页总体关联同时报告 t = 3.96 和 p = .07，两数的对应关系存疑。 | 保留总体方向及不确定性，另述伴侣占比的关联随婚姻满意度变化。不能按整整八晚都有回答来统计，或把占比换成原始小时数。该疑问还没有据以裁定的更正。 |
| [P02.attention](../src/zh/philosophy/02-arguments-and-reasoning.md)、[Pfr.count](../src/zh/philosophy/frontier.md#count-again) | [原论文表 1](https://www.chabris.com/Simons1999.pdf#page=10)还原的两组计数和[正文](https://www.chabris.com/Simons1999.pdf#page=11)的整百分数不相容。本次未取得原始分组计数或能裁定这项差异的正式勘误。 | 按[同一舍入条件](philosophy-context.md)分别推得 63、41 与 62、42。合计和两组顺序相同。正文数保留作者归属，同时展示按表倒推的结果。各组实际人数待独立查证。 |
| [C04.practice](../src/zh/craft/04-writing-and-communication.md) | [2018 更正表 1](https://doi.org/10.1177/0956797618769891)给出的相关系数为音乐 0.48、教育 0.22 | 平方分别为 0.2304 和 0.0484。用约 23% 和 5% 解释样本内差异。无法据此算出某个人多练一小时的收益。 |
| [Pfr.field](../src/zh/philosophy/frontier.md) | [2020 勘误](https://doi.org/10.1177/0956797620930211)按相对变化报 19% | 假设每组 200 人，对照组 100 人选错。按相对下降算会有 81 人选错，降了 9.5 个百分点。若真降了 19 个百分点才是 62 人。保留两种试算。再查[论文第 1374 页](https://marketing.wharton.upenn.edu/wp-content/uploads/2019/12/01.06.2020-Morewedge-Carey-PAPER-DebiasingTransferstotheField.pdf#page=4)和[校刊更正](../src/zh/philosophy/frontier.md#race-report)。页面的结果段列出 72.2% 和 58.8%，相差 13.4 个百分点。旧版摘要和讨论中的 29% 已更正。 |
| [P04.labs](../src/zh/philosophy/04-cognitive-biases.md) | [2019 更正表 2](https://doi.org/10.1027/1864-9335/a000373)距离题人数从 5,362 改到 5,372 | 两组估计的高低次序未变。原文记录没列出这条反向链接，按题名和表号才找到。 |
| P03.power、Pfr.model | [2022 更正](https://journals.plos.org/plosmedicine/article?id=10.1371/journal.pmed.1004085)修补表 2 有偏差模型中的括号 | 书中期望频数依据表 1 无偏差的例子。推向有偏差时必须另列假设，查新表。 |
| [Sfr.feed](../src/zh/society/frontier.md) | [研究登记](https://pubmed.ncbi.nlm.nih.gov/37498999/)列两次勘误，[2024](https://doi.org/10.1126/science.adu8261) 和 [2026](https://doi.org/10.1126/science.aeh2575) | 标为原报告。两份公告均指向同一研究。把参与者看过的帖子和问卷回答分开检查。对照下表追到两份更正的原文，保留作者对影响范围的限定。 |
| M14.tutors、Mfr.base、Mfr.outcome、Cfr.unaided、faq.unaided | [2025 更正](https://pmc.ncbi.nlm.nih.gov/articles/PMC12403119/)修正作者机构 | 保留有帮助的练习与无帮助的测验之分。更正不提供第二批学生的结果。 |
| Mfr.geometry、N06.friction | [几何研究](https://www.nature.com/articles/s41586-024-07115-7)更正致谢人名。[骨牌模拟](https://journals.aps.org/prapplied/abstract/10.1103/PhysRevApplied.17.064021)修正引文拼写与年份 | 不改变两处的比较。骨牌论文在原 DOI 内更正，检索时只算一项。 |

## 一条帖能贡献几次浏览

[2024 年更正](https://www.science.org/doi/10.1126/science.abp9364)在原论文的 12 月 5 日勘误段落。[2026 年更正表 1](https://www.science.org/doi/10.1126/science.aeh2575)逐列说明了计数方法。以下只谈研究期内这批 Instagram 数据。Sfr.accounts 和 Sfr.views 分别对应两份更正。

| 查哪一列 | 回到原表看什么 | 可以重做到哪一步 |
|---|---|---|
| 2024，来自不可靠来源的浏览与互动 | 2022 年整理资料时漏掉了已经删除的账号。图 2、表 S28 和 S44、图 S16、S17、S42、S51、表 S68、S69 涉及这一口径。补充材料 S7.2 更新说明，原图表未重制。 | 对照组浏览占比原为 1.3%，作者估计可能约 1.4%。相差约 0.1 个百分点。该估计不能当作补回漏记后重测的数值。 |
| 2026，浏览与互动 | S6 说明，看多图帖的一部分，整帖计一次，各看过的项目也分别计。互动统计遗漏多图帖的互动。 | 书中例子两人各看两条，浏览计数分别为二和四。只看首张也贡献两次浏览。想从汇总数还原唯一的帖数，信息不够。 |
| 2026，内容分类 | S7.1 中政治内容分类的范围在 2020 年 9 月 1 日前后改变。S7.2 中不可靠来源按发布账号判，多图帖及各项共用分类。另两类涉及不文明表达和侮辱用语，分类器没有处理多图帖及其中条目。S1.5 的政治互动指标包括政治内容浏览。 | 以不文明内容为例。假定它在多图帖与其他帖中一样常见，作者估计两组的比例都可能从约 1.6% 到约 2.1%。这是换假设后的推算。不能拿它去调整问卷分数。 |

两份更正均说明研究数据与参与者标识已经解除关联。作者判断这些差错与随机分组无关，预期不致改变相应实验效应的估计。2026 年公告另说明问卷与 Facebook 数据不受该问题影响。这里能复核的是原始口径、例题运算与推断范围。无法从现有记录补回逐人浏览历史，也没有据此独立复现原实验。

## 数据相同，问题不同

- [社会前沿](../src/zh/society/frontier.md)的 Sfr.stories 查[原论文](https://pubmed.ncbi.nlm.nih.gov/29590045/)所选消息总体。Sfr.size 查[后续分析图 1](https://pubmed.ncbi.nlm.nih.gov/34750252/)，把最终转发人数的分布配齐后再比较。前一问允许两组有不同比例的大规模转发，后一问消除了这一差别。课堂例用算术平均便于手算，论文比较等待时间时用几何平均。改动一个格子可让两种比较给出相反方向，见来源记录中的换题。
- [术语表](../src/zh/glossary.md)的 glossary.flip 查[期刊版](https://doi.org/10.1080/01621459.2025.2516210)。[预印本第 3 页](https://arxiv.org/pdf/2310.04153#page=3)说明连续抛法。组内接住以后，从接住时朝上的面再抛。没接住则从那一抛的起始面重来。另有十组固定起始面，[复算](#把抛掷逐行重算)时要看每一行的起始面。350,757 次中正面 175,421 次、同面 178,079 次，比例四舍五入到千分位为 0.500、0.508。与[预印本](https://arxiv.org/abs/2310.04153)同一研究，样本只计一次。

## 同一排杂志能支持两个相反的判断吗

在[术语表](../src/zh/glossary.md#journal-shelf)先填两份假设清单。两份清单都保留已发表的 10、40、56 项，未发表的都合计 115 项。分别把甲、丙的分母换成该类实验的总数。两次比较方向相反，就知道只数已发表的文章还缺什么。

再查[弗兰科等人的稿件第 5、6 页和表 2](https://www.law.nyu.edu/sites/default/files/upload_documents/September%209%20Neil%20Malhotra.pdf#page=14)。2002 至 2012 年的 TESS 调查实验共 249 项。计入表 2 左上三行三列。按行加出 48、82、91，按列加出 45、70、106，总数都是 221。2026-12-29 另查 [Science 在线版表 2 的存档](https://gwern.net/doc/statistics/bias/publication/2014-franco.pdf#page=6)，这九个数相同。两份文件来自同一次研究。

比较第一类与第三类，用 56/91 减 10/48，约差 40.7 个百分点。先把两个比例各自取整再相减会得到 41。别把[摘要](https://pubmed.ncbi.nlm.nih.gov/25170047/)中的概数当成精确差值，也别把 31 项没写成稿计为期刊拒稿。结果的分类用原研究者如何报告检验来定，没有重新分析所有实验。[盖尔曼的质疑](https://statmodeling.stat.columbia.edu/2014/08/28/publication-bias-social-sciences-unlocking-file-drawer2/)针对分析选择能否改变分类。[另一篇评论的条目](https://pubmed.ncbi.nlm.nih.gov/25324377/)只作检索线索，未据此改动任何计数。

## 能复现到哪一步

[索引](notices.tsv)保留 143 个不同 DOI 和 7 个别名，关联 726 个双语来源位置中的 163 个。另外一些位置只提供书名、课程、档案或网页。此表不含论文全文、参与者或书稿摘录。

- 以 DOI 查询 [Crossref](https://api.crossref.org/works/10.1126/science.abp9364)，保留 `updated-by`，7 篇共 8 条更正关系，含一次原位更正。另记按题名发现的 P04 勘误。`manual` 和 `updated_by` 都指向本表 DOI。
- 以 PMID 或 PMCID 查 [Europe PMC](https://europepmc.org/RestfulWebService) 的完整元数据。索引中 69 条有这类标识，含 68 个 PMID、29 个 PMCID，有的记录同时含两者。`errata` 列 5 条更正，`comments` 列 24 条评论的 PMID。评论可能是报道、争论或答复，需另读全文。数据库交叉收录同一更正时只处理一次。
- 用 [Crossref 发布的 Retraction Watch 快照](https://gitlab.com/crossref/retraction-watch-data/-/tree/fd02de51641b7a45082217e496bbc7122b53c9c9)比对原文 DOI、别名和 PMID。74,980 行没有匹配。所用 CSV 的 SHA-256 为 `5c84931f842b092594bd87b3125cc96f8df8bb2be53ce82d02340b53cc62bdd5`。按[数据库说明](https://www.crossref.org/documentation/retrieve-metadata/retraction-watch/)，勘误与关注声明收录不全。上表已有实际漏检例子。

在仓库根目录运行。第一条检查三稿和[延伸阅读](further.json)中的显式 DOI、PubMed 与 PMC 文章链接，合计 132 个标识。延伸阅读新增的两项分别指向[刻意练习的论文记录](https://doi.org/10.1037/0033-295X.100.3.363)和[动机研究的摘要](https://pubmed.ncbi.nlm.nih.gov/11392867/)。第二条另读本地 CSV，命中即提示检查。两条命令均离线，不自动发现新更正。

```sh
python3 scripts/check_notices.py
python3 scripts/check_notices.py --watch /path/to/retraction_watch.csv
```

更新时先核对题名、对象和版本，区分勘误、同数据重分析、独立复现与撤稿。再查两种语言的题面、推导、结论及答案。只收录标识符不能判定正文正确，也不能替代独立审读。

## 把抛掷逐行重算

先做[四格表](../src/zh/glossary.md#coin-table)。只许重新排序，能排出多少种故事？再回到[项目](https://osf.io/pxu6r/)的[分析材料](https://osf.io/shc2y/)。取 [data_long.csv](https://osf.io/v9j54/)、[data_agg.csv](https://osf.io/524zt/) 和 [merged-bachelor.csv](https://osf.io/mfq67/)，保留原文件与换行。在仓库根目录把下面的路径换成本地三份文件的路径。[复算程序](../scripts/recheck_coin_tosses.py)先检查版本，再读数据。无需联网，也不输出个人记录。

```sh
python3 scripts/recheck_coin_tosses.py data_long.csv data_agg.csv merged-bachelor.csv
```

按 `toss_start` 和 `toss_end` 数，正正 88,829，正反 86,086，反正 86,592，反反 89,250。按抛掷者和硬币分开，211 行汇总都能与逐次表相符。接住时正面朝上看第一列，起止同面看对角线。两种数法也可在 [analysis-simple.R 第 7–19 行](https://osf.io/svm4n/)对照。两表来自同一批数据，能查计数方式，不能独立复现实验。

- **纸上至少 506 段。** 一段内换面要交替，反正比正反最多多一次。两者相差 506。先用一长段放完反反、86,086 对反正和正反、一次反正和全部正正。再把剩余 505 次反正分别放在短段。这个排法允许打乱人、币、组和时间。见[条件与推导](proofs/claims.md)和[逐步构造](../scripts/test_coin_records.py)。
- **文件里 3,500 个组号组合。** 抛掷者、硬币、数据集、组号四项一起区分组。查 [process-bachelor.R 第 33–45 行](https://osf.io/g4dqw/)，一人的前十组被逐个拆成单次记录。三组固定从正面起抛，七组固定从反面起抛。分组表中 1,529 条单字符记录有 4 个 `x`，留下 1,525 次。
- **抛掷编号为 1 的记录有 5,015 条。** [merge-data.R 第 14–40 行](https://osf.io/yv6k7/)先移除 `x`，再给每串结果从 1 编号。在这里，3,490 组各有一条编号为 1，十组拆开的 1,525 条全是 1。段数下限、文件分组、编号重开各回答一个问题。没有据此推断实际中断次数，亦未逐条复查影像。

## 先算天数再查约定

[日历任务](../src/zh/glossary.md#leap-day)把[地球公转周期的概数](https://science.nasa.gov/earth/facts/)和[回归年近似值及公历规则](https://aa.usno.navy.mil/faq/leap_years)分开。按题设固定 365.2422 天，四百年比四百个平年多 96.88 天。补 97 天多 0.12 天，补 100 天多 3.12 天。前者在整天里最接近，只按总数挑不出哪一年添。把公历 2400 年的闰日挪给 2300 年是自编反例，不能用来查日期。
