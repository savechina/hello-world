# What else could account for the result?

Work from the [unlabeled English questions](questions-en.md) or [中文题面](questions.md) before consulting this key. [The first comparison](models.md) often uses a typical error as its alternative. Here the alternative has to succeed under some conditions. Look for a change that would favor it or show that both methods work.

每行先按英文题意复算。在右栏，换成一条也有用的办法，写明它与本章模型分别能回答什么。两种办法都够用时，没必要排出高下。涉及取舍时先说清标准。先前的评分只适用于当时的任务。这里没有重新给模型打分，没有单独的读者表现数据，也没有独立专家结论。

## Mathematics

| Pair | Question | Reasoning from the prompt | 替代办法在哪儿管用，怎样区分 |
|---|---|---|---|
| M01 | 37 | With replacement and fresh mixing two of three balls are red. Without replacement one of two is red. The prompt leaves this open. | 有放回时可按固定概率重复抽取。若不放回，连续三次红就不可能。先查放回记录。 |
| M02 | 39 | If each delivery arrives before use and there is no starting reserve, A meets both daily needs. B falls two short on day one. | 两天后一次性交货，两家的总数与日均值都够用。改成逐日截止，再查缺口落在哪天。 |
| M03 | 41 | From three, the first two updates give six versus seven, then twelve versus eleven. The first lead is in round two. | 产量有硬上限时先截断。上限十若只限制翻倍的一方，原定反超就没发生。 |
| M04 | 6 | Divide the target by the start to get 81. Successive divisions by three give 27, 9, 3 and 1. Four rounds. | 逐轮列数同样能复核。让目标变为一百六十三，区分“恰达”与“至少达到”。 |
| M05 | 52 | A straight pole could lean. If both objects are vertical in parallel sunlight, each meter of shadow represents two thirds of a meter in height. Nine gives six. | 用已知竖直标杆再测。若光源近而两地光线方向不同，可分别量仰角，不能共用一个比。 |
| M06 | 10 | The lengths permit a triangle. The two smaller squares sum to 169 while the largest is 196. An exact right angle would require equality. | 成品可用可靠的直角尺直接比。只给三边时，比较平方和就能查。实测接近十三要带入误差。 |
| M07 | 38 | Cutting the span in half gives eight. With radius r in centimeters, 64 + (r−4)² = r². Cancel the squares to get 80 = 8r, so r = 10. | 有完好的弧线和三个点，可作两条中垂线找圆心。若第四点离圆心有异，先核圆弧假设和测量。 |
| M08 | 31 | For an unobstructed box, depths of one half and two both fit that front view. A unit cube contains a ball of diameter one, so turning cannot rescue the shallow case. | 只核对正面贴纸时，一幅正视图够用。检验实物能否装进去，再问深度、入口和隔板。 |
| M09 | 1 | Tian could have registered and arrived late. A rule about permission says little about who has already entered. | 若另有可靠记录证明报名者已全部在内，可以从门外排除报名。现场名册还能检查记录是否已过时。 |
| M10 | 8 | Substitution gives 0, 12 and 12. Both 2 and 6 maximize the stated payoff. | 允许四时顶点给十六。只给三个选项时直接代入足够。增加成本才有根据打破平局。 |
| M11 | 19 | The same hour label maps to two recorded values. It cannot recover each reading. | 预测小时均温可另建函数。若保留全部读数，改用时间戳与传感器编号查哪一项被合并。 |
| M12 | 27 | At three seconds there are 25 liters. The increase over h seconds is 12h + 2h². Divide for nonzero h. As h approaches zero from either side the rate approaches 12 liters per second. | 若问下一秒要预留多少容量，直接做差得到十四升。只给两个读数时，另画一条过这两点的直线，斜率可不同。 |
| M13 | 15 | Six liters leave and four enter. The final stock is seven liters. Ten liters crossed the boundary, for a net loss of two. | 流量计若只管通行总量，按方向分别累加再相加就行。求存量要保留方向与初值，先查水会不会流空。 |

## Philosophy

| Pair | Question | Reasoning from the prompt | 替代办法在哪儿管用，怎样区分 |
|---|---|---|---|
| P01 | 14 | Five minutes saved in sorting and ten lost waiting for dispatch leave a five-minute delay if other stages hold. A faster service can also miss a promise. | 若只问分拣岗位需要几个人，单独量分拣有用。收件人要查从下单到签收，尤其留意错过发车时刻。 |
| P02 | 26 | A display machine might carry a blue label without inspection. Even a genuine pass may require separate permission to ship. | 若标签制度双向成立且足以授权交付，查标能代替重新检测。核对发标规则和一份展示机清单。 |
| P03 | 2 | If the groups and scale are comparable, the lead shrank by two points. Both groups could have improved. The two gaps cannot isolate a pen effect. | 若分配随机且无差别失访，末次均分也可用于组间比较。自选试用先看早先的成绩走势和谁参加了后测。 |
| P04 | 46 | Compare the shares saved among predictions for and against the team that were available at the time. If all favored the team, the missing group prevents this test. | 内容平台可能先筛过。重建当时看见的列表，再与收藏夹对照，才能分开平台选择和个人选择。 |
| P05 | 23 | Fourteen of twenty matches the advertised fraction in this batch. Six were late. Ask about urgent parcels, available alternatives and the cost of missing the deadline. | 若只承诺这批的比例，查准时记录即可。若每次迟到损失九、准时得一，沿用七成时平均得分为负二，仍要和别家比。 |
| P06 | 4 | A keeps the slot under the first rule. If B alone competes tomorrow, B wins under the second. If A also competes, the second rule needs a tie-breaker. | 表决可以事先授权决定同优先级的平局。事后投票改掉先前承诺又是一个问题，需另给理由。 |
| P07 | 20 | For a threshold of at least four, five guarantees continuation. The gamble gives a half chance and a mean of six. If exactly four is required, both fail. | 只看平均分，赌一次占优。若淘汰后不能再得分，需把后续轮次放回决策树。先问赢的条件。 |
| P08 | 33 | You can arrange to send the note but cannot ensure everyone reads it. Sequential sharing fails a simultaneous display requirement. The locked screen cannot yet help. | 可以争取管理员及时解锁。承诺前要区分发出申请、获准、后排实际读清。用现场读回复核。 |

## Society

| Pair | Question | Reasoning from the prompt | 替代办法在哪儿管用，怎样区分 |
|---|---|---|---|
| S01 | 47 | Compare a match with the whole package of two meetings if those meetings fit and the match conflicts with both. The value of the best feasible alternative is unknown. | 若其中一次会可以挪到讲座之后，重排日程。只有不能兼得的那部分才算放弃。 |
| S02 | 53 | Customers could have wanted twelve packs or twenty. Either fits a stock of twelve. Check turned-away requests and tomorrow’s circumstances. | 若可随时补货且无未满足请求，销量更接近当天实际购买量。明天换价格还要重估。 |
| S03 | 9 | With only the two changes in common units, combined profit falls by two. Insulation costing one that eliminates the loss and keeps the gain would raise the total by two. | 若只问第一家收入，邻店损失不在账中。要作共同决定，还得问顾客、受影响的人和可接受的安排。 |
| S04 | 44 | Under proportional time costs, A gives up half a plate per bowl and B a quarter. Use B first for bowls if preserving plate capacity matters. | 只求最早做出一只碗时，甲可能更快。要同时交齐两种成品，先定数量、能否分时和交接代价。 |
| S05 | 43 | A writer can earn three points for three versions of one suggestion. Grouping them for a report still pays three. Try awarding one point per distinct suggestion per person, regardless of acceptance. Compare duplicate rates in the raw entries and count participants. | 相同难题也会让人独立想到同一办法。分开看新旧提案者、重复来源和奖励实施前的基线。 |
| S06 | 40 | Week one ends at 22. The next addition is 2.2. With divisibility, no other fees and no repayments, the balance is 24.2. | 只对最初二十计息，两周是二十四。第一周两种规则都给二十二，第二周的计息基数才能区分。 |
| S07 | 51 | Three posters trace to one chain. The fourth may join it or trace to another observation. None is yet guaranteed to be a reliable first-hand confirmation. | 问贴了几处就数海报，问谁独立看到了延期消息要溯源。查主办方原始通知及时间。 |
| S08 | 28 | If no cash arrives before payment, five falls fifteen short of twenty. Deferring ten would still leave a shortfall of five. | 清点净资产可判断按账面价值是否资不抵债。核今天能否按时还要查到账日和立即出售的价格。单次缺口推不出完整的周期。 |

## Life

| Pair | Question | Reasoning from the prompt | 替代办法在哪儿管用，怎样区分 |
|---|---|---|---|
| L01 | 49 | The total forecast matches twenty. Signed errors cancel. Each session misses by two tasks. | 只定两天合计产量时总数够用。若第一天有人等十件，第二天多做两件也补不了当时的缺口。 |
| L02 | 35 | Match difficulty, familiarity and practice time. Vary who chooses and record starts and finishes separately. Compare similar pieces with and without a choice. | 熟悉程度可能比选择权更有用。先查熟曲无论谁选都能否练完，还要看上一次练习的影响。 |
| L03 | 5 | They could have missed the question. Pause before confronting them. Check whether they heard, ask how they feel and leave room to decline. | 急着交接时先核消息送达和谁来接手即可。想知道感受需要本人愿意谈，不能把回执当情绪量表。 |
| L04 | 45 | Count reopened cases per comparable batch. Try checking requirements before replying. Time each case to its final resolution. | 来信翻倍，即使返工比例下降，返工总数也能增加。分别算人手负担和每封出错的机会。 |
| L05 | 12 | Someone who can now do a task may want to do it independently. Offer an optional review. Refusing both forms of help still leaves several explanations. | 换城市、没时间或想保持距离也与拒绝相容。对方是否愿意以别的方式来往，比代做次数更有用。尊重拒绝。 |
| L06 | 30 | At the event’s end Zhuang could be tired but willing to return, then still willing the following week. Or tired and unwilling, then willing the following week. Only the second pair shows different choices. | 评估当晚负担就记录疲劳。判断意愿是否变化，需要两次针对同一安排的回答。两个时点相同也不排除中途变过。 |
| L07 | 50 | Find out which loss is avoidable. A timely trial could change the decision in time to avoid a loss. Include the cost of testing and any conditions on the refund. | 试用结果超过取消期限仍可能帮助下次决策，本次不能靠它避免到期损失。若有无结果都选同一项，先查试用的其他用途。 |
| L08 | 48 | Nobody has confirmed cash collection. Opening has a volunteer but may also require active access. Counting depends on whether the goods are inside. Earlier access clears only that barrier. | 若钥匙能单独开门，今天的门禁日期就不妨碍开门。若还须有人授权收款，发出交接表也补不了许可。 |

## Craft

| Pair | Question | Reasoning from the prompt | 替代办法在哪儿管用，怎样区分 |
|---|---|---|---|
| C01 | 17 | Time ticket retrieval and checking separately. If visitors are hunting for tickets at the door, try a reminder earlier in the line. | 若人群集中在开门时抵达，分时预约可能值得试。另记预约失败和放弃的人，防止把队伍搬到看不见的地方。 |
| C02 | 24 | Check what the ticket identifies and whether it will be honored. A meal ID can stay. An outdated counter number needs a redirect or a replacement. Test an old ticket. | 若领餐资格、日期也变了，重印可能更安全。改动前把每项信息和依赖它的人列出来。 |
| C03 | 42 | Put the demonstration away. Tie the knot with the original practice cord, then try a comparable cord the next day. Note the first missed move. | 隔天换绳失败可能是材料变了。另查隔天用原绳和当天换绳的表现，注意前一次试做本身也是练习。 |
| C04 | 11 | Find out the intended date, time and clock. Rewrite the notice. Have two people decide what happens a minute early, exactly on time and a minute late. | 已有正式规则时先查原文。读者复述一致只证明有共同理解，还要看是否与约定一致。 |
| C05 | 22 | Compare all four combinations of old and new paper and tape with equal load, sealing method and waiting time. Repeat each combination. | 若只能先救急，可回到能用的原组合。定位原因还要看换胶的影响是否因纸而异。 |
| C06 | 3 | A totals fifteen seconds, averaging three. B averages four. Only B passes at six seconds. Both pass at seven and A then wins on mean time. | 若读错一次就必须淘汰，还要补全失败试次。若只设门槛，七秒下两者并列。 |
| C07 | 16 | Compare the individual files, merged version, approved copy and delivered artifact. Open a fresh copy to test whether a stale file was served. | 部件兼容性也会让全新版本失效。查合并记录能定位拿错稿，实际跑一遍才能核对能否合作。 |
| C08 | 13 | One customer could scan four times. Four could scan once each. Keep the original uncertainty. Did the tool supply any new observation? | 若最初就把四行当四人，先查计数单位。若看见署名才改口，换模拟卡的署名并比较比例。4/8 与 2/4 一样，不能凭人数断定谁更容易改口。 |

## Nature

| Pair | Question | Reasoning from the prompt | 替代办法在哪儿管用，怎样区分 |
|---|---|---|---|
| N01 | 36 | With the stated daily flows, the counts are seven, six, five and four. A rule cutting outflow to one for a day whenever that morning starts at six or below would give seven, six, seven and six. | 从第三天起固定每天只出一件会得到七、六、七、八。第三天两条新规则都吻合，第四天再查。 |
| N02 | 21 | A circular path and a local rule to follow the person ahead could produce the same pattern without a fixed leader. | 指挥员能带队绕圈。保持路径不变，在图上分别给一个人停步和全体停步的指令，推算队尾何时停。真实人群还要查实际规则。 |
| N03 | 34 | Treat the box and contents together. With no other transfers or changes in bulk kinetic or potential energy, internal energy rises by sixty joules. An ordinary balance shows no measurable mass change in this model. | 问物质进出时要核密封和外壁。问能量另查热与功，密封盒并非绝热盒。 |
| N04 | 25 | If the means are observed and these are all the distinct offspring, the counts are twenty and ten. Their shares are two thirds and one third. Different-colored offspring or migrants could change both. | 若只是预期留下的数量，实测可能不同。若下一代固定人数、颜色独立等可能，预期各半。先追查亲代和后代对应。 |
| N05 | 29 | Four units remain unlocated. Organisms could gain four, or six units could leave as two enter. Either fits the two recorded changes. | 若只考核水里还剩多少，只查水。若要知道流出量，核对全部储库仍只得净差，还需入口或出口记录。 |
| N06 | 32 | On a six-node ring a message relayed to every neighbor reaches everyone in three rounds. In two disjoint triangles it stays in one triangle. All degrees are two in both graphs. | 估每人一轮最多要发几份可看邻居数。问三轮能到谁，就要画出实际连线、起点和转发规则。 |
| N07 | 7 | The average stays one centimeter above this standard. Try a second length and compare the sizes of the two errors. | 零点偏移会留下近似固定差，比例误差则随长度变。若偏差随人变，换尺和换人分开试。 |
| N08 | 18 | A single slow recovery could leave a long offset. Restore the external conditions. Compare trajectories from different starts and ask whether each supposed destination survives small disturbances. | 一次跳升后每周只剩多出量的一半，仍能解释一周后偏高。若分辨率足够且读数一毫米都没变，要另查持续输入和测量。 |
