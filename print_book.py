#!/usr/bin/env python3
"""Print a built Close Quarters book (Markdown) as a Letter-size PDF with page numbers.

    python3 print_book.py build/close-quarters-bx.md        # -> build/close-quarters-bx.pdf

build.py --pdf calls this for every rulebook and bestiary. It needs headless Chrome or
Chromium and the Python package `markdown`; page numbers also need `pypdf` and `reportlab`
(without them you get the PDF without numbers).
"""
import os, re, shutil, subprocess, sys


def markdown_html(md, entries=False):
    import markdown
    md = re.sub(r"<!--.*?-->", "", md, flags=re.S)
    # Python-Markdown needs a blank line before a list; GitHub doesn't. Add one where a list follows text.
    item = re.compile(r"^(> )?(\s*)([-*]|\d+\.) ")
    lines, prev = [], ""
    for line in md.split("\n"):
        m = item.match(line)
        if m and prev.strip() and not item.match(prev) and not prev.lstrip("> ").startswith("|"):
            if not (m.group(1) and prev.strip() == ">"):
                lines.append(">" if m.group(1) else "")
        lines.append(line)
        prev = line
    html = markdown.markdown("\n".join(lines), extensions=["tables", "sane_lists"])
    html = re.sub(r'<a href="[^"]*">(.*?)</a>', r'<span class="ref">\1</span>', html, flags=re.S)
    if not entries:
        return html
    # keep each monster entry (h3 up to the next heading or rule) on one page
    return re.sub(r"(<h3>.*?)(?=<h[123]>|<hr|$)", r'<section class="entry">\1</section>', html, flags=re.S)


CSS = """
@page { size: Letter; margin: 0.7in 0.75in 0.8in 0.75in; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { font-family: 'Crimson Text', 'Liberation Serif', serif; font-size: 11.5pt; line-height: 1.32; color: #1C1B18; }
h1, h2, h3, h4 { font-family: 'Liberation Sans Narrow', 'Liberation Sans', sans-serif; font-weight: 700; color: #8E3417;
  break-after: avoid; page-break-after: avoid; }
h1 { font-size: 26pt; text-transform: uppercase; letter-spacing: .03em; color: #1C1B18; border-bottom: 3px solid #1C1B18;
  padding-bottom: 4pt; margin: 0 0 10pt; }
h1:not(:first-of-type) { break-before: page; page-break-before: always; }
h2 { font-size: 15pt; text-transform: uppercase; letter-spacing: .05em; border-bottom: 1.5px solid #1C1B18;
  padding-bottom: 2pt; margin: 16pt 0 6pt; }
h3 { font-size: 13pt; margin: 12pt 0 3pt; }
h4 { font-size: 11.5pt; margin: 10pt 0 3pt; }
p { margin: 0 0 6pt; orphans: 3; widows: 3; }
ul, ol { margin: 0 0 6pt; padding-left: 18pt; }
li { margin: 0 0 2pt; }
hr { border: none; margin: 4pt 0; }
table { border-collapse: collapse; width: 100%; margin: 4pt 0 8pt; font-family: 'Liberation Sans Narrow', sans-serif;
  font-size: 9.5pt; line-height: 1.25; break-inside: auto; }
thead { display: table-header-group; }
tr { break-inside: avoid; page-break-inside: avoid; }
th { background: #E8E2D2; text-align: left; font-weight: 700; padding: 3pt 5pt; border-bottom: 1.2px solid #1C1B18; }
td { padding: 2.5pt 5pt; border-bottom: 0.6px solid #CFC8B6; vertical-align: top; }
blockquote { margin: 6pt 0 8pt; padding: 5pt 10pt; background: #F1ECDF; border-left: 3px solid #8E3417; }
blockquote p { margin: 0 0 3pt; }
blockquote ul { margin-bottom: 0; }
code { font-family: 'DejaVu Sans Mono', monospace; font-size: 8.5pt; }
.ref { color: inherit; }
.entry { break-inside: avoid; page-break-inside: avoid; }
em { font-style: italic; }
"""


def browser():
    return next((b for b in ("google-chrome", "chromium", "chromium-browser") if shutil.which(b)), None)


def stamp_pages(raw, out, footer):
    try:
        from pypdf import PdfReader, PdfWriter
        from reportlab.pdfgen import canvas
        from reportlab.lib.pagesizes import letter
        from reportlab.pdfbase import pdfmetrics
        from reportlab.pdfbase.ttfonts import TTFont
    except ImportError:
        shutil.move(raw, out)
        return
    font = "Helvetica"
    narrow = "/usr/share/fonts/truetype/liberation/LiberationSansNarrow-Regular.ttf"
    if os.path.exists(narrow):
        pdfmetrics.registerFont(TTFont("Narrow", narrow))
        font = "Narrow"
    reader = PdfReader(raw)
    n = len(reader.pages)
    stamp = out + ".stamp.pdf"
    c = canvas.Canvas(stamp, pagesize=letter)
    w, _ = letter
    for i in range(n):
        if i > 0:
            c.setFont(font, 8.5)
            c.setFillColorRGB(0.42, 0.40, 0.36)
            c.drawString(54, 30, footer)
            c.drawRightString(w - 54, 30, f"{i + 1} / {n}")
        c.showPage()
    c.save()
    writer = PdfWriter()
    for page, mark in zip(reader.pages, PdfReader(stamp).pages):
        page.merge_page(mark)
        writer.add_page(page)
    writer.add_metadata({"/Title": footer, "/Author": "Markus Broecker"})
    with open(out, "wb") as f:
        writer.write(f)
    os.remove(stamp)
    os.remove(raw)


def print_book(src, out=None):
    """Print one Markdown book to PDF. Returns the PDF's path, or None if it couldn't."""
    chrome = browser()
    if not chrome:
        print("  (no Chrome or Chromium found: skipping the PDF)")
        return None
    try:
        import markdown  # noqa: F401
    except ImportError:
        print("  (the Python package `markdown` isn't installed: skipping the PDF; pip install markdown)")
        return None
    out = out or src[:-3] + ".pdf"
    md = open(src, encoding="utf-8").read()
    title = re.search(r"^# (.+)$", md, re.M).group(1)
    footer = re.sub(r"<!--.*?-->", "", title).strip()
    doc = (f"<!doctype html><html><head><meta charset='utf-8'><title>{footer}</title>"
           f"<style>{CSS}</style></head><body>{markdown_html(md, "bestiary" in os.path.basename(src))}</body></html>")
    tmp = os.path.abspath(out + ".html")
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(doc)
    raw = out + ".raw.pdf"
    subprocess.run([chrome, "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={raw}", "--virtual-time-budget=5000", "file://" + tmp],
                   check=True, capture_output=True)
    os.remove(tmp)
    stamp_pages(raw, out, footer)
    return out


if __name__ == "__main__":
    for path in sys.argv[1:]:
        print(print_book(path))
