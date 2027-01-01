# Saxum Linux: the specification

Saxum Linux is a Linux distribution without systemd. Nix builds the whole system from one description, s6 supervises the
services, and s6-rc starts them in the order of a graph compiled when the system is built; Limine is the bootloader.

Section 25 takes every part of systemd in turn and records what replaces it, or why it is out of scope here.

Three editions are in development: KDE Plasma 6, XFCE, and server. A machine keeps its earlier generations, so an update
that goes wrong is undone by starting one of them (section 19.7).

[![License: CC BY-SA 4.0](https://img.shields.io/github/license/jdmanring/saxum-specification.svg)](LICENSING.md)

This repository says what the system has to be, and why. **There is no release yet**, and nothing has run on real
hardware; this is draft 0.14 of the text.

The system is developed by one person, James Manring, with the assistance of AI tools. The first release of the system
will be an alpha for developers. The goal is a desktop that would replace Windows or macOS without asking the person to
adapt (section 22.9).

## Age and identity checks

Saxum Linux is not offered for download where the law requires an operating system to ask a person's age or to check who
they are. It asks no one's age and checks no one's identity.

[Why it will never ask your age](reference/no-age-checks.md) shows who wants such laws, what was done with such data
before, and who refuses; section 18.12 has the rules.

## Where to start

| you want to | read |
|---|---|
| know what the system is | the opening of [`saxum_system_reference_v0.14.md`](saxum_system_reference_v0.14.md), then sections 1 to 3 |
| know whether it is for you | sections 1, 11, and 14 |
| see where the checks stand | stage 5 in [`ROADMAP.md`](ROADMAP.md), then [`rule_register.tsv`](rule_register.tsv) |
| get the source of the system | not yet, see [The source](#the-source) |
| write a part of it | section 0, which holds everywhere, then the section about your part |
| check a claim about security | section 18, then [`SECURITY.md`](SECURITY.md) |
| compare it with other systems | [`reference/specification-comparison.md`](reference/specification-comparison.md) |
| report an error or propose something | [`CONTRIBUTING.md`](CONTRIBUTING.md) |
| have an AI agent help you with it | [`AGENTS.md`](AGENTS.md) |
| argue with a judgment about a proposal | [`reviews/`](reviews/README.md) |

GitHub shows the whole specification as one page, and a reference such as [9.1-2] does not lead to the rule it names;
search the page for it, brackets included.

The [Releases page](https://github.com/jdmanring/saxum-specification/releases) has the last published draft as a web
page, with a table of contents, a link on every reference, and an index, and as a book in PDF. Both are the draft that
the Releases page names, and neither is a release of the system.

`python3 scripts/publish.py --pdf` makes both in `build/`.

## Start

Nothing can be installed yet. There is no release of the system, and the source of the system is in a private
repository, so no command here builds or starts it.

What this repository holds is the text and the two programs that check it, and the only command a reader can run is the
one that writes the web page and the book:

```sh
python3 scripts/publish.py --pdf
```

That needs Python 3 and nothing else for the page, and Graphviz and WeasyPrint for the book; where Nix is installed it
fetches those two. It writes `build/saxum-0.14.html` and `build/saxum-0.14.pdf`, and prints the number of headings,
index entries and unmet rules as it goes. If it fails, [scripts/README.md](scripts/README.md) says what each flag does
and which program it needs.

## How to read it

Every requirement is a rule with a number that never changes, such as [9.1-2]. A rule marked MUST or MUST NOT
leaves no choice. One marked SHOULD can be set aside for a stated reason, and one marked MAY permits.

- **Not met**: required, and not true of the system today
- **Checked in part**: a check ran and did not settle the rule. It is not a
  claim that nobody looked, and it is not a pass
- **Not checked**: required, and nobody has yet shown whether the system does it
- **Not decided**, in the text, marks an open question
- **Not chosen**, in the text, marks an idea that was considered and turned down, with the reason given

A state is what the text says about a rule. It is not evidence that anybody tested the system.
[`rule_register.tsv`](rule_register.tsv) has one row for each rule, and says how it was checked and what came of it.

Most rows are readings of the source rather than runs of a system. A row that names neither a check nor a result is
refused by the checker. A result that begins with "part" is not a pass: it says how far the reading got, and the rule is
not counted as met.

The text came first. The system is built to it, so where the system does not do
what a rule asks, the rule stays in place and the register says it is not met.

## What has been run

In virtual machines, and never on real hardware: the server edition has been installed and started, on a plain disk and
with its root on OpenZFS, and the OpenZFS root came back from a power cut taken during writes.

The live medium booted as a BIOS CD and as a UEFI disk, and opened its desktop; an install from it restarted with the
medium gone.

Those runs used systems built before this draft was finished, in places with files changed by hand to match the text, so
each proves a mechanism rather than an edition. No system has been built from the present text.

## The source

This repository has the text and not the system. The source of the system is in the repository `saxum`, which is private
while its public copy is prepared.

That copy will have the instructions for building, and this page will lead to them. The commits, scripts, and paths that
the register cites belong to it, and its commit numbers are those of the public copy's cleaned history.

A build waits on [nix-ninja](https://github.com/jdmanring/nix-ninja), the program that compiles the packages file by
file, so that a build that was stopped can go on. No public cache has the finished packages either, so a build compiles
nearly everything; a full build has not been timed here.

## What is here

| file or directory | what it is |
|---|---|
| [saxum_system_reference_v0.14.md](saxum_system_reference_v0.14.md) | the specification. Nothing else here binds anybody |
| [rule_register.tsv](rule_register.tsv) | all rules: how strongly each binds, whether it is met, and how that was checked |
| [rule_gate.tsv](rule_gate.tsv) | each rule that is not met, whether the first release waits for it or it can wait past, the kind of act that clears it, and the line of the text that describes it. `python3 scripts/docform.py --gate` prints the count |
| [`SECTIONS.md`](SECTIONS.md) | which subject belongs in which section, and where each fixed list of names is defined |
| [`ROADMAP.md`](ROADMAP.md) | the way from this draft to version 1.0 |
| [`CONTRIBUTING.md`](CONTRIBUTING.md), [`SECURITY.md`](SECURITY.md) | how to report an error or a flaw, propose an idea, or change the text |
| [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) | how people work together here |
| [`reviews/`](reviews/README.md) | proposals, what the editor thinks of each, and how to improve or rebut that judgment. Its [README.md](reviews/README.md) lists every file |
| [`reference/`](reference/README.md) | measurements, readings, and a comparison with the specifications of other systems. Its [README.md](reference/README.md) names each page |
| [`scripts/`](scripts/README.md) | two programs: one checks the text, and one makes the web page and the book. Its [README.md](scripts/README.md) says what each flag does |
| [`figures/`](figures/README.md) | the drawings, as text for Graphviz, and the section each one belongs under |
| [`docs/`](docs/README.md) | the map of this documentation, every page by the question it answers, and the records of reading it with no knowledge of it |
| [`LICENSING.md`](LICENSING.md), [`LICENSE`](LICENSE), [`LICENSES/MPL-2.0.txt`](LICENSES/MPL-2.0.txt) | CC BY-SA 4.0 and MPL-2.0 for the text, MPL-2.0 for the code, and what that means for you |

## License

**You may build a system from this specification, sell it, and license it as you like.** The text is under CC BY-SA 4.0
and under MPL-2.0, and you may take it under either, so you may copy it, change it and sell it.

When you publish a changed copy you name the author, link this source, and say what you changed, and it stays under the
license you took it under. A block of code that you copy from the text stays under MPL-2.0. [LICENSING.md](LICENSING.md)
says which license covers what.

The names of other products are the trademarks of their owners. No owner of any of them has reviewed this text.
