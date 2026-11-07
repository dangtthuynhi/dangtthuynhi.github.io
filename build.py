#!/usr/bin/env python3
"""Ghep cac file .part trong src/ thanh bo HTML doc duoc tren dien thoai."""
import re, glob, os, html

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "src")
# Trang mục lục truyện. index.html giờ là trang video LenaMiu, đừng ghi đè.
TOC = "the-gravity-between-us.html"

CSS = """
  :root {
    --bg: #faf8f5; --fg: #22201d; --muted: #7a736b;
    --line: #e3ddd4; --accent: #b5654a; --card: #f3efe8;
  }
  @media (prefers-color-scheme: dark) {
    :root {
      --bg: #16151a; --fg: #e6e2dc; --muted: #97918a;
      --line: #2e2c33; --accent: #e0937a; --card: #1e1d23;
    }
  }
  * { box-sizing: border-box; }
  html { -webkit-text-size-adjust: 100%; }
  body {
    margin: 0 auto; padding: 2.5rem 1.25rem 5rem;
    background: var(--bg); color: var(--fg);
    font-family: "Lora", "Noto Serif", Georgia, "Times New Roman", "Segoe UI", serif;
    font-size: 1.125rem; line-height: 1.85; max-width: 38rem;
    word-break: break-word;
  }
  header { text-align: center; margin-bottom: 2.5rem; }
  h1 { font-size: 1.5rem; line-height: 1.35; margin: 0 0 0.35rem; font-weight: 600; }
  .ship { color: var(--accent); font-size: 0.95rem; letter-spacing: 0.12em; text-transform: uppercase; }
  h2 {
    font-size: 1.05rem; letter-spacing: 0.18em; text-transform: uppercase;
    color: var(--muted); font-weight: 600; text-align: center; margin: 2.5rem 0 0.5rem;
  }
  .subtitle { text-align: center; color: var(--muted); font-style: italic; font-size: 0.95rem; margin: 0 0 2.25rem; }
  p { margin: 0 0 1.15rem; }
  hr { border: 0; border-top: 1px solid var(--line); margin: 2.25rem auto; width: 45%; }
  .divider { text-align: center; color: var(--accent); letter-spacing: 0.4em; margin: 2.25rem 0; }
  .whisper { color: var(--muted); font-style: italic; margin: 0 0 0.5rem 1.2rem; }
  .an {
    background: var(--card); border-left: 3px solid var(--accent); border-radius: 0 8px 8px 0;
    padding: 1.1rem 1.1rem 0.4rem; font-size: 0.97rem; line-height: 1.7;
    color: var(--muted); margin-bottom: 2.5rem;
  }
  .an strong { color: var(--fg); }
  .sticky, .chat {
    font-family: "Roboto Mono", "Noto Sans Mono", "DejaVu Sans Mono", Consolas, monospace;
    font-size: 0.95rem; color: var(--muted); margin: 0 0 0.6rem 1.2rem;
  }
  .chat b { color: var(--fg); font-weight: 600; }
  .songnote {
    text-align: center; font-size: 0.85rem; color: var(--muted);
    font-family: system-ui, -apple-system, sans-serif; margin-bottom: 2rem;
  }
  .lyric {
    text-align: center; font-style: italic; color: var(--accent);
    margin: 0 0 0.25rem; line-height: 1.6;
  }
  .lyric-vi {
    text-align: center; font-size: 0.9rem; color: var(--muted);
    margin: 0 0 1.1rem; line-height: 1.5;
  }
  .nav {
    display: flex; justify-content: space-between; gap: 0.75rem; flex-wrap: wrap;
    margin-top: 3rem; font-family: system-ui, -apple-system, sans-serif; font-size: 0.9rem;
  }
  .nav a {
    color: var(--accent); text-decoration: none;
    border: 1px solid var(--line); border-radius: 999px; padding: 0.5rem 1.1rem;
  }
  footer {
    margin-top: 2rem; padding-top: 1.5rem; border-top: 1px solid var(--line);
    font-size: 0.85rem; color: var(--muted); text-align: center;
  }
"""

FONTS = """<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Lora:ital,wght@0,400;0,600;1,400;1,600&family=Roboto+Mono:wght@400;700&display=swap">"""

PAGE = """<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>The Gravity Between Us | LenaMiu — {heading}</title>
{fonts}
<style>{css}</style>
</head>
<body>

<header>
  <h1>The Gravity Between Us</h1>
  <div class="ship">LenaMiu</div>
</header>

<h2>{heading}</h2>
<p class="subtitle">{desc}</p>

{body}

<div class="nav">{nav}</div>

<footer>
  <p>The Gravity Between Us | LenaMiu — {heading}<br>Bản dịch tiếng Việt</p>
</footer>

</body>
</html>
"""

def fname(n):
    return "the-gravity-between-us-ch%02d.html" % n

def load_parts():
    out = []
    for p in sorted(glob.glob(os.path.join(SRC, "ch*.part"))):
        num = int(re.search(r"ch(\d+)\.part$", p).group(1))
        txt = open(p, encoding="utf-8").read()
        lines = txt.split("\n")
        meta = {}
        i = 0
        while i < len(lines) and ":" in lines[i] and lines[i].split(":")[0] in ("TITLE", "DESC"):
            k, v = lines[i].split(":", 1)
            meta[k.strip()] = v.strip()
            i += 1
        body = "\n".join(lines[i:]).strip()
        out.append((num, meta.get("TITLE", "Chương %d" % num), meta.get("DESC", ""), body))
    return out

def build():
    parts = load_parts()
    for idx, (num, heading, desc, body) in enumerate(parts):
        nav = []
        if idx > 0:
            nav.append('<a href="%s">← %s</a>' % (fname(parts[idx-1][0]), parts[idx-1][1]))
        nav.append('<a href="%s">Mục lục</a>' % TOC)
        if idx < len(parts) - 1:
            nav.append('<a href="%s">%s →</a>' % (fname(parts[idx+1][0]), parts[idx+1][1]))
        page = PAGE.format(fonts=FONTS, css=CSS, heading=heading, desc=desc, body=body, nav="\n  ".join(nav))
        open(os.path.join(ROOT, fname(num)), "w", encoding="utf-8", newline="\n").write(page)

    items = "\n".join(
        '  <li><a href="%s">\n    <span class="num">%s</span>\n    <span class="desc">%s</span>\n  </a></li>'
        % (fname(n), h, d) for n, h, d, _ in parts)
    index = """<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>The Gravity Between Us | LenaMiu</title>
%s
<style>%s
  .toc { list-style: none; padding: 0; margin: 0; }
  .toc li { margin-bottom: 0.75rem; }
  .toc a {
    display: block; padding: 1rem 1.2rem; background: var(--card);
    border: 1px solid var(--line); border-radius: 12px; color: var(--fg); text-decoration: none;
  }
  .toc .num {
    display: block; font-family: system-ui, sans-serif; font-size: 0.75rem;
    letter-spacing: 0.14em; text-transform: uppercase; color: var(--accent); margin-bottom: 0.15rem;
  }
  .toc .desc { display: block; font-size: 0.9rem; color: var(--muted); line-height: 1.5; }
</style>
</head>
<body>

<header>
  <h1>The Gravity Between Us</h1>
  <div class="ship">LenaMiu · Bản dịch tiếng Việt</div>
</header>

<ul class="toc">
%s
</ul>

<footer>
  <p>Cập nhật đến %s</p>
</footer>

</body>
</html>
""" % (FONTS, CSS, items, parts[-1][1].lower())
    open(os.path.join(ROOT, TOC), "w", encoding="utf-8", newline="\n").write(index)
    print("Da build %d chuong." % len(parts))

if __name__ == "__main__":
    build()
