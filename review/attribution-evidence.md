# T461 两条归因怎样处理

每种语言最后两条 open 均换用能直接核查的依据，列为 related、replace。原稿对应的两条引文仍不宜使用。零条 open 只表示每条差异已有处理记录，当时的 13 条 related 均不能当作原出处已经证实。

## 谁把思考工具称为心件？

[日本国立国会图书馆的 2009 年书目](https://ndlsearch.ndl.go.jp/en/books/R100000002-I000010631925)列出的副题是 *Why Schools and Cultures Count*。没有找到原稿思想 04 所写的 *Can We Educate Ourselves?*。即使修正副题，书目也不能证明谁提出了这个词。

[斯坦诺维奇的文章](https://www.keithstanovich.com/Site/Research_on_Reasoning_files/Stanovich_IQ-Tests-Miss_SAM09.pdf#page=4)明确将 mindware 归给戴维·珀金斯。P09.mindware 只转述这项归名，首次发表的时间未确定。P09.schools 仍用尼斯贝特目录定位学校教育话题。

[思想 09 中文](../src/zh/philosophy/09-comprehensive-review.md)和[英文](../src/en/philosophy/09-comprehensive-review.md)先问读者会怎样设计下一题，再给校队案例。自发询问落选者、比较两组的分母、检查体能差异是三个可以分开观察的动作。只在提醒后答对，无法据此预言下一次能独立调用，更无法推断一般智力上升。

## 为什么最后能追上？

重查 [OECD 2017 原书](https://www.oecd.org/content/dam/oecd/en/publications/reports/2017/11/understanding-financial-accounts_g1g8072a/9789264281288-en.pdf#page=7)目录和全文，compound growth 和 compound interest 均未检索到。维持 T374 撤下原归因的决定。M03.compound 按 [OpenStax 第 6.1 节](https://openstax.org/books/college-algebra-2e/pages/6-1-exponential-functions)核对利息继续生息的定义。账户和积分算例由本书构造。

[数学 03 中文](../src/zh/math/03-exponential-growth.md)和[英文](../src/en/math/03-exponential-growth.md)新增一天增量领先、总量仍落后的例子。以下推导独立于两本书。正起点 a，固定增长率 r > 0，第 n 次增加量 d(n) = ar(1+r)^(n−1)，n 从 1 开始。相邻增加量之差为 r d(n) ≥ ar² > 0。因此 d(n) ≥ ar + (n−1)ar²，迟早大于任意固定日增量 c。一旦超过，每天至少追回首次超过时的正差，故任何有限差距都会消失。若 r = 0 或增长封顶，这一步就失去保证。

两条数列都从 1 开始时，翻倍方案第 7 天增加 64，第 8 天增加 128。相对每天加 100 的方案，差距先扩大再缩小。第 9 天仍落后 389，第 10 天领先 23。测试用整数逐日检查首次领先时间，并用分数复算另一个例子中第三天的 2.9 差距。有限算例测试不能代替上面的一般证明。
