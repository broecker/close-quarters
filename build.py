#!/usr/bin/env python3
"""Build a stand-alone rulebook and bestiary per host game from the core files and a connector.

    python3 build.py            # build every connector into build/
    python3 build.py bx         # build one (connectors/bx.md)
    python3 build.py --check    # fail if any book in build/ is out of date
    python3 build.py --pdf      # also print every book to PDF (see print_book.py)
    python3 build.py --tactics  # also build a GM bestiary with the monsters' Tactics lines

How it works (BUILD.md has the full conventions):
- rules.md marks replaceable text with <!-- slot:NAME -->default<!-- /slot -->.
- A connector fills a slot with a section whose heading matches the slot name
  ("## Which dice?" fills "which-dice"), or with an entry in its "## Fills" list
  ("- **attack-bonus:** text"). An entry of "—" drops the slot.
- "core-only" slots are always dropped; "only-<connector>" slots are kept only in
  that connector's books ("only-bx"); "example-*" slots are dropped unless the
  connector's Fills say "- **examples:** keep"; "tactics" slots are dropped unless
  you build with --tactics. Anything else keeps its default.
- Each core file (SOURCES) becomes one book per connector. Links between the core
  files point to the same game's books.
"""
import difflib
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
SOURCES = [("rules.md", "close-quarters-{}.md"), ("bestiary.md", "bestiary-{}.md"),
           ("play-aid/play-aid.html", "play-aid-{}.html")]
CONNECTORS = os.path.join(ROOT, "connectors")
OUT = os.path.join(ROOT, "build")

MARK = re.compile(r"<!-- slot:([a-z0-9-]+)(?: level=(\d))? -->|<!-- /slot -->")
HEADING = re.compile(r"^(#{1,6}) ", re.M)
LINK = re.compile(r"\]\(([^)\s]+)\)")
DROP = {"—", "-", "(none)", "none"}


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def parse_slots(text):
    """Split text into literal strings and (name, level, children) slot nodes, honouring nesting."""
    root, stack, pos = [], [], 0
    cur = root
    for m in MARK.finditer(text):
        cur.append(text[pos:m.start()])
        pos = m.end()
        if m.group(1):
            node = (m.group(1), int(m.group(2)) if m.group(2) else None, [])
            cur.append(node)
            stack.append(cur)
            cur = node[2]
        else:
            if not stack:
                raise SystemExit(f"rules.md: unmatched <!-- /slot --> near: {text[max(0, m.start() - 60):m.start()]!r}")
            cur = stack.pop()
    if stack:
        raise SystemExit("rules.md: a slot is never closed")
    cur.append(text[pos:])
    return root


def parse_connector(path):
    """Return (title, sections {slug: (heading text, level, markdown incl. heading)}, fills {name: text})."""
    text = open(path, encoding="utf-8").read()
    title = re.search(r"^# (.+)$", text, re.M).group(1)
    sections, fills = {}, {}
    parts = re.split(r"(?m)^(## .+)$", text)
    for i in range(1, len(parts), 2):
        heading = parts[i][3:].strip()
        body = parts[i + 1]
        body = re.split(r"(?m)^---\s*$", body)[0].rstrip() + "\n"
        if slug(heading) == "fills":
            # "- **name:** text", optionally followed by lines indented two spaces (a multi-line fill)
            for m in re.finditer(r"(?m)^- \*\*([a-z0-9-]+):\*\* ?(.*)\n((?:  .*\n?|[ \t]*\n(?=  ))*)", body + "\n"):
                more = [l[2:] for l in m.group(3).split("\n")]
                fills[m.group(1)] = "\n".join([m.group(2).strip()] + more).strip()
        else:
            sections[slug(heading)] = (heading, 2, f"## {heading}\n{body}")
    return title, sections, fills


def inline_html(text):
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"(?<![*\w])\*(?!\s)(.+?)\*", r"<i>\1</i>", text)
    return text.replace(" & ", " &amp; ")


def md_html(text):
    """The little Markdown the play aid needs: bold, italics, paragraphs and pipe tables.
    One line of text stays inline; anything longer becomes blocks. Table rows without a
    header separator become plain rows (<tr> only), so they can go inside a table."""
    blocks = [b.strip() for b in re.split(r"\n\s*\n", text.strip()) if b.strip()]
    if len(blocks) == 1 and not blocks[0].startswith("|") and "\n" not in blocks[0]:
        return inline_html(blocks[0])
    out = []
    for b in blocks:
        lines = b.split("\n")
        if not lines[0].startswith("|"):
            out.append(f"<p>{inline_html(' '.join(lines))}</p>")
            continue
        cells = [[c.strip() for c in l.strip().strip("|").split("|")] for l in lines]
        header = len(cells) > 1 and all(re.fullmatch(r":?-+:?", c) for c in cells[1])
        rows = []
        for k, row in enumerate(cells):
            if header and k == 1:
                continue
            tag = "th" if header and k == 0 else "td"
            rows.append("<tr>" + "".join(f"<{tag}>{inline_html(c)}</{tag}>" for c in row) + "</tr>")
        out.append('<table class="t">\n' + "\n".join(rows) + "\n</table>" if header else "\n".join(rows))
    return "\n".join(out)


REF = re.compile(r"\{\{([a-z0-9-]+)\}\}")


def expand(text, ctx, depth=0):
    """Replace {{name}} with the connector's fill of that name, so a number lives in one place.
    A fill used this way needn't match any slot (a "snippet"); it counts as used."""
    def sub(m):
        name = m.group(1)
        if name not in ctx["fills"]:
            raise SystemExit(f"connectors/{ctx['stem']}.md: {{{{{name}}}}} names no fill")
        if depth > 8:
            raise SystemExit(f"connectors/{ctx['stem']}.md: {{{{{name}}}}} refers to itself")
        ctx["used"].add(name)
        return expand(ctx["fills"][name], ctx, depth + 1)
    return REF.sub(sub, text)


def relevel(markdown, level):
    """Shift headings so the section's own heading lands at `level`."""
    return HEADING.sub(lambda m: "#" * min(6, len(m.group(1)) - 2 + level) + " ", markdown)


def relink(markdown, src_dir, stem):
    books = {os.path.join(ROOT, src): os.path.join(OUT, out.format(stem)) for src, out in SOURCES}

    def fix(m):
        url = m.group(1)
        if re.match(r"^[a-z]+:", url) or url.startswith("#"):
            return m.group(0)
        path, _, anchor = url.partition("#")
        target = os.path.normpath(os.path.join(src_dir, path))
        target = books.get(target, target)                    # rules.md -> this game's rulebook, and so on
        new = os.path.relpath(target, OUT).replace(os.sep, "/")
        return f"]({new}{'#' + anchor if anchor else ''})"
    return LINK.sub(fix, markdown)


def render(nodes, ctx, out):
    for node in nodes:
        if isinstance(node, str):
            if ctx["html"]:
                out.append(node)
                continue
            out.append(relink(node, ROOT, ctx["stem"]))
            levels = re.findall(r"(?m)^(#{1,6}) ", node)
            if levels:
                ctx["level"] = len(levels[-1])       # last heading of the core text so far
            continue
        name, level, children = node
        if name == "core-only" or (name.startswith("only-") and name != f"only-{ctx['stem']}"):
            continue
        if name.startswith("only-"):
            render(children, ctx, out)
            continue
        if name in ctx["sections"]:
            ctx["used"].add(name)
            md = relevel(expand(ctx["sections"][name][2], ctx), level or ctx["level"] + 1)
            out.append(relink(md, CONNECTORS, ctx["stem"]).rstrip("\n"))
            continue
        if name in ctx["fills"]:
            ctx["used"].add(name)
            value = expand(ctx["fills"][name], ctx)
            if value not in DROP:
                if ctx["html"]:
                    value = re.sub(r" ?\((?:rules, )?§\d+\)", "", value)    # the play aid has no sections to point to
                out.append(md_html(value) if ctx["html"] else relink(value, CONNECTORS, ctx["stem"]))
            continue
        if name.startswith("example") and ctx["fills"].get("examples") != "keep":
            continue
        if name == "tactics":
            if ctx["tactics"]:
                render(children, ctx, out)
            continue
        ctx["defaults"].append(name)
        render(children, ctx, out)


def build(stem, src, used, tactics=False):
    """Build one core file for one connector. Returns (text, slots that kept their default)."""
    title, sections, fills = parse_connector(os.path.join(CONNECTORS, f"{stem}.md"))
    html = src.endswith(".html")
    ctx = {"sections": sections, "fills": fills, "used": used, "defaults": [], "level": 1, "stem": stem,
           "html": html, "tactics": tactics}
    note = (f"<!-- Generated by build.py from {src} and connectors/{stem}.md. "
            f"Don't edit this file: edit those and run `python3 build.py`. -->\n")
    out = [] if html else [note + "\n"]
    render(parse_slots(open(os.path.join(ROOT, src), encoding="utf-8").read()), ctx, out)
    if html:
        text = "".join(out)
        return text.replace("<html", note + "<html", 1), sorted(set(ctx["defaults"]))
    text = re.sub(r"\n{3,}", "\n\n", "".join(out))
    text = re.sub(r"(?m)^(> [^\n]*)\n\n(?=> )", r"\1\n", text)      # don't split blockquotes
    text = re.sub(r"(---\n\n)+---\n", "---\n", text)                # no doubled rules
    return text, sorted(set(ctx["defaults"]))


def unused_fills(stem, used):
    title, sections, fills = parse_connector(os.path.join(CONNECTORS, f"{stem}.md"))
    return sorted(set(fills) - used - {"examples"})


def print_pdf(html_path):
    """Print an HTML book to PDF with headless Chrome or Chromium, if one is installed."""
    import shutil, subprocess
    browser = next((b for b in ("google-chrome", "chromium", "chromium-browser") if shutil.which(b)), None)
    if not browser:
        print("  (no Chrome or Chromium found: skipping the PDF)")
        return
    pdf = html_path[:-5] + ".pdf"
    subprocess.run([browser, "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={pdf}", "--virtual-time-budget=5000", "file://" + os.path.abspath(html_path)],
                   check=True, capture_output=True)
    print(f"printed build/{os.path.basename(pdf)}")


def main(argv):
    check = "--check" in argv
    pdf = "--pdf" in argv
    tactics = "--tactics" in argv
    wanted = [a for a in argv if not a.startswith("--")]
    stems = wanted or sorted(f[:-3] for f in os.listdir(CONNECTORS) if f.endswith(".md") and f != "README.md")
    os.makedirs(OUT, exist_ok=True)
    stale = 0
    for stem in stems:
        used = set()
        jobs = [(src, pattern, False) for src, pattern in SOURCES]
        if tactics and not check:
            jobs.append(("bestiary.md", "bestiary-{}-tactics.md", True))   # the GM's copy, with Tactics lines
        for src, pattern, with_tactics in jobs:
            text, defaults = build(stem, src, used, with_tactics)
            name = pattern.format(stem)
            target = os.path.join(OUT, name)
            if check:
                current = open(target, encoding="utf-8").read() if os.path.exists(target) else ""
                if current != text:
                    stale += 1
                    print(f"OUT OF DATE: build/{name}")
                    sys.stdout.writelines(list(difflib.unified_diff(current.splitlines(True), text.splitlines(True),
                                                                     "built", "sources", n=1))[:40])
            else:
                with open(target, "w", encoding="utf-8") as f:
                    f.write(text)
                print(f"built build/{name}")
                if pdf and name.endswith(".html"):
                    print_pdf(target)
                elif pdf:
                    from print_book import print_book
                    if print_book(target):
                        print(f"printed build/{name[:-3]}.pdf")
            if defaults:
                print(f"  kept the core text for: {', '.join(defaults)}")
        unused = unused_fills(stem, used)
        if unused:
            print(f"  warning: fills that match no slot: {', '.join(unused)}")
    if check and stale:
        sys.exit(1)


if __name__ == "__main__":
    main(sys.argv[1:])
