# The way to version 1.0

This is about the document. The system is built elsewhere and has versions of its own.

| stage | it is finished when | state |
|---|---|---|
| 1. One correct text | each requirement is stated once, in the present tense, with a permanent number | finished with 0.9 |
| 2. Nothing left out | every idea that reached the project, and everything that other specifications do better, is in the text, planned, or turned down with a reason | written, under review |
| 3. Everything can be found | a register has all rules, a list has all terms, and every document says what it is for | nearly finished |
| 4. The published form | the web page and the book have been used with a keyboard alone, with a screen reader, on a telephone, and on paper | both are made. The trials are open |
| 5. Checked against the system | every rule has a check that was seen to fail when the rule is broken, and its last result is recorded | begun. The rules that the first release needs come first |
| 6. Final | reviewers who did not work on the text have read all of it, and no open question is left by accident | not started |

What each stage rests on today, so that a reader can test the claim and
not take it:

- Stages 1 and 3, by `scripts/docform.py`. It reports a rule with no
  number, a number used twice, a term defined in two places, and a
  register that no longer matches the text.
- Stage 2, by `scripts/docform.py --unmet` for what is required and not
  true yet, and by hand for what was turned down, which `reviews/` holds.
- Stage 4, by `python3 scripts/publish.py`, which writes the page and
  checks every reference that it makes. That it works for a screen reader
  and on paper is not checked by a program. The trials are read by nobody,
  and are not written down here yet.
- Stage 5, by `rule_register.tsv`. Of 1,259 rules, 277 are met, 715 are
  not, 118 have been checked in part, and 149 have not been checked.
- Stage 6, by nobody. A stage closes only on a reading of this file, and
  no stage after 4 has a program that would notice it going back.

## Why the 715 are not met

Each rule the register marks not met stands under a paragraph of the
specification that says what is missing. Read that way, they fall into
seven causes, and each cause is a piece of work rather than a rule:

| what clears it | rules |
|---|---|
| one machine built and started | 274 |
| the first release, built twice and signed | 76 |
| a second machine, a graphics card, and what only hardware shows | 64 |
| a package this project writes and gets wrong | 58 |
| the earlier inner life that a step carries forward | 47 |
| what another project decides or builds | 32 |
| nothing started yet | 162 |

The first two are the same work: a machine that starts is what a release
is signed from. A rule in the fourth row is not a missing feature but a
fault in what exists, and it is the only row that a reader who is not
building this can act on now.

This is a reading of the text, not a measurement, and no program keeps it
current: a new rule with no paragraph of its own would go into no row.

There are no dates. One person maintains the project.

The stages overlap, and none of them closes the door on a new idea. One that arrives late is numbered,
reviewed, and checked like every other.

After 1.0, a change of a rule names its number and its reason, and stands in the list of changes at the front of
the next version.
