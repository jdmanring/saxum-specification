# Storage

`storage.md`, made on 2027-01-01 from draft 0.14 of the specification.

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

One storage model for several filesystems. An update of the system and the copy of its files from before become one step
that either happens or does not. HAMMER2, the filesystem of DragonFly BSD, is the goal.

**Decided for this subject:**

- §27 has the model. It is smaller than the proposed one: a checkpoint says what it is for, and has one of four grades
  for how consistent it is. The nine kinds of snapshot in the proposal are not told apart.
- OpenZFS is the root filesystem until HAMMER2 has passed the list in §27.9. Btrfs is the second one. The installer
  still selects Btrfs, which is an open point ([27.9-3]).
- The port to Linux is a public project of its own: <https://github.com/jdmanring/linux_hammer2>. It may extend HAMMER2
  as long as DragonFly BSD can still use the volume. The port has checked the ideas it was given. Its
  [roadmap](https://github.com/jdmanring/linux_hammer2/blob/main/doc/README.roadmap.md) has them as steps, for example
  snapshots an operator can rely on, which the roadmap has as P24.
  [IO_MODEL.md](https://github.com/jdmanring/linux_hammer2/blob/main/doc/IO_MODEL.md) answers the fifteen questions
  about reading and writing, and says which one is still open.
- The program that joins an update with its checkpoint has not been started.

**What the editor thinks:**

- **I made the model smaller than you proposed**: four grades of checkpoint in place of nine kinds, and no states for a
  snapshot. I would defend the names. I am less sure about the states (11-4): I claim that two records tell everything
  after a crash, and nobody has shown it. A sequence of steps that these records cannot tell apart would prove me wrong.
- **HAMMER2 is decided, and I have a doubt about the word "flagship".** It has snapshots, compression, and checks of
  each block. OpenZFS has these too. What it has beyond them is a license that fits the kernel, and copies that several
  computers keep in step. It does not keep extended attributes yet. Say what a person at home would notice.
- **An update across two filesystems** is where I expect my rules to break. They were written with one in mind.
- **What would change my mind:** measurements on a slow disk with little memory, for all three filesystems.

## Part 2: questions of the project

- **Compare with today's port of HAMMER2.** The proposals were written before it could write to a volume. Read the
  documents of the port first.
- **Several filesystems in one update**, such as a system on ZFS and data on Btrfs: which steps in which order, and what
  happens when the power fails between them?
- **What bcachefs teaches.** Nine subjects are named and none was read.
- **Copies on a second computer**: when is a whole checkpoint better than a backup of files, in numbers?

## Part 3: open ideas

Good, and work on them helps now:

| idea | what it is | what is missing |
|---|---|---|
| 00-10 | Storage over several machines stays possible | §27.8. Whole checkpoints as a faster way for servers, after the transaction of §27.4 is built. First step: send one Btrfs checkpoint to a second machine by hand and measure what it saves |
| 02-11 | What to learn from bcachefs | §27.9. A reading of its nine subjects in reference/, so that the design of our transaction can learn from them. It waits for nothing. First step: an evening with its documentation |
| 06-11 | Six kinds of copying to another machine | §27.8. The others, for servers. With 00-10 |
| 11-14 | Trying something on a copy, and keeping or discarding it | [27.10-2]. Keeping what was tried, after early boot reads the records of §27.4. First step: the trying itself, which needs none of that |
| 11-17 | One update over several filesystems | §27.8. After two filesystems can take part. First step, written as a rule and not built: a record names the filesystem of each checkpoint ([27.4-20]) |
| 12-6 | The order of an update over several filesystems | §27.8. With 11-17 |

## Part 4: waiting

| idea | what it is | for what |
|---|---|---|
| 03-13 | It works in a data center | §27.12. When the project has such a machine or rents one. Until then release notes say "not tested" ([14-15]). First step: ask what one day of such a machine costs |
| 08-1 | Six kinds of machines, from spacecraft to data center | James decides. The closed server, with space-2. Spacecraft: no, space-68 |

## Part 5: turned down

The editor's judgment, with what speaks for each and against it. Rebut it where it is wrong.

An idea below marked (in part) is refused in part. The same number stands in part 7, accepted.

| idea | what it is | why |
|---|---|---|
| 03-15 | Where the tests are kept | For it: tests that nobody finds are not run. Against it: the implementation has named the place, and the results are published ([14-15]) |
| 04-3 | A set of thirteen documents | For it: nothing is forgotten. Against it: the same facts would stand in several places and drift apart. §27 and the plan of the storage program have the content |
| 06-5 | Space can be reserved, and the reservation has a name | For it: two programs could not promise the same space twice. Against it: of the operations that need a promise only one runs at a time ([27.4-7]), and a build, which may run beside it, cannot touch the reserve ([27.5-6]). Kept: the reserve itself ([27.5-1]) |
| 11-2 (in part) | Nine words for nine kinds of snapshots | For it: people would speak about the same thing. Against it: nobody remembers nine words, and the rules differ for four kinds. Each checkpoint says what it is for ([27.8-3]) |
| 11-4 | The states a snapshot passes through | For it: a crash in the middle is understood later. Against it: the two records of §27.4 say it already. What is prepared and not committed is cleaned up ([27.4-5]), and a deletion has the same records ([27.8-6]) |
| 11-7 (in part) | What came from what, so that age alone does not decide | A record of which came from which, inside the filesystem. For it: old and new can be told apart. Against it: the record of each generation is ours, and names the one before it (§27.4), while the PFS record of HAMMER2 keeps no field naming the snapshot it was made from. Kept: [27.8-11] to [27.8-13], which forbid deleting what another is built on |

## Part 6: given to another project

| idea | what it is | to whom |
|---|---|---|
| 01-6 | The questions and commands that every filesystem driver has to know | implementation. The names inside the program |
| 01-19 | The smallest set of commands that is enough | implementation. For step S1 of the storage program, which has no list of commands yet. The list is in a working paper |
| 02-2 | Where each file of HAMMER2 comes from, and its license | HAMMER2 port. Done, in its doc/provenance.csv |
| 02-3 | The BSD versions show that it can be moved to another kernel | HAMMER2 port. Done |
| 02-4 | Write to its authors | HAMMER2 port. |
| 02-5 | Separate what is HAMMER2 from what belongs to a kernel | HAMMER2 port. Done |
| 02-6 | Six stages from reading to everyday use | HAMMER2 port. Done up to writing and snapshots. Copies and several disks are its steps P10, P12, and P16 |
| 02-7 | A table of which part of Linux takes over which job | HAMMER2 port. Done |
| 02-8 | Fifteen questions about HAMMER2 | HAMMER2 port. |
| 02-13 | The files that prove the origin of the code | HAMMER2 port. Done, in its doc/provenance.csv |
| 03-8 | Tests for one filesystem only | HAMMER2 port. Those for HAMMER2, done |
| 03-8 | Tests for one filesystem only | implementation. For OpenZFS: too little memory for its cache, a nearly full pool, and a pool from another machine |
| 04-2 | Read and describe the existing code first | implementation. Done |
| 04-4 | How the program is divided | implementation. For step S1, with 01-19 |
| 04-9 | A folder for the work on HAMMER2 | HAMMER2 port. Done |
| 04-10 | Every piece of HAMMER2 is sorted by how well it can be moved | HAMMER2 port. Done |
| 04-13 | Which work can be done at the same time | implementation. Done |
| 04-14 | The first twenty tasks | implementation. Its own plan replaces them: steps S1 to S8 of docs/storage-engine.md. Nothing is built |
| 07-1 | A table that leads from each file to its source | HAMMER2 port. Done, in its doc/provenance.csv |
| 07-2 | Five classes for how well code can be moved | HAMMER2 port. Done |
| 07-3 | A table of the interfaces of Linux | HAMMER2 port. Done |
| 07-4 | Eight stages of the port | HAMMER2 port. With 02-6 |
| 07-5 | How to work with the authors of HAMMER2 and of Linux | HAMMER2 port. |
| 09-1 | The order of fourteen pieces of work | implementation. Done |
| 09-2 | What each of them has to show | implementation. Done |
| 09-3 | Which of them can run at the same time | implementation. Done |
| 09-4 | When an agent has to stop | implementation. |
| 10-2 | The questions that have to be answered | HAMMER2 port. |
| 12-1 | The order of the work on snapshots | implementation. Done |
| 12-8 | Twelve steps for the agent | implementation. With 04-14 |
| H-1 | HAMMER2 for Linux as a second goal of its own | HAMMER2 port. After everyday use, by its own decision |
| H-2 | Reading comes first, and nothing else until that is proven | HAMMER2 port. Done |
| H-3 | Only the current interfaces of Linux are used | HAMMER2 port. Done |
| H-4 | The port is useful without Saxum | HAMMER2 port. Step P31 of its draft |
| H-5 | A list of kernels it works with | HAMMER2 port. Step P31 of its draft |
| H-6 | How reading is built, in detail | HAMMER2 port. Done |
| H-7 | Blocks of 64 KiB on machines with small pages | HAMMER2 port. Done |
| H-9 | How writing is built, and the order of the steps | HAMMER2 port. Done |
| H-10 | Many programs at once, without errors in the locking | HAMMER2 port. Done |
| H-13 | Sending snapshots to another machine | HAMMER2 port. Its step P16. A backup does not wait for it (§27.13) |
| H-14 | A list of kinds of disks to test | HAMMER2 port. Step P27 of its draft. The encrypted disk is our request: a working paper, section 4 |
| H-15 | Rights, access lists, and encryption, one after the other | HAMMER2 port. |
| H-19 | A comparison of speed with OpenZFS and Btrfs | HAMMER2 port. Step P30 of its draft. [27.9-12] needs the result |
| H-20 | The filesystem reports its state to people and programs | HAMMER2 port. Its step P17 |
| H-22 | Fourteen subjects for the manual | HAMMER2 port. Step P31 of its draft |
| H-23 | The way into the official Linux kernel | HAMMER2 port. Put off by its own decision (doc/README.roadmap.md): a first attempt counts, so it is made when the work is finished |
| H-24 | Five grades from experimental to finished | HAMMER2 port. Its page about the status says for each ability what works, which is more than five words |
| H-25 | What may come after that: copies, encryption, several disks | HAMMER2 port. Its steps P10, P12, and P14 |
| H-27 | The order of the work | HAMMER2 port. Done |
| H-28 | Fifteen questions for a hostile review of how blocks are read and written | HAMMER2 port. |
| H-29 | Each change to the original code says whether DragonFly needs it too | HAMMER2 port. It keeps such changes for DragonFly BSD in doc/upstream/ |

## Part 7: what the specification has already

| idea | what it is | where |
|---|---|---|
| 00-1 | A model of storage that does not depend on the filesystem | §27.1 |
| 00-2 | A job for each filesystem: HAMMER2, OpenZFS, Btrfs, bcachefs, XFS, ext4 | §27.9 |
| 00-3 | Seven areas of storage, each with a life of its own | §27.2 |
| 00-4 | Space for data and space for metadata are watched separately | §27.5 |
| 00-5 | A filesystem says for each ability how well it has it | §27.3 |
| 00-6 | The filesystem is chosen by the job of the machine | §27.12 |
| 00-7 | The first result works on a finished filesystem and does not wait for HAMMER2 | §27.9. OpenZFS is the root until then |
| 00-8 | The boot files and the storage always fit together | §27.10 |
| 01-1 | The states a generation passes through, from found to deleted | §27.4 |
| 01-2 | A generation counts only when a second record confirms the first | §27.4 |
| 01-3 | What early boot does after a crash | §27.10 |
| 01-4 | Which areas are in a snapshot | §27.2, [24.5-3] |
| 01-5 | Six grades for an ability, and a list of 26 abilities | §27.3. The grades |
| 01-7 | "Written" and "safe after a power cut" are different | §27.4 |
| 01-9 | Space is kept free for repair, and how much depends on the machine | §27.5 |
| 01-10 | A generation names all its files, and they are not deleted while it exists | §27.6 |
| 01-11 | The order in which a generation, its files, and its snapshot are deleted | [27.4-6], [27.8-3], §19.8 |
| 01-12 | The boot menu passes a name, and early boot finds the rest | §27.10 |
| 01-13 | Going back is an update like any other | §27.4 |
| 01-15 | A checksum, a signature, and encryption are three things | §27.11 |
| 01-17 | Several layers, such as LVM under XFS, are as good as the weakest | [27.3-1] |
| 01-18 | Common commands do not contain the special settings of one filesystem | §27.1 |
| 02-1 | Why HAMMER2 | §27.9. And on the port's own pages, with what was measured |
| 02-9 | OpenZFS is used through its library | [11.4-1]. A program never reads output that was made for people |
| 02-10 | What Btrfs has to show, above all when space runs out | §24, §27.9 |
| 02-12 | XFS as the simple case without snapshots | §27.9 |
| 03-8 | Tests for one filesystem only | [20.9-1], [24.4-3]. The module of OpenZFS is built for each kernel, and Btrfs is read completely every month |
| 03-9 | What an attacker on the storage could do | §27.11 |
| 03-10 | Six levels of protection against changed data | §27.11 |
| 03-12 | It works on a small and slow machine | [27.12-2] |
| 03-13 | It works in a data center | §27.12. What an AI server and a company need |
| 04-1 | Eight rules that are never broken | §27.1 |
| 04-6 | The records come first, without a database | §27.4 |
| 04-8 | XFS says plainly what it cannot do | §27.9 |
| 04-11 | Before an update, the space is checked, and a refusal gives the reason | [27.5-1], [27.5-4] |
| 04-12 | One part coordinates every deletion | §27.6 |
| 05-1 | A generation has a name of its own, apart from the number Nix gives it | §27.4, [27.10-1]. The system's own record of a generation, apart from Nix's number |
| 05-2 | Seven areas of storage, by who owns them | §27.2 |
| 05-3 | Twelve steps that prepare a new generation | §27.4 |
| 05-4 | Two safe records, and only then the boot menu | [27.4-1]. Two durable records, and the boot files after them |
| 05-5 | Early boot takes only finished generations | §27.10 |
| 05-6 | Each kind of machine decides when a first start counts as good | §19.7, [19.7-8]. The common test |
| 05-7 | Going back selects an earlier state and copies nothing | [19.7-14], [27.4-6] |
| 05-8 | A kept generation protects its files | §27.6, §19.8 |
| 05-9 | Two operations never change the same records at once | [27.4-7] |
| 05-10 | Large builds have a place and a limit of their own | §27.2. Builds are a domain of their own |
| 05-11 | A table of what each failure must lead to | [27.4-5], [27.5-5] |
| 05-12 | The files of applications are not part of an update | [27.2-1] |
| 06-1 | Six grades for an ability, in detail | §27.3 |
| 06-2 | The list of 25 abilities, in detail | §27.3. The six levels, and the rule that nothing is claimed without a measurement |
| 06-3 | Each filesystem says exactly which call makes data safe | §27.4 |
| 06-6 | What the emergency reserve is for | §27.5 |
| 06-7 | An update that would use the reserve does not start | §27.5 |
| 06-10 | Nothing is called one step that is not one step | §27.3 |
| 08-1 | Six kinds of machines, from spacecraft to data center | §1, §27.12. Nine kinds of use, on ordinary computers |
| 08-2 | Five grades of filesystems | §27.12 |
| 08-3 | A place for each filesystem in these grades | §27.9 |
| 08-4 | What the choice of a filesystem depends on | §27.12 |
| 08-5 | If a filesystem cannot do what is needed, the installer says so | §27.3 |
| 10-1 | A question ends as a finding, a decision, or a test | The project's own records |
| 11-1 | A snapshot is a part of the system and not a convenience | §27.8 |
| 11-2 | Nine words for nine kinds of snapshots | §27.8. The kinds for which a rule differs |
| 11-3 | A snapshot has a name of its own and a record | §27.8 |
| 11-5 | Nine reasons to keep one | [27.8-3], [27.8-5]. A reason is recorded, and the system can say it |
| 11-6 | Somebody can hold a snapshot, and says why | [27.8-3]. A person can hold a checkpoint |
| 11-7 | What came from what, so that age alone does not decide | [27.8-4]. Age alone does not decide |
| 11-8 | Snapshots that belong together, and how exactly they fit | §27.8 |
| 11-9 | Twelve steps to make one | [27.4-1], [27.4-4], [27.5-1]. The steps whose order matters. The others are free |
| 11-10 | What a snapshot costs, now and later | §27.8 |
| 11-12 | Deleting one is an operation with records too | §27.8 |
| 11-17 | One update over several filesystems | [27.8-2]. What belongs together does not claim to be one instant |
| 11-18 | Nobody claims that two disks were captured in the same instant | §27.8 |
| 11-19 | The list of snapshots can be rebuilt when it is lost | §27.8 |
| 11-20 | One state for repair always stays | §27.8 |
| 11-21 | How each filesystem does it | §27.9 |
| 11-24 | Records of snapshots cannot be forged | §27.11. Damage is always noticed. A signature against forged records is the choice of a deployment |
| 12-4 | Eight conditions before a snapshot is deleted | §27.8 |
| 12-5 | Seven conditions before a generation is deleted | [19.8-4], [19.8-5], [27.8-3]. The conditions |
| H-12 | What exactly a snapshot promises | §27.8 |
| H-26 | Learn from OpenZFS and do not copy it | §27.1 |
| 00-2 | A job for each filesystem: HAMMER2, OpenZFS, Btrfs, bcachefs, XFS, ext4 | [27.9-16], [27.9-17]. HAMMER2 is the flagship, and may be offered as a test before it is the default |
| 00-9 | That it works is shown by failures made on purpose | [27.4-11], [27.4-13], [27.4-14] |
| 00-10 | Storage over several machines stays possible | [27.13-1], [27.13-3], [27.13-4]. Copies on another machine, with every filesystem |
| 01-5 | Six grades for an ability, and a list of 26 abilities | [27.3-7], [27.3-8], [27.3-9]. What every declaration answers, in a form for programs |
| 01-6 | The questions and commands that every filesystem driver has to know | [27.3-6], [27.3-7], [27.3-8]. The questions that each declaration answers, and the errors that it may give |
| 01-8 | A state of health for storage | [27.5-7], [27.5-9]. Space, and damage |
| 01-14 | A table of twelve failures and what each must lead to | [27.4-13], [27.4-19]. Also a damaged record |
| 01-16 | Copying to other machines has a place in the model | [27.13-1], [27.13-4] |
| 02-14 | Eleven conditions before HAMMER2 is the recommended filesystem | [27.9-4], [27.9-18], [27.9-21], [27.9-25]. The list of §27.9, completed |
| 03-1 | Tests at four levels, from the model to the disk | [27.4-11], [27.4-13], [27.4-14], [27.4-12] |
| 03-2 | Five groups of tests that every filesystem has to pass | [27.4-11], [27.9-21], [27.4-25]. Also that a rollback leaves people's files as they are |
| 03-3 | Seven ways in which space can run out | [27.4-21], [27.5-6] |
| 03-4 | The machine is stopped at fourteen points of an update | [27.4-11], [27.4-13], [27.4-14] |
| 03-5 | What has to be true after a power cut | [27.4-5] |
| 03-6 | The same operations on six filesystems give the same result | [27.4-11], [27.4-13], [27.4-14]. The same tests run on every filesystem that can hold a root |
| 03-7 | Random sequences of operations are tried | [27.4-11], [27.4-13], [27.4-14], [27.4-12]. Random sequences, compared with a simple model |
| 03-8 | Tests for one filesystem only | [27.4-21], [27.9-15]. Data and metadata run out one by one, and what OpenZFS has not shown is published |
| 03-11 | Fifteen figures for speed | [27.9-26]. The three that a person notices: an update, a deletion, and the start of a large program |
| 03-12 | It works on a small and slow machine | [27.9-12], [14-16]. A filesystem and every criterion of a release are tested on the smallest machine |
| 03-14 | Damaged and made-up input is refused | [27.9-6], [27.4-14] |
| 03-16 | Nine conditions before a filesystem is recommended | [27.9-4], [27.9-18], [27.9-21], [27.9-25]. With 02-14 |
| 04-5 | Names of different kinds cannot be mixed up | [27.4-20] |
| 04-6 | The records come first, without a database | [27.4-15], [27.4-16], [27.4-17], [27.4-20]. What a reader that did not write the record has to know |
| 04-7 | A made-up filesystem that fails on command | [27.4-11], [27.4-13], [27.4-14], [27.4-12] |
| 04-11 | Before an update, the space is checked, and a refusal gives the reason | [27.5-6], [27.5-7], [27.5-8]. The report on space, and a reserve that a build cannot use up |
| 04-15 | Ten conditions for the first finished version of the storage program | [27.4-11], [27.4-13], [27.10-2], [27.3-8] |
| 05-6 | Each kind of machine decides when a first start counts as good | [19.7-30], [19.7-31]. The services that this machine is for, and a person who has to agree |
| 05-8 | A kept generation protects its files | [19.8-12], [19.8-13]. A person can keep a generation |
| 05-10 | Large builds have a place and a limit of their own | [27.5-6], [27.5-7], [27.5-8]. A build that grows without limit must not use the space that a new generation or a repair needs |
| 05-11 | A table of what each failure must lead to | [27.4-19]. A second copy of each record |
| 05-13 | Tests that stop the machine at every step that writes | [27.4-11], [27.4-13], [27.4-14] |
| 06-2 | The list of 25 abilities, in detail | [27.3-7], [27.3-8] |
| 06-4 | A report of space with nine figures | [27.5-6], [27.5-7], [27.5-8] |
| 06-8 | Eight states of space, and what is allowed in each | [27.5-7], [27.5-9], [27.5-10]. Also "damaged" and "unknown", and what to delete |
| 06-9 | A common list of errors | [27.3-6] |
| 06-11 | Six kinds of copying to another machine | [27.13-1], [27.13-3]. The kind that a person needs |
| 07-6 | What HAMMER2 has to show in the end | [27.9-4], [27.9-18], [27.9-21], [27.9-25]. With 02-14 |
| 11-6 | Somebody can hold a snapshot, and says why | [19.8-12], [19.8-13]. And a generation |
| 11-7 | What came from what, so that age alone does not decide | [27.8-11], [27.8-12], [27.8-13]. A state that another one is built on is not deleted |
| 11-11 | Six states of pressure through snapshots | [27.5-9], [27.5-10]. Also what to delete |
| 11-13 | Going back with the filesystem's own means, without deleting newer states | [27.8-11], [27.8-12], [27.8-13] |
| 11-14 | Trying something on a copy, and keeping or discarding it | [19.11-1], [19.11-2], [19.11-3]. Trying, and then forgetting. It needs no snapshot |
| 11-15 | A snapshot that is being copied elsewhere is not deleted | [27.8-14] |
| 11-16 | A generation can move to another kind of filesystem | [27.13-4]. A copy is brought back on another kind of filesystem |
| 11-22 | Ten requirements for the filesystem's part | [27.8-14], [27.3-7] |
| 11-23 | The machine is stopped at fifteen points | [27.4-12] |
| 12-2 | What to do when the list and the disk disagree | [27.8-15], [27.8-16] |
| 12-3 | What can be reserved: data, metadata, files | [27.5-6], [27.5-7], [27.5-8] |
| 12-5 | Seven conditions before a generation is deleted | [19.8-12], [19.8-13]. The order |
| 12-6 | The order of an update over several filesystems | [27.4-9], [27.4-10]. A neighboring sentence: an older generation keeps what it relied on, also when the format gets new features |
| 12-7 | Fifteen situations that the made-up filesystem plays | [27.4-13] |
| H-8 | Disks can be exchanged with DragonFly BSD, and that is tested | [27.9-11], [27.9-17] |
| H-11 | A checker that changes nothing, and a careful repair | [27.9-7], [27.9-8] |
| H-16 | The common test suite for Linux filesystems | [27.9-5] |
| H-17 | Damaged disks and random input | [27.9-6] |
| H-18 | Disks that fail while they are in use | [27.9-22] |
| H-20 | The filesystem reports its state to people and programs | [27.5-9] |
| H-21 | Repair is explained, tried first, and confirmed | [27.9-8], [9-21] |

### The rules in full

- **[0.9-19]** (checked in part) systemd code MUST NOT be executed: not as PID 1, not as a supervisor, not as a service,
  and not as a library that a running process calls
- **[1-12]** (not met) the way from the first program to the start of the services, the emergency shell, and the whole
  way down MUST work without the dynamic C library. The build MUST list every program on that way, and MUST fail if one
  is dynamic
- **[8.2-1]** (met) an edition MUST be complete without any preset. It includes the desktop, a browser, and the everyday
  programs
- **[9-21]** (checked in part) an action that changes the system MUST say beforehand what it will change, and MUST leave
  a record. An action that cannot say it, such as "repair everything", MUST NOT be offered
- **[11.4-1]** (not met) A program MUST NOT learn a fact by reading output meant for people (§9). An interface for
  people and an interface for programs are two interfaces. Appendix B records the case against this.
- **[14-15]** (not met) the results MUST be published with the release: what was tested, on which generation and
  machine, when, and whether it passed, failed, or was not tested. They MUST also say what these tests do not show
- **[14-16]** (not met) every criterion MUST also be tested on a machine with the least memory and storage that the
  edition states ([17.7-2]). Where one fails there and passes with more memory or storage, the stated number is wrong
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
- **[19.7-8]** (met) an operator MAY confirm a generation by hand, and MAY withdraw that
- **[19.7-14]** (not met) a rollback MUST be made by selecting FALLBACKBOOT at boot. Activating an older generation does
  not replace the running kernel, and a NEXTBOOT write is not a rollback and MUST NOT be described as one
- **[19.7-30]** (not met) a deployment MUST be able to name further services that have to be ready before the test
  passes, such as the database that a server exists for. [19.7-3] does not apply to these
- **[19.7-31]** (not met) a deployment MUST be able to require that a person confirms each new generation. Until then
  the next start is FALLBACKBOOT, and the status report MUST say that a confirmation is missing. [19.7-26] does not
  restart a machine that only waits for this
- **[19.7-36]** (not met) on a BIOS machine the bootloader itself MUST hold the selection for one start. It MUST erase
  it before it starts the kernel, and MUST NOT change the structure of a filesystem for that
- **[19.8-4]** (met) CURRENT_SYSTEM, NEXTBOOT, and FALLBACKBOOT MUST NOT be removed, whatever the number says. They can
  all be one generation
- **[19.8-5]** (not met) a generation MUST be removed only when it is proved not to be one of the three. Where that
  cannot be proved, nothing is removed and the tool says so
- **[19.8-12]** (not met) a person who may change the system MUST be able to keep a generation, with a name and a
  reason. The number MUST NOT remove it. The list of generations MUST show which ones are kept, by whom, and how much
  space each holds alone
- **[19.8-13]** (not met) a removal MUST take the entry in the boot menu away first, then the checkpoints, and last what
  keeps the closure in the store. An interruption then leaves something to clean up, and never an entry that cannot
  start
- **[19.11-1]** (not met) a person MUST be able to start any kept generation so that nothing which is written during
  that session is there after the next start
- **[19.11-2]** (not met) in this mode the disks of the machine MUST NOT be written to. That includes the boot
  filesystem, the swap area, and what a filesystem repairs by itself when it is mounted. The kernel MUST refuse writes
  to the disk itself, since a filesystem that is mounted read-only does not stop every one. A removable disk that the
  person chooses for saving is not one of these disks
- **[19.11-3]** (not met) the desktop MUST show during the whole session that nothing will be kept, and MUST offer to
  save files on a removable disk
- **[20.9-1]** (checked in part) The build MUST fail if a kernel module does not build for the kernel of its generation
  or cannot be registered with it. The build does not imitate hardware. A driver that builds and then fails on a machine
  is answered by rollback (§19.7).
- **[24.4-3]** (not met) damage is noticed only when something reads the data. Every such filesystem MUST be read
  completely on a declared schedule. The present one is monthly
- **[24.5-3]** (not met) `@home` MUST stay in the snapshots. For a person without a backup that is the only way back to
  their own files
- **[27.2-1]** (met) rollback restores state that belongs to a generation. It MUST NOT touch persistent state unless a
  person asks for that explicitly (§19.7)
- **[27.3-1]** (not checked) a backend MUST NOT be reported as giving a guarantee it cannot give
- **[27.3-6]** (not met) an error of a backend MUST be passed on as one of these, with the backend's own message: no
  space for data, no space for metadata, not durable, damaged, capability missing, busy, device failed, or unknown.
  "Unknown" MUST NOT be treated as success
- **[27.3-7]** (not met) every declaration MUST answer the same questions, so that two can be compared: checkpoints,
  checkpoints that can be written, a hold on one, returning to one, which call makes data safe, space for data, space
  for metadata, limits on space, the search for damage, repair, several disks, copies to another machine, encryption,
  what an SSD is told, and what programs can use of attributes, access lists, containers, direct access, and swap files
- **[27.3-8]** (not met) a declaration MUST exist in a form that a program can read. The installer chooses by it
  ([27.9-3])
- **[27.3-9]** (not met) what was not measured MUST be declared as not measured, and counts as unavailable
- **[27.4-1]** (not met) a generation MUST count as committed only when its commit record is durable. That a command
  returned success does not show this. Only the flush that the backend declares as durable does
- **[27.4-4]** (not met) the transaction MUST make its checkpoints itself. It MUST NOT rely on something that is
  supposed to run before it
- **[27.4-5]** (not met) After an interruption at any point, recovery arrives at the previous committed generation, at
  the newly committed generation, or at an explicit recovery state. It MUST NOT arrive at an uncommitted generation as
  the normal one to boot. A generation that is only prepared is to be cleaned up and is not a boot target.
- **[27.4-6]** (not met) A generation can be a rollback target only while it is committed, its closure is in the store,
  and its checkpoints can be resolved. If the store no longer has the closure, the system MUST report the generation as
  unavailable.
- **[27.4-7]** (not met) These operations touch the same records and MUST NOT overlap: a commit, a rollback, the
  deletion of a generation, a change to what the store must keep, the deletion of a checkpoint, a repair or scrub that
  changes checkpoints, and the publication of a boot target. A build outside the reserved domains MAY continue.
- **[27.4-9]** (not met) the prepared record MUST hold the levels (§27.3) that the backend declared then. A later
  declaration MUST NOT change what an older generation promised
- **[27.4-10]** (not met) a new feature of the root filesystem's format MUST NOT be switched on while a generation is
  kept that cannot read it. The system MUST name those generations. The installer MUST create the filesystem with a
  declared list of features
- **[27.4-11]** (not met) these tests MUST be run for every filesystem that can hold a root. They MUST also be run with
  writes that fail, and with a full disk
- **[27.4-12]** (not met) they MUST be run in the same way for a rollback, for the deletion of a checkpoint and of a
  generation, and for a collection of the store. After each, everything that §19.8 and [27.8-3] protect still exists
- **[27.4-13]** (not met) before that, the program that carries out a transaction MUST be tested with an invented
  filesystem that fails on command, and with long random sequences of operations whose result is compared with a simple
  model
- **[27.4-14]** (not met) whatever reads one of these records MUST be tested with damaged and random input, and MUST
  refuse it
- **[27.4-15]** (not met) the exact form of the records MUST be written down before the first one is made, so that a
  reader can be written by somebody who has not seen the writer
- **[27.4-16]** (not met) a record MUST begin with its length and then the version of its form, so that a truncated copy
  still reports its length
- **[27.4-17]** (not met) a reader that meets a version it does not know MUST pass over that record. It MUST NOT start
  the generation, and MUST NOT delete the record or anything that could belong to it
- **[27.4-19]** (not met) every record MUST be stored twice, in different blocks of the disk, so that one damaged block
  does not take both copies. Two files with the same content are not enough where a filesystem stores equal blocks once,
  as HAMMER2 does. There every block of a copy MUST contain the number of that copy
- **[27.4-20]** (not met) every name in a record MUST say what kind of thing it names, and in which filesystem that lies
- **[27.4-21]** (not met) the tests with a full disk MUST be run one by one: without room for data, without room for
  metadata, and with the reserve in use, as far as the filesystem lets these be told apart
- **[27.4-25]** (not met) the test of a rollback MUST first write, change, and delete files in the persistent domain
  (§27.2) after the update. After the rollback every one of these files MUST be as it was just before it
- **[27.5-1]** (not met) before work that uses space recovery depends on, a transaction MUST verify that there is room
  for its metadata, its checkpoints, its commit record, and its boot files
- **[27.5-4]** (not met) a refusal MUST state its reason
- **[27.5-5]** (not met) a transaction that fails at any point MUST leave the last committed generation in authority
- **[27.5-6]** (not met) a build MUST NOT be able to use up the reserve
- **[27.5-7]** (not met) the status report (§9.2) MUST show what is total, what is free for data and for metadata, how
  many more files fit where that is limited, the reserve and whether it is complete, what kept checkpoints hold, and
  what the next transaction needs. A value that the filesystem cannot give MUST be shown as unknown
- **[27.5-8]** (not met) it MUST also name one of four states: enough; warning, when the next transaction fits and the
  one after it does not; no new generation, when the next one would touch the reserve; and recovery only, when the
  reserve is in use and nothing but a deletion or a rollback is allowed
- **[27.5-9]** (not met) it MUST also say for each filesystem whether damage was found and when all of it was last read,
  or that this is not known
- **[27.5-10]** (not met) from the state "warning" on, it MUST name the generations and checkpoints that may be deleted,
  those first that free the most space. An estimate MUST be marked as one, and an unknown value as unknown. What is
  protected MUST NOT be on this list
- **[27.8-2]** (not met) a set across several domains MUST NOT claim to be one instant unless the stack can prove it.
  That it belongs to one committed transaction is the honest claim, and it is enough
- **[27.8-3]** (not met) a checkpoint MUST carry a purpose and a retention class. It MUST be deleted only when nothing
  needs it any more: it is not current, no generation policy requires it, it is not the oldest state recovery needs, no
  person holds it, and no transaction is using it
- **[27.8-4]** (not met) age alone MUST NOT decide a deletion
- **[27.8-5]** (not met) the system MUST be able to say why a checkpoint is kept, naming each reason
- **[27.8-6]** (not met) a deletion is a transaction with the same durable records as a creation. The catalog MUST NOT
  forget a checkpoint before the backend has finished
- **[27.8-11]** (not met) a restore MUST NOT delete a checkpoint that is newer than the one it restores. The command of
  a filesystem can do that: `zfs rollback -r` destroys every snapshot in between. The restore MUST then use another way,
  such as a copy that can be written
- **[27.8-12]** (not met) before a restore changes a domain, it MUST make a checkpoint of the state that it replaces
- **[27.8-13]** (not met) a checkpoint that something else on the backend is built on MUST NOT be deleted
- **[27.8-14]** (not met) a checkpoint from which a copy is being made MUST NOT be deleted. One that the next copy to a
  named target compares itself with MUST NOT be deleted by the system itself. A person MAY give up that target, and MUST
  be told that the next copy will be a full one
- **[27.8-15]** (not met) the comparison MUST be made after each start and before each deletion. Its result goes into
  the status report (§9.2)
- **[27.8-16]** (not met) where it cannot be found out whether something still needs a checkpoint, the checkpoint MUST
  be kept
- **[27.9-3]** (not met) the installer MUST offer OpenZFS and Btrfs, and choose by what each declares. No choice is
  fixed in the code
- **[27.9-4]** (not met) the tests of §27.4 MUST pass
- **[27.9-5]** (not met) the common test suite for Linux filesystems (fstests) MUST pass, or each failure MUST be on a
  published list with its consequence
- **[27.9-6]** (not met) a damaged or invented disk MUST be refused without stopping the kernel
- **[27.9-7]** (not met) a tool MUST be able to check a filesystem without writing to it, and to name what is damaged
- **[27.9-8]** (not met) a tool that repairs MUST be started by a person. It MUST first offer to copy the files that can
  still be read, and show what it would change without writing. It MUST NOT invent data where the disk is ambiguous. It
  MUST name each file that was lost, and end with one of three results: repaired, repaired with losses, or not repaired
- **[27.9-11]** (not met) where the filesystem exists in another system too, as HAMMER2 does, a disk from there MUST be
  readable here, and one from here MUST pass the check of the other system
- **[27.9-12]** (not met) its speed MUST have been measured beside that of the root it replaces, also on a machine with
  the least memory that an edition allows and with a slow disk
- **[27.9-15]** (not met) what OpenZFS has not shown of this list MUST be published too
- **[27.9-16]** (met) a filesystem that the ruling above does not name as a root of today MAY be offered by the
  installer as a test, before it has passed the list below. That is HAMMER2. The installer MUST say then that its data
  can be lost
- **[27.9-17]** (not checked) What Linux needs and the original lacks, such as extended attributes, MAY be added to the
  format. A disk that has such an extension MUST stay usable in DragonFly BSD: it can be mounted, read, written, and
  checked there, and none of that damages a file. Where a file was changed there, Linux MUST ignore an attribute that
  gives it a privilege, and MUST report it. DragonFly BSD does not know the attribute, and cannot remove it when it
  replaces the program.
- **[27.9-18]** (not met) space that was freed MUST become usable again without a command from a person
- **[27.9-21]** (not met) it MUST have passed a test with millions of small files, builds in parallel, checkpoints that
  are kept, and deletions, on a disk that is nearly full and a machine with the least memory that an edition allows
- **[27.9-22]** (not met) a disk that fails to read, fails to write, or disappears MUST NOT stop the kernel, and MUST
  NOT damage what was already safe
- **[27.9-25]** (not met) the origin and the license of every file taken from another project MUST be recorded
- **[27.9-26]** (not met) the measurement of [27.9-12] MUST include an update, the removal of old generations, and the
  start of a large program
- **[27.10-1]** (met) what is selected at boot is a generation, by one of the two references of §0.3. A backend's own
  name MUST NOT appear in a boot entry as the thing selected
- **[27.10-2]** (not met) the bootloader does not read the root filesystem (§5.1). The selected generation MUST be
  resolved to its checkpoints in early boot, from the records of §27.4
- **[27.12-2]** (not checked) one hardware rule MUST NOT decide storage for every machine. The choice considers the
  hardware, memory, capacity, number of devices, how the machine boots, the integrity level, and rollback it needs, how
  it is maintained, and licenses
- **[27.13-1]** (not met) a backup MUST contain the persistent domain (§27.2), or the part of it that the person chose,
  the machine declaration (§17.9), and what the machine keeps outside both: the passwords, the identity (§24.7.1), and
  the networks that it knows, except where [27.13-6] leaves these out. The list of [24.5-10] names their files
- **[27.13-3]** (not met) making one MUST NOT need an ability that only one filesystem has. It MAY read from a
  checkpoint where there is one
- **[27.13-4]** (not met) it MUST be possible to restore it on another machine, and on another root filesystem than the
  one it came from. What the other filesystem cannot hold, such as extended attributes, MUST stay in the backup and MUST
  be named before the restore begins

### Ideas of other files that are named here

- **space-2**, in `space-and-resilience.md`: As few parts as possible that have to be trusted
- **space-68**, in `space-and-resilience.md`: Everything else about spacecraft and space agencies

## Part 8: the original chapters behind the ideas of parts 3 and 5

Written by other AI systems between August and December 2026. Nobody has checked every claim in them. Some have orders
to coding agents. They are quoted here and are not meant for you. Where one named an AI tool, it says "the agent" or
"the coding agent" here.

### 00-executive-architecture.md, chapter 5: Non-Goals

About 00-10. From a proposal, and not checked by this project.

~~~~markdown
## 5. Non-Goals

The first implementation MUST NOT attempt to:

- invent a replacement filesystem;
- require every backend to emulate every feature;
- hide meaningful differences in integrity guarantees;
- force OpenZFS into the GPL kernel binary;
- make bcachefs a platform dependency;
- make XFS appear to have native snapshots;
- make a Linux HAMMER2 port depend on undocumented DragonFly kernel behavior;
- make cluster-wide distributed commit semantics part of the first single-node implementation.

Distributed and clustered storage MUST remain representable in the model for future implementation.

---

## 6. Architectural Layers

```text
                           SAXUM
                             |
                +------------+-------------+
                |                          |
           Nix Lifecycle              Storage API
                |                          |
                +------------+-------------+
                             |
                    Saxum Transaction Layer
                             |
             +---------------+----------------+
             |               |                |
         Generation      Persistence      Recovery
         lifecycle       policy           policy
             |               |                |
             +---------------+----------------+
                             |
                     Universal Storage Model
                             |
                     Backend Capability API
                             |
        +----------+----------+----------+----------+----------+
        |          |          |          |          |          |
     HAMMER2     OpenZFS     Btrfs    bcachefs      XFS       ext4
```

---
~~~~

### 02-filesystem-strategy.md, chapter 12: bcachefs Research

About 02-11. From a proposal, and not checked by this project.

~~~~markdown
## 12. bcachefs Research Requirements

Do not clone bcachefs semantics into the universal API prematurely.

Study:

- versioned snapshot IDs;
- snapshot ancestry;
- transaction grouping;
- btree record versioning;
- copyGC;
- repair architecture;
- storage accounting;
- online fsck goals;
- test methodology.

The project itself describes filesystem-as-database design and versioned-key snapshot handling. citehttps://bcachefs.org/ citehttps://bcachefs.org/Snapshots/

Use those as design research, not contractual API requirements.

---
~~~~

### 03-tests-security-resources.md, chapter 19: Test Infrastructure

About 03-15. Turned down, whole or in part: 03-15. From a proposal, and not checked by this project.

~~~~markdown
## 19. Test Infrastructure

Recommended structure:

```text
tests/storage/
  model/
  api/
  transaction/
  recovery/
  crash/
  pressure/
  nix/
  security/
  benchmarks/
  hammer2/
  zfs/
  btrfs/
  bcachefs/
  xfs/
  ext4/
```

QEMU-based tests SHOULD be the default integration environment.

A filesystem test matrix SHOULD use declarative profiles describing required kernel modules, devices, filesystem creation steps, and test constraints.

The bcachefs project describes a test harness that builds kernels, launches QEMU with scratch block devices, declares dependencies and timeouts, and uses the same infrastructure in CI. That pattern is a strong reference for Saxum's integration test architecture. citehttps://bcachefs.org/

---
~~~~

### 04-coding-handoff.md, chapter 4: Required Documentation Artifacts

About 04-3. Turned down, whole or in part: 04-3. From a proposal, and not checked by this project.

~~~~markdown
## 4. Required Documentation Artifacts

Create/maintain:

```text
docs/storage/
  00-executive-architecture.md
  01-universal-storage-model.md
  02-backend-contract.md
  03-generation-transaction.md
  04-resource-reservation.md
  05-nix-integration.md
  06-boot-and-recovery.md
  07-filesystem-strategy.md
  08-hammer2-port-plan.md
  09-testing-and-fuzzing.md
  10-security-model.md
  11-capability-matrix.md
  12-open-questions.md
```

Do not remove these simply because implementation has started. The documentation is part of the product.

---
~~~~

### 06-backend-contract.md, chapter 6: Reservations

About 06-5. Turned down, whole or in part: 06-5. From a proposal, and not checked by this project.

~~~~markdown
## 6. Reservations

A reservation is a promise that the backend can satisfy a bounded operation without consuming the recovery reserve.

Reservations MUST be opaque handles with:

```text
reservation_id
backend_id
domain_id
requested_capacity
resource_dimensions
expiry_or_release_policy
capability_generation
```

The backend MAY implement the reservation with native quotas, reservations, preallocation, dataset limits, filesystem-specific free-space strategy, or conservative accounting.

Saxum MUST NOT impose a universal percentage such as 10%.
~~~~

### 06-backend-contract.md, chapter 12: Replication

About 06-11. From a proposal, and not checked by this project.

~~~~markdown
## 12. Replication

Replication capabilities MUST distinguish:

- local snapshot;
- local clone;
- incremental send/receive;
- synchronous remote durability;
- asynchronous remote replication;
- quorum-based distributed commit.

The universal model MUST remain future-proof for distributed storage without pretending that local filesystems provide it.
~~~~

### 11-snapshots-and-checkpoints.md, chapter 3: Snapshot Vocabulary

About 11-2. Turned down, whole or in part: 11-2. From a proposal, and not checked by this project.

~~~~markdown
## 3. Snapshot Vocabulary

### 3.1 Snapshot

A backend-specific immutable or checkpointed representation of a storage domain at a defined logical instant.

### 3.2 Checkpoint

The Saxum abstraction for a snapshot-like backend state that can be referenced by a transaction, generation, recovery point, replication job, or user operation.

A checkpoint MAY be implemented by a native snapshot, clone, version marker, subvolume snapshot, PFS state, LVM snapshot, or another mechanism.

### 3.3 Checkpoint Set

A named collection of checkpoints that together represent the state required for one Saxum semantic event.

Example:

```text
Generation 184
  checkpoint set G184
    SYSTEM  -> HAMMER2 checkpoint H-991
    STORE   -> ZFS checkpoint Z-441
    BOOT    -> artifact manifest B-184
```

A checkpoint set MUST specify its consistency class.

### 3.4 Generation Checkpoint

A durable checkpoint set associated with a committed Saxum generation.

### 3.5 Transaction Checkpoint

A temporary checkpoint created during PREPARE. It is not boot-authoritative until the transaction commits.

### 3.6 Recovery Checkpoint

A protected checkpoint or checkpoint set retained specifically to ensure that Saxum can recover to a known-good state.

### 3.7 User Snapshot

A snapshot explicitly requested by an administrator or user and governed by a user retention policy.

### 3.8 Replication Checkpoint

A checkpoint retained because it is a source/baseline for incremental replication or remote synchronization.

### 3.9 Ephemeral Snapshot

A temporary snapshot used for testing, staging, installation, repair, or other operations and explicitly excluded from ordinary generation retention.
~~~~

### 11-snapshots-and-checkpoints.md, chapter 5: Snapshot Lifecycle State Machine

About 11-4. Turned down, whole or in part: 11-4. From a proposal, and not checked by this project.

~~~~markdown
## 5. Snapshot Lifecycle State Machine

```text
             CREATE_REQUESTED
                    |
              capability check
                    |
                 RESERVE
                    |
                  CREATE
                    |
              VERIFY_NATIVE
                    |
          +---------+---------+
          |                   |
       FAILED             PREPARED
                              |
                         TRANSACTION
                              |
             +----------------+----------------+
             |                                 |
          COMMITTED                         ABORTED
             |                                 |
             v                                 v
          RETAINED                         DESTROY_PENDING
             |
        +----+-------+----------------+
        |            |                |
      HELD        REPLICATING       DELETABLE
        |            |                |
        +------------+                v
                                  DESTROYING
                                      |
                                   DESTROYED
```

A backend deletion MAY be asynchronous, but Saxum MUST track the semantic state independently of whether the backend has completed physical reclamation.
~~~~

### 11-snapshots-and-checkpoints.md, chapter 8: Snapshot Lineage

About 11-7. Turned down, whole or in part: 11-7. From a proposal, and not checked by this project.

~~~~markdown
## 8. Snapshot Lineage

The Saxum snapshot catalog MUST retain ancestry information where the backend provides it or where ASTL can derive it.

Lineage MUST support:

- parent/child relationships;
- branch/fork identification;
- clone origin;
- generation ancestry;
- replication ancestry;
- safe garbage collection decisions.

A snapshot MUST NOT be declared deletable merely because it is older than a retention threshold. The catalog MUST first evaluate all dependency edges.
~~~~

### 11-snapshots-and-checkpoints.md, chapter 17: Branching and Clone Operations

About 11-14. From a proposal, and not checked by this project.

~~~~markdown
## 17. Branching and Clone Operations

The universal model SHOULD support:

```text
clone(snapshot)
branch(snapshot)
promote(clone)
discard(branch)
```

These operations MUST expose dependency semantics.

OpenZFS provides writable clones from snapshots and explicit clone promotion; such features are a useful reference model for the universal interface, but the ASTL API MUST remain backend-neutral. 

HAMMER2 writable/snapshot/PFS behavior MUST be validated during source archaeology before native semantics are advertised as satisfying `clone` or `promote`.
~~~~

### 11-snapshots-and-checkpoints.md, chapter 21: Cross-Backend Snapshot Sets

About 11-17. From a proposal, and not checked by this project.

~~~~markdown
## 21. Cross-Backend Snapshot Sets

If a generation spans multiple backends, Saxum MUST create a logical checkpoint set with one `transaction_id`.

Example:

```text
TX-551
  HAMMER2 SYSTEM checkpoint H-19
  OpenZFS STORE checkpoint Z-88
  XFS BOOT manifest B-551
```

The transaction coordinator MUST record completion and durability state for every component.

If one component cannot complete:

- the transaction MUST remain uncommitted;
- any prepared checkpoints MUST be discoverable for cleanup/recovery;
- the previous committed generation MUST remain authoritative.
~~~~

### 12-snapshots-handoff.md, chapter 13: Cross-Backend Commit

About 12-6. From a proposal, and not checked by this project.

~~~~markdown
## 13. Cross-Backend Commit

For a multi-backend checkpoint set:

```text
prepare all
  ↓
durabilize all
  ↓
validate all
  ↓
write Saxum PREPARED
  ↓
write Saxum COMMIT
  ↓
publish boot generation
```

The coordinator MUST store the backend capability assumptions used when preparing the transaction. A future backend software change MUST NOT silently reinterpret an old committed transaction as if it had different guarantees.
~~~~
