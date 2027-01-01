# The map of this documentation

Every page here, by the question it answers, so that a reader who arrives from a search engine finds the rest without
guessing. A link to a folder reaches every page under it, and a folder that holds more than one page opens with a
page that lists its own files; nothing here is left out.

The specification is [saxum_system_reference_v0.14.md](../saxum_system_reference_v0.14.md). Nothing else in this
repository binds anybody. The front page, which says what the project is and whether to care, is
[README.md](../README.md).

## The text

| question | page |
|---|---|
| what the system must be, and why | [saxum_system_reference_v0.14.md](../saxum_system_reference_v0.14.md) |
| which section owns a subject, and where each fixed list of names is defined | [SECTIONS.md](../SECTIONS.md) |
| what every rule is, how strongly it binds, and whether the system meets it | [rule_register.tsv](../rule_register.tsv) |
| which rules hold the first release, and what clears each one | [rule_gate.tsv](../rule_gate.tsv) |
| how far the document is from version 1.0 | [ROADMAP.md](../ROADMAP.md) |
| how a rule is written, numbered, and checked before it is proposed | [CONTRIBUTING.md](../CONTRIBUTING.md) |

## Reading this with a program

| question | page |
|---|---|
| how does an AI assistant working for somebody else read this | [AGENTS.md](../AGENTS.md) |
| what do the two checking programs do, and what does each flag take | [scripts/README.md](../scripts/README.md) |
| why are there drawings at all, and which section does each belong to | [figures/README.md](../figures/README.md) |

## Taking part

| question | page |
|---|---|
| how do I report an error, propose an idea, or change the text | [CONTRIBUTING.md](../CONTRIBUTING.md) |
| how do I argue with a judgment this document makes about a proposal | [reviews/README.md](../reviews/README.md) |
| how do I report a flaw that puts people at risk | [SECURITY.md](../SECURITY.md) |
| how do we work together here | [CODE_OF_CONDUCT.md](../CODE_OF_CONDUCT.md) |
| what may I do with the text, or with a system built from it | [LICENSING.md](../LICENSING.md), [LICENSE](../LICENSE) |

## What has been measured, and what was read

| question | page |
|---|---|
| what was measured of other systems, and what does the comparison say | [reference/README.md](../reference/README.md) |
| which sources does this document draw on | [reference/sources.md](../reference/sources.md) |
| what was read of this documentation by a reader who had never seen it | [docs/reports/documentation-2026-12-31.md](reports/documentation-2026-12-31.md) |

The [reference/](../reference/README.md) folder holds eleven readings of other systems, some of which measured nothing
and say so, and the proposal reviews live in [reviews/](../reviews/README.md), one file for each subject. Neither binds
anybody.

## The records

| record | what it holds |
|---|---|
| [reports/documentation-2026-12-31.md](reports/documentation-2026-12-31.md) | the two reading tests, what each asked and the score of each run; every gap with the line that failed it, and what was changed for it; then each audit that followed, by a program or by a reader who had not seen the sources the pages were written from, with its findings and the commit for every fix |

A reading test is given to a reader that has not seen the project: it gets one named page and no other, and answers the
questions a stranger would ask of it.

The result goes into [reports/](reports/), named for the day it ran, and is never edited afterward. Where a gap was
fixed, the record names the commit that fixed it.

Two of the pages above are generated rather than written: [rule_register.tsv](../rule_register.tsv) and
[rule_gate.tsv](../rule_gate.tsv) come from the text by `python3 scripts/docform.py --register`, so a change made by
hand to a row that is already there is lost by the next run. A rule newly marked not met is the exception: its gate row
has to be written by hand, naming the act that clears it, and `--register` then fills the line that row cites. The
checker refuses a not-met rule that stands in no act, so the row cannot be forgotten. The proposal reviews are generated
the same way, from the sources named in [reviews/README.md](../reviews/README.md).
