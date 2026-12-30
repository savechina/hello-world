# 双语独立应用题复核记录

2026-12-26 · FR-016(d) · SC-019 · 试读前书稿 `5d69619b1782a9e47fae2f01a9f39bffc0c53b1b456b689f8f6e620d886b0bfc`

每行对应两个独立题及其折叠答案。中文在章末“换个条件”和“核对与再试”，英文在“Try a new case”和“Check and retry”。数学第 12 章沿用自测第 3 题。中英文链接直接定位源文件题面。

判定仅适用于这道题的材料。按题面核对条件、可接受的推理、典型错误、回看位置与再试方式。开放题列出一种可行路径，结论不同但理由充分也可接受。网页检查另行确认题目可见、答案默认折叠、作答前能看到把握程度提示。

全书 54 对自测均通过本轮编辑复核。独立作答能力仍须真实读者验证。模型复评时暂缓的 4 对章节改写后按限定目标通过，历次分数见[研究记录](research.md#baseline-judgments--t284)。未将任何模拟或编辑判断计入 SC-030。

## 数学

| 章与题目 | 中文 | English | 关键推理与核对 | 易错点与回看方向 | 再试 |
|---|---|---|---|---|---|
| 01 白票出袋 | [PASS](../../../old/m1/src/zh/math/01-probability-intuition.md#L188) | [PASS](../../../old/m1/src/en/math/01-probability-intuition.md#L185) | 剩五张，黑票占 2/5 | 沿用抽前分母，重数余票 | 放回后为 1/3 |
| 02 打印废页 | [PASS](../../../old/m1/src/zh/math/02-statistics-judgment.md#L181) | [PASS](../../../old/m1/src/en/math/02-statistics-judgment.md#L177) | 两台均值为 3，超限批数 1 与 0 | 只比均值，重新逐批数 | 门槛降到 2 后变成 1 与 3 |
| 03 徽章增长 | [PASS](../../../old/m1/src/zh/math/03-exponential-growth.md#L176) | [PASS](../../../old/m1/src/en/math/03-exponential-growth.md#L172) | 32 小于 36，64 大于 42，第 5 轮领先 | 起点算成第一轮，从 0 轮列表 | 起点为 3 时第 4 轮领先 |
| 04 缩小照片 | [PASS](../../../old/m1/src/zh/math/04-logarithms.md#L208) | [PASS](../../../old/m1/src/en/math/04-logarithms.md#L205) | 面积依次为 48、24、12、6，最少四次 | 把 12 看作够小，重读上限 | 上限 12 时三次 |
| 05 地图距离 | [PASS](../../../old/m1/src/zh/math/05-similar-triangles.md#L243) | [PASS](../../../old/m1/src/en/math/05-similar-triangles.md#L240) | 每厘米对应 2.5 千米，得 22.5 千米 | 把长度差直接相加，核对单位 | 4 厘米对应 10 千米 |
| 06 木框直角 | [PASS](../../../old/m1/src/zh/math/06-pythagorean-theorem.md#L235) | [PASS](../../../old/m1/src/en/math/06-pythagorean-theorem.md#L232) | 25＋144 不等于 196，角不是直角 | 能拼三角形就当直角，查逆定理 | 改为 13 厘米可成立 |
| 07 窗框横杆 | [PASS](../../../old/m1/src/zh/math/07-circles.md#L247) | [PASS](../../../old/m1/src/en/math/07-circles.md#L244) | 半弦 4，全弦 8 分米 | 漏乘二，找对称的另一半 | 弦心距 4 时弦长 6 |
| 08 两只箱子 | [PASS](../../../old/m1/src/zh/math/08-rotation-projection.md#L213) | [PASS](../../../old/m1/src/en/math/08-rotation-projection.md#L217) | 正视相同，俯视深度为 2、5 | 丢掉深度，改投影方向 | 侧视图分别为 2×3、5×3 |
| 09 排练权限 | [PASS](../../../old/m1/src/zh/math/09-logic-argumentation.md#L204) | [PASS](../../../old/m1/src/en/math/09-logic-argumentation.md#L206) | 有权限的非团员是反例 | 把充分当必要，反查箭头 | 只有团员获准时可推出 |
| 10 围栏面积 | [PASS](../../../old/m1/src/zh/math/10-quadratic-families.md#L218) | [PASS](../../../old/m1/src/en/math/10-quadratic-families.md#L220) | 宽 4、长 6，面积 24 平方米 | 选了不可行的顶点，查取值范围 | 允许宽 5 时面积 25 |
| 11 装盒 | [PASS](../../../old/m1/src/zh/math/11-functions-modeling.md#L205) | [PASS](../../../old/m1/src/en/math/11-functions-modeling.md#L210) | 20 枚需 4 盒 | 漏掉余数，检查输出是整数 | 18 枚只需 3 盒 |
| 12 注水 | [PASS](../../../old/m1/src/zh/math/12-calculus-rates.md#L202) | [PASS](../../../old/m1/src/en/math/12-calculus-rates.md#L209) | 瞬时 12 升/秒，后一秒平均 13 升/秒 | 把区间当瞬间，对照切线与曲线 | 第 8 秒末为 16 升/秒 |
| 13 小车折返 | [PASS](../../../old/m1/src/zh/math/13-calculus-accumulation.md#L182) | [PASS](../../../old/m1/src/en/math/13-calculus-accumulation.md#L182) | 东移 6 米，路程 18 米 | 同号累加，核对方向 | 第二段向东时位移大小也为 18 |
| 14 屏幕容量 | [PASS](../../../old/m1/src/zh/math/14-comprehensive-self-check.md#L220) | [PASS](../../../old/m1/src/en/math/14-comprehensive-self-check.md#L220) | 增长达到 30 后停止 | 无界翻倍，结合函数适用域 | 上限 80 时第 5 秒为 64 |

## 思想

| 章与题目 | 中文 | English | 关键推理与核对 | 易错点与回看方向 | 再试 |
|---|---|---|---|---|---|
| 01 班刊 | [PASS](../../../old/m1/src/zh/philosophy/01-thinking-frameworks.md#L124) | [PASS](../../../old/m1/src/en/philosophy/01-thinking-frameworks.md#L123) | 封面草图与催稿可并行，页码依赖排版 | 只列事项，标出前置输入 | 先报页数时提前核定篇幅 |
| 02 阅览室 | [PASS](../../../old/m1/src/zh/philosophy/02-seek-truth-from-facts.md#L134) | [PASS](../../../old/m1/src/en/philosophy/02-seek-truth-from-facts.md#L133) | 数量可核验，优劣需标准 | 用座位数代替价值，先定目标 | 看重安静时查噪声 |
| 03 画作估价 | [PASS](../../../old/m1/src/zh/philosophy/03-cognitive-biases.md#L126) | [PASS](../../../old/m1/src/en/philosophy/03-cognitive-biases.md#L125) | 查分组与无锚对照 | 单次差异就定因果，重新分组 | 方向反转时降低把握 |
| 04 换挡 | [PASS](../../../old/m1/src/zh/philosophy/04-mindware.md#L121) | [PASS](../../../old/m1/src/en/philosophy/04-mindware.md#L119) | 在固定练习台观察动作时机 | 只背步骤，检查实际操作 | 更换信号比较反应 |
| 05 演出名单 | [PASS](../../../old/m1/src/zh/philosophy/05-stoicism-control.md#L180) | [PASS](../../../old/m1/src/en/philosophy/05-stoicism-control.md#L180) | 区分评委决定与自己可做的准备 | 用担心代替行动，检查可控项 | 无候补时调整准备 |
| 06 操场 | [PASS](../../../old/m1/src/zh/philosophy/06-multi-perspective-thinking.md#L132) | [PASS](../../../old/m1/src/en/philosophy/06-multi-perspective-thinking.md#L134) | 区分投诉数和受影响班级数 | 从信件推测全校，逐班询问 | 只开放远端时重新评估 |
| 07 速读班 | [PASS](../../../old/m1/src/zh/philosophy/07-scientific-method-evidence.md#L142) | [PASS](../../../old/m1/src/en/philosophy/07-scientific-method-evidence.md#L141) | 补比较组和理解测试 | 自选自述不足，排查练习效应 | 异地复测且区分速度和准确率 |
| 08 午读 | [PASS](../../../old/m1/src/zh/philosophy/08-comprehensive-review.md#L181) | [PASS](../../../old/m1/src/en/philosophy/08-comprehensive-review.md#L177) | 比较未参加者并写明价值前提 | 从相关跳到强制，拆开两步 | 铃声改变时重查原因 |

## 自然

| 章与题目 | 中文 | English | 关键推理与核对 | 易错点与回看方向 | 再试 |
|---|---|---|---|---|---|
| 01 开窗 | [PASS](../../../old/m1/src/zh/nature/01-systems-beauty.md#L148) | [PASS](../../../old/m1/src/en/nature/01-systems-beauty.md#L144) | 旧读数导致过度调节 | 把重复当正反馈，追踪作用方向 | 等读数更新再决定 |
| 02 走廊 | [PASS](../../../old/m1/src/zh/nature/02-complexity.md#L113) | [PASS](../../../old/m1/src/en/nature/02-complexity.md#L110) | 跟随近邻也能出现队列 | 见秩序就推断指挥，找局部规则 | 随机避让时比较持续时间 |
| 03 投票 | [PASS](../../../old/m1/src/zh/nature/03-ant-mill.md#L120) | [PASS](../../../old/m1/src/en/nature/03-ant-mill.md#L117) | 领先与跟票互相加强 | 票数当独立证据，查可见信息 | 秘密投票后重新解释 |
| 04 跨班传播 | [PASS](../../../old/m1/src/zh/nature/04-network-science.md#L121) | [PASS](../../../old/m1/src/en/nature/04-network-science.md#L120) | 另建一条跨班通路 | 只看班内人气，检查桥接 | 删除旧桥后仍可达 |
| 05 地铁图 | [PASS](../../../old/m1/src/zh/nature/05-map-is-not-territory.md#L169) | [PASS](../../../old/m1/src/en/nature/05-map-is-not-territory.md#L168) | 缺步行距离与比例尺 | 用图距推时间，界定模型用途 | 可用线路图判断换乘 |
| 06 骨牌 | [PASS](../../../old/m1/src/zh/nature/06-domino-effect-physics.md#L116) | [PASS](../../../old/m1/src/en/nature/06-domino-effect-physics.md#L113) | 同样十个间距未必等长 | 只数块数，补测两标记间距离 | 1 米用时从 4 秒变 2 秒，追平 2 米用时 4 秒 |
| 07 代际新增 | [PASS](../../../old/m1/src/zh/nature/07-epidemics-evolution-biology.md#L123) | [PASS](../../../old/m1/src/en/nature/07-epidemics-evolution-biology.md#L120) | 稳定新增 8 例仍有传播 | 稳定当零，分开新增和累计 | 平均变为 0.5 时预计新增 4 例 |
| 08 食堂 | [PASS](../../../old/m1/src/zh/nature/08-comprehensive-review.md#L178) | [PASS](../../../old/m1/src/en/nature/08-comprehensive-review.md#L175) | 共享信号与延迟解释交替拥挤 | 只说客流大，追踪更新回路 | 缩短刷新时间再比较波动 |

## 社会

| 章与题目 | 中文 | English | 关键推理与核对 | 易错点与回看方向 | 再试 |
|---|---|---|---|---|---|
| 01 茶砖与船票 | [PASS](../../../old/m1/src/zh/society/01-money-from-where.md#L130) | [PASS](../../../old/m1/src/en/society/01-money-from-where.md#L128) | 转手价值和兑现承诺均可支持接受 | 功能不能推出历史顺序，查年代证据 | 停运后重估船票接受条件 |
| 02 水果篮 | [PASS](../../../old/m1/src/zh/society/02-debt-and-promises.md#L130) | [PASS](../../../old/m1/src/en/society/02-debt-and-promises.md#L130) | 两期均能买 10 篮 | 只看货币数，重算相同商品 | 价格不变能买 11 篮 |
| 03 设备权益 | [PASS](../../../old/m1/src/zh/society/03-financial-cycles.md#L131) | [PASS](../../../old/m1/src/en/society/03-financial-cycles.md#L131) | 权益从 100 跌到 50，损失一半 | 用资产作分母，先扣债务 | 无债务时跌 10% |
| 04 偿还欠款 | [PASS](../../../old/m1/src/zh/society/04-double-entry-bookkeeping.md#L135) | [PASS](../../../old/m1/src/en/society/04-double-entry-bookkeeping.md#L135) | 现金和债务同减，权益仍为 50 | 把还款当亏损，查负债变化 | 清偿余款后权益仍为 50 |
| 05 停课通知 | [PASS](../../../old/m1/src/zh/society/05-information-diffusion-history.md#L170) | [PASS](../../../old/m1/src/en/society/05-information-diffusion-history.md#L168) | 组合覆盖与留存渠道 | 只看转发量，查未联网者 | 为缺席者补确认渠道 |
| 06 比赛改期 | [PASS](../../../old/m1/src/zh/society/06-information-literacy.md#L118) | [PASS](../../../old/m1/src/en/society/06-information-literacy.md#L116) | 追到同一源头，核实独立公告 | 把账号数当证据数，查原始出处 | 正式确认后更新安排 |
| 07 画笔借还 | [PASS](../../../old/m1/src/zh/society/07-institutions-and-cooperation.md#L121) | [PASS](../../../old/m1/src/en/society/07-institutions-and-cooperation.md#L119) | 试行可核对的记录并比较遗失次数 | 罚款不能补记录，检查执行条件 | 取笔处放卡后再测 |
| 08 购书与交接 | [PASS](../../../old/m1/src/zh/society/08-comprehensive-review.md#L160) | [PASS](../../../old/m1/src/en/society/08-comprehensive-review.md#L158) | 借款购书不增权益，责任还需交接证据 | 只看书本，补上对应负债 | 无条件捐赠增权益但仍需记录 |

## 人生

| 章与题目 | 中文 | English | 关键推理与核对 | 易错点与回看方向 | 再试 |
|---|---|---|---|---|---|
| 01 海报 | [PASS](../../../old/m1/src/zh/life/01-abz-planning.md#L128) | [PASS](../../../old/m1/src/en/life/01-abz-planning.md#L126) | 给出切换点与不同风险的保底方案 | 两家店同受停电影响，复核依赖 | 不许手绘时另找设备 |
| 02 忘交作业 | [PASS](../../../old/m1/src/zh/life/02-iceberg-model.md#L134) | [PASS](../../../old/m1/src/en/life/02-iceberg-model.md#L132) | 区分事件、模式、结构和待验证信念 | 动机当事实，询问并查记录 | 改变提交时点后再观察 |
| 03 撤回作品 | [PASS](../../../old/m1/src/zh/life/03-cognitive-breakthrough.md#L132) | [PASS](../../../old/m1/src/en/life/03-cognitive-breakthrough.md#L130) | 询问撤回前发生的事，控制其他条件 | 把猜测当内心事实，检查行动条件 | 匿名仍撤回时检查展板尺寸 |
| 04 演示超时 | [PASS](../../../old/m1/src/zh/life/04-after-action-review.md#L133) | [PASS](../../../old/m1/src/en/life/04-after-action-review.md#L131) | 超时四分钟可观察，原因待查 | 指责代替事实，分段计时 | 若设备拖延则练交接再测 |
| 05 采购授权 | [PASS](../../../old/m1/src/zh/life/05-leadership.md#L177) | [PASS](../../../old/m1/src/en/life/05-leadership.md#L175) | 明确权限边界与反馈方式 | 口头放权仍逐项签字，确认谁决定 | 预算变化时重设权限 |
| 06 布展 | [PASS](../../../old/m1/src/zh/life/06-knowledge-types-and-gaps.md#L133) | [PASS](../../../old/m1/src/en/life/06-knowledge-types-and-gaps.md#L131) | 独立重装，留出备用时间 | 只背步骤，须检验稳定性 | 延到下周可安排隔日复测 |
| 07 比赛获奖 | [PASS](../../../old/m1/src/zh/life/07-happiness-relationships-meaning.md#L141) | [PASS](../../../old/m1/src/en/life/07-happiness-relationships-meaning.md#L139) | 在相同时刻对照两次预测和记录 | 用领奖照推断整周，回看周一晚饭 | 整周开心仍回避队友时拆分判断 |
| 08 画画计划 | [PASS](../../../old/m1/src/zh/life/08-comprehensive-review.md#L179) | [PASS](../../../old/m1/src/en/life/08-comprehensive-review.md#L177) | 比较时间、产出和感受 | 归因意志薄弱，先核实可用时间 | 固定时段仍不足时缩小范围 |

## 实践

| 章与题目 | 中文 | English | 关键推理与核对 | 易错点与回看方向 | 再试 |
|---|---|---|---|---|---|
| 01 校对 | [PASS](../../../old/m1/src/zh/common-sense/01-balanced-life.md#L144) | [PASS](../../../old/m1/src/en/common-sense/01-balanced-life.md#L140) | 先作暂定选择并控制稿件难度 | 一次差异归因时段，核对难度 | 交换时段后再测 |
| 02 实验笔记 | [PASS](../../../old/m1/src/zh/common-sense/02-second-brain.md#L153) | [PASS](../../../old/m1/src/en/common-sense/02-second-brain.md#L151) | 产出能检索的摘要及来源 | 只换文件夹，查输出环节 | 换问题检索后重新表达 |
| 03 材料通知 | [PASS](../../../old/m1/src/zh/common-sense/03-writing-to-think.md#L142) | [PASS](../../../old/m1/src/en/common-sense/03-writing-to-think.md#L140) | 写清对象、时间、渠道 | 换同义词仍含糊，找缺失信息 | 请读者复述后补漏 |
| 04 录音交接 | [PASS](../../../old/m1/src/zh/common-sense/04-collaboration.md#L142) | [PASS](../../../old/m1/src/en/common-sense/04-collaboration.md#L140) | 约定格式、版本及试听验收 | 把发送当交付，查接收端 | 换设备验证播放 |
| 05 隐私 | [PASS](../../../old/m1/src/zh/common-sense/05-authenticity.md#L144) | [PASS](../../../old/m1/src/en/common-sense/05-authenticity.md#L142) | 私下转达约定内容 | 把真实当许可，核对听众和信息 | 获准群发一句话时再判断能否附语音 |
| 06 查车次 | [PASS](../../../old/m1/src/zh/common-sense/06-tools-and-attention.md#L140) | [PASS](../../../old/m1/src/en/common-sense/06-tools-and-attention.md#L138) | 主动 9 分钟、被动 11 分钟 | 整段归一类，按目的拆分 | 其中 2 分钟改为计划搜索后为 11 和 9 |
| 07 练字 | [PASS](../../../old/m1/src/zh/common-sense/07-life-systems.md#L150) | [PASS](../../../old/m1/src/en/common-sense/07-life-systems.md#L150) | 提示出现时能立刻行动，并记录完成 | 只增加提醒，检查情境 | 把纸放在桌上再试 |
| 08 简报 | [PASS](../../../old/m1/src/zh/common-sense/08-comprehensive-review.md#L182) | [PASS](../../../old/m1/src/en/common-sense/08-comprehensive-review.md#L180) | 能按主题找回资料并试写 | 加会未解决交接，核对记录位置 | 更换命名后复测查找时间 |
