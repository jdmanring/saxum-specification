#!/usr/bin/env python3
# SPDX-FileCopyrightText: James Manring
# SPDX-License-Identifier: MPL-2.0
"""The form of the reference document: rule numbers, examples, and the systemd list.

    docform.py               check the document
    docform.py --number      give every rule without a number the next free one
    docform.py --rules       print every rule with its number, one to a line
    docform.py --unmet       print what the system does not fulfill, with the rule
    docform.py --terms       write Appendix E, the list of terms, from the text
    docform.py --register    write rule_register.tsv, the list of rules, from the text
    docform.py --gate        print what the first release waits for, by cause
    docform.py --keys        print the gate rules that other gate rules wait on
    docform.py --selftest    check this script

A RULE is a list item or a paragraph that stands under **Rule:** or **Rules:**, or
that carries a BCP 14 key word. Every rule needs such a word. Its number is `[<section>-<n>]` at its start. The
front matter and the lettered appendices have none.

A TERM is marked where it is defined: `*term*` in a sentence, or `**term**:` at the
start of an item under a heading Terms. A "Not met" names its rules in
parentheses, or its section where it is about something without a number.

THE REGISTER has four columns that this script writes and two that people write,
`check` and `result`. Those two are kept when it is written again. A rule is
"met" only when its check is named and its result starts with "passed". On a
rule that is not marked "not met" a result is empty, starts with "passed", or
starts with "part". A commit hash that a result cites must be an ancestor of
the published history, unless the name of another project stands before it.

EVERY TABLE ROW has as many fields as the header of its table. A row with fewer loses a cell
where the page is rendered, and a row with more has its last one dropped, and neither shows in
the text a person reads here.

THE GATE, rule_gate.tsv, stands every rule the text marks not met in one cause,
the act that clears it. A cause is "gate" when the first release waits for the
rule and "deferred" when it can wait past it. A row cites the line of the
paragraph the cause was read from, so a reader can check it, and the claim of
the gate is that no rule is met without it. `--keys` prints those
gate rules that another gate rule names, which are the ones another rule
waits on.

WHAT THIS DOES NOT SEE. It cannot tell that a rule was changed so much that it
is another rule and needs a new number. A key word in a table row has no number
and is reported, because the row cannot be cited. A rule that waits on another
is counted only where the other number stands in its own text, so a debt told
in a paragraph is not seen.
"""
import json
import pathlib
import re
import subprocess
import sys
import tempfile

# The one place a new version is named. Every script takes it from here.
VERSION = "0.14"
DEFAULT = f"saxum_system_reference_v{VERSION}.md"

ROOT = pathlib.Path(__file__).resolve().parent.parent
PARTS = ROOT.parent / "saxum/docs/systemd-parts.json"       # in the implementation, beside this repository
PUBLISHED = ROOT.parent / "saxum-data/public"    # its cleaned history, which the register's commits name
IMPL = ROOT.parent / "saxum"                     # the implementation, whose files a check names
MD_HEADER = re.compile(r"^#{2,6} (\d+(?:\.\d+)*)\.? \S")     # "### 0.3 System truth model"
KEYWORD = re.compile(r"\b(?:MUST|SHALL|SHOULD|MAY|RECOMMENDED)\b")
RULE_ID = re.compile(r"\[(\d+(?:\.\d+)*-\d+)\]")
# A file that a check names. The folder has to be one of these, so a bare
# "parts/" or "etc/xdg" in prose is not read as a path.
CHECK_PATH = re.compile(r"\b((?:scripts|site|tests|docs|reference|reviews|figures)/"
                        r"[\w./-]+\.(?:nix|sh|py|md|json|tsv))")
# A file that a result CITES, which is a file and a line. The line is what makes it a citation
# rather than a mention: a result may name a file to say that it does not exist, and a check
# that refused those would refuse the sentences that record an absence.
CITED_PATH = re.compile(CHECK_PATH.pattern + r":\d+")
RULE_START = re.compile(r"^ *(?:- |\d+\. )?\[(\d+(?:\.\d+)*-\d+)\]", re.M)
RULE_LABEL = re.compile(r"^\*\*Rules?\b[^.]*:\*\*$")
# A range such as [1-2] to [1-5], which promises a rule for each number between them.
RANGE_IDS = re.compile(r"\[(\d+(?:\.\d+)*)-(\d+)\] to \[(\d+(?:\.\d+)*)-(\d+)\]")
# A bracket holding a section number and no rule number. It looks like a citation and is one,
# which is how a sweep that required the dash form missed it.
SECTION_ONLY = re.compile(r"\[(\d+(?:\.\d+)+)\]")
HEAD = re.compile(r"^#{1,6} ")
NO_TEXT = ("```", "#", "|", ">")              # code, a heading, a table, a quotation
ITEM = re.compile(r"^( *)(- |\d+\. )")
TERM_ITEM = re.compile(r"^- \*\*(.+?)\*\*: ")
UNMET = re.compile(r"^Not met(?: \(([^)]*)\))?:")
TERM = re.compile(r"(?<![\w/*])\*([A-Za-z][\w -]*)\*(?![\w/*])")
REGISTER = "rule_register.tsv"
COLUMNS = ["rule", "strength", "state", "check", "result", "text"]
COMPONENTS = re.compile(r"^#+ Components\n\n((?:- .*\n)+)", re.M)
NOT_A_RULE = re.compile(r"^(?:- )?(?:Not met|Not decided|Not chosen|STATUS|DISPOSITION)\b")


def header_lines(text):
    """[(line number from 1, number of the section)] for every heading with a number."""
    return [(i, m.group(1)) for i, line in enumerate(text.splitlines(), 1) if (m := MD_HEADER.match(line))]


def blocks(text):
    """[(section, first line, end line, marker, is a rule)], lines from 0, end excluded."""
    lines = text.split("\n")
    heads = {n - 1: s for n, s in header_lines(text)}
    out, sec, region, open_rule, i, code = [], "", None, None, 0, False
    while i < len(lines):
        line = lines[i]
        if line.startswith("```"):
            code = not code
        elif not code and HEAD.match(line):
            sec = heads.get(i) or ("" if line.startswith("## ") else sec)
            region = open_rule = None
        if code or not line.strip() or line.startswith(NO_TEXT) or not sec[:1].isdigit():
            i += 1
            continue
        if RULE_LABEL.match(line):
            region = "many" if line.startswith("**Rules") else "one"
            open_rule, i = None, i + 1
            continue
        item = ITEM.match(line)
        first, depth = i, len(item.group(1)) if item else -1
        hang = " " * len(item.group(0)) if item else ""
        i += 1
        while i < len(lines) and lines[i].strip() and not lines[i].startswith(NO_TEXT):
            here = ITEM.match(lines[i])
            if here and (item or here.group(2) == "- "):
                break
            if not lines[i].startswith(hang) or (not item and lines[i].startswith("  ")):
                break
            i += 1
        body = " ".join(x.strip() for x in lines[first:i])
        if NOT_A_RULE.match(body):
            region = open_rule = None
            out.append((sec, first, i, "", False))
            continue
        # An item under a rule that ends in a colon is a part of that rule.
        part = open_rule is not None and item is not None and depth >= open_rule
        rule = not part and (region is not None or bool(KEYWORD.search(body)))
        out.append((sec, first, i, item.group(0) if item else "", rule))
        if not part:
            open_rule = depth + 1 if rule and body.endswith(":") else None
        if region == "one" or (region == "many" and not item):
            region = None
        if region == "many":
            j = i
            while j < len(lines) and not lines[j].strip():
                j += 1
            if j == len(lines) or not ITEM.match(lines[j]):
                region = None
    return lines, out


def retired(text):
    """The numbers in the table of Appendix D."""
    tail = text.partition("\n## Appendix D ")[2]
    return set(re.findall(r"^\| (\d+(?:\.\d+)*-\d+)\b", tail, re.M))


def rules(text):
    """[(number or None, section, 1-based line, the rule in one line)]"""
    lines, found = blocks(text)
    out, more, last = [], False, 0
    for sec, a, b, marker, rule in found:
        body = " ".join(x.strip() for x in lines[a:b])[len(marker.strip()):].strip()
        more, last = more and bool(marker) and not any(HEAD.match(x) for x in lines[last:a]), b
        if more and not rule:                           # a list after the colon
            num, s, n, so_far = out[-1]
            out[-1] = (num, s, n, so_far + (" " if so_far.endswith(":") else "; ") + body)
        if rule:
            more = body.endswith(":")
            m = RULE_ID.match(body)
            out.append((m.group(1) if m else None, sec, a + 1,
                        body[m.end():].strip() if m else body))
    return out


def unmet(text):
    """[(its rules or its section, what is not met, line)]. "" where it names neither."""
    lines, found = blocks(text)
    out, more, last = [], False, 0
    for sec, a, b, marker, rule in found:
        body = " ".join(x.strip() for x in lines[a:b])
        m = UNMET.match(body)
        more, last = more and not any(HEAD.match(x) for x in lines[last:a]), b
        if rule:
            more = False
        elif m:
            out.append((m.group(1) or "", body[m.end():].strip(), a + 1))
            more = body.endswith(":")
        elif more and marker:                           # a list after the colon
            out[-1] = (out[-1][0], f"{out[-1][1]} {body}".strip(), out[-1][2])
        else:
            more = False
    return out


def named(where):
    """The rule numbers in the parentheses of a "Not met". `[1-2] to [1-5]` is four rules."""
    out = []
    for m in re.finditer(RULE_ID.pattern + r"(?: to " + RULE_ID.pattern + ")?", where):
        sec, _, n = m.group(1).rpartition("-")
        last = m.group(2).rpartition("-")[2] if m.group(2) else n
        out += [f"{sec}-{k}" for k in range(int(n), int(last) + 1)]
    return out


def unmet_findings(text):
    """Every "Not met" says what it is about, in a form that a script can read."""
    out, every = [], unmet(text)
    if not every:
        return ["UNMET     no \"Not met\" was found, so this check ASKED NOTHING"]
    sections = {s for _, s, _, _ in rules(text)}
    for where, _, line in every:
        if not where or re.sub(RULE_ID.pattern + r"|§\d+(?:\.\d+)*|, | to ", "", where):
            out.append(f"UNMET     {line}: a \"Not met\" that names no rule and no section: "
                       f"({where})")
        elif not named(where) and not any(s in sections for s in re.findall(r"§(\d+(?:\.\d+)*)", where)):
            # A section with rules can be named, and it sends the reader to all of them.
            # A section without one leaves them with nothing they can look up.
            out.append(f"UNMET     {line}: a \"Not met\" that names only a section with no rule: "
                       f"({where})")
    return out


def terms(text):
    """[(term, section, line)] in the order of the text."""
    out, sec, listed = [], "", False
    heads = {n: s for n, s in header_lines(text)}
    for n, line in enumerate(text.partition("\n## Appendix ")[0].split("\n"), 1):
        if HEAD.match(line):
            sec, listed = heads.get(n, sec), line.lstrip("# ") == "Terms"
        elif sec[:1].isdigit():
            listed = listed and line[:1] in ("", " ", "-")
            if not listed:
                out += [(m.group(1), sec, n) for m in TERM.finditer(re.sub(r"`[^`]*`", "", line))]
            elif m := TERM_ITEM.match(line):
                out.append((m.group(1), sec, n))
    return out


def term_table(text):
    """The table of Appendix E as the text demands it."""
    return "\n".join(["| term | defined in |", "|---|---|"]
                     + [f"| {t} | §{s} |" for t, s, _ in sorted(terms(text), key=lambda x: x[0].lower())])


def with_terms(text):
    """The text with the table of Appendix E written again."""
    head, mark, tail = text.partition("\n## Appendix E - Terms\n")
    return head + mark + re.sub(r"\| term \|.*?(?=\n\n|\n?\Z)", lambda m: term_table(text), tail,
                                count=1, flags=re.S) if mark else text


def term_findings(text):
    every, out = terms(text), []
    if not every:
        return ["TERMS     no marked term was found, so this check ASKED NOTHING"]
    first = {}
    for t, s, n in every:
        if t.lower() in first:
            out.append(f"TERMS     {n}: `{t}` is defined here and in §{first[t.lower()]}")
        first.setdefault(t.lower(), s)
    if term_table(text) not in text:
        out.append("TERMS     Appendix E is not the list that the text gives, run docform.py --terms")
    return out


def register(text, old=""):
    """The register as text. `check` and `result` come from OLD."""
    kept = {r[0]: r[3:5] for r in (x.split("\t") for x in old.split("\n")[1:]) if len(r) == 6}
    open_ = {n for where, _, _ in unmet(text) for n in named(where)}
    out = ["\t".join(COLUMNS)]
    for num, sec, _, body in rules(text):
        words = set(KEYWORD.findall(body))
        strength = ("MUST" if words & {"MUST", "SHALL"} else
                    "SHOULD" if words & {"SHOULD", "RECOMMENDED"} else "MAY")
        check, result = kept.get(num, ["", ""])
        # An empty state would read as "met", which is how two broken rules went unnoticed.
        # "not checked" is a claim that nobody has looked, so a row that carries a part
        # result says "checked in part" instead: the reading ran and did not settle it.
        state = ("not met" if num in open_ else
                 "met" if check and result.startswith("passed") else
                 "checked in part" if result.startswith("part") else "not checked")
        out.append("\t".join([num or sec + "-?", strength, state, check, result, body.replace("\t", " ")]))
    return "\n".join(out) + "\n"


def marked(result):
    """The word a result starts with: "passed" or "part", or a whole answer that is neither."""
    return m.group() if (m := re.match(r"\w+", result)) else ""


def register_findings(text, path, history=None):
    if not path.exists():
        return [f"REGISTER  {path.name} is not here, run docform.py --register"]
    old = path.read_text(encoding="utf-8")
    if register(text, old) != old:
        return [f"REGISTER  {path.name} is not the list that the text gives, run docform.py --register"]
    out = []
    rows = [x.split("\t") for x in old.split("\n")[1:] if len(x.split("\t")) == 6]
    for num, _, state, check, result, _ in rows:
        # A row with neither a way to look nor a reading is one nobody has started.
        # It reads as "not checked" beside nothing, which is how a sweep leaves a
        # rule behind while the register looks complete.
        if not check.strip() and not result.strip():
            out.append(f"REGISTER  [{num}] names no check and carries no result: "
                       f"say how it is looked at, or read it and say what you found")
        # A state that is not "not met" rests on its result, so a result that is not
        # "passed" or "part" leaves a reader unable to tell what it says.
        if state != "not met" and marked(result) not in ("", "passed", "part"):
            out.append(f"REGISTER  [{num}] is {state} on a result that begins \"{marked(result)}\": "
                       f"write it as passed, or as part of the reading")
        # A hash stands as a word of its own. Without the letter guard a word of a to f
        # letters, such as succeeded, reads as a commit and the row is refused.
        for m in re.finditer(r"(?<![0-9A-Za-z])([0-9a-f]{7,40})(?![0-9A-Za-z])", result):
            sha = m.group(1)
            # A commit of another project is named with that project before it (SixOS 26c564b4b).
            before = result[max(0, m.start() - 40):m.start()]
            if history is not None and not history(sha) and not re.search(r"\b(?:SixOS|ConsoleKit2)\b", before):
                out.append(f"REGISTER  [{num}] cites {sha}, which is no commit of the published history, "
                           f"and no other project brings a commit of its own")
    return out


def check_path_findings(root, impl=None):
    """Every file that a check names, and every file that a result cites with a line, is a file
    that exists, or nobody can follow it.

    A NAME IS SEARCHED FOR IN EVERY TREE THE PROJECT HAS, not in the caller's tree and the
    implementation only. The checker in the other repository hands its own tree here as `root`,
    and that tree holds links to the document, the register and the gate but no docs/, reviews/ or
    tests/ of its own: the checks about their CONTENT read the right bytes, while a cell naming a
    page of one of those three read as "in neither tree". Measured 2027-01-02 on two cells naming
    review pages that are present in this repository.

    So the tree ADDED is this one, where the document and the register live. The caller's tree
    stays searched, because a cell may legitimately name a file of that one, and a name that
    resolves in none of them is still reported. Moving the single root instead would have fixed
    the symptom and quietly stopped searching the caller's tree, which is not the same check."""
    impl = IMPL if impl is None else impl
    reg = root / REGISTER
    if not reg.exists() or not impl.exists():
        return []
    trees = (root, ROOT, impl)
    out = []
    for row in reg.read_text(encoding="utf-8").split("\n")[1:]:
        f = row.split("\t")
        if len(f) != 6:
            continue
        for name in CHECK_PATH.findall(f[3]):
            if not any((t / name).exists() for t in trees):
                out.append(f"CHECKPATH [{f[0]}] names {name}, which is in neither tree")
        for name in CITED_PATH.findall(f[4]):
            if not any((t / name).exists() for t in trees):
                out.append(f"CHECKPATH [{f[0]}] cites {name}, which is in neither tree")
    return out

def citation_findings(text):
    """Every rule number the text cites names a rule, or one that Appendix D retired.

    A citation nobody can look up is worse than none, because the reader trusts it. A range
    is read as its members: a promise of four rules may name three.
    """
    live = {num for num, *_ in rules(text) if num}
    gone = retired(text)
    at = {}
    for m in RULE_ID.finditer(text):
        at.setdefault(m.group(1), text.count("\n", 0, m.start()) + 1)
    for m in RANGE_IDS.finditer(text):
        # The ends are the second and the fourth groups: a section, a number, then both again.
        if m.group(1) != m.group(3):
            continue
        line = text.count("\n", 0, m.start()) + 1
        for k in range(int(m.group(2)), int(m.group(4)) + 1):
            at.setdefault(f"{m.group(1)}-{k}", line)
    for m in SECTION_ONLY.finditer(text):
        at.setdefault(m.group(1), text.count("\n", 0, m.start()) + 1)
    return [f"CITE      {line}: [{num}] is no rule of this text, and Appendix D does not list it"
            for num, line in sorted(at.items(), key=lambda kv: kv[1])
            if num not in live and num not in gone]


# rule_gate.tsv sorts every rule the text marks not met into the act that clears it.
# A cause of the first kind the release waits for; of the second it can wait past.
GATE_CAUSES = ("one machine built and started", "the first release, built twice and signed",
               "what only the maintainer's own machine shows", "a package or service this project "
               "writes and gets wrong", "the words of the text itself")
DEFERRED_CAUSES = ("a second machine, or a card the maintainer does not have",
                   "what another project decides or builds", "nothing started yet")
GATE_COLUMNS = ["rule", "scope", "cause", "where"]


def gate_findings(text, root):
    """Every rule the text marks not met stands in one act, and cites the line it was read from."""
    path = root / "rule_gate.tsv"
    if not path.exists():
        return ["GATE       rule_gate.tsv is not here, so no rule stands in an act"]
    rows = path.read_text(encoding="utf-8").split("\n")
    if rows[0].split("\t") != GATE_COLUMNS:
        return ["GATE       rule_gate.tsv must begin with " + " and ".join(GATE_COLUMNS)]
    reg = (root / REGISTER).read_text(encoding="utf-8").split("\n")[1:]
    every = [r for r in (x.split("\t") for x in reg) if len(r) == 6]
    known = {r[0] for r in every}
    open_ = {r[0] for r in every if r[2] == "not met"}
    # A "Not met (...)" list wraps past one line, so the rules come from the parser.
    named_at = {line: named(where) for where, _, line in unmet(text)}
    out, seen = [], set()
    for row in rows[1:]:
        if not row.strip():
            continue
        parts = row.split("\t")
        if len(parts) != 4:
            out.append(f"GATE       {parts[0]}: a row with {len(parts)} places, not 4")
            continue
        num, scope, cause, where = parts
        if num in seen:
            out.append(f"GATE       [{num}] stands in an act twice")
        seen.add(num)
        if num not in known:
            out.append(f"GATE       [{num}] is no rule of the register")
        elif num not in open_:
            out.append(f"GATE       [{num}] is not met, so it stands in no act: "
                       f"run docform.py --register")
        if cause not in GATE_CAUSES + DEFERRED_CAUSES:
            out.append(f"GATE       [{num}] waits for something that is not one of the eight: {cause}")
        elif scope != ("gate" if cause in GATE_CAUSES else "deferred"):
            out.append(f"GATE       [{num}] is {scope} where its cause is "
                       f"{'gate' if cause in GATE_CAUSES else 'deferred'}")
        if not where.isdigit() or num not in named_at.get(int(where), []):
            out.append(f"GATE       [{num}] says it was read at line {where}, which does not name it")
    for num in sorted(open_ - seen):
        out.append(f"GATE       [{num}] is not met and stands in no act")
    return out


def refresh_gate(root):
    """A rule that is no longer not met leaves the gate, and each line follows the text.

    The line is where the paragraph stands now, not where it stood when the act was
    read: an edit above it moves every paragraph below, and a citation that has to be
    corrected by hand is one nobody checks.
    """
    path, reg, doc = root / "rule_gate.tsv", root / REGISTER, root / DEFAULT
    if not path.exists() or not reg.exists() or not doc.exists():
        return
    open_ = {r[0] for r in (x.split("\t") for x in reg.read_text(encoding="utf-8").split("\n")[1:])
             if len(r) == 6 and r[2] == "not met"}
    at = {}
    for where, _, line in unmet(doc.read_text(encoding="utf-8")):
        for num in named(where):
            at.setdefault(num, line)
    keep = []
    for row in path.read_text(encoding="utf-8").split("\n")[1:]:
        if not row.strip():
            continue
        num, scope, cause, _ = row.split("\t")
        if num in open_ and num in at:
            keep.append("\t".join([num, scope, cause, str(at[num])]))
    path.write_text("\t".join(GATE_COLUMNS) + "\n" + "".join(r + "\n" for r in keep), encoding="utf-8")


def gate_report(root):
    """What the release waits for, and what can wait past it, by act."""
    gate = {}
    for row in (root / "rule_gate.tsv").read_text(encoding="utf-8").split("\n")[1:]:
        if row.strip():
            num, scope, cause, where = row.split("\t")
            gate[num] = (scope, cause, where)
    reg = (root / REGISTER).read_text(encoding="utf-8").split("\n")[1:]
    left = {r[0]: r[2] for r in (x.split("\t") for x in reg) if len(r) == 6}
    for scope, title in (("gate", "The release waits for these"),
                         ("deferred", "These can wait past the release")):
        rows = [n for n, (s, _, _) in gate.items() if s == scope and left.get(n) != "met"]
        print(f"\n{title}: {len(rows)} rules")
        for cause in (GATE_CAUSES if scope == "gate" else DEFERRED_CAUSES):
            nums = sorted(n for n in rows if gate[n][1] == cause)
            if nums:
                print(f"\n  {cause} ({len(nums)})")
                for n in nums:
                    print(f"    [{n}] {left.get(n, '?')}, line {gate[n][2]}")


def keys(reg, gate):
    """The gate rules another gate rule cites, and which rules name each one.

    A rule outside the gate is met or deferred, so citing it holds nothing back.
    """
    rows = [r.split("\t") for r in reg.split("\n")[1:]
            if len(r.split("\t")) == 6]
    in_gate = {r.split("\t")[0] for r in gate.split("\n")[1:] if r.strip()}
    cited = {}
    for num, *_, text in rows:
        if num not in in_gate:
            continue
        for m in RULE_ID.finditer(text):
            if m.group(1) != num and m.group(1) in in_gate:
                cited.setdefault(m.group(1), set()).add(num)
    return sorted(((n, sorted(d)) for n, d in cited.items()),
                  key=lambda x: (-len(x[1]), x[0]))


def keys_report(root):
    """What the gate waits on, by which other rule names it."""
    reg = (root / REGISTER).read_text(encoding="utf-8")
    gate = (root / "rule_gate.tsv").read_text(encoding="utf-8")
    at = {r.split("\t")[0]: r.split("\t")[3]
          for r in gate.split("\n")[1:] if r.strip()}
    body = {r.split("\t")[0]: r.split("\t")[5] for r in reg.split("\n")[1:]
            if len(r.split("\t")) == 6}
    ranked = keys(reg, gate)
    if not ranked:
        print(f"docform: none of the {len(at)} gate rules cites another, "
              "so no rule holds more than itself")
        return
    print(f"{len(ranked)} of {len(at)} gate rules are cited by another; "
          "the rest hold nothing but themselves.")
    for num, deps in ranked:
        one = len(deps) == 1
        print(f"\n  [{num}] {len(deps)} rule{'' if one else 's'} "
              f"{'waits' if one else 'wait'} on it, line {at[num]}")
        print("    " + body.get(num, ""))
        print("    named by " + ", ".join(f"[{d}]" for d in deps))


def number_findings(text, before=""):
    """Rules without a number, with a wrong, doubled, retired or lost one."""
    out, live, gone = [], set(), retired(text)
    every = rules(text)
    if not every:
        return ["RULENUM   no rule was found, so this check ASKED NOTHING"]
    for num, sec, line, body in every:
        if num is None:
            out.append(f"RULENUM   {line}: a rule of §{sec} has no number, run "
                       f"docform.py --number: {body[:60]}")
        elif num.rpartition("-")[0] != sec:
            out.append(f"RULENUM   {line}: [{num}] stands in §{sec}")
        elif num in live:
            out.append(f"RULENUM   {line}: [{num}] is used twice")
        elif num in gone:
            out.append(f"RULENUM   {line}: [{num}] was retired (Appendix D)")
        if num:
            live.add(num)
        if not KEYWORD.search(body):
            out.append(f"RULENUM   {line}: a rule of §{sec} has no key word, so nobody can "
                       f"tell how strongly it binds: {body[:60]}")
    body = text.partition("\n## Appendix D ")[0]
    lines, found = blocks(text)
    covered = {k for _, a, b, _, _ in found for k in range(a, b)}
    for sec, a, b, _, _ in found:                       # the lists of these miss a buried one
        if re.search(r"\S .*\bNot (?:met|decided|chosen)(?: \([^)]*\))?: ", " ".join(lines[a:b])):
            out.append(f"RULENUM   {a + 1}: a \"Not met\", \"Not decided\", or \"Not chosen\" of "
                       f"§{sec} stands inside another paragraph")
    first = next((n for n, s in header_lines(text) if s[0].isdigit()), 1)
    for k, line in enumerate(body.split("\n")):
        if (k >= first and k not in covered and KEYWORD.search(line)
                and re.search(r"[a-z]", line) and not RULE_LABEL.match(line)):
            out.append(f"RULENUM   {k + 1}: a key word where no number can stand: "
                       f"{line.strip()[:60]}")
    # The front matter shows the form with one number. That one is checked too.
    for num in sorted(set(RULE_ID.findall(body)) - live - gone):
        out.append(f"RULENUM   [{num}] is cited and is no rule")
    for num in sorted(set(RULE_START.findall(before)) - live - gone):
        out.append(f"RULENUM   [{num}] was in the last commit and is neither here nor in "
                   f"Appendix D")
    return out


def wrap(marker, words, width=79):
    """One block again, at the width of the document. A backtick span stays whole."""
    words = re.sub(r"`[^`]*`", lambda m: m.group(0).replace(" ", "\0"), words)
    out, line = [], marker
    for w in words.split():
        if len(line) + len(w) + (line[-1:] not in ("", " ")) > width and line.strip():
            out.append(line.rstrip())
            line = " " * len(marker)
        line += ("" if line[-1:] in ("", " ") else " ") + w
    return [x.replace("\0", " ") for x in out + [line.rstrip()]]


def number(text, before=""):
    """The text with a number for every rule that has none."""
    top = {}
    for num in ({r[0] for r in rules(text)} | set(RULE_START.findall(before))
                | retired(text) | retired(before)) - {None}:
        sec, _, n = num.rpartition("-")
        top[sec] = max(top.get(sec, 0), int(n))
    lines, found = blocks(text)
    new = {}
    for sec, a, b, marker, rule in found:
        body = " ".join(x.strip() for x in lines[a:b])[len(marker.strip()):].strip()
        if rule and not RULE_ID.match(body):
            top[sec] = top.get(sec, 0) + 1
            new[a] = (b, wrap(marker, f"[{sec}-{top[sec]}] {body}"))
    out, i = [], 0
    while i < len(lines):
        if i in new:
            i, repl = new[i]
            out += repl
        else:
            out.append(lines[i])
            i += 1
    return "\n".join(out)


def section(text, name):
    """The text of one section, without the ones below it."""
    heads = [(n, s) for n, s in header_lines(text)]
    for k, (n, s) in enumerate(heads):
        if s == name:
            end = heads[k + 1][0] - 1 if k + 1 < len(heads) else None
            return "\n".join(text.split("\n")[n:end])
    return ""


def fields(text, name):
    """The first column of the first table of a section headed `field`."""
    m = re.search(r"^\| field \| meaning \|\n\|[-|]+\n(.*?)(?:\n\n|\Z)", section(text, name), re.M | re.S)
    return re.findall(r"^\| ([a-z_]+) \|", m.group(1), re.M) if m else []


def example(text, title):
    """The JSON of one example in Appendix C, or None."""
    m = re.search(rf"^### {re.escape(title)} .*?\n```json\n(.*?)\n```$", text, re.M | re.S)
    return json.loads(m.group(1)) if m else None


def example_findings(text):
    """Each field of §9.1 and §9.2 is in its example, and every example can be read."""
    out = []
    for title, sec in (("C.2", "9.1"), ("C.3", "9.2")):
        want = fields(text, sec)
        try:
            shown = example(text, title)
        except ValueError as e:
            out.append(f"EXAMPLE   {title} is not valid JSON: {e}")
            continue
        if not want or shown is None:
            out.append(f"EXAMPLE   no fields in §{sec} or no example {title}, so this check "
                       f"asked NOTHING")
            continue
        have = set(shown)
        for s in shown["services"]:
            have |= set(s) | set(s.get("state", {}))
        out += [f"EXAMPLE   `{f}` is a field of §{sec} and is not in {title}"
                for f in want if f not in have]
    try:
        if example(text, "C.4") is None:
            out.append("EXAMPLE   no example C.4, so this check ASKED NOTHING")
    except ValueError as e:
        out.append(f"EXAMPLE   C.4 is not valid JSON: {e}")
    return out


def component_names(text):
    """Every name under a heading Components of §25, in order."""
    out = []
    for n, s in header_lines(text):
        if s.partition(".")[0] == "25":
            for m in COMPONENTS.finditer(section(text, s) + "\n"):
                out += re.findall(r"^- (.*)", m.group(1), re.M)
    return out


def component_rows(text):
    """Names under a heading Components that do not have exactly one row below it."""
    out = []
    for n, s in header_lines(text):
        if s.partition(".")[0] == "25":
            body = section(text, s) + "\n"
            for m in COMPONENTS.finditer(body):
                for c in re.findall(r"^- (.*)", m.group(1), re.M):
                    k = len(re.findall(rf"^\| {re.escape(c)} \|", body[m.end():], re.M))
                    if k != 1:
                        out.append(f"PARTS     `{c}` has {k} rows in the table of §{s}")
    return out


def component_findings(text, parts=PARTS):
    """§25 names every part of systemd once. The implementation holds the list."""
    if not parts.exists():
        return [f"PARTS     {parts} cannot be read, so this check ASKED NOTHING"]
    want = set(json.loads(parts.read_text(encoding="utf-8"))["src"])
    have = component_names(text)
    return ([f"PARTS     `{x}` has no disposition in §25" for x in sorted(want - set(have))]
            + [f"PARTS     `{x}` is in §25 and is no part of systemd"
               for x in sorted(set(have) - want)]
            + [f"PARTS     `{x}` is listed twice in §25"
               for x in sorted({x for x in have if have.count(x) > 1})]
            + component_rows(text))


def table_findings(root):
    """Every row whose field count is not its header's, which loses a cell on the page."""
    out = []
    for path in sorted(root.rglob("*.md")):
        if ".git" in path.parts or path.relative_to(root).parts[0] in ("build", "graphify-out"):
            continue
        lines = path.read_text(encoding="utf-8").split("\n")

        def pipes(s):
            return s.replace("\\|", "").count("|")

        fence = False
        i = 0
        while i < len(lines):
            line = lines[i]
            if line.startswith("~~~~") or line.startswith("```"):
                fence = not fence
                i += 1
                continue
            under = lines[i + 1] if i + 1 < len(lines) else ""
            # A table begins where a row has the dashes of a delimiter under it. A row with no
            # delimiter is a quotation of one, and has no header to be measured against.
            if fence or not line.startswith("|") or not under.strip() \
                    or not set(under.replace("|", "").strip()) <= set("-: "):
                i += 1
                continue
            want = pipes(line)
            j = i + 1
            while j < len(lines) and lines[j].startswith("|"):
                if pipes(lines[j]) != want:
                    out.append(f"TABLE     {path.relative_to(root)}:{j + 1} carries "
                               f"{pipes(lines[j])} fields where the header of its table has {want}, "
                               f"so a cell is dropped or the row overflows it")
                j += 1
            i = j
    return out


def section_groups(root):
    """The group table of SECTIONS.md as [(name, its sections)], or None when it is not there."""
    doc = root / "SECTIONS.md"
    if not doc.exists():
        return None
    text = doc.read_text(encoding="utf-8")
    at = text.find("\n## The groups of sections")
    if at < 0:
        return None
    block = text[at:]
    nxt = block.find("\n## ", 1)
    if nxt > 0:
        block = block[:nxt]
    rows = []
    for line in block.split("\n"):
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) < 2 or cells[0] == "group" or set(cells[1]) <= set("-: "):
            continue
        rows.append((cells[0], cells[1]))
    return rows


def grouped(rows):
    """{section: the groups naming it} from a groups table, where a section belongs to one."""
    def spread(spec):
        out = set()
        for part in spec.split(","):
            part = part.strip()
            if m := re.fullmatch(r"([0-9A-E]+) to ([0-9A-E]+)", part):
                a, b = m.group(1), m.group(2)
                out |= ({str(x) for x in range(int(a), int(b) + 1)} if a.isdigit()
                        else {chr(x) for x in range(ord(a), ord(b) + 1)})
            elif re.fullmatch(r"[0-9A-E]+", part):
                out.add(part)
        return out
    out = {}
    for name, spec in rows:
        for s in spread(spec):
            out.setdefault(s, []).append(name)
    return out


def section_group_findings(root):
    """Every section of the text stands in exactly one group, or a writer cannot tell what it holds."""
    rows = section_groups(root)
    if rows is None:
        return ["GROUPS    SECTIONS.md, or the table in it, is not here, so this check ASKED NOTHING"]
    doc = root / DEFAULT
    if not doc.exists():
        return [f"GROUPS    {DEFAULT} is not here, so this check ASKED NOTHING"]
    have = set()
    for line in doc.read_text(encoding="utf-8").split("\n"):
        if not (m := re.match(r"^## (.+)$", line)):
            continue
        t = m.group(1).strip()
        if n := re.match(r"^(\d+)\.", t):
            have.add(n.group(1))
        elif t.lower().startswith("appendix "):
            have.add(t.split()[1].rstrip(","))
    where = grouped(rows)
    order = lambda x: (not x.isdigit(), int(x) if x.isdigit() else x)
    return ([f"GROUPS    §{s} stands in no group of SECTIONS.md, so a writer cannot tell what it may hold"
             for s in sorted(have - set(where), key=order)]
            + [f"GROUPS    SECTIONS.md gives §{s} to a group, and the text has no such section"
               for s in sorted(set(where) - have, key=order)]
            + [f"GROUPS    §{s} stands in two groups, {' and '.join(names)}"
               for s, names in sorted(where.items(), key=lambda kv: order(kv[0])) if len(names) > 1])


LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)")


def link_findings(root):
    """Every relative link in a markdown file that points at a file which is not there."""
    out = []
    for path in sorted(root.rglob("*.md")):
        if ".git" in path.parts or path.relative_to(root).parts[0] in ("build", "graphify-out"):
            continue
        fence = False
        for n, line in enumerate(path.read_text(encoding="utf-8").split("\n"), 1):
            if line.startswith("~~~~") or line.startswith("```"):
                fence = not fence
                continue
            if fence:
                continue
            for m in LINK.finditer(line):
                target = m.group(1).strip("<>")
                # An address, and a place in the page itself, is no file to look for here.
                if re.match(r"[a-z][a-z0-9+.-]*:", target, re.I) or target.startswith("#"):
                    continue
                name = target.split("#", 1)[0]
                # A page reached through a symlink is the file at the other end, and its links are
                # relative to where that file lives: one tree that mirrors another by links would
                # otherwise report every link in it as broken.
                if name and not (path.resolve().parent / name).exists():
                    out.append(f"LINK      {path.relative_to(root)}:{n} points at {name}, "
                               f"which is not beside it")
    return out


def committed(root):
    """The document as the last commit has it, under whatever version name."""
    def git(*a):
        return subprocess.run(["git", "-C", str(root), *a], capture_output=True, text=True)
    names = [x for x in git("ls-tree", "--name-only", "HEAD").stdout.split()
             if re.fullmatch(r"saxum_system_reference_v[\d.]+\.(?:txt|md)", x)]
    return git("show", f"HEAD:{names[-1]}").stdout if names else ""


def in_history(sha):
    """Whether SHA is a commit of the published history. None where that history is not here."""
    if not (PUBLISHED / ".git").exists():
        return None
    def git(*a):
        return subprocess.run(["git", "-C", str(PUBLISHED), *a], capture_output=True, text=True)
    full = git("rev-parse", "--verify", "--quiet", f"{sha}^{{commit}}").stdout.strip()
    return bool(full) and git("merge-base", "--is-ancestor", full, "HEAD").returncode == 0


def roadmap_findings(root):
    """The arithmetic that ROADMAP.md states is the arithmetic that rule_gate.tsv holds.

    The page counts the rules each act clears, and a rule that moves between acts
    makes the page wrong while the register stays right. Two numbers cannot be
    allowed to part company in silence.
    """
    page, gate = root / "ROADMAP.md", root / "rule_gate.tsv"
    if not page.exists() or not gate.exists():
        return []
    rows = [r.split("\t") for r in gate.read_text(encoding="utf-8").split("\n")[1:] if r.strip()]
    held, waiting = {}, 0
    for row in rows:
        if len(row) != 4:
            continue
        held[row[2]] = held.get(row[2], 0) + 1
        if row[1] == "gate":
            waiting += 1
    text, out = page.read_text(encoding="utf-8"), []
    for act, n in re.findall(r"^\| ([^|]+?) \| (\d+) \| (?:waits for it|can wait past it) \|$", text, re.M):
        if act not in held:
            out.append(f"ROADMAP    the page counts an act that rule_gate.tsv does not hold: {act}")
        elif held[act] != int(n):
            out.append(f"ROADMAP    {act}: the page says {n}, and rule_gate.tsv holds {held[act]}")
    found = re.search(r"So (\d+) rules stand between the text and a first release", text)
    if found and int(found.group(1)) != waiting:
        out.append(f"ROADMAP    the page says {found.group(1)} rules stand between the text and a first "
                   f"release, and rule_gate.tsv holds {waiting}")
    # THE FOUR STATE COUNTS ARE QUOTED FROM THE REGISTER, and they move every time a review records a
    # result. Nothing compared them, so the page's own account of the register went stale in silence
    # while every other number on it was checked.
    reg = root / REGISTER
    if reg.exists():
        held = {"all": 0}
        for row in reg.read_text(encoding="utf-8").split("\n")[1:]:
            cells = row.split("\t")
            if len(cells) == 6:
                held["all"] += 1
                held[cells[2]] = held.get(cells[2], 0) + 1
        # THE SENTENCE WRAPS, so a line-anchored pattern matched nothing and reported clean. The
        # arm in the selftest wrote it on one line, which is a control built the same wrong way as
        # the subject: it agreed with the matcher instead of testing it.
        said = re.search(r"Of ([\d,]+) rules, (\d+) are met, (\d+) are not, (\d+) have been checked in "
                         r"part, and (\d+) have not been checked", re.sub(r"\s+", " ", text))
        if not said:
            out.append("ROADMAP    the page states no count of the register's four states, so this "
                       "check compared nothing")
        else:
            for name, n in zip(("all", "met", "not met", "checked in part", "not checked"),
                               (int(x.replace(",", "")) for x in said.groups())):
                if n != held.get(name, 0):
                    out.append(f"ROADMAP    the page says {n} for {name}, and rule_register.tsv holds "
                               f"{held.get(name, 0)}")
    return out


def form(root):
    """Every finding about the document at ROOT."""
    doc = root / DEFAULT
    if not doc.exists():
        return [f"RULENUM   {DEFAULT} is not here, so this check ASKED NOTHING"]
    text = doc.read_text(encoding="utf-8")
    return (number_findings(text, committed(root)) + unmet_findings(text) + term_findings(text)
            + register_findings(text, root / REGISTER, in_history) + example_findings(text)
            + component_findings(text) + gate_findings(text, root) + roadmap_findings(root)
            + table_findings(root) + section_group_findings(root) + link_findings(root)
            + check_path_findings(root) + citation_findings(text))


def selftest():
    doc = ("# T\n\n## 0. Kernel\n\n**Rules:**\n\n- a system MUST have one thing\n- it MAY have one other\n\n"
           "Not met: it MUST have a third.\n\nA paragraph that MAY do something. "
           + "word " * 20 + "\n\n"
           "**Rule:**\n\nIt MUST NOT be:\n- red\n- blue\n\n| a table | that MUST not hide |\n\n"
           "```text\n- MUST\n# no heading\n```\n\n"
           "## 1. Next\n\nPlain text.\n\n**Rule:**\n\nThe end MUST come.\n\n"
           "## Appendix D - Retired rules\n\n| 1-7 | 0.9 | nothing |\n")
    assert [(r[0], r[1]) for r in rules(doc)] == [(None, "0")] * 4 + [(None, "1")], rules(doc)
    assert rules(doc)[3][3] == "It MUST NOT be: red; blue", rules(doc)[3]
    done = number(doc)
    assert [r[0] for r in rules(done)] == ["0-1", "0-2", "0-3", "0-4", "1-8"], done
    assert number(done) == done
    assert max(map(len, done.split("\n"))) <= 79
    assert [x for x in number_findings(done) if "key word where" not in x] == []
    assert len(number_findings(done)) == 1                      # the table row
    assert re.sub(r"\[[\d.]+-\d+\] ", "", " ".join(done.split())) == " ".join(doc.split())
    for old, new, say in (("[0-2]", "[0-1]", "used twice"), ("MUST come", "comes", "no key word"), ("[1-8]", "[1-7]", "was retired"),
                          ("[1-8]", "[0-8]", "stands in"), ("[1-8] ", "", "has no number"),
                          ("Plain text", "Plain [0-9] text", "is no rule")):
        assert any(say in x for x in number_findings(done.replace(old, new))), say
    lost = done.replace("- [0-2] it MAY have one other\n", "")
    assert any("[0-2] was in the last commit" in x for x in number_findings(lost, done))
    assert "ASKED NOTHING" in number_findings("")[0]
    assert any("inside another" in x for x in number_findings(
        done.replace("Plain text.", "Plain text. Not decided: which one.")))
    assert [x[:2] for x in unmet(done)] == [("", "it MUST have a third.")], unmet(done)
    assert "names no rule" in unmet_findings(done)[0]
    shown = done.replace("Not met:", "Not met ([0-1], §1):")
    assert unmet_findings(shown) == [] and unmet(shown)[0][0] == "[0-1], §1"
    # A section that has rules can stand for them. One that has none cannot be looked up.
    assert unmet_findings(shown.replace("[0-1], §1", "§0")) == []
    assert "only a section with no rule" in unmet_findings(shown.replace("[0-1], §1", "§9"))[0]
    assert unmet(shown.replace("it MUST have a third.", "\n- one\n- two"))[0][1] == "- one - two"
    assert named("[1.2-3] to [1.2-5], [2-1]") == ["1.2-3", "1.2-4", "1.2-5", "2-1"]
    # A rule that another gate rule cites is one that rule waits on. A rule
    # outside the gate is met or deferred, so a citation of it holds nothing.
    cited_rows = ("rule\tstrength\tstate\tcheck\tresult\ttext"
                  "\n0-1\tMUST\tnot met\trun it\tnot met\tthe first MUST hold"
                  "\n0-2\tMUST\tnot met\trun it\tnot met\twhat [0-1] asks MUST follow"
                  "\n0-3\tMUST\tmet\t\t\tthis is met and cites [0-1]")
    holds = ("rule\tscope\tcause\twhere"
             "\n0-1\tgate\tx\t1"
             "\n0-2\tgate\tx\t2")
    assert keys(cited_rows, holds) == [("0-1", ["0-2"])], keys(cited_rows, holds)
    assert keys(cited_rows.replace("[0-1] asks", "[0-2] asks"), holds) == [], "cited by itself"
    assert keys(cited_rows, holds.replace("\n0-2\tgate\tx\t2", "")) == [], "outside the gate"
    # A citation nobody can look up is worse than none, because the reader trusts it. A
    # range promises every number between its ends, so one that is not a rule is reported.
    assert citation_findings(done) == [], citation_findings(done)
    assert "[0-9]" in " ".join(citation_findings(done + "see [0-9]")), "a rule that does not exist"
    assert citation_findings(done + "see [0-1]") == [], "a rule that exists"
    assert citation_findings(done + "see [1-7]") == [], "Appendix D retires that number"
    assert "[0.9]" in " ".join(citation_findings(done + "see [0.9]")), "a bare section names no rule"
    assert "[0-5]" in " ".join(citation_findings(done + "see [0-1] to [0-9]")), "every number in the range"
    reg = register(shown)
    assert [x.split("\t")[:3] for x in reg.split("\n")[1:3]] == [["0-1", "MUST", "not met"], ["0-2", "MAY", "not checked"]]
    mine = reg.replace("0-1\tMUST\tnot met\t\t", "0-1\tMUST\tnot met\trun it\tfailed")
    assert mine != reg and register(shown, mine) == mine
    seen = register(shown, reg.replace("not checked\t\t", "not checked\trun it\tpassed 2026-01-01"))
    assert "0-2\tMAY\tmet\trun it\tpassed" in seen and "not checked" not in seen.split("\n")[2]
    seen = register(shown, reg.replace("not checked\t\t", "not checked\trun it\tpart 2026-01-01"))
    assert "0-2\tMAY\tchecked in part\trun it\tpart" in seen
    # A rule the text marks not met keeps that state whatever its result says: the
    # paragraph beside it is the reason, and the reading is what got that far.
    assert "0-1\tMUST\tnot met\trun it\tfailed" in mine.split("\n")[1]
    # What a result cites, and the word it starts with, both have to hold up.
    known = "1234567890abcdef1234567890abcdef12345678"
    with tempfile.TemporaryDirectory() as tmp:
        # Every row needs a check or a result, so the fixture gives each row a check
        # and leaves the result to the arm under test. 0-2 is the one row the last
        # assertion below takes the check away from, which is the break it places.
        def checked(text):
            return "\n".join("\t".join(f[:3] + ["run it"] + f[4:])
                             if (len(f) == 6 and not f[3].strip() and not f[4].strip()) else row
                             for row in text.split("\n") for f in [row.split("\t")])
        filled = checked(reg)
        def findings(result):
            want = register(shown, checked(reg).replace("0-2\tMAY\tnot checked\trun it\t",
                                                       f"0-2\tMAY\tnot checked\trun it\t{result}"))
            p = pathlib.Path(tmp) / "reg"
            p.write_text(want)
            return register_findings(shown, p, lambda s: len(s) >= 8 and known.startswith(s))
        assert findings(f"passed 2026-01-01 at {known[:12]}") == [], findings("x")
        assert "no commit of the published history" in findings("passed 2026-01-01 at 0badf00d")[0]
        assert "no commit of the published history" in " ".join(findings("passed 2026-01-01 at 0badf00"))
        assert findings("part 2026-01-01: SixOS 58bdc553d was read") == []
        assert "no commit" in " ".join(findings("part 2026-01-01: read at 0badf00d"))
        assert "write it as passed" in findings("failed 2026-01-01")[0]
        # A word is not a commit: every letter of it can be a hexadecimal digit. One made
        # only of a to f letters still reads as one, and there the writer puts another word.
        assert findings("part 2026-01-01: a oneshot that succeeded") == [], findings("x")
        assert "no commit" in findings("part 2026-01-01: read at (0badf00d)")[0]
        assert findings("part 2026-01-01: read at " + known[:10]) == []
        assert findings("") == []
        # The placed break: 0-2 has neither a check nor a result, and no other row does.
        q = pathlib.Path(tmp) / "blank"
        q.write_text(filled.replace("0-2\tMAY\tnot checked\trun it\t", "0-2\tMAY\tnot checked\t\t"))
        blank = register_findings(shown, q, lambda sha: True)
        assert len(blank) == 1 and "names no check" in blank[0], blank
    words = ("## 0. Kernel\n\n#### Terms\n\n- **thing**: what is there\n  and more\n- **OTHER ONE**: x\n\n"
             "A *fault* is a `*.sh` file, and a **bold** word is no term.\n\n## Appendix E - Terms\n\n| term |\n")
    assert [x[:2] for x in terms(words)] == [("thing", "0"), ("OTHER ONE", "0"), ("fault", "0")], terms(words)
    assert "is not the list" in term_findings(words)[0]
    assert term_findings(with_terms(words)) == [], with_terms(words)
    assert "defined here and in" in term_findings(with_terms(words.replace("A *fault*", "A *Thing*")))[0]
    sample = ("### 9.1 A\n\n| field | meaning |\n|---|---|\n| name | x |\n| pid | y |\n\nEnd.\n\n"
              "### C.2 B (X)\n\n```json\n{\n  \"services\": [{\"name\": 1}]\n}\n```\n")
    assert any("`pid`" in x for x in example_findings(sample)), example_findings(sample)
    assert not any("`name`" in x for x in example_findings(sample))
    part = "### 25.1 Part one\n\n#### Components\n\n- a\n- b\n- c\n\n"
    assert component_names(part + "Text.\n") == ["a", "b", "c"]
    assert component_rows(part + "| a | OMITTED |\n| b | OMITTED |\n| b | N/A |\n") == [
        "PARTS     `b` has 2 rows in the table of §25.1", "PARTS     `c` has 0 rows in the table of §25.1"]
    # The gate stands every not-met rule in one act, and a row must cite a paragraph
    # that names it: a wrong line, a wrong scope and a stale row are each caught.
    small = ("## 0. Kernel\n\n**Rules:**\n\n- [0-1] a system MUST have one thing\n\n"
             "Not met ([0-1]): it MUST have a third.\n")
    with tempfile.TemporaryDirectory() as tmp:
        root = pathlib.Path(tmp)
        root.joinpath(REGISTER).write_text(register(small), encoding="utf-8")
        gate = root / "rule_gate.tsv"
        good = "\t".join(GATE_COLUMNS) + "\n0-1\tgate\t" + GATE_CAUSES[0] + "\t7\n"
        gate.write_text(good, encoding="utf-8")
        assert gate_findings(small, root) == [], gate_findings(small, root)
        gate.write_text(good.replace("\t7\n", "\t1\n"), encoding="utf-8")
        assert "line 1, which does not name it" in " ".join(gate_findings(small, root))
        gate.write_text(good.replace("gate", "deferred"), encoding="utf-8")
        assert "is deferred where its cause is gate" in " ".join(gate_findings(small, root))
        gate.write_text(good.replace(GATE_CAUSES[0], "a new machine"), encoding="utf-8")
        assert "not one of the eight" in " ".join(gate_findings(small, root))
        gate.write_text(good.replace("0-1\tgate", "9-9\tgate"), encoding="utf-8")
        assert "is no rule of the register" in " ".join(gate_findings(small, root))
        gate.write_text(good + good.split("\n", 1)[1], encoding="utf-8")
        assert "stands in an act twice" in " ".join(gate_findings(small, root))
        gate.write_text("\t".join(GATE_COLUMNS) + "\n", encoding="utf-8")
        assert "is not met and stands in no act" in " ".join(gate_findings(small, root))
        gate.unlink()
        assert "is not here" in gate_findings(small, root)[0]
        # A rule that is no longer not met leaves the gate, and a citation follows its
        # paragraph when the text above that paragraph moves.
        root.joinpath(DEFAULT).write_text(small, encoding="utf-8")
        gate.write_text(good, encoding="utf-8")
        # The roadmap's arithmetic is the register's, or the page is wrong.
        roadmap = root / "ROADMAP.md"
        # The four state counts are the register's too, and they move whenever a review records a
        # result. A wrong one is a page that reads as current about a list it no longer describes.
        rows = [r.split("\t") for r in (root / REGISTER).read_text(encoding="utf-8").split("\n")[1:]
                if len(r.split("\t")) == 6]
        held = {}
        for r in rows:
            held[r[2]] = held.get(r[2], 0) + 1
        state = ("Of %d rules, %d are met, %d are not, %d have been checked in part, and %d have not "
                 "been checked" % (len(rows), held.get("met", 0), held.get("not met", 0),
                                   held.get("checked in part", 0), held.get("not checked", 0)))
        page = ("| " + GATE_CAUSES[0] + " | 1 | waits for it |\n\n"
                "So 1 rules stand between the text and a first release\n\n" + state + "\n")
        roadmap.write_text(page, encoding="utf-8")
        assert roadmap_findings(root) == [], roadmap_findings(root)
        roadmap.write_text(page.replace("| 1 |", "| 2 |"), encoding="utf-8")
        assert "holds 1" in " ".join(roadmap_findings(root)), roadmap_findings(root)
        roadmap.write_text(page.replace(
            "Of %d rules" % len(rows), "Of %d rules" % (len(rows) + 1)), encoding="utf-8")
        assert "for all" in " ".join(roadmap_findings(root)), roadmap_findings(root)
        # A page that states none of the four is a page this check compared nothing in, and silence
        # reads as agreement with it.
        roadmap.write_text(page.split("\n\n")[0] + "\n", encoding="utf-8")
        assert "compared nothing" in " ".join(roadmap_findings(root)), roadmap_findings(root)
        roadmap.write_text("| a machine that never was | 1 | can wait past it |\n", encoding="utf-8")
        assert "does not hold" in " ".join(roadmap_findings(root)), roadmap_findings(root)
        roadmap.unlink()
        refresh_gate(root)
        assert gate.read_text(encoding="utf-8").count("0-1") == 1
        moved = small.replace("**Rules:**", "One line above.\n\n**Rules:**")
        root.joinpath(DEFAULT).write_text(moved, encoding="utf-8")
        refresh_gate(root)
        assert gate_findings(moved, root) == [], gate_findings(moved, root)
        done = small.replace("Not met ([0-1]): it MUST have a third.\n", "")
        root.joinpath(DEFAULT).write_text(done, encoding="utf-8")
        root.joinpath(REGISTER).write_text(register(done), encoding="utf-8")
        refresh_gate(root)
        assert gate.read_text(encoding="utf-8").strip() == "\t".join(GATE_COLUMNS)
    # A table row has as many fields as its header, or the page loses a cell where it is rendered
    # and nothing in the text says so.
    with tempfile.TemporaryDirectory() as tmp:
        root = pathlib.Path(tmp)
        page = root / "page.md"
        page.write_text("| a | b |\n|---|---|\n| 1 | 2 |\n", encoding="utf-8")
        assert table_findings(root) == [], table_findings(root)
        page.write_text("| a | b |\n|---|---|\n| 1 | 2 | 3 |\n", encoding="utf-8")
        assert "carries 4 fields" in " ".join(table_findings(root)), table_findings(root)
        page.write_text("| a | b |\n|---|---|\n| 1 |\n", encoding="utf-8")
        assert "carries 2 fields" in " ".join(table_findings(root)), table_findings(root)
        # A quoted table is a quotation, and a row with no delimiter under it is no table.
        page.write_text("~~~~text\n| a | b |\n|---|---|\n| 1 | 2 | 3 |\n~~~~\n", encoding="utf-8")
        assert table_findings(root) == [], table_findings(root)
        page.write_text("| a | b |\n| 1 | 2 | 3 |\n", encoding="utf-8")
        assert table_findings(root) == [], table_findings(root)
    # Every section belongs to exactly one group of SECTIONS.md, or a writer cannot tell what may
    # stand in it. A section in none, one in two, and a group naming a section the text lacks are
    # each caught.
    with tempfile.TemporaryDirectory() as tmp:
        root = pathlib.Path(tmp)
        spec = root / DEFAULT
        spec.write_text("# T\n\n## 0. A\n\n## 1. B\n\n## Appendix A - C\n\n", encoding="utf-8")
        groups = root / "SECTIONS.md"
        good = ("# What\n\n## The groups of sections\n\n"
                "| group | sections | says | does not say |\n|---|---|---|---|\n"
                "| authority | 0 | a | b |\n| structure | 1 | a | b |\n"
                "| appendices | A to A | a | b |\n\n## Next\n")
        groups.write_text(good, encoding="utf-8")
        assert section_group_findings(root) == [], section_group_findings(root)
        groups.write_text(good.replace("| structure | 1 |", "| structure | 2 |"), encoding="utf-8")
        found = " ".join(section_group_findings(root))
        assert "stands in no group" in found and "no such section" in found, found
        groups.write_text(good.replace("| 0 |", "| 0, 1 |", 1), encoding="utf-8")
        assert "stands in two groups" in " ".join(section_group_findings(root))
        groups.write_text(good.replace("| structure | 1 | a | b |\n", ""), encoding="utf-8")
        assert "stands in no group" in " ".join(section_group_findings(root))
        groups.unlink()
        assert "ASKED NOTHING" in section_group_findings(root)[0]
    # A check that names a file nobody can open is a check nobody can run. The file may stand
    # in either tree, and a tree without the implementation asks nothing rather than failing all.
    with tempfile.TemporaryDirectory() as one, tempfile.TemporaryDirectory() as two:
        root, impl = pathlib.Path(one), pathlib.Path(two)
        (impl / "site").mkdir()
        (impl / "site" / "here.nix").write_text("x", encoding="utf-8")
        (root / "there.md").write_text("x", encoding="utf-8")
        head = "rule\tstrength\tstate\tcheck\tresult\ttext\n"
        (root / REGISTER).write_text(
            head + "1-1\tMUST\tnot checked\trun there.md\t\tx\n", encoding="utf-8")
        assert check_path_findings(root, impl) == [], check_path_findings(root, impl)
        # A PAGE THAT LIVES IN THIS REPOSITORY IS FOUND while the root is the other one, which is
        # the state the checker runs in: that tree links the document, the register and the gate and
        # has no docs/, reviews/ or tests/ at all. The page named here is this repository's own
        # reviews index, so the arm is coupled to a file the register would notice going.
        (root / REGISTER).write_text(
            head + "1-1\tMUST\tnot checked\trun reviews/README.md\t\tx\n", encoding="utf-8")
        assert check_path_findings(root, impl) == [], "this repository holds that page"
        (root / REGISTER).write_text(
            head + "1-1\tMUST\tnot checked\trun reviews/no-such-page.md\t\tx\n", encoding="utf-8")
        assert "names reviews/no-such-page.md" in " ".join(check_path_findings(root, impl)),             "a page in none of the trees is still reported"
        (root / REGISTER).write_text(
            head + "1-1\tMUST\tnot checked\trun site/here.nix\t\tx\n", encoding="utf-8")
        assert check_path_findings(root, impl) == [], "the implementation holds that one"
        (root / REGISTER).write_text(
            head + "1-1\tMUST\tnot checked\trun site/gone.nix\t\tx\n", encoding="utf-8")
        assert "names site/gone.nix" in " ".join(check_path_findings(root, impl))
        # A result that cites a file AND a line is read the same way, because that is how a reader
        # is sent to a place. The bare path is not: a result may name a file to say it is absent,
        # which is the sentence the check has to be able to read.
        (root / REGISTER).write_text(
            head + "1-1\tMUST\tnot met\t\tnot met: site/gone.nix does not exist\tx\n",
            encoding="utf-8")
        assert check_path_findings(root, impl) == [], "a path denied in a result is not a citation"
        (root / REGISTER).write_text(
            head + "1-1\tMUST\tnot met\t\tnot met 2026-01-01: site/gone.nix:12 does not answer\tx\n",
            encoding="utf-8")
        assert "cites site/gone.nix" in " ".join(check_path_findings(root, impl))
        (root / REGISTER).write_text(
            head + "1-1\tMUST\tpart\t\tpart 2026-01-01, read here: site/here.nix:1\tx\n",
            encoding="utf-8")
        assert check_path_findings(root, impl) == [], "the implementation holds that one"
        # Without the implementation every path it holds would read as missing, so it asks nothing.
        assert check_path_findings(root, impl / "no") == []

    # A relative link that points at nothing sends a reader to a file that is not there, and the
    # index pages are mostly links. An address, and a place in the page itself, is no file here.
    with tempfile.TemporaryDirectory() as tmp:
        root = pathlib.Path(tmp)
        page = root / "index.md"
        (root / "there.md").write_text("# There\n", encoding="utf-8")
        page.write_text("[a](there.md) and [b](https://example.org/x) and [c](#top)\n",
                        encoding="utf-8")
        assert link_findings(root) == [], link_findings(root)
        page.write_text("[a](gone.md)\n", encoding="utf-8")
        assert "points at gone.md" in " ".join(link_findings(root)), link_findings(root)
        page.write_text("~~~~text\n[a](gone.md)\n~~~~\n", encoding="utf-8")
        assert link_findings(root) == [], link_findings(root)
        page.write_text("[a](there.md#a-place)\n", encoding="utf-8")
        assert link_findings(root) == [], link_findings(root)
        # A tree that mirrors another by links: the page IS the file at the other end, so a link
        # beside that file resolves even though it resolves to nothing beside the link.
        other = root / "mirror"
        other.mkdir()
        (other / "neighbour.md").write_text("# N\n", encoding="utf-8")
        (other / "real.md").write_text("[a](neighbour.md)\n", encoding="utf-8")
        page.unlink()
        page.symlink_to(other / "real.md")
        assert link_findings(root) == [], link_findings(root)
    print("docform: selftest passed")


def main():
    unknown = [a for a in sys.argv[1:] if a not in ("--selftest", "--rules", "--unmet", "--number",
                                                "--terms", "--register", "--gate", "--keys",
                                                "--help", "-h")]
    if unknown or len(sys.argv) > 2:
        print("usage: docform.py [--selftest | --rules | --unmet | --number | --terms | --register | --gate | --keys]\n"
              f"unrecognized argument: {(unknown or sys.argv[2:])[0]}", file=sys.stderr)
        return 2
    if "--help" in sys.argv or "-h" in sys.argv:
        print("usage: docform.py [--rules | --unmet | --gate | --keys | --number | --terms | --register | --selftest]\n"
              "\n"
              "  --rules     every rule, with its strength and its text\n"
              "  --unmet     every rule the system does not meet yet, and how many there are\n"
              "  --gate      what the first release waits for, by act, and what can wait past it\n"
              "  --keys      the gate rules that other gate rules wait on, the most waited on first\n"
              "  --number    gives a number to each new rule\n"
              "  --terms     writes the list of terms again\n"
              "  --register  writes rule_register.tsv and rule_gate.tsv again\n"
              "  --selftest  checks that the checker still catches a planted fault\n"
              "\n"
              "With no option: the form of the text, the gate, and the commits it cites.")
        return 0
    if "--selftest" in sys.argv:
        return selftest()
    doc = ROOT / DEFAULT
    text = doc.read_text(encoding="utf-8")
    if "--rules" in sys.argv:
        for num, sec, line, body in rules(text):
            print(f"{num or sec + '-?'}\t{body}")
        return 0
    if "--unmet" in sys.argv:
        for where, body, _ in unmet(text):
            print(f"{where}\t{body}")
        rows = [r.split("\t") for r in register(text).split("\n")[1:] if len(r.split("\t")) == 6]
        print(f"{sum(1 for r in rows if r[2] == 'not met')} rules are not met. --gate counts the subset")
        print("that holds the first release, which is a smaller number.")
        return 0
    if "--terms" in sys.argv:
        doc.write_text(with_terms(text), encoding="utf-8")
        return 0
    if "--register" in sys.argv:
        path = ROOT / REGISTER
        path.write_text(register(text, path.read_text(encoding="utf-8") if path.exists() else ""),
                        encoding="utf-8")
        refresh_gate(ROOT)
        return 0
    if "--number" in sys.argv:
        doc.write_text(number(text, committed(ROOT)), encoding="utf-8")
        return 0
    if "--gate" in sys.argv:
        gate_report(ROOT)
        return 0
    if "--keys" in sys.argv:
        keys_report(ROOT)
        return 0
    found = form(ROOT)
    if not PARTS.exists():
        # Whoever has only this repository can check everything else.
        print("docform: §25 was not compared with the list of systemd's parts, "
              "which is in the implementation's repository", file=sys.stderr)
        found = [x for x in found if str(PARTS) not in x]
    if not (PUBLISHED / ".git").exists():
        print("docform: the commits that results cite were not resolved, because "
              "the published history is not beside this repository", file=sys.stderr)
    if not IMPL.exists():
        print("docform: the files that a check names were not looked for, because the "
              "implementation is not beside this repository", file=sys.stderr)
    print("\n".join(found) or f"docform: clean, {len(rules(text))} rules, "
                               f"{len(terms(text))} terms")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
