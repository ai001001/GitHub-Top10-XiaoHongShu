"""12-13 版全部 30 张配图（复用 render.py / inner.py 的样式）。在 scripts/ 目录下运行：python3 build_20261213.py

入榜项目与 12-12 版相同，顺序有变；画面文案沿用 12-12 版并更新数字。"""
import asyncio, os
from playwright.async_api import async_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
R, I = {}, {}
exec(open(os.path.join(HERE, "render.py")).read().split("async def main")[0], R)
exec(open(os.path.join(HERE, "inner.py")).read().split("async def main")[0], I)
DATE = "2026-12-13"
OUT = os.path.join(HERE, "out", DATE)
os.makedirs(OUT, exist_ok=True)

DARK, LIGHT = R["DARK"], R["LIGHT"]
steps, grid, vs = I["steps"], I["grid"], I["vs"]

PAL = {
 1: ("D", "#36c5f0", "#0b1a22"), 2: ("L", "#ff5a5f", "#fff"), 3: ("D", "#be4bdb", "#fff"),
 4: ("L", "#1c7ed6", "#fff"), 5: ("D", "#ffa94d", "#111"), 6: ("L", "#5b5bd6", "#fff"),
 7: ("D", "#f783ac", "#111"), 8: ("L", "#0ca678", "#fff"), 9: ("D", "#4dabf7", "#0b1a22"),
 10: ("L", "#2f9e44", "#fff"),
}
META = {  # 按 12-13 版排名
 1: ("Orca", "stablyai/orca", "30,214"),
 2: ("Sculta", "wrong-nebula/sculta", "19,817"),
 3: ("dsh-Go", "ccch1mneyyy/dsh-Go", "14,407"),
 4: ("T3 Code", "pingdotgg/t3code", "13,226"),
 5: ("Strata", "Niko1221/Strata", "12,207"),
 6: ("FreeHand", "microsoft/FreeHand", "10,968"),
 7: ("awesome-design-md", "VoltAgent/awesome-design-md", "9,853"),
 8: ("mattpocock/skills", "mattpocock/skills", "9,490"),
 9: ("ICM Architect", "RinDig/icm-architect", "9,300"),
 10: ("Magnitude", "magnitudedev/magnitude", "9,141"),
}


def theme(n):
    t, acc, accfg = PAL[n]
    return (DARK if t == "D" else LIGHT), acc, accfg


def chips(items, filled=()):
    return '<div class="chips">' + ''.join(f'<span class="chip{" f" if i in filled else ""}">{x}</span>' for i, x in enumerate(items)) + '</div>'


def cmp(bt, bl, gt, gl):
    return f'<div class="row"><div class="box bad"><small>{bt}</small>{bl}</div><div class="box good"><small>{gt}</small>{gl}</div></div>'


def three(items, a=None):
    return '<div class="grid" style="grid-template-columns:1fr 1fr 1fr">' + ''.join(
        f'<div class="cell{" a" if i == a else ""}"><b style="font-size:34px">{b}</b><span style="font-size:28px">{s}</span></div>' for i, (b, s) in enumerate(items)) + '</div>'


COVER = {
 1: dict(h1="一个人<br>指挥一支<br>AI 编程队", sub="多个 Agent 并行，各用各的 worktree",
         vis=cmp("直接开多个 AI", "✕ 改同一个文件<br>✕ 互相覆盖", "Orca", "✓ 一人一个工位<br>✓ 结果并排比较")),
 2: dict(h1="给 AI 用的<br>3D 建模<br>引擎", sub="约 1.2 MB · 纯 Rust · 自带 MCP<br>不用显卡也能出图",
         vis='<div class="pipe"><span>文字描述</span><i>→</i><span>Forma-Pipe</span><i>→</i><span>GLB / STEP</span></div>'),
 3: dict(h1="手机遥控<br>AI 写代码", sub="Claude Code / Codex 跑在电脑上<br>进度在手机上看",
         vis=chips(["iOS", "Android", "网页", "桌面", "后台服务"], (0, 1))),
 4: dict(h1="手机上跑<br>DeepSeek<br>Harness", sub="非官方安卓客户端 · 免 root",
         vis=cmp("以前", "✕ 离开电脑<br>✕ 只能干等", "dsh-Go", "✓ 手机直接跑<br>✓ 回电脑接着聊")),
 5: dict(h1="家用 PC<br>跑 125B<br>大模型", sub="C++ 本地推理引擎<br>自带 OpenAI 兼容接口",
         vis=chips(["数据不上云", "本地接口", "图片输入"], (0,))),
 6: dict(h1="一个工具<br>就够了的<br>Agent", sub="微软开源 · 约 200 词提示词<br>只给模型一个 bash",
         vis='<div class="pipe"><span>freehand -p</span><i>→</i><span>bash</span><i>→</i><span>修好测试</span></div>'),
 7: dict(h1="让 AI 做的<br>页面不再<br>有 AI 味", sub="品牌设计系统写成 DESIGN.md<br>放进项目就生效",
         vis=cmp("没有规范", "✕ 紫色渐变<br>✕ 千篇一律", "放了 DESIGN.md", "✓ 统一配色字体<br>✓ 风格稳定")),
 8: dict(h1="把流程<br>变成 AI<br>工作区", sub="一步一个编号文件夹<br>人和 AI 都看得懂",
         vis='<div class="pipe"><span>01-收集</span><i>→</i><span>02-整理</span><i>→</i><span>03-输出</span></div>'),
 9: dict(h1="让 AI<br>先问清楚<br>再写代码", sub="34.6 万星的编程技能包<br>Claude Code / Codex 可用",
         vis='<div class="pipe"><span>/grill-me</span><i>→</i><span>/grill-with-docs</span><i>→</i><span>/tdd</span></div>'),
 10: dict(h1="先体检<br>再挑模型", sub="测出你的电脑能跑哪个大模型<br>一键接入 Claude Code",
         vis=chips(["Apple Silicon", "NVIDIA", "AMD", "Intel", "纯 CPU"], (0, 1))),
}

INNER = {
 (1, 2): dict(h="多个 Agent<br>互不覆盖", sub="每个 Agent 一个独立的 git worktree", b=
    '<div class="side bad" style="text-align:center"><h3>同一个需求</h3><p>“给设置页加深色模式”</p></div><div class="down">↓</div>'
    + three([("Claude Code", "worktree A"), ("Codex", "worktree B"), ("OpenCode", "worktree C")], 1)
    + '<div class="down">↓</div><div class="side good" style="text-align:center"><h3>并排比较，选最好的合并</h3></div>'
    + '<div class="note">示意流程</div>'),
 (1, 3): dict(h="不在电脑前<br>也能盯进度", sub="桌面端 + 手机端 + 远程运行", b=grid([
    ("手机端", "看完成情况、发追问"), ("远程运行", "通过 SSH 在服务器上跑"), ("统一界面", "所有 Agent 一个窗口"),
    ("文件和终端", "远程也能直接编辑")], 0) + '<div class="note">用你已有的 AI 订阅；MIT 协议</div>'),
 (2, 2): dict(h="Sculta<br>能做什么", sub="没有图形界面，专门给 Agent 调用", b=grid([
    ("约 1.2 MB", "纯 Rust，体积很小"), ("CLI + MCP", "Agent 直接调用"), ("CSG 布尔", "加、减、交运算"),
    ("三种格式", "GLB / STEP / 3MF"), ("零显卡渲染", "四视图 PNG"), ("SVG 图纸", "直接出蓝图")], 1)),
 (2, 3): dict(h="AI 建模<br>三步走", sub="用声明式语言 Forma-Pipe 描述零件", b=steps([
    ("用文字描述零件", "Agent 写出 Forma-Pipe 代码"), ("forma eval --strict", "构建零件并导出 GLB"), ("渲染检查", "四视图 PNG 或 SVG 图纸")])
    + '<div class="note">示意流程，具体命令以 README 为准；GPL-3.0 协议</div>'),
 (3, 2): dict(h="一个入口<br>管所有 Agent", sub="接入你已有的 CLI 订阅", b=
    three([("Codex", "已有订阅"), ("Claude", "已有订阅"), ("Cursor", "已有订阅")])
    + '<div class="down">↓</div><div class="side good" style="text-align:center"><h3>T3 Code</h3><p>跑在你自己的电脑上</p></div><div class="down">↓</div>'
    + three([("手机 App", "iOS / Android"), ("网页版", "浏览器打开"), ("桌面版", "Electron")], 0)),
 (3, 3): dict(h="出门前<br>出门后", sub="同一个长任务，体验完全不同", b=vs(
    "以前", "任务跑一半就得出门<br>回来才发现卡在确认步骤<br>白等了一路",
    "用 T3 Code", "手机上看到 Agent 在等你<br>回一句继续<br>到家任务已跑完") + '<div class="note">示意对比</div>'),
 (4, 2): dict(h="dsh-Go<br>四个功能", sub="DeepSeek Harness 的非官方安卓客户端", b=grid([
    ("手机直接跑", "自带 Linux 环境"), ("免 root", "也不用装 Termux"), ("遥控电脑", "控制电脑上的 DSH"),
    ("加密分享", "对话生成端到端加密链接")], 0)),
 (4, 3): dict(h="手机电脑<br>无缝接力", sub="同一个会话，换设备接着聊", b=steps([
    ("通勤路上", "手机上开始一个任务"), ("到公司", "电脑上的 DSH 接着同一个会话"), ("需要分享", "生成加密链接，浏览器就能看")])
    + '<div class="note">示意流程；非官方客户端，AGPL-3.0 协议</div>'),
 (5, 2): dict(h="参考<br>硬件配置", sub="各处说法不一，以 README 为准", b=grid([
    ("显卡", "12–24 GB 显存"), ("内存", "64 GB"), ("系统", "Windows / Linux / Mac"), ("模型", "125B MoE")], 0)
    + '<div class="note">硬盘要留足空间放模型文件</div>'),
 (5, 3): dict(h="接进你的<br>编程 Agent", sub="本地提供 OpenAI / Anthropic 兼容接口", b=
    '<div class="side bad" style="text-align:center"><h3>Strata</h3><p>在你的电脑上运行</p></div><div class="down">↓ localhost 接口 ↓</div>'
    + three([("编程 Agent", "当作模型供应商"), ("脚本", "OpenAI SDK 直连"), ("图片输入", "截图、扫描件")])
    + '<div class="note">数据不出本机</div>'),
 (6, 2): dict(h="极简到<br>什么程度？", sub="和常见 Agent 框架对比", b=vs(
    "常见做法", "几十个工具<br>几千字系统提示词<br>不知道钱花在哪",
    "FreeHand", "只有一个 bash 工具<br>约 200 词运行时提示词<br>实时显示上下文、成本、耗时") + '<div class="note">示意对比</div>'),
 (6, 3): dict(h="三种<br>用法", sub="命令行、网页、桌面应用都能用", b=
    '<div class="term"><span class="zh"># 无界面，一句话执行任务</span><br><span class="p">$</span> freehand -p <span class="y">"fix the failing test"</span><br><br>'
    '<span class="zh"># 同一会话在浏览器里打开</span><br><span class="p">$</span> freehand web<br><br>'
    '<span class="zh"># 接着上次的会话</span><br><span class="p">$</span> freehand -c</div>'
    + '<div class="note">命令摘自 README 摘要，以 README 为准</div>'),
 (7, 2): dict(h="怎么用？<br>复制就行", sub="不用安装，纯 Markdown", b=steps([
    ("挑一个风格", "从合集里选一份 DESIGN.md"), ("放进项目根目录", "和代码放在一起"), ("让 AI 写页面", "Agent 会按规范出 UI")])),
 (7, 3): dict(h="一份 DESIGN.md<br>里有什么", sub="示意结构", b=grid([
    ("配色", "主色、辅助色、背景"), ("字体", "字号层级和字重"), ("间距", "栅格与留白"), ("组件", "按钮、卡片、表单")], 0)
    + '<div class="note">示意结构，具体内容以各文件为准；别照搬他人 Logo 和商标</div>'),
 (8, 2): dict(h="流程变成<br>编号文件夹", sub="示意：一个周报流程", b=
    '<div class="term"><span class="y">weekly-report/</span><br>&nbsp;&nbsp;01-collect/&nbsp;&nbsp;<span class="zh"># 收集本周数据</span><br>'
    '&nbsp;&nbsp;02-analyze/&nbsp;&nbsp;<span class="zh"># 整理与分析</span><br>&nbsp;&nbsp;03-draft/&nbsp;&nbsp;&nbsp;&nbsp;<span class="zh"># 写初稿</span><br>'
    '&nbsp;&nbsp;04-review/&nbsp;&nbsp;&nbsp;<span class="zh"># 检查与发送</span></div>'
    + '<div class="note">示意目录，实际结构由技能生成</div>'),
 (8, 3): dict(h="写一次<br>反复用", sub="流程沉淀成文件，AI 按编号执行", b=vs(
    "以前", "每次重新交代流程<br>AI 经常漏步骤<br>换个人又要重讲",
    "用 ICM Architect", "流程写成编号工作区<br>AI 一步步按顺序走<br>团队共用同一套") + '<div class="note">示意对比</div>'),
 (9, 2): dict(h="三个<br>核心技能", sub="小而可组合，按需调用", b=steps([
    ("/grill-me", "动手前先把需求问清楚"), ("/grill-with-docs", "生成 CONTEXT.md，统一项目词汇"), ("/tdd", "先写失败的测试，再写实现")])),
 (9, 3): dict(h="AI 先问<br>再动手", sub="示意对话", b=
    '<div class="side bad"><h3>没装技能</h3><p>“好的，导出功能已完成，修改了 12 个文件。”</p></div>'
    '<div class="side good"><h3>用了 /grill-me</h3><p>“导出给谁用？”<br>“要支持哪些格式？”<br>“数据量大概多少？”</p></div>'),
 (10, 2): dict(h="三步<br>跑起来", sub="下载之前就知道能不能跑", b=steps([
    ("硬件画像", "下载前先检测你的电脑"), ("推荐 + 比速度", "挑出跑得动、最快的模型"), ("一键接入", "Claude Code 或 Cline")])),
 (10, 3): dict(h="显存不够<br>也能跑？", sub="把模型分摊到显卡、内存和 SSD", b=
    '<div class="side good" style="text-align:center"><h3>一个大模型</h3></div><div class="down">↓ 分层存放 ↓</div>'
    + three([("显卡", "最常用的部分"), ("内存", "次常用的部分"), ("SSD", "其余部分")], 0)
    + '<div class="note">示意原理，实际速度取决于你的配置</div>'),
}


# COVER / INNER 沿用 12-12 版的编号（3=T3 Code, 4=dsh-Go, 8=ICM, 9=mattpocock），这里换成 12-13 版排名
OLD = {1: 1, 2: 2, 3: 4, 4: 3, 5: 5, 6: 6, 7: 7, 8: 9, 9: 8, 10: 10}
COVER = {n: COVER[o] for n, o in OLD.items()}
INNER = {(n, p): INNER[(o, p)] for n, o in OLD.items() for p in (2, 3)}


async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        pg = await b.new_page(viewport={"width": 1080, "height": 1440})
        for n in range(1, 11):
            base, acc, accfg = theme(n)
            k, repo, stars = META[n]
            c = dict(base, acc=acc, accfg=accfg, n=n, kicker=k, repo=repo, stars=stars, **COVER[n])
            html = R["card"](c).replace("GitHub 月榜 TOP", "GitHub 热门 TOP").replace("本月新增 Star", "12 月新增 Star")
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
