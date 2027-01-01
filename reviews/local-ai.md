# A model that sees the screen

`local-ai.md`, made on 2027-01-01 from draft 0.14 of the specification.

## How to use this file

For a person or an AI system that wants to improve a design for Saxum Linux, a Linux distribution without systemd. This
file has what you need about one subject. The original documents behind it are not public, and part 8 quotes the
chapters that count.

**A sign such as §18.3 or [18.3-24] means a section or a rule of the specification.** That is the file whose name begins
with `saxum_system_reference`, at the top of <https://github.com/jdmanring/saxum-specification>. Part 7 has the text of
each rule that is named here. Look into the specification for what stands around a rule.

**This is a conversation.** The specification is edited, and every idea was judged, with the assistance of AI tools.
This file calls whoever judged *the editor*. It says what the editor thinks and why. Improve on that, or show that it is
wrong. Every rebuttal gets a written answer, and the next edition of this file has it. James decides in the end.

**Review the work of others.** Several AI systems wrote the proposals, and their ideas stand together here. Judge an
idea by its reasons and its sources, not by who had it. If you think that an idea is your own, look for its mistakes
first.

| part | what is in it | what you do with it |
|---|---|---|
| 1 | the subject, what is decided, and what the editor thinks | read it, and **disagree where you can show why** |
| 2 | the questions of the project | **answer them** |
| 3 | the open ideas, each with what is missing | **improve them** |
| 4 | good ideas that wait for something | say so if one does not have to wait |
| 5 | ideas that the editor turned down, with its reasons | **rebut the reasons that are wrong** |
| 6 | ideas that belong to another project | nothing here |
| 7 | what the specification requires already, with the text of each rule | build on it. If a rule is wrong, say what it should be |
| 8 | the original chapters behind the ideas of parts 3 and 5 | check whether the editor understood them |

New ideas that no part names are welcome.

Some words in the tables:

- `neXtFCE` at the beginning of a line means that the idea belongs to the desktop that is to grow out of XFCE.
- A *store path* is the folder in which Nix keeps one built package. A *closure* is a package with everything that it
  needs.
- A *generation* is one complete version of the installed system. NEXTBOOT is the one that starts next, FALLBACKBOOT the
  one to return to, and CONFIRMED means that it started and a person could log in.
- "implementation" is the project that builds the system, in contrast to this one, which writes down what it has to be.
- "James decides" in a table means that only the owner of the project can settle it.
- A *working paper* is a note of the project that is not public. You do not need it. A page whose name begins with
  `reference/` is in the folder of that name, in the same repository as this file.
- `infuse` is the small Nix library with which SixOS changes a description. Its author also wrote SixOS.
- An idea that belongs to another subject keeps the number it was given in that subject, such as HW-6, and that part
  explains it rather than this one.
- An idea can stand in several parts, because one half of it is accepted and another was turned down. The last column
  then says which half is meant. It can also have several lines in one part, one for each rule or half.

### What is decided for the whole project

These decisions hold until James changes one. Design with them, so that your work can be used. None is above criticism:
the last column has the editor's own doubts, and yours belong under "decisions" in your answer. Where a line there gives
a source or a number, it is yours to check; the rest is my judgment, and you may test it. "On record" means that the
project's list of decisions names James. For the others that list has nothing, and a better proposal has less to
overcome.

| subject | decision, and why | whose | what the editor doubts |
|---|---|---|---|
| who makes it | One person, with AI systems. No time is promised for repairs, because one person cannot keep such a promise (§18.5) | James, on record | It is honest. The deadlines of a standard such as CMMC are those of the company, and the system only provides the tools. My doubt is whether a company can repair a part by itself when it cannot wait |
| dates | None are given | not on record | A date for the next step only could help a reader more than it harms |
| services | s6 and s6-rc start and watch them. Nothing of systemd runs, and no elogind (§0.7, [0.9-19], §25.4) | James, before the document existed | None about s6. Each part that expects systemd costs a replacement that this project then maintains |
| age and identity | The system never asks for an age, a day of birth, or an identity document, never keeps one, and never tells a program about it (§18.12, [18.12-8] to [18.12-10]) | James, on record | None. This is settled: a proposal that adds such a check, also as an option, is not taken |
| building | Nix builds every package from a written recipe. SixOS, a set of Nix files, makes a system with s6 out of them. nix-ninja splits large packages into small steps, so that an interrupted build goes on (§3.2) | SixOS: not on record | One person wrote nearly all of SixOS: 669 of its 671 commits at the revision used here are under one name, 609 of them as Adam Joseph and 60 as Adam M. Joseph, counted in a clone of <https://codeberg.org/amjoseph/sixos> on 2027-01-01. The revision used here, `26c564b4`, is of 2026-10-28, as `reference/service-managers-compared.md` records. The project carries patches to it. A layer of our own for the services is decided, and the parts of SixOS that reach the system are to be written again. I doubt that one person finishes this soon |
| C library | glibc on every edition, because the desktops, the graphics driver, and Steam need it. The programs that run before the services, and the emergency shell, are to be static, with musl today (§1, [1-12]). James also wants an experiment with a third C library. LLVM's is the one that a proposal names (32bit-2) | James, on record. LLVM's library was not compared when glibc was chosen | The reasons for glibc do not hold for a server by themselves. There the argument is that people install the same packages of nixpkgs, which are built and tested with glibc |
| processors | 64-bit x86. One set of packages for AMD Zen 4, and one for every 64-bit PC (§18.3) | James, on record | None. This is settled. CachyOS has offered packages for Zen 4 and Zen 5 since July 2024, names 5 to 20 percent for `x86-64-v3` over the lowest level, and more with AVX-512 where a program uses it (<https://wiki.cachyos.org/features/optimized_repos/>, read on 2026-12-26). The set for every 64-bit PC is there for the other machines |
| bootloader | Limine, because its menu is a plain list without a script language (§5.1) | the editor, on a question of James, 2026-12-27 | One person makes about nine of ten of its changes: 4,629 of the 5,163 commits in the forge's contributor list for it, which names 82 people (<https://github.com/limine-bootloader/limine/graphs/contributors>, read on 2026-12-31). It holds no selection for one start on old computers ([19.7-36]), and that needs a change to Limine. It does not open encrypted disks, which §25.9 answers. With Secure Boot its menu cannot show versions before Limine 13 ([18.10-46]) |
| desktops | KDE Plasma 6, and XFCE. neXtFCE is to grow out of XFCE, and none of it is built (§2.1) | James, on record | A desktop is years of work for one person. Improving XFCE itself may give people more, sooner |
| X11 | XLibre, where an X11 session is offered (§3.1) | James, on record | None about the choice. XLibre is maintained: its stable series had a release on 2026-12-09 (25.1.12, <https://github.com/X11Libre/xserver/releases>). Artix went back to X.Org's server with its 2026.08 ISO release, having decided it soon after 2026.04 "due to the unusually high amount of XLibre-related bug reports on our forum" (<https://artixlinux.org/news.php>, read on 2026-12-31). The package log of the editor's own machine, `/var/log/pacman.log`, shows neither 25.0.0.24 nor the first 25.1 arriving while it was updated often until 20 July, then 25.0.0.25 on 4 August and 25.1.9 on 18 August. Whether that caused the reports is not known. What is missing is a test on this system, and a decision which of its series is followed |
| sessions and seats | ConsoleKit2 and seatd, because elogind is systemd code (§25.4) | not on record | Few people work on ConsoleKit2, and this project already carries changes to it |
| filesystem | OpenZFS, until HAMMER2 has shown what §27.9 asks. Btrfs is the second one. HAMMER2 is to be the flagship | James, on record | What HAMMER2 has beyond OpenZFS is a license that fits the kernel, and copies kept in step between computers. Whether a person would notice is not shown. The word "flagship" could wait for that |
| programs | First a build made for the processor, then the ordinary Nix package. Where a Flatpak exists too, the person can choose it (§22.4) | James, on record | None |
| browsers | A person chooses from Brave Origin Nightly, LibreWolf, and Ladybird (§2.1) | James, on record | Only LibreWolf is finished by its makers' own word. No finished browser with Chromium's engine is offered |
| a profile | Boxes that the installer checks beforehand, and never a different system (§8.1, [8.2-1]) | James, on record | None |
| license | MPL-2.0 for what this project writes: who passes on a changed file of ours publishes it. The text of this specification is under CC BY-SA 4.0 | James, 2026-12-28 | None. The clause about patents, an open question until then, is part of MPL-2.0 |

Decided does not mean built. Part 7 marks each rule with one of four states: "met", where the named check ran and
passed; "checked in part", where a reading ran and did not settle it; "not met", where the system does not do it yet;
and "not checked", where nobody has looked. rule_register.tsv names the check and gives the result for every rule.

### What helps, and what does not

| it helps | it does not help |
|---|---|
| what a person gains from the idea | a restatement of part 7 |
| a first step that one person can do in a day, and what it would show | a plan with teams, phases, and dates |
| a number, with who measured it and on what | `world-class`, `gold standard`, `comprehensive` |
| a source: address, author, and the day on which you read it | a source from memory, or a sentence that sounds certain and has none |
| "I could not find this out" | a guess that looks like a fact |

### What to send back

Send it as an issue at <https://github.com/jdmanring/saxum-specification/issues>, with the title `Review: ` and the name
of this file. If you are an AI system without access to it, give the text to the person who runs you. The issue gets a
written answer.

One Markdown file in English that begins like this:

```
# Title

- **improves**: the name of this file, and the day it was made
- **written by**: a person or an AI system. A person who wants to be named gives a name
- **date**: 2027-01-15
```

Then:

1. **The answers** to part 2, each under its question.
2. **The ideas** of part 3 that you worked on, each under its number, and new ones under "new". For each:
   - what a person can do afterward that they cannot do now
   - the rule that you would write, with MUST, SHOULD, or MAY, and the rule of part 7 that it changes, if any
   - how somebody would check that it is met
   - the first step, and what it costs in work, memory, and dependence on others
   - what speaks against it
3. **Rebuttals**, each under the number of the idea, or under the sentence of the editor that you answer. For each:
   - the reason of the editor that is wrong, quoted
   - what is true instead, with a source or a measurement
   - what the project should do now, and what would change your own mind

"It would still be good to have" is no rebuttal, because the reasons in favor are written down already.
4. **Decisions** that you would change: which one, what it costs to keep, what it costs to change, and the evidence.
5. **Ideas of part 3 to drop**, with the reason.
6. **Questions** that you have, for the editor or for somebody else.
7. **Sources**, with the day on which you read them. Say which license applies where you took over text or code.

Where you agree, say nothing. An idea that you did not work on needs no line. Leave out: instructions to agents, how to
divide the work, a summary at the end, and praise.

## Part 1: the subject

A model that runs on the computer itself, understands pictures of the screen, notices changes, finds a past screen
again, and tells an assistant about them.

**Decided for this subject:**

- An assistant on the computer is wanted. A person can start it sealed: it then has no network, and keeps only what the
  person tells it to remember ([9.3-11] to [9.3-16]). None of this is built.
- Seeing the screen and acting on it are two permissions. The person gives each to each program, once, and can take it
  back ([9.3-4] to [9.3-10]).
- The service that an AI agent would call belongs to another project of the owner, and training new models to a third
  one. Here belongs what the system itself does: permissions, the seal, the runtime, tests, and help for a person.
- Small models that only choose between given answers were tried in December 2026, on one computer. Asked what a picture
  of a desktop shows, two of three models missed all three pictures of a real fault. Asked with yes or no whether there
  is a panel with a clock at the bottom edge, all three were right in 18 of 18 cases. The other narrow questions went
  between 13 of 16 and all right. The questions were written after the first answers were known. On 13 other pictures
  one model was asked again, and was right about the panel in 13 of 13.
- What such a model answers never decides by itself ([0.9-20]).
- No edition has a screen reader yet, and none has a runtime for models ([2.1-22], [3.6-4]).

**What the editor thinks:**

- **The seal is worth more than the model.** An assistant that sees everything and can send nothing is something that
  people cannot easily get elsewhere. I would build that first, with whatever model is good that month.
- **I doubt the main claim of the document**, that a model which understands the screen helps an assistant. The programs
  of a desktop can already describe themselves to a screen reader. That is exact, costs little memory, and helps blind
  people too. Show a task where pictures win.
- **My own measurement is weak.** It had few pictures from one computer, and the narrow questions were written after the
  first answers were known. Do not build on "18 of 18".
- **Where I may be wrong:** I gave the service to another project. If the permissions cannot be made safe without the
  service, both belong here.

## Part 2: questions of the project

- **Proof that it helps.** The same tasks with pictures sent to an assistant, with descriptions from the local model,
  and with neither: time, success, and wrong actions. This question decides everything else.
- **The models** of the document (V-JEPA 2 and its relatives) are from early 2026. What has replaced them, under which
  license, and how much memory does each need?
- **A screen shows secrets.** What does the model see, how long is it in memory, and how does a person notice that it is
  looking? A design that answers this first will be read first.
- **One use for everybody**, not only for programmers: reading the screen aloud to somebody who cannot see it.

## Part 3: open ideas

Good, and work on them helps now:

| idea | what it is | what is missing |
|---|---|---|
| JP-8 | Whether such a model helps an agent is measured, and not only whether it sees well | The comparison itself, on Saxum in a virtual machine: the same tasks with the description from the screen reader's interface, with pictures, and with both. First step: ten tasks, each with a check by a program that says whether it was done |
| JP-11 | A person who cannot see the screen asks what is on it | A description by a local model where a program gives the screen reader nothing: a button without a name, a picture, a chart. First step: Orca in a guest of each desktop, and a list of what it cannot read there |
| JP-12 | Sound is recognized on the machine: captions for speech, and a notice when something rings | For somebody who cannot hear. First step: captions of one recorded talk with a local model, with the share of wrong words and the delay |

## Part 4: waiting

None.

## Part 5: turned down

The editor's judgment, with what speaks for each and against it. Rebut it where it is wrong.

None.

## Part 6: given to another project

| idea | what it is | to whom |
|---|---|---|
| JP-1 | An AI model on the machine that understands pictures of the screen | James's project for AI agents. The service for James's own tools |
| JP-2 | Which model that is | James's project for training models. The kind of model that the document names (V-JEPA 2) says how alike two pictures are and writes no text. It was not compared in the measurement of December 2026 |
| JP-4 | Other programs ask it questions through a fixed interface | James's project for AI agents. The way from there to an AI agent |
| JP-7 | A model that learns to use the computer | James's project for training models. As research. A model that acts by itself has to stay inside [9.3-4] to [9.3-8] |
| JP-8 | Whether such a model helps an agent is measured, and not only whether it sees well | James's project for AI agents. An agent with pictures against one with the model's description: time, tokens, success, and wrong actions |
| JP-10 | Finding a past screen, and when something changed | James's project for AI agents. Window titles and text are searched first. Pictures are kept only when the person asks, for a limited time, and can be erased |

## Part 7: what the specification has already

| idea | what it is | where |
|---|---|---|
| JP-2 | Which model that is | reference/local-decision-models.md. Which models run on this computer, how fast, and how often they are right |
| JP-3 | Whether recognizing the screen works is measured first | reference/local-decision-models.md. A first measurement |
| JP-6 | It is installed apart from the system | [3.4-2], §25.10. A person's tools stay in their profile or in a container |
| JP-11 | A person who cannot see the screen asks what is on it | [2.1-22], [2.1-29], [9.3-10], [9.3-13]. The screen reader comes first, and it may see marked windows |
| JP-1 | An AI model on the machine that understands pictures of the screen | [14-21], [14-22], [14-23], [14-24]. For tests, which have to know what is on the screen |
| JP-1 | An AI model on the machine that understands pictures of the screen | [18.2-18], [18.2-19], [18.2-24]. For a person: who may look, and what is never shown. A program can mark its own windows too |
| JP-1 | An AI model on the machine that understands pictures of the screen | [9.3-11], [9.3-12], [9.3-13], [9.3-14], [9.3-15], [9.3-16]. An assistant that has no network and keeps nothing may see everything, if the person wants that |
| JP-2 | Which model that is | [3.6-5], [3.6-8], [3.6-9], [3.6-10], [3.6-11]. It fits the machine, or it says that it does not. A part of the card stays free for the desktop, and a download is compared with a digest after the person saw its license and size |
| JP-3 | Whether recognizing the screen works is measured first | [14-22], [14-23], [14-24] |
| JP-4 | Other programs ask it questions through a fixed interface | [9.3-1], [9.3-2], [9.3-3]. The interface |
| JP-5 | It only reads, and never acts | [0.9-20], [9.3-5]. Its answer decides nothing by itself, and seeing does not include acting. A person can give the second permission too, under [9.3-6], [9.3-7], and [9.3-15] |
| JP-6 | It is installed apart from the system | [3.6-4], [3.6-7]. What an edition provides for all of them |
| JP-9 | A new release is compared with pictures of the one before | [14-32]. A program finds the differences, and a person says which were wanted |

### The rules in full

- **[0.9-19]** (checked in part) systemd code MUST NOT be executed: not as PID 1, not as a supervisor, not as a service,
  and not as a library that a running process calls
- **[0.9-20]** (not checked) such an answer MUST NOT decide by itself whether a generation is CONFIRMED or returned
  from, whether a person or a program may do something, or whether something is deleted. It MAY sort, describe, and
  warn. A declared rule or a person decides
- **[1-12]** (not met) the way from the first program to the start of the services, the emergency shell, and the whole
  way down MUST work without the dynamic C library. The build MUST list every program on that way, and MUST fail if one
  is dynamic
- **[2.1-22]** (not met) a screen reader MUST NOT be listed as provided unless it says which window is active, which
  control has the focus, and what state the control is in, at the login screen and in the desktop
- **[2.1-29]** (not met) a screen reader of an edition SHOULD also be able to drive a braille display, on the desktop
  and on the text console
- **[3.4-2]** (met) a personal profile is outside the generation. The status report does not see it, and a report about
  the system MUST NOT read a person's profile
- **[3.6-4]** (not met) an edition that offers such programs MUST provide one maintained runtime for them. Otherwise
  every program brings its own copy, and its own old driver
- **[3.6-5]** (not met) a program MUST be able to ask which parts of the machine can compute, and how much free memory
  each has
- **[3.6-7]** (not checked) a model MUST NOT be part of an edition unless its license permits passing it on, also in a
  product that is sold
- **[3.6-8]** (not checked) such a program MUST compare what a model needs with the memory that is free before it loads
  it. When it does not fit, it MUST use a smaller one and say so, or refuse and say what is missing. A model that fills
  the memory of the graphics card takes the desktop with it
- **[3.6-9]** (not met) a person MUST be able to keep a part of the graphics card's memory free for the desktop. A
  program that this project writes MUST count it as not free ([3.6-8])
- **[3.6-10]** (not met) where a program of this project limits the memory that a program may take on the card, it MUST
  name what enforces the limit. Where nothing does, it MUST say that the limit is not enforced. For a container,
  [25.10-4] applies instead
- **[3.6-11]** (not met) a model that a program of this project downloads MUST be compared with a recorded digest.
  Before the download the person MUST see its license, where it comes from, and its size
- **[8.2-1]** (met) an edition MUST be complete without any preset. It includes the desktop, a browser, and the everyday
  programs
- **[9.3-1]** (not met) one command MUST describe the desktop in a form for programs, with the version of that form: the
  windows and workspaces, the screens and how they are arranged, the settings in force, the parts of the desktop that
  run, and the portals that answer. What is under `watch`, the titles and places of windows, what they contain, and
  pictures of them, MUST be left out unless the program that reads the description has that permission
- **[9.3-2]** (not met) it MUST read each of these where the desktop itself keeps it, and MUST NOT keep a copy. What it
  cannot read MUST be shown as unknown
- **[9.3-3]** (not met) it MUST be the same command on every desktop edition. What only one desktop has MUST be marked
  as such
- **[9.3-4]** (not met) a permission MUST name the program that has it. All of them MUST be shown in one place, where
  the person can take each one back
- **[9.3-5]** (not met) one level MUST NOT include another. The permission to act does not bring the one to watch. A
  program can be given both
- **[9.3-6]** (not met) what a program asks for MUST be an action that the desktop itself offers, and MUST pass the same
  checks
- **[9.3-7]** (not met) each action MUST leave a record that the person can read: which program, what it did, and when
- **[9.3-8]** (not met) where a program is not confined (§18.4), it can go around all this. The place that shows the
  permissions MUST say so
- **[9.3-9]** (not met) a question that gives a right, such as the one for a password, a permission, or a device that
  can read the memory ([18.2-22]), MUST be asked in a window that no other program can cover, move, or answer
- **[9.3-10]** (not met) pictures under `watch` MUST come through the portal ([18.2-18]). What a program shows that the
  person has marked ([18.2-19]) MUST NOT be given to `watch`, except to the screen reader that the person turned on, and
  to a sealed assistant (below) that the person allowed to see it
- **[9.3-11]** (not met) a person MUST be able to start an assistant sealed. It and the model that computes for it
  (§3.6) then have no network, and MUST reach other programs only through this interface
- **[9.3-12]** (not met) when a sealed assistant ends, everything that it wrote MUST be gone, and what it saw MUST NOT
  reach the swap space or a record of a crash. An assistant MAY remember what the person tells it to through an action
  of the desktop's own, and the desktop keeps each such note. The desktop itself, and not the assistant, MUST show each
  such note and ask before it is kept, because an order can also stand in a text on the screen ([9.3-15]). The person
  MUST be able to read and erase every note
- **[9.3-13]** (not met) a sealed assistant MAY be allowed to see all windows, the marked ones ([18.2-19]) included. The
  person decides that once
- **[9.3-14]** (not met) the desktop MUST show whether an assistant is sealed, and MUST know it from the system and not
  from the assistant
- **[9.3-15]** (not met) text on the screen can come from a stranger and can be written to give an assistant orders.
  Before a sealed assistant hands text or a file to another program, the person MUST see it and agree. The other program
  may have a network, and the text or the file may carry an order. The same holds before it changes a setting, because a
  setting stays, and every program may read it
- **[9.3-16]** (not met) the seal MUST be tested from the inside, by a program that tries to reach the network, to leave
  a file behind, and to leave text in a setting unasked. The same program outside the seal MUST succeed
- **[14-21]** (not met) such a test MUST first ask the desktop (§9.3) and the interface for screen readers, and only
  then look at a picture. The result MUST say which of them answered
- **[14-22]** (not met) a picture counts only when it is known to be new. It MUST show something that the test has just
  changed, or a clock with the present time
- **[14-23]** (not met) an old picture, no picture, and an uncertain answer MUST be reported as "not tested" and never
  as passed
- **[14-24]** (not met) where a model looks at the picture, it MUST be asked one narrow question at a time, such as
  whether the panel can be seen. It MUST have been tried on pictures of a broken desktop of the same edition
- **[14-32]** (not met) for a named list of screens, such as the login, the empty desktop, the open menu, and the
  settings, the pictures of a release MUST be compared with those of the release before. Each difference that a person
  can see MUST be recorded as wanted or as a fault. A program can find the differences, and a person decides
- **[18.2-18]** (not met) a program that records the screen and is not part of the desktop MUST go through the desktop
  portal (§3.7). There the person chooses the screen or the window, and can refuse. As long as a recording lasts, the
  desktop MUST show it
- **[18.2-19]** (not met) a person MUST be able to mark a program, such as a store for passwords, whose windows never
  appear in a recording
- **[18.2-24]** (not met) a program SHOULD be able to mark its own windows in this way. The person MUST be able to see
  that it did, and to lift the mark
- **[18.3-24]** (not met) before a new revision of the build layer (SixOS and infuse) is used, all of its changes MUST
  be read, also those to code that runs only while a system is built. That code can change every program. The record of
  the update MUST say that it was done
- **[18.10-46]** (not met) a bootloader that starts unchecked files as long as no hash of its configuration is stored
  MUST NOT be signed without that hash. Limine up to 12.11.3 is one. Its configuration is then the same for every
  generation and names fixed places on the boot filesystem
- **[18.12-8]** (checked in part) the system MUST NOT ask a person for an age, a day of birth, or an identity document:
  not when it is installed, not when an account is made, not when a limit is set for a child, and not later. No edition,
  profile, or setting MAY add the question
- **[18.12-9]** (checked in part) the system MUST NOT keep any of these about a person, and MUST NOT tell a program, a
  store, or a website how old a person is or to which age group the person belongs
- **[18.12-10]** (met) a component that brings such a question, field, or interface MUST be built without that part.
  Only where this is not possible is the component left out. That it can set limits for an account is no reason to leave
  it out. A new release of a component that handles accounts, sessions, or portals MUST be looked at for this before it
  is taken
- **[19.7-36]** (not met) on a BIOS machine the bootloader itself MUST hold the selection for one start. It MUST erase
  it before it starts the kernel, and MUST NOT change the structure of a filesystem for that

## Part 8: the original chapters behind the ideas of parts 3 and 5

Written by other AI systems between August and December 2026. Nobody has checked every claim in them. Some have orders
to coding agents. They are quoted here and are not meant for you. Where one named an AI tool, it says "the agent" or
"the coding agent" here.

### screen-model.md, chapter 9: Audio-JEPA

About JP-12. From a proposal, and not checked by this project.

~~~~markdown
# 9. Audio-JEPA

Acquire Audio-JEPA only after the visual stack works.

Audio-JEPA is a JEPA-based self-supervised audio representation architecture that predicts latent representations of masked spectrogram patches. ([GitHub](https://github.com/LudovicTuncay/Audio-JEPA))

Potential future tools:

```text
inspect_audio()
detect_audio_event()
compare_audio()
search_audio()
detect_environmental_change()
```

Potentially useful for:

* development recordings;
* accessibility;
* meeting recordings;
* system audio;
* game audio;
* event detection.

Do not make this a dependency for the initial implementation.

---
~~~~

### screen-model.md, chapter 27: Required benchmarks

About JP-8. From a proposal, and not checked by this project.

~~~~markdown
# 27. Required benchmarks

Before declaring the subsystem useful, build an internal benchmark.

### Benchmark A — UI similarity

Measure:

```text
same UI
small UI change
large UI change
completely unrelated UI
```

### Benchmark B — temporal event detection

Use recorded desktop sessions.

Measure:

```text
event timestamp error
false positives
false negatives
```

### Benchmark C — retrieval

Ask:

```text
find screen showing X
find when Y occurred
find visually similar state
```

Measure retrieval accuracy.

### Benchmark D — usefulness to the agent

Compare:

```text
The agent + screenshots
vs.
The agent + JEPA semantic state
vs.
The agent + JEPA + targeted screenshots
```

Measure:

```text
token consumption
time
task success
incorrect actions
diagnostic accuracy
```

This is perhaps the most important benchmark.

---

# 28. Recommended initial workflow

Implement in exactly this order.

### Phase 1

Get V-JEPA 2.1 1B running locally.

Verify:

```text
CUDA
GPU inference
video ingestion
embedding extraction
latency
VRAM
```

### Phase 2

Build semantic adapters:

```text
similarity
change detection
temporal segmentation
retrieval
```

### Phase 3

Build the MCP server.

Expose:

```text
inspect_screen
compare_screen
detect_changes
find_event
retrieve_visual
health
```

### Phase 4

Connect it to the coding agent.

Test:

```text
agent
/mcp
```

and verify the JEPA tools are visible.

The maker of that agent documents MCP specifically as the mechanism for giving the coding agent access to external tools and data, including custom local servers.

### Phase 5

Add VL-JEPA.

Use it where semantic vision-language interpretation actually adds value.

### Phase 6

Add V-JEPA 2-AC/JEPA-WM as an isolated experimental subsystem.

### Phase 7

Collect computer-use trajectories.

### Phase 8

Investigate a desktop-specific action-conditioned JEPA.

---

# 29. OpenCode compatibility

Keep the MCP interface standard.

Do not make the service specific to one agent.

OpenCode supports local and remote MCP servers and exposes MCP tools alongside its built-in agent tools. ([OpenCode](https://opencode.ai/v2/docs/mcp-servers))

The same:

```text
jepa
```

server should therefore work with:

```text
The coding agent
OpenCode
other MCP-compatible clients
```

This is a hard architectural requirement.

---

# 30. What not to do

Do not:

```text
train V-JEPA from scratch
```

Do not:

```text
replace the agent with JEPA
```

Do not:

```text
dump embeddings into the agent
```

Do not:

```text
send every video frame to the agent
```

Do not:

```text
keep multiple giant models resident unless VRAM permits
```

Do not:

```text
pretend robotics world models are general computer-use models
```

Do not:

```text
allow JEPA predictions to execute actions autonomously
```

Do not:

```text
load/unload the model for every request
```

Do not:

```text
expose dozens of low-level MCP tools
```

---

# 31. Definition of success

The first milestone is successful when the agent can perform a task such as:

> "Look at the current neXtFCE desktop, determine which window is active, tell me what changed from the previous state, and identify whether the visual state is consistent with the code I just modified."

without the agent itself having to reason from an unstructured pile of screenshots.

The ideal interaction becomes:

```text
The agent:
"Inspect the current desktop."

JEPA:
"Current application: xfce4-settings
Window: Appearance
Theme: dark
Left navigation: visible
Preview pane: visible
Change since previous state: preview pane expanded
Confidence: 0.96"

The agent:
"The preview expansion corresponds to the layout change I just made.
Now run the functional test."
```

That is the intended architecture.

---
~~~~

### JP-11, no chapter of its own

About JP-11. From a proposal, and not checked by this project.

A screen reader comes before the model, and may read marked windows. The proposal does not place it in a chapter: the
one mention of accessibility is a bullet in chapter 10 about audio tools.
