# 118 章主稿 · 知识深度复核

日常正文修订只进入根目录 `src/`。原稿用于比读，发现旧知识错误时在候选稿纠正并记录依据。详见[版本定位](review/math-context.md)。本地稿仅供评审。进入[中文导言](src/zh/introduction.md)或[英文导言](src/en/introduction.md)。[两份旧稿](old/README.md)分开保存。公开站为中文数学 14 章，根目录登记试读版为 108 章双语书稿。M1 试题、评分和试读版本均未修改。

## 打开本书

打开[双语首页](http://127.0.0.1:3000/)，先替校刊审一句话。下面四行可分别从印花、水箱、骨牌和插图开始。用语言菜单切换，若两版在同一页有同一个题目标记，会留在题面。答题前不用翻到页末找解法。

已构建时，在仓库根目录运行 `python3 -m http.server 3000 --bind 127.0.0.1 --directory book`。打开[中文](http://127.0.0.1:3000/zh/introduction.html#one-card)或[English](http://127.0.0.1:3000/en/introduction.html#one-card)。如果还没有 `book`，先[构建并检查](#本地复现)。静态预览只读取构建结果。改稿后要重新构建。比读页、单独的题纸与答案保留在本机 `candidate/build` 目录。

## 先看全书的六条路径

[按问题读](src/zh/learning_path.md)或看[六个领域的逐章复核](review/domains.md)。前者把问题放在解法前面，后者给编辑查本章为什么选这个模型、换一个条件会怎样、什么时候值得改用另一种方法。中英文各有 53 个教学章、6 个末章、6 个前沿页和 9 个支持页。验证材料和答案不进入发布目录。

手边有两个接单的人，先试[一台机器，两个柜台](src/zh/craft/02-design-and-abstraction.md#one-ticket)。再决定[哪些事交给 AI](src/zh/craft/08-tools-and-ai.md#service-team)。换到[两站](src/zh/learning_path.md#craft-trial)，第一套规则还能保护来借机器的人吗？把办理办法交给下一班，看他们能否独立处理一次旧消息。

## 不看答案，先从这里试

想动手写个小工具，试试[给还书桌查重](src/zh/craft/06-quality-and-taste.md#repeat-rows)。先用两张纸代替电脑。换一条要求，你能不能编一份记录，让三种程序交出三种答案？[验收笔记](review/craft-review.md#repeat-rows)也列出了程序和纸笔推理分别查到了哪一步。

愿意先做一件东西，可以试[校刊交稿](src/zh/learning_path.md#picture-desk)。把[接手人图卡](src/zh/learning_path.md#picture-files)和一张手写纸条交给同伴。先记他拿了哪份、在哪里停下，再改纸条。用[双语练习纸](review/magazine.html)时单面打印，中文第 1 到 4 页，英文第 5 到 8 页。每组第 1 页剪下纸条，只把它和第 2 页交给同伴。第 4 页轮到你画两幅意思不同的图。没请人用过，就把试用结果留空。

从[六条路径](src/zh/learning_path.md)选一条。想试精力分配、做笔记和写作怎样影响同一件作品，就从[交一幅插画](src/zh/learning_path.md#craft-day)或[英文任务](src/en/learning_path.md#craft-day)开始。先写交稿条，再挑最没把握的一问，跟着链接换题。返回原页时，写明改了哪句话、准备让谁试、什么结果会让你改回去。

校报第二次送审时，先看[屏幕上的平均分](src/zh/faq.md#rounded-mean)，只给程序员写一个问题。看过回信，再设计一对模拟分数测试新程序。交出试样后，才看[两套算法和第三种可能](review/proofs/README.md#屏幕上的-60-改变了哪一句话)。

若读到导数卡住，可以单面打印[水箱值班练习](review/tank-shift.html)，中文第 1 到 5 页，英文第 6 到 10 页。留着第一张的原始记录，算到不会的地方才打开[中文提示](src/zh/learning_path.md#tank-shift)或[英文提示](src/en/learning_path.md#tank-shift)。第 2 张请分开评价答案和推导，第 4 张要把检查单交给同伴独自使用。第 5 张给出目标水量，由你设计调速方案。核对时见[解法和常见卡点](review/math-evidence.md#给水箱值一班)。

想先动手，可以单面打印[合上书，动手试](review/math-paper.html)。中文第 1 到 4 页，英文第 5 到 8 页。只用纸笔，选一张独立完成，记下在哪一步需要帮助。纸尺那页可多印一张，让同伴只看你的说明补刻度。四道练习都可见，不能用作陌生题。做完再看[核对办法](review/math-evidence.md#四张纸上的记录能说明什么)。

| 想检查的能力 | 试读入口 | 合上书时应留下什么 |
|---|---|---|
| 重新发现 | [印花摊只剩一张卡](src/zh/introduction.md#one-card) | 自己选的试样、预测和一条尚不能裁定的记录 |
| 独立推导 | [导数](src/zh/math/12-calculus-rates.md)和[积分](src/zh/math/13-calculus-accumulation.md) | 能从具体数字写到一般式，说明哪一步不能直接代零、哪个误差能压小 |
| 求证并改口 | [橱窗纸边](src/zh/independent_capability.md#paper-trial) | 打开建议前的答案、一对符合已知材料却会给出不同结果的规则，以及能区分它们的新观察 |
| 做出别人能用的东西 | [还书与捐书的交班任务](src/zh/learning_path.md#craft-desk)、[交换用途](src/zh/learning_path.md#desk-swap)和[两道题的纸卡](src/zh/learning_path.md#desk-questions) | 初稿、别人独自使用时第一处停顿、修改和重试记录 |
| 写稿和交班 | [留给校刊的稿子](src/zh/learning_path.md#fact-desk) | 标题、两句话、一个能重算的数、同伴的重算记录和改稿。无人复核时留下待查标记 |
| 换到陌生情境 | [摄影任务](src/zh/faq.md#photo-shift) | 先交自己的方案。再开提示、查建议、改条件，最后让别人照图试一轮 |

### 试一次反推

[导言的均分](src/zh/introduction.md#mean-line)能高到让一个人都不可能退步吗？先弄清“没退步”和“涨分”的区别。算出界线后，出一道三人题，把反例放在另一张纸上。再换成[四次浏览](src/zh/society/frontier.md#four-views)，用同样四个点画出不同的浏览过程。查 [Lean 中的条件](review/proofs/claims.md)时留意计数单位。

[两版说明书](src/zh/world_logic.md#从内核重新发明细节)的结果分开看、合起来看正好相反。试做[最小的一副牌](src/zh/learning_path.md#small-deck)，用同一批人的[两栏记录](src/zh/mental_models.md#one-try)检验改用新版究竟会怎样。同伴能分清哪些是观察，哪些是你用铅笔补的吗？[复算与出处](review/kernel-paths.md#同一副牌里的三个问题)留到最后。

试把[抛硬币的四格表](src/zh/glossary.md#coin-table)排成尽量少的段。纸上能排成的样子，怎样跟[文件里实际记录的分组](review/notices.md#把抛掷逐行重算)区分？再给[四百年的日历](src/zh/glossary.md#leap-day)设计两种规则，让总天数相同，有一年的二月却不同。

### 陪校刊编辑核对原表

先遮住图，用[校刊成绩单](src/zh/math/frontier.md#geometry-sheet)造出两个都符合论文总数的结果。再读[原图和逐题抄表](review/frontier-questions.md#一道原题占几个格子)。你能让同伴只凭一个额外的数，判出有几道原题全部通过吗？

[两张名单](src/zh/philosophy/frontier.md#same-290)都从同一批记录里选出 290 人。你能证明他们至少有多少人相同吗？再用[公开数据的交叉表](review/philosophy-context.md#重算一张交叉表)核对到底重合了多少人。

给下一班同学做张[清样表](src/zh/craft/frontier.md#proof-calendar)。试试同日重记和多算一天，能不能分别查出来。再看[研究中同一项要求的几种写法](review/frontier-questions.md#同一张表能判出几个结果)，哪一种能用你的表查清？

用[一刀剪](src/zh/math/frontier.md#one-cut)试试自己能否从一个成功例子找到必需条件，再换一个角检查证明。想核对学习研究，先在[两张成绩单](src/zh/math/frontier.md#two-sheets)中选分母，再看[原表与推导](review/frontier-questions.md#两张成绩单和三种分母)。

在[校刊练习](src/zh/nature/frontier.md#stripe-check)用三年计数画图，再看一份数字能从原表查到的模拟 AI 来稿。两图不符时，[复查附表与原算法](review/nature-recheck.md#哪一个数能画进图里)。

分步都有人做对，多少人能一次做完？先查[黑毛蚁的两处岔路](src/zh/nature/frontier.md#both-forks)，再把自己的两项成绩按同一次尝试记在一起。[公开记录与复算](review/nature-recheck.md#两次转弯要怎样记)只给出了这个例子的答案。

两种算法都叫平均，能得出相反的判断吗？先拿[两个人的路灯账](src/zh/society/03-market-failures.md#two-ratios)各算一次，试着只改两人之间的分摊，让两个结果重新一致。再读论文表 2 的 A 列。只给同行两笔合计数，他能重算哪一项？

想试自己能否识别 AI 稿件里的错引，先给[校刊](src/zh/craft/frontier.md#edit-desk)写两句话，再打开来稿，最后再看编辑的核对过程。[核对研究](review/frontier-questions.md#一份校刊稿里有几种比较)时要找准人、工具、比较组、评分项和时点。

试试自己决定下一次测什么。两套规则都能解释一部分数据，[只够再摆一排骨牌](src/zh/nature/frontier.md#choose-gap)，测哪一排更能分清两种预测？换到[校刊](src/zh/philosophy/frontier.md#first-news)，拿到新材料后，把过不了关的解释划掉，试着只改一个日期让它重新成为可能。

用一张纸重画[传信记录](src/zh/learning_path.md#chain-table)，数出每封经过的中间人。实际走过的路线有没有近路？让同伴试试你的三问卡，再加一个熟人。最后再看[复算与反例](review/nature-recheck.md#一条记录换三个问题)。

### 换一个场景再做

读完二次函数，试试[只截一帧](src/zh/learning_path.md#one-frame)。先选时间，给看不见动画的人留张便条。换台仪器，看同一个读数会不会让你改判。最后把动画延长，自己出题，保留能难住对方的那条记录。

先到[圆](src/zh/math/07-circles.md#liu-ratios)补回两个分母，追查 62.8 是从哪儿算来的。再到[校刊书架](src/zh/glossary.md#journal-shelf)试着只改看不见的清单，让判断反过来。最后用[十张纸牌](src/zh/mental_models.md#shuffle-ten)亲手重做一次抽签，写清楚什么条件下还能这样重抽。

也可以连做三个任务。先用[三次读数](src/zh/faq.md#same-three-readings)试着驳倒自己的答案。再写一张[排队规则](src/zh/learning_path.md#queue-board)，把显示牌交给同伴操作。最后到[林地观察站](src/zh/learning_path.md#field-desk)自己选一个值得查的问题，留下明天能复查的记录。

从[食堂队伍](src/zh/world_logic.md#最小内核五个不变量与一个成长循环)开始，写出两种说得通的经过。自己画一行[交班记录](src/zh/learning_path.md#lunch-shift)，再去拿[四张计时条](src/zh/math/02-statistics-judgment.md#lunch-log)。验收时请接手人分别处理两次截稿的情形。

### 拿掉章名再试

在本地构建后打开[首题](build/first-zh.html)，随意选一个号。先在白纸上写第一步和你拿不准的地方，再打开[核对页](build/keys-zh.html)的同号第一栏。隔几天用[换条件题](build/retry-zh.html)的同号另做一遍，最后再开第二栏。英文也有[首题](build/first-en.html)、[换条件题](build/retry-en.html)和[核对页](build/keys-en.html)。两种语言同号是同一题，换语言重做要记为见过。

想专门查微积分，选第 51 题。题面只保留水箱问题，先不显示前两道引导题。还可以[换一块里程表](src/zh/learning_path.md#meter-retry)，看看两人第一次算出同一个数后，读者会怎样另选间隔验证。用两张照片[做一张测速卡](src/zh/learning_path.md#speed-card)，带着自己写的保证交给下一位值班员。再改一张照片的时刻，看他会不会撤回保证。第 55 题换条件后，你还能反过来问，同一张图究竟能说明物体有多大？

想出一道自己的题，可以从[门口的指路牌](src/zh/learning_path.md#掌握标准与补课方式)开始，用[中文项目表](src/zh/independent_capability.md#项目表)或[英文项目表](src/en/independent_capability.md#project-sheet)留第一稿。两种表都可以单独打印。打印时只给接手人作品，自己收好预测与解答。几天后换一件事，另取白纸重做，记录第一次需要提示的地方。

在构建后的章节可选“读到思考题时遮住下文”。先保留第一次答案，包括没想出来的那一步，再逐题继续。见过提示、练过同题或无人接手，都要照实注明。表中案例已暴露，不能再拿来测试陌生迁移。

## 两稿各留了什么

双语首页在 74 对正文页之外，单独核对。原首页两套目录的 30 个去向、选择路径、自测、补读、记录和离线读法仍在。把重复的“每篇都短”换成了可以直接试的问题，给英文读者补齐读法。正文的逐块计数不含这个公共入口。

看两种语言能否独立推到同一结论，在[三稿比读](build/comparison.html)中选现稿页面和“现稿整页”，打开核证记录，勾选“逐步对照英文”或“逐步对照中文”。可从社会第 8 章的单利、复利开始。先看换顺序复算的两句，再看何时改变计息方式。能对上位置仍需逐句审义。

原稿给出历史缘由、推理、旧例和误区。早期候选稿常把同一问题换条件再问，要求挑出不成立的解释、说明该找什么证据，并让别人试用作品。逐页查[取舍实例](review/continuity.md)，逐组查[原文和去向](review/reading/README.md)。构建后用[三稿比读](build/comparison.html)在三份书稿间反查。想查旧题与旧解，打开[原稿逐段比读](build/passages.html)，选“原稿问题与发现成对查”。输入 `OC02.clue` 就能同时看到上周读过的文章和读书会笔记。原稿 6,329 块和早期候选稿 10,906 块都有比读位置，融合稿 16,015 块按两种语言分别定位。主张能否成立和学生能否独立使用，得另查证据。

比读时要分开正文和标记。原稿有 1,564 块按所在小节保留，4,286 块有改写记录，另有 479 块排版与折叠标记。早期候选稿有 3,458 块能在对应小节找到同文，4,291 块有[改动说明](review/early-changes.tsv)，3,157 块是标题或折叠入口。比如早期学习路径第 33 块把微积分分成读图、计算和推导。现在可以拿[两张照片](src/zh/learning_path.md#speed-card)试一遍，换一个拍照时刻，再检查自己敢不敢签同一份保证。

每种语言另有 64 处[章节延伸阅读](review/further.json)和 6 处前沿阅读提示。带着问题翻查，先看链接提供的是全文、摘要还是目录。它们和正文的查证题分开计数，详见[版本核对](review/workflow.md#从一条阅读建议查到原书)。

[118 份分语言复演](review/attempts.md)记录两次作答和可能的卡点。[726 项来源记录](review/sources.json)把两种语言的主张与限制连到资料。可以先试[按路径复算](review/workflow.md#查证题能否自己复算)。例如[数传球实验](src/zh/philosophy/frontier.md#count-again)的总比例对得上，表中两类事件与正文的分组比例却有出入。[先自己核一遍](review/philosophy-context.md)。还有一次能查到原始计分的[乒乓球训练](src/zh/life/frontier.md#score-sheet)，可以[从分项重算](review/table-tennis.md)。[OpenStax 复算和反例](review/openstax.md)列出 101 个位置可自行核对的步骤。[勘误与相反证据](review/notices.md)记录了哪些数字要重算，以及同一份数据怎样回答两个不同的问题。[440 个形式命题](review/proofs/README.md)检查选出的推论及反例。要追问每个模型为什么适用，可先做[中文题](review/questions.md)或[英文题](review/questions-en.md)，再看[改变条件后的检验](review/model-trials.md)。

<details><summary>按专题查证据与修订记录</summary>

[第二题复核表](review/checks.md) · [外部来源记录](review/sources.json) · [九组心理学题的复演](review/psychology.md) · [六条路径的前沿复查](review/frontier-questions.md) · [自然篇原稿比读](review/nature-context.md) · [思想篇原稿比读](review/philosophy-context.md) · [数学比读与微积分](review/math-context.md) · [创造篇背景与原稿八章](review/craft-context.md) · [全书五类正文差异](review/context-diff.md) · [社会前沿](review/society-frontier.md) · [跨页练习与内核导航](review/cross-references.md) · [时序网络与形式证明](review/frontier-proof.md) · [金融周期与媒介史](review/society-recheck.md) · [自然领域复核](review/nature-recheck.md) · [术语归属与增长推导](review/attribution-evidence.md) · [复盘与交接](review/reflection-evidence.md) · [冰山模型](review/iceberg-evidence.md) · [创造综合复习](review/craft-review.md) · [精力管理、领导力、注意力与习惯](review/energy-leadership.md) · [分工、交接与诚实](review/coordination-privacy.md) · [精力、笔记和写作](review/craft-learning.md) · [思想综合复习](review/philosophy-review.md) · [公平与科学推理](review/fairness-evidence.md) · [练习、迁移和控制](review/practice-evidence.md) · [判断与客观性](review/judgment-evidence.md) · [演化、传播和综合复习](review/evolution-review.md) · [网络、地图与骨牌传播](review/network-evidence.md) · [反馈与群体行为](review/collective-evidence.md) · [信息传播与独立证据](review/media-evidence.md) · [货币与金融周期](review/money-evidence.md) · [动机与反馈](review/motivation-evidence.md) · [记忆与迁移](review/memory-evidence.md) · [开放教材与补充文献核对](review/open-texts.md) · [数学复核](review/math-evidence.md) · [其余五条路径](review/applications.md) · [审核流程](review/workflow.md)

</details>

### 一个旧章拆开后，怎样连起来练？

原稿思想 04 把“知道怎么做”和“能做出来”放在一起。先在[打结](src/zh/philosophy/05-knowledge-and-expertise.md#换一只手还能打好这个结吗)处分开检验，再到[换教室的通知](src/zh/craft/04-writing-and-communication.md#一张通知改了三遍下一张还会写吗)，给没见过原稿的人试读。最后到[撤去提示](src/zh/philosophy/09-comprehensive-review.md#一张能让双方改口的结果表)，检查一个人是否会主动找遗漏的证据。捆报纸时同伴改用皮筋，你要看什么才知道他是否还会打那个结？先写下猜测，再看[原稿这些例子各去了哪里](review/reading/philosophy.md)。

### 同一个答案，能说清凭什么吗？

- [增长规则](src/zh/math/03-exponential-growth.md#指数增长每次乘同一个倍数)里把“固定”划掉。先试着造一个永远落后的例子。再添一条容易检查的条件，能保证追回差距吗？
- [会面记录](src/zh/nature/frontier.md#网络科学的下一个突破在哪里)的总和是八。先不看说明，沿线逐一记数。把一个人记错，总数会变吗？会把消息先交给谁？

- [骑车的两段路](src/zh/math/12-calculus-rates.md)都用了 0.1 秒，读数该相减还是照抄？先画两个起点，再换成匀速骑车，看看错误的算法在哪种情况下也会碰巧算对。
- [同一个办法投了三次](src/zh/society/05-institutions-and-cooperation.md)，把报表里的三行并成一行，分数就会变吗？让第二个人也独立想到这个办法，再试一次规则。
- [把摘要与原文并排读](review/nature-recheck.md#用原文校正摘要)。先在蚁群记录里圈出两个不同的时间，再翻[桦尺蛾表 2 的复算](review/nature-recheck.md#n04-蛾不见了观察者看到了什么)，检查每个百分数的分母。两例都可以追到原文。

## 为什么迁移时会丢内容

旧章按主题成组，新版按读者需要做出的判断拆分。迁移初稿优先留下主案例，按旧页指定新页，漏掉了独立的第二条推理链。例如会计算复利不能推出读者会区分名义回报与购买力。原来把骨牌送到能量章，也让读者找不到实际放在网络章的转动力矩推导。

新版能让同一现象接受不同检验。社会篇查三条消息是否同源，自然篇画传播路线，思想篇追问还缺什么证据。代价是读者需要自己把分散的步骤重新接起来。用[三道跨领域任务](review/transfer.md)检查这一步，保留第一次判断、反例、修订和能交给别人试用的作品。只有在无章名、无工具、延时换题时仍能独立完成，才有对应的读者证据。

## 先沿用原稿，再修具体问题

[数学章末](review/math-context.md#核对数学章末的问题和答案)每种语言保留 55 道编号题和 13 道换条件题，另有重试。编号题中 45 道沿用原题，10 道补充条件或调整问法。

其余五条路径的[40 组旧章自测](review/practice-transfer.md)已接到学习路径的五个非数学进度清单。每种语言有 129 道基础题和 40 道换题，展开题目后仍可隐藏答案。加上数学的 55 道基础题和 13 道换题，每种语言共 184 道基础题和 53 道换题。其中一道社会题原来没有编号。比如迟到二十分钟，找钥匙花了十分钟，剩下的时间需要另查。M1 试题和评分未动。

[40 组实例](review/worked-transfer.md)中有 36 组补入双语正文，4 组沿用候选稿已有例子。水池例从每分钟净流量推到存量，书摊例比较还债和付运费。核对的是每组主要例子。逐段定位得到 1,564 块原样保留的正文、4,286 块有改写说明的正文和 479 个排版标记。要看原题需要的条件和关键步骤能否一起找回，见[比读方法和范围](review/workflow.md)。

[128 组双语案例](review/reused.json)覆盖原稿 54 对章节，共登记 759 个可在指定小节逐字找回的原文块，包括此前已经在候选稿中的数学推导。先从原稿找到完整场景和推理，再接上候选稿已有的补充。构建后可在本地打开 `build/passages.html`，筛选“登记直接沿用”。再选“核对改写缘由”，按[登记的 4,286 处改写](review/rewritten.tsv)比读。其中 57 处是早先的修正与重新设问，173 处是后来补记的思考题和发现，138 处对应导言、复习表、推导与实例。另有 258 处涉及自测，分别来自[数学章末](review/math-context.md#核对数学章末的问题和答案)的 74 段和[另五条路径](review/practice-transfer.md)的 184 段。另有 3,660 处按原文追查旧例的条件、来历、反例和解释，记录取舍。这里按原文块计，不能据此推算改了多少题。此页含答案，放在书外。

[56 条原稿误区](review/misconceptions.md)按读者能检验的情形接回两种语言。旧实践路径的每章三条合在同一个情境里。比如一周里能开始练习的次数变多，按机会算的开始比例却可能下降。积分章把旧稿按件计价的问题接回连续布料例子。四件加工费相加得 38 元，四米布的连续成本增加 32 元。每米的末端速率比该米的平均速率高 1.5 元每米，正好解释 6 元的差额。

T335 先组装，T336 查目录、旧网址和答案泄露。原来的验收能确认读者点得进新章，却没要求在落点重做旧例题。按模型合并旧章时，只留下主案例也能过关。新版非数学篇的初稿估时从中文 305 分钟降到 125 分钟，英文从 342 分钟降到 113 分钟。这提示要回读，不能换算成知识损失比例。

FR-041 要逐项核对。比如水槽题即使能算水量，也可能缺少正、负反馈的对照。考试复盘则要保留空题情境，纠正“没答就说明没理解”的推断。见[自然](review/nature-context.md)、[社会与人生](review/social-life-context.md)和[检查范围](review/workflow.md)。独立复核另见 T346 和 T350。

## 遮住答案后能否重建

59 对章节均有独立折叠的第二题。先只打开[中文题面](review/retry-zh.md)或[英文题面](review/retry-en.md)，次序相同，隐藏章名。写清第一步、目前的证据和能改变结论的条件，再看[中文核对](review/answers-zh.md)或[英文核对](review/answers-en.md)。已读过正文的读者可能见过题目，不用于未见题研究。

[历史、研究与旧练习对照](review/history.md)列出旧版 40 个非数学章节的取舍。题目和答案分开只能提供独立练习机会，不能用来判断读者是否真的完成。

## 如何复核

1. 先做[53 道无章名练习](review/questions.md)。不看例题写出第一步。若无法判断，说明哪两种情形都符合记录。
2. 再看[主模型、替代解释与逐题推演](review/models.md)。48 个模型在指定任务中保留，5 项另列为给定规则下的条件推演。评分是编辑对同一对双语内容的判断，不能换算成学习成效。
3. 查看[七种模拟视角、六个复习章和三次跨领域推演](review/transfer.md)。先查通行量，再去除重复报告会两次改变结论。另一个约定范围案例检验能否在没有数值的情形下保留未知。
4. 对照[创造前沿](src/zh/craft/frontier.md)。分别判断有工具时的成品、撤去工具后的表现和陌生人使用作品的情况。

## 修订覆盖

正文长度折算的分钟数只反映阅读量。三栏依次为旧版、迁移初稿和本次修订。旧版非数学每路径八章，后两版九章。时间不含练习，也没有真人计时。

| 路径 | 中文 | English | 本轮增加或修正的关键内容 |
|---|---:|---:|---|
| math | 154 → 154 → 239 | 192 → 192 → 265 | 二次式配方与约束极值、不可导的距离、相同端点不同累积量，另补整数反例 |
| philosophy | 59 → 24 → 106 | 68 → 22 → 108 | 停钟与知识、预报校准、反例、续赛条件与换工作决策 |
| society | 57 → 23 → 105 | 63 → 22 → 107 | 复式记账、计息、比较优势分配、合作困境、现金缺口和同源消息 |
| life | 61 → 25 → 108 | 70 → 21 → 108 | 机会与行为、双环学习、聚焦偏差、备用计划、领导力、精力管理和同意范围 |
| craft | 67 → 27 → 104 | 71 → 27 → 105 | 识别与动作、笔记检索、边界措辞、四组试验、工具复查和交接记录 |
| nature | 61 → 26 → 106 | 70 → 21 → 108 | 反馈方向、融冰热量、林地碳收支、仪器校准、稳定条件与观察分母 |
| 非数学合计 | 305 → 125 → 529 | 342 → 113 → 536 | 45 对新版非数学章节均已扩写 |

## 书目迁移的实际取舍

每种语言原稿有 183 次引文记录。[70 次逐字对应](review/exact-citations.tsv)已定位到指定书目页。[113 次差异](review/citations.tsv)中，22 次保留原有用途，64 次改写，7 次换用其他依据，19 次补回正文，1 次未搬入。[换过出处的 11 项](review/related-editions.md)另列原文行、推理和相反证据。这里计的是引用次数。一项研究可能被多章引用。唯一的 omit 是重复且误署的 Walker 书目。历史细节是否保全须另查正文。检查旧内容时按表中 original 打开原稿，再用 topic 和对应语种标题定位候选稿。

## 还不能据此认定的事项

- 试题在编辑时已知解法。分开题面和答案只支持本地走读。还没有独立盲评、真实读者即时与第七天结果，或 AI 对照组。
- 五个取舍框架不能单靠数据推导价值次序。原始资料按重点问题抽查，尚无全书逐句事实认证。形式化复验限于映射到这一版的命题与前提。
- [原稿小节去向](review/sections.md)记录主题的拆分和合并。82 个旧地址的 1,380 个已知标题均有指定落点。落点存在不能证明整段知识无损，尤其是历史叙事、原始研究、旧题和补救路径。未知片段仍显示主题选择。另按[公开站的标题清单](old/published/inventory.json)核对 294 个书签，其中 [50 处改过标题](review/published-headings.json)。这两套清单有重合，不能把数目相加。
- 本轮接回购买力、杠杆、传播阈值、习惯复利的适用条件和跨时间评价。香农例题从四张签推到不等概率的信息量，使用等可能时的对数度量、分组可加和连续性，未证明度量唯一。旧知识点可在新章合并，有些例题原样保留，有些按新条件复算。
- [评审版本](review/edition.json)记录 59 对正文的 SHA-256。正文改动后按差异复审题面、推论和证据再更新相应指纹。检查器不能判断论证是否正确。

## 本地复现

先停止本仓库的预览进程。从仓库根目录运行本地检查，见[复核步骤和变更记录](review/workflow.md)。

```sh
python3 scripts/harness.py
```

当第二题经过重审并已构建时，在仓库根目录用 `python3 scripts/check_reconstruction.py --write` 更新四份练习文件，然后再运行上述检查。该命令不会批准正文指纹变更。

## 逐章对照

旧主题列给出旧网址的主要入口。另标“分段承接”的条目由[原稿比读记录](review/reading/README.md)反查得到。“新增”表示这一章没有直接登记的原稿论证组，仍可从早期候选稿查到内容。每章的具体例子可从[三稿对照索引](review/continuity.md)查找。每行主模型及竞争解释见[评审表](review/models.md)。

| 路径 | 中文 | English | 旧主题所在章 |
|---|---|---|---|
| math | [概率：从直觉到数数](src/zh/math/01-probability-intuition.md) | [Probability: From Intuition to Counting](src/en/math/01-probability-intuition.md) | [math/01](old/m1/src/zh/math/01-probability-intuition.md) |
| math | [统计：从平均数到判断力](src/zh/math/02-statistics-judgment.md) | [Statistics: From Averages to Judgment](src/en/math/02-statistics-judgment.md) | [math/02](old/m1/src/zh/math/02-statistics-judgment.md) |
| math | [指数增长：为什么直觉会低估变化](src/zh/math/03-exponential-growth.md) | [Exponential Growth: Why Intuition Underestimates Change](src/en/math/03-exponential-growth.md) | [math/03](old/m1/src/zh/math/03-exponential-growth.md) |
| math | [对数：把乘法世界压成加法](src/zh/math/04-logarithms.md) | [Logarithms: Turning Multiplication into Addition](src/en/math/04-logarithms.md) | [math/04](old/m1/src/zh/math/04-logarithms.md) |
| math | [相似：从影子测出塔高](src/zh/math/05-similar-triangles.md) | [Similarity: Measuring a Tower from Its Shadow](src/en/math/05-similar-triangles.md) | [math/05](old/m1/src/zh/math/05-similar-triangles.md) |
| math | [勾股定理：从走对角线说起](src/zh/math/06-pythagorean-theorem.md) | [The Pythagorean Theorem: Starting from the Diagonal](src/en/math/06-pythagorean-theorem.md) | [math/06](old/m1/src/zh/math/06-pythagorean-theorem.md) |
| math | [圆：为什么车轮是圆的](src/zh/math/07-circles.md) | [Circles: Why Wheels Are Round](src/en/math/07-circles.md) | [math/07](old/m1/src/zh/math/07-circles.md) |
| math | [旋转与投影：转着看世界](src/zh/math/08-rotation-projection.md) | [Rotation and Projection: Seeing the World by Turning It](src/en/math/08-rotation-projection.md) | [math/08](old/m1/src/zh/math/08-rotation-projection.md) |
| math | [逻辑与论证：让结论经得起反问](src/zh/math/09-logic-argumentation.md) | [Logic and Argument: Making Conclusions Hold Up to Questions](src/en/math/09-logic-argumentation.md) | [math/09](old/m1/src/zh/math/09-logic-argumentation.md) |
| math | [二次：平方关系的三个面孔](src/zh/math/10-quadratic-families.md) | [Quadratics: Three Faces of Squared Relationships](src/en/math/10-quadratic-families.md) | [math/10](old/m1/src/zh/math/10-quadratic-families.md) |
| math | [函数与建模：把现实装进关系里](src/zh/math/11-functions-modeling.md) | [Functions and Modeling: Putting Reality into Relationships](src/en/math/11-functions-modeling.md) | [math/11](old/m1/src/zh/math/11-functions-modeling.md) |
| math | [微积分（上）：变化率是什么](src/zh/math/12-calculus-rates.md) | [Calculus (Part 1): What Is a Rate of Change?](src/en/math/12-calculus-rates.md) | [math/12](old/m1/src/zh/math/12-calculus-rates.md) |
| math | [微积分（下）：累积与面积](src/zh/math/13-calculus-accumulation.md) | [Calculus (Part 2): Accumulation and Area](src/en/math/13-calculus-accumulation.md) | [math/13](old/m1/src/zh/math/13-calculus-accumulation.md) |
| math | [数学路径综合自测：把世界重新看一遍](src/zh/math/14-comprehensive-self-check.md) | [Math Path Comprehensive Self-Check: Seeing the World Anew](src/en/math/14-comprehensive-self-check.md) | [math/14](old/m1/src/zh/math/14-comprehensive-self-check.md) |
| philosophy | [问题拆解：先把问题问对](src/zh/philosophy/01-problem-framing.md) | [Problem Framing](src/en/philosophy/01-problem-framing.md) | [philosophy/01](old/m1/src/zh/philosophy/01-thinking-frameworks.md) |
| philosophy | [论证与推理：让理由支撑结论](src/zh/philosophy/02-arguments-and-reasoning.md) | [Arguments and Reasoning](src/en/philosophy/02-arguments-and-reasoning.md) | [philosophy/02](old/m1/src/zh/philosophy/02-seek-truth-from-facts.md)、[philosophy/07](old/m1/src/zh/philosophy/07-scientific-method-evidence.md) |
| philosophy | [证据与科学方法：我们怎样知道](src/zh/philosophy/03-evidence-and-science.md) | [Evidence and Science](src/en/philosophy/03-evidence-and-science.md) | [philosophy/02](old/m1/src/zh/philosophy/02-seek-truth-from-facts.md)、[philosophy/07](old/m1/src/zh/philosophy/07-scientific-method-evidence.md) |
| philosophy | [认知偏见：判断的捷径何时会出错](src/zh/philosophy/04-cognitive-biases.md) | [Cognitive Biases](src/en/philosophy/04-cognitive-biases.md) | [philosophy/02](old/m1/src/zh/philosophy/02-seek-truth-from-facts.md)、[philosophy/03](old/m1/src/zh/philosophy/03-cognitive-biases.md) |
| philosophy | [知识、证词与专长](src/zh/philosophy/05-knowledge-and-expertise.md) | [Knowledge and Expertise](src/en/philosophy/05-knowledge-and-expertise.md) | [philosophy/05](old/m1/src/zh/philosophy/05-stoicism-control.md) |
| philosophy | [伦理与价值冲突：怎样面对“应该”](src/zh/philosophy/06-ethics-and-values.md) | [Ethics and Values](src/en/philosophy/06-ethics-and-values.md) | [philosophy/06](old/m1/src/zh/philosophy/06-multi-perspective-thinking.md) |
| philosophy | [不确定性下的决策](src/zh/philosophy/07-decisions-under-uncertainty.md) | [Decisions Under Uncertainty](src/en/philosophy/07-decisions-under-uncertainty.md) | [P07](review/reading/philosophy.md) · 新增 |
| philosophy | [斯多葛与实践智慧](src/zh/philosophy/08-stoicism-and-practical-wisdom.md) | [Stoicism and Practical Wisdom](src/en/philosophy/08-stoicism-and-practical-wisdom.md) | [philosophy/05](old/m1/src/zh/philosophy/05-stoicism-control.md) |
| philosophy | [思想综合复习](src/zh/philosophy/09-comprehensive-review.md) | [Comprehensive Review](src/en/philosophy/09-comprehensive-review.md) | [philosophy/08](old/m1/src/zh/philosophy/08-comprehensive-review.md) |
| society | [稀缺与选择：每个选择都有代价](src/zh/society/01-scarcity-and-choice.md) | [Scarcity and Choice](src/en/society/01-scarcity-and-choice.md) | [S01](review/reading/society.md) · 新增 |
| society | [市场与价格：分散信息如何协调](src/zh/society/02-markets-and-prices.md) | [Markets and Prices](src/en/society/02-markets-and-prices.md) | [S02](review/reading/society.md) · 分段承接 [OS01](old/m1/src/zh/society/01-money-from-where.md) |
| society | [市场失灵：外部性、公共品与公地](src/zh/society/03-market-failures.md) | [Market Failures](src/en/society/03-market-failures.md) | [society/07](old/m1/src/zh/society/07-institutions-and-cooperation.md) |
| society | [分工、贸易与增长](src/zh/society/04-trade-and-growth.md) | [Trade and Growth](src/en/society/04-trade-and-growth.md) | [S04](review/reading/society.md) · 新增 |
| society | [制度变迁与协作](src/zh/society/05-institutions-and-cooperation.md) | [Institutions and Cooperation](src/en/society/05-institutions-and-cooperation.md) | [society/05](old/m1/src/zh/society/05-information-diffusion-history.md)、[society/07](old/m1/src/zh/society/07-institutions-and-cooperation.md)、[society/08](old/m1/src/zh/society/08-comprehensive-review.md) |
| society | [货币、信用与债务](src/zh/society/06-money-credit-and-debt.md) | [Money Credit and Debt](src/en/society/06-money-credit-and-debt.md) | [society/01](old/m1/src/zh/society/01-money-from-where.md)、[society/02](old/m1/src/zh/society/02-debt-and-promises.md)、[society/04](old/m1/src/zh/society/04-double-entry-bookkeeping.md)、[society/08](old/m1/src/zh/society/08-comprehensive-review.md) |
| society | [信息、媒体与网络](src/zh/society/07-information-media-and-networks.md) | [Information Media and Networks](src/en/society/07-information-media-and-networks.md) | [society/05](old/m1/src/zh/society/05-information-diffusion-history.md)、[society/06](old/m1/src/zh/society/06-information-literacy.md)、[society/08](old/m1/src/zh/society/08-comprehensive-review.md)、[nature/04](old/m1/src/zh/nature/04-network-science.md) |
| society | [金融周期：杠杆、繁荣与收缩](src/zh/society/08-financial-cycles.md) | [Financial Cycles](src/en/society/08-financial-cycles.md) | [society/02](old/m1/src/zh/society/02-debt-and-promises.md)、[society/03](old/m1/src/zh/society/03-financial-cycles.md)、[society/08](old/m1/src/zh/society/08-comprehensive-review.md) |
| society | [社会综合复习](src/zh/society/09-comprehensive-review.md) | [Comprehensive Review](src/en/society/09-comprehensive-review.md) | [society/08](old/m1/src/zh/society/08-comprehensive-review.md) |
| life | [自知与校准：知道自己知道什么](src/zh/life/01-self-knowledge-and-calibration.md) | [Self Knowledge and Calibration](src/en/life/01-self-knowledge-and-calibration.md) | [life/03](old/m1/src/zh/life/03-cognitive-breakthrough.md) |
| life | [动机、目标与习惯](src/zh/life/02-motivation-goals-and-habits.md) | [Motivation Goals and Habits](src/en/life/02-motivation-goals-and-habits.md) | [life/03](old/m1/src/zh/life/03-cognitive-breakthrough.md)、[life/08](old/m1/src/zh/life/08-comprehensive-review.md)、[common-sense/07](old/m1/src/zh/common-sense/07-life-systems.md) |
| life | [情绪、压力与韧性](src/zh/life/03-emotions-stress-and-resilience.md) | [Emotions Stress and Resilience](src/en/life/03-emotions-stress-and-resilience.md) | [life/02](old/m1/src/zh/life/02-iceberg-model.md) |
| life | [复盘：从经历中提取知识](src/zh/life/04-learning-from-experience.md) | [Learning From Experience](src/en/life/04-learning-from-experience.md) | [life/04](old/m1/src/zh/life/04-after-action-review.md) |
| life | [毕生发展与关系](src/zh/life/05-relationships-and-communication.md) | [Relationships and Communication](src/en/life/05-relationships-and-communication.md) | [life/05](old/m1/src/zh/life/05-leadership.md)、[common-sense/04](old/m1/src/zh/common-sense/04-collaboration.md) |
| life | [意义、价值与幸福](src/zh/life/06-meaning-values-and-wellbeing.md) | [Meaning Values and Wellbeing](src/en/life/06-meaning-values-and-wellbeing.md) | [life/07](old/m1/src/zh/life/07-happiness-relationships-meaning.md) |
| life | [不确定中的生活策略](src/zh/life/07-life-strategy-under-uncertainty.md) | [Life Strategy Under Uncertainty](src/en/life/07-life-strategy-under-uncertainty.md) | [life/01](old/m1/src/zh/life/01-abz-planning.md)、[common-sense/07](old/m1/src/zh/common-sense/07-life-systems.md) |
| life | [选择与责任](src/zh/life/08-choices-and-responsibility.md) | [Choices and Responsibility](src/en/life/08-choices-and-responsibility.md) | [common-sense/05](old/m1/src/zh/common-sense/05-authenticity.md)、[common-sense/08](old/m1/src/zh/common-sense/08-comprehensive-review.md) |
| life | [人生综合复习](src/zh/life/09-comprehensive-review.md) | [Comprehensive Review](src/en/life/09-comprehensive-review.md) | [life/08](old/m1/src/zh/life/08-comprehensive-review.md)、[common-sense/08](old/m1/src/zh/common-sense/08-comprehensive-review.md) |
| craft | [选择问题](src/zh/craft/01-choosing-problems.md) | [Choosing Problems](src/en/craft/01-choosing-problems.md) | [C01](review/reading/craft.md) · 新增 |
| craft | [设计与抽象](src/zh/craft/02-design-and-abstraction.md) | [Design and Abstraction](src/en/craft/02-design-and-abstraction.md) | [C02](review/reading/craft.md) · 分段承接 [OC03](old/m1/src/zh/common-sense/03-writing-to-think.md) |
| craft | [学习与掌握](src/zh/craft/03-learning-and-mastery.md) | [Learning and Mastery](src/en/craft/03-learning-and-mastery.md) | [philosophy/04](old/m1/src/zh/philosophy/04-mindware.md)、[life/03](old/m1/src/zh/life/03-cognitive-breakthrough.md)、[life/06](old/m1/src/zh/life/06-knowledge-types-and-gaps.md)、[common-sense/01](old/m1/src/zh/common-sense/01-balanced-life.md)、[common-sense/02](old/m1/src/zh/common-sense/02-second-brain.md)、[common-sense/08](old/m1/src/zh/common-sense/08-comprehensive-review.md) |
| craft | [写作与沟通](src/zh/craft/04-writing-and-communication.md) | [Writing and Communication](src/en/craft/04-writing-and-communication.md) | [philosophy/04](old/m1/src/zh/philosophy/04-mindware.md)、[common-sense/02](old/m1/src/zh/common-sense/02-second-brain.md)、[common-sense/03](old/m1/src/zh/common-sense/03-writing-to-think.md)、[common-sense/08](old/m1/src/zh/common-sense/08-comprehensive-review.md) |
| craft | [制作与工程](src/zh/craft/05-making-and-engineering.md) | [Making and Engineering](src/en/craft/05-making-and-engineering.md) | [common-sense/05](old/m1/src/zh/common-sense/05-authenticity.md) |
| craft | [质量与品味](src/zh/craft/06-quality-and-taste.md) | [Quality and Taste](src/en/craft/06-quality-and-taste.md) | [C06](review/reading/craft.md) · 分段承接 [OC01](old/m1/src/zh/common-sense/01-balanced-life.md)、[OC08](old/m1/src/zh/common-sense/08-comprehensive-review.md) |
| craft | [协作与协调](src/zh/craft/07-collaboration-and-coordination.md) | [Collaboration and Coordination](src/en/craft/07-collaboration-and-coordination.md) | [life/05](old/m1/src/zh/life/05-leadership.md)、[common-sense/04](old/m1/src/zh/common-sense/04-collaboration.md) |
| craft | [工具与 AI](src/zh/craft/08-tools-and-ai.md) | [Tools and AI](src/en/craft/08-tools-and-ai.md) | [common-sense/06](old/m1/src/zh/common-sense/06-tools-and-attention.md)、[common-sense/08](old/m1/src/zh/common-sense/08-comprehensive-review.md) |
| craft | [作品交付与复盘](src/zh/craft/09-deliver-and-review.md) | [Deliver and Review](src/en/craft/09-deliver-and-review.md) | [common-sense/08](old/m1/src/zh/common-sense/08-comprehensive-review.md) |
| nature | [系统与反馈：看见回路、存量与延迟](src/zh/nature/01-systems-and-feedback.md) | [Systems and Feedback](src/en/nature/01-systems-and-feedback.md) | [nature/01](old/m1/src/zh/nature/01-systems-beauty.md) |
| nature | [复杂性与涌现](src/zh/nature/02-complexity-and-emergence.md) | [Complexity and Emergence](src/en/nature/02-complexity-and-emergence.md) | [nature/02](old/m1/src/zh/nature/02-complexity.md)、[nature/03](old/m1/src/zh/nature/03-ant-mill.md) |
| nature | [物质、能量与转化](src/zh/nature/03-energy-matter-and-transformation.md) | [Energy Matter and Transformation](src/en/nature/03-energy-matter-and-transformation.md) | [N03](review/reading/nature.md) · 分段承接 [ON06](old/m1/src/zh/nature/06-domino-effect-physics.md) |
| nature | [演化与遗传：变异、选择与信息](src/zh/nature/04-evolution-and-genetics.md) | [Evolution and Genetics](src/en/nature/04-evolution-and-genetics.md) | [nature/07](old/m1/src/zh/nature/07-epidemics-evolution-biology.md) |
| nature | [生态与地球系统](src/zh/nature/05-ecology-and-earth-systems.md) | [Ecology and Earth Systems](src/en/nature/05-ecology-and-earth-systems.md) | [nature/05](old/m1/src/zh/nature/05-map-is-not-territory.md) |
| nature | [网络与传播：连接、扩散与阈值](src/zh/nature/06-networks-and-contagion.md) | [Networks and Contagion](src/en/nature/06-networks-and-contagion.md) | [nature/04](old/m1/src/zh/nature/04-network-science.md)、[nature/06](old/m1/src/zh/nature/06-domino-effect-physics.md)、[nature/07](old/m1/src/zh/nature/07-epidemics-evolution-biology.md) |
| nature | [模型与不确定性：地图不是疆域](src/zh/nature/07-models-and-uncertainty.md) | [Models and Uncertainty](src/en/nature/07-models-and-uncertainty.md) | [philosophy/01](old/m1/src/zh/philosophy/01-thinking-frameworks.md)、[nature/05](old/m1/src/zh/nature/05-map-is-not-territory.md) |
| nature | [临界点与稳定性：系统何时会翻转](src/zh/nature/08-tipping-points-and-stability.md) | [Tipping Points and Stability](src/en/nature/08-tipping-points-and-stability.md) | [N08](review/reading/nature.md) · 新增 |
| nature | [自然综合复习](src/zh/nature/09-comprehensive-review.md) | [Comprehensive Review](src/en/nature/09-comprehensive-review.md) | [nature/08](old/m1/src/zh/nature/08-comprehensive-review.md) |
