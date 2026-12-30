---
title: "思想 · 前沿与专家视角"
path: philosophy
lang: zh
kind: frontier
as_of: "2026-12-28"
historical: false
sources:
  - "Sellier et al., Debiasing Training, data https://osf.io/ztsq4/"
  - "Sellier et al., Debiasing Training, SPSS syntax https://osf.io/5h7tc/"
  - "Simons & Chabris (1999), Gorillas in our midst, Table 1 and Results, pp. 1068–1069. https://www.chabris.com/Simons1999.pdf#page=10"
  - "Sellier et al. (2019), Case solutions, p. 1374. See the 2020 correction to the abstract and discussion. https://marketing.wharton.upenn.edu/wp-content/uploads/2019/12/01.06.2020-Morewedge-Carey-PAPER-DebiasingTransferstotheField.pdf#page=4"
  - "Corrigendum (2020), Debiasing Training Improves Decision Making in the Field. https://journals.sagepub.com/doi/10.1177/0956797620930211"
  - "Lean Language Reference, Axioms. https://lean-lang.org/doc/reference/latest/Axioms/"
  - "Education Endowment Foundation, Philosophy for Children, first trial. https://educationendowmentfoundation.org.uk/projects-and-evaluation/projects/philosophy-for-children/"
  - "Sellier et al. (2019), Debiasing Training Improves Decision Making in the Field. https://pubmed.ncbi.nlm.nih.gov/31347444/"
  - "NIST, Critical values and p values, §7.1.3.1. https://www.itl.nist.gov/div898/handbook/prc/section1/prc131.htm"
  - "Open Science Collaboration (2015), Table 1 and results, pp. 3–5. https://people.umass.edu/biep540w/pdf/Open%20Science%20Collaboration%20-%20Reproducibility%20Science%20aug%202015.pdf#page=4"
  - "Lean Language Reference, Validating a Lean Proof. https://lean-lang.org/doc/reference/latest/ValidatingProofs/"
  - "Morewedge et al. (2015). Debiasing Decisions. https://doi.org/10.1177/2372732215600886"
  - "Korteling et al. (2021). Retention and Transfer of Cognitive Bias Mitigation Interventions. https://doi.org/10.3389/fpsyg.2021.629354"
  - "Ioannidis (2005). Why Most Published Research Findings Are False. https://doi.org/10.1371/journal.pmed.0020124"
  - "Open Science Collaboration (2015). Estimating the reproducibility of psychological science. https://pubmed.ncbi.nlm.nih.gov/26315443/"
  - "Education Endowment Foundation. Philosophy for Children – second trial. https://educationendowmentfoundation.org.uk/Projects-and-Evaluation/Projects/Philosophy-for-Children-Effectiveness-Trial"
  - "AlphaProof (2025). Olympiad-level formal mathematical reasoning with reinforcement learning. https://www.nature.com/articles/s41586-025-09833-y"
  - "Bastounis et al. (2026). Navier-Stokes lost in translation (preprint). https://arxiv.org/abs/2610.08144"
---

# 思想 · 前沿与专家视角

一名同学看完估价练习，换一道题也能识别锚定。下周买东西时，他会主动查成交记录吗？从做对一道题到改变一次选择，中间还缺哪些证据？

## 前沿学术问题

### 问题一：练过的判断方法能带到哪里？

**共识边界**　隔一段时间还能做对同类题，叫保持。换了情境还能用上方法，叫迁移。两件事要分开测。

**争议边界**　Morewedge 等人（2015）在两项实验中比较了教学视频和带反馈的游戏。游戏组改善较大。以只留心支持自己猜想的证据为例，有些没直接练过的测法也看到了改善。这给“换题也能用”提供了依据，却没测购物时会不会主动查价。

研究者换了出题方式，生活里却可能根本没人出题。Korteling 等人（2021）发现，能直接检验效果是否持久、能否带出实验的研究有限。按这份综述的标准，入选的 12 项研究都检查了相隔至少 14 天的表现。只有一项还检查了换任务和情境之后的表现。

这项研究里，Sellier 等人（2019）分析了 290 名研究生对一道商业案例题的回答。题目事先没预告。答题前玩过训练游戏的人，较少选择那个迎合原有猜想却较差的方案。学生可以自己选训练场次，答题时间又受课程安排影响，两组原来就可能有差别。要了解购物时的判断，还得另看没有提示的选择。

2020 年，期刊发了勘误。选那个较差方案的比例，受训组比未受训组相对低 19%。假如 AI 把它写成“低了 19 个百分点”，你会照抄吗？另造一个例子来检验这句话。假设每组 200 人，未受训组有 100 人选了较差方案，两种说法各会给出多少人？

<details><summary>先数人头，再比较两种说法</summary>

从 100 人中减去它的 19%，还剩 81 人，占 200 人的 40.5%。从 50% 降到 40.5%，差了 9.5 个百分点。若真少了 19 个百分点，就会从 50% 降到 31%，只剩 62 人。这里的 200 人是为了试算。要报告研究里两组实际相差多少个百分点，还得查原来的比例。

</details>

<a id="race-report"></a>

回到原论文第 1374 页。题目问要不要让一辆赛车参赛。选择参赛这个较差方案的，未受训组占 72.2%，先受训组占 58.8%。一份旧版摘要却说“低了 29%”。你负责校刊的更正栏，请写一句读者能复算的话。旧摘要、勘误和你刚才试算的 81 人，哪些能用？

<details><summary>把两组都换成每千人，核对更正稿</summary>

每千人是换算的尺度。照论文给出的比例算，一边每千人有 722 人选参赛，另一边有 588 人。相差 722 − 588 = 134 人。放回百分数，就是 72.2% − 58.8% = 13.4 个百分点。若问少了原来的几成，要拿这 134 和未受训组的 722 比。134 ÷ 722 约为 18.6%，取整为 19%，和勘误相符。

“在这道赛车题里，未受训组有 72.2% 选参赛，先受训组有 58.8%，后者低了 13.4 个百分点。”这句话已经够读者核对。81 人来自假设。原研究有 316 人报名参加训练，290 人的答案进了这次比较。改正了数字，能不能说这些学生下次购物也会更谨慎？

</details>

<span id="same-290"></span>赛车案例的公开记录里，316 位报名参加训练的学生各占一行。校刊找来两位同学复算，各自留下了 290 行。小林只留明确答“以前没听说过这个案例”的人，小许只留实际玩过训练游戏的人。总数对上了，名单也对上了吗？试着描述一行能把他们分开的记录。两张名单至少要有多少人重合？

<details><summary>核对两张名单</summary>

小林没选的只有 316 − 290 = 26 人。小许即使把这 26 人全选上，还得从小林的名单里选 290 − 26 = 264 人。真这么选就只有 264 人重合。也可能两人选得完全一样。只看总数，分不出来。

[研究团队的分析步骤](https://osf.io/5h7tc/)用的是小林的办法。按[公开记录](https://osf.io/ztsq4/)重数，小林选的人里有 22 人做了案例题，却没去玩训练游戏。小许会漏掉他们，又从另外 26 人里带进 22 人。两份名单实际重合 290 − 22 = 268 人。

照小林的名单数，答题时没受训的 108 人里有 78 人选参赛，先受训的 182 人里有 107 人选参赛。分别算 78 ÷ 108 和 107 ÷ 182，就能得到前面两个百分数。选参赛的人数更多，比例却更低，哪一句更贴近你要回答的问题？

</details>

### 问题二：重复一次研究，怎样才算得到相同结果？

**共识边界**　开放科学合作组（2015）尝试重复三本心理学期刊中的 100 项研究。表 1 里有两个数，36% 和 39%。一位同学说，“换个标准，多了三项成功的研究。”你能用原表核对他说的话吗？

100 项中，按原作者的解释，有 97 项报告发现了效应。重复时，其中 35 项方向与原来相同，又达到了研究者规定的统计门槛。另一个标准请重复研究的团队自己判断结果是否重现。全部一百项里，有 39 项得到肯定回答。请先给两个百分数各写一道除法。

<details><summary>核对两次除法的分母</summary>

第一个数是 35 ÷ 97，约为 36.1%，取整为 36%。第二个是 39 ÷ 100 = 39%。相差约三个百分点，不能读成三项。两份名单连起初纳入的范围都不同，更不能断定只是往第一份名单里加了几项。两个百分数都没有统计所有论文的真假。

重复时采用的统计门槛是 p 值小于 0.05。假定原来要查的效应不存在，模型的其他条件也成立，p 值表示得到至少与实测值一样极端的检验结果的概率。原报告中有四项略高于 0.05，仍被原作者当成有发现。合作组按原报告归类，把它们算进了那 97 项。

</details>

**争议边界**　结果不稳定，值得追查原研究是否有偏差。不过，即使真实效应相同，两次抽到不同的人，估计也会有波动。要看两次测出的差异有多大、误差范围有多宽、实验条件变了什么。不能用 100% 减去 36%，就说科学论文有 64% 是错的。伊奥尼迪斯（2005）讨论的是特定假设下的数学模型，也没有逐篇清点所有论文。

这回换成两份都从同一百张卡里选的名单。按甲标准给三十六张盖章，按乙标准给三十九张盖章。不知道盖在哪些卡上。能确定有多少张盖过至少一个章吗？最少和最多各是多少？

<details><summary>核对两份名单</summary>

先让甲的三十六张全在乙的名单里，共三十九张。再把两份名单完全分开，共 36 + 39 = 75 张。一张卡上盖两个章，每多重叠一张，合计就得少算一张。重叠数从零到三十六都可以，答案便从七十五到三十九都有可能。真实研究要查逐项结果和每项指标的分母，不能从两个百分比读出重叠数。

</details>

### 问题三：课堂上的哲学讨论能改善日常判断吗？

<a id="whose-scores"></a>**共识边界**　替校刊审一句模拟来稿。“英国儿童哲学项目跟踪了四、五年级学生，他们每人都多读了两个月。”你会先查哪两个地方？

英国教育捐赠基金会的[第一份评估报告](https://d2tic4wvo1iusb.cloudfront.net/production/documents/projects/EEF_Project_Report_PhilosophyForChildren.pdf#page=19)里，两个年级共有 3,159 人参加了最初的认知能力测验。往后翻到[表 5](https://d2tic4wvo1iusb.cloudfront.net/production/documents/projects/EEF_Project_Report_PhilosophyForChildren.pdf#page=22)，阅读进步一栏里，项目组有 772 人，对照组有 757 人。先把两组人数加起来，再回去看这张表用了哪个年级的成绩。

<details><summary>核对年级和“两个月”的意思</summary>

772 ＋ 757 ＝ 1,529。入组时读五年级的那批学生，到六年级末有了这次阅读成绩。两个年级都参加了认知能力测验，读四年级的那批没进这张阅读表。不能把两个人数相减，就说差的那些人都退出了。

报告把两组阅读测验的平均进步差距折算成约两个月，项目组领先。这里没有记录每个孩子多读了多久。可以写“最初读五年级的学生中，项目组的阅读进步平均约多两个月”。基金会认为这个结果还要在其他学校验证。

</details>

规模更大的第二次试验中，参与教师在访谈和问卷里提到学生表达和思考方面的改善。这次主要比较六年级学生的阅读成绩，先看其中过去六年里曾有免费校餐资格的学生。[报告表 14](https://d2tic4wvo1iusb.cloudfront.net/production/documents/projects/Philosophy_for_Children_report_-_final_-_pdf.pdf#page=38)把调整后的阅读差距换到同一把尺子上，零表示两组没有差别。表里的估计是 0.02，旁边的范围从 −0.09 到 0.13。能写“两组肯定一样”吗？

在纸上标出两个端点，再标零。表里给出的这个范围叫作 95% 置信区间，用来表示估计有多不确定。假如模型条件成立，反复按同样设计取样和计算，长期看，约 95% 的这类区间会盖住真实差距。眼前这个区间跨过零，证据还不足以认定项目改善了阅读，也不能断定效果恰好是零。

能用“第二次只看了部分学生”解释差别吗？第二次试验还比较了参与学校六年级全体学生的阅读和数学表现，同样没找到项目带来改善的证据。单凭两次的数字，仍说不出为什么结果有别。

试验还问了学生自己。他们觉得自己能不能把想法讲明白，能不能和意见不同的人合作？每件事各问了一题。和对照组相比，这两项自评没有显示出统计上显著的改善。只问一句，可能量不出复杂的变化。你会另外看学生做哪件事？

**争议边界**　教师有机会观察不爱说话的孩子怎样参与讨论，阅读分数未必能捕捉这种改变。教师也知道谁参加了项目，评价可能受期待影响。要检查日常判断，可以另给一份陌生的社团提案，让不知道分组的人评阅学生提出的异议和证据。这个设计还要实测。

## 行业与实践最新进展

**训练**　看[旧夹克估价题](04-cognitive-biases.md#原价标签还透露了什么)，先写下自己的估价，再猜三种报价中哪种最接近成交价，最后展开核对。下周换一件有成交记录的物品，遮住价格独立估一次。能说出偏差名称和估得准要分开记。

**核验**　AlphaProof 的研究团队（2025）用 Lean 检查形式化的数学证明。Bastounis 等人（2026，预印本）讨论了把自然语言论证转成形式陈述时可能出现的意思偏差。回到[校刊调查](03-evidence-and-science.md#校刊调查证明了什么)，核对 80 除以 100 得到八成之后，还要问分母写的是球场受访者还是全校学生。

如果有人说“机器检查通过了”，请他展示命题和证明依赖的前提。在 Lean 中，输入 `#print axioms` 再接定理名，可以列出证明依赖的公理。公理是推导时直接接受的起点。要找定理自己写明的条件，还得看定理的完整陈述。

若列表里出现 `sorryAx`，证明依赖了可以代替任意证明的占位符。即使没有这项，还得核对其余公理。再看“若另外 400 人中有 320 人赞成，全校就有八成赞成”，证明这句话也不会告诉你那 400 人实际怎样回答。

<span id="count-again">一份论文，两张便条。</span>校刊要写[数传球的实验](02-arguments-and-reasoning.md#常见误区)。同伴按论文正文记下“撑伞约 65%，穿猩猩服约 44%，合起来约 54%”。你只拿到[西蒙斯和查布里斯的表 1](https://www.chabris.com/Simons1999.pdf#page=10)。试着独立写第二张便条。

参加实验的有 228 人。研究者排除 36 份记录，原因包括事先知道实验和中途数乱了。剩下 192 人，每 12 人一组。

有人看的录像把白队、黑队和路人分开拍，再叠印到一起。也有人看七个人一起拍的录像。每人只盯白队或黑队，数这一队的传球总数，或把空中传球和弹地传球分开数。表 1 每格给出一组 12 人中注意到意外事件的百分比，按最接近的整数读。每个人只占一格。

| 意外事件 | 合计白队 | 合计黑队 | 分开数白队 | 分开数黑队 |
|---|---|---|---|---|
| 撑伞，画面叠印 | 58% | 92% | 33% | 42% |
| 撑伞，一起拍摄 | 100% | 58% | 83% | 58% |
| 猩猩服，画面叠印 | 8% | 67% | 8% | 25% |
| 猩猩服，一起拍摄 | 42% | 83% | 50% | 58% |

先试第一个数，12 人中有几人看见，才会写成 58%？接着还原各格人数，分别算两个事件的比例和总比例。两张便条能合成一条新闻吗？

<details><summary>逐格核对，再决定怎么写</summary>

7 ÷ 12 约为 58.3%。少一人是 50%，多一人约为 66.7%。所以 58% 这一格只能是七人。还可以反过来算，12 × 0.58 = 6.96，取最接近的整数，再除以 12 验回去。每多一人就差八个多百分点，取整不会把相邻两种人数写成同一个数。

撑伞的两行，7 + 11 + 4 + 5 = 27，12 + 7 + 10 + 7 = 36，共 63 人。猩猩服的两行，1 + 8 + 1 + 3 = 13，5 + 10 + 6 + 7 = 28，共 41 人。每种事件各有 8 × 12 = 96 人看录像。

按表反推，63 ÷ 96 约为 65.6%，41 ÷ 96 约为 42.7%，四舍五入是 66% 和 43%。[正文下一页](https://www.chabris.com/Simons1999.pdf#page=11)却写着 65% 和 44%。合起来 (63 + 41) ÷ 192 约为 54.2%，取整以后又和正文的 54% 对上了。

我会写“这项数传球实验里，纳入分析的 192 人中约有 54% 注意到意外事件。表和正文都显示，注意到撑伞者的比例较高”。需要分组数字时，我会把两张便条并列，注明算法，再找原始计数或勘误。只凭这两页，还不能断定哪一处出了差错。你能造出另一对人数，既合乎正文中两个取整的百分比，也凑成同一个总数吗？

</details>

<details><summary>检查另一对人数</summary>

96 × 0.65 = 62.4，先试 62 人。62 ÷ 96 约为 64.6%，取整是 65%。另有 104 − 62 = 42 人，42 ÷ 96 约为 43.8%，取整是 44%。只看总数，分不出这两份记录。62 和 42 只是按正文倒推的数。两次倒推都用的同一篇论文，算不上又做了一次实验。

</details>

**评价**　读一份项目报告时，先找出事前选定的主要结果。若读者关心的能力没有被直接测量，单列这个缺口，保留课堂观察供下一轮设计参考。

把同一份课堂记录交给两组人，附上原问题和事先写好的判据。各组先独自评分。若两组对“学生多举了两次手”打分不同，先看看双方数的是参与次数，还是质疑理由的次数。把这次分歧记下来，再拿另一段课堂记录重试。

试读一份社团提案。“上月校刊收到五篇稿件，设奖后这个月收到了八篇。设奖让更多同学动笔，明年还应该办。”你负责回信。先写两句，再核对。

<details><summary>看两封回信，先判哪一句有用</summary>

甲说，“我也喜欢写作，我支持。”乙说，“我也支持。不过，上月五个人各写一篇，这个月要是两个人各写四篇呢？能否按月核对不同作者的人数？”

两人都发了言，也都赞成。只有乙举出了稿件变多、作者反而变少的例子，还说出了该查哪一列。即使查实作者人数增加，能把功劳归给奖项吗？假如这个月恰有老师要求每人投稿，改动你的回信，再想一条能把两种解释分开的记录。

</details>

<a id="first-news"></a>

编辑补来一张条子。上月五篇是五人各写一篇。本月这五人各交一篇，又有三位新作者各交一篇。老师在 8 日布置了投稿作业，三位新作者都在 10 日交稿，12 日才第一次听说有奖。有人把报道改成“这三人听说有奖才投稿”。有人又说“可见奖项毫无用处”。请替编辑写一句能登在校刊上的话，把需要撤回的字划掉。

<details><summary>把两句报道按日期排一遍</summary>

“本月投稿人从五人增到八人。三位新作者都在听说奖项之前交了稿。”从 10 日倒查，12 日才听到的消息解释不了这三次交稿。把功劳全给老师也太快。三人也许本来就准备投稿。

奖项有没有影响老作者、下个月的投稿，条子都没说。试着只改条子上的一个日期，让第一种说法变得有可能。日期对得上，离证实还差什么？

</details>

## 专家如何学习与判断

拿一张纸画三列，写下原问题、实际记录、还说不准的事。以课堂讨论为例，原问题是学生遇到新主张时能否主动追问依据。教师看到的发言次数只能填在第二列。要是没人记录学生问了什么，第三列就填“追问依据的次数未知”。

每次回看时找一个会改变判断的结果。如果发言变多，追问依据却没变，就把结论收窄到课堂参与。遇到更换指标、只报有利结果或把未测项目说成已经改善时，回到原始记录逐项核对。

## 来源

- [Sellier et al., Debiasing Training, SPSS syntax](https://osf.io/5h7tc/)
- [Sellier et al., Debiasing Training, data](https://osf.io/ztsq4/)
- [Simons & Chabris (1999), Gorillas in our midst, Table 1 and Results, pp. 1068–1069](https://www.chabris.com/Simons1999.pdf#page=10)
- [Sellier et al. (2019), Case solutions, p. 1374. See the 2020 correction to the abstract and discussion](https://marketing.wharton.upenn.edu/wp-content/uploads/2019/12/01.06.2020-Morewedge-Carey-PAPER-DebiasingTransferstotheField.pdf#page=4)
- [Corrigendum (2020), Debiasing Training Improves Decision Making in the Field](https://journals.sagepub.com/doi/10.1177/0956797620930211)
- [Lean Language Reference, Axioms](https://lean-lang.org/doc/reference/latest/Axioms/)
- [Education Endowment Foundation, Philosophy for Children, first trial](https://educationendowmentfoundation.org.uk/projects-and-evaluation/projects/philosophy-for-children/)
- [Sellier et al. (2019), Debiasing Training Improves Decision Making in the Field](https://pubmed.ncbi.nlm.nih.gov/31347444/)
- [NIST, Critical values and p values, §7.1.3.1](https://www.itl.nist.gov/div898/handbook/prc/section1/prc131.htm)
- [Open Science Collaboration (2015), Table 1 and results, pp. 3–5](https://people.umass.edu/biep540w/pdf/Open%20Science%20Collaboration%20-%20Reproducibility%20Science%20aug%202015.pdf#page=4)
- [Lean Language Reference, Validating a Lean Proof.](https://lean-lang.org/doc/reference/latest/ValidatingProofs/)
- [Morewedge et al. (2015). Debiasing Decisions](https://doi.org/10.1177/2372732215600886)
- [Korteling et al. (2021). Retention and Transfer of Cognitive Bias Mitigation Interventions](https://doi.org/10.3389/fpsyg.2021.629354)
- [Ioannidis (2005). Why Most Published Research Findings Are False](https://doi.org/10.1371/journal.pmed.0020124)
- [Open Science Collaboration (2015). Estimating the reproducibility of psychological science](https://pubmed.ncbi.nlm.nih.gov/26315443/)
- [Education Endowment Foundation. Philosophy for Children – second trial](https://educationendowmentfoundation.org.uk/Projects-and-Evaluation/Projects/Philosophy-for-Children-Effectiveness-Trial)
- [AlphaProof (2025). Olympiad-level formal mathematical reasoning with reinforcement learning](https://www.nature.com/articles/s41586-025-09833-y)
- [Bastounis et al. (2026). Navier-Stokes lost in translation (preprint)](https://arxiv.org/abs/2610.08144)

回到总入口，见[导言](../introduction.md)。
想看本路径的进度与检查点，见[学习路径](../learning_path.md)。
