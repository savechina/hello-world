# 两项独立研究的材料核对

目前只完成本地校验。没有发放材料，也没有读者成绩。研究分别遵循 [T311](t311/README.md) 和 [T314](pilot/reconstruction/README.md) 的取样、预试、盲评与报告规则。

预试前在仓库外选两个新的私有文件，分别保存清单。清单包含整份来源章节、题纸、主持说明、评分参照及汇总程序的文件摘要。只给读者看各方案指定的材料和当场题纸。预试记录与正式样本分开保存。

```bash
python3 scripts/study_preflight.py T311 > /private/path/kernel-pretest.json
python3 scripts/study_preflight.py T314 > /private/path/calculus-pretest.json
```

预试后逐项检查用时、熟悉度、措辞和难度。若有修订，保留旧清单并重新预试。确定正式版本后，将对应清单与获准方案、同意安排、分配表和实际使用的纸样一起封存。每场前及汇总前用同一份封存清单复查，勿覆盖原文件。

```bash
python3 scripts/study_preflight.py T311 --check /private/path/kernel-pretest.json
python3 scripts/study_preflight.py T314 --check /private/path/calculus-pretest.json
```

若退出码为 2，先核对具体文件差异。材料一致只能证明文件未变。主持人还须检查现场用的是哪一版、是否独立作答、是否有两份盲评分及分歧裁决依据。两项研究均用带场次表的命令汇总，单独报告缺测和有效分母。

- T311 报告第七天四项齐备人数、有效人数以及内核加领域组与领域组的百分点差。分母为零时保留未定义，另列首答三项和续答修正。不能由此断言读者在没有提问时会主动求证。
- T314 分卷序、分概念报告解释、计算和推导，另列同一题三项齐备人数和两场配对变化。单次算对并不能证明能从条件重建方法。

两项研究都不改变 SC-030 或 T258。禁止把演练记录、预试或材料核对结果计为正式读者效果。
