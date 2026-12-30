# 一句话能证明到哪里

从[主张表](claims.md)选一行，先读对应的[中英文原文和例题](../reading/README.md)，再把给定条件写成符号。对照 Lean 源文件时，单独查量词、变量范围、单位、端点、近似误差和是否偷换了逆命题。最后拿掉一个假设，再造一例。能否通过核查，与陈述本身是否合乎事实是两项判断。

例如，与两辆车全程同路程相容的走法有很多。只凭最后一分钟也同路程，能不能再断定终点同速？[数学复习](../../src/zh/math/14-comprehensive-self-check.md)给出不同的走法。[Mathematics.lastMinute](real/Mathematics.lean)检查了第二趟的两段位置函数。要继续质疑它，可以查两段在第九分钟是否有位置或速率跳变。把这些都查完，我们仍不知道实际的两辆车怎样走过终点，还得找记录。

| 文件 | 命题数 | 范围 |
|---|---:|---|
| [Reasoning](Reasoning.lean) | 23 | 思想中的推论、反例与范围 |
| [Applied](Applied.lean) | 208 | 积木分层、三角形选片、思想的双轮抽签、社会、人生、创造、自然与导读中的有限模型、算例和反例 |
| [Mathematics](real/Mathematics.lean) | 143 | 数学 1 到 11、综合复习、前沿的一刀剪、思想 3 的回信、社会 3 至 6 和 8、自然 6，包括计数、比例、代数、投影、速度、等候下界、增长率改变后的反例、冰的两种取值、骨牌接触、取餐权重、印刷查错、称量误差、借用排班与两页抽查 |
| [Calculus](real/Calculus.lean) | 66 | 数学 10、12、13、常见问题、测速与水箱项目，端点跳变、差商、导数、夹逼、任意分割取点和微积分基本定理 |

这 440 个具名命题都要在表中恰好出现一次。几行短算式也可能支撑同一处推论。不能拿命题数除以主张条数得到正确率。适用范围、模型选择、史料、因果、价值取舍和读者能否独立完成，仍需分别查证。

[两张照片测速](../../src/zh/learning_path.md#speed-card)把导数和仪表精度放在同一个问题里。stripPair 先用带三次项的式子确定偏差。roundedPair 再把三次项去掉，单独限制舍入误差。shortPairAmbiguous 给出相同的取整记录，samePhotos 和 thirdPhoto 让读者选一个时刻检验两种解释。correctedTime 改变第二次拍摄时刻。这里只证明题设里的推断。

试做[换一块里程表](../../src/zh/learning_path.md#meter-retry)，自己先挑第二个间隔。[wrongInterval 和 changedMeter](real/Calculus.lean)查的是两种算法在什么条件下碰巧给出相同的数。起点固定在 3 秒，表的初值是 0.6 米，两者相等就要求 6h = 0.6。换成 0.2 秒便能揭露问题。至于从差商走到导数，还需检查任意足够小的非零间隔，另见同一文件的 derivativeFromTwoReadings。

## 三张照片和一张票，各缺了哪条条件

先做[小车的三次读数](../../src/zh/learning_path.md#math-trial)。[carSamples 和 carVelocity](real/Calculus.lean)中的 h 是相对第 2 秒末的时间。把一项加在三次都等于零的位置上，差商里仍能留下一项。想让第 2 秒末的速度再慢一厘米每秒，自己选 k，再用纸笔找一个额外读数检验。

再看[两处同时受理](../../src/zh/craft/02-design-and-abstraction.md#one-ticket)和[迟到的取消](../../src/zh/craft/08-tools-and-ai.md#service-team)。[reserveTicket 和 releaseTicket](Applied.lean)跟踪唯一有效票上的申请号。一次承诺有效期间不得再许给第二人，核实取消后可以再借。把编号重复使用，旧取消就可能误伤新预约。

换到[两处各有一本账](../../src/zh/learning_path.md#craft-trial)，北站无法直接读南站的票。transferKeepsOne 需要南站发出确认后一直留票。删掉这一条，transferCost 的末例会让两站都没票。遇到丢信时保证至少留一张，代价可能是同时占住两张。光有这个保证，推不出交接一定能结束。

## 屏幕上的 60 改变了哪一句话

先读[校报第二稿](../../src/zh/faq.md#rounded-mean)或[英文题](../../src/en/faq.md#rounded-mean)。两张卷面等权。把每张成绩乘 10 写成整数，记作 a、b。比如 59.4 分就写 594。精确平均分是两数之和除以 20。正好半分要往上进，因此把总数先加 10，再除以 20 舍去余数，就是 [paperDisplay](Applied.lean) 的算法。逐张先取整时，每个数先加 5，再除以 10 舍去余数，变成两个整数分。求平均时把和加 1 再除以 2 舍去余数，得到 paperEarly。

让屏幕显示 60，第一个算法需要加 10 后的数至少是 60 × 20＝1,200，又不到 61 × 20＝1,220。减掉 10，就得到 1,190 到 1,209。精确总分最少 119，最多 120.9。两张卷面各 59.6 和两张各 60 都在里面。改成整数分，两个没过线的人最多合计 118，连 119 也到不了。

把 59.4 和 59.5 当试样。若先把平均分 59.45 取到十分位，再取整数，答案也会变。这是第三种算法。只用一次显示辨认程序的结论，要保留题中只可能有两种算法的承诺。Lean 证明不同输入的最小间距和整数分的局限，不替校报确认实际软件或成绩。

### 换成三张卷子，方向还一样吗

按 0、0.1、…、100 的顺序，两张卷子各有 1,001 种可能。用[十进制计算](../../scripts/test_support_evidence.py)检查 1,001 × 1,001＝1,002,001 对有顺序的输入。乙与甲相同的有 726,501 对，乙大一分的有 275,500 对。交换两张不同的卷子会再算一次。这是列举可能的输入，没有给成绩分布，不能据此推算真实学生中出现差异的概率。

为什么没有一对让乙更小？乙先对每张卷子取整。让两个整数取平均，结果只可能是整数或正好带半分。逐张取整前，每张比相应整数最多少 0.5，最多多 0.4，平均也在这个范围内。

- 两个整数的平均数恰是整数时，原平均数最低比它少半分，恰好进回来，最高又不到进一的地方。甲和乙相同。
- 平均数带半分时，乙向上取整。原平均数可能低到下面那个整数，却够不到上面那个整数。甲只可能与乙相同或低一分。

三张就能遇到三分之一。逐张取整后合计 178，平均 59 又三分之一，乙显示 59。原分合计达到 178.5，甲就可能显示 60。逐张取整后合计只到 177 时，加上三张最多被舍掉的 1.2 也只能回到 178.2。逐张取整后合计到了 179，乙自己就会进到 60。核对 [threeTestLog](Applied.lean) 时，同时检查为什么必须是 178，以及能否确定每张原分。

## 两种平均数相同，能倒推出每人出了多少吗

先做[路灯账](../../src/zh/society/03-market-failures.md#two-ratios)。正的两笔回报分别记作 p 和 q，承诺额为 a 和 b。把每个人的比例加起来除以二，再减去合钱后的比例。把差乘以两倍的总回报，整理后得到 (q − p) × (a/p − b/q)。差为零时，要么两人回报相同，要么两人承诺的比例相同。拿 3 元和 2.4 元两笔承诺先试，回报先选 2 元与 4 元，再换成都为 3 元。[weightingTie](real/Mathematics.lean) 检查了两个方向。

若要反驳“三个人也如此”，先画一列 1、0、1，另一列每格写三分之二。这两列按人算已经相同。要让合钱后的比例也一样，把三人的回报暂记成 p、q、r。第一列的总额为 p + r，第二列为 2 × (p + q + r) ÷ 3。两边相等，乘三、减去两份 p 和两份 r，剩 p + r = 2q。这给出一种自己出题的办法。先写两个不同的正数，取它们的平均数填在中间。写 6 和 12，填 9，再让同伴试着从两个结果猜回明细。

## 一把放大镜怎样借给几组人

在[林地观察站](../../src/zh/learning_path.md#field-desk)把每笔借用画成一条线。线头是借走的时刻，空心的线尾是重新能借的时刻。先忽略倍数。若同时只用两把，一定能找出安排吗？试把按开始时刻排好的最后一笔遮住。剩下的排完后，揭开这最后一笔。凡是早先借走、会跟它争用同一把的，必定在它开借那一刻还没腾出来。如果两把都占着，连同这最后一笔就会同时有三笔。这和已知的上限冲突。

[lenses](real/Mathematics.lean)把“遮掉一笔”反复用到空表，还检查了反方向。同一时刻在用的每一组都要拿一把不同的镜。开头相同可以任选先后，恰好到线尾时已可再借。[deskAlternates](Applied.lean)改成两种指定倍数，逐对检查五组的十种配对。也试试检查六分钟。第一处等候就能检验便条上写的是不是最宽的时限。

## 改一个字，结论还成立吗

拿[四张计时条](../../src/zh/math/02-statistics-judgment.md#lunch-log)另试第九分钟。已经交条的四人合计等了 12 分钟，另八人每人至少等了 9 分钟。合起来至少是 12 + 8 × 9 = 84 分钟。十二人的平均数一定**超过**七分钟吗？

- 允许恰好在第九分钟取餐，八人可以同时拿到饭，均值恰为七。只知道“至少”，不能保证“超过”。
- 如果每个人都要再等一会儿，哪怕各自多等的时间不同，合计也严格大于 84，均值就严格大于七。

在[实数证明](real/Mathematics.lean)里，`lunchGuarantee` 和 `lunchStrict` 分开写这两个条件。读者可以自己换一个截稿时间和目标平均数，先求保证，再试着造反例。现实里秒表只显示整分钟时还得问清舍入方式。证明没有补回看不见的零头。

## 反例到底在哪个范围内有用

- [重定分数线](../../src/zh/math/02-statistics-judgment.md)。拿掉两组都有的 50、50、95，甲剩 65、65、95，乙剩 55、85、85。分数线正好是 65 时，两个 65 都过。线挪到 65 与 85 之间，甲有两人没过，乙只有一人。恰到 85 时也是这样。再往上一点，乙的两个 85 都过不了。`scoreReversal` 用完整的六人记录对任意实数分数线核对这个范围。
- [骨牌够得着吗](../../src/zh/nature/06-networks-and-contagion.md)。从原来的前下角出发，往上走 u，往后走 v。把原来朝上的单位箭头转到 (s,c)，原来朝后的箭头就转到 (−c,s)。这个点现在向右伸出 us − vc，离地 uc + vs。直到牌躺平，s 不超过 1，v 和 c 都非负，所以 us − vc 不超过 u，更不会超过牌高。转动过程中哪个点会最先碰到下一块？[四个命题](real/Mathematics.lean)分别核对最大范围、躺平时整条顶边的位置、对角线反例与哪些净空隙允许接触。先看[受力边界](../network-evidence.md)，别把接触直接写成撞倒。

## 本地复算

从仓库根目录运行。普通离线检查只核对编号、文件和上次记录的摘要，不联网，不启动 Lean。单独提供 Lean 4.24.0 时只运行依赖标准库的两个文件，其余明确列作跳过。

```sh
python3 scripts/check_proofs.py
python3 scripts/check_proofs.py --lean /path/to/lean-4.24.0/bin/lean
```

完整复算需要 [Lean 官方工具链](https://github.com/leanprover/lean4/releases/tag/v4.24.0)和 [Mathlib v4.24.0](https://github.com/leanprover-community/mathlib4/tree/f897ebcf72cd16f89ab4577d0c826cd14afaafc7)。按[社区安装说明](https://leanprover-community.github.io/install/project.html)准备好 Lean 和同目录的 Lake。首次取依赖需要网络和磁盘空间。下面示例假定该版本的工具已在 PATH 中，勿将依赖放在读者页面目录。

```sh
lean_bin="$(lean --print-prefix)/bin/lean"
mathlib="$(mktemp -d)/mathlib4"
git clone --depth 1 --branch v4.24.0 https://github.com/leanprover-community/mathlib4.git "$mathlib"
modules="$(awk '/^import Mathlib\./ {gsub(/\./, "/", $2); print $2 ".lean"}' review/proofs/real/*.lean | sort -u)"
printf '%s\n' "$modules" | (cd "$mathlib" && xargs lake exe cache get)
python3 scripts/check_proofs.py --lean "$lean_bin" --mathlib "$mathlib"
```

2026-12-30 在本地复算了表中全部命题，逐条核对 `#print axioms`。脚本把警告当成错误，允许使用 [Lean 说明的基础公理](https://lean-lang.org/doc/reference/latest/Axioms/) `propext`、`Classical.choice` 和 `Quot.sound`，不接受额外公理、未完成证明和缺失的公理报告。可信范围和其他复核方法见 [Validating Proofs](https://lean-lang.org/doc/reference/latest/ValidatingProofs/)。这里依赖所用的编译器、库和本地环境，没有用第二个内核交叉验证。

调整证明或主张表时先重新核读对应段落。完整命令加 `--record`，在指定 Mathlib 提交、已跟踪文件无改动且全部通过时才更新 [replay.json](replay.json)。这个文件帮助发现编辑后忘记复算的情况，不能代替重新运行。不要用这个脚本运行不受信任的程序。

先折好[四本纸书](../../src/zh/learning_path.md#desk-questions)，自己把卡做出来。再让人遮住书号，只拿勾选找回原书。把相同勾选的两行圈起来，看看 [sameViewForcesError](Applied.lean) 为什么不需要知道查表人的算法。再看 [bookQuestions](real/Mathematics.lean) 中两个方向各管哪件事。数出记录有多少种能否定太小的方案，少不了实际给每册不同的填法。最后用 [blankBox 和 twelveDifferent](Applied.lean) 对照漏勾、改成十二册后的两次试填。

[一份论文，两张便条](../../src/zh/philosophy/frontier.md#count-again)有意先让读者按表还原，再查正文。[整百分数复算](Applied.lean)用非负整数除法取商，等价于给百分数加二分之一再取整数部分。先核分母都是正数。这个例子里，形式推导能找出两处资料在同一口径下的不一致，不能代替任何观察记录。
