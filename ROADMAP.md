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
- Stage 5, by `rule_register.tsv`. Of 1,259 rules, 277 are met, 723 are
  not, 130 have been checked in part, and 129 have not been checked.
- Stage 6, by nobody. A stage closes only on a reading of this file, and
  no stage after 4 has a program that would notice it going back.

## Why the 723 are not met

Each rule the register marks not met stands under a paragraph of the
specification that says what is missing. Read that way, they fall into
eight causes, and each cause is a piece of work rather than a rule:

| what clears it | rules |
|---|---|
| one machine built and started | 274 |
| the first release, built twice and signed | 76 |
| a second machine, a graphics card, and what only hardware shows | 64 |
| a package this project writes and gets wrong | 64 |
| the earlier inner life that a step carries forward | 47 |
| what another project decides or builds | 32 |
| nothing started yet | 164 |
| the words of the text itself | 2 |

The first two are the same work: a machine that starts is what a release
is signed from. A rule in the fourth row is not a missing feature but a
fault in what exists, and it is the only row that a reader who is not
building this can act on now.

This is a reading of the text, not a measurement, and no program keeps it
current: a new rule with no paragraph of its own would go into no row.

## What is left, in the order it is done

Each piece below names the work, what it needs, and whose act it is. The
order is not the order of importance but the order in which one piece
makes the next smaller.

### The set that 1.0 needs

723 rules are not met and most of them do not stand in the way of a first
release. Stage 5 says the rules that the first release needs come first,
and that set has never been written down. Until it is, every list of what
is left is unbounded, and a reader cannot tell a rule that waits for the
machine from one that waits for nothing.

This is the one decision in the plan that is not technical. It ends as a
list of rule numbers in this file. Every rule not on that list stands
deferred with a reason, and stops being counted as work in progress.

### The desk work: 52 rules

Needs the tree and this document, and no machine. The act is the session
that keeps this document.

| what its check needs | rules |
|---|---|
| a reading of this tree or document | 32 |
| a check named as something else | 18 |
| no check named (18.12-11, 18.12-15) | 2 |

Each ends in one of three ways: as passed, as checked in part with what
the run did not cover, or as not met with a paragraph beside the rule. A
reading that finds the system wrong does not clear a row. It moves the
row to not met and files the fault under the next heading.

### The words of the text: 2 rules

Two rules that became not met in the last pass are wrong in the words
rather than in the system. [9-19] rests on fifteen statements that say
"every service" where the population differs, and [18.1-2] on a row of
the first table that has no counterpart in the second. The act is an edit
to the specification, and the row closes with it.

### The faults in what exists

These need a change to the system, and each is recorded beside its rule.
They are the ones a reader can act on without building anything:

- the size of a clock jump is printed to a oneshot with no logger, so
  nothing keeps it ([3.8-10])
- `-4` was dropped from the chronyd command line and nothing says why,
  on a system that has IPv6 ([23.2-13])
- three files outside the bootloader tag build their own `limine.conf`
  ([5.1-7])
- [0.7-37] was reworded to `several deaths` from a count, to satisfy a
  rule of prose, which may have weakened a declaration of a number
- no decision on disk says that neither package cache belongs in
  `substituters`; only the deferral beside it says the cache has no
  address

### One machine, built and started: 274 rules

Needs the maintainer's hardware and a Zen 4 target, which is decided. The
act is the implementation session. This is the largest single cause, and
everything after it depends on it.

### The first release, built twice and signed: 76 rules

Needs the machine above, and a second build of the same paths for
[18.3-27]. It is the same work as the machine, seen from the other end.

### The reviews that a run cannot close: 57 rules

Their check is a review at each change or release. These are not backlog
and cannot be finished: they hold for as long as the project makes
releases. The only task the plan has for them is to say where the review
is recorded, so that a reader can find the last one.

### Not in this plan

A second machine, a graphics card, and the generic processor set. All
three wait for the first machine to start, and that order is not open.

There are no dates. One person maintains the project.

The stages overlap, and none of them closes the door on a new idea. One that arrives late is numbered,
reviewed, and checked like every other.

After 1.0, a change of a rule names its number and its reason, and stands in the list of changes at the front of
the next version.
