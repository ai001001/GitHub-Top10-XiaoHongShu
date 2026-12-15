# GitHub Top10 × 小红书

GitHub 热门开源项目 Top 10 的分析报告，加上每个项目一篇可以直接发布的小红书笔记，包括 3 个备选标题、正文、标签和 3 张 1080×1440 配图。

**在线浏览：** https://ai001001.github.io/GitHub-Top10-XiaoHongShu/

| 版本 | 数据来源与口径 | Top 10 |
| --- | --- | --- |
| [2026-12-15](reports/2026-12-15.md) | GitHub 官方 Trending 月榜（近 30 天，12/15 快照，经 GitStock 存档读取） | Orca、T3 Code、Superpowers、last30days、CLI-Anything、anthropics/skills、MiniMind、ffmpeg-skill、Stitch Skills、Cursor Plugins |
| [2026-12-14](reports/2026-12-14.md) | moststarred 近 30 天增长榜（截至 12/13，GitHub star 历史） | Orca、T3 Code、dsh-Go、mattpocock/skills、Modern Web Guidance、Ponytail、Superpowers、ECC、Firecrawl、Strata |
| [2026-12-13](reports/2026-12-13.md) | GitNova 12 月增长榜（12/1–12/13 上午） | Orca、Sculta、dsh-Go、T3 Code、Strata、FreeHand、awesome-design-md、mattpocock/skills、ICM Architect、Magnitude |
| [2026-12-12](reports/2026-12-12.md) | GitNova 12 月增长榜（12/1–12/12） | Orca、Sculta、T3 Code、dsh-Go、Strata、FreeHand、awesome-design-md、ICM Architect、mattpocock/skills、Magnitude |
| [2026-10-22](reports/2026-10-22.md) | GitNova 10 月增长榜（10/1–10/22） | PhotoCraft、HowToLiveBetter、ArtCraft、VoiceStudio、mattpocock/skills、Strata、ponytail、cleanyourtv、Orca、DeepInfer |
| [2026-10-13](reports/2026-10-13.md) | GitHub 官方 Trending 月榜（近 30 天） | VoiceStudio、Hindsight、OpenCodeReview、ECC、Paperclip、AI Engineering from Scratch、colibri、HyperFrames、Agent Skills、WeKnora |

数据都是抓取当天的快照。发布笔记前，请到各项目的 GitHub 仓库核对最新 Star 数和安装方式。

## 目录结构

```
PROMPT.md            可复用提示词：复制到新对话即可重新跑一期
editions/            每期报告的原始 Markdown（图片位置是占位符）
reports/             每期报告的 Markdown，已插入配图，可直接在 GitHub 上阅读
scripts/
  render.py          10-13 版首图生成脚本
  inner.py           10-13 版内页图生成脚本
  v2.py              10-22 版全部 30 张图的生成脚本（复用前两个脚本的样式）
  build_20261212.py  12-12 版全部 30 张图的生成脚本
  build_20261213.py  12-13 版全部 30 张图的生成脚本
  build_20261214.py  12-14 版全部 30 张图的生成脚本
  build_20261215.py  12-15 版全部 30 张图的生成脚本
  build_site.py      用 editions/ 生成 reports/ 和网站 docs/
docs/                GitHub Pages 网站
  index.html         最新一期
  2026-10-13.html    往期
  assets/<日期>/     配图，按 01-1（首图）、01-2、01-3（内页）命名
  downloads/         每期的 Word 报告和配图压缩包
```

## 重新生成

需要 Python 3、Playwright（Chromium）、python-markdown，以及中文字体 Noto Sans CJK SC。

```bash
pip install playwright markdown
playwright install chromium

# 生成配图（输出到 scripts/out/<日期>/）
cd scripts
python3 render.py && python3 inner.py   # 10-13 版
python3 v2.py                           # 10-22 版
python3 build_20261212.py               # 12-12 版
python3 build_20261213.py               # 12-13 版
python3 build_20261214.py               # 12-14 版
python3 build_20261215.py               # 12-15 版
cd ..

# 生成网站和 Markdown 报告
python3 scripts/build_site.py
```

## 新增一期

1. 用 [PROMPT.md](PROMPT.md) 里的提示词跑一期，导出报告 Markdown，存为 `editions/<日期>.md`。
2. 把 30 张配图放进 `docs/assets/<日期>/`，命名为 `01-1.png` … `10-3.png`。
3. 把 Word 报告和配图压缩包放进 `docs/downloads/`。
4. 在 `scripts/build_site.py` 的 `EDITIONS` 列表最前面加一项，然后运行脚本，提交并推送。
5. 网站由 `gh-pages` 分支提供，内容就是 `docs/` 目录。推送 main 之后，再运行下面这条命令更新网站：

   ```bash
   git subtree push --prefix docs origin gh-pages
   ```

   如果你在仓库 Settings → Pages 里把来源改成了 `main` 分支的 `/docs` 目录，就不需要这一步。
