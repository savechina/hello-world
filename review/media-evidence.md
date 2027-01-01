# 从传播渠道追到独立证据

原稿社会第 5、6 章合入[社会第 7 章](../src/zh/society/07-information-media-and-networks.md)（[英文](../src/en/society/07-information-media-and-networks.md)）。本轮核对四个问题，编号对应[外部记录](sources.json)。

| 问题 | 证据 | 推断边界 |
|---|---|---|
| S07.print 早期印本说明什么 | [美国国会图书馆](https://blogs.loc.gov/preservation/2023/05/jikji-gutenberg/)列出 1377 年清州《直指》和约 1455 年美因茨《圣经》。 | 《直指》早于古腾堡出生，排除古腾堡最早用金属活字印书。年代先后无法确定两地是否有技术传承。 |
| S07.lateral 横向阅读的研究测了什么 | [2017 年报道](https://news.stanford.edu/stories/2017/10/fact-checkers-outperform-historians-evaluating-online-information)介绍研究。[2019 年期刊摘要](https://eric.ed.gov/?id=EJ1262001)列出 10 位专业核查员、10 位历史学者和 25 位斯坦福本科生的出声思考任务。 | 两个页面对应同一研究，不能计成两次实验。组间差异不能量出初三读者练一次的效果。 |
| S07.sharing 转发说明相信吗 | [Pennycook 与 Rand 的综述](https://pubmed.ncbi.nlm.nih.gov/33736957/)区分相信与分享。 | 一个人可能转发求证。只看转发次数无法识别具体动机。 |
| S07.bits 信息量能判断真假吗 | [香农原文](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf)引言限定通信问题，第六节给出连续性、等可能时的单调性和分步选择的加权规则。 | 八个等可能结果需要三比特。已知真实结果时，如实重播不减少关于结果的不确定性。播报本身可能出错，应另查来源。 |

[馆藏书目](https://library.rtc.bt/cgi-bin/koha/opac-ISBDdetail.pl?biblionumber=7304)列出布里格斯和伯克 2009 年第三版，前版为 2005 年。原稿将 2009 年与第二版并列，无法确认实际使用哪版，保留 related。年表按能追溯的实物和事件重建。先核[古腾堡的出生年代](https://www.loc.gov/exhibits/bibles/the-gutenberg-bible.html)，因为两件印本的先后不能单独排除他早年另印过书。再对照[电报纸带](https://www.loc.gov/item/mcc.019/)、[电话演示](https://www.loc.gov/everyday-mysteries/categories/technology/item/who-is-credited-with-inventing-the-telephone)、[选举广播](https://blogs.loc.gov/now-see-hear/2018/10/adventures-in-research-a-radio-drama-of-discovery/)及[万维网软件公开](https://home.cern/science/computing/the-birth-of-the-web/)。各行留下一个现有记录答不出的问题。旧稿把几项技术合在十九世纪末，不能说明广播节目的使用年代。

S07.telegraph 的[美国国会图书馆藏品说明](https://www.loc.gov/item/mcc.019/)区分四次记录和网页展示的那一条。去程两地各记录一次，回程也是。两端的时间可能重叠，箭头表示传递方向。四次记录有助于逐段定位抄错的字，不能当成四个独立报道。请接收者用自己的话复述是本书的核对办法，未把复述当作理解的充分证据。

## 两种检验

用四张等可能的签 A、A、B、C 复算。先问 A，平均要问 (1 + 1 + 2 + 2) / 4 = 1.5 次。先问 B，平均要问 (2 + 2 + 1 + 2) / 4 = 1.75 次。场馆分布未变，熵仍是 1.5 比特。测试分别计算问答次数和熵。

读者先独立写下图书馆案例的判断，再展开核对。观察读者是否查清馆员的依据、分开停留与入馆、提出可能推翻判断的新记录。若馆员的依据未知，就不能硬给独立来源计数。浏览器只查答案先隐藏、后可读。该题已收入本地候选稿，不计入未见题研究。

## 改变分母再试

- 四十人里八人没入群。只补印八张花四元，要能交到手上才算数。若四十人全在群里，三十六人已确认，补印四张只花两元。没回复的人也可能收到了。
- 旧题中八人赞成、十人回信、五十人受邀。原文回到[思想第三章](../src/zh/philosophy/03-evidence-and-science.md#随机抽到了谁最后又数了谁)，让读者选择能直接核实的标题。
- [条件概率](https://openstax.org/books/principles-data-science/pages/3-4-probability-theory)例把误报率的分母固定为未改期场次。换成每条提醒中有多少为真，就要用全部提醒作分母。十场真改期加九条误报，五十场加五条误报，得到 10/19 和 50/55。两组都误报了未改期场次的一成。
- 三张不同的等可能签有约 1.585 比特的熵。先问甲，再问乙，三张问答次数为一、二、二，平均 5/3 次。不能将分数比特当作每局实际问题数。
