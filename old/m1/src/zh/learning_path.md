# 学习路径与进度清单

表里的时间按中文正文每分钟约 350 字估算，向上取整。读图、推导和做题还要另留时间。清单可以打印或复制到笔记里，网页不会保存进度。遇到卡点，先看前置章节，再用最后一栏的问题检查自己能否独立回答。

## 四种入口模式

六条路径都可以独立阅读。想开始读，可以任选一种入口模式：

- **内核先行**：先读[世界内核与思维地图](world_logic.md)——五个跨领域的不变量和一条求证循环——把这副整本书的骨架放进脑子，再挑路径去读。
- **地图先行**：先看这一页的章节表与[思维模型](mental_models.md)，把六条路径和模型的位置摆出来，再挑一条路径的第 1 章读起。
- **问题先行**：从你此刻好奇的一个真实问题出发，顺着它找到对应的章节和路径。
- **线性**：从一条路径的第 1 章按编号读到最后一章，再换下一条。

## 四层进展

读懂世界这件事分成四层：**了解世界**（可靠的全局图和能用的词汇）→ **认知世界**（模型、证据与因果推理）→ **理解世界**（跨路径综合与价值判断）→ **独立判断与行动**（自己先猜、验证、实践，在反馈里修正）。没有哪一条路径或哪一个 AI 答案能替你走完这四层；每一层都有能动手做的页面和检查点。

## 九个支持页

支持页一共九个：

1. [导言](introduction.md)
2. 学习路径与进度清单（本页）
3. [世界内核与思维地图](world_logic.md)
4. [独立能力](independent_capability.md)
5. [思维模型](mental_models.md)
6. [普世价值](values.md)
7. [关于 Hello](about-hello.md)
8. [常见问题](faq.md)
9. [术语表](glossary.md)

第 3、4 两页属于内核层，可以随时跳进去查，但不是读任何路径的前置条件。

## 掌握标准与补课方式

每读完一篇，用三条标准自问：不看笔记能用自己的话讲清核心概念；能把关键推导或论证走一遍；能举一个书里没讲过的新例子。每个核心概念再用三个检索钩子自测：①最简单的情形是什么？②它对应的基础不变量或模型是什么？③在另一个语境里，同一结构还在哪里出现过？没达标时沿前置链回到对应章节重读，补完再回来做自测。

## 可打印进度清单

- [ ] 六条路径都已完成初步阅读
- [ ] 每条路径至少完成一次阶段复习
- [ ] 遇到卡点时按前置链完成补读
- [ ] 每个核心概念都能用三个检索钩子说出：最简单情形、基础不变量或模型、另一个语境


## 数学

| 章 | 标题 | 难度 | 预计阅读 | 前置 | 检查点 |
|---|---|---|---|---|---|
| [01](math/01-probability-intuition.md) | 概率：从直觉到数数 | foundational | 10 min | 无 | 解释赌徒谬误 |
| [02](math/02-statistics-judgment.md) | 统计：从平均数到判断力 | foundational | 10 min | [01-probability-intuition.md](math/01-probability-intuition.md) | 解释离散程度；识别基础比率错误 |
| [03](math/03-exponential-growth.md) | 指数增长：为什么直觉会低估变化 | intermediate | 9 min | [02-statistics-judgment.md](math/02-statistics-judgment.md) | 比较线性与指数增长 |
| [04](math/04-logarithms.md) | 对数：把乘法世界压成加法 | intermediate | 10 min | [03-exponential-growth.md](math/03-exponential-growth.md) | 用对数反推指数 |
| [05](math/05-similar-triangles.md) | 相似：从影子测出塔高 | intermediate | 13 min | [04-logarithms.md](math/04-logarithms.md) | 用相似三角形测高 |
| [06](math/06-pythagorean-theorem.md) | 勾股定理：从走对角线说起 | intermediate | 13 min | [05-similar-triangles.md](math/05-similar-triangles.md) | 用勾股定理算距离 |
| [07](math/07-circles.md) | 圆：为什么车轮是圆的 | intermediate | 15 min | [06-pythagorean-theorem.md](math/06-pythagorean-theorem.md) | 解释圆的关系 |
| [08](math/08-rotation-projection.md) | 旋转与投影：转着看世界 | intermediate | 13 min | [07-circles.md](math/07-circles.md) | 识别旋转与三视图 |
| [09](math/09-logic-argumentation.md) | 逻辑与论证：让结论经得起反问 | intermediate | 9 min | [08-rotation-projection.md](math/08-rotation-projection.md) | 评估论证；构造反例 |
| [10](math/10-quadratic-families.md) | 二次：平方关系的三个面孔 | intermediate | 12 min | [09-logic-argumentation.md](math/09-logic-argumentation.md) | 解二次关系并建模 |
| [11](math/11-functions-modeling.md) | 函数与建模：把现实装进关系里 | intermediate | 11 min | [10-quadratic-families.md](math/10-quadratic-families.md) | 说明定义域与假设 |
| [12](math/12-calculus-rates.md) | 微积分（上）：变化率是什么 | advanced | 9 min | [11-functions-modeling.md](math/11-functions-modeling.md) | 解释导数 |
| [13](math/13-calculus-accumulation.md) | 微积分（下）：累积与面积 | advanced | 10 min | [12-calculus-rates.md](math/12-calculus-rates.md) | 连接变化率与累积量 |
| [14](math/14-comprehensive-self-check.md) | 数学路径综合自测：把世界重新看一遍 | advanced | 10 min | [13-calculus-accumulation.md](math/13-calculus-accumulation.md) | 数学路径综合掌握 |

图里的实线箭头从前置知识指向后续知识。虚线箭头只表示关联，读到那里时可以回来看。

微积分可以分开记三次结果。读图时，能否说出切线的斜率和单位？若混淆两种斜率，回到[骑车图](math/12-calculus-rates.md)。计算时，能否算出一段时间的净变化，再由初值找到终值？若算错，重画[水箱的窄条](math/13-calculus-accumulation.md)。推导时，遮住公式，从两次读数重建变化率，再从分段累加重建总变化。若连两个读数都写不出，先回到[函数的输入和输出](math/11-functions-modeling.md)。

```mermaid
flowchart TD
    n_probability_foundations["概率基础：用频率理解不确定"]
    n_explain_gamblers_fallacy["解释赌徒谬误"]
    n_probabilistic_thinking["概率思维"]
    n_descriptive_statistics["描述统计：平均数与离散程度"]
    n_base_rates["基础比率"]
    n_interpret_spread["解释离散程度"]
    n_spot_base_rate_error["识别基础比率错误"]
    n_exponential_growth["指数增长"]
    n_compare_linear_exponential["比较线性与指数增长"]
    n_compounding["复利与累积"]
    n_logarithms["对数：指数的逆运算"]
    n_invert_exponential_with_log["用对数反推指数"]
    n_scale_thinking["尺度思维"]
    n_similar_triangles_proportion["相似三角形与比例"]
    n_measure_with_similar_triangles["用相似三角形测高"]
    n_pythagorean_distance["勾股定理：直角三角形的边长关系"]
    n_acute_angle_ratios["锐角三角函数：角决定边比"]
    n_use_pythagorean_theorem["用勾股定理算距离"]
    n_circles_pi_arc_sector["圆：圆周率、弧长与扇形"]
    n_explain_circle_relationships["解释圆的关系"]
    n_rotation_projection["旋转与投影：转着看世界"]
    n_identify_rotations_and_views["识别旋转与三视图"]
    n_deductive_logic["演绎逻辑"]
    n_proof_and_counterexample["证明与反例"]
    n_evaluate_argument["评估论证"]
    n_build_counterexample["构造反例"]
    n_first_principles["第一性原理"]
    n_inversion["逆向思考"]
    n_quadratic_families["二次：根式、方程与抛物线"]
    n_solve_and_model_quadratics["解二次关系并建模"]
    n_functions_as_models["函数作为模型"]
    n_state_domain_assumptions["说明定义域与假设"]
    n_map_is_not_territory["地图不是疆域"]
    n_inverse_variation["反比例函数：积不变的变化"]
    n_derivative_rate_of_change["导数：瞬时变化率"]
    n_explain_derivative["解释导数"]
    n_marginal_thinking["边际思维"]
    n_integral_accumulation["积分：累积与面积"]
    n_connect_rate_and_area["连接变化率与累积量"]
    n_math_worldview_synthesis["数学世界观整合"]
    n_math_path_mastery["数学路径综合掌握"]
    n_probability_foundations --> n_descriptive_statistics
    n_probability_foundations -.-> n_base_rates
    n_descriptive_statistics -.-> n_base_rates
    n_descriptive_statistics --> n_exponential_growth
    n_exponential_growth --> n_logarithms
    n_deductive_logic -.-> n_proof_and_counterexample
    n_functions_as_models --> n_derivative_rate_of_change
    n_derivative_rate_of_change --> n_integral_accumulation
    n_integral_accumulation --> n_math_worldview_synthesis
    n_probability_foundations -.-> n_probabilistic_thinking
    n_descriptive_statistics -.-> n_probabilistic_thinking
    n_exponential_growth -.-> n_compounding
    n_logarithms -.-> n_scale_thinking
    n_deductive_logic -.-> n_first_principles
    n_proof_and_counterexample -.-> n_inversion
    n_functions_as_models -.-> n_map_is_not_territory
    n_derivative_rate_of_change -.-> n_marginal_thinking
    n_integral_accumulation -.-> n_compounding
    n_probability_foundations -.-> n_explain_gamblers_fallacy
    n_descriptive_statistics -.-> n_interpret_spread
    n_base_rates -.-> n_spot_base_rate_error
    n_exponential_growth -.-> n_compare_linear_exponential
    n_logarithms -.-> n_invert_exponential_with_log
    n_deductive_logic -.-> n_evaluate_argument
    n_proof_and_counterexample -.-> n_build_counterexample
    n_functions_as_models -.-> n_state_domain_assumptions
    n_derivative_rate_of_change -.-> n_explain_derivative
    n_integral_accumulation -.-> n_connect_rate_and_area
    n_math_worldview_synthesis -.-> n_math_path_mastery
    n_logarithms --> n_similar_triangles_proportion
    n_similar_triangles_proportion --> n_pythagorean_distance
    n_pythagorean_distance --> n_circles_pi_arc_sector
    n_circles_pi_arc_sector --> n_rotation_projection
    n_rotation_projection --> n_deductive_logic
    n_proof_and_counterexample --> n_quadratic_families
    n_quadratic_families --> n_functions_as_models
    n_similar_triangles_proportion -.-> n_measure_with_similar_triangles
    n_similar_triangles_proportion -.-> n_scale_thinking
    n_similar_triangles_proportion -.-> n_first_principles
    n_pythagorean_distance -.-> n_use_pythagorean_theorem
    n_pythagorean_distance -.-> n_first_principles
    n_circles_pi_arc_sector -.-> n_explain_circle_relationships
    n_circles_pi_arc_sector -.-> n_compounding
    n_circles_pi_arc_sector -.-> n_integral_accumulation
    n_rotation_projection -.-> n_identify_rotations_and_views
    n_rotation_projection -.-> n_inversion
    n_quadratic_families -.-> n_solve_and_model_quadratics
    n_quadratic_families -.-> n_compounding
    n_functions_as_models -.-> n_inverse_variation
```

### 阶段复习与补救

第 5 章包含阶段复习，第 8 章（数学为第 14 章）是路径综合复习。阶段检查点：合上书，用三个检索钩子（最简单情形 / 基础不变量或模型 / 另一个语境）过一遍前五章的核心概念。卡住时先回到当前章的前置章节重读，再回到阶段复习或综合自测。

### 进度清单

- [ ] 01 概率：从直觉到数数
- [ ] 02 统计：从平均数到判断力
- [ ] 03 指数增长：为什么直觉会低估变化
- [ ] 04 对数：把乘法世界压成加法
- [ ] 05 相似：从影子测出塔高
- [ ] 06 勾股定理：从走对角线说起
- [ ] 07 圆：为什么车轮是圆的
- [ ] 08 旋转与投影：转着看世界
- [ ] 09 逻辑与论证：让结论经得起反问
- [ ] 10 二次：平方关系的三个面孔
- [ ] 11 函数与建模：把现实装进关系里
- [ ] 12 微积分（上）：变化率是什么
- [ ] 13 微积分（下）：累积与面积
- [ ] 14 数学路径综合自测：把世界重新看一遍
- [ ] 完成路径实践项目：数学（[完整简报](independent_capability.md#路径实践项目简报数学)）

## 思想

| 章 | 标题 | 难度 | 预计阅读 | 前置 | 检查点 |
|---|---|---|---|---|---|
| [01](philosophy/01-thinking-frameworks.md) | 思维框架：先搭架子再找答案 | foundational | 6 min | 无 | 用第一性原理拆解问题 |
| [02](philosophy/02-seek-truth-from-facts.md) | 实事求是：从事实出发 | foundational | 8 min | [01-thinking-frameworks.md](philosophy/01-thinking-frameworks.md) | 识别可检验陈述 |
| [03](philosophy/03-cognitive-biases.md) | 认知偏见：判断的捷径何时会出错 | intermediate | 7 min | [02-seek-truth-from-facts.md](philosophy/02-seek-truth-from-facts.md) | 识别锚定与可得性偏见 |
| [04](philosophy/04-mindware.md) | 心件：装在脑子里的工具 | intermediate | 7 min | [03-cognitive-biases.md](philosophy/03-cognitive-biases.md) | 区分陈述性知识与程序性知识 |
| [05](philosophy/05-stoicism-control.md) | 斯多葛：分清可控与不可控 | intermediate | 8 min | [04-mindware.md](philosophy/04-mindware.md) | 应用控制二分法 |
| [06](philosophy/06-multi-perspective-thinking.md) | 多面共存思维：同时拿住几种视角 | advanced | 8 min | [05-stoicism-control.md](philosophy/05-stoicism-control.md) | 钢人论证 |
| [07](philosophy/07-scientific-method-evidence.md) | 科学方法、逻辑与证据 | advanced | 7 min | [06-multi-perspective-thinking.md](philosophy/06-multi-perspective-thinking.md) | 评估研究发现 |
| [08](philosophy/08-comprehensive-review.md) | 哲学综合复习：基础、伦理与认识论 | advanced | 8 min | [07-scientific-method-evidence.md](philosophy/07-scientific-method-evidence.md) | 思想路径综合掌握 |

```mermaid
flowchart TD
    n_framework_thinking["框架思维：先搭结构再找答案"]
    n_decompose_problem["用第一性原理拆解问题"]
    n_first_principles["第一性原理"]
    n_map_is_not_territory["地图不是疆域"]
    n_fact_vs_opinion["事实与观点：分辨可检验陈述"]
    n_identify_testable_claims["识别可检验陈述"]
    n_probabilistic_thinking["概率思维"]
    n_cognitive_biases["认知偏见：判断的捷径何时会出错"]
    n_identify_anchoring_availability["识别锚定与可得性偏见"]
    n_inversion["逆向思考"]
    n_mindware["心件：装在脑子里的工具"]
    n_distinguish_declarative_procedural["区分陈述性知识与程序性知识"]
    n_compounding["复利与累积"]
    n_stoic_dichotomy_control["斯多葛控制二分法"]
    n_apply_control_dichotomy["应用控制二分法"]
    n_multi_perspective_thinking["多面共存思维"]
    n_steelman_opposing_view["钢人论证"]
    n_scientific_method["科学方法与证据"]
    n_evaluate_research_claim["评估研究发现"]
    n_philosophy_synthesis["哲学综合：思维基础设施"]
    n_philosophy_path_mastery["思想路径综合掌握"]
    n_framework_thinking --> n_fact_vs_opinion
    n_fact_vs_opinion --> n_cognitive_biases
    n_cognitive_biases --> n_mindware
    n_mindware --> n_stoic_dichotomy_control
    n_stoic_dichotomy_control --> n_multi_perspective_thinking
    n_multi_perspective_thinking --> n_scientific_method
    n_scientific_method --> n_philosophy_synthesis
    n_framework_thinking -.-> n_decompose_problem
    n_framework_thinking -.-> n_first_principles
    n_framework_thinking -.-> n_map_is_not_territory
    n_fact_vs_opinion -.-> n_identify_testable_claims
    n_fact_vs_opinion -.-> n_probabilistic_thinking
    n_cognitive_biases -.-> n_identify_anchoring_availability
    n_cognitive_biases -.-> n_inversion
    n_mindware -.-> n_distinguish_declarative_procedural
    n_mindware -.-> n_compounding
    n_stoic_dichotomy_control -.-> n_apply_control_dichotomy
    n_multi_perspective_thinking -.-> n_steelman_opposing_view
    n_scientific_method -.-> n_evaluate_research_claim
    n_philosophy_synthesis -.-> n_philosophy_path_mastery
```

### 阶段复习与补救

第 5 章包含阶段复习，第 8 章（数学为第 14 章）是路径综合复习。阶段检查点：合上书，用三个检索钩子（最简单情形 / 基础不变量或模型 / 另一个语境）过一遍前五章的核心概念。卡住时先回到当前章的前置章节重读，再回到阶段复习或综合自测。

### 进度清单

- [ ] 01 思维框架：先搭架子再找答案
- [ ] 02 实事求是：从事实出发
- [ ] 03 认知偏见：判断的捷径何时会出错
- [ ] 04 心件：装在脑子里的工具
- [ ] 05 斯多葛：分清可控与不可控
- [ ] 06 多面共存思维：同时拿住几种视角
- [ ] 07 科学方法、逻辑与证据
- [ ] 08 哲学综合复习：基础、伦理与认识论
- [ ] 完成路径实践项目：思想（[完整简报](independent_capability.md#路径实践项目简报思想)）

## 社会

| 章 | 标题 | 难度 | 预计阅读 | 前置 | 检查点 |
|---|---|---|---|---|---|
| [01](society/01-money-from-where.md) | 货币从哪里来：从物物交换到信用 | foundational | 7 min | 无 | 解释货币作为信用 |
| [02](society/02-debt-and-promises.md) | 债务：把未来借到今天 | foundational | 7 min | [01-money-from-where.md](society/01-money-from-where.md) | 解释利息是时间的价格 |
| [03](society/03-financial-cycles.md) | 金融周期：繁荣为什么会转向收缩 | intermediate | 9 min | [02-debt-and-promises.md](society/02-debt-and-promises.md) | 解释周期转折点 |
| [04](society/04-double-entry-bookkeeping.md) | 复式记账：账平了，还会漏记吗？ | intermediate | 6 min | [03-financial-cycles.md](society/03-financial-cycles.md) | 解释会计等式 |
| [05](society/05-information-diffusion-history.md) | 信息传播史：从口传到网络 | intermediate | 7 min | [04-double-entry-bookkeeping.md](society/04-double-entry-bookkeeping.md) | 解释媒介变革 |
| [06](society/06-information-literacy.md) | 信息素养：在噪声中判断 | advanced | 6 min | [05-information-diffusion-history.md](society/05-information-diffusion-history.md) | 评估信息可信度 |
| [07](society/07-institutions-and-cooperation.md) | 制度与协作：社会如何解决问题 | advanced | 7 min | [06-information-literacy.md](society/06-information-literacy.md) | 解释制度设计 |
| [08](society/08-comprehensive-review.md) | 社会综合复习：从交易到制度 | advanced | 8 min | [07-institutions-and-cooperation.md](society/07-institutions-and-cooperation.md) | 社会路径综合掌握 |

```mermaid
flowchart TD
    n_money_origin["货币起源：从物物交换到信用"]
    n_transaction_costs["交易成本与交换媒介"]
    n_explain_money_as_credit["解释货币作为信用"]
    n_map_is_not_territory["地图不是疆域"]
    n_debt_and_interest["债务与利息：时间的价格"]
    n_promise_and_default["承诺与违约：信用体系的基础"]
    n_explain_interest_as_time_price["解释利息是时间的价格"]
    n_compounding["复利与累积"]
    n_credit_cycles["信贷周期：繁荣与收缩"]
    n_leverage_and_bubbles["杠杆与泡沫"]
    n_explain_cycle_turning_point["解释周期转折点"]
    n_inversion["逆向思考"]
    n_double_entry_bookkeeping["复式记账：每笔分录借贷合计相等"]
    n_accounting_equation["会计等式：资产 = 负债 + 权益"]
    n_explain_accounting_equation["解释会计等式"]
    n_first_principles["第一性原理"]
    n_information_diffusion["信息传播：从口传到算法"]
    n_media_evolution["媒介演变与筛选机制"]
    n_explain_media_shift["解释媒介变革"]
    n_scale_thinking["尺度思维"]
    n_information_literacy["信息素养：来源验证与交叉验证"]
    n_source_verification["来源验证与基础比率判断"]
    n_evaluate_information_credibility["评估信息可信度"]
    n_probabilistic_thinking["概率思维"]
    n_institutions["制度：解决集体行动问题"]
    n_cooperation_and_trust["协作与信任：公共品与博弈"]
    n_explain_institution_design["解释制度设计"]
    n_society_synthesis["社会系统整合：从交易到制度"]
    n_society_path_mastery["社会路径综合掌握"]
    n_money_origin -.-> n_transaction_costs
    n_transaction_costs --> n_debt_and_interest
    n_debt_and_interest -.-> n_promise_and_default
    n_debt_and_interest --> n_credit_cycles
    n_credit_cycles -.-> n_leverage_and_bubbles
    n_credit_cycles --> n_double_entry_bookkeeping
    n_double_entry_bookkeeping -.-> n_accounting_equation
    n_double_entry_bookkeeping --> n_information_diffusion
    n_information_diffusion -.-> n_media_evolution
    n_information_diffusion --> n_information_literacy
    n_information_literacy -.-> n_source_verification
    n_information_literacy --> n_institutions
    n_institutions -.-> n_cooperation_and_trust
    n_institutions --> n_society_synthesis
    n_money_origin -.-> n_explain_money_as_credit
    n_debt_and_interest -.-> n_explain_interest_as_time_price
    n_credit_cycles -.-> n_explain_cycle_turning_point
    n_double_entry_bookkeeping -.-> n_explain_accounting_equation
    n_information_diffusion -.-> n_explain_media_shift
    n_information_literacy -.-> n_evaluate_information_credibility
    n_institutions -.-> n_explain_institution_design
    n_society_synthesis -.-> n_society_path_mastery
    n_money_origin -.-> n_map_is_not_territory
    n_debt_and_interest -.-> n_compounding
    n_credit_cycles -.-> n_inversion
    n_double_entry_bookkeeping -.-> n_first_principles
    n_information_diffusion -.-> n_scale_thinking
    n_information_literacy -.-> n_probabilistic_thinking
    n_institutions -.-> n_first_principles
    n_society_synthesis -.-> n_map_is_not_territory
```

### 阶段复习与补救

第 5 章包含阶段复习，第 8 章（数学为第 14 章）是路径综合复习。阶段检查点：合上书，用三个检索钩子（最简单情形 / 基础不变量或模型 / 另一个语境）过一遍前五章的核心概念。卡住时先回到当前章的前置章节重读，再回到阶段复习或综合自测。

### 进度清单

- [ ] 01 货币从哪里来：从物物交换到信用
- [ ] 02 债务：把未来借到今天
- [ ] 03 金融周期：繁荣为什么会转向收缩
- [ ] 04 复式记账：账平了，还会漏记吗？
- [ ] 05 信息传播史：从口传到网络
- [ ] 06 信息素养：在噪声中判断
- [ ] 07 制度与协作：社会如何解决问题
- [ ] 08 社会综合复习：从交易到制度
- [ ] 完成路径实践项目：社会（[完整简报](independent_capability.md#路径实践项目简报社会)）

## 人生

| 章 | 标题 | 难度 | 预计阅读 | 前置 | 检查点 |
|---|---|---|---|---|---|
| [01](life/01-abz-planning.md) | ABZ 理论：为不确定准备三种计划 | foundational | 7 min | 无 | 设计 ABZ 计划 |
| [02](life/02-iceberg-model.md) | 冰山模型：看见水面下的部分 | foundational | 8 min | [01-abz-planning.md](life/01-abz-planning.md) | 识别隐藏结构 |
| [03](life/03-cognitive-breakthrough.md) | 认知突围：拆掉看不见的边界 | intermediate | 6 min | [02-iceberg-model.md](life/02-iceberg-model.md) | 识别认知边界 |
| [04](life/04-after-action-review.md) | 复盘：从经历中提取知识 | intermediate | 8 min | [03-cognitive-breakthrough.md](life/03-cognitive-breakthrough.md) | 进行复盘 |
| [05](life/05-leadership.md) | 领导力：影响他人与承担责任 | intermediate | 8 min | [04-after-action-review.md](life/04-after-action-review.md) | 解释无头衔的领导力 |
| [06](life/06-knowledge-types-and-gaps.md) | 知识类别与知识沟：知道自己知道什么 | advanced | 7 min | [05-leadership.md](life/05-leadership.md) | 区分显性与隐性知识 |
| [07](life/07-happiness-relationships-meaning.md) | 幸福、关系与意义：生活的三个支点 | advanced | 8 min | [06-knowledge-types-and-gaps.md](life/06-knowledge-types-and-gaps.md) | 评估生活平衡 |
| [08](life/08-comprehensive-review.md) | 人生综合复习：把选择放回时间里 | advanced | 9 min | [07-happiness-relationships-meaning.md](life/07-happiness-relationships-meaning.md) | 整合人生路径概念 |

```mermaid
flowchart TD
    n_abz_planning["ABZ 计划"]
    n_iceberg_model["冰山模型"]
    n_cognitive_boundary["认知边界"]
    n_after_action_review["复盘四步"]
    n_leadership_responsibility["领导力与责任"]
    n_knowledge_types_and_gaps["知识类别与知识沟"]
    n_happiness_relationships_meaning["幸福、关系与意义"]
    n_comprehensive_life_review["人生综合复习"]
    n_probabilistic_thinking["概率思维"]
    n_inversion["逆向思维"]
    n_map_is_not_territory["地图不是疆域"]
    n_first_principles["第一性原理"]
    n_compounding["复利思维"]
    n_marginal_thinking["边际思维"]
    n_design_abz_plan["设计 ABZ 计划"]
    n_identify_hidden_structure["识别隐藏结构"]
    n_identify_cognitive_boundary["识别认知边界"]
    n_conduct_after_action_review["进行复盘"]
    n_explain_leadership_without_authority["解释无头衔的领导力"]
    n_distinguish_explicit_tacit_knowledge["区分显性与隐性知识"]
    n_evaluate_life_balance["评估生活平衡"]
    n_integrate_life_path_concepts["整合人生路径概念"]
    n_abz_planning --> n_iceberg_model
    n_iceberg_model --> n_cognitive_boundary
    n_cognitive_boundary --> n_after_action_review
    n_after_action_review --> n_leadership_responsibility
    n_leadership_responsibility --> n_knowledge_types_and_gaps
    n_knowledge_types_and_gaps --> n_happiness_relationships_meaning
    n_happiness_relationships_meaning --> n_comprehensive_life_review
    n_probabilistic_thinking -.-> n_abz_planning
    n_inversion -.-> n_cognitive_boundary
    n_map_is_not_territory -.-> n_iceberg_model
    n_first_principles -.-> n_cognitive_boundary
    n_compounding -.-> n_after_action_review
    n_marginal_thinking -.-> n_happiness_relationships_meaning
```

### 阶段复习与补救

第 5 章包含阶段复习，第 8 章（数学为第 14 章）是路径综合复习。阶段检查点：合上书，用三个检索钩子（最简单情形 / 基础不变量或模型 / 另一个语境）过一遍前五章的核心概念。卡住时先回到当前章的前置章节重读，再回到阶段复习或综合自测。

### 进度清单

- [ ] 01 ABZ 理论：为不确定准备三种计划
- [ ] 02 冰山模型：看见水面下的部分
- [ ] 03 认知突围：拆掉看不见的边界
- [ ] 04 复盘：从经历中提取知识
- [ ] 05 领导力：影响他人与承担责任
- [ ] 06 知识类别与知识沟：知道自己知道什么
- [ ] 07 幸福、关系与意义：生活的三个支点
- [ ] 08 人生综合复习：把选择放回时间里
- [ ] 完成路径实践项目：人生（[完整简报](independent_capability.md#路径实践项目简报人生)）

## 实践

| 章 | 标题 | 难度 | 预计阅读 | 前置 | 检查点 |
|---|---|---|---|---|---|
| [01](common-sense/01-balanced-life.md) | 平衡生活：能量、节奏与取舍 | foundational | 8 min | 无 | 解释能量管理与时间管理的区别 |
| [02](common-sense/02-second-brain.md) | 第二大脑：把记忆交给系统 | foundational | 9 min | [01-balanced-life.md](common-sense/01-balanced-life.md) | 设计一个收集系统 |
| [03](common-sense/03-writing-to-think.md) | 写作：把想法说清楚 | intermediate | 8 min | [02-second-brain.md](common-sense/02-second-brain.md) | 重构一段文字 |
| [04](common-sense/04-collaboration.md) | 小组协作：让分工可追踪 | intermediate | 8 min | [03-writing-to-think.md](common-sense/03-writing-to-think.md) | 设计一个交接流程 |
| [05](common-sense/05-authenticity.md) | 真实性：做自己与值得信赖 | intermediate | 10 min | [04-collaboration.md](common-sense/04-collaboration.md) | 识别真实性的张力 |
| [06](common-sense/06-tools-and-attention.md) | 信息与工具：不被工具牵着走 | advanced | 8 min | [05-authenticity.md](common-sense/05-authenticity.md) | 审计你的注意力 |
| [07](common-sense/07-life-systems.md) | 生活系统：习惯、环境与选择 | advanced | 7 min | [06-tools-and-attention.md](common-sense/06-tools-and-attention.md) | 设计习惯环境 |
| [08](common-sense/08-comprehensive-review.md) | 实践综合复习：把方法放回日常 | advanced | 9 min | [07-life-systems.md](common-sense/07-life-systems.md) | 设计个人日常系统 |

```mermaid
flowchart TD
    n_energy_management["能量管理"]
    n_marginal_thinking["边际思维"]
    n_explain_energy_vs_time["解释能量管理与时间管理的区别"]
    n_external_memory["外部记忆系统"]
    n_compounding["复利"]
    n_design_a_capture_system["设计一个收集系统"]
    n_writing_as_thinking["写作即思考"]
    n_first_principles["第一性原理"]
    n_restructure_a_paragraph["重构一段文字"]
    n_collaboration_interfaces["协作接口"]
    n_map_is_not_territory["地图不是疆域"]
    n_design_a_handoff_protocol["设计一个交接流程"]
    n_authenticity_consistency["真实性与一致性"]
    n_inversion["逆向思维"]
    n_identify_authenticity_tension["识别真实性的张力"]
    n_attention_economics["注意力经济"]
    n_audit_your_attention["审计你的注意力"]
    n_habit_loops["习惯回路"]
    n_design_a_habit_environment["设计习惯环境"]
    n_life_system_integration["生活系统整合"]
    n_design_a_personal_daily_system["设计个人日常系统"]
    n_energy_management --> n_external_memory
    n_external_memory --> n_writing_as_thinking
    n_writing_as_thinking --> n_collaboration_interfaces
    n_collaboration_interfaces --> n_authenticity_consistency
    n_authenticity_consistency --> n_attention_economics
    n_attention_economics --> n_habit_loops
    n_habit_loops --> n_life_system_integration
    n_marginal_thinking -.-> n_energy_management
    n_map_is_not_territory -.-> n_energy_management
    n_map_is_not_territory -.-> n_external_memory
    n_compounding -.-> n_external_memory
    n_first_principles -.-> n_writing_as_thinking
    n_inversion -.-> n_writing_as_thinking
    n_first_principles -.-> n_collaboration_interfaces
    n_map_is_not_territory -.-> n_collaboration_interfaces
    n_inversion -.-> n_authenticity_consistency
    n_map_is_not_territory -.-> n_authenticity_consistency
    n_marginal_thinking -.-> n_attention_economics
    n_inversion -.-> n_attention_economics
    n_compounding -.-> n_habit_loops
    n_first_principles -.-> n_habit_loops
    n_marginal_thinking -.-> n_life_system_integration
    n_map_is_not_territory -.-> n_life_system_integration
    n_compounding -.-> n_life_system_integration
    n_explain_energy_vs_time -.-> n_energy_management
    n_design_a_capture_system -.-> n_external_memory
    n_restructure_a_paragraph -.-> n_writing_as_thinking
    n_design_a_handoff_protocol -.-> n_collaboration_interfaces
    n_identify_authenticity_tension -.-> n_authenticity_consistency
    n_audit_your_attention -.-> n_attention_economics
    n_design_a_habit_environment -.-> n_habit_loops
    n_design_a_personal_daily_system -.-> n_life_system_integration
```

### 阶段复习与补救

第 5 章包含阶段复习，第 8 章（数学为第 14 章）是路径综合复习。阶段检查点：合上书，用三个检索钩子（最简单情形 / 基础不变量或模型 / 另一个语境）过一遍前五章的核心概念。卡住时先回到当前章的前置章节重读，再回到阶段复习或综合自测。

### 进度清单

- [ ] 01 平衡生活：能量、节奏与取舍
- [ ] 02 第二大脑：把记忆交给系统
- [ ] 03 写作：把想法说清楚
- [ ] 04 小组协作：让分工可追踪
- [ ] 05 真实性：做自己与值得信赖
- [ ] 06 信息与工具：不被工具牵着走
- [ ] 07 生活系统：习惯、环境与选择
- [ ] 08 实践综合复习：把方法放回日常
- [ ] 完成路径实践项目：实践（[完整简报](independent_capability.md#路径实践项目简报实践)）

## 自然

| 章 | 标题 | 难度 | 预计阅读 | 前置 | 检查点 |
|---|---|---|---|---|---|
| [01](nature/01-systems-beauty.md) | 系统之美：看见反馈回路 | foundational | 9 min | 无 | 识别反馈回路 |
| [02](nature/02-complexity.md) | 复杂性：从局部规则到整体涌现 | foundational | 6 min | [01-systems-beauty.md](nature/01-systems-beauty.md) | 解释涌现现象 |
| [03](nature/03-ant-mill.md) | 蚂蚁旋涡：群体行为的陷阱 | intermediate | 6 min | [02-complexity.md](nature/02-complexity.md) | 识别群体陷阱 |
| [04](nature/04-network-science.md) | 网络科学：连接怎样影响传播 | intermediate | 7 min | [03-ant-mill.md](nature/03-ant-mill.md) | 分析传播模式 |
| [05](nature/05-map-is-not-territory.md) | 地图不是疆域：模型与真实 | intermediate | 10 min | [04-network-science.md](nature/04-network-science.md) | 评估模型边界 |
| [06](nature/06-domino-effect-physics.md) | 多米诺效应与物理基础：能量、力与临界 | advanced | 6 min | [05-map-is-not-territory.md](nature/05-map-is-not-territory.md) | 解释多米诺物理 |
| [07](nature/07-epidemics-evolution-biology.md) | 流行病、演化与生物基础：传播、选择与适应 | advanced | 8 min | [06-domino-effect-physics.md](nature/06-domino-effect-physics.md) | 解释 R0 与自然选择 |
| [08](nature/08-comprehensive-review.md) | 自然综合复习：物理、生物与复杂性 | advanced | 9 min | [07-epidemics-evolution-biology.md](nature/07-epidemics-evolution-biology.md) | 综合自然路径 |

```mermaid
flowchart TD
    n_feedback_loops["反馈回路：正反馈与负反馈"]
    n_stocks_and_flows["存量与流量"]
    n_identify_feedback_loop["识别反馈回路"]
    n_map_is_not_territory["地图不是疆域"]
    n_compounding["复利思维"]
    n_emergence["涌现：整体大于部分之和"]
    n_self_organization["自组织：没有指挥的秩序"]
    n_explain_emergence["解释涌现现象"]
    n_scale_thinking["尺度思维"]
    n_ant_mill["蚂蚁旋涡：正反馈陷阱"]
    n_positive_feedback_trap["正反馈陷阱"]
    n_identify_collective_trap["识别群体陷阱"]
    n_inversion["逆向思维"]
    n_network_structure["网络结构：节点、边与度"]
    n_centrality["中心度与枢纽"]
    n_weak_ties["弱连接的力量"]
    n_analyze_spread_pattern["分析传播模式"]
    n_probabilistic_thinking["概率思维"]
    n_model_reality_gap["模型与现实的差距"]
    n_abstraction["抽象与简化"]
    n_evaluate_model_limits["评估模型边界"]
    n_first_principles["第一性原理"]
    n_domino_effect["多米诺效应"]
    n_energy_transfer["能量传递与力矩"]
    n_critical_point["临界点"]
    n_explain_domino_physics["解释多米诺物理"]
    n_epidemic_spread["流行病传播"]
    n_natural_selection["自然选择"]
    n_r0["基本传染数 R0"]
    n_explain_r0_and_selection["解释 R0 与自然选择"]
    n_path_integration["路径整合：循环因果"]
    n_synthesize_nature["综合自然路径"]
    n_feedback_loops --> n_emergence
    n_emergence --> n_ant_mill
    n_ant_mill --> n_network_structure
    n_network_structure --> n_model_reality_gap
    n_model_reality_gap --> n_domino_effect
    n_domino_effect --> n_epidemic_spread
    n_epidemic_spread --> n_path_integration
    n_stocks_and_flows -.-> n_feedback_loops
    n_identify_feedback_loop -.-> n_feedback_loops
    n_map_is_not_territory -.-> n_feedback_loops
    n_compounding -.-> n_feedback_loops
    n_self_organization -.-> n_emergence
    n_explain_emergence -.-> n_emergence
    n_scale_thinking -.-> n_emergence
    n_positive_feedback_trap -.-> n_ant_mill
    n_identify_collective_trap -.-> n_ant_mill
    n_inversion -.-> n_ant_mill
    n_centrality -.-> n_network_structure
    n_weak_ties -.-> n_network_structure
    n_analyze_spread_pattern -.-> n_network_structure
    n_probabilistic_thinking -.-> n_network_structure
    n_abstraction -.-> n_model_reality_gap
    n_evaluate_model_limits -.-> n_model_reality_gap
    n_first_principles -.-> n_model_reality_gap
    n_energy_transfer -.-> n_domino_effect
    n_critical_point -.-> n_domino_effect
    n_explain_domino_physics -.-> n_domino_effect
    n_natural_selection -.-> n_epidemic_spread
    n_r0 -.-> n_epidemic_spread
    n_explain_r0_and_selection -.-> n_epidemic_spread
    n_synthesize_nature -.-> n_path_integration
    n_positive_feedback_trap -.-> n_feedback_loops
    n_critical_point -.-> n_model_reality_gap
    n_r0 -.-> n_network_structure
```

### 阶段复习与补救

第 5 章包含阶段复习，第 8 章（数学为第 14 章）是路径综合复习。阶段检查点：合上书，用三个检索钩子（最简单情形 / 基础不变量或模型 / 另一个语境）过一遍前五章的核心概念。卡住时先回到当前章的前置章节重读，再回到阶段复习或综合自测。

### 进度清单

- [ ] 01 系统之美：看见反馈回路
- [ ] 02 复杂性：从局部规则到整体涌现
- [ ] 03 蚂蚁旋涡：群体行为的陷阱
- [ ] 04 网络科学：连接怎样影响传播
- [ ] 05 地图不是疆域：模型与真实
- [ ] 06 多米诺效应与物理基础：能量、力与临界
- [ ] 07 流行病、演化与生物基础：传播、选择与适应
- [ ] 08 自然综合复习：物理、生物与复杂性
- [ ] 完成路径实践项目：自然（[完整简报](independent_capability.md#路径实践项目简报自然)）

回到总入口，见[导言](introduction.md)。想查模型与价值观，见[思维模型](mental_models.md)与[价值观](values.md)。
