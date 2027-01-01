# Hello World · 你好世界

[公开试读](https://savechina.github.io/hello-world/zh/introduction.html) · [English preview](https://savechina.github.io/hello-world/en/introduction.html)

全书六个领域，共 59 章，每章均有中英文版。知识来源、反例与双语内容仍在复核，学习效果尚待真实读者验证。

The book covers six fields in 59 chapters, each available in Chinese and English. Source checks, counterexamples and translation reviews are ongoing. Reader studies are pending.
[按问题选路径](src/zh/learning_path.md) · [六个领域的逐章复核](review/domains.md)

读这本书，先试着自己找出规律，再去查条件和反例。比如社区只有一台投影仪，柜台和电话都能接单。两边都准确地查了记录，为什么仍可能许给两个人？从[这张票](src/zh/craft/02-design-and-abstraction.md#one-ticket)开始，写下自己的办法，再交给另一个人试。

## 主目录与归档

**唯一维护的正文是 [src/](src/)。** 中文和英文各 59 章。数学 14 章，思想、自然、社会、人生、创造各 9 章。每种语言另有 9 篇导读和 6 篇前沿。今后直接在新分支里改这套文件。

| 路径 | 用途 |
|---|---|
| [src/SUMMARY.md](src/SUMMARY.md) 和 [book.toml](book.toml) | 目录、语言、站点地址和 mdBook 预处理器 |
| [assets/](assets/) 和 [theme/](theme/) | 语言切换、搜索、阅读停顿、导航与版面 |
| [scripts/](scripts/) 和 [tests/](tests/) | 构建、章节校验、出处和旧链接检查、浏览器测试与发布准备 |
| [review/](review/workflow.md) 和 [REVIEW.md](REVIEW.md) | 本地三稿比读、知识核查、来源与证明。构建脚本只抽取读者可见的引用和书签 |
| [legacy.json](legacy.json) | 旧地址和章节书签到新位置的映射 |
| [old/published/](old/README.md) | 首次切换前的中文数学 14 章，供整站回退 |
| [old/m1/](old/m1/src/SUMMARY.md) | 冻结的 108 章双语书稿，供试读复现和原文比对 |
| [docs/specs/001-general-knowledge/](docs/specs/001-general-knowledge/quickstart.md) | 规格、验证步骤和发布决定 |

根目录 `book/` 是唯一的网站输出。编辑用的比读页和练习保存在 `build/` 和 `output/`。网站不打包内部复核文件、试读表单和评分材料。读者记录须保存在仓库外。

## 本地阅读

在仓库根目录运行下列命令。工具版本见[现有 GitHub 工作流](.github/workflows/book.yml)。构建前先停止本仓库的 `mdbook serve` 进程。

```sh
mdbook build
python3 scripts/fix_book_urls.py
python3 scripts/validate_book.py
python3 -m http.server 3000 --bind 127.0.0.1 --directory book
```

打开[中文](http://127.0.0.1:3000/zh/introduction.html)或 [English](http://127.0.0.1:3000/en/introduction.html)。边改边看时，可在根目录运行 `mdbook serve --hostname 127.0.0.1 --port 3000`，同一端口只用一种预览方式。网址修正与旧链接生成需要上面的完整构建流程。

修订章节后运行 `python3 scripts/sync_reading_times.py`。用 `python3 scripts/harness.py` 检查整本书、重建本地复核页并验证中英文导航。发布前另跑 `python3 -m unittest discover -s tests` 以及 `node scripts/test_reader.cjs`。浏览器检查需要 Playwright 和 Chromium。离线阅读请保留整个 `book/`，直接打开 `book/index.html`。

## 什么时候可以替换公开版

当前[发布记录](docs/specs/001-general-knowledge/quickstart.md#edition-decision)为 **HOLD**。线上试读版和本地书稿均为中英文各 59 章。正式替换还要核对以下证据。

| 条件 | 核对什么 |
|---|---|
| 原版试读 SC-030 | 8–12 位初三读者在同一份 M1 书稿上的即时和第七天配对结果，按登记的四条规则判定。目前没有观测记录。 |
| 候选稿独立复核 | 分别检查中文和英文的知识主张、来源、反例与迁移去向。对 53 个教学模型和 6 个复习章先独立作答，再核对解法与替代方案。[逐章记录](review/domains.md)供编辑对照。 |
| 正式决定 T258 | 把批准决定与审核过的书稿和完整网站逐一对应。更改网站文件后重新核对。上线前还要核对当时的公开版，以便准确回退。 |

世界内核的陌生题研究和微积分重建研究各有独立方案。两项都没有观察结果，不能用来代替 M1 试读。试读题纸与评分表保持原样，不对外发放。

## 复用现有 GitHub Actions 发布主稿

沿用 [Build and Publish Book](.github/workflows/book.yml)、原来的 Pages 地址和下载包名 `hello-world-book`。公开仓库继续从根目录构建。

```text
日常构建    src/            →  mdbook build →  book/
以后修订    分支改 src/      →  PR 审核       →  合入 main    →  同一条工作流
历史版本    按 Git 提交号回查，本地 old/ 保留两份特殊快照
```

### 现在可以在本地做什么

按[构建说明](AGENTS.md#commands)验证主目录后，在仓库根目录运行以下命令。

```sh
python3 scripts/editions.py verify
python3 scripts/editions.py rehearse
python3 scripts/editions.py publication
```

第一条核对版本和试读材料。第二条在临时目录分别重建两份归档、主目录和仅含公开文件的 mdBook 项目，核对原始书稿和整个网站，再演练切换与回退。第三条读取正式决定，当前为 `publish=false`。三条命令都不会发布。

### 试读版与后续更新

当前线上试读版来自提交 `6d4aca3`。包含 `scripts/editions.py` 的编辑工作区只运行验证，推送到主分支也不会替换线上站点。可用 `git show 6d4aca3:release.json` 查看当时的发布记录。

下次更新前，先将线上文件与该次发布的试读站点核对，保留可回退的提交。首次试读导出命令核对的是更早的 14 章归档，不能直接用于替换当前试读版。按[公开项目清单](docs/specs/001-general-knowledge/quickstart.md#public-mdbook)导出独立项目，重新核对书稿、网站和发布决定。只有通过审核的公开项目推送到 `main` 后才会触发部署。
