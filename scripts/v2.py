import asyncio, os
from playwright.async_api import async_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
R, I = {}, {}
exec(open(os.path.join(HERE, "render.py")).read().split("async def main")[0], R)
exec(open(os.path.join(HERE, "inner.py")).read().split("async def main")[0], I)
OUT = os.path.join(HERE, "out", "2026-10-22")
os.makedirs(OUT, exist_ok=True)

DARK, LIGHT = R["DARK"], R["LIGHT"]
steps, grid, vs, wave = I["steps"], I["grid"], I["vs"], I["wave"]

# palette per project: (theme, acc, accfg)
PAL = {
 1: ("D", "#4dabf7", "#0b1a22"), 2: ("L", "#2f9e44", "#fff"), 3: ("D", "#be4bdb", "#fff"),
 4: ("L", "#ff5a5f", "#fff"), 5: ("D", "#ffa94d", "#111"), 6: ("L", "#5b5bd6", "#fff"),
 7: ("D", "#f783ac", "#111"), 8: ("L", "#0ca678", "#fff"), 9: ("D", "#36c5f0", "#0b1a22"),
 10: ("L", "#1c7ed6", "#fff"),
}
META = {
 1: ("PhotoCraft", "storytold/photocraft", "71,147"),
 2: ("HowToLiveBetter", "eternity4719/HowToLiveBetter", "35,670"),
 3: ("ArtCraft", "storytold/artcraft", "33,383"),
 4: ("VoiceStudio", "debpalash/VoiceStudio", "31,009"),
 5: ("mattpocock/skills", "mattpocock/skills", "28,546"),
 6: ("Strata", "Niko1221/Strata", "27,057"),
 7: ("ponytail", "DietrichGebert/ponytail", "24,373"),
 8: ("cleanyourtv", "Gathin23/cleanyourtv", "22,855"),
 9: ("Orca", "stablyai/orca", "20,406"),
 10: ("DeepInfer", "deepseek-ai/DeepInfer", "19,615"),
}

def theme(n):
    t, acc, accfg = PAL[n]
    base = DARK if t == "D" else LIGHT
    return base, acc, accfg

def chips(items, filled=()):
    return '<div class="chips">' + ''.join(f'<span class="chip{" f" if i in filled else ""}">{x}</span>' for i, x in enumerate(items)) + '</div>'

def term(lines):
    return '<div class="term">' + '<br>'.join(lines) + '</div>'

COVER = {
 1: dict(h1="开源版<br>Photoshop", sub="图层 · 蒙版 · 调整图层<br>能直接打开真实 PSD 文件",
         vis='<div class="row"><div class="box bad"><small>修图软件订阅</small>✕ 按月付费<br>✕ 换软件打不开 PSD</div><div class="box good"><small>PhotoCraft</small>✓ 开源免费<br>✓ 直接编辑 PSD</div></div>'),
 2: dict(h1="498 条<br>有出处的<br>生活建议", sub="健康 · 急救 · 理财 · 维权 · 求职",
         vis=chips(["成本", "收益", "证据等级", "原始出处"], (0, 1, 2, 3))),
 3: dict(h1="AI 生图<br>不再抽卡", sub="先搭 3D 场景，再生成画面<br>人物换背景不变脸",
         vis='<div class="row" style="align-items:center"><div class="box bad" style="text-align:center">3D 搭景<br><small style="margin:6px 0 0">定好构图和镜头</small></div><div style="font-size:60px;opacity:.5">→</div><div class="box good" style="text-align:center">生成画面<br><small style="margin:6px 0 0">图片 / 视频</small></div></div>'),
 4: dict(h1="告别<br>按字付费", sub="声音克隆 · 视频配音 · 有声书<br>646 种语言，全程本地运行",
         vis='<div class="row"><div class="box bad"><small>付费配音</small>✕ 按字符扣费<br>✕ 素材传云端</div><div class="box good"><small>VoiceStudio</small>✓ 本地免费<br>✓ 素材不出电脑</div></div>'),
 5: dict(h1="让 AI<br>先问清楚<br>再写代码", sub="Claude Code / Codex 可用的小技能集",
         vis='<div class="pipe"><span>/grill-me</span><i>→</i><span>/grill-with-docs</span><i>→</i><span>/tdd</span></div>'),
 6: dict(h1="家用 PC<br>跑 125B<br>大模型", sub="C++ 本地推理引擎<br>自带 OpenAI 兼容接口",
         vis=chips(["12–24 GB 显存", "64 GB 内存", "Windows / Linux", "一键安装"], (0,))),
 7: dict(h1="让 AI<br>少写一半代码", sub="作者实测：代码量约 -54%，成本约 -20%",
         vis='<div class="row"><div class="box bad"><small>没装</small>改个小 bug<br>新建 3 个类</div><div class="box good"><small>装了 ponytail</small>改个小 bug<br>就改 3 行</div></div>'),
 8: dict(h1="电视<br>去广告", sub="ADB 清理预装应用<br>换上极简桌面，一键还原",
         vis='<div class="row"><div class="box bad"><small>原来</small>✕ 开机广告<br>✕ 首页全是推荐</div><div class="box good"><small>cleanyourtv</small>✓ 没有广告<br>✓ 极简桌面</div></div>'),
 9: dict(h1="一个人<br>带一支<br>AI 编程队", sub="多个 Agent 并行，互不覆盖",
         vis=chips(["Claude Code", "Codex", "OpenCode", "手机端", "远程运行"], (0, 1, 2))),
 10: dict(h1="DeepSeek<br>官方推理框架<br>开源了", sub="大规模离线推理 · 结构化输出 · 结果可复现",
         vis=chips(["MoE 并行", "JSON Schema 约束", "批次无关模式", "多卡集群"], (0, 1, 2))),
}

INNER = {
 (1, 2): dict(h="PhotoCraft<br>能做什么", sub="对标 Photoshop 的核心功能", b=grid([
    ("图层 + 蒙版", "非破坏式编辑"), ("调整图层", "实时预览效果"), ("样式 + 文字", "图层样式、文字图层"),
    ("矢量 + 画笔", "路径与笔刷"), ("真实 PSD", "打开、编辑分层文件"), ("AI 可操作", "CLI / JSON / MCP")], 4)),
 (1, 3): dict(h="让 AI<br>帮你修图", sub="通过 MCP 或命令行驱动编辑器", b=
    '<div class="bub" style="background:var(--panel)">把 banner.psd 的标题图层改成“双十一大促”，背景调亮 10%，导出 PNG</div><div class="down">↓</div>'
    + steps([("打开 PSD", "保留原有图层结构"), ("修改文字图层", "只动标题，不碰其他"), ("加调整图层 + 导出", "亮度 +10%，输出 PNG")])
    + '<div class="note">示意流程，具体命令以 README 为准</div>'),
 (2, 2): dict(h="7 个<br>生活板块", sub="498 条建议，每条可追溯出处", b=grid([
    ("长寿健康", "低成本好习惯"), ("急救", "关键时刻怎么做"), ("个人理财", "避坑与配置"),
    ("法律", "常见纠纷处理"), ("求职就业", "裁员、欠薪、工伤"), ("家庭与移民", "规划与准备")], 0)),
 (2, 3): dict(h="每条建议<br>都这样写", sub="不只是结论，还有依据", b=
    '<div class="side bad"><h3>示意条目：某项体检</h3><p>建议：普通人群不必每年做</p></div>'
    + grid([("成本", "花多少钱和时间"), ("收益", "能带来什么"), ("证据等级", "研究支持有多强"), ("原始出处", "可自行查证")], 2)
    + '<div class="note">示意格式；内容仅供参考，健康与法律问题请咨询专业人士</div>'),
 (3, 2): dict(h="三种<br>创作方式", sub="2D 构图、3D 搭景、模型选择都在一个软件里", b=steps([
    ("3D 搭景", "用资产包先摆好场景和镜头，再生成"), ("人物迁移", "把角色放进新背景，保持姿势和长相"), ("图生视频", "选一个视频模型，让画面动起来")])),
 (3, 3): dict(h="抽卡式生图<br>vs ArtCraft", sub="构图先定好，生成才稳定", b=vs(
    "只靠提示词", "站位全靠运气<br>换背景人物就变脸<br>改一次重新抽一次",
    "先搭景再生成", "构图和镜头先定好<br>人物迁移保持一致<br>同一场景可反复出图")),
 (4, 2): dict(h="一个软件<br>五种用法", sub="全部本地运行，支持 646 种语言", b=grid([
    ("声音克隆", "录一段音，复刻你的音色"), ("声音设计", "没有素材也能“捏”一个新声音"),
    ("视频配音", "按时间轴对齐，多语言配音"), ("听写转录", "会议录音秒变文字"),
    ("有声书", "整本书直接生成音频"), ("646 种语言", "素材全程不出电脑")], 0)),
 (4, 3): dict(h="同一个声音<br>三种语言", sub="示意：中文口播配成外语版本", b=''.join(
    f'<div class="side {"good" if i == 0 else "bad"}"><h3>{t}</h3><p>{p}</p>{wave(52, i)}</div>' for i, (t, p) in enumerate([
    ("中文原声", "大家好，今天分享一个开源工具"), ("English", "Hi everyone, today I’m sharing an open-source tool"), ("日本語", "みなさん、今日はオープンソースのツールを紹介します")]))),
 (5, 2): dict(h="三个<br>核心技能", sub="小而可组合，按需调用", b=steps([
    ("/grill-me", "动手前先把需求问清楚"), ("/grill-with-docs", "生成 CONTEXT.md，统一项目词汇"), ("/tdd", "先写失败的测试，再写实现")])),
 (5, 3): dict(h="AI 先问<br>再动手", sub="示意对话", b=
    '<div class="side bad"><h3>没装技能</h3><p>“好的，导出功能已完成，修改了 12 个文件。”</p></div>'
    '<div class="side good"><h3>用了 /grill-me</h3><p>“导出给谁用？”<br>“要支持哪些格式？”<br>“数据量大概多少？”</p></div>'),
 (6, 2): dict(h="参考<br>硬件配置", sub="以 README 为准，先确认自己的配置", b=grid([
    ("显卡", "一张 NVIDIA，12–24 GB 显存"), ("内存", "64 GB"), ("系统", "Windows / Linux"), ("模型", "Qwen3.8-Flash-Next 125B MoE")], 0)
    + '<div class="note">硬盘要留足空间放模型文件</div>'),
 (6, 3): dict(h="接进你的<br>编程 Agent", sub="本地提供 OpenAI / Anthropic 兼容接口", b=
    '<div class="side bad" style="text-align:center"><h3>Strata</h3><p>在你的电脑上运行</p></div><div class="down">↓ localhost 接口 ↓</div>'
    + '<div class="grid" style="grid-template-columns:1fr 1fr 1fr">' + ''.join(f'<div class="cell"><b style="font-size:36px">{b}</b><span>{s}</span></div>' for b, s in [("编程 Agent", "当作模型供应商"), ("脚本", "OpenAI SDK 直连"), ("图片输入", "截图、扫描件")]) + '</div>'
    + '<div class="note">数据不出本机</div>'),
 (7, 2): dict(h="偷懒<br>阶梯", sub="AI 写代码前，按顺序问自己四个问题", b=steps([
    ("真的需要吗？", "不需要就不写（YAGNI）"), ("能复用吗？", "已有代码优先"), ("标准库有吗？", "别重复造轮子"), ("平台原生能做吗？", "不新增依赖")])),
 (7, 3): dict(h="装前<br>装后", sub="同一个需求，改动小了很多", b=vs(
    "没装：过度设计", "新建 3 个类、2 层接口<br>顺手重构半个项目<br>Review 看不过来",
    "装了 ponytail", "只改必要的几行<br>/ponytail-review 查多余代码<br>作者实测成本约 -20%") + '<div class="note">示意对比，具体效果因项目而异</div>'),
 (8, 2): dict(h="四步<br>完成瘦身", sub="需要一台电脑和同一个 Wi-Fi", b=steps([
    ("打开开发者模式", "电视设置里开启网络调试"), ("电脑连上电视", "通过 Wi-Fi ADB 连接"), ("运行清理脚本", "禁用预装应用、去广告"), ("换上极简桌面", "类似 Apple TV 的风格")])),
 (8, 3): dict(h="改坏了？<br>一键还原", sub="自带 restore.sh", b=vs(
    "清理后", "预装应用被禁用<br>默认桌面被替换",
    "运行 restore.sh", "恢复原来的桌面<br>重新启用被禁用的应用") + '<div class="note">操作前请先阅读 README；仓库暂未标注开源协议</div>'),
 (9, 2): dict(h="多个 Agent<br>互不覆盖", sub="每个 Agent 一个独立的 git worktree", b=
    '<div class="side bad" style="text-align:center"><h3>同一个需求</h3><p>“给设置页加深色模式”</p></div><div class="down">↓</div>'
    + '<div class="grid" style="grid-template-columns:1fr 1fr 1fr">' + ''.join(f'<div class="cell{" a" if i == 1 else ""}"><b style="font-size:34px">{b}</b><span>{s}</span></div>' for i, (b, s) in enumerate([("Claude Code", "worktree A"), ("Codex", "worktree B"), ("OpenCode", "worktree C")])) + '</div>'
    + '<div class="down">↓</div><div class="side good" style="text-align:center"><h3>对比结果，选最好的合并</h3></div>'),
 (9, 3): dict(h="不在电脑前<br>也能盯进度", sub="手机端 + 远程运行", b=grid([
    ("手机端", "看完成情况、发追问"), ("远程运行", "通过 SSH 在服务器上跑"), ("统一界面", "所有 Agent 一个窗口"), ("文件和终端", "远程也能直接编辑")], 0)),
 (10, 2): dict(h="三个<br>核心能力", sub="面向大规模离线推理", b=steps([
    ("官方优化算子", "MoE 与注意力并行"), ("结构化输出", "用 JSON Schema 或语法约束格式"), ("结果可复现", "批次无关模式，换批量结果一致")])),
 (10, 3): dict(h="先看看<br>硬件门槛", sub="这是机房级工具，不是个人电脑工具", b=vs(
    "个人电脑", "跑不了<br>需要数据中心级硬件",
    "推荐环境", "NVIDIA SM100 或华为昇腾 950<br>多卡集群<br>模型：DeepSeek-V4.1-Flash") + '<div class="note">想在个人电脑上跑大模型，可以看本榜第 6 名 Strata</div>'),
}

async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        pg = await b.new_page(viewport={"width": 1080, "height": 1440})
        for n in range(1, 11):
            base, acc, accfg = theme(n)
            k, repo, stars = META[n]
            c = dict(base, acc=acc, accfg=accfg, n=n, kicker=k, repo=repo, stars=stars, **COVER[n])
            html = R["card"](c).replace("GitHub 月榜 TOP", "GitHub 热门 TOP").replace("本月新增 Star", "10 月新增 Star")
            await pg.set_content(f"<html><head><style>{R['CSS']}</style></head><body>{html}</body></html>")
            await pg.wait_for_timeout(120)
            await pg.locator("#c").screenshot(path=f"{OUT}/{n:02d}-1首图.png")
            I["P"][n] = dict(base, line2=("#3a3e48" if base is DARK else "#d5cdbf"),
                             panel=("#1f2229" if base is DARK else "#efe9df"), acc=acc, accfg=accfg, k=k, repo=repo)
            for p in (2, 3):
                html = I["render"](n, p, INNER[(n, p)])
                await pg.set_content(f"<html><head><style>{I['CSS']}</style></head><body>{html}</body></html>")
                await pg.wait_for_timeout(120)
                z = await pg.evaluate("(()=>{const b=document.querySelector('.body'),i=document.querySelector('.inner');const r=b.clientHeight/i.scrollHeight;if(r<1){i.style.zoom=r*0.96;}return r})()")
                if z < 1: print("fit", n, p, round(z, 2))
                await pg.locator("#c").screenshot(path=f"{OUT}/{n:02d}-{p}内页.png")
        await b.close()

asyncio.run(main())
