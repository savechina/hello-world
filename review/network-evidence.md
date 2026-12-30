# 网络、地图与骨牌传播

原稿自然 04–06 对应[自然 06](../src/zh/nature/06-networks-and-contagion.md)、[自然 07](../src/zh/nature/07-models-and-uncertainty.md)、[社会 07](../src/zh/society/07-information-media-and-networks.md)及[思想 05](../src/zh/philosophy/05-knowledge-and-expertise.md)。[引文表](citations.tsv)保留原始署名以供追踪。[主张记录](sources.json)本轮新增九项，复查 N06.degree。

## 哪些关系可以省略

- N06.bridges。[欧拉档案 E53](https://scholarlycommons.pacific.edu/euler-works/53/)记录七桥问题。[史料分析](https://bibnum.publimath.fr/ACF/ACF23005.pdf#page=86)说明现代点线图和欧拉原图的差异。按本章的重画，七条边的端点共出现 14 次，四个点分别占 5、3、3、3 次。不能把四个奇数点全安排在一条路的两个端点。原稿《链接》的具体版本与页码仍待核。
- N06.degree。[Broido 与 Clauset](https://www.nature.com/articles/s41467-019-08746-5)比较了幂律与其他分布，包括对数正态分布。一个大枢纽不能确定尾部规律。N06 新拟的 7,200 个点里，度为 10、20、40 的分别有 576、144、36 个。每项人数乘上度的平方，都是 57,600。下一个可查的是度为 30 的人数。按这个乘积预测为 64，按相邻两点连直线得到 90。两条规则只用于预测指定几格，没有从这三格还原所有度数，也没有把指数 2 当作原论文对所有网络的设定。两个三角形和一个六人环还说明相同度分布可以有不同的连通性。
- S07.ties、S07.jobs。[Granovetter 第 1361 页](https://pdodds.w3.uvm.edu/files/papers/others/1973/granovetter1973.pdf#page=3)给出多维定义。[LinkedIn 研究](https://pubmed.ncbi.nlm.nih.gov/36107999/)随机改变推荐方式，按共同联系人或互动强度衡量关系时结果有差异。不能据此排出适用于所有行业的交友顺序。
- N07.map、N07.predict。[一般语义学研究所摘录](https://www.generalsemantics.org/event-4967707)定位到 1933 年原书第 58 页。地图可保留换乘关系而失去比例。原稿所署 Epstein 题名未核实，另用作者 2008 年的[《为什么建模？》](https://www.jasss.org/11/4/12.html)区分解释与预测。等灯四分钟是书中的假设。补上等待正好解释一次行程，还要记录下一次出行来检验预测。
- P05.rain。[美国国家气象局术语表](https://forecast.weather.gov/glossary.php?word=probability+of+precipitation)指定地点和时段。山上的降水记录无法替代学校的观察。

## 先检查能不能传，再算速度

[Wiley 第二版书目](https://www.wiley.com/en-gb/shop/general-physics/the-flying-circus-of-physics-2nd-edition-p-9780471762737)署名 Jearl Walker。[爱荷华大学演示说明](https://instructional-resources.physics.uiowa.edu/3b3920-frequency-sound-waves-dominoes)指向第 34 页 1.68。旧条目中的 James 误署只留作校勘记录。未直接查阅该页全文，未用它证明速度公式。

1. N06.speed。[van Leeuwen 期刊论文](https://doi.org/10.1119/1.3406154)与[作者预印本](https://arxiv.org/abs/physics/0401018)按版本区分。[期刊目录记录](https://ntb.jinr.ru/arch10/sw45.html)确认 2010 年卷页。单牌角速度、每秒跨过的间隔数和波前线速度是三种量。测距离用相邻牌对应点间距，判断能否碰到用两面间的净空隙。
2. N06.scale。[Sun 2020 年论文](https://doi.org/10.1063/5.0017928)给出近似拟合。例题把厚度、空隙、高度都乘四，厚度乘空隙再除高度所得的长度变为四倍。若系数和重力不变，速度比为四的平方根，即二。0.5 米每秒是设定，1 米每秒是条件预测。未重拟合原始数据。
3. N06.friction。[2022 年离散元模拟](https://journals.aps.org/prapplied/abstract/10.1103/PhysRevApplied.17.064021)分别改变牌间和桌面摩擦，只有部分参数能维持稳定波前。若只增大净空隙直到超过牌高，固定支点模型连直接接触都无法实现。

4. N06.pivot、N06.torque。结合[无滑动模型](https://arxiv.org/pdf/physics/0401018)和[力臂的定义](https://openstax.org/books/university-physics-volume-1/pages/10-6-torque)，另作[截面图](../src/images/domino-gap.svg)。第一块牌高 10 厘米、厚 2 厘米，下一块同高，图上每厘米 22 个单位。净空隙 10 厘米时，A 在桌面，B 高 2 厘米，原来的整个顶边可与下一块牌重合。即使假设力水平，作用在 A 和 B 的力矩也不同。改为 10.1 厘米，半径平方 104 虽大于 102.01，后上角仍够不到。[证明](proofs/real/Mathematics.lean)限定原前下角固定、地面不可穿过，不把接触点指定为冲量的作用点。无滑动是建模假设，纸牌试验中要另记滑动和变形。

自动检查复算七桥奇偶性和相似放大的速度比。浏览器检查公式和答案能否展开。实际物理实验、独立复核及真实读者迁移均未由这些检查覆盖。
