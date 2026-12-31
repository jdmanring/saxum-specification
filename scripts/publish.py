#!/usr/bin/env python3
# SPDX-FileCopyrightText: James Manring
# SPDX-License-Identifier: MPL-2.0
"""Turn the reference document into a web page that needs nothing else, and a PDF.

    publish.py [OUT]         write the page, default build/saxum-<version>.html
    publish.py --pdf         write the page and build/saxum-<version>.pdf
    publish.py --selftest    check this script

The Markdown file stays the original. The page adds a table of contents, a link on
every reference, an address for every section and rule (`#9.1`, `#9.1-2`), a list
of everything that is required and not true yet, a list of what is not decided,
and an index of commands, files and services.

The PDF is the same page, printed by WeasyPrint. It adds a title page, page
numbers, and tags for a screen reader. Where WeasyPrint is not installed, Nix
fetches it and builds nothing.
"""
import collections
import html
import pathlib
import re
import shutil
import subprocess
import tempfile
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import docform  # noqa: E402
from docform import DEFAULT, VERSION, header_lines  # noqa: E402

HEADING = re.compile(r"^(#{2,6}) (?:(?:Appendix ([A-E]) - |([A-E]\.\d[\d.]*) |(\d+(?:\.\d+)*)\.? ))?(.*)")
STATE = re.compile(r"^\**(Not met|Not decided|Not chosen|Conformance)\b\**(?: \(([^)]*)\))?:?\s*")
# section -> the figure under its heading, and what it shows. The figure is a text file in
# figures/. It says nothing that its section does not say.
FIGURES = {
    "0.12": ("layers", "The layers of a running machine"),
    "5.2": ("start", "The start of a machine, and what happens when a step fails"),
    "18.6": ("rights", "The ways in which a person can change the system"),
    "19.7": ("update", "An update, and the way back"),
}


def cells(line):
    """The cells of one row of a table."""
    return [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", line)[1:-1]]


def begin(item):
    """The attribute that makes a numbered list go on from where another stopped."""
    n = re.search(r"\d+", item.group(2))
    return f' start="{n.group(0)}"' if n and n.group(0) != "1" else ""


class Page:
    """One web page, from the text. Each renderer below appends to self.out."""
    def __init__(self, text):
        self.text, self.lines = text, text.split("\n")
        self.start = next((n - 1 for n, _ in header_lines(text)), 0)
        self.retired = docform.retired(text)            # their place is Appendix D
        self.known = {m.group(2) or m.group(3) or m.group(4) for x in self.lines if (m := HEADING.match(x))} - {None}
        self.index = collections.defaultdict(list)
        self.open = {"met": [], "decided": []}
        self.sec, self.toc, self.out = "", [], []

    def inline(self, s, note=True):
        """Text to HTML: code, references, rule numbers and key words."""
        parts = re.split(r"(`[^`]*`|<https://[^>\s]+>|\[[^\]\[]+\]\(https://[^)\s]+\))", s)
        for k, p in enumerate(parts):
            if m := re.fullmatch(r"\[([^\]]+)\]\((https://[^)\s]+)\)", p):
                parts[k] = f'<a href="{html.escape(m[2])}">{html.escape(m[1], quote=False)}</a>'
                continue
            if p.startswith("<https://"):
                parts[k] = f'<a href="{html.escape(p[1:-1])}">{html.escape(p[1:-1])}</a>'
                continue
            if p.startswith("`") and p.endswith("`") and len(p) > 1:
                if note and self.sec and self.sec not in self.index[p[1:-1]]:
                    self.index[p[1:-1]].append(self.sec)
                parts[k] = f"<code>{html.escape(p[1:-1])}</code>"
                continue
            p = html.escape(p, quote=False)
            p = re.sub(r"§(\d+(?:\.\d+)*)", lambda m: f'<a href="#{m.group(1)}">§{m.group(1)}</a>'
                       if m.group(1) in self.known else m.group(0), p)
            p = re.sub(r"(?<![\w.])([A-E]\.\d+)\b", lambda m: f'<a href="#{m.group(1)}">{m.group(1)}</a>'
                       if m.group(1) in self.known else m.group(0), p)
            p = re.sub(r"\[(\d+(?:\.\d+)*-\d+)\]", lambda m: '<a class="id" href="#'
                       + ("D" if m.group(1) in self.retired else m.group(1)) + f'">{m.group(1)}</a>', p)
            p = docform.TERM.sub(r"<dfn>\1</dfn>", re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", p))
            parts[k] = re.sub(r"\b(MUST NOT|MUST|SHOULD NOT|SHOULD|MAY)\b", r"<b>\1</b>", p)
        return "".join(parts)

    def table(self, block):
        """A table, each wide one in a container of its own so that it scrolls."""
        head, body = cells(block[0]), [cells(x) for x in block[2:]]
        return ("<div class=scroll><table><thead><tr>"
                + "".join(f"<th scope=col>{self.inline(c)}</th>" for c in head)
                + "</tr></thead><tbody>"
                + "".join("<tr>" + "".join(f"<td>{self.inline(c)}</td>" for c in r) + "</tr>"
                          for r in body) + "</tbody></table></div>")

    def words(self, block, marker=""):
        """One paragraph or list item as the inside of an element, with its rule number."""
        body = " ".join(x.strip() for x in block)[len(marker.strip()):].strip()
        m = docform.RULE_ID.match(body)
        if m:
            return f' class=rule id="{m.group(1)}"', self.inline(body)
        return "", self.inline(body)

    def heading(self, i):
        """One heading. Its level is the number of marks, and its number and title are kept for the contents."""
        m = HEADING.match(self.lines[i])
        assert m, self.lines[i]
        depth, title = len(m.group(1)), m.group(5)
        sec = m.group(2) or m.group(3) or m.group(4)
        if sec:
            name = f"Appendix {sec}" if m.group(2) else sec
            self.sec = sec
            self.toc.append((depth, sec, name, title))
            self.out.append(f'<h{depth} id="{sec}"><a class=n href="#{sec}">{name}</a> '
                            f"{self.inline(title, note=False)}</h{depth}>")
        elif i < self.start:
            name = title.lower().replace(" ", "-")
            self.toc.append((2, name, "", title))
            self.out.append(f'<h2 class=front id="{name}">{title}</h2>')
        else:
            self.out.append(f"<h{depth}>{self.inline(title)}</h{depth}>")

    def body(self):
        """The body, walked from the first line to the last, one block at a time."""
        i, lines, out = 1, self.lines, self.out
        def run(start, mark):
            """The end of the lines from START that begin with MARK."""
            while start < len(lines) and lines[start].startswith(mark):
                start += 1
            return start
        while i < len(lines):
            line = lines[i]
            if not line.strip():
                i += 1
            elif line.startswith("```"):
                j = lines.index("```", i + 1)
                out.append("<pre>" + html.escape("\n".join(lines[i + 1:j])) + "</pre>")
                i = j + 1
            elif line.startswith("#"):
                self.heading(i)
                i += 1
            elif line.startswith("|"):
                j = run(i, "|")
                out.append(self.table(lines[i:j]))
                i = j
            elif line.startswith(">"):
                j = run(i, ">")
                out.append("<blockquote><p>" + self.inline(" ".join(x[2:] for x in lines[i:j])) + "</p></blockquote>")
                i = j
            elif docform.RULE_LABEL.match(line):
                out.append(f"<p class=rules>{self.inline(line.strip('*').rstrip(':'))}</p>")
                i += 1
            elif docform.ITEM.match(line):
                i = self.listing(i)
            else:
                i = self.paragraph(i)
        return "\n".join(out)

    def listing(self, i):
        """A list, with the lists inside its items."""
        lines, out = self.lines, self.out
        m = docform.ITEM.match(lines[i])
        assert m, lines[i]
        depth, tag = len(m.group(1)), "ul" if m.group(2) == "- " else "ol"
        out.append(f"<{tag}{begin(m)}>")
        while i < len(lines) and (n := docform.ITEM.match(lines[i])) and len(n.group(1)) >= min(depth, 1):
            a, i = i, i + 1
            while i < len(lines) and lines[i].startswith(" ") and not docform.ITEM.match(lines[i]):
                i += 1
            attr, text = self.words(lines[a:i], n.group(0))
            out.append(f"<li{attr}>{text}")
            if i < len(lines) and (n := docform.ITEM.match(lines[i])) and len(n.group(1)) > depth + 1:
                i = self.listing(i)
            out.append("</li>")
            if i < len(lines) and (n := docform.ITEM.match(lines[i])) and len(n.group(1)) < depth - 1:
                break
        out.append(f"</{tag}>")
        return i

    def paragraph(self, i):
        """One paragraph, from line I to the first blank line or the start of another block."""
        lines, out, a = self.lines, self.out, i
        i += 1
        while (i < len(lines) and lines[i].strip() and not lines[i].startswith(docform.NO_TEXT)
               and not docform.ITEM.match(lines[i])):
            i += 1
        whole = " ".join(lines[a:i])
        if m := re.match(r"(?:STATUS|DISPOSITION):? +(.*)", whole):
            kind = "off" if re.search(r"DEFERRED|VISION|OMITTED|NOT BUILT|UNRESOLVED", whole) else "on"
            out.append(f'<p class="status {kind}">{self.inline(m.group(1))}</p>')
            return i
        attr, text = self.words(lines[a:i])
        if state := STATE.match(whole):
            kind = state.group(1).lower()
            name = f"{self.sec}-{kind.split()[-1]}-{a}"
            attr = f' class="state {kind.replace(" ", "-")}" id="{name}"'
            text = f"<strong>{state.group(1).capitalize()}:</strong> " + self.inline(
                (f"({state.group(2)}) " if state.group(2) else "") + whole[state.end():])
            if kind in ("not met", "not decided"):
                more, k = [], i + 1
                while whole.endswith(":") and k < len(lines) and lines[k].strip():
                    if lines[k].startswith("- "):
                        more.append(lines[k][2:])
                    elif more:
                        more[-1] += " " + lines[k].strip()
                    k += 1
                self.open[kind.split()[-1]].append((self.sec, name, text + (
                    "<ul>" + "".join(f"<li>{self.inline(x)}</li>" for x in more) + "</ul>" if more else "")))
        out.append(f"<p{attr}>{text}</p>")
        return i

    def contents(self):
        """The table of contents, nested to the depth of its headings and leading to each one."""
        out, depth = [], 1
        for d, sec, name, title in self.toc:
            if d > 4:
                continue
            while depth < d:
                out.append("<ol>")
                depth += 1
            while depth > d:
                out.append("</ol>")
                depth -= 1
            out.append(f'<li><a href="#{sec}"><span>{name}</span> {html.escape(title)}</a></li>')
        return "".join(out + ["</ol>"] * (depth - 1))

    def lists(self):
        """The two lists at the end of the page: what is required and not true yet, and what is not decided."""
        out = []
        for key, name, title, lead in (
                ("met", "unmet", "What is required and not true yet",
                 "Collected from the sections, in their order. Each entry leads to its place."),
                ("decided", "undecided", "What is not decided", "Nothing may be built as if it were settled.")):
            out.append(f'<h2 id="{name}">{title}</h2><p>{lead}</p><dl>')
            out += [f'<dt><a href="#{at}">§{sec}</a></dt><dd>{re.sub("^<strong>.*?</strong> ", "", text)}</dd>'
                    for sec, at, text in self.open[key]]
            out.append("</dl>")
            self.toc.append((2, name, "", title))
        out.append('<h2 id="index">Index of commands, files, and services</h2><ul class=index>')
        out += [f"<li><code>{html.escape(t)}</code> "
                + ", ".join(f'<a href="#{s}">{s}</a>' for s in secs) + "</li>"
                for t, secs in sorted(self.index.items(), key=lambda x: x[0].lower().lstrip("/.<~"))]
        out.append("</ul>")
        self.toc.append((2, "index", "", "Index of commands, files, and services"))
        return "\n".join(out)


STYLE = """
:root{--ink:#1c2024;--soft:#5b6470;--line:#d9dee4;--page:#fff;--side:#f6f7f9;--link:#0b5cad;
--warn:#8a4b00;--warnbg:#fff6e6;--open:#5a3d9a;--openbg:#f5f1fd;--code:#f1f3f5}
@media(prefers-color-scheme:dark){:root{--ink:#e2e6ea;--soft:#a0a9b4;--line:#353c45;--page:#15181c;
--side:#1b1f24;--link:#7db7f5;--warn:#f0b866;--warnbg:#2b2316;--open:#c2aef5;--openbg:#241f33;--code:#22272d}}
*{box-sizing:border-box}
html{scroll-padding-top:1rem}
body{margin:0;color:var(--ink);background:var(--page);font:1rem/1.6 system-ui,"Noto Sans",sans-serif}
figure{margin:1.2rem 0;overflow-x:auto}figure svg{max-width:100%;height:auto}figcaption{font-size:.88rem;color:var(--soft);margin-top:.4rem}
a{color:var(--link);text-decoration-thickness:1px;text-underline-offset:.15em}
a:focus-visible,summary:focus-visible{outline:2px solid var(--link);outline-offset:2px}
.skip{position:absolute;left:-99rem}.skip:focus{left:1rem;top:1rem;background:var(--page);padding:.5rem}
nav{background:var(--side);border-right:1px solid var(--line);padding:1.5rem 1rem 3rem;font-size:.875rem;line-height:1.4}
nav ol{list-style:none;margin:0;padding:0 0 0 .75rem}nav>details>ol{padding:0}
nav li{margin:.3rem 0}nav a{color:inherit;text-decoration:none}nav a:hover{text-decoration:underline}
nav span{color:var(--soft);font-variant-numeric:tabular-nums}
nav>details>ol>li{margin-top:.7rem;font-weight:600}nav summary{font-weight:600;cursor:pointer}
main{padding:2rem 1.25rem 6rem;max-width:52rem;margin:0 auto;min-width:0}
@media(min-width:64rem){body{display:grid;grid-template-columns:21rem minmax(0,1fr)}
nav{position:sticky;top:0;height:100vh;overflow:auto}}
h1{font-size:2.1rem;line-height:1.15;margin:0 0 .4rem}
h2{font-size:1.6rem;line-height:1.25;margin:4rem 0 1rem;padding-top:1.2rem;border-top:1px solid var(--line)}
h3,h2.front{font-size:1.25rem;line-height:1.3;margin:2.6rem 0 .8rem;border:0;padding:0}h4{font-size:1.08rem;margin:2rem 0 .6rem}
h5,h6{font-size:1rem;margin:1.6rem 0 .5rem}
h2 .n,h3 .n,h4 .n,h5 .n{color:var(--soft);text-decoration:none;font-weight:500;margin-right:.3em}
p,ul,ol,dl{margin:.7rem 0}ul,ol{padding-left:1.4rem}li{margin:.35rem 0}
.rules{font-weight:600;margin:1.2rem 0 .3rem}
.rule .id{font:500 .78rem/1 ui-monospace,monospace;color:var(--soft);text-decoration:none;margin-right:.35em}
.rule:target,h2:target,h3:target,h4:target,h5:target{background:var(--openbg)}
b{font-weight:650}
code,pre{font-family:ui-monospace,"Noto Sans Mono",monospace;font-size:.88em}
code{background:var(--code);border-radius:3px;padding:.08em .3em;overflow-wrap:anywhere}
pre{background:var(--code);border-radius:4px;padding:.9rem 1rem;overflow:auto;line-height:1.5}
blockquote{margin:.8rem 0;padding:0 0 0 1rem}
.scroll{overflow-x:auto;margin:1rem 0}
table{border-collapse:collapse;width:100%;font-size:.93rem;line-height:1.45}
th,td{text-align:left;vertical-align:top;padding:.45rem .9rem .45rem 0;border-bottom:1px solid var(--line)}
thead th{border-bottom:2px solid var(--line)}tbody th{font-weight:600;width:30%}
.terms{margin:1rem 0}
.status{display:inline-block;margin:.2rem 0 .8rem;padding:.15rem .6rem;border:1px solid var(--line);
border-radius:3px;font-size:.85rem;color:var(--soft)}.status.off{color:var(--warn);border-color:currentColor}
.state{padding:.6rem .9rem;border-radius:4px;background:var(--side)}
.not-met{background:var(--warnbg)}.not-met strong{color:var(--warn)}
.not-decided{background:var(--openbg)}.not-decided strong{color:var(--open)}
dt{font-weight:600;margin-top:1rem}dd{margin:.2rem 0 0}
.index{columns:2 18rem;list-style:none;padding:0;font-size:.9rem}.index li{break-inside:avoid}
.lead{color:var(--soft);margin:0 0 2rem}
.cover{display:none}
@page{size:A4;margin:24mm 20mm 20mm;@top-left{content:string(part);font:8pt "Noto Sans",sans-serif;color:#555}
@top-right{content:"Saxum system reference @VERSION@";font:8pt "Noto Sans",sans-serif;color:#555}
@bottom-right{content:counter(page);font:8pt "Noto Sans",sans-serif;color:#555}}
@page:first{@top-left{content:none}@top-right{content:none}@bottom-right{content:none}}
@media print{:root{--ink:#000;--soft:#444;--line:#bbb;--page:#fff;--side:#f4f4f4;--link:#000;--code:#f2f2f2}
body{display:block;font-size:9.5pt;line-height:1.45}table{font-size:9.2pt}th,td{padding:1.3mm 4mm 1.3mm 0}code,pre{font-size:8.6pt}.skip{display:none}
.cover{display:block;break-after:page;padding-top:75mm}.cover h1{font-size:30pt;margin:0 0 4mm}
.cover p{font-size:12pt;margin:0 0 2mm;color:var(--soft)}
nav{position:static;height:auto;border:0;background:none;padding:0;font-size:9pt}nav summary{font-size:18pt;margin-bottom:5mm}
nav li{margin:.12rem 0;break-inside:avoid}nav a::after{content:leader(" . ") target-counter(attr(href),page);font-weight:400}
main{max-width:none;padding:0}main>h1,main>.lead{display:none}
h2{border:0;padding-top:0;string-set:part content()}h2[id]{break-before:page;margin-top:0}
h2.front[id]{break-before:auto;margin-top:2.5rem}
h2,h3,h4,h5,.rules,thead{break-after:avoid}thead{display:table-header-group}
p,li{orphans:2;widows:2}tr,.state,figure{break-inside:avoid}.scroll,pre{overflow:visible}pre{white-space:pre-wrap}
a{text-decoration:none}}
"""


def tool(name, package):
    """The program NAME. Where it is not installed, Nix fetches it and builds nothing."""
    here = shutil.which(name)
    if here:
        return here
    if not shutil.which("nix"):
        raise SystemExit(f"publish: {name} is missing. Install {package.split('.')[-1]}")
    print(f"publish: {name} is not installed, so Nix fetches {package}", file=sys.stderr)
    got = subprocess.run(["nix", "build", "--max-jobs", "0", "--no-link", "--print-out-paths",
                          "nixpkgs#" + package], capture_output=True, text=True)
    if got.returncode:
        raise SystemExit(f"publish: Nix could not fetch {package}. Install it yourself:\n{got.stderr}")
    return got.stdout.split()[0] + "/bin/" + name


def with_figures(body, where):
    """BODY with the figures of the directory WHERE, each under the heading of its section."""
    for n, (sec, (name, title)) in enumerate(FIGURES.items(), 1):
        ran = subprocess.run([tool("dot", "graphviz"), "-Tsvg", "-Nfontname=Noto Sans", "-Efontname=Noto Sans",
                              "-Nfontsize=11", "-Efontsize=10", str(where / f"{name}.dot")],
                             capture_output=True, text=True)
        if ran.returncode:
            raise SystemExit(f"publish: figure {name} failed:\n{ran.stderr}")
        svg = ran.stdout[ran.stdout.index("<svg"):]
        svg = re.sub(r"<title>.*?</title>|<!--.*?-->|<polygon fill=\"white\"[^>]*/>", "", svg, flags=re.S)
        svg = re.sub(r' (?:id|class)="[^"]*"', "", svg).replace("black", "currentColor")
        svg = svg.replace("<text ", '<text fill="currentColor" ')
        svg = svg.replace("<svg ", f'<svg role="img" aria-label="{title}. The text of the section says the same." ', 1)
        body, found = re.subn(rf'(<h(\d) id="{re.escape(sec)}">.*?</h\2>)',
                              lambda m, n=n, svg=svg, title=title:
                              f"{m.group(1)}\n<figure>{svg}<figcaption>Figure {n}. {title}</figcaption></figure>",
                              body, count=1)
        if not found:
            raise SystemExit(f"publish: figure {name} belongs to §{sec}, which is not there")
    return body


def page(text, figures=None):
    """The whole page as one string: the head, the stylesheet, and the body in order."""
    p = Page(text)
    body = p.body()
    if figures:
        body = with_figures(body, figures)
    more = p.lists()
    count = sum(1 for r in docform.rules(text))
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Saxum System Reference {VERSION}</title>
<style>{STYLE.replace("@VERSION@", VERSION)}</style>
</head>
<body>
<a class="skip" href="#text">Skip to the text</a>
<div class="cover"><h1>Saxum system reference</h1><p>Version {VERSION}</p>
<p>{count} numbered rules for Saxum Linux</p></div>
<nav aria-label="Contents"><details open><summary>Contents</summary>{p.contents()}</details></nav>
<script>if (innerWidth < 1024) document.querySelector("nav details").open = false</script>
<main id="text">
<h1>Saxum System Reference</h1>
<p class="lead">Version {VERSION}. {count} numbered rules. Made from <code>{DEFAULT}</code>, which is the original.</p>
{body}
{more}
</main>
</body>
</html>
""", p


def faults(text, out, p):
    """What is wrong with the page: a link to nowhere, an address used twice, text that is gone."""
    ids = re.findall(r'\bid="([^"]+)"', out)
    bad = [f"address used twice: {x}" for x, n in collections.Counter(ids).items() if n > 1]
    bad += [f"link to nowhere: {x}" for x in sorted(set(re.findall(r'href="#([^"]+)"', out)) - set(ids))]
    bad += [f"§{x} is not there" for x in sorted(set(re.findall(r"§(\d+(?:\.\d+)*)", text)) - set(ids))]
    bad += [f"Appendix {x} is not there" for x in sorted(set(re.findall(r"\bAppendix ([A-Z])\b", text))
                                                         - set(re.findall(r"(?m)^## Appendix ([A-Z])\b", text)))]
    main = out.partition('<main id="text">')[2].partition('<h2 id="unmet">')[0]
    shown = collections.Counter(re.findall(r"\w+", html.unescape(re.sub(r"<[^>]+>", " ", main)).lower()))
    # The address behind words is not shown. It has to be there as a link.
    text, links = re.sub(r"\]\(https://[^)\s]+\)", "]", text), re.findall(r"\]\((https://[^)\s]+)\)", text)
    bad += [f"no link to {x}" for x in links if f'<a href="{html.escape(x)}">' not in main]
    # A browser counts the items of a numbered list itself, and the language of an example is not shown.
    want = re.sub(r"(?m)^ *\d+\. |^```\w+$", "", text.partition("\n")[2])
    want = collections.Counter(re.findall(r"\w+", want.lower()))
    for word in ("status", "disposition", "appendix"):
        want.pop(word, None)
    lost = {w: n - shown[w] for w, n in want.items() if shown[w] < n}
    if lost:
        bad.append(f"words that did not arrive: {lost}")
    return bad


# THE ROADMAP'S STAGE 4 STATES NUMBERS ABOUT THE PAGE THIS PROGRAM MAKES: how many tables it has, how many
# header cells, how many figures, how many heading levels, and its lowest contrast. Nothing compared them, so
# a page that grew a table made the paragraph wrong in silence, which is exactly how the register's four
# counts went stale before docform.py was taught to read them.
COUNTED = {w: n for n, w in enumerate("zero one two three four five six seven eight nine ten".split())}


def ratio(a, b):
    """The contrast between two colors, as WCAG defines it. A three-digit hex is doubled first."""
    def lum(c):
        """The relative luminance of a color by the WCAG formula, from its hex digits."""
        c = c.lstrip("#")
        c = "".join(x * 2 for x in c) if len(c) == 3 else c
        v = [int(c[i:i + 2], 16) / 255 for i in (0, 2, 4)]
        v = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in v]
        return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]
    hi, lo = sorted((lum(a), lum(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def shape(out):
    """-> findings. What the page must be, whatever any page about it says.

    These hold on every page this program makes, so they are judged before ROADMAP.md is opened: a check that
    returned early because a file was absent would report a broken page as clean.
    """
    css = out.split("</style>")[0]
    tables = re.findall(r"<table\b.*?</table>", out, re.S)
    levels = sorted({int(x) for x in re.findall(r"<h([1-6])[ >]", out)})
    bad = [f"the headings skip a level, at {b}: {a} then {b}" for a, b in zip(levels, levels[1:]) if b > a + 1]
    for t in tables:
        row = re.search(r"<tr\b.*?</tr>", t, re.S)
        if not row or "<th" not in row.group():
            bad.append("a table's first row is not a header row")
    bad += [f"an image has no text: {m[:50]}" for m in re.findall(r"<img\b[^>]*>", out) if "alt=" not in m]
    bad += [f"an empty link: {m[:50]}" for m in re.findall(r"<a\b[^>]*>\s*</a>", out)]
    # A LINK SKIPS TO THE TEXT BEFORE ANYTHING ELSE and shows itself when it has the focus, and every wide
    # element sits in a container of its own that scrolls. Both are what a keyboard or a hand-width screen
    # meets first, and both were prose that nothing read.
    top = out.partition("<body>")[2].lstrip()
    if not re.match(r"<a class=[\"']?skip", top):
        bad.append("the first element of the body is not the link that skips to the text")
    elif 'href="#text"' not in top.partition(">")[0]:
        bad.append("the first link in the body does not lead to the text")
    elif 'id="text"' not in out:
        bad.append("the skip link leads to an id the page does not have")
    if not re.search(r"\.skip:focus\{[^}]*(?<!-)left:\s*[^-]", css):
        bad.append("the skip link has no focus rule that brings it into view")
    scroll = re.compile(r"<div class=[\"']?scroll[\"']?>\s*$")
    bad += [f"a table is not in a container of its own that scrolls, at {i}"
            for i in (m.start() for m in re.finditer(r"<table\b", out)) if not scroll.search(out[:i][-60:])]
    # A code block and a drawing carry their own overflow on screen; in print they must not, and that is the
    # one place the rule is allowed to say otherwise.
    bad += narrow(css)
    on_screen = css.partition("@media print")[0]
    bad += [f"a {sel} element has no rule of its own that scrolls" for sel in ("pre", "figure")
            if not re.search(r"(?<![\w.-])%s\{[^}]*overflow" % sel, on_screen)]
    return bad


def narrow(css):
    """-> findings. The page holds at the width of a hand, so far as a stylesheet can say.

    THE TELEPHONE TRIAL IS A PERSON'S, and no program here replaces it: nobody has opened this page at the width of
    a hand and read it. What a program can see is the class of defect that makes that reading impossible, which is
    a width fitted to a desktop. A layout that only narrows because its container is allowed to shrink holds; a
    width in pixels does not, and it is invisible until somebody opens the page on a telephone.
    """
    bad = []
    for rule in re.finditer(r"([^{}]+)\{([^{}]*)\}", css):
        selector = rule.group(1).strip().rsplit(chr(10), 1)[-1].strip()
        for value in re.findall(r"(?:^|;)\s*(?:min-)?width:\s*([\d.]+)(px|pt|rem|em|cm|in)", rule.group(2)):
            amount, unit = float(value[0]), value[1]
            rem = {"px": amount / 16, "pt": amount / 12, "rem": amount, "em": amount,
                   "cm": amount / 0.423, "in": amount * 6.25}[unit]
            if rem > 24:
                bad.append("the rule for %s fits its width at %s%s, which no hand-width screen can show"
                           % (selector or "the page", value[0], unit))
    # The two-column layout is the only thing that cannot narrow, so it must be the one that a media query adds.
    if re.search(r"(?<![\w.-])body\{[^{}]*grid-template-columns", css.split("@media")[0]):
        bad.append("the two-column layout is declared outside a media query, so a narrow screen gets it too")
    return bad


def claims(out, root):
    """-> findings. What ROADMAP.md states about this page is true of the page just made."""
    bad = shape(out)
    page_file = root / "ROADMAP.md"
    if not page_file.exists():
        return bad
    said = re.sub(r"\s+", " ", page_file.read_text(encoding="utf-8"))
    tables = re.findall(r"<table\b.*?</table>", out, re.S)
    heads = sum(len(re.findall(r"<th\b", t)) for t in tables)
    levels = sorted({int(x) for x in re.findall(r"<h([1-6])[ >]", out)})
    for what, n, pattern in (
            ("tables", len(tables), r"All (\d+) tables carry a header row"),
            ("header cells", heads, r"all (\d+) header cells say whether"),
            ("figures", len(re.findall(r"<figure\b", out)), r"The (\w+) figures each carry a caption"),
            ("heading levels", len(levels), r"Its headings use (\w+) levels")):
        found = re.search(pattern, said)
        if not found:
            bad.append(f"ROADMAP states no count of the {what}")
            continue
        want = int(found.group(1)) if found.group(1).isdigit() else COUNTED.get(found.group(1), -1)
        if want != n:
            bad.append(f"ROADMAP says {found.group(1)} {what}, and the page has {n}")
    # EACH CONTRAST NUMBER IS NAMED BY ITS TWO COLOURS, so it can be recomputed instead of believed. Both
    # are read from the light palette, which is the one that holds them.
    css = out.split("</style>")[0]
    i = css.index(":root{")
    palette = dict(re.findall(r"(--[\w-]+):(#[0-9a-fA-F]{3,6})", css[i:css.index("}", i)]))

    def pair(n, tok_a, tok_b):
        """-> findings. A contrast ratio that ROADMAP states for two colors is the one the page makes."""
        a, b = palette.get(tok_a), palette.get(tok_b)
        if not a or not b:
            return [f"ROADMAP compares {tok_a} with {tok_b}, and one is no color of the page"]
        if abs(ratio(a, b) - n) > 0.005:
            return [f"ROADMAP says {n} to 1 for {tok_a} on {tok_b}, and the page makes {ratio(a, b):.2f}"]
        return []

    lowest = re.search(r"The lowest is ([\d.]+) to 1, at `(--[\w-]+)` on `(--[\w-]+)`", said)
    if not lowest:
        bad.append("ROADMAP names no lowest contrast pair by its two colors")
    else:
        bad += pair(float(lowest.group(1)), lowest.group(2), lowest.group(3))
    # The pair the page never puts together is stated too, so a reader who recomputes it finds the same number.
    never = re.search(r"such as `(--[\w-]+)` on `(--[\w-]+)` at ([\d.]+) to 1", said)
    if never:
        bad += pair(float(never.group(3)), never.group(1), never.group(2))
    return bad


def selftest():
    assert cells("| a | `b \\| c` | |") == ["a", "`b | c`", ""]
    doc = ("# Title\n\n## Scope\n\nWhat it covers.\n\n## 0. Kernel\n\nSTATUS: REQUIRED\n\nSee §0 and the end.\n\n**Rules:**\n\n"
           "- [0-1] a `thing` MUST be, as [0-1] says:\n  - one\n    more\n  - two\n- **last**: x\n\nNot met: it is not.\n\n"
           "| a | b |\n|---|---|\n| c | d |\n\n```text\n| no | <table>\n```\n\n### Not numbered\n\nEnd.\n")
    out, p = page(doc)
    assert not faults(doc, out, p), faults(doc, out, p)
    assert 'id="0-1"' in out and '<a href="#0">§0</a>' in out
    for lost in ("§9", "§0.1", "Appendix F"):
        wrong = doc.replace("What it covers", f"See {lost}")
        assert faults(wrong, *page(wrong)) == [f"{lost} is not there"], faults(wrong, *page(wrong))
    assert "<th scope=col>a</th>" in out and "<td>d</td>" in out
    assert p.inline("at <https://a.b/C.1-2>, <x>") == 'at <a href="https://a.b/C.1-2">https://a.b/C.1-2</a>, &lt;x&gt;'
    assert p.inline("see [the law, 1](https://a.b/C?d=1&e=2) and [0-1]") == (
        'see <a href="https://a.b/C?d=1&amp;e=2">the law, 1</a> and <a class="id" href="#0-1">0-1</a>')
    linked = doc.replace("What it covers.", "What [it covers](https://a.b/lost).")
    assert not faults(linked, *page(linked))
    assert faults(linked, page(linked)[0].replace("https://a.b/lost", "https://a.b/"), page(linked)[1]) == ["no link to https://a.b/lost"]
    assert out.count("it is not.") == 2                       # in its place, and in the list
    assert faults(doc, out.replace("What it covers.", "What it."), p)
    assert "<pre>| no | &lt;table&gt;</pre>" in out and "<strong>last</strong>" in out
    assert out.count("<ul>") == 2 and re.search(r"says:\n<ul>\n<li>one more\n</li>\n<li>two\n</li>\n</ul>\n</li>\n<li>", out), out
    front, _ = page("# Title\n\n## Version\n\nOne.\n\n## Scope\n\nTwo.\n\n## 0. Kernel\n\nThree.\n")
    level = [int(x) for x in re.findall(r"<h(\d)", front.split("<main")[1])]
    assert level[0] == 1 and all(b <= a + 1 for a, b in zip(level, level[1:])), level
    head = "".join(f'<h3 id="{s}">x</h3>' for s in FIGURES)
    drawn = with_figures(head, pathlib.Path(__file__).resolve().parent.parent / "figures")
    assert drawn.count("<svg") == len(FIGURES) and " id=\"node" not in drawn
    try:
        with_figures(head.replace('id="5.2"', ""), pathlib.Path(__file__).resolve().parent.parent / "figures")
        raise AssertionError("a figure without its section was accepted")
    except SystemExit:
        pass
    # The roadmap's claims about the page are the page's, or one of the two is wrong.
    with tempfile.TemporaryDirectory() as td:
        room = pathlib.Path(td)
        said = ("All 1 tables carry a header row, and all 2 header cells say whether they head a "
                "column. The zero figures each carry a caption. Its headings use three levels. "
                "The lowest is 16.39 to 1, at `--ink` on `--page`.")
        (room / "ROADMAP.md").write_text(said, encoding="utf-8")
        assert claims(out, room) == [], claims(out, room)
        for plant, with_this, wanted in (
                ("all 2 header cells", "all 3 header cells", "the page has 2"),
                ("The zero figures", "The two figures", "the page has 0"),
                ("Its headings use three levels", "Its headings use four levels", "the page has 3"),
                ("16.39 to 1", "17.39 to 1", "the page makes")):
            (room / "ROADMAP.md").write_text(said.replace(plant, with_this), encoding="utf-8")
            assert wanted in " ".join(claims(out, room)), (plant, claims(out, room))
        (room / "ROADMAP.md").write_text(said.replace("at `--ink` on `--page`", ""), encoding="utf-8")
        assert "names no lowest contrast pair" in " ".join(claims(out, room)), claims(out, room)
        (room / "ROADMAP.md").write_text("", encoding="utf-8")
        assert "no count of the tables" in " ".join(claims(out, room)), claims(out, room)
    # The skip link and the scroll containers, each broken where the page carries it. A check that reads a
    # shape the page does not use passes on the day it is written and says nothing afterward.
    link = '<a class="skip" href="#text">Skip to the text</a>'
    assert link in out, "the skip link is not where this arm expects it"
    for broken, wanted in (
            (out.replace(link, ""), "is not the link that skips"),
            (out.replace('href="#text">Skip', 'href="#nowhere">Skip'), "does not lead to the text"),
            (re.sub(r"\.skip:focus\{[^}]*\}", "", out), "no focus rule"),
            (re.sub(r"<div class=\"?scroll\"?>\s*", "", out), "is not in a container of its own"),
            (re.sub(r"pre\{[^}]*overflow[^}]*\}", "", out), "a pre element has no rule"),
            (re.sub(r"figure\{[^}]*overflow[^}]*\}", "", out), "a figure element has no rule")):
        assert broken != out, "the arm planted nothing at all: " + wanted
        assert wanted in " ".join(claims(broken, room)), (wanted, claims(broken, room))
    # The book is a separate artifact and nothing else reads it, so its page numbers and its contents are
    # judged here or nowhere.
    book = ["Saxum system reference\n1260 numbered rules",
            "2\n0 Kernel . . . . . 3\n0.1 Purpose . . . . . 3",
            "3\n0 Kernel\n0.1 Purpose\nprose"]
    assert print_findings(book) == [], print_findings(book)
    for broken, wanted in (
            ([book[0], "0 Kernel . . . . . 3", book[2]], "page 2 carries no page number"),
            ([book[0], book[1], "4\n0 Kernel\n0.1 Purpose\nprose"], "page 3 is numbered 4"),
            ([book[0], book[1], "3\n0 Kernel\nprose about scheduling"], "no heading there begins with it"),
            ([book[0], "2\n0 Kernel . . . . . 9", book[2]], "names page 9"),
            ([book[0], "", book[2]], "page 2 is blank"),
            (["cover", "2\nno leaders here", "3\nprose"], "no contents list")):
        got = " ".join(print_findings(broken))
        assert wanted in got, (wanted, print_findings(broken))
    # What the book says about itself, which no reader of the text ever meets.
    good_info = {"Title": "Saxum System Reference 0.14", "Tagged": "yes"}
    good_cat = "<< /Lang (en) /DisplayDocTitle true /MarkInfo << /Marked true >> >>"
    good_struct = "Document\n  Div\n    H2 (block)\n      Span (inline)\n"
    assert metadata_findings(good_info, good_cat, good_struct) == [], \
        metadata_findings(good_info, good_cat, good_struct)
    for info, cat, struct, wanted in (
            ({"Title": "", "Tagged": "yes"}, good_cat, good_struct, "carries no title"),
            ({"Title": "x", "Tagged": "no"}, good_cat, good_struct, "is not tagged"),
            (good_info, "<< /DisplayDocTitle true >>", good_struct, "declares no language"),
            (good_info, "<< /Lang (en) >>", good_struct, "does not ask a reader to show its title"),
            (good_info, good_cat, "Document\n  Div\n    P (block)\n", "no heading of the book is marked")):
        got = " ".join(metadata_findings(info, cat, struct))
        assert wanted in got, (wanted, metadata_findings(info, cat, struct))
    # The page must hold at the width of a hand. A width fitted to a desktop is what breaks that, and it is the
    # one part of the telephone trial a program can see.
    assert narrow(out.split("</style>")[0]) == [], narrow(out.split("</style>")[0])
    # Each arm names the number it planted. An earlier version accepted any finding at all, so it would have passed
    # while the check was firing for some other reason.
    for plant, with_this, number in (("max-width:52rem", "width:900px", "900px"),
                                     ("min-width:0", "min-width:60rem", "60rem")):
        broken = out.split("</style>")[0].replace(plant, with_this, 1)
        assert broken != out.split("</style>")[0], "the arm planted nothing: " + plant
        said = " ".join(narrow(broken))
        assert number in said and "no hand-width" in said, (plant, narrow(broken))
    print("publish: selftest passed")


def print_findings(pages):
    """-> findings. The book carries its own number on every page, and its contents names the page a part starts on.

    THE BOOK IS A SEPARATE ARTIFACT and nothing else reads it. A page number that is wrong, and a contents line
    that leads to a page without that part's heading, are both invisible on screen and both stop a printed copy
    being usable. The cover carries no number, because it is a title page.

    THE TEST IS A HEADING AND NOT A MENTION. A page of prose about a subject contains the words of its heading, so
    a substring test called the page after a part's start a page that carries it, and missed most one-page moves.
    The contents line is held instead to a line of that page beginning with the part's number and the first words
    of its title, with the running head dropped because it repeats the section's title on every page. Measured on
    this book: 207 of 207 entries found that way, and all 207 one-page moves caught, with no finding on the book
    as it is built.
    """
    if len(pages) < 3:
        return ["the book has %d pages, which is too few to hold the text" % len(pages)]
    bad, body = [], {}
    for i, p in enumerate(pages, 1):
        lines = [l.strip() for l in p.split("\n") if l.strip()]
        body[i] = lines[1:]
        if not lines:
            bad.append("page %d is blank" % i)
            continue
        if i == 1:
            continue
        found = [c for c in (lines[0], lines[-1]) if re.fullmatch(r"\d{1,3}", c)]
        if not found:
            bad.append("page %d carries no page number" % i)
        elif int(found[0]) != i:
            bad.append("page %d is numbered %s" % (i, found[0]))

    def starts_here(num, title, n):
        """True when the chapter under a number begins a page, by that number and the first words of its title."""
        words = [w for w in re.sub(r"[^a-z0-9 ]", " ", title.lower()).split() if w][:3]
        for line in body.get(n, ()):
            low = re.sub(r"[^a-z0-9. ]", " ", line.lower()).lstrip()
            if not (low.startswith(num + " ") or low.startswith(num + ". ")):
                continue
            if all(w in low for w in words):
                return True
        return False

    entry = re.compile(r"^\s*(\d+(?:\.\d+)*)\s+(\S.*?)\s*\.(?:\s*\.)+\s*(\d+)\s*$")
    seen = 0
    for p in pages[1:]:
        listed = False
        for line in p.split("\n"):
            m = entry.match(line)
            if not m:
                continue
            listed, seen = True, seen + 1
            at = int(m.group(3))
            title = m.group(2).split("  ")[0].strip()
            if at not in body:
                bad.append("the contents names page %d, and the book has %d pages" % (at, len(pages)))
            elif not starts_here(m.group(1), title, at):
                bad.append("the contents says %s starts on page %d, and no heading there begins with it"
                           % (m.group(1), at))
        if not listed:                      # the contents is the front matter, and it ends at the first page
            break                            # that lists nothing
    if not seen:
        bad.append("the book has no contents list, so no page number was checked against a part")
    return bad


def metadata_findings(info, catalog, struct):
    """-> findings. What the book says about itself to a reader who cannot see the page.

    THE THIRD PROMISE OF THIS PROGRAM IS TAGS FOR A SCREEN READER, and it is the one a reader of the Markdown
    never meets: the title page and the page numbers are visible, the tagging is not. A book with no title is
    announced by its file name, a book with no marked headings gives a reader nothing to move by, and a book that
    does not display its title shows the file name in the window instead.
    """
    bad = []
    title = info.get("Title", "").strip()
    if not title:
        bad.append("the book carries no title, so a reader announces its file name")
    if info.get("Tagged", "no").strip().lower() != "yes":
        bad.append("the book is not tagged, so a reader gets its text and no structure")
    if "/Lang" not in catalog:
        bad.append("the book declares no language, so a reader guesses how to pronounce it")
    if "/DisplayDocTitle" not in catalog:
        bad.append("the book does not ask a reader to show its title, so a window shows the file name")
    if not re.search(r"^\s+H[1-6] \(", struct, re.M):
        bad.append("no heading of the book is marked as a heading, so a reader cannot move by them")
    return bad


def book_metadata(path):
    """-> findings about the finished book. A tool that is not installed asked nothing, and says so."""
    if not shutil.which("pdfinfo"):
        return ["pdfinfo is not installed, so the book's description of itself was not read"]
    ran = subprocess.run(["pdfinfo", str(path)], capture_output=True, text=True)
    if ran.returncode:
        return ["pdfinfo could not read the book: %s" % " ".join(ran.stderr.split())[-200:]]
    info = dict(re.findall(r"^([A-Z][A-Za-z ]+):\s+(.+)$", ran.stdout, re.M))
    struct = subprocess.run(["pdfinfo", "-struct", str(path)], capture_output=True, text=True).stdout
    # THE CATALOG, WHERE THE LANGUAGE AND THE WINDOW TITLE LIVE. pdfinfo reports neither.
    catalog = ""
    if shutil.which("qpdf"):
        trailer = subprocess.run(["qpdf", "--show-object=trailer", str(path)],
                                 capture_output=True, text=True).stdout
        root = re.search(r"/Root (\d+) 0 R", trailer)
        if root:
            catalog = subprocess.run(["qpdf", "--show-object=%s" % root.group(1), str(path)],
                                     capture_output=True, text=True).stdout
    else:
        return metadata_findings(info, "", struct) + [
            "qpdf is not installed, so the book's language and window title were not read"]
    return metadata_findings(info, catalog, struct)


def printed(path):
    """-> findings from the PDF itself. A reader that is not installed asked nothing, and says so."""
    if not shutil.which("pdftotext"):
        return ["pdftotext is not installed, so the book's pages were not read"]
    ran = subprocess.run(["pdftotext", "-layout", str(path), "-"], capture_output=True, text=True)
    if ran.returncode:
        return ["pdftotext could not read the book: %s" % " ".join(ran.stderr.split())[-200:]]
    pages = ran.stdout.split("\f")
    if pages and not pages[-1].strip():
        pages = pages[:-1]
    return print_findings(pages) + book_metadata(path)


def pdf(source, to):
    """Print the page SOURCE as a PDF. WeasyPrint reports a style it cannot use and goes on, so
    only its errors count."""
    ran = subprocess.run([tool("weasyprint", "python3Packages.weasyprint"), "--pdf-variant", "pdf/ua-1",
                          str(source), str(to)], capture_output=True, text=True)
    errors = [x for x in ran.stderr.split("\n") if x.startswith("ERROR")]
    if ran.returncode or errors or not to.exists():
        print("publish: the PDF failed:\n" + ("\n".join(errors) or ran.stderr), file=sys.stderr)
        return 1
    print(f"{to}: written")
    bad = printed(to)
    if bad:
        print("\n".join("publish: " + x for x in bad), file=sys.stderr)
        return 1
    return 0


def main():
    unknown = [a for a in sys.argv[1:] if a.startswith("-") and a not in ("--selftest", "--pdf", "--help", "-h")]
    if unknown or len(sys.argv) > 2:
        print("usage: publish.py [OUT | --pdf | --selftest]\n"
              f"unrecognized argument: {(unknown or sys.argv[2:])[0]}", file=sys.stderr)
        return 2
    if "--help" in sys.argv or "-h" in sys.argv:
        print("usage: publish.py [OUT | --pdf | --selftest]\n"
              "\n"
              "  OUT         writes the web page to OUT\n"
              "  (no option) writes it to build/\n"
              "  --pdf       writes the book as a PDF beside it\n"
              "  --selftest  checks that the publisher still catches a planted fault")
        return 0
    if "--selftest" in sys.argv:
        return selftest()
    root = pathlib.Path(__file__).resolve().parent.parent
    text = (root / DEFAULT).read_text(encoding="utf-8")
    out, p = page(text, root / "figures")
    bad = faults(text, out, p) + claims(out, root)
    if bad:
        print("\n".join("publish: " + x for x in bad), file=sys.stderr)
        return 1
    to = pathlib.Path(sys.argv[1]) if sys.argv[1:] and sys.argv[1] != "--pdf" else root / "build" / f"saxum-{VERSION}.html"
    to.parent.mkdir(parents=True, exist_ok=True)
    to.write_text(out, encoding="utf-8")
    print(f"{to}: {len(p.toc)} headings, {len(p.index)} index entries, "
          f"{len(p.open['met'])} unmet, {len(p.open['decided'])} undecided")
    if "--pdf" in sys.argv:
        return pdf(to, to.with_suffix(".pdf"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
