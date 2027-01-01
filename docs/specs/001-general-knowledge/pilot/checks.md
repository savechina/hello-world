# M1 主持人离线复核

当前状态为 **PENDING**。本地复核不招募、不发放、不写入验收记录。执行和评分以[冻结的登记文本](../quickstart.md#8-sc-030-pre-registered-reader-pilot-numeric-gate)为准。纸质原答由主持人判分。本工具只复算录入的分值，继续使用纸面汇总也可以。

## 先查材料

在仓库根目录运行 `python3 scripts/check_m1.py`。它核对当前源文件与登记清单、教学章记录、五份题纸、判分原文、Spec 和 Quickstart 版本、主持人核对单及打包脚本中的版本。没有提供数据时返回 PENDING。它没有检查已经生成的 ZIP、PDF 或读者实际拿到的副本。暂停发放期间保留旧包隔离状态。

## 有原始记录后怎样复算

将两份 UTF-8 CSV 放在仓库外。只记录匿名编号。先固定登记文件，观察结束后不能按交卷人数改登记人数。一次试读使用一组独立文件，保留原件以便比对。

登记文件只有表头和一行。kind 填 observed 或 synthetic，revision 为对应的 64 位书稿指纹，enrolled 为 8 到 12 的整数。下方只展示表头。

```csv
kind,revision,enrolled
```

观察文件一人一行。电子表格导入时，把各组逐题记录作为文本保留前导零。

```csv
id,kind,revision,finished,now,later,protocol,immediate,delayed,card,pre,post,transfer,m01,m02,m03,m04,m05,m06,m07,m08,m09,m10,m11,m12,m13,m14
```

| 列 | 填法 |
|---|---|
| id、kind、revision | reader-1 到 reader-N，后两列与登记一致。缺席者保留编号和登记信息 |
| finished、now、later | 依次为读完第 14 章、即时测验、复测的本地日期，格式 YYYY-MM-DD。即时须在读完当天，复测为即时日期加七天 |
| protocol | 主持人据原件检查先后顺序、独立作答、材料和实际时点，符合才填 ok。偏差填 deviation，原因留在原件 |
| immediate、delayed | 各 8 位，按题序填 1 或 0。明确不会计 0。某题未观察用 ?，整组未观察用 NA |
| card | 按纸上选择和引用的证据合并判 1 或 0。必须同时拒绝全称结论并指出第四人由 8 降为 7 |
| pre、post | 各 4 位，1 表示错误或明确不确定，0 表示答对。缺测同上 |
| transfer | 第七天收回理解题后再测，按原标准判 1 或 0。记入报告，得分高低不改变四项判定 |
| m01 至 m14 | 各章实测净分钟，保留原小数。排除练习、休息和两页指南。零或负数须回查，缺测填 NA |

任何必填项未观察可填 NA，禁止用示例、估算或模拟补缺。复核命令为

```bash
python3 scripts/check_m1.py /path/to/registration.csv /path/to/observations.csv
```

## 怎样读输出

- 缺行、缺测、日期不合或流程偏差显示 PENDING。先查 problems。编号冲突、混入其他版本、录入格式错误或材料变化须查原件。不要删除不合格的读者以凑齐分数。
- 完整时，paired 是同一人两次都达标的人数，cards 是求证卡达标人数。delta 是后测错误总数减前测错误总数。medians 按章节分别给出未取整的中位数。rules 分开显示四项结果。items 额外给出每题即时、复测和两次都正确的人数，Q7 与 Q8 分开看。
- SIMULATED_PASS 或 SIMULATED_FAIL 只供演练。PROVISIONAL_PASS 或 PROVISIONAL_FAIL 只给主持人对账。退出码 0 表示标记为 observed 的数据满足四项数值条件，1 表示待定、模拟或有未通过项，2 表示输入或材料错误。任何退出码都不授权迁移。
- 程序不能独立鉴别冒充真人记录的模拟数据，也无法确认漏登、是否有提示、是否真的读完、原答是否判对。主持人须核对阅读前固定的名单、实际书稿版本、每份原答和时间记录，再按 T254 将匿名结果与正式判定写入 Quickstart §8 和 Spec SC-030。若真实完整数据不通过，修订后以原门槛重新验证。
