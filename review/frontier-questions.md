# 前沿页的证据与读者任务

T296，2026-12-27。按 FR-028 复核 6 对页面、18 个问题。每个问题分清了已有研究、仍需观察的结果和书内的模拟试验。来源和限制按编号关联[双语原句](sources.json)。表中的人数、评价标准和边界只用于相应研究。新练习不参与任何独立测验。

| 入口 | 旧问题保留了什么 | 哪个判断值得重做 |
|---|---|---|
| [数学](../src/zh/math/frontier.md) · [Math](../src/en/math/frontier.md) | 解答、教学和评价分开。保留三盏灯、相对差额和车费。 | Mfr.imo 的 35/42 是[评阅结果](https://deepmind.google/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/)，Mfr.proof 核对[形式证明](https://www.nature.com/articles/s41586-025-09833-y)。[翻译风险](https://arxiv.org/abs/2610.08144)是预印本讨论的问题。两盒书的总数相同，逐盒数量可以全错。撤掉提示后重写步骤，回到计价起点核八公里。 |
| [思想](../src/zh/philosophy/frontier.md) · [Philosophy](../src/en/philosophy/frontier.md) | 训练能否迁移、复现的判据、讨论能否改善判断。 | Pfr.training 的题型改变和 Pfr.transfer 的真实情境迁移要分开。[复现研究](https://pubmed.ncbi.nlm.nih.gov/26315443/)要分开[表 1](https://people.umass.edu/biep540w/pdf/Open%20Science%20Collaboration%20-%20Reproducibility%20Science%20aug%202015.pdf#page=4) 的 35/97 和团队判断的 39/100。两个比例没有告诉我们重叠。另设同一百张卡，36 张与 39 张有并集 39–75，不声称原研究划分如此。[Pfr.first](../src/zh/philosophy/frontier.md#whose-scores) 的认知测验和阅读比较用了两个范围。Pfr.school 对照 0.02 与跨零的区间，另看六年级全体的学业表现。教师评价不能替代这些结果。 |
| [社会](../src/zh/society/frontier.md) · [Society](../src/en/society/frontier.md) | 现金替代、信息与选举判断、制度和收入差距。 | [BIS 的 2025 调查](https://www.bis.org/publications/cpmi-brief-14-setting-foundation---results-2025-bis-survey-tokenisation--retail-central-bank-digital)于 2026 年 12 月公布，82/104 数央行。现金占比题数交易。Sfr.hints 补查未贴警示的标题。国家繁荣的理论不能替两户收入算差距。 |
| [人生](../src/zh/life/frontier.md) · [Life](../src/en/life/frontier.md) | 幸福测量、ABZ 和隐性技能。 | Lfr.couples 的八天观察不能推出固定处方。Lfr.plan 的条件计划不等同于整套职业模型。用 20 分钟准备是否省时取决于取消和候补。对照[反馈时机汇总](https://pubmed.ncbi.nlm.nih.gov/41009321/)与[自主练习的选择偏倚分析](https://open.lnu.se/index.php/metapsychology/article/view/2803)，分清初学、保持和迁移。Lfr.bias 在权重函数模型下的标准化平均差为 0.107，95% 区间为 0.047 到 0.18，仍为正。不能写成难与零区分。 |
| [创造](../src/zh/craft/frontier.md) · [Craft](../src/en/craft/frontier.md) | 早期实践篇的习惯、平台责任和数字减量，与新版写作工具、交付试用合并。 | Cfr.writing 只支持指定职业写作任务。Cfr.contrast 只查普通网页文字。分母从完成者换到所有使用者，6/6 变成 6/10。再把获得协助后办完也算作成功，旧版从 8/10 变成 10/10。Cfr.defaults、Cfr.habit 和 Cfr.phone 的选择、形成时间与两周干预不互相替代。Cfr.striatum 区分行为观察与神经机制。Cfr.declutter、Cfr.reintroduce 还原原稿的三十天建议，另以 Cfr.abstinence 区分情绪、生活满意度和注意任务。 |
| [自然](../src/zh/nature/frontier.md) · [Nature](../src/en/nature/frontier.md) | 轨迹与统计、网络接触顺序、演化预测边界。 | Nfr.ensemble 核的是[业务运行公告](https://www.ecmwf.int/en/about/media-centre/news/2025/ecmwfs-ensemble-ai-forecasts-become-operational)。Nfr.release 查 2026 年 5 月两系统更新。两套预报均值相同，按日核 Nfr.brier 得 0.04 和 0.64，对调雨天则次序相反。六种会面次序中仅一种让消息到达。Nfr.finch 对照 Nfr.insect，区分已有类型的比例变化和长期终态。Nfr.questions 把机制与发育同历史和适应意义分开。 |

[高中数学课堂试验](https://pubmed.ncbi.nlm.nih.gov/40560616/)的[勘误](https://www.pnas.org/doi/10.1073/pnas.2518204122)只更正作者单位。保留练习与无辅助考试的区分。假设均分 60 的题只演算相对差，不能回填实验均分。

[四处数学书目](citations.tsv)重新核对作品。AlphaProof 限定核验对象，AlphaGeometry 和后续系统分列，FunSearch 补列论文，GNoME 更正为 [Nature 624](https://www.nature.com/articles/s41586-023-06735-9)。两条原文书目分中英文定位。数学前沿原第 30 行、思想前沿原第 28 和 34 行的两种语言各三处，因补充得分或限定推论而变成非逐字匹配。保留了原来的论证及邻近反例。

其他阅读书目用来追查主题。引用线索不得代替核对具体断言，也没有把读者亲自实验后的结果预先写成事实。日期只覆盖本次列明的问题。若出现新证据，按[流程](workflow.md)回查两种语言及练习。

## 读完研究后自己做一次判断

[自己选一次骨牌试验](../src/zh/nature/frontier.md#choose-gap) · [Choose a gap](../src/en/nature/frontier.md#choose-gap)。第三行已经参与论文拟合。合上答案再选一个新间距。1.5 和 2.5 厘米是书中自设的选择，两组速度均为预测。分开记下两种预测之间的差距、它们各自偏离实测多少、有没有传到底。

[校刊什么时候公布奖项](../src/zh/philosophy/frontier.md#first-news) · [When did the news reach the writers?](../src/en/philosophy/frontier.md#first-news)。先检验稿件增多而作者减少的可能。再读作者名单和三次事件发生的日期。时间先后可以排除一条解释，却不能单凭顺序选出唯一原因。

## 一份校刊稿里有几种比较

先写[中文稿](../src/zh/craft/frontier.md#edit-desk)或[英文稿](../src/en/craft/frontier.md#edit-desk)。模拟来稿里有一句可以照留。其余句子有的数字属实，却套错了研究、换了时点或少了比较对象。先写理由，再开第二个折叠框。

| 复核点 | 原始记录与反查 | 能说到哪一步 |
|---|---|---|
| 随机分组、进入分析与失访 | [Liu 等，2026](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2026.1910545/full)表 2 的三组原有 278、294、328 人，主要分析有 222、225、212 人。两行总数分别是 900 和 659。没有完成第二篇的有 26、39、30 人。 | 差额 241 人中有 95 人没完成第二篇，也有其他排除情形，原因可能重合。三组排除比例不同。按第 3.6 节，纳入写完第二篇的 805 人，直接采用组对全程独立组的调整后分数差为 −0.41，方向相同。 |
| 写作速度、推理质量、原创性 | 四成来自 [Noy 与 Zhang 的职业写作任务](https://pubmed.ncbi.nlm.nih.gov/37440646/)。[Liu 等，第 3.4 节](https://pmc.ncbi.nlm.nih.gov/articles/PMC13616768/)改测约 15 至 20 分钟后无工具换题的表现。按报告精度，−0.38 + 0.59 = 0.21。 | 先写后评相对一直独立写的 +0.21 属探索比较，多重校正后 q = 0.12。不能宣称优越或等效。直接采用组对一直独立写的原创性差异也未达到显著。实验把提纲、比较和改写放在一起，不能单独定出提纲的效果。 |
| 圈出来与说清楚 | [Fan 与 Chang，2026](https://www.mdpi.com/2076-328x/16/9/1671)方法中的 Error detection 将引文、推理及证据与结论错配各放四处。评分要指出该处具体错因。 | 该题由一位不知道分组的评分者判读每份答卷，不能估算评分者之间的一致性。埋入错误的比例也不能估算工具日常出错率。两项 2026 年工作有共同作者，题目和结果不同，不能合算成同一发现的两次独立复现。 |

2026-12-28 逐项核对上述两条新增论文的 Crossref 和 PubMed 记录。两组 DOI、PMID、PMCID 写进[出版索引](notices.tsv)。查询时未见关联更正字段，后续修订仍要重查。这里只增补了这两篇的核对时间。读者判断的准确性和七天后的写作结果仍无数据。

## 同一张表能判出几个结果

[清样表](../src/zh/craft/frontier.md#proof-calendar)和[英文页](../src/en/craft/frontier.md#proof-calendar)的两份记录都是编的。先画自己的表，再找人只看表来填。第一次专查同一天的两次检查，第二次专查第十五天。不要把两种变化塞进同一组数据。若只有九天有勾，四天明确没看，一天还没交记录，可能只有九天，也可能刚好十天。先追最后一张纸条。

| 核对位置 | 能确认什么 | 不能由此推出什么 |
|---|---|---|
| [2025 年论文](https://pmc.ncbi.nlm.nih.gov/articles/PMC11834938/)的 Results，Compliance and attrition 与 Materials and methods，Compliance | 结果按活跃天数至少十天写，方法按中断少于五次写。两处都给了 119。119 ÷ 467 约 25.5%，119 ÷ 249 约 47.8%。249 是设置后又答完三轮问卷的人数。 | 第一个比例的分母是同意参加的人，第二个小得多。不能把 47.8% 的分母直接写成所有设置者。也不能把达标人数当作主要分析人数，论文将按最初分配分析与达标者分析分开。 |
| [OSF 文档](https://osf.io/tfdm6/)第 6 问 | 文件名含 draft，写了少于五次且累计不到六十分钟，提到客观和自报两种资料。 | 草稿没有告诉我们最终怎样合并资料，也不能仅凭文件名认定哪一版是最终登记。 |
| [OSF 分析文件](https://osf.io/xg8m7/)第 458–505 行 | 按设备上有效记录的开始日期合并，每天至多计一次。先取日期与表中列名的交集，再加总，至少 10。两段起止分别是 2022 年 6 月 10–23 日和 6 月 24 日至 7 月 8 日。日期序列两端均计，分别包含 14 和 15 个日期。 | 这段代码标为 `eval = FALSE`，注释说明需另做准备。不能从文字判断它是否按原样运行、7 月 8 日是否有相应列或哪些人有有效记录。 |

[公开文件列表](https://osf.io/uxcwm/)中没有找到这段计算所读的逐次记录、按代码列出的次数表或输出的 `compliance_by_id.csv`。问卷中的中断天数和分钟数不能顶替逐日开始时间。这里保留 119 的论文归属，未按情况重分参与者。离线核对的 [Rmd 文件版本](https://api.osf.io/v2/files/69da8581538cab47540be0f9/)与[草稿版本](https://api.osf.io/v2/files/62a2ae4fa3428e000fae5f28/)分别为第 1 版。两份文件的 SHA-256 分别为 `bb699ba2fb0b1d5edd6d6932fc731cf650b6fb76cb03bbb899868c0827d1b911` 与 `5c846bfb114fe699bae7f5e9b6c718192708947b6ef86257bb6c1cc61a782c54`。

[清样表的测试](../scripts/test_craft_context.py)穷举十五个日期各有或没有一次检查的 32,768 种记录。只有前十四天恰有九天、最后一天也查过才改变判定。另用同日两次与资料缺失查表格设计。这个验证只回答纸面问题。

## 数学页的补查

- [2026 年奥赛第四题](https://www.imo-official.org/problems/2026/)把留下哪一片的选择权交给对手。[公开的 Lean 表述](https://github.com/math-ai-org/IMO2026/blob/main/IMO2026P4.lean#L19-L24)在一刀之后要求两支都能赢。90° 分成 40°、50°，靠原来 60° 的一片补 80°，另一片补 100°。这里仅查选择权和这一次切法。
- [课堂研究全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/)分练习与撤去工具的考试。GPT Tutor 的差异不显著。不能从中推断两组等效。[邓等人的综述](https://www.sciencedirect.com/science/article/pii/S0360131524002380)纳入 69 项，其中 62 项进入合并分析。[沃金顿](https://onlinelibrary.wiley.com/doi/10.1111/ssm.18356)另指出涉及数学的只有 3 项。用同一成绩标签概括不同量表会混淆结果。
- [原刊](https://www.iejme.com/article/current-practices-and-future-direction-of-artificial-intelligence-in-mathematics-education-a-16006)首位作者为 Liz A. Awang。两稿沿袭的 A. A. 已改为 L. A.，见 Mfr.awang。

### 一次失败和根本做不到，中间差哪一步

[中文题](../src/zh/math/frontier.md#one-cut)与[英文题](../src/en/math/frontier.md#one-cut)都先保留了 [2026 年国际数学奥林匹克第四题](https://www.imo-official.org/problems/2026/)里对手选择留下哪一片的权利。[公开形式化](https://github.com/math-ai-org/IMO2026/blob/main/IMO2026P4.lean)的 `MulanWins.move` 也同时要求左右两个前提。书里另出一个只许剪一次的变式。对手决定留哪一片不变，谁能选原图、赢的期限都变了。

第一次只展示某一刀失败。轮到读者出题，先构造一刀保证成功的图，再找所有这类剪法都得满足的条件。目标是 40°，若 D 左边命中，右边便用掉 140°，另外两角均小于 40°。反过来一样。因此只有平分原来 80° 的顶角才行。可这一步还有个条件没说到。目标换成 90°，D 两边能同时命中。再试 35°，可用的顶角换成 70°。

[实数角度检查](proofs/real/Mathematics.lean)的 `Mathematics.bothPieces` 同时保留两片、正的底角、两底角起初都不等于目标角以及三组三角形内角和。由此推出目标出现在两片上的两种可能。若起初顶角就是目标，原题已经结束，不能把继续剪当成比赛规则。`Mathematics.cutForty` 核对 40° 的充要条件，`Mathematics.targetRight` 查等边三角形的角度收支。较早的 `Applied.bothPieces` 只查两刀的具体数字。这些都没有从形式几何证明剪刀能按要求裁切。

### 两张成绩单和三种分母

- [原报告第 3 页](https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/pdf/#page=3)和[附录 A.4](https://pmc-oa-opendata.s3.amazonaws.com/PMC12232635.1/pnas.2422633122.sapp.pdf#page=7)区分学校把学生随机分进普通班和研究者把整个班分到相应条件。分配考虑课表与电脑数量。同一班四次同组，主要分析排除荣誉班。附表 A.1 的 943 和 839 是两种口径下填过问卷的学生数。表 1 的 2,848 是学生在各次活动中的观测，不能说有 2,848 名学生。
- [第 4 页表 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/pdf/#page=4)中的普通版考试估计差为 −0.054，分数已换到 0 至 1。除以对照组考试均分 0.321，约低 16.8%。只换成百分制，差约 5.4 分。练习均分 0.284 回答另一件事。给提示的版本估计差为 −0.004，标准误 0.013，未检出显著差异。假设的 60 分另算，不能当成报告的对照组成绩。
- [综述方法及表 7](https://www.sciencedirect.com/science/article/pii/S0360131524002380)中，数学与统计占 3/69，约 4.35%。分母 69 指纳入综述的研究。62 指进入合并分析的研究。学业表现、情绪与动机、高阶思考倾向分别有 51、20、15 个效应量。几类指标可以出自同一项研究。最后一项包含对自己思考过程的主观看法。单靠这些回答不能确定一个人隔周还能独立解多少题。[Walkington 的评论](https://onlinelibrary.wiley.com/doi/full/10.1111/ssm.18356)提示数学样本很少。引用学科分类和百分数时回到综述本身。

## 一道原题占几个格子

先试做[校刊成绩单](../src/zh/math/frontier.md#geometry-sheet)。查[初版摘要](https://pubmed.ncbi.nlm.nih.gov/38233616/)的 25/30。再看[后续预印本 v3 表 4](https://arxiv.org/pdf/2502.03544v3#page=15)中 AG2 full setting 一行。右边 30 项是左边 50 项的子集。可以在同一列比较两代系统，跨列相加会重复。只在这里查奥赛几何题的计数。

[第 7 节](https://arxiv.org/pdf/2502.03544v3#page=13)的 45 道原题改写为 50 项，部分原题各拆成两项。[图 8](https://arxiv.org/pdf/2502.03544v3#page=14)有两套图例。只按第二代系统的黑色记号手抄。下面按记号重新分组。每个编号依次为年份和题号。两个符号表示图中有一条斜线，左右顺序不用于计数。

| 记号 | 原题编号 |
|---|---|
| DD | 2002-2 |
| D✓ | 2003-4 2004-5 |
| ✓✓ | 2008-1 2009-4 |
| D | 2000-1 2005-5 2007-4 2010-4 2012-1 2013-4 2014-4 2015-4 2016-1 2017-4 2021-4 2022-4 |
| ✓ | 2000-6 2001-5 2004-1 2005-1 2007-2 2008-6 2009-2 2010-2 2011-6 2012-5 2013-3 2014-3 2015-3 2018-1 2019-2 2019-6 2020-1 2021-3 2023-2 2024-4 |
| 尝试未解 | 2018-6 2023-6 |
| 未尝试 | 2001-1 2002-6 2003-3 2006-1 2006-6 2020-6 |

16 个 D 和 26 个勾合计 42 项。含两个记号的 5 道题，每一道都只记一次。5 + 12 + 20 = 37 道原题的评测项全部解出。这是校刊自定的汇总口径。不能由此推断每道原题的转写是否等价，更不能换算成官方竞赛得分。[计数测试](../scripts/test_models_math.py)核对这份抄表与汇总数，抄表本身还可以对图复查。

遮住图只看题面，8 个空格能占 4 至 8 张纸条。试做 39 个勾的成绩单，放满两张双格纸条，再空四张单格纸条。复核时按空格数先减 8，发现两条各减了两次，加回 2，得到 45 − 8 + 2 = 39。见[形式化条件](proofs/claims.md)和[证明](proofs/Applied.lean)。

[FunSearch](https://pmc.ncbi.nlm.nih.gov/articles/PMC10794145/)把候选程序放在选定输入上运行，用评价函数打分。翻倍例子是书中另设。若再测 3，可以专门规定输入为 3 时返回 6，其他输入仍先平方再翻倍。用 2 一试就会露出破绽。请同伴另写一条会过前三题的规则，再换人选一个能区分它们的数。
