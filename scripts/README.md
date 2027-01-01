# Programs of this repository

Two programs, both written in Python and needing no Python package. Each checks itself with `--selftest`, which plants a
fault and requires the program to catch it, and prints its own usage with `--help`. A flag that is not here is refused
with a usage line, and the program exits 2.

## [docform.py](docform.py): the specification and its two lists

With no option it reads the specification and reports every finding with its line: the shape of a rule, the
sentence it is written in, the terms, the examples, the gate, the commits it cites, and the arithmetic in
[ROADMAP.md](../ROADMAP.md).

| what it takes | what it does |
|---|---|
| (no option) | the checks above. Exit 1 with each finding on its own line, or 0 and `docform: clean` |
| `--rules` | every rule, one to a line: its number, its strength, and its text |
| `--unmet` | every rule the system does not meet yet, with what is missing |
| `--gate` | what the first release waits for, by act, and what can wait past it |
| `--number` | gives a number to each new rule in the file it reads |
| `--terms` | writes the list of terms in Appendix E again |
| `--register` | writes [rule_register.tsv](../rule_register.tsv) and [rule_gate.tsv](../rule_gate.tsv) again, keeping each citation on its paragraph |
| `--selftest` | checks that the checker still catches a planted fault |

It compares section 25 with a list of systemd's parts, which is in the repository of the implementation.
Without that list it says so, and checks everything else.

It also looks up the commit that each register row cites, in the cleaned published history of the
implementation, which is kept beside this repository and is not part of it. Where that history is missing,
every row naming a commit is reported as citing one it cannot find: that is all a fresh clone reports, and
it says nothing against the text.

It also reads the register's two written columns as claims about files. Every file that a check names has to stand in
this repository or in the implementation beside it, and every file that a result cites with a line number has to stand
there too: a citation to a place that does not exist reads exactly like one that does. A file named with no line after
it may be there to say that it is absent, and that is no finding.

A draft is named in one place, `VERSION` at the top of [docform.py](docform.py): the file name of the text, the
names of the pair in `build/`, and the version on the page and on the cover all come from it, and publish.py
imports it rather than keeping one of its own. Raising the number means renaming the text to match.


## [publish.py](publish.py): the page and the book

| what it takes | what it does |
|---|---|
| (no option) | writes the web page into `build/` |
| `--pdf` | writes the book as a PDF into `build/` as well |
| `--selftest` | checks that the publisher still catches a planted fault |

Both files are made from the text at the commit it runs at, so a pair in `build/` is never carried over from an
older draft. With `--pdf` the book is read back before the program exits. It reports a page with no number, a
contents line that leads to the wrong page, a heading that carries no tag, and a book that declares neither its
title nor its language. It also takes every number [ROADMAP.md](../ROADMAP.md) states about the page and requires
the page it has just made to agree, so a sentence that the text has outgrown is a finding and not a claim.

A clean run ends with one line for the page and one for the book. The counts are of the draft it ran on:

```
build/saxum-0.14.html: N headings, N index entries, N unmet, N undecided
build/saxum-0.14.pdf: written
```

It needs Graphviz for the figures, and WeasyPrint for the book. When one is missing and Nix is installed,
Nix fetches it from its cache, and the program says so. The figures it draws, and the section each one
belongs under, are in [figures/README.md](../figures/README.md).

`build/` holds the page and the book as they were last made here. Neither is
the text: the text is [saxum_system_reference_v0.14.md](../saxum_system_reference_v0.14.md), and a copy in `build/` that
disagrees with it is stale.
