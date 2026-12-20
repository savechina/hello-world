# Feature Specification: Hello World — AI-Era General Knowledge Platform

**Feature Branch**: `001-general-knowledge`  
**Created**: 2026-05-23  
**Updated**: 2026-12-20  
**Status**: Draft  
**Input**: User description: 通识知识点，适合各类用户学习了解世界的通识知识，提供全面的知识点，让用户认知世界，理解世界，有很好的价值观，从人生，世界等多个方面，包括所有的知识点，有清晰的知识路径，可以提供知识的历史脉络，从一个知识点，可以运用逻辑一步步推理了整个知识的面貌。包括所有的通识，常识等

**Vision Expansion**: Hello World is the foundation of the user's dream — an AI-era university (大学) and elementary school (小学) for general knowledge. A platform to show knowledge, teach, transfer knowledge, and help users learn about the world. In the current AI era, this enables "right book, right learn, right knowledge" — delivering the right content at the right level for each learner.

**Approved slice (2026-12-20; expanded to 14 chapters / 10 SVG charts the same day)**: CEO scope-reduction decisions D5/D8/D9/D10 approve a first vertical slice containing the **Chinese 数学 path only** — 14 chapters, `src/zh/math/graph.json`, `src/zh/math/frontier.md`, 10 static SVG charts, and four Chinese support pages (`introduction`, `learning_path`, `mental_models`, `values`). English translations (FR-011/SC-007), the other five paths (FR-005 and cross-path portions of FR-008/FR-025), and `about-hello`/`faq`/`glossary` are not part of the slice; they are tracked as open full-book backlog in `tasks.md` Phases 13–17 (T140–T196, migrated from the retired `TODOS.md` on 2026-12-20); the slice validator excludes those deferred gates. SC-023 applies to the math path frontier only for the slice.

## About Hello

Hello is a general knowledge platform built on cognitive science principles.
Rooted in the blog tradition of **科技·人文·生活** — *仁言碎语·进化向上而生*。

**使命**: 理解世界，向上而生。

Through clear knowledge paths that connect historical context to modern understanding, every piece prioritizes factual integrity, plain language, and the resolution of common misconceptions, so that readers of any background can build a coherent, trustworthy worldview.

Unlike a wiki, Hello delivers short, curated knowledge pieces designed for quick comprehension — not encyclopedic reference entries. Each piece is a self-contained learning unit that can be read and understood in minutes, not hours.

The long-term vision is an AI-era educational platform — a university (大学) for deep understanding and an elementary school (小学) for accessible foundations — where knowledge is shown, taught, and transferred to anyone who wants to learn about the world. This spec covers Phase 1: the knowledge book that serves as the foundation for that platform.

**Reference model**: 《穷查理宝典》 (Poor Charlie's Almanack) — the book pursues a comprehensive, cross-disciplinary knowledge structure (a latticework of mental models) and transferable worldly wisdom, delivered in an accessible, dialogue-friendly voice rather than rigid textbook prose.

## Clarifications

### Session 2026-05-23

- Q: About Hello — Project Introduction & Vision → A: Brief one-paragraph purpose statement only; details deferred to constitution
- Q: Multi-language support scope → A: Chinese and English first; architecture supports additional languages later
- Q: How does this differ from a wiki? → A: Short, curated general knowledge pieces — not encyclopedic reference content
- Q: Book structure pattern → A: Follow hello-rust docs structure: flat src/ with knowledge path directories, SUMMARY.md as TOC, about-hello/introduction/learning_path/faq/glossary as supporting pages. No interactive quiz system — pure knowledge display; static non-graded retrieval prompts are allowed (see Session 2026-12-19).
- Q: Vision expansion scope → A: Phase 1 = knowledge book foundation. Structure it so it can grow into AI-era platform (大学 + 小学). Start with AI-assisted content creation; personalized learning paths and AI tutor follow later.

### Session 2026-12-19

> 注：本会话中的「8–10 篇」数量记法已由 Session 2026-12-20 与 FR-015 更新为 8–14 篇（最终 14 章）。

- Q: 数学内容与写作风格的落位 → A: 新增独立「数学」知识路径（约 8–10 篇），并将"从直觉重新发明"的写作风格作为所有定量/逻辑类内容的通用写作原则
- Q: 数学路径覆盖哪些知识主题 → A: 世界观数学工具箱（概率与统计、指数/对数增长、逻辑与论证、微积分直觉、函数与建模，8–10 篇），且面向初三中学生提升数学
- Q: 数学路径与初三课程/考纲的关系 → A: 以初三已学数学为起点（不超纲起步），用"重新发明"风格向上拓展到世界观数学概念；不刷题、不与应试排名绑定
- Q: 数学路径如何验收"初三学生能快速理解并提升数学" → A: 每篇末尾设"自己重新发明"自测（不看公式，用直觉与自己的话重推/讲解核心概念）+ 路径末综合自测；以能否独立重推并讲清为成功标准，不以考试分数验收
- Q: 《烧掉数学书》写作风格的参考程度 → A: 取"方法论内核"（从直觉/第一性重新发明、去术语、反死记、自问自答式引导、适度幽默与口语化），可参考对话体，不照搬原书章节体例与具体桥段
- Q: "先补充数学知识"的优先级含义 → A: 数学路径内容优先（先完成 8–10 篇数学知识内容与自测），公式/图表显示能力同步落地，其余五条路径随后推进
- Q: 公式显示方案（mdBook 内） → A: 改用 `mdbook-katex` 预处理器构建期渲染（`$...$` / `$$...$$`），无运行时依赖，支持离线/弱网（初选方案已由问题 4 取代）
- Q: 图表/图示的类型与实现方式 → A: 静态 SVG/PNG 图片（函数曲线、数据图）+ `mdbook-mermaid` 文本图表（历史时间线、流程/关系图）；不引入交互式图表
- Q: 公式是否需要离线/弱网可用 → A: 需要；公式必须在构建期预渲染为静态 HTML/CSS，无运行时 JS/CDN 依赖（改用 `mdbook-katex`）
- Q: 公式/图表能力的适用范围 → A: 数学路径强制使用公式与图表；其余五条路径按需使用（数据图、科学图示、历史时间线用 Mermaid），不强制每篇都有
- Q: 主动回忆/"知识检查"的形态 → A: 不引入交互式测验系统；每章末尾加静态、非评分的"主动回忆/知识检查"提示（可用 `<details>` 折叠参考要点/答案），覆盖所有路径；数学路径保留"自己重新发明"自测
- Q: 是否采用 hello-rust 式认知科学章节写作模板 → A: 五条非数学路径采用统一认知科学章节模板；数学路径使用"从直觉重新发明"专用模板，并将认知科学章节要素（学习目标/前置/误区/实例图表/小结/知识检查等）整合进该模板
- Q: 是否为每章增加学习路径元数据（前置/时间/检查点） → A: 每章 frontmatter 增加 `prerequisites`（前置章节链接，可为空）与 `estimated_read_minutes`（1–5，符合 SC-008）；`learning_path` 页面展示每章前置、难度、预计阅读时间与检查点（对齐学习目标/知识检查）
- Q: 阶段复习（spaced repetition）的层级与频次 → A: 所有路径：路径末综合复习/自测 + 约第 5 章后中段阶段复习（小复习章/小节，含可折叠要点与综合自测）；形式参照 hello-rust review-basic/review-advance
- Q: 是否引入 hello-rust 式量化认知负荷与鼓励式语气规范 → A: 采用自然白话、连贯段落与鼓励/支持式语气；不设僵硬的中文 20 字句长上限，避免短句堆砌与表演式亲切；可采用对话体推进理解，以更普适、自然的表达避免教材死板语气
- Q: 是否参考《穷查理宝典》提供全面的知识结构与知识传递 → A: 是；以《穷查理宝典》为参照提供跨学科、多元思维模型式的全面知识结构与可迁移的普世智慧
- Q: 如何落地《穷查理宝典》式跨学科知识结构 → A: 新增跨路径支持页「多元思维模型/知识结构总览」（如 `src/<lang>/mental_models.md`），汇总六路径核心思维模型、跨学科联系与反演/检查清单；各章标注所属模型；六条路径保持不变
- Q: AI 时代学习特性在 Phase 1 的落地范围 → A: Phase 1 = 静态可读内容 + 机器可读元数据（每路径前沿问题/行业最新进展/专家学习法、知识图谱、考核知识点、反复复习的静态指引）；不建在线 AI 服务/动态个性化/交互导师（留待后续阶段）
- Q: 知识图谱与考核知识点的数据形态 → A: 每条路径一份机器可读图谱（`src/<lang>/<path>/graph.json` 或 `.yml`：概念/思维模型/考核知识点为节点，前置/相关/跨路径为边）；每章 frontmatter 用 `concepts`/`assessment_points` 引用；同步渲染 Mermaid 图谱
- Q: 前沿问题、行业进展与专家学习法如何组织（含时效规则） → A: 每路径新增「前沿与专家视角」章节/页面（2–3 个前沿学术问题及共识/争议边界与最强论据 + 每个问题的行业/实践最新进展 + 专家如何学习与判断 + 来源与信息截至日期）；标注 `as_of`，超过 12 个月需复核或标注历史信息；各章可设前沿延伸链接
- Q: 「反复此路径」的掌握循环如何设计 → A: 每路径静态「掌握循环」：每章考核知识点清单 + 阶段自测达标判断（能用自己的话解释/重推/举例）+ 未达标按图谱前置关系回退相关章节复习再回到阶段自测 + 静态进度清单（Markdown 复选框/可打印）；无运行时或 AI 动态追踪
- Q: 普世价值观知识如何落位与呈现 → A: 作为跨路径价值观主线（不新增知识路径）：每章/关键小节标注关联价值主题（理性、诚信、好奇、同理心、批判性思维、长期主义/审慎）；新增双语支持页 `values.md` 汇总价值观知识、案例与反思提示；保持 FR-009 示范而非说教

### Session 2026-12-20

- Q: 会话中提及但尚未落点的 6 个初三主题（一元二次方程、二次函数、反比例函数、二次根式、旋转、投影与视图）如何处理？ → A: 可以增加章节；遗留主题按主题整合（少量新章 + 宿主章织入），不逐主题单独开章
- Q: 遗留主题如何按主题整合（章节分组）？ → A: 2 个新章 + 1 个织入：新章「二次家族」（二次根式 + 一元二次方程 + 二次函数）+ 新章「旋转与投影」（旋转 + 投影与视图）；反比例函数织入函数建模章。路径总量 12 → 14 篇
- Q: 两个新章的位置与重编号方案？ → A: 14 章顺序为 01 概率、02 统计、03 指数、04 对数、05 相似（中段阶段复习）、06 勾股、07 圆、**08 旋转与投影（新）**、09 逻辑、**10 二次（新）**、11 函数建模（+反比例织入）、12 导数、13 积分、14 综合；五幕：几何直觉 05–08 → 论证与建模 09–11 → 微积分与整合 12–14
- Q: 锐角三角函数（sin/cos/tan，人教九下28）是否纳入？ → A: 织入 06 勾股章"角与比"收尾小节（直角三角形中边长比只由角决定 → 锐角三角函数）；不独立成章，不涉及高中任意角三角函数
- Q: 是否在 `learning_path.md` 加「初三课标覆盖对照」表？ → A: 不加；书籍内容是纯粹的知识内容，不明确以初三课程/课标对照框架呈现。选题覆盖课标只作为作者侧查漏目标，不写入读者页面、不声称课程对齐

## Research & Content Analysis

### Blog Content Audit (blog.renyan.org)

Source: 34 issues of 一周格致随想 (2020-2024), 10+ reading notes, 4 annual reading summaries (400+ books reviewed).

| Category                              | Count               | Book Readiness |
| ------------------------------------- | ------------------- | -------------- |
| 一周格致随想 (Weekly Reflections)     | 34 issues           | 60% ready — needs refinement, fact-checking, restructuring |
| 读书笔记 (Reading Notes)              | 10+                 | 40% ready — deep dives need expansion into standalone pieces |
| 年度读书总结 (Annual Summaries)       | 4 years             | Source material — curated knowledge sources, not direct content |

### Knowledge Path Structure (Derived from Blog)

| Path              | Directory         | Blog Sources                                                                 | Readiness |
| ----------------- | ----------------- | ---------------------------------------------------------------------------- | --------- |
| **思想** (Thinking)   | `philosophy/`     | 思维框架(31期), 实事求是(《事实》笔记), 认知偏见清单(9期), 心件(8期), 斯多葛(2期), 多面共存思维(2期) | ★★★★☆     |
| **社会** (Society)    | `society/`        | 货币从哪里来(20期), 债务力量(18期), 金融周期(18期), 信息传播史(22期), 复式记账(10期), 信息素养(30期) | ★★★★☆     |
| **人生** (Life)       | `self-life/`      | ABZ理论(5期), 冰山模型(6期), 认知突围(4期), 复盘(4期), 领导力(26期), 知识类别(5期), 知识沟(5期) | ★★★★☆     |
| **生活** (Living)     | `common-sense/`   | 平衡生活(27期), 第二大脑(32期), 写作心得(16期), 协同办公(3期), 真实性(6期)         | ★★★☆☆     |
| **自然/科学** (Nature/Science) | `natural-world/` | 系统之美(笔记), 复杂性科学, 蚂蚁旋涡(7期), 网络科学(12期), 地图≠疆域(33期), 多米诺效应(12期), 流行病(12期), 生态灭绝 — **needs expansion beyond blog** | ★★★☆☆     |
| **数学** (Math)       | `math/`           | New path — worldview math toolkit for 初三 students; no blog source         | ☆☆☆☆☆     |

### Content Pattern (From Blog → Standardized Cognitive-Science Chapter Template)

Each blog post follows a proven pattern that maps directly to knowledge pieces:
1. **Opening quote** — classical or authoritative source (e.g., 《大学》, 《沉思录》, 芒格)
2. **Historical context** — how the idea evolved over time
3. **Core concept** — explained with examples and data
4. **仁言曰** — personal commentary/insight (the "teacher's voice")
5. **Practical takeaway** — how to apply this understanding

This pattern is refined into the book's standard cognitive-science chapter template (adopted from the hello-rust docs learning-science approach):
1. **Who this is for (本章适合谁)** — self-assessment for the reader
2. **What you will learn (你会学到什么)** — 2–4 learning objectives
3. **Prerequisites, path position & estimated reading time (前置要求、路径位置与预计阅读时间)** — links to prior chapters, cross-references, and estimated read time
4. **Opening quote/story (开篇引语/故事)** — retained from the blog pattern
5. **Historical context (历史脉络)** — expanded with a timeline
6. **Core concept (核心概念)** — progressive disclosure, one concept per paragraph; math path derives from intuition ("reinvent")
7. **Common misconceptions (常见误区)** — what feels right and why it fails
8. **Examples, formulas & diagrams (实例与图表)** — concrete examples, dual coding
9. **仁言曰 / 作者说** — kept as a sidebar
10. **Practical takeaway (实践应用)** — how to apply this understanding
11. **Summary & next steps (小结与下一步)** — core takeaways plus next-chapter/path links
12. **Knowledge check (知识检查)** — static, non-graded retrieval prompt (math path: "自己重新发明")

#### Math path: dedicated "reinvent from intuition" template (integrating the same cognitive-science elements)

1. **Who this is for / What you will learn / Prerequisites, path position & estimated reading time (本章适合谁 / 你会学到什么 / 前置要求、路径位置与预计阅读时间)**
2. **Start from an intuitive question or everyday phenomenon (开篇引语/故事)**
3. **Historical context: how intuition led people astray (历史脉络，含时间线)**
4. **Core concept: reinvent step by step from intuition (渐进核心概念；自问自答/对话体可选)**
5. **Common misconceptions (常见误区：为什么错直觉感觉对、为何失败)**
6. **Examples, formulas & diagrams (实例、公式与图表)**
7. **仁言曰 / 作者说 + Practical takeaway (实践应用)**
8. **Summary & next steps (小结与下一步)**
9. **自己重新发明 / Reinvent It Yourself (static knowledge check)**

### Content Gaps (Need New Writing)

| Gap Area              | What's Missing                                          | Priority |
| --------------------- | ------------------------------------------------------- | -------- |
| **自然/科学** path    | Physics basics, evolution, biology fundamentals         | High     |
| **人生** — 幸福       | Happiness research, relationships, meaning of life      | Medium   |
| **思想** — 科学方法   | Scientific method, logic, evidence-based reasoning      | High     |
| **思想** — 哲学基础   | Philosophy basics, ethics, epistemology                 | Medium   |
| **数学** path         | Full new path: 14-chapter worldview math toolkit for 初三 students — probability & statistics, exponential/logarithmic growth, geometry (相似/勾股/圆), rotation & projection, logic & argumentation, quadratic families, functions & modeling (incl. 反比例), calculus intuition, comprehensive self-check | High     |
| **All paths**         | English translations (blog is Chinese-only)             | High     |

### Readiness Summary

- **Ready to refine** (blog exists): ~25 knowledge pieces across 思想, 社会, 人生, 生活
- **Need new writing**: ~25 knowledge pieces, primarily in 自然/科学 and the new 数学 path
- **Total first-release target**: ~50 knowledge pieces across 6 paths
- **Estimated effort**: Refine existing (60%) + Create new (40%)

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Explore a Knowledge Topic from Foundation to Breadth (Priority: P1)

A user opens the book to learn about a topic they know little about. They start from a single concept and follow a logical path that gradually reveals the full landscape of that knowledge area — from its historical origins to modern understanding.

**Why this priority**: This is the core reading experience. Without a clear knowledge path that builds understanding step by step, the platform fails its primary purpose.

**Independent Test**: A reader unfamiliar with a topic can start at the introduction and, by following the chapter sequence, arrive at a coherent understanding of the topic's full scope.

**Acceptance Scenarios**:

1. **Given** a reader with no prior knowledge of a topic, **When** they read chapters in sequence, **Then** they can articulate the key concepts, historical development, and modern understanding of that topic.
2. **Given** a reader at any point in a knowledge path, **When** they ask "how did we get here?", **Then** the text provides the logical and historical reasoning that led to current understanding.

---

### User Story 2 - Distinguish Facts from Pseudoscience (Priority: P2)

A reader encounters a claim and wants to know whether it is established science, a theory, or pseudoscience. The book clearly labels each concept's evidentiary status.

**Why this priority**: Trust is essential. Readers must know they can rely on the content to be truthful and that false claims are identified, not amplified.

**Independent Test**: For any concept in the book, a reader can determine its factual status (established fact, theory, speculation, or debunked pseudoscience) without ambiguity.

**Acceptance Scenarios**:

1. **Given** a concept that is commonly misunderstood, **When** the reader encounters it, **Then** the book explicitly states whether it is fact, theory, or pseudoscience, with reasoning.
2. **Given** a popular pseudoscientific claim, **When** it is mentioned, **Then** the book explains why it fails scientific scrutiny, not just that it is wrong.

---

### User Story 3 - Navigate Across Knowledge Domains (Priority: P3)

A reader finishes one knowledge path and wants to explore related topics. The book provides clear connections between domains — e.g., from psychology to sociology, from physics to philosophy.

**Why this priority**: Cross-domain navigation enriches the learning experience and helps readers build a connected worldview, but is secondary to the core single-path experience.

**Independent Test**: After completing a knowledge path, a reader can identify at least three related paths and understand how they connect.

**Acceptance Scenarios**:

1. **Given** a reader who completed a knowledge path, **When** they look for related topics, **Then** the book provides explicit cross-references showing logical connections.
2. **Given** two related knowledge domains, **When** a reader studies both, **Then** they can articulate how concepts from one inform the other.

---

### User Story 4 - Enjoyable Reading Experience (Priority: P4)

A reader picks up the book for casual reading and finds it engaging, not dry or academic. The language is plain, the pacing is comfortable, and the content feels relevant to their life.

**Why this priority**: Enjoyment drives completion. A book that teaches but bores fails to deliver its value.

**Independent Test**: A casual reader can read for 15+ minutes without feeling fatigued or losing interest.

**Acceptance Scenarios**:

1. **Given** a reader with no academic background, **When** they read any chapter, **Then** they understand the content without needing to re-read passages.
2. **Given** a reader browsing the book, **When** they read a random section, **Then** they find the language accessible and the content relevant to everyday life.

---

### User Story 5 - Multi-Level Learning Paths (Priority: P5)

A reader with different knowledge levels (beginner vs. advanced) can find content appropriate to their level. The structure supports future expansion into "小学" (foundational/easy) and "大学" (advanced/deep) learning tiers.

**Why this priority**: The long-term vision requires serving learners at all levels. The book structure must support this from the start.

**Independent Test**: Knowledge paths can be tagged with difficulty levels; a reader can identify which pieces are foundational vs. advanced.

**Acceptance Scenarios**:

1. **Given** a beginner reader, **When** they browse a knowledge path, **Then** they can identify foundational pieces marked as entry-level.
2. **Given** an advanced reader, **When** they browse a knowledge path, **Then** they can find deeper pieces that build on foundational knowledge.

---

### Edge Cases

- What happens when a topic has genuinely contested scientific views? The book presents multiple perspectives with their evidentiary weight, not false equivalence.
- How does the book handle topics where common sense contradicts science? The book acknowledges the intuitive view, explains why it feels right, then presents the scientific view with evidence.
- What if a reader disagrees with the values presented? The book models values through reasoning, not preaching, and invites critical thinking rather than demanding agreement.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The book MUST organize content into knowledge paths — sequential chapter groupings that take a reader from foundational concepts to comprehensive understanding of a domain.
- **FR-002**: Each knowledge path MUST include the historical development of ideas, showing how understanding evolved over time.
- **FR-003**: Each knowledge path MUST use logical reasoning to connect concepts, so that each new idea follows naturally from prior ones.
- **FR-004**: Every claim MUST be labeled with its evidentiary status: established fact, scientific theory, hypothesis, or debunked pseudoscience, and MUST be traceable to a credible source (cited inline or listed in the chapter's frontmatter `sources` field); no unsourced substantive claims.
- **FR-005**: The book MUST cover topics across six knowledge paths: 思想 (thinking/philosophy), 社会 (society/economics), 人生 (life/growth), 生活 (living/practical wisdom), 自然/科学 (nature/science), and 数学 (mathematics). Each path contains 8–14 knowledge pieces (non-math paths: 8–10; the 数学 path: 14 per FR-015).
- **FR-006**: Content MUST be written in plain language accessible to readers without specialized education.
- **FR-007**: Each chapter MUST identify and address at least one common misconception related to its topic.
- **FR-008**: The book MUST provide cross-references between related knowledge paths so readers can navigate from one domain to connected ones.
- **FR-009**: Content MUST model positive values (intellectual honesty, curiosity, empathy, critical thinking) through its writing approach, not through explicit preaching.
- **FR-010**: The book MUST be structured so that any single knowledge path is independently readable and valuable without requiring other paths to be read first.
- **FR-011**: The book MUST support multiple languages. Chinese and English are the first two supported languages; the structure MUST allow additional languages to be added without redesign.
- **FR-012**: Each knowledge piece MUST be short and self-contained — readable and comprehensible in minutes, not hours. Content is curated for quick learning, not encyclopedic completeness.
- **FR-013**: Each knowledge piece MUST be tagged with a difficulty level (foundational/intermediate/advanced) to support future multi-tier learning paths (小学 → 大学).
- **FR-014**: The content structure MUST be machine-readable and extensible to support future AI-assisted features: personalized learning paths, content recommendation, and interactive tutoring.
- **FR-015**: The book MUST include a dedicated 数学 (mathematics) knowledge path targeting 初三 (Grade 9) junior-high students aiming to improve their math ability, covering the "worldview math toolkit" — probability & statistics, exponential/logarithmic growth, junior-high geometry foundations (similar triangles, Pythagorean theorem, circles), logic & argumentation, calculus intuition, and functions & modeling (8–14 pieces) — written in a "reinvent from intuition" style that derives concepts from first principles rather than presenting memorized formulas or jargon. It MUST start from math already covered by Grade 9 (no above-curriculum prerequisites) and extend upward to worldview concepts; it MUST NOT be drill or exam-prep oriented. The geometry chapters MUST cover the core 初三 geometry curriculum (相似三角形, 勾股定理, 圆) using real-world reconstruction scenes (shadow-measuring, diagonal-walking, wheel-shape) and MUST connect to existing path themes (scale thinking, accumulation/integration). 初三 curriculum coverage MUST extend via two additional thematic chapters — a quadratic chapter (二次根式, 一元二次方程, 二次函数) and a transformation/projection chapter (旋转, 投影与视图) — while 反比例函数 is woven into the functions & modeling chapter and 锐角三角函数 (acute-angle trig ratios, curriculum-only scope) is woven into the Pythagorean chapter as a closing section. Curriculum coverage is an author-internal completeness target only: reader-facing pages MUST present the material as plain knowledge content and MUST NOT frame it as 初三 curriculum-aligned material, claim textbook alignment, name curriculum standards or textbook editions (e.g., 课标, 人教版), or include a curriculum-mapping table.
- **FR-016**: The "reinvent from intuition" writing style (inspired by 《烧掉数学书，重新发明数学》) MUST apply to all quantitative, logical, and formal content across every knowledge path — characterized by deriving ideas from intuition and first principles, avoiding jargon and rote memorization, using self-questioning dialogue, restrained humor, and optional dialogue-format exposition (对话体) — without copying the source book's chapter structure or specific passages. The style MUST be implemented as guided reconstruction, not explanation: each chapter embeds 2–3 "停下来想一想" (stop-and-think) blocks at key turning points where the reader's intuition is challenged; after each block, the text reveals the surprising fact and names the insight ("你刚才发现了什么"); mathematical formulas appear only AFTER the reader has discovered the underlying pattern, introduced as "what you just found" rather than as given knowledge; and each key formula (formula cluster) is followed by an anchor line ("忘了这条公式，回到[场景]重新走一遍就行") tying it to its reconstruction path (validator: ≥2 停下来想一想 blocks per chapter; ≥1 anchor line in every chapter with display formulas). The author's voice poses questions and reveals surprises; the reader is the protagonist who makes predictions, encounters contradictions, and discovers the pattern.
- **FR-017**: Every 数学 knowledge piece MUST end with a "reinvent it yourself" self-check (verifying readers can re-derive and explain the core concept from intuition without formula recall), and the 数学 path MUST end with a comprehensive self-check.
- **FR-018**: The book MUST render mathematical formulas at build time using the `mdbook-katex` preprocessor, authoring inline formulas with `$...$` and display formulas with `$$...$$`; all formulas MUST be pre-rendered to static HTML/CSS with no runtime JS/CDN dependency so they remain readable offline. Chinese text inside formulas MUST use KaTeX text mode (`\text{...}`).
- **FR-019**: The book MUST support charts and diagrams — static SVG/PNG images (function graphs, data charts) and text-based diagrams via the `mdbook-mermaid` preprocessor (historical timelines, flow/relationship diagrams) — as non-interactive, static renderings consistent with the book's reading-only experience. The 数学 path MUST use formulas and charts/diagrams; the other five paths MAY use them as needed (e.g., data charts, science diagrams, historical timelines in Mermaid) without a per-piece requirement.
- **FR-020**: Every knowledge piece MUST end with a static, non-graded active-recall/knowledge-check prompt (collapsible `<details>` reference points/answers are allowed) and MUST NOT include an interactive quiz system, scoring, or quiz UI. For 数学 pieces, the "reinvent it yourself" self-check (FR-017) fulfills this prompt.
- **FR-021**: Every non-math knowledge piece MUST follow the standard cognitive-science chapter template: who this is for, learning objectives, prerequisites & path position, opening quote/story, historical context, progressive core concept, common misconceptions, examples/formulas/diagrams, 仁言曰/author's note, practical takeaway, summary & next steps, and static knowledge check (FR-020). The 数学 path MUST use the dedicated "reinvent from intuition" template that integrates the same required cognitive-science elements around first-principles derivation (see Content Pattern).
- **FR-022**: Every chapter MUST declare frontmatter `prerequisites` (list of relative links to prior chapters; empty for a path's first chapter) and `estimated_read_minutes` (integer 1–5, consistent with SC-008). The `learning_path` page MUST display each chapter's prerequisites, difficulty, estimated reading time, and checkpoints aligned with its learning objectives/knowledge check.
- **FR-023**: Every knowledge path MUST include (a) a mid-path stage review after approximately chapter 5 (a small review chapter or review section with collapsible core points and a comprehensive self-check) and (b) a path-end comprehensive review/self-check covering the whole path; every chapter retains its short recall/review hook (SC-014). Both reviews use static retrieval prompts (no interactive quiz UI); the 数学 path uses the "reinvent it yourself" self-check format. If implemented as a separate chapter, a review chapter counts within the path's 8–14-piece budget (math path: 14 chapters, path-end review at order 14).
- **FR-024**: Writing MUST follow natural plain-language prose and cognitive-load guidelines: one main idea per paragraph, usually 2–5 connected complete sentences; there is NO rigid 20-character Chinese sentence cap (the former cap is retired because it produced AI-style staccato fragments); avoid a high share of very short fragments and unnecessarily tangled sentences; introduce technical terms with everyday examples, explain causal steps rather than listing slogans, and use descriptive subheadings or visual breaks for navigation; summaries at chapter, path, and book levels; progressive complexity; and an encouraging, supportive, non-textbook voice using "你/我们", plain language, concrete grounding, and avoiding performative intimacy, empty aphorisms, and "显然/简单/只需" and "obviously/simply/just". Dialogue-format exposition (对话体) MAY be used where it advances understanding. Within this natural prose, chapters use a reconstruction voice ("你试试看" / "先猜一猜") rather than an explanatory voice ("我给你讲" / "下面介绍"), and embed stop-and-think moments that ask the reader to predict before revealing.
- **FR-025**: The book MUST include a cross-path mental-models overview supporting page per language (`src/<lang>/mental_models.md`: 多元思维模型/知识结构总览) that summarizes the core mental models drawn from all six paths, cross-disciplinary connections, and inversion/checklist guidance. Every chapter MUST annotate its associated mental models in frontmatter `models` (≥1 entry).
- **FR-026**: Phase 1 MUST deliver the AI-era learning layer as static content and machine-readable metadata only — every knowledge path includes frontier academic questions, latest industry/practice progress, expert learning methods, a knowledge graph, assessment knowledge points, and a static repeated-review path — with NO online AI service, dynamic personalization, or interactive tutor built in Phase 1.
- **FR-027**: Each knowledge path MUST provide a machine-readable knowledge graph file at `src/<lang>/<path>/graph.json` (or `.yml`), with nodes for concepts, mental models, and assessment knowledge points, and edges for prerequisites, related links, and cross-path links. Every chapter MUST reference its concepts and assessment points in frontmatter `concepts` and `assessment_points`; a Mermaid graph rendered from the same data MUST be included for readers.
- **FR-028**: Every knowledge path MUST include a "Frontier & Expert Perspective (前沿与专家视角)" chapter or dedicated section (at or near path end) containing: 2–3 frontier academic questions with consensus/dispute boundaries and strongest arguments; for each question, latest industry/practice progress; how experts learn and judge (methods/habits/signals); and sources with an information `as_of` date. Information older than 12 months MUST be reviewed or explicitly labeled historical. Chapters MAY link to related frontier questions.
- **FR-029**: Every knowledge path MUST provide a static mastery loop: (a) chapter assessment knowledge-point lists (frontmatter/graph); (b) stage self-tests with concrete mastery criteria (explain in own words, re-derive, or give an example); (c) remediation guidance mapping unmet criteria back to relevant prerequisite chapters via graph edges, then returning to the stage self-test; (d) a static printable progress checklist (Markdown checkboxes). No runtime tracking or AI-driven dynamic path is required in Phase 1.
- **FR-030**: Universal values knowledge MUST be a cross-path thread (not a separate knowledge path): every chapter MUST annotate its associated values themes in frontmatter `values` (≥1 entry from a canonical list such as rationality, integrity, curiosity, empathy, critical thinking, long-termism/prudence); each language MUST include a `values.md` supporting page summarizing universal-values knowledge, cases, and reflection prompts. Values MUST be modeled through reasoning rather than preached (FR-009).

### Key Entities

- **Knowledge Path**: A sequenced collection of chapters that together cover one domain of understanding (e.g., "Understanding Human Behavior," "How the Physical World Works"). Has a starting point, logical progression, defined scope, and difficulty range.
- **Chapter (Knowledge Piece)**: A single unit within a knowledge path. Covers one concept or cluster of related concepts. Short and self-contained — readable in minutes. Includes historical context, logical reasoning, misconception addressing, cross-references, and a difficulty level tag.
- **Concept**: An individual idea or fact within a chapter. Has an evidentiary status, a plain-language explanation, and (optionally) connections to concepts in other chapters or paths.
- **Misconception**: A commonly held but incorrect or incomplete belief about a topic. Each is paired with the correct understanding and an explanation of why the misconception persists.
- **Learning Level**: A difficulty classification (foundational/intermediate/advanced) that maps to the long-term vision of 小学 (elementary) → 大学 (university) tiers.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A reader with no prior knowledge of a topic can articulate its key concepts after completing one knowledge path, as verified by a comprehension self-check at the path's end.
- **SC-002**: 90%+ of chapters pass a readability assessment confirming high-school-level accessibility — English measured by Flesch-Kincaid Grade Level ≤ 12; Chinese measured by the FR-024 natural-prose metrics (mean sentence length, ≤12-char short-sentence ratio, >60-char long-sentence ratio) targeting a high-school-accessible level, with results recorded with the validation run.
- **SC-003**: Every knowledge path includes at least one historical timeline showing how understanding of the topic evolved.
- **SC-004**: Every chapter explicitly addresses at least one common misconception with explanation.
- **SC-005**: An editorial check confirms every chapter distinguishes fact, theory, hypothesis, and pseudoscience. Post-launch, readers MAY optionally report via an external feedback form linked from the FAQ whether they can distinguish facts from pseudoscience — target: 85%+ agreement. Feedback collection is post-launch and not part of the static build.
- **SC-006**: A reader can navigate from any chapter to at least two related chapters in different knowledge paths through explicit cross-references.
- **SC-007**: Both Chinese and English versions of every knowledge path are available; a reader can switch between languages at the knowledge-path level.
- **SC-008**: Every knowledge piece can be read and understood in 5 minutes or less (`estimated_read_minutes` ≤ 5) by a reader with high-school education.
- **SC-009**: Every knowledge piece has a difficulty level tag; readers can find level-appropriate content via a static learning-path index grouped by foundational/intermediate/advanced (no interactive filter required).
- **SC-010**: The content structure (SUMMARY.md, chapter frontmatter) is machine-parseable and can be consumed by future AI tooling without restructuring.
- **SC-011**: Every 数学 piece ends with a "reinvent it yourself" self-check and the path ends with a comprehensive self-check; success is measured by whether a 初三 reader can independently re-derive and explain the core concept from intuition without formula recall — not by exam scores.
- **SC-012**: All formulas in the 数学 path are pre-rendered at build time by `mdbook-katex` and render correctly in the built HTML with no runtime/CDN dependency; no raw `$...$` / `$$...$$` delimiters appear as visible plain text, and formulas render offline.
- **SC-013**: Charts and diagrams render correctly in the built HTML; Mermaid diagram source stays in Markdown (machine-readable), and static images ship as SVG/PNG assets.
- **SC-014**: An editorial quality review confirms that: each knowledge path is independently readable without requiring any other path (FR-010); positive values are modeled through reasoning rather than preaching (FR-009); and each chapter includes a short recall/retrieval hook supporting spaced review (constitution I).
- **SC-015**: Every chapter ends with a static, non-graded active-recall/knowledge-check prompt (no interactive quiz or scoring UI); `math` pieces use the "reinvent it yourself" self-check format.
- **SC-016**: 100% of chapters contain all required cognitive-science chapter template elements (FR-021: standard template for non-math paths, math "reinvent from intuition" template for 数学), verified by structural checks in `scripts/validate_book.py` plus editorial review.
- **SC-017**: Every chapter frontmatter includes valid `prerequisites` and `estimated_read_minutes` (1–5); the `learning_path` index for each path displays prerequisites, difficulty, estimated reading time, and checkpoints for every chapter.
- **SC-018**: Every knowledge path includes a mid-path stage review (around chapter 5) and a path-end comprehensive review/self-check, both using static retrieval prompts with collapsible reference points and no interactive quiz UI; 数学 path self-checks use the "reinvent it yourself" format.
- **SC-019**: The path-level FR-024 natural-prose metrics pass (mean sentence length ≥20 chars, ≤12-char short-sentence ratio ≤30%, >60-char long-sentence ratio ≤15%; formulas/tables/diagrams/code blocks exempt), and editorial voice review confirms an encouraging, non-textbook tone with plain-language explanations and optional dialogue used naturally where helpful.
- **SC-020**: Every chapter declares ≥1 associated mental model in frontmatter `models`; each language has a `mental_models.md` overview mapping all models to chapters across the six paths, including cross-disciplinary connections and inversion/checklist guidance.
- **SC-021**: The Phase 1 build contains no runtime AI service, dynamic personalization, or interactive tutor; all AI-era learning features ship as static Markdown/assets and machine-readable metadata validated offline.
- **SC-022**: All six paths in both languages ship a machine-readable graph file; every chapter references ≥1 concept and ≥1 assessment point resolving to nodes in its path graph; the rendered Mermaid graph matches the graph data; the validator confirms graph integrity (no dangling references; prerequisite edges acyclic).
- **SC-023**: All six paths (zh + en) include the Frontier & Expert Perspective chapter/section with 2–3 frontier questions, industry progress, expert-learning notes, sources, and an `as_of` date; validator/editorial checks confirm required fields, and any `as_of` older than 12 months is flagged for review or marked historical.
- **SC-024**: Each path contains the static mastery-loop artifacts (assessment-point lists, mastery criteria, prerequisite-based remediation guidance, static progress checklist); an editorial review confirms unmet-criteria routing points to valid prerequisite chapters via graph edges.
- **SC-025**: Every chapter declares ≥1 universal-values theme in frontmatter `values` from the canonical list; each language provides `values.md` summarizing values themes with cases and reflection prompts; editorial review confirms values are modeled through reasoning, not preached.

## Assumptions

- The book is delivered as an mdbook (static HTML), readable in any browser.
- Target audience is general readers with high-school-level education, no specialized background assumed.
- **Math path audience**: The 数学 path specifically targets 初三 (Grade 9) junior-high students seeking to improve math; content starts from junior-high-level math and builds upward, while other paths remain aimed at general readers.
- **Math path positioning**: Starts from Grade 9 math (no above-curriculum prerequisites) and extends upward to worldview concepts via the "reinvent from intuition" style; deliberately not drill/exam-prep or score-ranking oriented.
- Content covers broad general knowledge, not deep academic specialization.
- The book supports multiple languages. Chinese (zh) and English (en) are the first two; the book structure is language-agnostic to allow future additions.
- Initial scope covers 5-10 knowledge paths; expansion is iterative.
- Factual claims will be sourced from peer-reviewed, consensus-backed scientific literature.
- The book does not require interactivity — it is a reading experience, not a course platform.
- Content format is short, curated knowledge pieces — not wiki-style encyclopedic entries. Each piece is designed for quick comprehension, not exhaustive reference.
- **Phase 1 scope**: This spec covers the knowledge book foundation, including the static AI-era learning layer (frontier questions/industry progress/expert methods, knowledge graph, assessment knowledge points, static review paths). Online AI services, dynamic personalized paths, and interactive tutoring remain future phases.
- **Platform extensibility**: The book structure is designed to be the content layer of a future AI-era educational platform (大学 + 小学).
- **Content source**: The user's blog (blog.renyan.org) provides 60%+ of initial content — 34 weekly reflections, 10+ reading notes, 4 annual reading summaries (400+ books). Content will be refined, fact-checked, and restructured from blog format to knowledge piece format.
- **Content pattern**: Blog posts follow a proven structure (quote → history → concept → 仁言曰 → takeaway) that maps directly to the book's chapter format. This pattern will be standardized and enhanced.
- **Math path**: The 数学 knowledge path is included in Phase 1 and uses the "reinvent from intuition" style — concepts are derived from first principles and everyday intuition, not presented as memorized formulas.
- **Delivery order**: The 数学 path is the first content deliverable (8–14 pieces; final 14 chapters incl. path-end self-check per FR-015); formula display and chart/diagram support land together with it; the other five paths follow.
- **Formula rendering**: The `mdbook-katex` preprocessor renders `$...$` / `$$...$$` to static HTML/CSS at build time with no runtime JS or CDN; builds require the `mdbook-katex` binary. `mdbook-mathpunc` is applied to prevent line breaks between inline math and Chinese punctuation; Chinese text inside formulas uses KaTeX text mode (`\text{...}`).
- **Charts & diagrams**: Static SVG/PNG images plus `mdbook-mermaid` text diagrams (Mermaid code blocks in Markdown); no interactive charting libraries. Mermaid diagrams require client-side JavaScript to render (offline via local copied assets), while static images need no JS.
- **Reader feedback (SC-005)**: Reader feedback is optional and collected post-launch via an external feedback form linked from the FAQ; no feedback UI is required in the static book.
- **Level lookup (SC-009)**: Level-based navigation is provided by a static `learning_path` index grouped by foundational/intermediate/advanced; no interactive filter is required. Each entry shows prerequisites, difficulty, estimated read time, and checkpoints (FR-022/SC-017).
- **Knowledge checks (FR-020)**: Static, non-graded active-recall prompts (collapsible `<details>` reference points/answers allowed) are part of the reading experience; no interactive quiz system or scoring exists.
- **Voice & dialogue (FR-024)**: The book may use dialogue/self-questioning formats where they make knowledge more accessible; the tone is supportive and universal (普适), not textbook-stiff.
- **Mental models (FR-025)**: A per-language `mental_models.md` page provides the cross-path latticework overview; every chapter lists its associated models in frontmatter `models`.
- **Knowledge graph (FR-027)**: Each path has a machine-readable graph file (JSON/YAML) with concept/model/assessment nodes and prerequisite/related/cross-path edges; chapters reference nodes via frontmatter; Mermaid diagrams render from the same data.
- **Frontier & expert perspective (FR-028)**: Each path includes a Frontier & Expert Perspective chapter/section with 2–3 frontier questions, industry progress, expert-learning practices, sources, and an `as_of` date; stale content (>12 months) is reviewed or marked historical.
- **Mastery loop (FR-029)**: Each path provides a static mastery loop (assessment-point lists, self-test criteria, prerequisite-based remediation routing via graph edges, printable progress checklist); no runtime progress tracking is required.
- **Universal values (FR-030)**: Values are a cross-path thread; chapters tag values themes in frontmatter `values`, and a per-language `values.md` supporting page collects values knowledge, cases, and reflection prompts; modeled through reasoning, not preaching.
