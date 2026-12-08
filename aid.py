#!/usr/bin/env python3
"""Lay out a play aid from its Markdown source as landscape Letter pages, two columns each.

    python3 aid.py pointcrawl/player-aid.md            # -> pointcrawl/player-aid.html
    python3 aid.py pointcrawl/player-aid.md --pdf      # ... and print it (needs Chrome or Chromium)

build.py calls this for every game's combat play aid and for Point-crawl Dungeons' player aid.
Python 3, no dependencies. The source format (BUILD.md has more):

- `# Title` once at the top: printed in the corner of every page.
- `## Page title` starts a printed page; `<!-- column -->` starts its right-hand column. A page
  without one prints as a single full-width column (for wide tables).
- `### Panel` starts a panel. Panels hold paragraphs, lists and pipe tables, with **bold**,
  *italics* and `code`. A table whose header cells are all empty prints without a header row.
- Text before the first `##` is a note for readers of the source, and isn't printed.
"""
import html
import os
import re
import shutil
import subprocess
import sys
import tempfile

PAGE_W, PAGE_H = 1056, 816          # US Letter, landscape, at 96 dpi

CSS = """
@page { size: 11in 8.5in; margin: 0; }
html, body { margin: 0; background: #fff; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { color: #1C1B18; font-family: 'Source Sans 3', 'Source Sans Pro', 'Liberation Sans', Arial, sans-serif;
  font-size: 12.4px; line-height: 1.24; }
.page { position: relative; width: 1056px; height: 816px; box-sizing: border-box; padding: 26px 38px 24px;
  display: flex; flex-direction: column; break-after: page; page-break-after: always; overflow: hidden; }
.page:last-child { break-after: auto; page-break-after: auto; }
.top { display: flex; align-items: baseline; justify-content: space-between; border-bottom: 3px solid #1C1B18;
  padding-bottom: 3px; margin-bottom: 9px; }
.top h1 { margin: 0; font: 700 25px/1 'Liberation Sans Narrow', 'Arial Narrow', sans-serif; letter-spacing: .03em;
  text-transform: uppercase; }
.top .label { font: 700 12.5px/1 'Liberation Sans Narrow', 'Arial Narrow', sans-serif; letter-spacing: .07em;
  text-transform: uppercase; color: #8E3417; }
.cols { flex: 1; min-height: 0; display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); column-gap: 34px; }
.cols.wide { grid-template-columns: minmax(0, 1fr); }
.col { min-height: 0; height: 100%; overflow: hidden; display: flex; flex-direction: column; gap: 6px; }
.col + .col { border-left: 1px solid #CFC8B6; padding-left: 33px; margin-left: -17px; }
section { break-inside: avoid; flex: none; }
h3 { margin: 0 0 3px; font: 700 14px/1.15 'Liberation Sans Narrow', 'Arial Narrow', sans-serif; letter-spacing: .05em;
  text-transform: uppercase; color: #8E3417; border-bottom: 1.5px solid #1C1B18; padding-bottom: 2px; }
p { margin: 0 0 3px; }
b { font-weight: 700; }
ul, ol { margin: 0 0 3px; padding-left: 15px; }
li { margin: 0 0 1.5px; }
code { font-family: 'DejaVu Sans Mono', monospace; font-size: .9em; }
table { width: 100%; border-collapse: collapse; margin: 1px 0 4px; }
th, td { padding: 1.5px 4px; border-bottom: 1px solid #CFC8B6; vertical-align: top; text-align: left; }
th { background: #E8E2D2; font-weight: 700; border-bottom: 1.2px solid #1C1B18; }
td:first-child { font-weight: 700; white-space: nowrap; }
td.wrap:first-child { white-space: normal; }
.foot { position: absolute; left: 38px; right: 38px; bottom: 8px; font-size: 9.5px; color: #8C8574; text-align: right; }
"""

FIT = """<script>
addEventListener('load', () => setTimeout(() => {
  const out = [];
  document.querySelectorAll('.page').forEach((p, i) => p.querySelectorAll('.col').forEach((c, j) => {
    const last = c.lastElementChild;
    const over = Math.round(last ? last.getBoundingClientRect().bottom - c.getBoundingClientRect().bottom : -c.clientHeight);
    out.push(`${i + 1}${'LR'[j]}:${over}`);   // a wide page's only column counts as L
  }));
  document.body.setAttribute('data-fit', out.join(' '));
}, 300));
</script>"""


def inline(text):
    """Bold, italics, code and links (as plain text) on escaped text."""
    text = html.escape(text, quote=False)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"(?<![*\w])\*(?![\s*])(.+?)(?<!\s)\*(?!\w)", r"<i>\1</i>", text)
    return text


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def table(lines):
    rows = [cells(l) for l in lines]
    header = len(rows) > 1 and all(re.fullmatch(r":?-+:?", c) for c in rows[1])
    out = ["<table>"]
    if header:
        if any(rows[0]):
            out.append("<tr>" + "".join(f"<th>{inline(c)}</th>" for c in rows[0]) + "</tr>")
        rows = rows[2:]
    for r in rows:
        # a first cell longer than a few words may wrap
        first = ' class="wrap"' if len(r[0]) > 22 else ""
        out.append("<tr>" + f"<td{first}>{inline(r[0])}</td>" + "".join(f"<td>{inline(c)}</td>" for c in r[1:]) + "</tr>")
    out.append("</table>")
    return "\n".join(out)


def blocks(text):
    """Paragraphs, lists and tables, one block per run of lines."""
    out, para, items, kind, tab = [], [], [], None, []

    def flush():
        nonlocal para, items, kind, tab
        if para:
            out.append(f"<p>{inline(' '.join(para))}</p>")
        if items:
            tag = "ol" if kind == "ol" else "ul"
            out.append(f"<{tag}>" + "".join(f"<li>{inline(i)}</li>" for i in items) + f"</{tag}>")
        if tab:
            out.append(table(tab))
        para, items, kind, tab = [], [], None, []

    for line in text.split("\n"):
        s = line.strip()
        if not s:
            flush()
            continue
        if s.startswith("|"):
            if para or items:
                flush()
            tab.append(s)
            continue
        m = re.match(r"^(?:([-*+])|(\d+)\.)\s+(.*)$", s)
        if m and not line.startswith("  "):
            if para or tab:
                flush()
            kind = "ol" if m.group(2) else "ul"
            items.append(m.group(3))
            continue
        if items and line.startswith("  "):          # a list item carried onto the next line
            items[-1] += " " + s
            continue
        if tab:
            flush()
        para.append(s)
    flush()
    return "\n".join(out)


def column(md):
    """Group a column's Markdown into panels, one <section> per ### heading."""
    parts = re.split(r"(?m)^### (.+)$", md)
    out = []
    if parts[0].strip():
        out.append(f"<section>{blocks(parts[0])}</section>")
    for i in range(1, len(parts), 2):
        out.append(f"<section><h3>{inline(parts[i].strip())}</h3>\n{blocks(parts[i + 1])}</section>")
    return "\n".join(out)


def render(md, fit=False):
    """The HTML for a whole aid, from its Markdown (slots already filled)."""
    md = re.sub(r"<!--\s*column\s*-->", "\x00", md)
    md = re.sub(r"<!--.*?-->", "", md, flags=re.S)
    title = re.search(r"(?m)^# (.+)$", md)
    title = title.group(1).strip() if title else "Play aid"
    pages = re.split(r"(?m)^## (.+)$", md)[1:]
    count = len(pages) // 2
    body = []
    for n in range(count):
        head, text = pages[2 * n].strip(), pages[2 * n + 1]
        foot = ""
        m = re.search(r"(?m)^\*(Close Quarters ©.*|Point-crawl Dungeons ©.*)\*\s*$", text)
        if m:
            foot = f'<div class="foot">{inline(m.group(1))}</div>'
            text = text.replace(m.group(0), "")
        cols = text.split("\x00")
        if len(cols) > 2:
            raise SystemExit(f"aid: page '{head}' has more than two columns")
        wide = ' wide' if len(cols) == 1 else ''                 # no column marker: one full-width column
        body.append(f'<div class="page">\n<div class="top"><h1>{inline(head)}</h1>'
                    f'<div class="label">{inline(title)} · {n + 1}/{count}</div></div>\n<div class="cols{wide}">\n'
                    + "".join(f'<div class="col">\n{column(c)}\n</div>\n' for c in cols)
                    + f"</div>{foot}\n</div>")
    return ("<!doctype html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n"
            f"<title>{inline(title)}</title>\n"
            '<link href="https://fonts.googleapis.com/css2?family=Source+Sans+3:ital,wght@0,400;0,700;1,400&amp;display=swap" rel="stylesheet">\n'
            f"<style>{CSS}</style>\n{FIT if fit else ''}</head>\n<body>\n" + "\n".join(body) + "\n</body>\n</html>\n")


def browser():
    return next((b for b in ("google-chrome", "chromium", "chromium-browser") if shutil.which(b)), None)


def measure(md):
    """Measure every column in headless Chrome: [(page, 'left' or 'right', px too long), ...]; negative
    is room to spare. None without Chrome."""
    exe = browser()
    if not exe:
        return None
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
        f.write(render(md, fit=True))
    try:
        dom = subprocess.run([exe, "--headless=new", "--no-sandbox", "--disable-gpu", "--virtual-time-budget=5000",
                              "--window-size=1056,816", "--dump-dom", "file://" + f.name],
                             capture_output=True, text=True, timeout=120).stdout
    finally:
        os.unlink(f.name)
    m = re.search(r'data-fit="([^"]*)"', dom)
    if not m:
        return None
    out = []
    for item in m.group(1).split():
        where, over = item.split(":")
        out.append((int(where[:-1]), "left" if where[-1] == "L" else "right", int(over)))
    return out


def check_fit(md):
    """['page 2 right column is 35px too long', ...] for every column that overflows; None without Chrome."""
    cols = measure(md)
    if cols is None:
        return None
    return [f"page {p} {side} column is {over}px too long" for p, side, over in cols if over > 0]


def print_pdf(html_path):
    """Print an aid's HTML to PDF next to it. Returns the PDF's path, or None without Chrome."""
    exe = browser()
    if not exe:
        return None
    pdf = html_path[:-5] + ".pdf"
    subprocess.run([exe, "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={pdf}", "--virtual-time-budget=5000", "file://" + os.path.abspath(html_path)],
                   check=True, capture_output=True)
    return pdf


def main(argv):
    src = [a for a in argv if not a.startswith("--")]
    if not src:
        raise SystemExit(__doc__)
    md = open(src[0], encoding="utf-8").read()
    out = src[0][:-3] + ".html"
    with open(out, "w", encoding="utf-8") as f:
        f.write(render(md))
    print(f"laid out {out}")
    for problem in check_fit(md) or []:
        print(f"  warning: {problem}")
    if "--pdf" in argv and print_pdf(out):
        print(f"printed {out[:-5]}.pdf")


if __name__ == "__main__":
    main(sys.argv[1:])
