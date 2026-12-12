import asyncio, sys
from playwright.async_api import async_playwright

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Noto Sans CJK SC','Noto Sans SC',sans-serif;}
.card{width:1080px;height:1440px;padding:90px 84px;display:flex;flex-direction:column;position:relative;overflow:hidden;background:var(--bg);color:var(--fg)}
.top{display:flex;justify-content:space-between;align-items:center;font-size:34px;font-weight:700;letter-spacing:2px}
.rank{background:var(--acc);color:var(--accfg);padding:12px 26px;border-radius:999px}
.src{opacity:.7}
.kicker{margin-top:80px;font-size:44px;font-weight:700;color:var(--acc)}
h1{font-size:132px;line-height:1.12;font-weight:900;margin-top:22px;letter-spacing:-2px}
.sub{font-size:44px;margin-top:34px;opacity:.85;line-height:1.4;font-weight:500}
.vis{margin-top:auto;margin-bottom:56px}
.foot{display:flex;justify-content:space-between;align-items:flex-end;border-top:3px solid var(--line);padding-top:36px}
.stat b{display:block;font-size:76px;font-weight:900;color:var(--acc);line-height:1}
.stat span{font-size:30px;opacity:.7}
.repo{font-family:'DejaVu Sans Mono',monospace;font-size:26px;white-space:nowrap;opacity:.75;text-align:right}
.row{display:flex;gap:24px}
.box{flex:1;border-radius:28px;padding:34px 36px;font-size:38px;font-weight:700;line-height:1.35}
.bad{background:var(--badbg);color:var(--badfg)}
.good{background:var(--acc);color:var(--accfg)}
.box small{display:block;font-size:28px;font-weight:500;opacity:.8;margin-bottom:10px}
.chips{display:flex;flex-wrap:wrap;gap:18px}
.chip{border:3px solid var(--acc);color:var(--fg);border-radius:999px;padding:14px 30px;font-size:36px;font-weight:700}
.chip.f{background:var(--acc);color:var(--accfg)}
.term{background:#0d1117;color:#c9d1d9;border-radius:24px;padding:34px 38px;font-family:'DejaVu Sans Mono',monospace;font-size:28px;line-height:1.6}
.term .r{color:#ff7b72}.term .g{color:#7ee787}.term .d{color:#8b949e}.term .c{font-family:'Noto Sans CJK SC';background:#3d1d1d;color:#ffb3ad;border-left:6px solid #ff7b72;padding:10px 18px;margin:10px 0;display:block;border-radius:8px}
.bub{border-radius:30px;padding:26px 32px;font-size:34px;font-weight:600;max-width:78%;line-height:1.4}
.pipe{display:flex;align-items:center;gap:10px;font-family:'DejaVu Sans Mono',monospace;font-size:30px;font-weight:700}
.pipe span{background:var(--acc);color:var(--accfg);padding:16px 14px;border-radius:16px}
.pipe i{font-style:normal;opacity:.6}
.tree{display:flex;flex-direction:column;align-items:center;gap:8px;font-size:32px;font-weight:700}
.node{padding:14px 28px;border-radius:20px;background:var(--badbg);color:var(--fg)}
.node.a{background:var(--acc);color:var(--accfg)}
.ar{font-size:30px;opacity:.6;line-height:1}
.deco{position:absolute;right:-160px;top:180px;width:620px;height:620px;border-radius:50%;background:var(--acc);opacity:.10}
"""

def card(c):
    return f"""<div class="card" id="c" style="--bg:{c['bg']};--fg:{c['fg']};--acc:{c['acc']};--accfg:{c['accfg']};--line:{c['line']};--badbg:{c['badbg']};--badfg:{c['badfg']}">
<div class="deco"></div>
<div class="top"><span class="rank">GitHub 月榜 TOP {c['n']}</span><span class="src">开源 · 免费</span></div>
<div class="kicker">{c['kicker']}</div>
<h1>{c['h1']}</h1>
<div class="sub">{c['sub']}</div>
<div class="vis">{c['vis']}</div>
<div class="foot"><div class="stat"><b>+{c['stars']}</b><span>本月新增 Star</span></div><div class="repo">{c['repo']}</div></div>
</div>"""

DARK = dict(bg="#111318", fg="#f5f5f7", line="#2a2d35", badbg="#22252d", badfg="#9aa0aa")
LIGHT = dict(bg="#faf7f2", fg="#16181d", line="#e3ddd3", badbg="#ece6dc", badfg="#7a746b")

C = [
 dict(n=1, **DARK, acc="#ff5a5f", accfg="#fff", kicker="VoiceStudio", h1="告别<br>按字付费", sub="声音克隆 · 视频配音 · 有声书<br>646 种语言，全程本地运行",
      vis='<div class="row"><div class="box bad"><small>付费配音</small>✕ 按字符扣费<br>✕ 素材传云端</div><div class="box good"><small>VoiceStudio</small>✓ 本地免费<br>✓ 素材不出电脑</div></div>',
      stars="37,110", repo="debpalash/VoiceStudio"),
 dict(n=2, **LIGHT, acc="#5b5bd6", accfg="#fff", kicker="Hindsight", h1="AI 终于<br>不健忘了", sub="给 Agent 装上长期记忆<br>记住 · 回忆 · 反思",
      vis='<div style="display:flex;flex-direction:column;gap:22px"><div class="bub" style="background:#ece6dc;color:#7a746b">没记忆的 AI：<br>“请问你的项目是做什么的？”</div><div class="bub" style="background:#5b5bd6;color:#fff;align-self:flex-end">装了 Hindsight：<br>“按上周约定，先做登录模块。”</div></div>',
      stars="25,557", repo="vectorize-io/hindsight"),
 dict(n=3, **DARK, acc="#ff8a00", accfg="#111", kicker="OpenCodeReview", h1="阿里同款<br>Code Review<br>开源了", sub="规则流水线 + LLM Agent，逐行找 Bug",
      vis='<div class="term"><span class="d">$ ocr review</span><br>  user = repo.<span class="r">find(id)</span><br>  name = user.getName();<span class="c">⚠ 第 42 行：find 可能返回 null，存在空指针风险</span>  sql = "SELECT * WHERE id=" + id;<span class="c">⚠ 第 57 行：字符串拼接 SQL，存在注入风险</span><span class="g">✓ 审查完成：2 个问题</span></div>',
      stars="24,317", repo="alibaba/open-code-review"),
 dict(n=4, **LIGHT, acc="#0f9d76", accfg="#fff", kicker="ECC", h1="27 万星", sub="AI 编程助手增强包<br>技能 · 记忆 · 安全规则，一套配置通用",
      vis='<div class="chips"><span class="chip f">Claude Code</span><span class="chip">Codex</span><span class="chip">OpenCode</span><span class="chip">Cursor</span><span class="chip">更多…</span></div>',
      stars="22,583", repo="affaan-m/ECC"),
 dict(n=5, **DARK, acc="#36c5f0", accfg="#0b1a22", kicker="Paperclip", h1="我的员工<br>全是 AI", sub="派任务 · 审批 · 一键回滚",
      vis='<div class="tree"><div class="node">你</div><div class="ar">↓</div><div class="node a">CEO Agent</div><div class="ar">↓</div><div style="display:flex;gap:18px"><div class="node">编码 Agent</div><div class="node">测试 Agent</div><div class="node">文档 Agent</div></div></div>',
      stars="20,601", repo="paperclipai/paperclip"),
 dict(n=6, **LIGHT, acc="#e8590c", accfg="#fff", kicker="AI Engineering from Scratch", h1="528 节<br>免费 AI 工程课", sub="20 个阶段，从零实现模型、RAG 和 Agent",
      vis='<div class="row" style="align-items:center"><div class="box bad" style="text-align:center">收藏夹里<br>200 个零散教程</div><div style="font-size:70px;opacity:.5">→</div><div class="box good" style="text-align:center">一条完整<br>学习路线</div></div>',
      stars="13,880", repo="rohitg00/ai-engineering-from-scratch"),
 dict(n=7, **DARK, acc="#a3e635", accfg="#111", kicker="colibri", h1="不用显卡<br>跑大模型", sub="纯 C · 零依赖<br>MoE 专家从硬盘按需读取",
      vis='<div class="row"><div class="box bad" style="text-decoration:line-through">高端显卡<br>大显存</div><div class="box good">内存 + 硬盘<br>你现有的电脑</div></div>',
      stars="13,470", repo="JustVugg/colibri"),
 dict(n=8, **LIGHT, acc="#d6336c", accfg="#fff", kicker="HyperFrames", h1="写网页<br>= 做视频", sub="HTML + CSS 动画，直接渲染成 MP4<br>专为 AI Agent 设计",
      vis='<div class="row" style="align-items:center"><div class="term" style="flex:1;font-size:26px">&lt;div class=<span class="g">"title"</span>&gt;<br>  月度增长 <span class="r">+38%</span><br>&lt;/div&gt;</div><div style="font-size:70px;opacity:.5">→</div><div style="flex:1;aspect-ratio:16/10;border-radius:24px;background:linear-gradient(135deg,#d6336c,#7048e8);color:#fff;display:flex;flex-direction:column;justify-content:center;align-items:center;font-weight:900;font-size:64px">+38%<span style="font-size:26px;font-weight:600;opacity:.9">▶ output.mp4</span></div></div>',
      stars="12,662", repo="heygen-com/hyperframes"),
 dict(n=9, **DARK, acc="#ffd43b", accfg="#111", kicker="Agent Skills", h1="让 AI 像<br>资深工程师<br>写代码", sub="25 个生产级技能，支持 70+ 种 Agent",
      vis='<div class="pipe"><span>/spec</span><i>→</i><span>/plan</span><i>→</i><span>/build</span><i>→</i><span>/test</span><i>→</i><span>/review</span><i>→</i><span>/ship</span></div>',
      stars="12,396", repo="addyosmani/agent-skills"),
 dict(n=10, **LIGHT, acc="#1c7ed6", accfg="#fff", kicker="WeKnora", h1="腾讯开源<br>AI 知识库", sub="散落的文档，变成能问、能查、会自己更新的知识库",
      vis='<div class="chips"><span class="chip f">RAG 问答</span><span class="chip f">推理 Agent</span><span class="chip f">自动 Wiki</span><span class="chip">Docker 一键部署</span></div>',
      stars="11,159", repo="Tencent/WeKnora"),
]

import os; os.makedirs("out/2026-10-13", exist_ok=True)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width":1080,"height":1440})
        for c in C:
            await pg.set_content(f"<html><head><style>{CSS}</style></head><body>{card(c)}</body></html>")
            await pg.wait_for_timeout(150)
            await pg.locator("#c").screenshot(path=f"out/2026-10-13/cover-{c['n']:02d}.png")
        await b.close()
asyncio.run(main())
