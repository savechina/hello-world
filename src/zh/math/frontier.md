---
title: "数学 · 前沿与专家视角"
path: math
lang: zh
kind: frontier
as_of: "2026-12-27"
historical: false
sources:
  - "Deng et al. (2025), Does ChatGPT enhance student learning? https://www.sciencedirect.com/science/article/pii/S0360131524002380"
  - "Bastani et al., open full report https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/"
  - "math-ai-org, IMO2026P4.lean, MulanWins.move https://github.com/math-ai-org/IMO2026/blob/main/IMO2026P4.lean"
  - "IMO 2026, Problem 4 https://www.imo-official.org/problems/2026/"
  - "AlphaGeometry2 (2025), preprint. https://arxiv.org/abs/2502.03544"
  - "Bastani et al. (2025), Generative AI without guardrails can harm learning. https://pubmed.ncbi.nlm.nih.gov/40560616/"
  - "OECD (2023). PISA 2022 Assessment and Analytical Framework. DOI: 10.1787/dfe0bf9c-en"
  - "Pepin, B., Buchholtz, N., Salinas-Hernández, U. (2025). A Scoping Survey of ChatGPT in Mathematics Education. Digital Experiences in Mathematics Education, 11, 9-41. DOI: 10.1007/s40751-025-00172-1"
  - "Walkington, C. (2025). The implications of generative artificial intelligence for mathematics education. School Science and Mathematics. DOI: 10.1111/ssm.18356"
  - "Awang, L. A., Yusop, F. D., Danaee, M. (2025). Current practices and future direction of artificial intelligence in mathematics education: A systematic review. DOI: 10.29333/iejme/16006"
  - "AlphaProof, Olympiad-level formal mathematical reasoning with reinforcement learning (2025). https://www.nature.com/articles/s41586-025-09833-y"
  - "AlphaGeometry, Solving olympiad geometry without human demonstrations (2024). https://www.nature.com/articles/s41586-023-06747-5"
  - "FunSearch, Mathematical discoveries from program search with large language models (2024). https://www.nature.com/articles/s41586-023-06924-6"
  - "GNoME, Scaling deep learning for materials discovery, Nature 624 (2023). https://www.nature.com/articles/s41586-023-06735-9"
  - "Klowden & Tao (2026). arXiv:2603.26524"
  - "Bastounis et al. (2026). arXiv:2610.08144"
  - "Google DeepMind (2025). Gemini with Deep Think at the IMO. https://deepmind.google/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/"
---

# 数学 · 前沿与专家视角

截至 2026 年 12 月，下面三个问题都可以从同一个追问开始。说一份答案“做对了”，谁做了什么，又是谁检查的？ 读完这条路径再回来时，试着只带一张白纸，把关键的一步推给另一个人看。

## 前沿学术问题

### 问题一：AI 的数学推理，离「真懂」还有多远？

**共识边界**：Google DeepMind 报告，Gemini 的一个高级版本在 2025 年国际数学奥林匹克试题上达到了金牌分数线。评阅人给出的总分是 35 分，满分 42 分。这项成绩描述的是特定系统在这套题目上的表现，没测使用它的学生能否独立解题。

**争议边界**：做对一套题，能不能说明遇到新条件也会推理？可以把一道题的条件改掉，看系统能否找出原证明失效的那一步。

**最强论据对比**：

- 支持方最强论据：一道难题的解答如果经得起独立逐步检查，就表明系统在这道题上给出了可用的推理。
- 反对方最强论据：Bastounis 等人的预印本展示了翻译问题。机器核对的命题可能已经偏离原题，检查成功也未必回答了原问题。
- 目前的稳妥判断：先核对题意，再检查推理。自然语言解答需要逐步评阅，形式化证明可以交给证明检查器。让 AI 先起草也可以，复核时另找理由，不能只问原来的工具同不同意自己。

回看[三盏灯的推理](09-logic-argumentation.md#评估论证要依次过三关)。检查三盏能代表整箱吗？遇到 AI 给出的证明，先检查有没有漏掉条件。一步推不出来，说明这份证明有缺口，结论本身可能仍然成立。

同学说两盒里一共有四本书，因为每盒都有两本。你打开盒子，第一盒三本，第二盒一本。核对程序通过了“三加一等于四”。你会给原答案的哪一部分打勾？

<details><summary>检查等号</summary>

总数是四，可以打勾。原来的 2 + 2 和你查到的 3 + 1 都等于四，但第一份说明把两盒的数量都写错了。核对程序没有检查过“每盒两本”。读一份形式化证明时，把原问题、送去检查的命题和实际用到的理由排成三行，逐行比较。

</details>

试一段有对手的推理。2026 年国际数学奥林匹克第四题里，一人从纸三角形的一个顶点沿直线剪到对边，把它分成两个三角形。另一人决定留下哪一片。留下的那片若没有目标角，就继续剪。下面只检查其中一次切法，假设目标是留下一个有 40° 角的三角形。

原三角形的三个角是 90°、60°、30°。从直角顶点切到对边，切出的 40° 靠着原来的 60°，另一边分到 50°。把两片各自的三个角都写出来。有人说这样切就保证这一轮达成目标，你同意吗？

<details><summary>核对两片和“保证”的含义</summary>

第一片还差 $180°-40°-60°=80°$，第二片还差 $180°-50°-30°=100°$。对手能留下只有 50°、30°、100° 的那片。所以这一刀不能保证立刻达成目标。后来能否再切成功，仍要另外研究。

对照 math-ai-org 公开的 Lean 写法，切出一对三角形以后，还要分别给出从左片和从右片都能获胜的理由。只替自己挑有利的一片，就把对手的选择权删掉了。这里核对的是一条规则，没有解完整道竞赛题。

</details>

现在换你出一道小题。原题的起始三角形由对手选。这次让你自己画，三个角都不能是 40°。能不能只切一刀，让对手无论留下哪一片，都得到一个有 40° 角的三角形？先画再试，允许换一个起始形状。

<details><summary>检查自己设计的两片</summary>

想让一刀给两片各送去一个 40° 角，可以从一个 80° 角下手。画一个内角为 80°、55°、45° 的三角形。把 80° 平分，沿角平分线剪到对边。两片的第三个角分别是 $180°-40°-55°=85°$ 和 $180°-40°-45°=95°$，相加正好是 180°。再造一个。把 55° 增加 7°，另一个角怎么改？如果只增加 5°，这份题面还能交给对手吗？把三个角都写下来，逐个核对。换回对手选图，你还能指望一定拿到 80° 角吗？

</details>

<span id="one-cut">找到一种剪法以后，你能说明所有能保证这一轮成功的剪法有什么共同点吗？</span> 还用刚才的规则。原来三个角都不是 40°。从一个顶点沿直线剪到对边上的任意一点，不能剪到端点。对手留哪片，那一片都得有个 40° 角。先猜一条必需的条件，想办法推翻它。

![从 A 剪到 B、C 之间的 D。左片在 A、D 处的角是 x、p，右片是 y、q。](../../images/triangle-cut.svg)

图上把这刀记作 AD，A 处两个角记作 x 和 y，D 处两个角记作 p 和 q。若 40° 出现在 D 点左边，会给右片留下哪三个角？暂时不必求出每个角的度数。

<details><summary>沿剪痕把所有可能的位置找完</summary>

先看 D。左边的角 p 和右边的角 q 拼成一条直线。若 p 是 40°，q 就是 180° − 40° = 140°。右片的三个内角合起来只有 180°，剩下两个合起来是 180° − 140° = 40°。两个角都大于零，所以每个都小于 40°。对手留右片，你就不能在这一轮取胜。若 q 是 40°，把左右互换，结果也一样。

还剩哪些位置？B 和 C 两个角都没被剪过，原来就不等于 40°。现在两片只有 A 处能各给出一个 40°，也就是 x 和 y 都得是 40°。剪之前，A 处的角必须是 40° + 40° = 80°，而且这一刀必须平分它。

倒过来查。只要原图合规，又平分了一个 80° 角，两片就在 A 处各有一个 40° 角，足够了。所以先前那个 90°、60°、30° 的三角形，换一刀也没法保证第一轮就赢。这比指出某一刀会失败多说了什么？

</details>

把目标角改成 90°，起初仍不许有目标角。试着把刚才的证明逐句改写，哪一句过不去了？画出一张让对手两边都没法躲开的图。

<details><summary>核对新目标下的两个角</summary>

若 D 左边是 90°，右边也是 180° − 90° = 90°。另一片不用再从余下的两个角里找目标角了。取一个等边三角形，三个角都是 60°。平分顶角，每边分到 30°。两片在 D 处都留下 180° − 60° − 30° = 90°。

</details>

你还可以把目标改成 35°，给同伴一张保证能成功的图和一张怎么剪都不能保证这一轮成功的图。把理由写在背面。若同伴说两张都能剪成，请他留下两片一起核对。

<details><summary>对照一位同伴出的两张图</summary>

我画了一张 70°、60°、50° 的三角形，另一张三个角都是 60°。第一张平分 70°，就给了两片各一个 35°。第二张即使从任一个角剪出 35°，另一边也只分到 60° − 35° = 25°。若想在 D 处得到 35°，另一片在 D 处就是 145°，余下两个角合计 35°，谁也到不了 35°。这张等边三角形能帮你赢上一个问题，这回却帮不上忙。

</details>

### 问题二：生成式 AI 进课堂，会提升还是削弱学生的数学学习？

<span id="two-sheets">哪一张成绩单能说明学生独自考试的表现？</span>巴斯塔尼等人在土耳其一所高中做过涉及近千名学生的试验。学校把学生随机分进普通班，研究者再按班随机分组，安排时还得考虑课表和电脑数量。主要分析排除了按其他方式分班的荣誉班。

练习时，两组学生各用一种 GPT 工具，对照组不用。考试时，三组都不用。请给校刊写一句话，说明普通版 GPT Base 组在独自答题时，平均比对照组低了百分之几。

翻到[论文表 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/#t01)。满分按 1 算，研究者估计普通版的考试成绩比对照组低了约 0.054。对照组的练习均分是 0.284，考试均分是 0.321。把你选的分母圈出来，写下理由。

<details><summary>核对差距和比较的起点</summary>

比的是撤去工具的考试。0.054 ÷ 0.321 ≈ 0.168，也就是约 17%。若用练习均分，0.054 ÷ 0.284 ≈ 0.190，看似也能算出一个百分数，却把考试的差额放到了练习成绩上。若把考试满分换成 100 分，这个差额相当于 0.054 × 100 = 5.4 分。

**共识边界**：练习时，使用两种 GPT 工具的组平均成绩都高于对照组。撤去工具后，普通版 GPT Base 组的考试成绩比未使用工具的对照组低约 17%。这是组间相对差异，不能说每个人都掉了 17 分。

试算一个假设例子。若对照组平均 60 分，低 17% 就是少 $60×0.17=10.2$ 分，得到 $60-10.2=49.8$ 分。这两个分数只用来解释比例。

</details>

**争议边界**：GPT Tutor 组拿到的工具会提醒学生自己尝试。撤去工具后，该组和对照组的成绩差异没有达到统计显著。这个结果既不能证明两组完全一样，也不能说明几个月后学生还能记得多少。

**最强论据对比**：

- 支持使用的理由：工具可以帮学生完成眼前的练习。若要判断提示是否有助于学习，可以另看撤去提示后能否重建中间步骤。
- 需要警惕的地方：邓等人回顾了 69 项研究，其中跨学科的 62 项研究进入合并分析。研究者报告，学业表现、情绪和动机、高阶思考倾向等指标平均有改善。这里的思考倾向包括学生怎样看待自己分析和解决问题的能力。问卷里觉得自己会了，合上书能做对新题吗？
- 研究的范围也要看。沃金顿提醒读者，涉及数学的研究很少。回到综述的学科分类，69 项里归到数学与统计的只有 3 项。汇总结果不能直接回答这所高中撤去工具后的数学成绩怎样。

用[建模时的假设清单](11-functions-modeling.md#写下假设是模型的一部分)检查一份学习报告。练习时能看提示，考试时能看吗？条件换了，要另测独立完成的表现。

佩平等人整理过用 ChatGPT 备课和设计评价的做法，也提到答案出错和过度依赖的风险。阿旺等人的综述涉及自动反馈等多种 AI 用途。读到“学生会用”，可以追问一句，他们是在改题、检查第一步，还是在照着答案抄？这些活动没有测量同一种能力。

### 问题三：AI 时代，数学素养到底该测什么？

**共识边界**：经合组织的 PISA 2022 数学框架既谈从实例中猜规律的归纳推理，也谈从前提出发推出结论的演绎推理。解决问题时，要把推理和三个动作连起来。先把现实问题写成数学问题，再运用数学求解，最后回到原来的情境解释和评价结果。这是一套评价框架，不能据此断定哪种教法最有效。

**争议边界**：如果只收一个金额，怎么算出它的？若允许工具代算，你还希望从答卷上看到什么？ 假设两个人的总价相同，一个能在没工具时估算，另一个发现了账单上漏算的项目。两种本领各该占多少分？给出你这样分的理由。

**最强论据对比**：

- 允许工具时，可以单独看解题人有没有读懂收费规则，能不能查出漏算的项目。
- 撤去工具时，可以另查他能否独立估算、发现小数点错位。
- 两份记录回答不同的问题。即使金额碰巧算对，也要看起步里程有没有扣掉。

用[十公里车费](11-functions-modeling.md#开篇)做一次预测。沿用例题的计费规则，一段八公里的路要花多少钱？先写下算式，再对照一张假设的八公里账单。若实收 30.5 元，差额是多少？还要查哪些收费项目？

<details><summary>核对八公里车费</summary>

起步价 13 元含 3 公里，另收 8 − 3 = 5 公里的费用。每公里 2.5 元，多收 5 × 2.5 = 12.5 元，预计共 13 + 12.5 = 25.5 元。账单比预测多 30.5 − 25.5 = 5 元。查明细才能判断是否另收了等候费或夜间费。

</details>

## 行业与实践最新进展

对应问题一：比较两种核验方式。奥赛解答可以交给评阅人打分。AlphaProof 则让 Lean 检查形式化证明。后者还要补做一步，把形式化命题译回日常语言，逐条核对原题条件。

对应问题二：拿跑步途中休息了二十秒的题，做两张卡。一张印完整解答，另一张只问“你用的是哪段时间”。试用后换一道题，收走卡片，让解题人写下第一步。若同一个人先看了解答再看提示，两次表现可能相互影响。

<a id="print-order"></a>

试把卡片都收走。校刊印刷室昨天用 20 分钟印完 240 张，其中换纸停了 4 分钟。明天借到同一台机器，只能用 16 分钟，能答应印完 185 张吗？假设机器开动时每张用时相同，两天不变。停机发生在两张之间，最后一张刚好赶上也算。请给接单的同学写一句话，另留一行计算。

<details><summary>写完再看排班助手的建议</summary>

这是一份模拟答复。“昨天平均每分钟 12 张，16 分钟能印 192 张。可以接。”先把算对的部分圈起来。哪一条新记录会让你改口？你能给同伴一个当场就能用的接单条件吗？

</details>

<details><summary>核对两份安排和接单条件</summary>

昨天全程平均每分钟 12 张。机器开动了 20 − 4 = 16 分钟，开动时每分钟印 240 ÷ 16 = 15 张。明天若停 3 分钟，能印 13 × 15 = 195 张。停 4 分钟，只能印 12 × 15 = 180 张。两种安排都符合已有资料。

每张用 60 ÷ 15 = 4 秒。要印完 185 张，得留 185 × 4 = 740 秒。16 分钟共 960 秒，减去 740 秒，最多能停 220 秒，也就是 3 分 40 秒。给接单人写“先确认总停机时间能不能控制在 3 分 40 秒以内，能保证再接”。若多停一秒，最后一张就赶不上。

隔天把借用时间缩短一分钟，先收起这张便条，再给另一位同学写一张。对照两次的第一步，看你用的是哪段时间。

</details>

对应问题三：保留车费题的两份记录。一份写计价规则和算式，另一份写看到差额后还要查哪条明细。这样能分清是算错了钱，还是没问清楚价格包含什么。

<span id="geometry-sheet">同一张成绩表里，两列数字能相加吗？</span> AlphaGeometry 的第一篇论文报告，在 30 个奥赛几何评测项中，系统解出了 25 个。后续的 AlphaGeometry2 预印本里有两列成绩。看同一行的完整版，左边是 42/50，右边是 30/30。把两列相加，可以写成“80 个不同的评测项，解出 72 个”吗？你想先向出题人要什么？

<details><summary>对照两列的题号</summary>

要两份题号清单。[表 4](https://arxiv.org/pdf/2502.03544v3#page=15)注明，右边那 30 项全在左边那 50 项里。相加会把这 30 项算两遍。只想比较前后两个系统在这 30 项上的表现，可以把同一列的 25 和 30 摆在一起。换成代数题，得另找证据。

</details>

还有一道关。[第 7 节](https://arxiv.org/pdf/2502.03544v3#page=13)说，2000 到 2024 年的 45 道国际数学奥林匹克竞赛几何原题，有的在改写成机器能读的形式时拆成了两项，其余各占一项，共 50 项。完整版解出了 42 项。

校刊想按原题数。我们约定，一道题名下的每一项都解出才打一个勾。先别看图。光靠 45、50 和 42 三个数，最少能打几个勾，最多呢？请画出两张都符合总数的成绩单。

<details><summary>拿几张纸条试两种排法</summary>

一道题拆成两项，表里就多一项。50 − 45 = 5，所以有 5 道拆成了两项，另有 45 − 5 = 40 道各占一项。把 5 张纸条各划两格，另放 40 张单格纸条。要在 50 格中留空 50 − 42 = 8 格。

把空格分给 8 张单格纸条，45 − 8 = 37 张能打勾。一个空格至多让一张失去勾，再少办不到。把空格放满 4 张双格纸条，45 − 4 = 41 张能打勾。一张至多装两个空格，8 ÷ 2 = 4，至少得占 4 张。

若要让同伴只听你再报一个数，就能在这两个答案之间定下来，除了直接数勾，还能数什么？

</details>

现在才看[第 14 页图 8](https://arxiv.org/pdf/2502.03544v3#page=14)。按右下角第二代系统的图例读。带斜线的方格是一道题分成两项。先在自己的图上试着数，再为校刊写一句带条件的结论。

<details><summary>核对图例和图注</summary>

看黑色记号。D 和对勾都算解出。两个尝试过却没有解出的评测项和六个没尝试的评测项都要留空。图里 5 个带斜线的方格，两半都有记号。8 个空格落在 8 道不同的原题上。按校刊的约定，45 道里有 37 道的评测项全部解出。这里没按竞赛的给分办法评分。

也可以只报有几张双格纸条两格全空。按每个空格减去一张时，每碰到一张两格全空的，就多减了一张，得加回来。试做一张恰好有 39 个勾的成绩单，让同伴用这条规则核对。

</details>

换一种检验。FunSearch 用评分程序在指定输入上比较候选程序的表现。自己出道小题，让程序把非负整数翻倍。评分时只试 0 和 1。你能发明一条两次都过关、换个数就错的算法吗？先把新考题留在另一张纸上。

<details><summary>用新题查错</summary>

可以先把输入和自己相乘，再翻倍。0 和 1 乘自己还等于自己。试 3，翻倍得 3 × 2 = 6，这条算法却给出 3 × 3 × 2 = 18。若出题人只多测一个 3，你还能写出一条钻空子的规则吗？

</details>

材料研究中的 GNoME 预测晶体结构的稳定性。计算筛出的候选仍要另查能否在实验室制得。轮到你手里的结果，哪一步可以在纸上核对，哪一步要拿出去试？

## 专家如何学习与判断

**方法**：拿到一个结果，先估计它大约有多大。差得远时，检查单位、输入和计算过程，估算本身也可能有错。合上答案，试着独立重推那条关系。遇到新工具，先给它一道能独立核对的题。

**习惯**：

- 读到结论，先找来源。
- 用过模型，回头查它的假设。
- 记录自己判断失误的案例。

**信号**：遇到下面的情况，可以先停下来复核。

1. 结论全靠单一来源。
2. 没有可检查的中间步骤。
3. 在原题上得分高，换了条件却仍照搬原解。
4. 数据来自另一个时期，题目里的条件已经改变。

比如一张旧车费表仍然可以用来练习乘法。要拿它预测今天的账单，先查起步价和里程规则有没有变。

克洛登和陶哲轩在一篇预印本里主张让人的需要引导 AI 的发展和应用。这是价值判断。试着用自己的学习目标来作选择。若明天得独立解一道变式，今天要把哪一步留给自己？

## 来源

- [2026 年国际数学奥林匹克原题，第四题](https://www.imo-official.org/problems/2026/)
- [math-ai-org，第四题的 Lean 表述，参见 MulanWins](https://github.com/math-ai-org/IMO2026/blob/main/IMO2026P4.lean)
- [Deng 等，跨学科研究综述和合并分析](https://www.sciencedirect.com/science/article/pii/S0360131524002380)
- [Bastani 等，课堂试验全文，含撤去工具的考试结果](https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/)
- [AlphaGeometry2 (2025), preprint](https://arxiv.org/abs/2502.03544)
- [Bastani 等，2025 年高中数学课堂试验](https://pubmed.ncbi.nlm.nih.gov/40560616/)
- OECD (2023). *PISA 2022 Assessment and Analytical Framework*.
  DOI: [10.1787/dfe0bf9c-en](https://doi.org/10.1787/dfe0bf9c-en)
- Pepin, B., Buchholtz, N., Salinas-Hernández, U. (2025).
  *A Scoping Survey of ChatGPT in Mathematics Education*.
  DOI: [10.1007/s40751-025-00172-1](https://doi.org/10.1007/s40751-025-00172-1)
- Walkington, C. (2025).
  *The implications of generative artificial intelligence for mathematics education*.
  DOI: [10.1111/ssm.18356](https://doi.org/10.1111/ssm.18356)
- Awang, L. A., Yusop, F. D., Danaee, M. (2025).
  *Current practices and future direction of artificial intelligence in mathematics education: A systematic review*.
  DOI: [10.29333/iejme/16006](https://doi.org/10.29333/iejme/16006)
- [AlphaProof, Olympiad-level formal mathematical reasoning with reinforcement learning (2025)](https://www.nature.com/articles/s41586-025-09833-y)
- [AlphaGeometry, Solving olympiad geometry without human demonstrations (2024)](https://www.nature.com/articles/s41586-023-06747-5)
- [FunSearch, Mathematical discoveries from program search with large language models (2024)](https://www.nature.com/articles/s41586-023-06924-6)
- [GNoME, Scaling deep learning for materials discovery, Nature 624 (2023)](https://www.nature.com/articles/s41586-023-06735-9)
- Klowden & Tao (2026).
  arXiv: [2603.26524](https://arxiv.org/abs/2603.26524)
- Bastounis et al. (2026).
  arXiv: [2610.08144](https://arxiv.org/abs/2610.08144)
- [Google DeepMind，2025 年奥赛报告](https://deepmind.google/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/)

回到总入口，见[导言](../introduction.md)。
想看本路径的进度与检查点，见[学习路径](../learning_path.md)。
