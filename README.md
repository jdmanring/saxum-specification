# Saxum Linux: the specification

Saxum Linux is a Linux distribution without systemd. Nix builds the whole system from one description, s6
starts and watches the services, and Limine is the bootloader. It has an edition with KDE Plasma 6, one with
XFCE, and one for servers, all in development. A computer keeps earlier systems, and can go back to one of them
when an update fails (section 19.7).

[![License: CC BY-SA 4.0](https://img.shields.io/github/license/jdmanring/saxum-specification.svg)](LICENSING.md)

This repository says what the system has to be, and why. **There is no release yet.** The system is developed
by one person, James Manring, with the assistance of AI tools. The first release will be an alpha for developers.

**Saxum Linux is not offered for download in any place whose law requires a system like this one to ask for or check a
person's age or identity.** It never does either. [Why it will never ask your age](reference/no-age-checks.md) shows who wants
such laws, what they did with such data before, and who refuses. Section 18.12 has the rules.

## Where to start

| you want to | read |
|---|---|
| know what the system is | the opening of [`saxum_system_reference_v0.13.md`](saxum_system_reference_v0.13.md), then sections 1 to 3 |
| know whether it is for you | sections 1, 11, and 14 |
| see where the checks stand | stage 5 in [`ROADMAP.md`](ROADMAP.md), then [`rule_register.tsv`](rule_register.tsv) |
| get the source of the system | not yet, see [below](#the-source) |
| write a part of it | section 0, which holds everywhere, then the section about your part |
| check a claim about security | section 18, then [`SECURITY.md`](SECURITY.md) |
| compare it with other systems | [`reference/specification-comparison.md`](reference/specification-comparison.md) |
| report an error or propose something | [`CONTRIBUTING.md`](CONTRIBUTING.md) |
| have an AI agent help you with it | [`AGENTS.md`](AGENTS.md) |
| argue with a judgment about a proposal | [`reviews/`](reviews/README.md) |

The text is long, and GitHub shows it without links between the rules. A web page with a table of contents, a link on
every reference, and an index is on the
[Releases page](https://github.com/jdmanring/saxum-specification/releases), together with a book as PDF.
`python3 scripts/publish.py --pdf` makes both in `build/`.

## How to read it

Every requirement is a rule with a number that never changes, such as [9.1-2]. A rule marked MUST or MUST NOT
leaves no choice. One marked SHOULD can be set aside for a stated reason, and one marked MAY permits.

- **Not met**: required, and not true of the system today
- **Checked in part**: a check ran and did not settle the rule. It is not a
  claim that nobody looked, and it is not a pass
- **Not checked**: required, and nobody has yet shown whether the system does it
- **Not decided**, in the text, marks an open question
- **Not chosen**, in the text, marks an idea that was considered and turned down, with the reason given

A state is what the text says about a rule. It is not evidence that
anybody tested the system. For that, see
[`rule_register.tsv`](rule_register.tsv), which gives every rule with
the way it was checked and the result. A result that begins with "part"
is not a pass: it says how far the reading got, and the rule is not
counted as met. The commits, scripts, and paths in it belong to the
repository where the system is built, which is private while a public
copy is being prepared. The commit numbers are those of that copy's
cleaned history.

## The source

This repository has the text and not the system. The source of the system is in the repository `saxum`, which is private
while its public copy is being prepared. That copy will have the instructions for building, and this page will lead to them.

A build waits on [nix-ninja](https://github.com/jdmanring/nix-ninja), the program that compiles the packages file by
file, so that a build that was stopped can go on. No public cache has the finished packages either, so a build
compiles nearly everything and takes many hours.

## What is here

| file or directory | what it is |
|---|---|
| `saxum_system_reference_v0.13.md` | the specification. Nothing else here binds anybody |
| `rule_register.tsv` | all rules: how strongly each binds, whether it is met, and how that was checked |
| `rule_gate.tsv` | each rule that is not met, and the one act that clears it. `python3 scripts/docform.py --gate` prints the count |
| [`SECTIONS.md`](SECTIONS.md) | which subject belongs in which section, and where each fixed list of names is defined |
| [`ROADMAP.md`](ROADMAP.md) | the way from this draft to version 1.0 |
| [`CONTRIBUTING.md`](CONTRIBUTING.md), [`SECURITY.md`](SECURITY.md) | how to report an error or a flaw, propose an idea, or change the text |
| [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) | how people work together here |
| [`reviews/`](reviews/) | proposals, what the editor thinks of each, and how to improve or rebut that judgment |
| [`reference/`](reference/) | measurements, readings, and a comparison with the specifications of other systems |
| [`scripts/`](scripts/) | two programs: one checks the text, and one makes the web page and the book |
| [`figures/`](figures/) | the drawings, as text |
| [`LICENSING.md`](LICENSING.md), [`LICENSE`](LICENSE), [`LICENSES/MPL-2.0.txt`](LICENSES/MPL-2.0.txt) | CC BY-SA 4.0 for the text and MPL-2.0 for the code, and what that means for you |

The names of other products are the trademarks of their owners. None of them has reviewed this text.
