import asyncio
from playwright.async_api import async_playwright

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Noto Sans CJK SC',sans-serif}
.card{width:1080px;height:1440px;padding:84px 80px;display:flex;flex-direction:column;position:relative;overflow:hidden;background:var(--bg);color:var(--fg)}
.top{display:flex;justify-content:space-between;align-items:center;font-size:32px;font-weight:700}
.k{color:var(--acc)}
.pg{opacity:.55;font-family:'DejaVu Sans Mono',monospace}
h2{font-size:92px;line-height:1.15;font-weight:900;margin-top:56px;letter-spacing:-1px}
.sub{font-size:40px;margin-top:24px;opacity:.75;font-weight:500;line-height:1.45}
.body{flex:1;min-height:0;margin:40px 0;display:flex;flex-direction:column;overflow:hidden}.inner{margin:auto 0;display:flex;flex-direction:column;gap:24px;transform-origin:top center}
.foot{border-top:3px solid var(--line);padding-top:30px;display:flex;justify-content:space-between;font-size:28px;opacity:.7}
.foot .m{font-family:'DejaVu Sans Mono',monospace}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:24px}
.cell{background:var(--panel);border-radius:28px;padding:36px 38px}
.cell b{display:block;font-size:46px;font-weight:900;margin-bottom:12px}
.cell span{font-size:32px;opacity:.75;line-height:1.45;display:block}
.cell.a{background:var(--acc);color:var(--accfg)}
.cell.a span{opacity:.9}
.step{display:flex;gap:30px;align-items:center;background:var(--panel);border-radius:28px;padding:32px 36px}
.num{flex:none;width:96px;height:96px;border-radius:50%;background:var(--acc);color:var(--accfg);display:flex;align-items:center;justify-content:center;font-size:48px;font-weight:900}
.step b{display:block;font-size:44px;font-weight:900}
.step span{font-size:32px;opacity:.75;line-height:1.4}
.down{text-align:center;font-size:44px;opacity:.45;line-height:1}
.term{background:#0d1117;color:#c9d1d9;border-radius:26px;padding:40px 42px;font-family:'DejaVu Sans Mono',monospace;font-size:26px;line-height:1.7;word-break:break-all}
.term .p{color:#7ee787}.term .d{color:#8b949e}.term .y{color:#ffd43b}.term .r{color:#ff7b72}
.term .zh{font-family:'Noto Sans CJK SC';color:#8b949e}
.vs{display:flex;flex-direction:column;gap:24px}
.side{border-radius:28px;padding:36px 40px}
.side h3{font-size:40px;font-weight:900;margin-bottom:16px}
.side p{font-size:34px;line-height:1.6}
.bad{background:var(--panel);color:var(--fg)}
.bad h3{opacity:.6}
.good{background:var(--acc);color:var(--accfg)}
.note{font-size:30px;opacity:.7;text-align:center;line-height:1.5}
.cols{display:flex;gap:18px}
.col{flex:1;background:var(--panel);border-radius:24px;padding:24px 20px;display:flex;flex-direction:column;gap:16px}
.col h4{font-size:30px;font-weight:900;opacity:.75}
.tk{background:var(--bg);border-radius:16px;padding:18px;font-size:26px;line-height:1.4;font-weight:600;border-left:6px solid var(--acc)}
.tk small{display:block;font-size:22px;opacity:.6;font-weight:500;margin-top:6px}
.bub{border-radius:30px;padding:28px 34px;font-size:34px;line-height:1.5;font-weight:600;max-width:86%}
.wave{display:flex;align-items:center;gap:6px;height:56px;margin-top:10px}
.wave i{display:block;width:10px;border-radius:5px;background:currentColor;opacity:.85}
.disk{display:grid;grid-template-columns:repeat(8,1fr);gap:12px}
.disk i{aspect-ratio:1;border-radius:12px;background:var(--panel);display:block}
.disk i.on{background:var(--acc)}
.box{border:4px dashed var(--line2);border-radius:28px;padding:30px 34px}
.box h4{font-size:34px;font-weight:900;margin-bottom:20px}
.chipz{display:flex;flex-wrap:wrap;gap:16px}
.chip{background:var(--panel);border-radius:999px;padding:14px 28px;font-size:32px;font-weight:700}
.chip.a{background:var(--acc);color:var(--accfg)}
.ref{display:inline-block;background:var(--acc);color:var(--accfg);border-radius:8px;padding:0 10px;font-size:24px;margin-left:6px;vertical-align:middle}
"""

DARK = dict(bg="#111318", fg="#f5f5f7", line="#2a2d35", line2="#3a3e48", panel="#1f2229")
LIGHT = dict(bg="#faf7f2", fg="#16181d", line="#e3ddd3", line2="#d5cdbf", panel="#efe9df")

def wave(n, seed):
    import random
    r = random.Random(seed)
    return '<div class="wave">' + ''.join(f'<i style="height:{r.randint(14,70)}px"></i>' for _ in range(n)) + '</div>'

P = {
 1: dict(**DARK, acc="#ff5a5f", accfg="#fff", k="VoiceStudio", repo="debpalash/VoiceStudio"),
 2: dict(**LIGHT, acc="#5b5bd6", accfg="#fff", k="Hindsight", repo="vectorize-io/hindsight"),
 3: dict(**DARK, acc="#ff8a00", accfg="#111", k="OpenCodeReview", repo="alibaba/open-code-review"),
 4: dict(**LIGHT, acc="#0f9d76", accfg="#fff", k="ECC", repo="affaan-m/ECC"),
 5: dict(**DARK, acc="#36c5f0", accfg="#0b1a22", k="Paperclip", repo="paperclipai/paperclip"),
 6: dict(**LIGHT, acc="#e8590c", accfg="#fff", k="AI Engineering from Scratch", repo="rohitg00/ai-engineering-from-scratch"),
 7: dict(**DARK, acc="#a3e635", accfg="#111", k="colibri", repo="JustVugg/colibri"),
 8: dict(**LIGHT, acc="#d6336c", accfg="#fff", k="HyperFrames", repo="heygen-com/hyperframes"),
 9: dict(**DARK, acc="#ffd43b", accfg="#111", k="Agent Skills", repo="addyosmani/agent-skills"),
 10: dict(**LIGHT, acc="#1c7ed6", accfg="#fff", k="WeKnora", repo="Tencent/WeKnora"),
}

def steps(items):
    out = []
    for i, (b, s) in enumerate(items):
        if i: out.append('<div class="down">↓</div>')
        out.append(f'<div class="step"><div class="num">{i+1}</div><div><b>{b}</b><span>{s}</span></div></div>')
    return ''.join(out)

def grid(items, accent=0):
    return '<div class="grid">' + ''.join(
        f'<div class="cell{" a" if i==accent else ""}"><b>{b}</b><span>{s}</span></div>' for i, (b, s) in enumerate(items)) + '</div>'

def vs(bh, bp, gh, gp):
    return f'<div class="vs"><div class="side bad"><h3>{bh}</h3><p>{bp}</p></div><div class="down">↓</div><div class="side good"><h3>{gh}</h3><p>{gp}</p></div></div>'

I = {
 (1,2): dict(h="一个软件<br>五种用法", sub="全部本地运行，支持 646 种语言", b=grid([
    ("声音克隆","录一段音，复刻你的音色"),("声音设计","没有素材也能“捏”一个新声音"),
    ("视频配音","按时间轴对齐，多语言配音"),("听写转录","会议录音秒变文字"),
    ("有声书","整本书直接生成音频"),("646 种语言","素材全程不出电脑")],0)),
 (1,3): dict(h="同一个声音<br>三种语言", sub="示意：中文口播配成外语版本", b=''.join(
    f'<div class="side {"good" if i==0 else "bad"}"><h3>{t}</h3><p>{p}</p>{wave(52,i)}</div>' for i,(t,p) in enumerate([
    ("中文原声","大家好，今天分享一个开源工具"),("English","Hi everyone, today I’m sharing an open-source tool"),("日本語","みなさん、今日はオープンソースのツールを紹介します")]))
    ),
 (2,2): dict(h="三步管理<br>Agent 记忆", sub="不只是存聊天记录", b=steps([
    ("记住 retain","把对话和事件存进记忆库"),("回忆 recall","需要时按问题找回相关记忆"),("反思 reflect","自己总结出观察和知识页")])),
 (2,3): dict(h="一行命令<br>跑起来", sub="Docker 启动，自带管理界面", b='<div class="term"><span class="p">$</span> docker run -it --pull always \\<br>&nbsp;&nbsp;-p 8888:8888 -p 9999:9999 \\<br>&nbsp;&nbsp;-e HINDSIGHT_API_LLM_API_KEY=<span class="y">你的Key</span> \\<br>&nbsp;&nbsp;-v hindsight-data:/home/hindsight/.pg0 \\<br>&nbsp;&nbsp;ghcr.io/vectorize-io/hindsight:latest<br><br><span class="zh"># API 接口</span><br>http://localhost:<span class="y">8888</span><br><span class="zh"># 管理界面</span><br>http://localhost:<span class="y">9999</span></div>'
    + grid([("25+ 模型厂商","OpenAI、Claude、Gemini、DeepSeek…"),("纯本地也行","支持 Ollama、LM Studio")],1)),
 (3,2): dict(h="规则保准<br>AI 保全", sub="混合架构，减少纯 AI 审查的误报", b=
    '<div class="side bad" style="text-align:center"><h3>你的代码改动</h3><p>未提交改动 · 分支 · 单个 commit</p></div><div class="down">↓</div>'
    + grid([("规则流水线","空指针、线程安全、XSS、SQL 注入，确定性检查"),("LLM Agent","理解上下文，补充规则覆盖不到的问题")],1)
    + '<div class="down">↓</div><div class="side good" style="text-align:center"><h3>精确到行的评论</h3><p>哪一行、什么问题、怎么改</p></div>'),
 (3,3): dict(h="三条命令<br>开始审查", sub="兼容 OpenAI 与 Anthropic 接口", b='<div class="term"><span class="zh"># 1. 安装</span><br><span class="p">$</span> npm install -g @alibaba-group/open-code-review<br><br><span class="zh"># 2. 选模型、填 Key（交互式引导）</span><br><span class="p">$</span> ocr config provider<br><span class="p">$</span> ocr config model<br><br><span class="zh"># 3. 进项目目录开审</span><br><span class="p">$</span> cd your-project<br><span class="p">$</span> ocr review<br><span class="p">$</span> ocr review --from main --to feature</div>'
    + '<div class="note">模型按用量付费；工具本身 Apache-2.0 开源</div>'),
 (4,2): dict(h="ECC 装了<br>什么进去？", sub="一套配置，Claude Code / Codex / Cursor 通用", b=grid([
    ("Skills","打包好的工作流程，按需调用"),("Instincts","沉淀你的习惯和偏好"),
    ("Memory","记住项目规范，不用每次重讲"),("Security","配套安全扫描，拦住危险操作"),
    ("Research-first","先调研再动手，少走弯路"),("跨工具","7 种 Agent 环境同步维护")],0)),
 (4,3): dict(h="装前<br>装后", sub="同一个需求，AI 的工作方式变了", b=vs(
    "没装：上来就写","一口气生成代码<br>规范上一轮说过就忘<br>安全问题靠人肉检查",
    "装了 ECC：按流程来","先调研再动手<br>记住项目规范和习惯<br>安全规则自动把关") + '<div class="note">示意对比，具体效果因项目而异</div>'),
 (5,2): dict(h="AI 员工的<br>任务看板", sub="一个任务只能被一个 Agent 认领", b='<div class="cols">'
    + ''.join(f'<div class="col"><h4>{t}</h4>{"".join(f"<div class=tk>{a}<small>{b}</small></div>" for a,b in ts)}</div>' for t,ts in [
      ("待认领",[("写落地页文案",""),("补单元测试","")]),
      ("进行中",[("重构登录模块","编码 Agent"),("整理接口文档","文档 Agent")]),
      ("待你审批",[("修改生产配置","CEO Agent 申请")]),
      ("已完成",[("修复支付 Bug","测试 Agent")])]) + '</div><div class="note">示意看板</div>'),
 (5,3): dict(h="没管理 vs<br>用 Paperclip", sub="多 Agent 协作最怕乱", b=vs(
    "没管理","两个 Agent 抢同一个任务<br>配置被悄悄改掉<br>谁干了什么对不上",
    "用 Paperclip","任务原子认领，不会撞车<br>关键操作先经你审批<br>配置有版本，一键回滚")),
 (6,2): dict(h="四种<br>学法", sub="528 节课 · 20 个阶段 · Python / TS / Rust / Julia", b=grid([
    ("网站上学","打开课程网站就能开始"),("AI 当家教","装进 Claude Code / Codex 随时提问"),
    ("本地跑代码","实验只需要 Python 3"),("项目挑战","学完动手做一个能交付的项目")],1)),
 (6,3): dict(h="让编程 AI<br>当你的家教", sub="一条命令装好课程技能", b='<div class="term"><span class="p">$</span> npx skills add rohitg00/ai-engineering-from-scratch<br><br><span class="zh"># 在 Claude Code 里</span><br><span class="y">/start-learning</span> <span class="zh"> 开始课程</span><br><span class="y">/learn-mcp</span> <span class="zh"> 学 MCP 协议</span><br><span class="y">/learn-agent-skills</span> <span class="zh"> 学 Agent Skills</span><br><span class="y">/check-understanding 13</span> <span class="zh"> 第 13 阶段小测</span></div>'
    + '<div class="note">Codex 等其他工具用对应的技能名调用</div>'),
 (7,2): dict(h="为什么<br>不用显卡？", sub="高亮 = 这个字用到的专家，其余留在硬盘", b=
    '<div class="box"><h4>内存：常驻部分 + 专家缓存</h4><div class="chipz"><span class="chip a">注意力层</span><span class="chip a">路由</span><span class="chip">热门专家缓存</span></div></div><div class="down">↑ 按需读取 ↑</div>'
    '<div class="box"><h4>硬盘：全部专家</h4><div class="disk">' + ''.join(f'<i class="{"on" if i in (3,10,20) else ""}"></i>' for i in range(24)) + '</div></div>'
    ),
 (7,3): dict(h="三步<br>跑起来", sub="建议 SSD；先实测生成速度", b='<div class="term"><span class="p">$</span> git clone https://github.com/JustVugg/colibri<br><span class="p">$</span> cd colibri<br><span class="p">$</span> ./start-here.sh</div>' + steps([
    ("检测你的电脑","内存、硬盘、CPU、显卡"),("推荐能跑的模型","回车就用推荐配置"),("编译 + 下载","有显卡自动用 CUDA / Vulkan，下载可断点续传")]) ),
 (8,2): dict(h="一句话<br>出一条视频", sub="在 AI 编程助手里直接调用", b=
    '<div class="bub" style="background:var(--panel)">/hyperframes 做一个 15 秒的月度增长数据动画，竖版，粉紫配色</div><div class="down">↓</div>'
    '<div class="cols">' + ''.join(f'<div style="flex:1;aspect-ratio:9/16;border-radius:20px;background:linear-gradient(160deg,#d6336c,#7048e8);color:#fff;display:flex;flex-direction:column;justify-content:center;align-items:center;font-weight:900;font-size:{s}px;gap:8px">{t}<span style="font-size:22px;font-weight:600;opacity:.85">{c}</span></div>' for t,c,s in [("9 月","0:00",54),("+38%","0:05",60),("▲▲▲","0:10",48),("谢谢观看","0:14",34)]) + '</div>'
    '<div class="note">示意：HTML 动画逐帧渲染为 MP4，同一份代码每次结果一致</div>'),
 (8,3): dict(h="能做<br>哪些视频？", sub="会写网页，就会做视频", b=grid([
    ("数据动画","月报、增长曲线、排行榜"),("产品演示","功能介绍、更新说明"),
    ("社媒短视频","竖版图文动画、标题卡"),("批量生成","同一模板换数据，一次出多条")],0)
    + '<div class="chipz" style="justify-content:center"><span class="chip">Claude Code 插件</span><span class="chip">npx skills add</span><span class="chip">桌面应用</span><span class="chip">在线 Playground</span></div>'),
 (9,2): dict(h="资深工程师<br>的六步流程", sub="每一步一个斜杠命令", b=grid([
    ("定义 /spec","把想法写成需求"),("规划 /plan","拆任务、定方案"),("开发 /build","按计划写代码"),
    ("验证 /test","测试、调试"),("审查 /review","质量把关"),("上线 /ship","发布上线")],0)),
 (9,3): dict(h="AI 先问清楚<br>再动手", sub="interview-me 技能：一次问一个问题", b=
    '<div class="side bad"><h3>没装技能</h3><p>“好的，已修改 20 个文件，功能完成。”</p></div>'
    '<div class="side good"><h3>装了 interview-me</h3><p>“这个导出功能给谁用？”<br>“需要支持哪些格式？”<br>“数据量大概多少？”</p></div>'
    '<div class="note">示意对话</div>'),
 (10,2): dict(h="文档进去<br>三种用法出来", sub="RAG、Agent、Wiki 共用同一个知识库", b=
    '<div class="chipz" style="justify-content:center"><span class="chip">PDF</span><span class="chip">Word</span><span class="chip">网页</span><span class="chip">图片</span></div><div class="down">↓</div>'
    '<div class="side good" style="text-align:center"><h3>WeKnora 知识库</h3><p>混合检索 · 多模态解析</p></div><div class="down">↓</div>'
    + '<div class="grid" style="grid-template-columns:1fr 1fr 1fr">' + ''.join(f'<div class="cell"><b style="font-size:40px">{b}</b><span>{s}</span></div>' for b,s in [("问答","答案带引用"),("Agent","多步推理调工具"),("Wiki","自动整理可回滚")]) + '</div>'),
 (10,3): dict(h="每句话<br>都有出处", sub="答案可以核对，不怕 AI 瞎编", b=
    '<div class="bub" style="background:var(--panel);align-self:flex-end">报销流程怎么走？</div>'
    '<div class="bub" style="background:#fff;border:3px solid var(--acc);max-width:100%">1. 在 OA 提交报销单并上传发票<span class="ref">1</span><br>2. 部门负责人审批<span class="ref">1</span><br>3. 财务每周五统一打款<span class="ref">2</span>'
    '<div style="margin-top:22px;font-size:26px;opacity:.7;font-weight:500">[1] 财务报销制度.pdf　[2] 财务部常见问题.docx</div></div>'
    '<div class="note">示意问答，内容来自你上传的文档</div>'),
}

def render(n, p, d):
    c = P[n]
    return f"""<div class="card" id="c" style="--bg:{c['bg']};--fg:{c['fg']};--acc:{c['acc']};--accfg:{c['accfg']};--line:{c['line']};--line2:{c['line2']};--panel:{c['panel']}">
<div class="top"><span class="k">{c['k']}</span><span class="pg">{p}/3</span></div>
<h2>{d['h']}</h2><div class="sub">{d['sub']}</div>
<div class="body"><div class="inner">{d['b']}</div></div>
<div class="foot"><span>GitHub 搜索</span><span class="m">{c['repo']}</span></div></div>"""

import os; os.makedirs("out/2026-10-13", exist_ok=True)
async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        pg = await b.new_page(viewport={"width":1080,"height":1440})
        for (n, p), d in I.items():
            await pg.set_content(f"<html><head><style>{CSS}</style></head><body>{render(n,p,d)}</body></html>")
            await pg.wait_for_timeout(120)
            # overflow check
            z = await pg.evaluate("(()=>{const b=document.querySelector('.body'),i=document.querySelector('.inner');const r=b.clientHeight/i.scrollHeight;if(r<1){i.style.zoom=r*0.96;}return r})()")
            if z<1: print('fit',n,p,round(z,2))
            await pg.locator("#c").screenshot(path=f"out/2026-10-13/inner-{n:02d}-{p}.png")
        await b.close()
asyncio.run(main())
