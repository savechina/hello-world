---
title: "数学 · 前沿与专家视角"
path: math
lang: zh
kind: frontier
as_of: "2026-12-26"
historical: false
sources:
  - "OECD (2023). PISA 2022 Assessment and Analytical Framework. DOI: 10.1787/dfe0bf9c-en"
  - "Pepin, B., Buchholtz, N., Salinas-Hernández, U. (2025). A Scoping Survey of ChatGPT in Mathematics Education. Digital Experiences in Mathematics Education, 11, 9-41. DOI: 10.1007/s40751-025-00172-1"
  - "Walkington, C. (2025). The implications of generative artificial intelligence for mathematics education. School Science and Mathematics. DOI: 10.1111/ssm.18356"
  - "Awang, A. A., Yusop, F. D., Danaee, M. (2025). Current practices and future direction of artificial intelligence in mathematics education: A systematic review. DOI: 10.29333/iejme/16006"
  - "AlphaProof (2025). Nature, 2025 年 11 月：每步推理由 Lean 内核独立验证"
  - "AlphaGeometry (2024). Nature 625；及 AlphaGeometry 2"
  - "FunSearch (2024). Nature"
  - "GNoME (2023). Nature 623/624"
  - "Klowden & Tao (2026). arXiv:2603.26524"
  - "Bastounis et al. (2026). arXiv:2610.08144"
  - "Google DeepMind (2025). Gemini with Deep Think at the IMO. https://deepmind.google/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/"
---

# 数学 · 前沿与专家视角

这一页记录当下还在争论的问题，信息截至 2026 年 12 月。它不给标准答案，只划清哪些已有共识、哪些仍有分歧，以及每一边最强的理由是什么。整理这一页时我只写有出处的话，没出处的猜测不放上来；读完十四章再回来读，收获会更大。

## 前沿学术问题

### 问题一：AI 的数学推理，离「真懂」还有多远？

**共识边界**：Google DeepMind 报告，Gemini 的一个高级版本在 2025 年国际数学奥林匹克试题上达到了金牌分数线。这项成绩描述的是特定系统在这套题目上的表现。

**争议边界**：做对一套题，能不能说明遇到新条件也会推理？可以把一道题的条件改掉，看系统能否找出原证明失效的那一步。

**最强论据对比**：

- 支持方最强论据：一道难题的解答如果经得起独立逐步检查，就表明系统在这道题上给出了可用的推理。
- 反对方最强论据：Bastounis 等人的预印本展示了翻译问题。机器核对的命题可能已经偏离原题，检查成功也未必回答了原问题。
- 目前的稳妥判断：生成归模型，验证归内核，「算不算真懂」的判断仍留给人。把 AI 当草稿伙伴，别让模型给自己当裁判。

这个问题背后是第 09 章练过的动作：一条推理链，只要一步出错，结论就不可靠——AI 的推理链也一样。

### 问题二：生成式 AI 进课堂，会提升还是削弱学生的数学学习？

**共识边界**：共识在于用途。AI 擅长即时反馈、出题改编、陪学生一步步拆题，这些用途有大量课堂报告支持，见 Pepin 等 (2025) 与 Awang 等 (2025)。也就是说，"能不能用来辅助教学"这个问题，答案基本是肯定的。

**争议边界**：长期效果才是争议的核心。一项约千名高中生的随机对照实验发现，无护栏的 GPT-4 辅导让后续考试成绩下降了 17%，学生把它当拐杖用；而一篇涵盖 62 项研究的元分析报告了正向效果。两者的结论互相拉扯，Walkington (2025) 指出了这一分歧，也提醒那篇元分析中数学研究仅占 3 项，证据基础比数字看起来要薄。

**最强论据对比**：

- 支持方最强论据：多研究显示成绩、高阶思维与动机改善。
- 反对方最强论据：随机实验里的负迁移，以及对 AI 答案的被动接受。
- 目前的稳妥判断：工具的设计细节，比工具本身更关键。

第 11 章说过，模型只在写明的条件下有效；把 AI 当万能教学工具，和把公式用出定义域，是同一类错误。

### 问题三：AI 时代，数学素养到底该测什么？

**共识边界**：OECD 的 PISA 2022 框架给出了清晰定义。数学素养是个体在真实情境中进行数学推理、构建并解释模型的能力；它包含演绎与归纳推理，也包含把情境翻译成数学的建模循环。这是科学理论层面的框架共识，发布于 2023 年。

**争议边界**：框架本身是稳定的，测法却在变。争议在于：当计算工具随手可得，程序性熟练还要不要占高权重。一派主张向建模与判断倾斜，把计算交给工具；另一派担心基础技能被架空，推理会失去地基。学界尚无一致的配比方案，这也是各国评价机构还在试探的原因。

**最强论据对比**：

- 支持方最强论据：真实工作更依赖建模与判断。
- 反对方最强论据：直觉一丢，工具一关就归零。
- 目前的稳妥判断：先练会手工直觉，再谈借助工具。

PISA 考的建模循环——把现实翻译成数学、算完再翻回来——正是第 11 章的核心动作。

## 行业与实践最新进展

对应问题一：比较两种核验方式。奥赛解答可以交给评阅人打分。AlphaProof 则让 Lean 检查形式化证明。后者还要补做一步，把形式化命题译回日常语言，逐条核对原题条件。

对应问题二：课堂试点的关注点从"能不能用"转向了"怎么用才不伤学习"。主流做法是限制直接给答案，要求 AI 先问后答；教师培训与使用规范也被提上日程，见 Awang 等 (2025) 的系统综述。

对应问题三：多国评价机构正在研究"允许工具使用"的新题型。PISA 框架已把建模与推理列为主要维度，为后续改革提供了公共底座，真实情境题的比重在业界持续上升。

## 专家如何学习与判断

**方法**：专家拿到一个结论，先估数量级，再动笔算，量级对不上就说明理解有问题。他们还会自己把结论重推一遍，而不是照抄；遇到新工具，先造几个小例子试它，看它在已知答案的问题上表现如何。

**习惯**：

- 读到结论，先找来源。
- 用过模型，回头查它的假设。
- 记录自己判断失误的案例。

**信号**：以下信号出现时，专家会放慢脚步再想一想。

1. 结论全靠单一来源。
2. 模型拒绝说明中间步骤。
3. 精度高，但换题型就崩。
4. 数据更新时间早于结论。

学会识别这些信号，比记住任何公式都耐用，因为公式会过时，而"这个证据够不够硬"的判断方式不会。

估数量级、重推结论、查假设——这三个习惯贯穿了整条数学路径。

## 来源

- OECD (2023). *PISA 2022 Assessment and Analytical Framework*.
  DOI: [10.1787/dfe0bf9c-en](https://doi.org/10.1787/dfe0bf9c-en)
- Pepin, B., Buchholtz, N., Salinas-Hernández, U. (2025).
  *A Scoping Survey of ChatGPT in Mathematics Education*.
  DOI: [10.1007/s40751-025-00172-1](https://doi.org/10.1007/s40751-025-00172-1)
- Walkington, C. (2025).
  *The implications of generative artificial intelligence for mathematics education*.
  DOI: [10.1111/ssm.18356](https://doi.org/10.1111/ssm.18356)
- Awang, A. A., Yusop, F. D., Danaee, M. (2025).
  *Current practices and future direction of artificial intelligence in mathematics education: A systematic review*.
  DOI: [10.29333/iejme/16006](https://doi.org/10.29333/iejme/16006)
- AlphaProof (2025). *Nature*, 2025 年 11 月.
  信任机制：每一步推理由 Lean 内核独立验证.
- AlphaGeometry (2024). *Nature* 625；及 AlphaGeometry 2.
- FunSearch (2024). *Nature*.
- GNoME (2023). *Nature* 623/624.
- Klowden & Tao (2026).
  arXiv: [2603.26524](https://arxiv.org/abs/2603.26524)
- Bastounis et al. (2026).
  arXiv: [2610.08144](https://arxiv.org/abs/2610.08144)
- [Google DeepMind，2025 年奥赛报告](https://deepmind.google/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/)

回到总入口，见[导言](../introduction.md)。
想看本路径的进度与检查点，见[学习路径](../learning_path.md)。
