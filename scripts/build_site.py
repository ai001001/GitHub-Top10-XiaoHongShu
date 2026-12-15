"""Build the GitHub Pages site (docs/) and the Markdown reports (reports/) from the exported edition files.

Usage:  python3 scripts/build_site.py
Input:  editions/<date>.md   (Markdown exported from the working doc, images as "[image: 项目 首图]" placeholders)
Output: reports/<date>.md, docs/index.html (latest edition), docs/<date>.html (each edition)
"""
import html, os, re
import markdown

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EDITIONS = [  # newest first
    dict(date="2026-12-15", label="12 月 15 日版", source="GitHub 官方 Trending 月榜（近 30 天，12/15 快照，经 GitStock 存档读取；Star/Fork 经 GitHub API 核对）"),
    dict(date="2026-12-14", label="12 月 14 日版", source="moststarred 近 30 天增长榜（截至 12/13，数据来自 GitHub star 历史；GitHub 官方月榜返回旧缓存、GitNova 月榜未能读取）"),
    dict(date="2026-12-13", label="12 月 13 日版", source="GitNova 12 月增长榜（12/1–12/13 上午，本月至今；GitHub 官方月榜返回旧缓存未采用）"),
    dict(date="2026-12-12", label="12 月 12 日版", source="GitNova 12 月增长榜（12/1–12/12，本月至今；GitHub 官方月榜返回旧缓存未采用）"),
    dict(date="2026-10-22", label="10 月 22 日版", source="GitNova 10 月增长榜（10/1–10/22）"),
    dict(date="2026-10-13", label="10 月 13 日版", source="GitHub 官方 Trending 月榜（近 30 天）"),
]
REPO_URL = "https://github.com/ai001001/GitHub-Top10-XiaoHongShu"
IMG_RE = re.compile(r"^(?:&#91;|\[)image: (.+?) (首图|内页 2|内页 3)\\?\]\s*$")
NOTE_RE = re.compile(r"^## (\d+)\. ")
SLOT = {"首图": 1, "内页 2": 2, "内页 3": 3}


def clean(lines, date):
    out = []
    for ln in lines:
        if re.match(r"^[A-Z][a-z]{2} \d{1,2}, \d{4} · @", ln):
            out.append(f"数据日期：{date}")
            continue
        out.append(ln.rstrip("\n"))
    return out


def to_report(lines, date):
    out, note = [], 0
    for ln in lines:
        m = NOTE_RE.match(ln)
        if m:
            note = int(m.group(1))
        im = IMG_RE.match(ln)
        if im:
            n = SLOT[im.group(2)]
            out.append(f'<img src="../docs/assets/{date}/{note:02d}-{n}.png" alt="{im.group(1)} {im.group(2)}" width="240">')
            continue
        out.append(ln)
    return "\n".join(out) + "\n"


def to_site_md(lines, date):
    lines = [l for l in lines if not l.startswith("数据日期：")]
    out, note, gallery = [], 0, []

    def flush():
        if gallery:
            figs = "".join(
                f'<figure><a href="assets/{date}/{note:02d}-{n}.png" target="_blank" rel="noopener">'
                f'<img src="assets/{date}/{note:02d}-{n}.png" alt="{html.escape(alt)}" loading="lazy" width="1080" height="1440"></a>'
                f'<figcaption>{n}/3</figcaption></figure>'
                for n, alt in gallery)
            out.append(f'\n<div class="gallery">{figs}</div>\n')
            gallery.clear()

    for ln in lines:
        m = NOTE_RE.match(ln)
        if m:
            flush()
            note = int(m.group(1))
        im = IMG_RE.match(ln)
        if im:
            gallery.append((SLOT[im.group(2)], f"{im.group(1)} {im.group(2)}"))
            continue
        if gallery and ln.strip():
            flush()
        out.append(ln)
    flush()
    return "\n".join(out)


def slug(text, used):
    s = re.sub(r"[^\w一-鿿]+", "-", text).strip("-").lower() or "s"
    base, i = s, 2
    while s in used:
        s, i = f"{base}-{i}", i + 1
    used.add(s)
    return s


def render_page(ed, body_md):
    body = markdown.markdown(body_md, extensions=["tables", "fenced_code", "sane_lists"])
    body = re.sub(r"<table>", '<div class="tbl"><table>', body)
    body = re.sub(r"</table>", "</table></div>", body)
    body = body.replace('<a href="http', '<a target="_blank" rel="noopener" href="http')
    # headings: ids + TOC
    used, toc, title = set(), [], ""
    def h(m):
        nonlocal title
        lvl, txt = int(m.group(1)), m.group(2)
        plain = re.sub(r"<[^>]+>", "", txt)
        if lvl == 1 and not title:
            title = plain
            return ""
        i = slug(plain, used)
        if lvl <= 2:
            toc.append((lvl, i, plain))
        return f'<h{lvl} id="{i}">{txt}</h{lvl}>'
    body = re.sub(r"<h([1-3])>(.*?)</h\1>", h, body)
    # split notes into cards
    parts = re.split(r'(?=<h2 id="[^"]+">\d+\. )', body)
    built = [parts[0]]
    for p in parts[1:]:
        m = re.match(r'(<h2 id="[^"]+">\d+\. [^<]*</h2>)(.*)', p, re.S)
        head, rest = m.group(1), m.group(2)
        tail = ""
        cut = re.search(r'<h[12] id="[^"]+">(?!\d+\. )', rest)
        if cut:
            rest, tail = rest[:cut.start()], rest[cut.start():]
        built.append(f'<article class="note">{head}{rest}</article>{tail}')
    body = "".join(built)
    body = body.replace("<pre><code", '<div class="code"><button class="copy" type="button">复制正文</button><pre><code')
    body = body.replace("</code></pre>", "</code></pre></div>")
    body = re.sub(r"<p><strong>标签</strong>：(.*?)</p>",
                  r'<p class="tags"><strong>标签</strong><span class="tagtext">\1</span><button class="copy small" type="button">复制标签</button></p>', body)
    body = re.sub(r"(<p><strong>标题备选</strong></p>\s*<ul>)(.*?)(</ul>)",
                  lambda m: m.group(1).replace("<ul>", '<ul class="titles">') + re.sub(r"<li>(.*?)</li>", r'<li><span>\1</span><button class="copy small" type="button">复制</button></li>', m.group(2), flags=re.S) + m.group(3),
                  body, flags=re.S)

    nav_ed = "".join(
        f'<a class="ed{" on" if e["date"] == ed["date"] else ""}" href="{"index.html" if i == 0 else e["date"] + ".html"}">{e["label"]}</a>'
        for i, e in enumerate(EDITIONS))
    toc_html = "".join(f'<a class="l{l}" href="#{i}">{html.escape(t)}</a>' for l, i, t in toc)
    d = ed["date"]
    return TEMPLATE.format(title=html.escape(title), date=d, label=ed["label"], source=html.escape(ed["source"]),
                           nav_ed=nav_ed, toc=toc_html, body=body, repo=REPO_URL,
                           docx=f"downloads/report-{d}.docx", zip=f"downloads/images-{d}.zip")


TEMPLATE = """<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="GitHub 热门 Top 10 开源项目分析，以及每个项目可直接发布的小红书笔记（标题、正文、标签、3 张配图）。">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@400;500;700;900&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">
<style>
:root{{--bg:#f7f4ee;--panel:#fffdf9;--ink:#1a1b1f;--muted:#6b6862;--line:#e6dfd3;--acc:#e8453c;--acc-ink:#fff;--soft:#f1ebe1;--code:#16181d;--code-ink:#e9e6df}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{--bg:#111318;--panel:#181b21;--ink:#ecebe7;--muted:#9b9a94;--line:#2a2e36;--acc:#ff6b5e;--acc-ink:#111;--soft:#1f232a;--code:#0c0e12;--code-ink:#e9e6df}}}}
:root[data-theme="dark"]{{--bg:#111318;--panel:#181b21;--ink:#ecebe7;--muted:#9b9a94;--line:#2a2e36;--acc:#ff6b5e;--acc-ink:#111;--soft:#1f232a;--code:#0c0e12;--code-ink:#e9e6df}}
*{{box-sizing:border-box}}
html{{scroll-behavior:smooth;scroll-padding-top:72px}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.75 "Noto Sans SC",system-ui,sans-serif;-webkit-font-smoothing:antialiased}}
a{{color:var(--acc)}}
header.top{{position:sticky;top:0;z-index:10;background:color-mix(in srgb,var(--bg) 88%,transparent);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}}
.bar{{max-width:1240px;margin:0 auto;padding:12px 16px;display:flex;gap:12px;align-items:center;flex-wrap:wrap}}
.brand{{white-space:nowrap;font-weight:900;letter-spacing:.5px;margin-right:auto;color:var(--ink);text-decoration:none}}
.brand b{{color:var(--acc)}}
.ed{{font-size:14px;padding:6px 12px;border-radius:999px;border:1px solid var(--line);color:var(--ink);text-decoration:none}}
.ed.on{{background:var(--ink);color:var(--bg);border-color:var(--ink)}}
.gh{{font-size:14px;color:var(--muted);text-decoration:none}}
.hero{{max-width:1240px;margin:0 auto;padding:56px 16px 24px}}
.kick{{display:inline-block;font:600 13px "JetBrains Mono",monospace;color:var(--acc);letter-spacing:1px;text-transform:uppercase}}
.hero h1{{font-size:clamp(30px,5vw,56px);line-height:1.15;margin:10px 0 14px;font-weight:900;letter-spacing:-.5px}}
.meta{{color:var(--muted);font-size:15px}}
.dl{{display:flex;flex-wrap:wrap;gap:10px;margin-top:20px}}
.btn{{display:inline-flex;align-items:center;gap:8px;padding:10px 16px;border-radius:12px;background:var(--acc);color:var(--acc-ink);text-decoration:none;font-weight:700;font-size:15px}}
.btn.ghost{{background:transparent;color:var(--ink);border:1px solid var(--line)}}
.wrap{{max-width:1240px;margin:0 auto;padding:8px 16px 80px;display:grid;grid-template-columns:220px minmax(0,1fr);gap:40px}}
nav.toc{{position:sticky;top:72px;align-self:start;max-height:calc(100vh - 90px);overflow:auto;font-size:14px;border-left:2px solid var(--line);padding-left:14px}}
nav.toc a{{display:block;color:var(--muted);text-decoration:none;padding:4px 0}}
nav.toc a:hover{{color:var(--acc)}}
nav.toc a.l1{{color:var(--ink);font-weight:700;margin-top:12px}}
main{{min-width:0}}
main h1{{font-size:28px;margin:48px 0 8px;padding-top:8px;border-top:3px solid var(--ink)}}
main h2{{font-size:22px;margin:40px 0 10px}}
main p,main li{{max-width:72ch}}
.tbl{{overflow-x:auto;border:1px solid var(--line);border-radius:14px;background:var(--panel);margin:16px 0}}
table{{border-collapse:collapse;width:100%;font-size:14px}}
th,td{{text-align:left;padding:10px 12px;border-bottom:1px solid var(--line);vertical-align:top}}
th{{background:var(--soft);font-weight:700;white-space:nowrap}}
tr:last-child td{{border-bottom:0}}
td:nth-child(1){{white-space:nowrap}}
.note{{background:var(--panel);border:1px solid var(--line);border-radius:20px;padding:24px;margin:28px 0}}
.note h2{{margin-top:0;font-size:24px}}
.gallery{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin:8px 0 20px}}
.gallery figure{{margin:0;position:relative}}
.gallery img{{width:100%;height:auto;aspect-ratio:3/4;object-fit:cover;border-radius:12px;display:block;background:var(--soft)}}
.gallery figcaption{{position:absolute;top:8px;left:8px;font:600 12px "JetBrains Mono",monospace;background:rgba(0,0,0,.55);color:#fff;padding:2px 8px;border-radius:999px}}
ul.titles{{list-style:none;padding:0;margin:8px 0 16px}}
ul.titles li{{display:flex;gap:12px;align-items:flex-start;justify-content:space-between;padding:10px 12px;border:1px solid var(--line);border-radius:12px;margin:8px 0;max-width:none}}
.code{{position:relative;margin:12px 0 16px}}
pre{{background:var(--code);color:var(--code-ink);border-radius:14px;padding:20px;overflow:auto;font:14px/1.75 "Noto Sans SC","JetBrains Mono",monospace;white-space:pre-wrap;margin:0}}
code{{font-family:inherit}}
.copy{{border:0;cursor:pointer;font:700 13px "Noto Sans SC",sans-serif;border-radius:10px;padding:8px 12px;background:var(--acc);color:var(--acc-ink);flex:none}}
.code .copy{{position:absolute;top:10px;right:10px}}
.copy.small{{padding:4px 10px;font-size:12px;background:var(--soft);color:var(--ink);border:1px solid var(--line)}}
.copy.done{{background:#2f9e44;color:#fff;border-color:#2f9e44}}
p.tags{{display:flex;gap:10px;align-items:center;flex-wrap:wrap;max-width:none}}
.tagtext{{color:var(--muted)}}
footer{{border-top:1px solid var(--line);color:var(--muted);font-size:14px;text-align:center;padding:28px 16px}}
@media (max-width:900px){{.bar{{gap:8px}}.brand{{font-size:15px}}.ed{{font-size:12px;padding:4px 10px}}.gh{{display:none}}.hm{{display:none}}.hero{{padding-top:32px}}.wrap{{grid-template-columns:1fr}}nav.toc{{display:none}}.note{{padding:16px}}.gallery{{grid-template-columns:repeat(3,72%);overflow-x:auto;scroll-snap-type:x mandatory}}.gallery figure{{scroll-snap-align:start}}}}
</style>
</head>
<body>
<header class="top"><div class="bar"><a class="brand" href="index.html"><span class="hm">GitHub </span>Top10 <b>×</b> 小红书</a>{nav_ed}<a class="gh" href="{repo}" target="_blank" rel="noopener">GitHub 仓库 ↗</a></div></header>
<section class="hero">
<span class="kick">{label} · {date}</span>
<h1>{title}</h1>
<div class="meta">数据来源：{source}。每篇笔记 3 张配图（1080×1440），标题、正文、标签都可以一键复制。</div>
<div class="dl"><a class="btn" href="{zip}" download>下载 30 张配图（zip）</a><a class="btn ghost" href="{docx}" download>下载 Word 报告</a><a class="btn ghost" href="{repo}/blob/main/PROMPT.md" target="_blank" rel="noopener">可复用提示词 ↗</a></div>
</section>
<div class="wrap">
<nav class="toc" aria-label="目录">{toc}</nav>
<main>{body}</main>
</div>
<footer>数据为抓取当日快照，发布前请到各项目 GitHub 仓库核对 Star 数与安装方式。· <a href="{repo}" target="_blank" rel="noopener">源码与生成脚本</a></footer>
<script>
document.addEventListener('click',async e=>{{
  const b=e.target.closest('.copy'); if(!b) return;
  let t='';
  if(b.closest('.code')) t=b.closest('.code').querySelector('code').innerText;
  else if(b.closest('li')) t=b.closest('li').querySelector('span').innerText.replace(/^[ABC] [^：]*：/,'');
  else if(b.closest('.tags')) t=b.closest('.tags').querySelector('.tagtext').innerText;
  try{{await navigator.clipboard.writeText(t.trim());}}catch(_){{const a=document.createElement('textarea');a.value=t.trim();document.body.appendChild(a);a.select();document.execCommand('copy');a.remove();}}
  const o=b.textContent;b.textContent='已复制';b.classList.add('done');setTimeout(()=>{{b.textContent=o;b.classList.remove('done')}},1400);
}});
</script>
</body>
</html>
"""


def main():
    os.makedirs(os.path.join(ROOT, "reports"), exist_ok=True)
    for i, ed in enumerate(EDITIONS):
        src = os.path.join(ROOT, "editions", f"{ed['date']}.md")
        lines = clean(open(src, encoding="utf-8").readlines(), ed["date"])
        open(os.path.join(ROOT, "reports", f"{ed['date']}.md"), "w", encoding="utf-8").write(to_report(lines, ed["date"]))
        page = render_page(ed, to_site_md(lines, ed["date"]))
        open(os.path.join(ROOT, "docs", f"{ed['date']}.html"), "w", encoding="utf-8").write(page)
        if i == 0:
            open(os.path.join(ROOT, "docs", "index.html"), "w", encoding="utf-8").write(page)
    open(os.path.join(ROOT, "docs", ".nojekyll"), "w").close()
    print("built", [e["date"] for e in EDITIONS])


if __name__ == "__main__":
    main()
