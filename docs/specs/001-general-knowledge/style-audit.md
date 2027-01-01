# 双语写作审计 · 2027-01-01

> [Phase 206](tasks.md#phase-206) 复审已重新打开 13 项任务。下文保留各轮记录，当前验收以复审清单为准。

基线为 `c5130ad` 的根目录 `src/`。本轮扫描中英文各 74 个 Markdown 文件，逐段抽查下列问题。行号指基线版本。全书逐页语义复核仍由 T947 跟踪。以下 A1–A4 保留基线审计记录；Phase 206 已将对应改写入正文，逐题证据、改前/改后指令与负例见 [voice-review.md](voice-review.md) 与 [Phase 206 验证记录](quickstart.md#phase-206--post-edit-verification-2027-01-01)。

## A1 · 题干提前给出了要找的资料 · P1

[中文](../../../src/zh/learning_path.md#L2651)和[英文](../../../src/en/learning_path.md#L2651)都要求比较 1/1 和 6/12。第 2659 行才说明两份稿子各有 1 处和 12 处错误是一个假设。读者已经看见分母，无法再据此判断他能否自己想到查总数。

建议先问“两次校对各用半小时，早晨漏了一处，晚上漏了六处。明天你打算什么时候校对？做决定前还想查什么？”英文可写作 “You spent half an hour on each draft. You missed one typo in the morning and six at night. When would you proofread tomorrow? What else would you check before deciding?”

保留独立作答和标记疑点的机会。首次回答后再假设两稿各有 1 处和 12 处错，让读者算出漏错率分别为 100% 和 50%。核对时仍要说明稿件难度等因素，不能由此断定哪个时段更好。若标题或紧邻的提示先说出分母，复查仍不通过。

## A2 · 平均数被写成逐例要求 · P1

[中文](../../../src/zh/learning_path.md#L1267)要求标清“每一例带进下一代的那次流动”，[英文](../../../src/en/learning_path.md#L1267)也要求逐例画出流向。题目只给了平均数，无法还原逐例关系。可请读者画出一种符合条件的情形，并说明还有没有别的画法。核对时接受 2、0、1、1、1、1、1、1，总数仍为 8。两种语言都要区分新增人数稳定与传播停止。

## A3 · 重复指令挤占了判断空间 · P2

按文件逐字统计，中文“先独立作答，圈出最拿不准的一步”出现 64 次。英文 “Answer unaided, mark the least certain step” 出现 45 次，“Work alone, mark the step” 出现 19 次。两边都覆盖数学 5 章，另五条路径各 9 章，以及学习路径的 14 张卡。重复本身不判错，独立入口可能需要重述操作。

[海报题](../../../src/zh/learning_path.md#L1980)问过“什么时候换方案”，末尾再问几点。[英文](../../../src/en/learning_path.md#L1980)也重复了决定时间的要求。保留一次提问，核对能否从回答看出何时放弃打印、还剩多少时间手绘。检查 [匹配逻辑](../../../scripts/check_reconstruction.py#L78) 时要确保删改套句不会让新条件逃过比对。

## A4 · 编辑说明和直译妨碍理解 · P2

[中文](../../../src/zh/learning_path.md#L2611)和[英文](../../../src/en/learning_path.md#L2611)先解释八组题中哪一组回到第八章。建议保留章节链接，直接从下一段的换厅通知开始，让读者判断工具改动了哪场。另见 [Craft 09](../../../src/en/craft/09-deliver-and-review.md#L171) 的 “an unread person”。应明确为 “someone who hasn’t read this chapter”。后者沿用 T942。

## 复核记录

沿用 T940 的记录，每处注明中英文位置、遮住答案时读者知道什么、还要作出什么判断、保留或改写的理由、反馈位置与复查结果。单语入口注明适用范围。按[规范](spec.md#recurring-bilingual-voice-review)复核，未解决项见[任务清单](tasks.md)。逐题与全页记录见 [T940/T947 双语复核](voice-review.md)。本次扫描没有测量真实读者表现。

## 写作方法与适用边界

《21世纪写作指南》有相近的中文书名。以下按作者区分。复核依据为作者公开文章、出版方介绍与用户提供的文章摘要，未逐页核对中译本。

| 来源 | 用在本书的哪一步 | 评审时怎样检查 |
|---|---|---|
| 史蒂芬·平克《风格感觉》及[作者谈知识的诅咒](https://stevenpinker.com/files/pinker/files/documents/the-source-of-bad-writing.pdf) | 找出熟手默认知道的条件 | 初次还书的人看得见哪些东西？他怎么知道“旁边”指哪里？ |
| 托马斯、特纳《古典风格》及[出版方介绍](https://press.princeton.edu/books/paperback/9780691147437/clear-and-simple-as-the-truth) | 作者和读者共同观察，读者可以不同意作者 | 把两种摆法给读者看。删去替他宣布“你一定猜错了”的话。推测仍须说明依据与限度。 |
| 用户提供的 [Dan Koe 文章](https://letters.thedankoe.com/p/how-to-build-a-personal-brand-as)框架 | 从作者反复关心的问题出发，围绕少数想法换情境、试写不同开头 | 还书卡测指令是否清楚，剧社交班增加旧版追踪。看读者能否多做一次独立判断。传播量和商业回报不作为本书验收指标。 |
| [Purdue OWL 反向提纲](https://owl.purdue.edu/owl/general_writing/the_writing_process/reverse_outlining.html) | 写完后标出段意和段落作用 | 两段主题相同时，核对其中是否另有条件、推导、反例或必要复习，再决定删留。 |

### 手册自身的复核

- §2.1 原稿把结构说明重复成表格，还预设读者会猜“几十次”。已改用双语创造第四章可复查的场景，区分想象的摆法与真实观察。原文的单个效应量缺少适用范围，已移出示范。
- §2.3 原例把一切累积都称为复利。每年只存 100 元、没有利息，两年也能累积 200 元。若本金 100 元，年利率固定 10%，每年末利息并入本金且无其他收支，第二年利息为 110 × 10% = 11 元。已收窄示例并区分尝试前后的标题。
- §4.4–4.5 已补上保留理由、双稿比较和逐段核对。T947 复核时可将读者已有的材料、作者省略的条件、跨场景增加的判断写入原有记录。上述示范没有替代正文修订或真实试读。
