"""12-15 版全部 30 张配图（复用 render.py / inner.py 的样式）。在 scripts/ 目录下运行：python3 build_20261215.py

本期数据回到 GitHub 官方 Trending 月榜。Orca、T3 Code、Superpowers 沿用 12-14 版画面（数据按本期更新）；
last30days、CLI-Anything、anthropics/skills、MiniMind、ffmpeg-skill、Stitch Skills、Cursor Plugins 为新画面。"""
import asyncio, os
from playwright.async_api import async_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
P = {"__file__": os.path.join(HERE, "build_20261214.py")}
exec(open(os.path.join(HERE, "build_20261214.py")).read().rsplit("async def main", 1)[0], P)
R, I = P["R"], P["I"]
DARK, LIGHT, PAL = P["DARK"], P["LIGHT"], P["PAL"]
steps, grid, vs = P["steps"], P["grid"], P["vs"]
chips, cmp, three, pipe = P["chips"], P["cmp"], P["three"], P["pipe"]

DATE = "2026-12-15"
OUT = os.path.join(HERE, "out", DATE)
os.makedirs(OUT, exist_ok=True)

META = {  # 按 12-15 版排名（GitHub Trending 月榜 stars this month）
 1: ("Orca", "stablyai/orca", "58,260"),
 2: ("T3 Code", "pingdotgg/t3code", "40,791"),
 3: ("Superpowers", "obra/superpowers", "24,353"),
 4: ("last30days", "mvanhorn/last30days-skill", "17,116"),
 5: ("CLI-Anything", "HKUDS/CLI-Anything", "15,006"),
 6: ("anthropics/skills", "anthropics/skills", "14,166"),
 7: ("MiniMind", "jingyaogong/minimind", "11,989"),
 8: ("ffmpeg-skill", "kajisho5/ffmpeg-skill", "11,181"),
 9: ("Stitch Skills", "google-labs-code/stitch-skills", "9,400"),
 10: ("Cursor Plugins", "cursor/plugins", "8,361"),
}


def term(lines, note):
    return '<div class="term">' + '<br>'.join(lines) + '</div>' + f'<div class="note">{note}</div>'


C, Z = '<span class="zh">', '</span>'
PR = '<span class="p">$</span> '
PG = '<span class="p">&gt;</span> '

OLD_C, OLD_I = P["COVER"], P["INNER"]  # 12-14 版编号：1 Orca、2 T3 Code、7 Superpowers

COVER = {
 1: dict(OLD_C[1]),
 2: dict(OLD_C[2]),
 3: dict(OLD_C[7]),
 4: dict(h1="一句话<br>搜遍全网<br>近 30 天", sub="Reddit · X · YouTube · HN<br>AI 汇总成一份简报",
         vis=chips(["Reddit", "X", "YouTube", "HN", "Polymarket", "GitHub"], (0, 3))),
 5: dict(h1="让所有<br>软件都能<br>被 AI 用", sub="给软件生成命令行，Agent 直接调用",
         vis=cmp("以前", "✕ 软件没有 API<br>✕ AI 只能干看", "CLI-Anything", "✓ 文字命令操作<br>✓ 输出 JSON")),
 6: dict(h1="官方<br>技能库<br>照着写", sub="一个文件夹 + 一个 SKILL.md<br>就是一个技能",
         vis=chips(["docx", "pdf", "pptx", "xlsx", "设计", "开发"], (0, 1, 2, 3))),
 7: dict(h1="2 小时<br>从 0 训出<br>大模型", sub="64M 小模型 · PyTorch 原生实现<br>预训练到 RLHF 全流程",
         vis=pipe("预训练", "SFT", "LoRA", "RLHF")),
 8: dict(h1="给 AI<br>装上<br>剪辑技能", sub="41 个 FFmpeg 工具 · 本地运行<br>不上云、不要 API Key",
         vis=pipe("原视频", "ffmpeg-skill", "竖屏+字幕")),
 9: dict(h1="先出<br>设计稿<br>再写代码", sub="Google Stitch 技能库 · 设计稿转 React",
         vis=cmp("直接让 AI 写", "✕ 程序员审美<br>✕ 风格不统一", "用 Stitch", "✓ 先看设计稿<br>✓ 再转成代码")),
 10: dict(h1="Cursor<br>官方<br>插件市场", sub="插件规范 + 300 多个插件<br>按分类整理",
         vis=chips(["PR 评审", "云端 Agent", "Gmail", "GitHub", "Playwright"], (0, 1))),
}

COVER[1]["h1"] = "一个人<br>指挥一支<br>AI 编程队"

INNER = {
 (1, 2): dict(OLD_I[(1, 2)]),
 (1, 3): dict(h="不在电脑前<br>也能接着干", sub="桌面端 + 手机端 + 远程运行", b=grid([
    ("Orca Bots", "在 Slack / GitHub 里派活"), ("拆分任务", "一个 Agent 分派给多个"), ("远程运行", "SSH 主机、云端 VM"),
    ("手机 App", "Agent 需要你时提醒")], 0) + '<div class="note">用你已有的 AI 订阅；MIT 协议</div>'),
 (2, 2): dict(h="一个入口<br>管所有 Agent", sub="驱动你已经登录的 Agent，不卖 token", b=
    three([("Claude Code", "已有订阅"), ("Codex", "已有订阅"), ("OpenCode", "等多种")])
    + '<div class="down">↓</div><div class="side good" style="text-align:center"><h3>T3 Code</h3><p>跑在你自己的电脑上</p></div><div class="down">↓</div>'
    + three([("手机 App", "iOS / Android"), ("网页版", "浏览器打开"), ("桌面版", "Mac / Win / Linux")], 0)),
 (2, 3): dict(h="三种<br>安装方式", sub="README 里的命令", b=term([
    f'{C}# macOS{Z}', PR + 'brew install --cask t3-code', '',
    f'{C}# Windows{Z}', PR + 'winget install T3Tools.T3Code', '',
    f'{C}# 不安装，先试一下{Z}', PR + 'npx t3@latest'], "需要先装好并登录一个 Agent；源码 MIT 协议")),
 (3, 2): dict(OLD_I[(7, 2)]),
 (3, 3): dict(OLD_I[(7, 3)]),
 (4, 2): dict(h="它会去<br>哪里搜？", sub="按点赞、播放、赔率排序", b=grid([
    ("Reddit", "高赞评论，免 Key"), ("Hacker News", "开发者共识"), ("Polymarket", "真金白银的赔率"),
    ("YouTube", "视频字幕检索"), ("X", "第一手热议"), ("GitHub", "PR、Issue、Star")], 0)
    + '<div class="note">X、YouTube 等需额外配置；以 README 为准</div>'),
 (4, 3): dict(h="装好<br>就能问", sub="Claude Code 插件市场安装", b=term([
    f'{C}# Claude Code 里{Z}', PG + '/plugin marketplace add', '&nbsp;&nbsp;mvanhorn/last30days-skill', '',
    f'{C}# 其他 Agent{Z}', PR + 'npx skills add', '&nbsp;&nbsp;mvanhorn/last30days-skill -g', '',
    f'{C}# 使用{Z}', PG + '<span class="y">/last30days AI 编程工具</span>'], "命令摘自 README；MIT 协议")),
 (5, 2): dict(h="已经能<br>操作哪些软件", sub="社区持续贡献，CLI-Hub 统一管理", b=grid([
    ("GIMP", "修图"), ("Blender", "3D 建模"), ("LibreOffice", "文档转换"),
    ("Zotero", "文献管理"), ("QGIS", "地图制作"), ("Obsidian", "笔记")], 0)
    + '<div class="note">原软件需另外安装；列表以 README 为准</div>'),
 (5, 3): dict(h="三行命令<br>开始用", sub="先装 CLI-Hub 包管理器", b=term([
    f'{C}# 安装包管理器{Z}', PR + 'pip install cli-anything-hub', '',
    f'{C}# 浏览、安装{Z}', PR + 'cli-hub list', PR + 'cli-hub install gimp', PR + 'cli-hub launch gimp'], "命令摘自 README；Apache-2.0 协议")),
 (6, 2): dict(h="技能库里<br>有什么", sub="官方示例，按用途分组", b=grid([
    ("文档技能", "docx / pdf / pptx / xlsx"), ("创意设计", "艺术、音乐、设计"), ("开发技术", "测试 Web 应用、MCP"),
    ("企业办公", "沟通、品牌规范"), ("规范", "Agent Skills spec"), ("模板", "template-skill")], 0)
    + '<div class="note">官方说明：仅用于演示和学习</div>'),
 (6, 3): dict(h="一个 SKILL.md<br>就是一个技能", sub="只需 name 和 description 两个字段", b=term([
    '<span class="y">---</span>', 'name: my-skill-name', 'description: 这个技能做什么、', '&nbsp;&nbsp;什么时候用', '<span class="y">---</span>',
    f'{C}# 下面写给 Claude 的指令{Z}', '', f'{C}# 安装官方技能（Claude Code）{Z}', PG + '/plugin marketplace add anthropics/skills'],
    "示意结构，摘自 README；多数技能为 Apache 2.0")),
 (7, 2): dict(h="全流程<br>都能跑", sub="核心算法 PyTorch 从 0 实现", b=grid([
    ("预训练", "Pretrain"), ("监督微调", "SFT"), ("LoRA", "轻量微调"),
    ("DPO", "偏好对齐"), ("PPO / GRPO", "强化学习"), ("MoE", "198M-A64M")], 0)
    + '<div class="note">结构对齐 Qwen3 生态；Apache-2.0 协议</div>'),
 (7, 3): dict(h="先跑通<br>推理", sub="README 里的快速开始", b=term([
    f'{C}# 下载代码和依赖{Z}', PR + 'git clone --depth 1', '&nbsp;&nbsp;https://github.com/jingyaogong/minimind',
    PR + 'cd minimind && pip install -r requirements.txt', '',
    f'{C}# 下载模型后命令行对话{Z}', PR + 'python eval_llm.py --load_from ./minimind-3'],
    "「2 小时」指单卡 3090 跑完 1 轮 SFT")),
 (8, 2): dict(h="AI 能<br>帮你剪什么", sub="41 个工具，核心 12 个默认开放给 MCP", b=grid([
    ("剪切拼接", "cut / join"), ("去静音", "自动删停顿"), ("字幕", "含卡拉 OK 字幕"),
    ("改画幅", "横屏转 9:16"), ("响度", "按平台标准"), ("自检", "核对时长和画幅")], 3)
    + '<div class="note">纯 Python 标准库 + 本地 FFmpeg</div>'),
 (8, 3): dict(h="剪完<br>还会自检", sub="探测 → 剪辑 → 检查 → 交付", b=steps([
    ("探测素材", "先读时长、分辨率、音轨"), ("调用工具剪辑", "能无损就无损，不覆盖原文件"), ("检查输出", "实测时长、画幅、响度再报告")])
    + '<div class="note">安装：npx ffmpeg-skill setup；MIT 协议</div>'),
 (9, 2): dict(h="三组<br>技能", sub="设计 · 构建 · 工具", b=grid([
    ("生成设计", "文字或图片出界面"), ("设计变体", "深色、高密度等"), ("提取规范", "代码转 DESIGN.md"),
    ("转 React", "组件和设计 token"), ("转 RN", "React Native"), ("演示视频", "Remotion 生成")], 0)
    + '<div class="note">需要 Stitch MCP 服务器和 API Key</div>'),
 (9, 3): dict(h="从一句话<br>到组件代码", sub="示意流程", b=steps([
    ("描述需求", "“做一个约会灵感 App 的浏览页”"), ("Stitch 出设计稿", "可以要几个变体再挑"), ("转成代码", "React / React Native 组件")])
    + '<div class="note">示意流程；安装：npx skills add google-labs-code/stitch-skills</div>'),
 (10, 2): dict(h="插件<br>分几类", sub="README 表格里 300 多个插件", b=grid([
    ("开发工具", "PR 评审、编排 Agent"), ("效率办公", "Gmail、Google Docs"), ("集成", "GitHub、Playwright"),
    ("脚手架", "Create Plugin")], 0) + '<div class="note">第三方集成需登录对应账号</div>'),
 (10, 3): dict(h="一个插件<br>长什么样", sub="每个插件一个目录 + 清单文件", b=term([
    '<span class="y">plugins/</span>', '&nbsp;&nbsp;.cursor-plugin/', '&nbsp;&nbsp;&nbsp;&nbsp;marketplace.json ' + C + '# 插件总表' + Z,
    '&nbsp;&nbsp;create-plugin/', '&nbsp;&nbsp;&nbsp;&nbsp;.cursor-plugin/plugin.json',
    '&nbsp;&nbsp;third_party/gmail/', '&nbsp;&nbsp;&nbsp;&nbsp;.cursor-plugin/plugin.json'],
    "示意目录，摘自 README；协议待核实")),
}


def theme(n):
    t, acc, accfg = PAL[n]
    return (DARK if t == "D" else LIGHT), acc, accfg


async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        pg = await b.new_page(viewport={"width": 1080, "height": 1440})
        for n in range(1, 11):
            base, acc, accfg = theme(n)
            k, repo, stars = META[n]
            c = dict(base, acc=acc, accfg=accfg, n=n, kicker=k, repo=repo, stars=stars, **COVER[n])
            html = R["card"](c).replace("GitHub 月榜 TOP", "GitHub 热门 TOP").replace("本月新增 Star", "近 30 天新增 Star")
            await pg.set_content(f"<html><head><style>{R['CSS']}</style></head><body>{html}</body></html>")
            await pg.wait_for_timeout(120)
            ov = await pg.evaluate("(()=>{const c=document.querySelector('#c');return [...c.querySelectorAll('*')].some(e=>{if(e.classList.contains('deco'))return false;const r=e.getBoundingClientRect();return r.right>1081||r.bottom>1441})||document.querySelector('.pipe')&&document.querySelector('.pipe').scrollWidth>document.querySelector('.pipe').clientWidth+1})()")
            if ov: print("COVER OVERFLOW", n)
            await pg.locator("#c").screenshot(path=f"{OUT}/{n:02d}-1.png")
            I["P"][n] = dict(base, line2=("#3a3e48" if base is DARK else "#d5cdbf"),
                             panel=("#1f2229" if base is DARK else "#efe9df"), acc=acc, accfg=accfg, k=k, repo=repo)
            for p in (2, 3):
                html = I["render"](n, p, INNER[(n, p)])
                await pg.set_content(f"<html><head><style>{I['CSS']}</style></head><body>{html}</body></html>")
                await pg.wait_for_timeout(120)
                z = await pg.evaluate("(()=>{const b=document.querySelector('.body'),i=document.querySelector('.inner');const r=b.clientHeight/i.scrollHeight;if(r<1){i.style.zoom=r*0.96;}return r})()")
                if z < 1: print("fit", n, p, round(z, 2))
                await pg.locator("#c").screenshot(path=f"{OUT}/{n:02d}-{p}.png")
        await b.close()

asyncio.run(main())
