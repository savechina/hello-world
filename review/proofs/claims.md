# 从书中的话到 Lean 命题

这里的编号指[两稿比读](../reading/README.md)中的候选稿论证。每行只为列出的形式陈述负责。检查时先试着把一项前提改掉，再决定证明能否继续使用。运行方式、版本和公理限制见[复核说明](README.md)。

| 文件 | 定理 | 比读编号 | 能推出什么 | 还要查什么 |
|---|---|---|---|---|
| Reasoning | editions | P02.print | 已知至少出一种，没出纸版能推出电子版。有电子版就没有纸版的推理还需要两版不能同时出。 | 公开日程或实际出刊情况另查。 |
| Applied | sameLog | Sfr.feed | 两条帖可分别记成两次或四次浏览。两条和四条也可记成同一个数。追加相同的记录仍然分不出。 | 一项对应一条不同的帖，只看图且看过的图各看一次。计次依据是 2026 年更正表 1，不能外推。 |
| Mathematics | lunchGuarantee lunchStrict lunchDeadlines | M02.missing world_logic.loop | 已知四份时长，八份各至少等到截稿时。要保证最后均值超过门槛，已知下界之和必须超过门槛的十二倍。若八人都严格晚于截稿取餐，下界之和等于门槛的十二倍也够。十分钟时均值可为九或十一，八分钟时可为七。 | 只给定逐人的下界，允许同时出餐。每份时长取实数。若读数有舍入或分批出餐另有约束，需重建可行范围。 |
| Mathematics | tileReach tileContact tileDiagonal feasibleGap | N03.work N06.gap | 刚性矩形绕前下角转到躺平。牌上每一点的水平位置至多为牌高。下一块等高时，任一非负净空隙在牌高以内都能在几何上接触。极限位置整条顶边竖直。高十厚二的后上角虽绕大圆，仍够不到十点一。 | 地面水平，支点固定，单位向量两分量非负。忽略变形。这里只找允许的姿态，未计算碰撞、力和传播。 |
| Mathematics | meltDisagreement iceAtThreshold | N03.warm | 正质量下两个估值给出相反判断，当且仅当每克得到的热量达到较低值又严格小于较高值。五十克的两笔账各差二十五焦耳。 | 两个数是试算输入，未断定真实数值落在两者之间。要核实温度和其他能量去向。 |
| Reasoning | noLabel onlyIsDifferent | P02.R1 P02.R2 | 合格推出有标时，没标可排除合格。只把箭头倒转，两个合格品一个有标一个无标就能反驳原推断。 | 是否依规贴过、后来会否掉标，需实际检查。 |
| Reasoning | incompleteList | P02.role | 列在名单上就有资格，仍可漏掉有资格者。 | 仅构造一种可能。 |
| Reasoning | squareOnRestrictedDomain squareCounterexample squareExactly | P03.formal | 正整数的平方为正。全体整数含零，准确条件是非零。 | 证明较窄范围不保证自然语言原题被忠实翻译。 |
| Reasoning | survey | P03.sample | 400 人中另有 0 至 400 人同意，总比例在 16% 至 96%，恰好 80% 当且仅当多 320 票。 | 先核实样本中 80 人赞成、全校 500 人和无重复。 |
| Reasoning | missing scoreChanges | P03.R2 P03.design | 缺席五人可把 4 分推到 9 分，另对两人恰好追平 6 分。两组前后进步之差等于差距的改变量。 | 缺席者真实答案和因果归属都未知。 |
| Calculus | constantDeceleration sameSpeedsDifferentRise | M10.start | 对匀减速公式积分核对两端平均。另一条速度曲线在半秒后保持每秒 10 米，两条都从 20 到 10，全程向上，位移分别为 15 米和 12.5 米。 | 第二条只满足起止速度条件，不再假定重力是唯一作用。这里只检查一秒的模型。 |
| Calculus | stripRate stripPair roundedPair | learning_path.calculus M12.uses | 局部时间以第 3 秒末为零。在常数、一次、二次和三次各项的系数为 b、v、a、d 时，中心导数为 v，前后各 h 秒的两点斜率为 v 加 d 乘 h 的平方。没有三次项时，两次读数各差至多半米，速度误差至多 1/(2h)。 | 时钟准确，h 为正，读数单位米。公式假设要在选取的时间段成立。仪表精度只约束测量误差，不能验证运动模型。 |
| Calculus | shortPairAmbiguous samePhotos thirdPhoto | learning_path.calculus M12.uses | 间隔一秒读到 6、12 米，5.2 与 6.8 两种速度均可，两者不能共用误差不超过 0.6 的报告。间隔两秒的二次和三次例子在两端和中央取值相同，却在中央有不同的导数。2.5 秒能用取整读数区分，3.5 秒不能。 | 两个例子在指定区间内都向前。只检验列出的两个预测。另拍一张后仍可能有其他曲线符合记录。 |
| Calculus | correctedTime | learning_path.calculus | 交班时把后一次拍摄时刻改成 3.5 秒。两组系数都给出准确读数 8、23 米，中心速率为 10 与 12 米每秒，任何一份报告至少会在一种情况下超出每秒 0.6 米的误差。 | 第二张照片不再和第一张关于第 3 秒对称。加密表盘刻度不能补足这个信息。 |
| Calculus | changedMeter | learning_path.calculus M12.limit | 把表的初值换成 0.6 米，起点固定在 3 秒。两种算法在 0.1 秒时同得 0.61 米，改为 0.2 秒后各得 0.64 和 1.24 米。只在第一个间隔吻合。 | 假定读数为 0.6＋t²。真实的测量精度、舍入和表的故障另查。 |
| Calculus | wrongInterval tenthSecond | M12.limit | 对 b＋t²，在一个指定区间里抄 h 时的读数恰好等于增量，当且仅当 b＝2th。在直线模型下等价于 b＝0。复算两段 0.1 秒及初值 4。 | t 是起点，h 是间隔，b 是初值。同一张表不随选段改变初值。相等一次不能推广到所有区间。 |
| Calculus | pipeShortWindow | M13.theorem | 四分钟内任意两次时刻相差至多 0.01 分钟时，按 2＋3t 积累的水量相差至多 0.14 升，适用于两端。 | 14 是指定四分钟内流速的上界。时间或流速条件改变须另找上界。 |
| Calculus | secant squareError derivativeFromTwoReadings | M12.bound M12.limit faq.steps | 从平方读数之差化简差商，用非零间隔趋零证明导数。起始常量抵消，单位系数时商的误差恰为时间步长的绝对值。 | 这里比较数值，速度和时间单位不同。物理上要能取得对应读数。 |
| Calculus | bike tank | M12.table M12.R1 M12.R2 | 正向和反向的四次试算。3、4 秒处为 6、8 米每秒。注水例 6 秒时为 12 升每秒，随后一秒多 13 升，换系数后 2、3 秒时分别为 12、18。 | 任意初值适用于新公式，现实水箱另查漏水和容量。 |
| Calculus | cusp cubeStep cubeRate | M12.cusp M12.cube | 绝对值函数两边商异号，在零点不可导。另证三次方增量展开和导数。 | 到标记的距离和沿路的位置是两个函数。 |
| Calculus | partialSum uniformEstimate bounds table | M13.bounds M13.squeeze | 直线上升的流速等分取左端和右端得 32 减、加 24/n。逐行检查 4、8、10、25、100、1000 段的示例。 | 那些只在一端取读数的公式只适用于正段数和所给直线。 |
| Calculus | finerCanBeWorse minimumCount | M13.tagged M13.squeeze | 一段取中点得 32，两段取右端得 44。右端估计严格误差小于 0.1 当且仅当至少 241 段。 | 恰好 240 段落在边界。换取点规则要重算。 |
| Calculus | monotoneSum anyTags allChoicesConverge | M13.tagged | 每段任取一点都满足同一误差上限。等分段数趋于无穷，总和趋于 32。 | 证明只针对给出的线性流速，不能移用相同误差常数。 |
| Calculus | boundedIncrement accumulationContinuous | M13.theorem | 积分的增量绝对值不超过流速绝对值的上界乘时长。用这一估计证明累积量在整个闭区间连续，包括端点。 | 流速在有限闭区间连续保证存在有限上界。若水表可以被外力改写，账面数字未必是累积量。 |
| Calculus | endpointJump | M13.theorem | 最后一个时刻才把零改成 5。所有内部时刻的导数为零，端点净增量仍是 5。 | 改动后的账不满足右端连续条件。反例推翻少条件的断言。 |
| Calculus | sameIncrease fundamental localRate | M13.theorem M13.recover | 用中值定理比较两个原函数的净增量。检验积分与原函数端点差，以及内部时刻对累积量求导。 | 原函数在闭区间连续、开区间满足导数条件。积分公式这里假定流速连续。 |
| Calculus | flowQuotient flowDerivative fourMinuteTotal fromSumsToIntegral | M13.recover M13.squeeze | 计算 2t＋1.5t² 的差商和导数。以端点差再算 32，并与全部等分取点极限核对。 | 物理上是净流入。初始储量需另加。 |
| Calculus | oneStrip taggedLimit | M13.tagged | 逐段估计长方形和积分的差。连续函数在闭区间上一致连续，最长小段趋零时，任意段内取点的和趋向积分。 | 分段数增加本身不能保证最长段变短。未声称连续是可积的必要条件。 |
| Applied | sixCards sixIsAttained frontier | S04.limit S04.construct | 两个 120 分钟预算下，至少六张卡至多配六盒，分配 2、6、4、0 达到上限。另证两条产能界。 | 只算同样质量的整件，未计返工、运输和交接。 |
| Applied | exchange handoff timeLimits | S04.divide S04.R1 S04.R2 | 另组交易要两人的卡数不变、盒数都增加，须四卡换三盒。回到两小时题，甲交接半小时只剩四盒，保五盒至多交接十五分钟。 | 限乙全程做卡，交接只占甲的时间。更多盒须对双方有价值。 |
| Applied | sameTotals threeAttendanceTables waitingList | S09.claim | 十名老客每周各预约一次，其中每周各缺席两人。只缺第一周和只缺第二周的人数相同，都是 0、1 或 2。三种交叉表都可能。两周总缺席 6 和 2 减去各 2 得 4 和 0。另核候补率从 6/8 到 2/2，成功人数减少。 | 重复预约者与候补申请者的分母不同。相同总数没有指定缺席者身份。无法从表中推断押金造成的改变或没有登记的人数。 |
| Applied | bookstall audience shortfall | S06.missing S07.R2 S08.R2 | 互换现金和欠款仍能配平。12 与 9 名读者重合四人时去重得 17。现金 12，收 0 或 65，今日应付 80 时缺 68 或 3。 | 配平不能替代凭据，重合要有独立资料，估值与可用现金分开。 |
| Applied | startsAndFinishes weightChange | L02.count L06.weights | 完成次数不超过开始次数，七夜不超过七次。休息和相处分值 10、6 对调后，权重不同会改变先后。 | 每晚最多一次。权重须本人选，平均时权重总和须正。 |
| Applied | differentRankings attendance | L07.score L07.proof L09.minutes | 30、25 题改按答对数排得到 21、23。十处错误各漏四与一。四次十五分钟等于三次二十，少二十占三分之一。 | 不推出排练是错因，也不保证少一次练习效果相同。 |
| Applied | funnel twoRoutes switched | C01.count C02.R2 | 有先后次序的三次清点，两段流失量相加等于总流失。到箱人数增加可伴随登记人数不变。两栏数值相同时看不出读反。 | 需同批人且逐步经过。调换测试要查两个读数各自代表什么。 |
| Applied | proofreading lastMissing programme | C03.draft C05.loop C06.R2 | 未看部分超过三处，连漏一处合计就超过四处。按还有下一项才输出的规则，任意非空名单少一项。三次计时，含九秒才让甲达标。 | 校对按整稿交付。空名单输出零。节目单先按硬上限筛选才比均值。 |
| Applied | sourceLabels | C08.stance | 两组按相同比例放大，改口人数前组较多，4/8 与 2/4 交叉相乘相等。 | 模拟数字和同样措辞。一批相等不能推出来源标签总是没有作用。 |
| Applied | hiddenVisitors | C08.log C08.error | 两套记录分别有一人或两人，删去人名列留下完全一样的书号。 | 只反驳唯一确定人数，不能凭此断定真实来访人数。 |
| Applied | delayedValve balance | N01.signal N01.clock N01.record | 5 升起步，两分钟到 7。阀门立刻或推迟切换时，下一次是 6 或 8。两套进出量可有相同净值。 | 未证明水槽会反复波动。 |
| Applied | orderMatters | N02.wave N02.R2 | 一轮开始时空六，按空位后退一格的同步规则与先动四的顺序结果相同，先动五的逆序结果不同。 | 模型有一个空位，顺序表中每辆车各动一次，同步空位规则在模型中明定。 |
| Applied | cup pond rows | N03.R2 N05.R2 N06.R1 | 杯少三、盖多二时，守恒条件下盘多一。已列三处净变零不能识别总进出量。十牌九间距，同一四秒下前沿速度比二比一。 | 先查测量边界、遗漏位置和计时标记。 |
| Applied | gardenHistories gardenChange | N09.history N09.record | 12、6、12 次目击同时容许三次各来 12 只和先来 16 只后两次各来 12 只。首尾目击相同时，实际来过的只数是否相等取决于两次漏看数是否相等。 | 假定每次每只最多记一笔且无误认。重复记录、种群估计和花坛的作用另查。 |
| Applied | calibration twoHistories twoFixedStates calls | N07.meter N08.card N09.effort N09.R2 | 加二与乘 1.2 只在十格重合。卡片模型沿不同次序到五，任意轮仍有不同结果。叫声总数下降时单位时间可以上升。 | 例子不能确定实际仪器的偏差、湖水的变化或鸟的只数。 |
| Applied | lectureOverlap lectureExtremes repeatedAttendee | independent_capability.bounds independent_capability.retry | 两场分别 180、170，总共 300 名学生，重合 50 至 170，两端能取到。三个场次五人次可只有三人。 | 要求场内去重。人数唯一值还需重合信息。 |
| Applied | grades averageCounterexample | independent_capability.machine | 两分都及格可推出均分及格。反向有 50、70 这一组反例。 | 按每人六十分及格，两次等权。 |
| Applied | extraCount repeatedNames | S01.disc | 五次来自三人可以只有一人重复，也可以两人。12,093 人和 14,005 次同样能配两种记录，一种有 1,912 人各两次，另一种有 956 人各三次。 | 为了构造反例只用一至三次的频数表，剩余人各一次。两例均是假设，核实论文实际重复方式还得找原记录。 |
| Applied | printChoice batchChoice | S01.last S01.batch | 三段各盖三张时，写两段得到十三张且唯一最优段数。换成两段才开一批，写一段、开一批得到十二张。 | 手写只看总段数。第二个证明只检查工时总量，须把手写排在头或尾才能给机器留下连续两段。 |
| Applied | separatedBoards shiftedBoards | faq.bird faq.choice | 1＋4m 和 2＋6n 对任何非负整数都不同。右板从一或三开始，头十二拍分别恰好在一或九相遇。 | 两人都按同一节拍，每次只显示一拍。两位摄影师可等的时间分别是 1–8 和 4–10。 |
| Applied | boardTest firstMinimum lateMinimum | faq.build faq.delay | 右板从 1、2、3 任一起拍，左板固定 1、5，若第八拍后离开，能从第一拍观看须补 3 和 2 或 8 中的一格。从第二拍才到还须补 7。给出两种最短安排并排除更少。 | 先固定左板，旁观者后选右板起点。只证存在可拍时机，不能担保按下快门或别人读懂纸条。 |
| Applied | oneMove | faq.delay | 第 2 至 8 拍保留 1、5 而只添两格无解，把 1 挪到 7，另外贴 2、3，三种起拍都有机会。第 7 拍前离开时，右板从 1 起拍就无解。 | 贴纸可揭下重用。只证可拍的时刻，摄影师是否注意到还要看试演。 |
| Applied | onePrint bothPrints | introduction.cards introduction.rules | 图案只有圆和三角，顺序固定。无论真实判法是什么，已知两张同图卡的结果再加任意一张试印，仍有第二套判法符合记录。书中设定的四条记录合在一起，则每张卡的结果都与左格是否为圆一致。 | 设判法只依赖当前两格且不变，记录准确。没有证明摊主真的只看左格，也没有检验接班人能否照做。 |
| Applied | borderAccount incompleteInstructions lineLength ringLength inverseRing | independent_capability.paper | 每个接头可以叠一格或不叠。总格数等于成品格数加重叠数。前两次都叠，第四条接好仍可为 37 或 38。每缝叠一格时，直条多一格。八格纸条围 42 格恰需六张。 | 纸条沿格线连续延伸，每次只接相邻端点。不计厚度、额外重叠、伸缩和空隙，闭合时另扣一格。没证明实物能围成需要的形状。 |
| Applied | unseenQueue mixtureReversal commonMix growth | world_logic.start world_logic.mix world_logic.token | 12 人到 8 人，在没有转队时净服务四人。完成率分组提高但合计下降，按同样难度比例重算则不反转。固定加与按新基数加首轮相同。 | 上述算术不能代替检查是否转队、选难度的方式和增长规则。 |
| Mathematics | branches recordCount secondMoment countBound oneQuarter | M01.bound | 按正反两种分支递推，全部得分记录共 2 的 n 次方份，总分平方的平均为 n。平方平均为 100 时，达到 400 的记录至多四分之一。 | 同分记录重复计数。把份数换成概率依赖公平独立抛掷。 |
| Mathematics | sevenHeads | M01.tails | 十次中反面至多三次的组合数和为 176，所有组合数和为 1024。 | 需要约定停止轮次和每条记录等可能。 |
| Mathematics | scoreReversal | M02.invent M02.variance | 任取一条实数分数线，等于分数线算通过。甲组低于线的人数多于乙组，当且仅当线高于 65 且不高于 85。 | 只取第一对各六人的数据。乙组也有两人恰好考 85，超过 85 一点就改变计数。 |
| Mathematics | reflect threshold newPuzzle sameAccuracy | M02.variance M02.invent M02.accuracy | 三数绕自身均值反射，和与到固定点的平方距离总和不变。两组六人的总分 420、平方差合计 2100，没过线人数的排序随 60、70 两线互换。换三张后两份总和仍是 420，平方差合计各为 2150，60 分以下人数仍不相同。两套筛查记录猜对总数相等，报阳性后比例不同。 | 反射后应核对数据的可行范围。假设数据不能代替筛查研究。 |
| Mathematics | gainLowerBound eventuallyAhead halfGapBounds risingButBehind | M03.overtake | 正起点与固定正增长率给出每日增量下界，最终总量永久超过任一固定直线。从 1 起每天走完到 2 的一半，增长率每天为正，前两天的率不同，仍追不上从 2 起每天加 1 的对手。 | 按实数精确计算，步数不限。反例只否定“每天都增长就够”，未声称每种变动的增长率都不行。 |
| Mathematics | halfPoint rateFloor | M03.overtake | 从一分起每日加半分，增幅为正但差距每天增加半分。若每天至少乘以同一大于一的数，就能按天与固定增长率比较，最终永久超过任意固定直线。 | 给出的是充分条件，未说所有能追上的走法都有这样的下界。 |
| Mathematics | paper compound deduction | M03.fold M03.overtake M03.R2 | 每轮翻倍，至少 4000 层当且仅当至少 12 轮。每日增长 10% 的例子中，第 3 天新增超过 12，总量第 5 天才超过。提前拿掉的层数也会翻倍。 | 起点、倍率和扣除时点是给定的，未检验纸张可折性。 |
| Mathematics | inverse rules additionFails | M04.domain M04.rules M04.inverse | 正底数不为一时，在正数域内证明指数与对数互逆、积商幂法则。以 8 和 4 反驳把和拆成两个对数之和。 | 保留数学定义域，不用库在域外赋的值作推论。 |
| Mathematics | height scale island | M05.setup M05.area M05.island | 高影比相等时的解，缩放后周长与面积的倍率。两根杆的两个视线方程等价于塔距 40、塔高 22。 | 图上的比例关系是前提。另查坡度、杆高和观测位置。 |
| Mathematics | dissection altitude rightTest | M06.proof M06.errors | 分别用拼图和高线的等式推出勾股关系。给定一端坐标，用垂足横坐标的正负判断另一边平方与平方和的关系。 | 分割图形、相似关系与垂足位置需要读图论证。 |
| Mathematics | sameShape detour | M06.start M06.R2 | 边长和乘七分之五通过两个同形样例，在狭长场地上预测不到 23。走三米和四米、任一直线距离严格缩短时，平方和小于 25。 | 拐弯会缩短直线距离依赖三角形两边之和大于第三边。另查实测是否精确。 |
| Mathematics | radius arches arcOrChord | M07.arch M07.examples M07.R2 | 由正拱高和半弦解半径。半弦 12 时高 4 或 36 都得半径 20。半弦 20、高 8 得 29。半径 5 时，半弦短于 3 恰好等价于垂距大于 4。 | 高 36 是附加测试。实物是否为圆弧、非零弧长大于弦长另证。 |
| Applied | silhouettes topAndCount layerPlan | M08.design | 缺任意一角，三向投影都满。同列缺上或下的块数相同。下层缺口不改变最高处。逐格逐层有无能唯一指出所缺位置。 | 两层每层四格、只取走一块、方向一致，允许上层扣住。没有验证材料承重或读者的画法。 |
| Applied | bothPieces | Mfr.game | 分别查两片有没有 40°。90° 那刀只得一片，另选 80° 平分的方案两片都有。 | 只核对角度分配和选择，第二题特许自选起始三角形。没有断言对手出题也能用这一刀。 |
| Mathematics | sharedEstimate twoWrongEstimates | M02.history | 由内区每户死亡人数反推总户数，和以内区死亡人数占比放大户数，代数上相同。恰得全城实际户数当且仅当两区每户死亡人数相等。11 与 33 户各死 3 人，两式得 22，实际共 44。 | 这两种简化算法都拿内区户数作基准，户数为正，内区死亡人数为正。历史估计还有地图密度等不同输入，不能据此说两次历史结果必相同。 |
| Mathematics | manyCounterexamples | M09.range | 每个正整数乘 41 都给出一个反例。代入后能提出因数 41，结果严格大于 41。 | 不是反例的全体。例如 40 也成立。零不在选取范围。 |
| Mathematics | twoBadFits | M10.start | 半秒的两项预测分别为 7.5 米和 8.75 米。离 8.1 米较近的预测仍超出 0.1 米的误差界。 | 以拍照时间准确、标尺和误差界可信为前提。没有给出读数偏差的原因。 |
| Mathematics | rotation threeViews | M08.coordinates M08.design | 四分之一转保距，连续两次变成半圈。拿掉一个角块，三个投影仍满，已知缺的是顶层一角，可从上层占位定位。 | 等尺度正交轴，三幅外轮廓未编码棱、深度或遮挡细节。 |
| Mathematics | fourthLamp exactRepair | M09.start M09.repair | 前三盏都亮仍有两种结局。正整数积大于和，当且仅当两数都不小于二且不同时为二。 | 这次试灯的全称判断不涵盖明天。取实数时须改条件。 |
| Mathematics | completeSquare realRoots flight bridge | M10.solve M10.photo M10.design | 保留判别式非负和两支实根，配方与解式双向等价。抛物线模型最高 20，过 10 有两个代数解。拱高 0.90±0.03 可排除 1 米，无法排除 0.875 米。 | 模型限制需另筛解。排除一个模型没有确认剩下那个唯一。 |
| Mathematics | inverseDirection fareTest separateBoxes | M11.sign M11.tariff M11.making M11.R2 | 同支两点比较 k/x。分段收费含端点，等候 10 分钟才与给定总价相符。分色装盒的下限为三，混装两盒容量够。 | 假设计价单准确，无其他费用。仅有容量并不能证明特定包装方式可行。 |
| Mathematics | smoothTrip approach lastMinute | M14.trips M14.reply | 验证匀速、匀加速两趟的距离与末速。另构造两段位置函数，在第 9 分钟距离和速率都接得上，最后一分钟都行进 200 米，末速为 200、300。 | 只给可行反例。终点速率用末段的光滑延拓计算，实际速率需要记录。 |
| Mathematics | capacity | M14.R2 | 封顶 10 和 12 都与头三次翻倍读数相容。第四次出现 16 只要求上限不低于 16。 | 限于翻倍后封顶这一类规则。 |
| Applied | initialLine fourthStart | N02.starts learning_path.n2 | 从轮初照片算直路上每一辆的位置。丁开局就在第零格，或第三轮后才放在第一格，第四轮末都是 1、3、5、7。前者本轮才动，后者下一轮才动。 | 只限同时行动、每轮至多一格、前面空旷的纸上规则。 |
| Mathematics | sameReadings passesAbove noSettling | N08.stable | 三次读到 8、4、2，两种续法都能严格下降。每次将超过一的部分减半，之后每项仍超过一，不趋于零。核对两种续法的各六个读数。 | 这里没有指定阻力模型，不能据此断言真实小球遵循其中一种规律。 |
| Mathematics | reversingDays rainScores | Nfr.score | 两日概率预测与实际逐日配对，算出 0.04、0.64 和 0.25。对调两天的降雨结果与对调预测有同样作用。若实况相同，两套对调次序的预报得分相同。 | 只检查二元结果的平均平方误差，不评判真实预报系统，也不以两天做可靠性结论。 |
| Reasoning | changeThePile | P04.cards | 图书管理员中符合描述的比例较高，需农民中符合的人数少于 72。在符合者中更可能抽到图书管理员，却要少于 8。18 人与 3 人让第二个判断反转。 | 只就十人中八人与另九十张卡的等可能抽取，不推断现实。 |
| Reasoning | meanCanHideError | P04.error | 两人一高一低，只要偏离金额相同，均价就能完全命中，平均绝对误差却等于偏离金额。 | 报价均为非负整数，结论不说明哪种训练能改进判断。 |
| Reasoning | inconclusive | P06.gate | 维修人员刷了全部四十次。侧门来客二十四人或零人都能与它相容。若完整清点只有两位，就能否定至少二十四位。 | 区分通行规定与实际来客。仅在读者都走侧门且不刷卡的题设下。 |
| Reasoning | sortingThreshold libraryChoices | P09.sorting | 甲在已处理单上更准，乙分对的多六张。每错纠正时间少于 150 秒时乙先完成，等于时同完，大于时甲先完成。复算两分、两分半、三分情形。 | 计整秒，未做的一张需一分钟，每错需时固定，同一人顺序收尾。 |
| Reasoning | folded | learning_path.p5 P05.hooks | 固定上边，左订外侧 4、1，内侧 2、3。右订时分别反过来。只把左订内侧颠倒会得到 1、3、2、4。 | 固定一次竖折，翻阅规则明列在函数里。无法据此判断印刷使用了哪份文件。 |
| Reasoning | writers | Pfr.rate | 五篇变八篇，作者可能从五人降到两人，也可能增到八人。 | 示例中每人独立署名且同月篇数相同。实际人数另查，未检验奖项影响。 |
| Applied | smallStep leap | S02.cards S02.step | 贴纸按表出清时，改一分从二和四都能到三。若从二开始每次调两分，任意轮次仍在二或四，虽然三也是不动点。 | 仅用这三行、同一副牌、能看到全部未成交的人。离开这三种价格没有模型含义。 |
| Applied | lastShare | S03.limit | 五人最多出十元，第六人最多两元。能凑齐十二元恰好要求双方都出足，先收八元时差额至少两元。 | 不许借款或引入新付款人。足额可能不等于愿意付。 |
| Applied | oneIssue twoSlips auditThreshold | S05.game learning_path.s7 | 一次校对中不查比核对多得一分，每次抓到扣两分则核对反多一分。两张签抽一张，扣二时平均分相等，扣三时核对多半分。换成更多等可能的签、扣二，检查的签超过一半才会让核对平均分更高。 | 对方的选择给定，只比较自己的平均净分。检查必能发现漏查，从不误判，各抽签结果等可能且事后才知道。推不出人实际会如何选。 |
| Applied | replyBounds | S07.gate | 回信二十四份都报了地点，其中三人说错。确认报对的二十一人。若还计入沉默者中能报对的人，范围从二十一到二十七。 | 没有回信的六人是未知，想去哪也不能保证实际到场。 |
| Applied | labels | Sfr.time | 三张同额现金小票删去识别信息后一样，指定的三套代号却分别对应一、二、三种。 | 仅对例给的三套分组去重，映射到人数还要一人一码。不能保证无法认出当事人。 |
| Applied | oneChange otherStratum | Sfr.votes | 两组各四条，平均等三分钟和五分钟。把后一组里最终二十次转发的那条改成一分钟，平均仍要四点七五分钟。在一组规模中真消息可以更快，但只要另一组的两项总和不变，就不能在两种规模下同时严格更快。 | 构造数据，比较组内均值时按条数交叉相乘。最终规模不变，改一条只影响一层。与真实数据的关系另查。 |
| Applied | newBuyer | Sfr.institutions | 原收入八千。原数量卖高价与原价卖更多的销售额相同，给定数量和价格时，余一万恰好需要总成本两千，多花八百则余九千二百。 | 销售减每月全部成本，假定没有别的收入。账面上能解释不表示新机器或海外订单真的出现。 |
| Applied | cancellations | L01.confidence | 两次各估三个问题，只要实问总数是六，少估与多估的总量相同。实问一和五时总数准确，单次均差二。 | 并未推断发言意愿。预测次数与发言机会要分开查。 |
| Applied | meetings | L03.rates | 十次中四次改要求，三次拍桌且都在四次里。改要求却没拍桌有一次。反向与正向的比例分别为百分之百和百分之七十五。 | 每次只记有无。不能区分同时变化的赶工与改要求。 |
| Applied | changedMix | L04.passes | 短传从五次失误零次变为二十五次失误三次，长传失误率均六成。总失误率反而下降。 | 两场各五次长传，其中三次失误。不能推断练哪种更有效。 |
| Applied | improvement | L05.gain | 追赶者的进步要比领先者多出超过原始差距的分数才能超过对方。四到七比八到九多进步两分，仍低两分。 | 非负整数分数和增量。例子不代表研究的原始分数。 |
| Applied | alternativeBus | L05.retrieval L07.route | 八点半到达倒推，步行五分钟之外留两分钟上车，最迟八点零三走。另一次排练走十二分钟迟两分钟，走八分钟最多再耽误两分钟。 | 班次与出口须实查。以约定时刻也算赶到，未加额外时间。 |
| Applied | sellAgain | L07.cost | 只计费用与卖出款，买后转卖比三十元租费便宜，恰好要求售价减去费用严格大于五十元。八十买七十卖且无费用省二十。 | 必须真能卖掉，初始要出八十。 |
| Applied | handDelivery | learning_path.l2 | 从四点半起算，六点整也收时拷文件和送达最迟五点二十开始，改为五点半截止则最晚四点五十。画完十分钟和两次五分钟传送正好二十分钟。 | 各步时长固定，能立即切换，未计等候。不能由四点半未收到推断拖延。 |
| Applied | firstCall | Lfr.options | 六次每次花二十分钟预备与取消一次另找六十分钟比较。取消两次打平，至少三次才净省。 | 预备名额必须有保证。实际取消次数未知。 |
| Applied | onZeroScale onTwoScale sevenReplies | Lfr.track | 十人期初各六分，回信各八分。最低零分时至少八份才保证平均上升，最低两分时至少七份。七份时其余总和超过四才上升，零到十可构造上升、不变和下降。 | 整数评分，缺席者分数只受量表约束，两次问的是同一件事。平均上升不能代表每个人，不能由此推出社团让人更快乐。 |
| Applied | twoSignRecords visitorThreshold | about-hello.four about-hello.retry | 两组总人数十与四十，走错人数二与四。若各有八名新来者且走错者全为新来者，组内比例反向。新批新来者人数不足旧批两倍时新批组内比例更高，达到两倍打平。二比二十与三比三十打平。 | 只验记录相容性和正分母交叉相乘，未知身份须另记。 |
| Applied | dotsOrLengths twentySevenFolds | introduction.formula introduction.coin | 前两项 8、12 容许两种延续。每增半数得 18、27，下一项不再是整数。用 0.1 毫米作单位，目标介于二的 26 与 27 次幂之间。 | 翻倍只是理想模型。这里只检算给定高度。 |
| Calculus | threeReadings joinedRates onlySquareHasRate | faq.steps faq.note | 从第五秒末平移出的局部时间 u，接线写为 25 + 10u + 0.1 乘 u 的绝对值。与平方律三读数一致，两边斜率不同，无导数。另查从零和第三秒末算平均速度。 | 线段只用邻近时刻，时间秒、距离米。条件为精确读数。 |
| Calculus | sameThreeSmooth differentSpeed distanceIncreases | faq.steps | 加三个一次因数的积后仍过三点。5.05 秒处差 −0.000375 米。验证非零步长的商、中心导数 9.99 及该段递增。 | 插值可举反例。三个读数不足以确定真实的运动规律或测量误差。 |
| Applied | fourFlips | glossary.coin | 从正面朝上起，下一次沿用接住时朝上的面。四次恰好有两次正面，同面次数至多三次，零与三均可达到。 | 构造只说明两栏不同，未用独立等概率假设。 |
| Applied | twoEntrances mapDeadline | mental_models.map | 东、北为两轴正向。朝北左转到西，朝南左转到东。五天内完成五十页须每天都读足十页，留一天另用最多四十页。 | 路口为直角，正对行进方向。阅读不含试走时间，能否并行要另查。 |
| Applied | pickup | values.person values.critical | 五加五与一加九总和相同。给办理留两分钟，若出发起计十分钟内完成，走路至多八分钟。 | 整数用时且同时出发，无排队，第十分钟末也算。 |
| Applied | oneShot | mental_models.incentives | 无论对方怎样选，单次核对让自己的得分少一分。双方都做又比都不做各多一分。 | 允许负分，只考虑一次个人净得分。 |
| Mathematics | stampUpper weighBeforeAfter sameDisplay | values.bounds | 实重非负，误差绝对值不超过一克。读数非负时，保证不超过一百克的充要条件在夹更正条前是读数最多九十八克，装齐后是最多九十九克。 | 已知加重一克，误差包括显示取整。界限不能告诉我们实际超重概率。 |
| Mathematics | tenthYear | values.ten | 一百分起每年按当期分数加百分之七。两年为 114.49，十年约 196.72，介于 180 和 200 之间。 | 允许小数，过程中不舍入，固定十年。 |
| Mathematics | twoRatios | glossary.rebuild glossary.switch | 窗口等权平均 87.5%，按人八比十为 80%，十次入队一人两次时八比九约 88.9%。 | 每人最多一餐，换队与领取记录完整。 |
| Mathematics | flipProportions | glossary.coin | 检查同一项研究的两个次数除以 350,757 后的舍入区间。 | 数据取自研究，不能凭算术判定试验或外推可靠性。 |
| Mathematics | conditionalRates | values.ratio | 在两份假定记录中，错误处检出比例和正确处误报比例相同，红圈中的真错比例分别约为 9.0% 与恰好 99%。 | 给的是这两批的确切比例，未对另一批结果作保证。 |
| Applied | laggedCounts repeatsAfterTwo | learning_path.board | 十二人从八比四开始，第二行迟一拍。核对九列。第三声前起，每隔六声两行一起回到同一状态。 | 只算无进出的固定两队。只看见实数重复还不够。 |
| Applied | displayRestored afterPairs stableCard atEvenBell staysBalanced | learning_path.board | 初始显示准确。挪后等一声，差不到二时不挪。每两声重新同步，人数差缩小二直到等于总数除二的余数。对任何固定总数 n 和合法起点，经过至少 n 声的偶数次响铃后，此后每声都维持这个最小差。 | 上次是否挪动也要记。只证明显示恰好迟一声、总数固定、照卡行事的离散过程，未衡量等候与公平。 |
| Applied | balancedBeginners | learning_path.roster | 每版每类恰一位新手时，旧版不能领先。两版相等恰好要求旧版简单组新手完成，新版复杂组新手没完成。 | 旧版复杂组一人未完成，新版简单组一人已完成。缺失的名单仍未知，不能推断因果。 |
| Applied | finisherReversal twoDenominators | Cfr.denom | 当两组试用人数相等，旧版全部完成，新版只有独立完成者留下，且新版独立完成人数更少，用完成者作分母和用所有试用者作分母可以得出相反次序。复算 8/10、6/6、6/10。 | 正人数，新版独立完成至少一人，旧版有求助者。不能只凭这次试用确定改版效果。 |
| Applied | contrastGroups | Cfr.assistance | 按发表的调整后均值差，以百分之一分为单位，直接采用比独立低 38，先写后评比直接采用高 59，后者相对独立的差是 21。 | 只对显示精度下的差值演算。不能推出显著性、七天后的效果或提纲这一动作的因果贡献。 |
| Applied | paymentProjection | C08.R1 | 一单四次付款未发货，与四单各付一次全部送达，隐去编号和状态时可以留下同样四行时间。 | 假设允许分次付款。给出两种可能，不能推出真实订单数。 |
| Applied | blankRefutesCopy wrongNeedNotCopy | C08.R2 | 一次留空可反驳每次都照搬日期。每次都报周一能撞上一单的付款日，又报错周三的送达日，却不总是报付款日。 | 工具建模为确定的日期输出或空白。验签收和验照抄是两件事。 |
| Calculus | wideStrip wideStripObstruction | M13.tagged | 把前两分钟留成一段，起点和末点两种读数给 4 与 16 升。任取完全相同的后段估计序列，两种总数相差 12，不能趋于同一个实数。 | 固定前段不切，后段两种估计用相同取点。这里只反驳段数增长就能保证，不要求每个可积函数都出现分歧。 |
| Mathematics | ringExcess inkEstimate ringTarget | M07.design | 假定圆面积公式，外沿周长乘宽会多出 π 乘环宽的平方。将一厘米等分成正整数 n 条环，各自误差相加得 π/n。若 n 大于 π 除以正的容许误差，即可达标。 | 同心、等宽，半径由一到二厘米。符号 p 代 π，算式没有证明面积公式或实际的涂料耗量。 |
| Mathematics | twoBalances | M03.cash M04.base | 逐式比较第七和第八期的复利额、第九和第十期的固定存入额与二百。 | 只验门槛附近。首次达到或超过仍需用两列递增。期末入账，期间不取整。 |
| Mathematics | commonReading archRuler boundsForCheckingDecimals | M10.design M10.examples | 两种固定预测能与同一读数相容，当且仅当预测差不超过两倍误差上限。代入桥拱高度，核对相碰和不相碰的界。另核相邻小数的平方和两组代回余差。 | 采用绝对误差、端点包含，位置与其余尺寸无误差。分开两种设计仍不能证明没有其他设计。 |
| Applied | pressOrder | Mfr.practice | 以整秒计，印 185 张所需时间加停机时间不超过 16 或 15 分钟，分别等价于最多停机 220 或 160 秒。 | 每张四秒，停机在两张之间，压线算完成。算式未预测实际停机。 |
| Calculus | displayStep displayReading displayCheck | M14.models | 三块表第六秒末的读数分别为 36、43、36，导数为 12、12、13。对任意斜率修正和常数偏移求非零间隔的差商和极限。 | 假定时间和读数满足给定实函数。不能从两次离散读数直接推出瞬时变化率。 |
| Reasoning | stillWaiting | P01.average | 已经等过六分钟，任何可能的终值都超过六分钟。反向用当下就开始办理检验。 | 整分钟，按连续等候计算，终值不得小于已等时间。 |
| Reasoning | twoExplanations | P03.design | 自由报名组从七十到七十八，对照组增六分。共同增加六分以后，两分既可以全写给晨读，也可以全写给换老师。 | 仅构造两种相容的加法模型，没有确定实际效应。 |
| Reasoning | fasterOnBalance | P04.wait | 三次各省十秒，七次各慢相同的整秒数。左边合计省时当且仅当每次至多慢四秒。 | 固定十次，若每次损失不同或允许小数，不能照搬四秒。 |
| Reasoning | oneDay | P05.resolution | 两组各五日，前四雨后一雨。任选第一天与第六天的晴雨，都能补成交来的两份总数。 | 不对具体日期作预测，不证明长期校准。 |
| Applied | restrictedPot eightPot | P07.two P07.switch P07.box | 每人一对有编号的签，用不上的格仍计入分母。五张十时，同摊两抽有门槛得 750/100，无门槛得 1000/100，另算两次稳拿与换摊。八签时四种总数为 512、496、336、330。 | 每次独立等可能抽取，放回混匀，入场不扣币。未检验实际纸签。 |
| Applied | switchPot switchPoint loseSlot | P07.box | 十张签从五张十开始，每次多换一张十。核对六张和七张的四个数。枚举零至五次改签的四种计划，门槛四枚时至少改两张才值得先抽。门槛五枚时先拿四枚不能再玩。 | 比较预计总币数。改成保底八枚，不能用同一目标排序。 |
| Applied | raceRates | Pfr.transfer | 用每千人的报告比例复核。相差 134，低于 722 的相对幅度取整为 19%。 | 未用比例倒推人数，未证明是培训导致差别。 |
| Applied | parallelTags | S01.batch | 自动送纸可同时手写。三段时间至多写十一张，机器只有一批，最多合计十七张。 | 启动不计时，质量相同。改回人工送纸时不能重叠。 |
| Applied | onePointStep twoPointStep hiddenQueue | S02.step | 给定三行供需表，改一分一步归三。两分起每次改两分始终在二和四之间。八人和七人都能卖光七包。 | 排队只记按标价肯买且能付的人。售完立刻收摊看不到后到的人。 |
| Applied | jigBound jigAttains jigPoints | S04.construct | 以半盒工作量为单位，给出零至十二张卡的两条上界和逐点排法。零、四、六、十二张卡对应十四、十二、九、零个盒子。 | 每盒十分钟只适用于甲，乙仍每盒一小时。未假设半盒也能作为成品交付。 |
| Applied | drawingBalance | L09.flow | 每周二十五分钟，首次整理花二十分钟，以后不再花。若每次找材料花十分钟，两种安排第二周累计打平，第三周起整理的累计作画时间较长。 | 不保证材料仍有用。没计临时打断，时长也不等于心流。 |
| Applied | risingRental | L07.cost | 八十元买、七十元转卖，无额外费用。租金超过十元，买后转卖才有净节省。七十五元租金时节省六十五元。 | 能先拿出八十和有人接手都是前提。 |
| Mathematics | lenses | learning_path.field | 对任意有限笔借用，分别指定实数开借和重新可借时刻。每个占用段长度为正，含左端不含右端。能用 k 把不冲突地分配，当且仅当任一时刻同时占用不超过 k 把。 | 一组用一把，任意镜均可。相同起始时刻也逐笔处理。没预测还没登记的借用。 |
| Applied | deskAlternates deskSwitch | learning_path.field | 两种镜各一把，开始时间间隔十分钟。前三组各用十五分钟，末组限定五倍。逐对检查十个冲突条件。前四组必交替，检查时间至多五分钟。若第一组取十倍，第四组用时加检查时间至多十分钟。 | 每次检查所需时间相同，整分钟。交接不用额外时间。改用别的开借表须重算。 |
| Mathematics | oneAudit slips | learning_path.s7 | 只抽一页，抽到两页的概率之和是一。扣两分时两人核对的平均净增益和为零，不能同时严格为正。等机会改扣三分，每人增益半分。三张签扣两分，得一正一负。 | 固定抽法，核实无误，按平均分决策。同伴带来的两分在两种做法中相消。 |
| Calculus | stripOrder | learning_path.calculus | 分别把第 3 秒起算的三次式与改时刻后系数为四的二次式作差，核对在负一秒起的比较范围都严格递增。 | 算式允许在更大区间求值。未假定真实小车在拍摄时段外仍按公式行驶。 |
| Calculus | centimetreReadings | faq.steps | 平方与三次修正在 5.05 秒落在同一厘米格。5.071 秒分居 25.715 两侧，先减 0.0001 米后同在 25.71 那一格。 | 只核对给定时刻，距离整厘米严格小于半厘米，未用恰在中点的舍入约定。 |
| Mathematics | weightingGap weightingTie pledgeTransfer | S03.evidence | 两人回报都严格为正时，两个算法的差可拆成回报差与个人比例差的乘积再除以两倍的总回报。取回报 2 和 4，转 d 元后总比不变，按人计的平均增加 d/8。 | 定义为按承诺额计算，换成最终扣款需重算。两人回报相等时，即使比例不同也能给出相同平均。 |
| Mathematics | pledges threePledges buildThirdRecord | S03.evidence | 复算 90%、105%、92.5%、96.3%。回报 3、6、9 时两份承诺表同时给出三分之二。三人各出三分之二改为中间不出、两头全出，总额不变当且仅当中间回报等于另两人的平均。 | 110.5% 需从论文表 2 本身读取。例子的两份账是编辑构造，无法从公开均数还原原始记录。 |
| Mathematics | separatePhotoTimes recheckClock | M10.start | 同一张照片标注半秒，高度允许 8.0 到 8.2 米。计时界 0.04 秒时，曲线在 0.46 秒、直线在 0.54 秒各自可行，区间内没有同一时刻两者都符合。收紧到 0.02 秒后，直线最多 7.8 米，曲线至少 8.448 米。 | 两个模型各有一个解不能推出有共同的解。相机真正的误差界需要另行校准。 |
| Applied | twoSavings splitHalfYears | S04.move | 葡用 80 换 90，英用 100 换 120。运输按整人年任意分，两边都省工当且仅当总运输量至多 28 人年。若按半年分，19 和 39 个半年可以凑出 29 人年。 | 批量一换一、给定人年量且无其他成本。运输例子自设，未证明实际调班能行或双方都会同意。 |
| Mathematics | coolingOverlap coolingNoOverlap | M11.cooling | 五分钟的温差倍率是正数，平方为一半。用 0.707 和 0.708 夹住它。读数 34.6 在误差 0.5 度内可以符合两个模型。误差最多 0.4 度时读数区间不交。二十分钟时连误差 0.5 度的两个区间也不交。 | 先给定室温、两次水温和时间均准确。证得区间不交不能保证实际读数一定落进某个区间。 |
| Applied | sameViewForcesError returnTop unknownPeople | learning_path.craft C08.error | 同样的输入要给两个不同答案，任何只凭这个输入选定一个答案的规则至少错一次。分别代入同一顺序的 17、71 和同一列甲、甲、乙。 | 把书号和顺序以外的开场白固定。询问来客会增加信息。留空、补查和猜中一次都不等于按原记录保证正确。 |
| Mathematics | bookQuestions minimumQuestions deskSizes | M04.sound learning_path.craft | 要从 n 册找回一册，q 道两选题存在能分清的问法，当且仅当 n 不超过 2 的 q 次方。四册、五册、十二册分别最少两题、三题、四题。 | 每题预印，能问任意一组书的归属，按顺序完整如实回答，且只能看勾选。不保证任意题都能达到上限。 |
| Applied | blankBox everyReturnIdentified twelveDifferent | learning_path.craft | 查五行勾选都能唯一找回书号。第三问缺答时，前两问都答“否”时剩下 32 和 45，都答“是”时只剩 17。十二册按三份、每份四行，验四问记录互不相同。 | 留空不等于答否。假定已勾选的都准确，十二册分别占十二行。这几种排法不能确定真实归还是否顺利。 |
| Applied | recoverOneCell countTable countProse inconsistentEvents | P02.notice Pfr.practice | 1999 年数传球论文表 1 每格 12 人，按四舍五入反推，撑伞和猩猩服各八格加起来有 63 和 41 人注意到意外事件。各除以 96 得约 66% 和 43%。正文的 65% 和 44% 反推为 62 和 42 人。两边都合计 104 人，约占 54%。 | 表格与正文若取相同条件、同一统计口径和舍入规则，两组数字无法同时成立。没有逐人记录，不能指定错误位置、原因或哪对是真实人数。 |
| Applied | overlapRange forksAndHandoffs rankByPairs | Nfr.pairs | 同一批记录每步都能判对错。给定两列各自正确的次数，推出同时正确的上下限，反向构造每一个允许值的四格计数。迷宫为 10 至 35，交班为 5 至 7。验 24 大于 23，而 24/75 小于 23/69。 | 完整行的数字来自另行核对的记录。缺项不能用这条证明填成错误，组间差异也没有由此获得因果解释。 |
| Mathematics | bothPieces cutForty targetRight | Mfr.cut | 从顶点剪到对边内部，设顶角分成 x、y，两底角 b、c 都大于零且不等于目标角 t。用三组三角形内角和推出，两片都有 t 当且仅当 x、y 都等于 t，或在新交点同时出现直角且 t 是 90°。目标 40° 时等价于平分 80°。另验等边三角形中两个 30°、原底角 60° 和交点的直角满足角度收支。 | 实数按度数计。检验角度条件，没从几何公理构造剪痕。题面另排除原图已有目标角的情形。不论接下来的回合，也不把改题当原竞赛题的完整证明。 |
| Applied | fillScores scoreBounds riseLine | introduction.counter | 对至少一名学生，给定可取得的整数总分。要让每张满足总分的成绩单中人人都高于六十分，恰好要求总分不小于其余人数乘一百再加六十一。也构造低于此线时的反例。 | 全部旧分都为六十，同一批人等权计入，每个新分都是零至一百的整数。没有把四舍五入后的均分当作准确均分，也没有推断教法效果。 |
| Applied | photoBounds fourPossibilities threePhotos | Sfr.feed | 每条帖至少贡献一次。总计四次时，帖数一至四均可。若另知三张图，恰好一至三条帖都可以。 | 采用 sameLog 的记录办法，单图帖和含多张图的帖分别列出，每条只开一次，看过的图各看一遍。不了解计数规则时不能沿用证明。 |
| Applied | oneRowRoom rowMargins minimumCards makeCards exactDeckSize matchedRows | learning_path.deck | 至少两档。若两版总人数相同，每档每版都有尝试者，逐档完成率严格提高而合计严格下降，恰好要求每版人数至少是档数的两倍加一。还可多添任意张数。 | 完成数为整数，构造中每版增加相同人数。若逐档人数相等，新版总完成数至少多出档数。自造数据不足以说明帮助。 |
| Applied | possibleChanges tenFirstAttempts | mental_models.unseen | 同一批人全用新版相对全用旧版，完成数之差在负六至正四之间，每个整数都可取。另加无人受损时从零到四。 | 每人每版有固定的首次结果，彼此不干扰。分组、四种计数和额外限制是前提，观察并未证明无人受损。 |
| Applied | tossImbalance tossLower oneLongPath tossMinimum publishedTable | glossary.runs | 每段内首尾相接，反到正比正到反多 506 次。至少 506 段，构造一长加 505 短达到。 | 不限段长和第一面，可以重排且不翻转。只证最小段数，不能复原原始顺序。 |
| Applied | leapCount twoLeapRules | glossary.calendar | 以万分之一天计算，四百年累计绝对差最小恰在添 97 天时。核对两年整除关系和 146,097 天的平均值。 | 每年采用同一平均值 365.2422 天，只比较终点。规则另据公历，不能由总天数倒推。 |
| Applied | wholeRange geometryRange splitCorrection | Mfr.practice | 每题一项或两项，整题全部解出才计。对任意两类题数和未解项数给出可取整题数的充要条件。40 道单项、5 道双项、8 项未解时恰好是 37 至 41。每有一道两项全空，按项扣去的题数就要加回一。 | 只证书中约定的计数办法。图 8 的符号和数字另查。不能据此估计系统得分或数学能力。 |
| Applied | twoExamples | Mfr.practice | 非负整数翻倍与先平方再翻倍在 0、1 上相同，在 3 上分别给出 6 和 18。 | 两个算法和两个测试输入是自拟例子，未测 FunSearch。 |
| Mathematics | replyShift replyDirection | P03.report | 受邀者中赞成、反对人数为 a 和 b。两方各回 c 和 d 封信。回信中赞成占比与受邀者中赞成占比之差，等于两方回信率之差乘以一个正数。 | 代数恒等式要求两组人数和回信总数都为正。解释时还须两类穷尽、意见固定、每人最多回一次、如实记录。按这次实际回信计，不足以推断全校。 |
| Reasoning | possibleGap silentSupport | P03.R2 P03.report | 两组已答对 x、y 人，各缺 a、b 人。补全后答对人数之差从 x−y−b 到 x+a−y，每个整数都可取。问卷另算二十人中八封赞成、两封反对时，未回复者中至少九人赞成才会低估。 | 固定已见的结果，未见的结果各有两种，任意组合均可。两组总人数相等时才直接用人数差判断答对率高低。 |
| Mathematics | retainedSum funded reportedPledges twoRefunds | S03.evidence | 全部承诺相加达到正目标，把超额按出资比例全退，留下的总额等于目标。若 A 组报出的平均数按一位小数四舍五入，总额介于 12,998.25（含）与 13,002.75（不含）美分，人均留 100。两笔承诺 100 和 300、目标 200 时，留下 50 和 150。 | 只算规则下的金额，不对单人分币取整，不含项目回报，不推出实际是谁付了多少。不是从平均数重建个人记录。 |
| Applied | oldHalfBoxes jigHalfBoxes jigImprovement | S04.limit S04.construct | 卡片与半盒数的所有可行组合各由两个不等式精确刻画。卡片数 c 从零到十二，换模具让最多可完成的半盒数增加 8 与 12−c 中较小的一个。 | 按工作量算，半成品可保留，甲、乙各 120 分钟，可闲置。没把两个不同的半成品当一件交货，也不含交接时间。 |
| Mathematics | editingDilemma | S05.game | 每核一页两人各得两分。不管对方行动如何，不查都严格占优，而两人都查比都不查严格好，两个条件同时成立恰好要求核对成本大于二且小于四。 | 单轮同时选择，净得分是唯一目标，两端有平局，未假定实际的人一定只关心得分。 |
| Mathematics | basketChange basketNumbers | S06.real | 用同一篮物品的购买量衡量回报，实际增幅等于名义增幅与物价涨幅的差除以一加物价涨幅。核 103 和 101 两种价格及约 1.98% 的舍入范围。 | 本金与两期篮价为正，商品可拆售且两期口径相同。没有估计将来通胀或更广的消费篮子。 |
| Mathematics | newLimit quotedFractions | S08.stress | 设备原价 100 时最多借 80。现价 90 时，新上限比 72 低、相等或高分别对应比例低于、等于或高于原值。核 63、72、75。 | 比较同一设备的新借款上限。既非旧债重计，也没有从一项条款识别信用环境或危机成因。 |
| Mathematics | equityReturn leverageExamples | S08.factor | 期初净值为正，资产乘一加资产回报率，欠款本金不变，另付利息。净值收益率等于杠杆倍数乘资产回报率，再减利息除以起初净值。核零利息时的正负一成和资产不动只付利息。 | 资产减固定债务计净值，利息只扣一次，未计其他费用、现金流、违约或追加资金。不推出交易选择。 |
| Mathematics | secondInterest interestExample | S08.formula S08.compound | 比较同一笔两年借款。按年复利与单利的差额正好是首年利息再计一年利息。 | 年利率固定，期末一次偿还，没有手续费或期中还款。 |
| Mathematics | pairOfCards deviation outsideCost tailBound fixedMargin | M01.weak M01.bound | 子记录的得分平方平均比母记录多一。用已有得分和计数引理证明，每个正整数 n 上，总分除以 2n 的绝对值超过固定正数 ε 的记录占比至多 1/(4nε²)，并按实数极限定义证明该占比趋于零。 | 独立公平模型把所有记录视为等可能，正反记 ±1，同分也分别计数。另验总分除以 2n 等于频率减半。没有证明硬币物理上公平、每一步的概率单调下降或单条样本路径收敛。 |
| Mathematics | scoreForm movingMargin | M01.weak | 第 n 轮的每张卡的总分都可写成 2h−n。对任意奇数轮数 n，允许偏差缩到 1/(4n)，全部记录都在界外。 | 结论是逐个奇数轮次的越界占比为一。没有把随 n 改变的误差代进固定界限的极限结论。 |
| Mathematics | twoVertices | M05.counter | 把横线取作横轴，P 为 (6,3)。半径 4 的圆在正半轴上的交点恰为 6±√7，半径 3 时只有 6，半径 2 时无解。 | 取平面直角坐标距离公式为前提。这是对手工作图的独立检查。 |
| Applied | responseBounds biberBounds possibleScores | M05.counter | 对每人三个真假记录构成的任意名单，三题全对人数不超过第二题答对人数，且不小于答对次数减去两倍人数。给定 55、52、46、53 得 41 至 46。逐份构造检验其中所有整数均可取。 | 每人都在同一份名单上，每题每人记一次。不能识别研究中的实际全对人数或作图方式的因果效应。 |
| Mathematics | rulerResolution | M06.reverse | 真实间距四舍五入到整厘米，49.6 和 50.1 都记为 50，但只有后者在 49.8 至 50.2 内。十分之一厘米刻度下记为 50.0 必在容差内，50.01 是通过却不恰为 50 的反例。 | 两个标记离角点的距离精确固定为 30 和 40 厘米。只考虑取整，半格进位。 |
| Mathematics | twoStrips | M06.test | 两条纸条从原点伸到 (6,0) 和 (x,y)。固定第二条长 8，间距平方为 100 当且仅当 x 为零，x 为正时距离更短。 | 平面直角坐标，取长度平方公式。用于核对推理，不以计算代替第三边的外部证据。 |
| Mathematics | compareEstimates | M07.history | 对两个界之间的每个实数，年表中韦达一行的近似值与它的距离不足千万分之一，355/113 高出它超过千万分之二。 | 这只证明条件式。祖冲之上下界来自文献，不能用这次比较反过来证明它们夹住圆周率。 |
| Mathematics | twoCertificates | M09.examples | 把结论缩成前三盏，证明可通过。把第四盏亮当作新条件，证明也可通过。已知前三盏时，四盏全亮恰与第四盏亮等价。 | 四个命题代表本次同一箱灯的四个试验结果。两种条件式都没提供缺的那次记录。另用 fourthLamp 检查两种可能的结局。 |
| Mathematics | lampQuantifier differentQuestions | M09.history | 至少一盏亮，等价于并非每盏都没亮。并非每盏都亮，等价于有灯没亮。全亮或全暗的记录都能区别这两个判断。 | 经典逻辑，在同一次试验的四个明暗状态上读句子。没有从“有”推出“恰好一个”。 |
| Mathematics | cartMiddle cartProgram | M10.start | 两段均为半秒，初末速度为 20 和 10，中间速度为 u。两段路程相加得 (15＋u)/2。走 15 或 16 厘米分别需要 u 为 15 或 17。10 到 20 的速度范围恰好对应 12.5 到 17.5 厘米，给出每个目标的设定法。 | 各段内速度恒定或随时间线性变化，方向不变，取段平均速度乘半秒相加。单位厘米和秒。没有假定真实小车会照此执行。 |
| Mathematics | disjointFares fareTouch | M11.assumptions | 对所有 1 至 20 的整数等候分钟数和任意真实金额，按分钟计费与有等候就收 5 的预测各容差 2，只有 1、19、20 分钟找不到能让两者都合格的金额。18 分钟恰有一个共同合格金额 37.5。 | 十公里基础价 30.5。假定两票除计费等候时长外条件相同。两模型可能都不合格，且估价容差不能推出票面细则。 |
| Mathematics | clockReading finishFamily finishExamples | M14.reply | 原三角形末分钟 380 米，替代行程在九分半读 1875 米，落后 25 米。给定前段与中点速率，末半分钟分两段线性变化。最后 125 米允许以每分钟 300、200 或 100 米到达。 | 只对两段各四分之一分钟、非负速率、按梯形算路程的模型，刻画所有折点与末速配对。排除一个模型仍不等于唯一确定另一条曲线。 |
| Calculus | cornerCheck tankRecovery tankSchedules extraSample tankGauge | learning_path.tank | 从水量求导，从连续流速积分，分别核定 0.1 分钟的增量和第三分钟末的流速。另设三条折线反驳抽查足够。读数误差允许半升，核对能打勾与能判不足的两个条件。 | 只对整分钟之间线性插值的泵核对梯形相加的范围和设计方程。流速单位为升每分钟，读数界是题设。 |
| Applied | splitOnTime onlySplit oneUnitLater transferKeepsTotal | learning_path.s2 | 两人都能如期付款恰需朋友早上至少有 85 且全天收入和期初余额之和至少为 115。85 与 30 只允许先付 80 再付 30。84 与 31 全天不变，中午仍差 1。转账不改变两人合计。 | 以整元计，只按题设的先后顺序付 5、转账、付 100、收款、再转账，合计归还 110。不能透支。没有证明任何人会遵约。 |
| Calculus | equalDistances symmetricButNoRate | M12.cusp | 任意正间隔，左右端点到标记的距离相同，两端的距离差商恒为零。固定过标记的一刻，前后两段的商为负一和正一，距离不可导，带方向的位置两端差商为一。 | 笔直向右、匀速、过标记时刻取零。对称取样的差商为零不能推出导数存在。 |
| Applied | fiveOfTen swapHands equalTotalsCanHideChanges | mental_models.shuffle | 把五圈五叉的十人按号码逐人分配。给旧版挑五人共 252 手，圈数从零到五的手数依次为 1、25、100、100、25、1。任一方领先各占 126 手。若只要求全发同版总数相同，混发可以出现四或六个圈。 | 每人结果固定且不受他人影响，把每一手等可能当成题设，才可由手数换算概率。交换甲乙的例子在总人数相同下改了逐人结果。 |
| Mathematics | polygonLimit | M07.area | 从六边形起逐轮倍增边数。若内周长递增且有四个直径的上界，证明存在有限极限 C，边心距趋近正半径 r，夹在内外面积之间的固定数等于 Cr/2。 | 假定边心距满足勾股关系和两侧的面积不等式。没有从点集构造多边形或定义平面面积。 |
| Mathematics | diskEstimate liuRatios | M07.history M07.area | 半径为正时从面积回算的周径比是圆方面积比的四倍，低估随之传递。验算两种比和 1,000 毫米直径下两种预测与读数的差。 | 以半周长乘半径为前提。没有核定古籍或任何实测误差。 |
| Mathematics | dotSeparation bestDotTime singleDotReading touchingDotReadings | learning_path.shutter | 光点从零时起运动，直线连起曲线的两个端点。差值只在时长一半处达到最大。存在一次能保证分辨的读数，当且仅当误差上界小于时长平方的八分之五。时长 1.2、时刻 0.6、误差 0.9 时，9.3 能同时出现。 | 两个给定函数之一，时刻精确，时长为正，竖直读数误差的绝对值不超过同一非负上界。允许界内任意实数误差，没有给出某台设备的真实精度。 |
| Applied | bookSlipContents bookAlert | C06.repeat | 每个书号在两张纸上出现，分别等价于此前至少见过一次、至少见过两次。逐行都报的条件是此前至少见过一次，每个号只提醒一次的条件是此前恰好见过一次。 | 按原顺序读任意有限表，精确比较字符串，每次先查后记。证明纸上的规则，Python 实现另用样例核对。 |
| Applied | repeatBudget shortestDeskTest | C06.repeat | 每个号出现正数次。总行数等于书号种数加每号多出现的次数之和。三种提醒规则报出的行数两两不同时，至少要有五行。 | 按书号列频数。三种规则分别报每次重复、每个有重复的号各一次、全表第一处重复。五行的具体构造由正文和程序核对。 |
| Applied | headCountFromReplies oneReplyCannotSuffice whichQuestionFirst | faq.alert | 一人来两次以上，其余各来一次。三场时由一次回答定人数，四场时两套问法都够。三个不同人数无法只靠一次二选一答复区分。比较两套问法的总提问次数。 | 分别五和六人次，每场各人至多记一次。各人数可行性和名单与提醒规则的对应另验。比较总次数时使用同一批记录，未假设各种人数等可能。 |
| Applied | exactPass displayedSixty wholeScorePass | faq.rounding | 两份卷子的精确平均分是 60，至少一人及格。若只显示四舍五入后的 60，精确总分可以从 119 到小于 121。两人都得 59.6 是反例。若卷面限整数分，至少一人及格的结论又成立。 | 以十分之一分记录非负分数，每人达到 600 个单位才及格，等权求平均并在最后取整，半分向上。没有验证实际程序。 |
| Applied | sameWholeInputs closestDisplayTest | faq.rounding | 输入 59.4 和 59.5，直接取整显示 59，先把两张分数各自取整再取平均并取整显示 60。任何能区分的输入对至少差 0.1。任意两个整数分的输入都分不出来。 | 只比较文中两种算法，输入精确到 0.1 分，半分向上。允许的程序更多时，单次观察一般不足以确定规则。 |
| Applied | directionOfRounding twoTestLog threeTestLog | faq.rounding | 两张时乙的显示等于甲或比甲多一分。乙显示 59 时原分合计不超过 118.8，甲不可能显示 60。改成三张后两种显示能同时出现，当且仅当逐张取整合计 178 且原分合计至少 178.5，另核两组试样。 | 两套程序输入相同，原分等权、非负且以十分之一分记录，取整一律半分向上。仅在已知两张或三张时，排除两张才可认定三张。记录不能确定每张成绩。 |
| Calculus | carSamples carSlope carVelocity carRetest | learning_path.mathRoute learning_path.curves | 以第 2 秒末为零，在二次位置式上加 k 乘 h(h²−1)。任意实数 k 都给出三次相同读数，中央导数为 20−k。k 取 4、0、−4 时，晚半秒分别到 34.5、36、37.5 厘米。 | h 按秒计，差商只除非零间隔。假定式子描述各时刻的位置。另取一个读数只能区分某些候选式。 |
| Applied | holdBlocksSecond twoDesks | C02.ticket C08.service | 单位是同一地点、机器、日期与时段的一张票。从空票顺序受理两笔有效申请，先到者占票，下一申请不覆盖。 | 假定每次由唯一保管员一次办完。有两个各自生效的副本，或有人未看回执就承诺时，不适用。 |
| Applied | pauseOnMissingEntry staleCancellation safeRebook | C08.service C08.retry | 缺账、未核实的取消和缺号消息都不退票。停用或无账时不能占新票。有效取消后交给另一编号，重到的旧取消不动新票。 | 输入的编号不重复，核实身份和判断申请有效由人负责。未证明消息一定送达、取消后绝不会重新受理过期申请或有人在缺记录时仍会遵守规定。 |
| Applied | transferKeepsOne transferCost | learning_path.craftRoute | 初始至少保留一张，确认有效就意味着南站仍替同一人留票。北站只凭这样的确认才撤票，则换站不会两边落空。南站留好而北站未收到确认可占两张。确认到了却未留票会两张都没了。 | 只看同一次换站的交接，不允许南站擅自放票。没有证明一定能完成换站，也没有推断实际丢信频率。 |
| Applied | serviceWork | learning_path.branch | 逐件处理且需求足够。每单六分钟或四分钟，一小时容量分别为十和十五。辅助版另需十八分钟准备时只能回十单。至少十单才比人工省时。 | 整单数非负，单位耗时固定，没有并发。五单分别要三十和三十八分钟。能答复不保证能借到或完成放映。 |
