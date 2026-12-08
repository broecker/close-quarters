#!/usr/bin/env python3
"""Build a stand-alone rulebook and bestiary per host game from the core files and a connector.

    python3 build.py            # build every connector into build/
    python3 build.py bx         # build one (connectors/bx.md)
    python3 build.py --check    # fail if any book in build/ is out of date
    python3 build.py --pdf      # also print every book to PDF (see print_book.py)
    python3 build.py --tactics  # also build a GM bestiary with the monsters' Tactics lines

How it works (BUILD.md has the full conventions):
- play-aid/play-aid.md is the source of the rules; rules.md walks through it, and
  bestiary.md has the monsters. All three mark replaceable text with
  <!-- slot:NAME -->default<!-- /slot -->.
- A connector fills a slot with a section whose heading matches the slot name
  ("## Which dice?" fills "which-dice"), or with an entry in its "## Fills" list
  ("- **attack-bonus:** text"). An entry of "—" drops the slot.
- "core-only" slots are always dropped; "only-<connector>" slots are kept only in
  that connector's books ("only-bx"); "example-*" slots are dropped unless the
  connector's Fills say "- **examples:** keep"; "tactics" slots are dropped unless
  you build with --tactics. Anything else keeps its default.
- Each core file (SOURCES) becomes one book per connector. Links between the core
  files point to the same game's books. The play aid is also laid out as HTML
  (aid.py), and printed with --pdf.
- Point-crawl Dungeons' player aid (pointcrawl/player-aid.md) has no connector: it's
  laid out once, to pointcrawl/player-aid.html, and printed with --pdf along with
  pointcrawl/pointcrawl.md.
"""
import difflib
import os
import re
import sys

import aid

ROOT = os.path.dirname(os.path.abspath(__file__))
SOURCES = [("rules.md", "close-quarters-{}.md"), ("bestiary.md", "bestiary-{}.md"),
           ("play-aid/play-aid.md", "play-aid-{}.md")]
AID = "play-aid/play-aid.md"
POINTCRAWL = [("pointcrawl/player-aid.md", "pointcrawl/player-aid.html"), ("pointcrawl/pointcrawl.md", None)]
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
                if ctx["aid"]:
                    value = re.sub(r" ?\((?:core )?(?:rules, )?§\d+\)", "", value)   # the play aid has no sections to point to
                out.append(relink(value, CONNECTORS, ctx["stem"]))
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
    ctx = {"sections": sections, "fills": fills, "used": used, "defaults": [], "level": 1, "stem": stem,
           "aid": src == AID, "tactics": tactics}
    note = (f"<!-- Generated by build.py from {src} and connectors/{stem}.md. "
            f"Don't edit this file: edit those and run `python3 build.py`. -->\n")
    out = [note + "\n"]
    render(parse_slots(open(os.path.join(ROOT, src), encoding="utf-8").read()), ctx, out)
    text = re.sub(r"\n{3,}", "\n\n", "".join(out))
    text = re.sub(r"(?m)^(> [^\n]*)\n\n(?=> )", r"\1\n", text)      # don't split blockquotes
    text = re.sub(r"(---\n\n)+---\n", "---\n", text)                # no doubled rules
    return text, sorted(set(ctx["defaults"]))


def unused_fills(stem, used):
    title, sections, fills = parse_connector(os.path.join(CONNECTORS, f"{stem}.md"))
    return sorted(set(fills) - used - {"examples"})


def write(target, text, check, stale):
    """Write a generated file, or with --check compare it. Returns True if it changed."""
    name = os.path.relpath(target, ROOT)
    current = open(target, encoding="utf-8").read() if os.path.exists(target) else ""
    if check:
        if current != text:
            stale.append(name)
            print(f"OUT OF DATE: {name}")
            sys.stdout.writelines(list(difflib.unified_diff(current.splitlines(True), text.splitlines(True),
                                                             "built", "sources", n=1))[:40])
        return False
    with open(target, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"built {name}")
    return True


def lay_out(md, target, check, stale, pdf):
    """An aid's Markdown -> HTML (aid.py); measure the columns and print it with --pdf."""
    write(target, aid.render(md), check, stale)
    if check:
        return
    if pdf:
        for problem in aid.check_fit(md) or []:
            print(f"  WARNING: {problem}")
        if aid.print_pdf(target):
            print(f"printed {os.path.relpath(target, ROOT)[:-5]}.pdf")
        else:
            print("  (no Chrome or Chromium found: skipping the PDF)")


def pointcrawl(check, stale, pdf):
    for src, out in POINTCRAWL:
        path = os.path.join(ROOT, src)
        if out:
            md = open(path, encoding="utf-8").read()
            md = "".join(n for n in parse_slots(md) if isinstance(n, str))      # drops core-only notes
            lay_out(md, os.path.join(ROOT, out), check, stale, pdf)
        elif pdf and not check:
            from print_book import print_book
            if print_book(path):
                print(f"printed {src[:-3]}.pdf")


def main(argv):
    check = "--check" in argv
    pdf = "--pdf" in argv
    tactics = "--tactics" in argv
    wanted = [a for a in argv if not a.startswith("--")]
    stems = [w for w in wanted if w != "pointcrawl"] if wanted else \
        sorted(f[:-3] for f in os.listdir(CONNECTORS) if f.endswith(".md") and f != "README.md")
    os.makedirs(OUT, exist_ok=True)
    stale = []
    for stem in stems:
        used = set()
        jobs = [(src, pattern, False) for src, pattern in SOURCES]
        if tactics and not check:
            jobs.append(("bestiary.md", "bestiary-{}-tactics.md", True))   # the GM's copy, with Tactics lines
        for src, pattern, with_tactics in jobs:
            text, defaults = build(stem, src, used, with_tactics)
            target = os.path.join(OUT, pattern.format(stem))
            write(target, text, check, stale)
            if src == AID:
                lay_out(text, target[:-3] + ".html", check, stale, pdf)
            elif pdf and not check:
                from print_book import print_book
                if print_book(target):
                    print(f"printed {os.path.relpath(target, ROOT)[:-3]}.pdf")
            if defaults:
                print(f"  kept the core text for: {', '.join(defaults)}")
        unused = unused_fills(stem, used)
        if unused:
            print(f"  warning: fills that match no slot: {', '.join(unused)}")
    if not wanted or "pointcrawl" in wanted:
        pointcrawl(check, stale, pdf)
    if check and stale:
        sys.exit(1)


if __name__ == "__main__":
    main(sys.argv[1:])
