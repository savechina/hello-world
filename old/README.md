# 旧版留存与恢复

要恢复网上收藏的微积分推导，请找公开稿。要复核试读登记的内容，请找 M1。两个版本都能在本地单独构建。

| 要恢复什么 | 使用哪份文件 | 核对依据 |
|---|---|---|
| [公开站](https://savechina.github.io/hello-world/)的中文数学 14 章 | [published/](published/src/SUMMARY.md) | [公开源码](https://github.com/savechina/hello-world/blob/20daef9228efaf013813a8ef0f061a35c565580f/src/SUMMARY.md)及[网页与标题清单](published/inventory.json) |
| 登记试读前完成勘误的 108 章双语书稿 | [m1/](m1/src/SUMMARY.md) | [237 个输入文件](m1/inventory.json)与迁移前的试读基线逐项相符。M1 登记号是 `5d69619b1782` 开头的全文摘要，与较早的 T219 提交有别。 |

2026-12-30 核对时，公开站的根地址、目录和已知的全部 133 个可读取文件与重建结果逐字节相符。静态构建另含本地 `.nojekyll` 标记。公开稿包括 20 个阅读页面、294 个标题。此记录只描述核对时的版本。正式切换前如站点已经改变，先比对并保存新的发布版本。

## 在本地还原

仓库根目录运行 `python3 scripts/editions.py verify`，核对这两个目录和试读材料。若有本次公开站文件的本地副本，可用 `python3 scripts/editions.py verify --readback 站点副本目录` 比对。副本根部应是 `index.html`。命令不会联网。

按[构建配置](../.github/workflows/book.yml)安装工具。要复现公开稿，在仓库根目录运行下列命令。

```sh
cd old/published
mdbook build
python3 scripts/fix_book_urls.py
python3 scripts/validate_book.py
python3 -m unittest discover -s tests
python3 -m http.server 3001 --bind 127.0.0.1 --directory book
```

打开[公开稿本地预览](http://127.0.0.1:3001/zh/introduction.html)。若需对照试读版，在另一个终端从仓库根目录执行。

```sh
cd old/m1
mdbook build
python3 scripts/fix_book_urls.py
python3 -m http.server 3002 --bind 127.0.0.1 --directory book
```

打开[试读版中文](http://127.0.0.1:3002/zh/introduction.html)或 [English](http://127.0.0.1:3002/en/introduction.html)。这两个目录都不存储试题、评分或观测数据。档案保留旧说法，学习请看[候选稿](../REVIEW.md)。例如公开稿积分章把导数回指到第 7 章，候选稿已指向[第 12 章](../src/zh/math/12-calculus-rates.md)。

## 正式切换之后

`published/` 固定保存首次切换前的中文数学版，`m1/` 固定保存登记试读版。后续版本在主仓库中通过 Git 提交和标签留存。核对上线结果后给相应提交打版本标签，记录网站标识。日常修订从主分支新建工作分支，在同一个 `src/` 中完成。查阅历史版本时可以在独立目录检出，不需要新增常驻的旧稿目录。

## 需要回退时

按[发布记录](../docs/specs/001-general-knowledge/quickstart.md#edition-decision)先核对上线前的版本。恢复本次核对的公开稿，应在空目录中构建 `old/published/book/`，比对整份文件清单，再以整站替换。只发布已经核对的静态网页目录。若将旧页覆盖在新站上，新增的英文页和其他领域的文件会残留。两份存档的书稿、主题、资源和脚本均单独保留，日常只改 [src/](../src/)。后续版本回退时，使用上一个已核验的发布标签和对应整站，避免误退到最早的数学版。
