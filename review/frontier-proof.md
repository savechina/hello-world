# T473 把命题、推导和观察分开

## 图上能走通，消息就能送到吗？

[剑桥大学出版社书前页](https://assets.cambridge.org/97811070/76266/frontmatter/9781107076266_frontmatter.pdf#page=3)列 *Network Science*，Albert-László Barabási，Márton Pósfai 参与，2016 年初版。这与原稿自然前沿正文书目一致，页首的 *Networks: The Small World Revolution* 未核实，保留 related。

Nfr.degree 依据[第 2 章](https://www.networksciencebook.com/chapter/2/)的度和路径概念。Nfr.order 依据 [Holme 与 Saramäki 的时序网络综述](https://arxiv.org/pdf/1108.1780#page=7)关于按时间顺序可达的讨论。两处来源各有用途。例题自己构造，采用简单无向图、会面时刻互异、相邻者只见一次、消息保留到当天结束且知情者必转告的约定。

[中文](../src/zh/nature/frontier.md)与[英文](../src/en/nature/frontier.md)先让读者排出两种日程。四个点串成一条链，起点的消息只能依次经过三条边。任意一条边若在消息到达前就用掉，当天便没有第二次机会。因此六种顺序中恰有一种能送到终点。脚本独立枚举这六种排列，结论仅对题设成立。改变会面次数或允许另发短信需要重算。

### 查总数会漏掉什么

[《网络科学》第二章](https://www.networksciencebook.com/chapter/2/)式 2.1 附近的一句举例，先指 2 和 4 之间的边，后半句却把一次计数落在 1 上。这里只记录本轮看到的在线文字，不推断每版都如此，也不把本地核算称为出版社勘误。度的定义和总数的等式本身成立。

把本书的四条边逐一涂色，各在两头落一笔。1–2、1–3、2–3、2–4 给出 2、3、2、1。如果最后一条按 1–4 记，变成 3、2、2、1。两个向量合计都是八，也有相同的度分布。只检查总数和分布，会把 1 号当成邻居最多的人。要找对人，沿着原图数 1 号和 2 号各有几条直接的线。不能由此决定消息何时到达。

## 证明通过，原题成立吗？

- P03.kernel 补回[原稿引用的 Lean 内核文档](https://lean-lang.org/doc/reference/latest/External-Kernels/)。内核检查核心理论中的形式证明。独立实现可以复核，但不能代替核对原题。[中文](../src/zh/philosophy/03-evidence-and-science.md#校刊调查证明了什么)与[英文](../src/en/philosophy/03-evidence-and-science.md#what-did-the-school-survey-prove)举出范围从整数缩成正整数的例子。零是反例，负整数虽被遗漏，平方仍为正。
- Pfr.audit 依据[验证 Lean 证明](https://lean-lang.org/doc/reference/latest/ValidatingProofs/)与[公理说明](https://lean-lang.org/doc/reference/latest/Axioms/)。检查实际命题、依赖的公理及证明缺口。未见 sorryAx 仍须检查自定义公理等依赖。[AlphaProof](https://www.nature.com/articles/s41586-025-09833-y)是应用案例，[Bastounis 等人的预印本](https://arxiv.org/abs/2610.08144)讨论翻译风险，两者均不能代替技术文档。
- [思想前沿中文](../src/zh/philosophy/frontier.md)与[英文](../src/en/philosophy/frontier.md)原先提及校刊调查，所链接章节却缺少此例。补写的案例假设全校 500 人，100 名不同的受访者中 80 人赞成。余下 400 人中，赞成人数可取 0 至 400 的任一整数。故全校比例可能从 16% 到 96%，只有另有 320 人赞成时才是 80%。这是由已知计数得到的可能范围，不是抽样置信区间。未赋予各种结果相同概率。

## 验证范围

来源检查新增 Nfr 和 Pfr 定位自然、思想前沿。检查每条指定主张的书目、正文和同段限制，另测将限制错配到其他段落时会拒绝。浏览器从思想前沿点击链接，检查实际命中的小节和折叠练习。本轮用 Python 对有限模型穷举，没有运行 Lean，也没有收集真实调查或读者数据。
