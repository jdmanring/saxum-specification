# Building and packages

`build-and-packages.md`, made on 2027-01-01 from draft 0.14 of the specification.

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

One design for how Saxum is built, packed, delivered, and taken back, and a plan for using computers that cost nothing
to build it. The idea that carries both: one description of all packages, from which the system, its boot entry, and its
list of contents follow.

**Decided for this subject:**

- Nix does the building, and large programs are split into small steps by nix-ninja (§3.2).
- A person gets one command in plain words over Nix (§3.4.2). Its words come from the package tools of Void Linux
  (XBPS). Nix stays the only thing that builds packages and knows what each one needs.
- A computer of somebody else that builds for us never holds a key that an installed system trusts ([18.3-25] to
  [18.3-28]).

**What the editor thinks:**

- **The best idea here is the index of packages (IBP-2).** Without it, a person who adds one program loses the simple
  update. I would build it before anything else on this page.
- **I turned down packages in XBPS's own format**, because a second database of what is installed can disagree with the
  first. I am sure of that for a machine with both. I did not examine XBPS as a pure form of delivery, with no database
  on the machine. If that is what you meant, show how it would work.
- **Free building services are the weakest part.** What a stranger builds has to be compared with a build of our own, so
  the help is smaller than it looks. A package that builds bit for bit the same twice would change that.
- **Where I may be wrong:** I trust nix-ninja to keep large builds resumable. It is this project's own fork, so it is
  one more thing that one person maintains. I have no number for what it saves over a whole release.

## Part 2: questions of the project

- **The index of packages (IBP-2).** XBPS has a list of finished packages that a machine reads without computing
  anything. Nix evaluates recipes on the machine instead. Known: Nix can fetch a package by its store path. FlakeHub
  offers the same idea ("Nix doesn't need to evaluate the flake reference"). nixpkgs publishes a list of packages and a
  list of store paths with each version of its channel. **What has to be in each line of our index, and how large is it
  for all of nixpkgs?** Show it with 20 programs.
- **One added program and the update.** [19.3-2] lets a machine take a published system without evaluating, but only
  while its owner has added nothing. **How can a machine join a published system with ten added programs from the index,
  so that it is one generation, goes back as one, and evaluates nothing?** Name the rule that has to change, [0.6-7] for
  example.
- **One program newer or older than the system.** A person wants a security fix for one program before the next release,
  or wants to keep an old version. Known: the graphics driver is loaded into the program, and different versions of the
  C library or of libwayland can make that fail (nixpkgs issue 31189). **How far apart may the two be, and how can a
  machine find out beforehand that it will not work?**
- **systemd in ordinary packages.** No systemd code may run here ([0.9-19]). nixpkgs has D-Bus built with it. **Of 100
  well-known desktop programs, how many bring a systemd path from the public cache?** The answer decides how useful the
  public cache is to us.
- **A second build of the most important parts ([18.3-49]).** Known: `nix build --rebuild` builds a package again and
  compares. For a package that came from the public cache this already is a second builder. It cannot help where we
  changed the package. **Which of the parts in [18.3-49] can be compared with the public cache, and what is the cheapest
  second computer for the rest?**
- **Free building time.** Only for the question above. Offers are in chapter 1 of `remote-build-farm.md` in part 8, and
  that list is from August. **Which of them can build gcc once a month, without a public repository and without a
  bill?** Give the address, the limits, and the day on which you read them.

## Part 3: open ideas

Good, and work on them helps now:

| idea | what it is | what is missing |
|---|---|---|
| IBP-2 | The words and the checks of Void Linux's package tools (XBPS), with Nix doing the work | The other half of XBPS: a signed index of finished packages, made from Nix at each release. With it a machine finds, adds, updates, holds, and takes back one program without evaluating Nix. Today one added program ends the simple update of [19.3-2]. First step: make such an index for 20 programs, and add one of them from it |
| RBF-1 | A list of all services that offer free building time | Only those that can do the second build of [18.3-49]. Some need no public repository. First step: check the offers again, and build one package on one of them |

## Part 4: waiting

| idea | what it is | for what |
|---|---|---|
| IBP-15 | Machines for development and machines for releases are kept apart | James decides. For our own: the key that signs releases does not lie on a machine that builds. First step: James decides where the keys lie |
| IBP-21 | Free computers from a university are asked for once there is something to show | A university can be asked when a second machine builds and its hours have been counted. First step: serve the cache to other machines |
| IBP-26 | Other processors, such as ARM and RISC-V | James decides. When James calls the present platform finished. First step: none before that. What would have to change is marked already ([1-11]) |

## Part 5: turned down

The editor's judgment, with what speaks for each and against it. Rebut it where it is wrong.

An idea below marked (in part) is refused in part. The same number stands in part 7, accepted.

| idea | what it is | why |
|---|---|---|
| IBP-2 (in part) | The words and the checks of Void Linux's package tools (XBPS), with Nix doing the work | The repository half only: files in XBPS's own format, and its programs beside Nix. For it: the tools exist and are tested. Against it: that form needs a second database of what is installed, which the document itself forbids. Kept: the command and its checks, which are in [3.4.2-1] to [3.4.2-8], and the index, which waits above |

## Part 6: given to another project

| idea | what it is | to whom |
|---|---|---|
| IBP-13 | Packages are built by Nix, and large ones are split by nix-ninja | implementation. The document wants releases that can also be built without nix-ninja. [3.2-3] refuses that for a large package: a build that is interrupted would lose everything. What stays of it: a few small packages are built both ways before each release and compared |
| IBP-14 | One interface for every machine that helps to build | implementation. It chooses the machines and the tools. [18.3-25] to [18.3-28] protect the result |
| IBP-24 | Build one thin path through all layers first | implementation. We suggest building the storage program along one such path first, on Btrfs. Its plan has another order today |
| RBF-3 | A scheduler that never spends money | implementation. The smallest form needs no program: machines that cost nothing are listed first, and one that costs money has a limit |
| RBF-4 | A program that proposes updates and adapts the patches | implementation. It has a design of the program, which does not run today |

## Part 7: what the specification has already

| idea | what it is | where |
|---|---|---|
| IBP-1 | One description of all packages, from which everything else follows | §3.2.7, §0.4. A package, a generation, and a file each have one identity, and the store path is it |
| IBP-3 | What is built, what is shipped, and what is installed are three separate things | [3.4.2-6], [18.3-28]. One package system for the person. What is built, shipped, and installed is the same data in three roles. A format of its own for shipping: IBP-2 |
| IBP-4 | One record that ties together the system, its storage, and its boot files | §0.3, §19.7, §27.4. The record is described there, and is not built |
| IBP-5 | A new system counts as good only after it has shown that it works | §19.7. One trial start, then a return without a person |
| IBP-6 | Data that belongs to a program is listed, with what happens to it when the system goes back | [19.7-16], [27.2-1] |
| IBP-7 | Programs, the system, and people's data can go back separately | [24.5-2], [19.7-14]. The system and people's files go back separately |
| IBP-8 | A snapshot is made at a moment that means something, and not by the clock alone | [27.8-3], [27.8-4] |
| IBP-9 | An update is prepared, checked, activated, and only then made permanent | §0.8, §19.3, §19.7 |
| IBP-10 | A fixed contract between the boot menu and the system | [5.1-3], [27.10-2]. The boot entry names a generation, and early boot finds its storage |
| IBP-12 | Decisions about storage are made above the filesystem | [27.1-1], §27.8 |
| IBP-13 | Packages are built by Nix, and large ones are split by nix-ninja | [3.2-3]. The splitting |
| IBP-17 | A cache for development and one for releases, each with its own key | [18.3-9], [18.3-14]. Each source of packages has its own key and purpose |
| IBP-18 | Old systems and their files are deleted together, in the right order | [19.8-4], [19.8-13], [27.4-7] |
| IBP-19 | Every system and every package comes with a list of what is in it | §9.1. For services |
| IBP-20 | The installer installs a system that is already known to work | [17.7-9], [17.9-4]. The medium carries finished systems |
| IBP-22 | Every file can be traced to its source | [18.3-2], §18.5. Where a source comes from is recorded |
| IBP-23 | The machine checks its own health before an update is made permanent | §19.7 |
| IBP-25 | Joining the parts does not create a new authority | [0.1-1], §0.6, §27.1. One owner for each authority |
| IBP-27 | A record of each system: when it ran, and whether it passed | §0.3, §19.7. Which system ran, and whether it passed its test |
| IBP-28 | A person does not need to know how it works inside | §17.8, §9, [22.7-7] |
| IBP-2 | The words and the checks of Void Linux's package tools (XBPS), with Nix doing the work | [3.4.2-1], [3.4.2-2], [3.4.2-3], [3.4.2-4], [3.4.2-5], [3.4.2-6], [3.4.2-7], [3.4.2-8]. One command in plain words, over Nix |
| IBP-2 | The words and the checks of Void Linux's package tools (XBPS), with Nix doing the work | [23.2-16]. A missing library is found by the build and not by a person |
| IBP-4 | One record that ties together the system, its storage, and its boot files | [19.10-1], [19.10-2], [19.10-3]. Where a system came from, and what changed between two of them |
| IBP-6 | Data that belongs to a program is listed, with what happens to it when the system goes back | [19.7-21]. A rollback is not complete while data stays behind that the older program cannot read |
| IBP-6 | Data that belongs to a program is listed, with what happens to it when the system goes back | [19.7-23], [19.7-24]. A service says where its data lies, and the copy from before the update is offered |
| IBP-11 | What HAMMER2 has to show before it is used in earnest | [27.9-4], [27.9-5], [27.9-6], [27.9-7], [27.9-9], [27.9-8], [27.9-10], [27.9-11], [27.9-12], [27.9-13], [27.9-14], [27.9-15] |
| IBP-15 | Machines for development and machines for releases are kept apart | [18.3-25], [18.3-26], [18.3-27]. For machines of others |
| IBP-16 | The source, the recipe, the machine, and the result are trusted separately | [18.3-25], [18.3-26], [18.3-27], [18.3-28] |
| IBP-17 | A cache for development and one for releases, each with its own key | [18.3-25], [18.3-26], [18.3-27], [18.3-28]. What outside machines build goes to a cache that no installed system trusts |
| IBP-19 | Every system and every package comes with a list of what is in it | [3.4.2-1], [18.5-5], [18.5-6], [18.5-7]. For packages, with what each one needs |
| IBP-22 | Every file can be traced to its source | [18.5-5], [18.5-6], [18.5-7] |
| IBP-22 | Every file can be traced to its source | [18.3-48]. Which machine built it, and how |
| IBP-24 | Build one thin path through all layers first | [18.3-41]. One package goes the whole way, from a machine that built it to another one that starts with it and goes back |
| IBP-26 | Other processors, such as ARM and RISC-V | [1-11]. What holds only for x86-64 says so |
| IBP-27 | A record of each system: when it ran, and whether it passed | [0.3-12], [9-21]. When it ran, and what a change will change |
| IBP-28 | A person does not need to know how it works inside | [3.4.2-6]. Also in the terminal |
| IBP-29 | The parts that everything else rests on are checked more strictly | [18.3-49]. Built twice for each release, or named in the notes |
| RBF-2 | Finished packages are first tested in one cache and then published in another | [18.3-25], [18.3-26], [18.3-27], [18.3-28]. The separation of a cache for tests from the public one. Which company hosts it is the implementation's choice |
| RBF-5 | The same package is built at two places and compared | [18.3-29], [18.3-30] |
| RBF-5 | The same package is built at two places and compared | [18.3-39]. An unexplained difference stops the signature |

### The rules in full

- **[0.1-1]** (checked in part) All later sections MUST take their meaning from this section only. A later section MUST
  NOT redefine or override it.
- **[0.3-12]** (not met) each entry of ACTIVATION_HISTORY MUST carry the time at which it was made and the kernel's
  identifier for that boot (§3.8). Otherwise nobody can say later which system ran at a given hour
- **[0.6-7]** (met) A generation MUST NOT be created unless the Nix evaluation, every derivation, and the compilation by
  s6-rc have succeeded. A partial result MUST NOT be kept as a generation.
- **[0.9-19]** (checked in part) systemd code MUST NOT be executed: not as PID 1, not as a supervisor, not as a service,
  and not as a library that a running process calls
- **[1-11]** (checked in part) a rule, a check, or a patch that holds only for x86-64 MUST say so. A check that meets
  another processor MUST fail with that reason
- **[1-12]** (not met) the way from the first program to the start of the services, the emergency shell, and the whole
  way down MUST work without the dynamic C library. The build MUST list every program on that way, and MUST fail if one
  is dynamic
- **[3.2-3]** (checked in part) a build that is interrupted MUST keep what it finished. Nix resumes only between
  derivations, so an expensive package is split until each compiled file is a derivation of its own. A build of such a
  package that cannot be resumed MUST be refused
- **[3.4.2-1]** (not met) each generation MUST contain a list of its packages, made when it is built: name, version,
  description, license, size, files, which other packages of the generation it needs, and whether the machine
  declaration names it. The step that makes the record of [18.5-5] MUST make it too, so that the two cannot differ
- **[3.4.2-2]** (not met) about the machine, the command MUST answer from that list and from the machine declaration.
  About the programs of the person who runs it, it MUST ask that person's profile and Flatpak, and MUST mark them as
  theirs. It MUST NOT keep a record of its own
- **[3.4.2-3]** (not met) before it changes something, the command MUST say what is added, replaced, and removed, how
  much is downloaded, what has to be compiled here, and whether a restart is needed. Then it asks
- **[3.4.2-4]** (not met) a program for the machine MUST be added to the machine declaration. One for a single person
  goes into that person's profile or comes as a Flatpak. The command MUST say which of the two it is doing. An account
  that may not use the Nix daemon (§18.10) can only have the Flatpak, and the command MUST say so
- **[3.4.2-5]** (not met) a question about the running system MUST be answered without a network, and in less than a
  second
- **[3.4.2-6]** (not met) in its own texts the command MUST NOT use the words that [22.7-7] forbids, or show a store
  path that nobody asked for. It shows the name of a package as it is
- **[3.4.2-7]** (not met) asked why a program is here, the command MUST answer in one sentence: a person asked for it,
  it belongs to the edition, or another program needs it. For the last it MUST name the whole way back to what a person
  or the edition named. The list of [3.4.2-1] MUST therefore also say which packages the edition names
- **[3.4.2-8]** (not met) before it removes a program, the command MUST say what goes with it and what needs it, and
  that the person's own files stay
- **[5.1-3]** (met) an entry MUST be a complete system: a kernel, an initramfs, and a command line. The command line
  MUST name the generation by the path of its init program
- **[8.2-1]** (met) an edition MUST be complete without any preset. It includes the desktop, a browser, and the everyday
  programs
- **[9-21]** (checked in part) an action that changes the system MUST say beforehand what it will change, and MUST leave
  a record. An action that cannot say it, such as "repair everything", MUST NOT be offered
- **[17.7-9]** (met) an installer MUST lay down a closure that is already present in the environment it is running from,
  and MUST NOT build or fetch during an install
- **[17.9-4]** (checked in part) A medium MUST carry every closure it can install, because §17.7 forbids acquiring one
  during an install.
- **[18.3-2]** (checked in part) A package that this project makes itself, because nixpkgs lacks it, is built under the
  same rules. Where its source comes from MUST be recorded.
- **[18.3-9]** (met) every source of built packages MUST be named in §18.2, with its purpose and the public key that its
  contents are verified against. Adding one is a trust decision, like adding a package repository
- **[18.3-14]** (not met) The private half of a key that others trust MUST have a recorded custody arrangement: where
  the copies are, who may read them, how a copy is checked without printing it, and how to recover. A backup alone is
  not that.
- **[18.3-24]** (not met) before a new revision of the build layer (SixOS and infuse) is used, all of its changes MUST
  be read, also those to code that runs only while a system is built. That code can change every program. The record of
  the update MUST say that it was done
- **[18.3-25]** (not met) such a machine MUST NOT hold a key that an installed system trusts
- **[18.3-26]** (checked in part) what it built MUST be kept in a cache of its own, and no installed system MAY be
  configured to use that one
- **[18.3-27]** (not met) a path that it built MUST NOT be signed for a release unless a machine of this project built
  the same path with the same result
- **[18.3-28]** (not met) trust in a source, in a recipe, in a machine that builds, and in a finished package are four
  decisions. The record of each MUST say which of the four it is. A trusted machine does not make an unread source good
- **[18.3-29]** (not met) for each package of a release it MUST be recorded whether it was built twice with the same
  result, built twice with a difference whose cause is known, built twice with one that is not, or built once
- **[18.3-30]** (not checked) a package that was built once MUST NOT be called reproducible
- **[18.3-39]** (not met) a package that was built twice with a difference whose cause is not known MUST NOT be signed
  for a release
- **[18.3-41]** (not met) before a cache is offered to other people, a machine that did not fill it MUST have fetched a
  package from it, started with that package in a new generation, and gone back. The record of the release MUST say
  which machine that was. Nobody else would notice a cache that only its writer can read
- **[18.3-48]** (not met) for each package of a release it MUST be recorded which machine built it, with which version
  of Nix and which of its experimental features, and whether it was split (§3.2). It MUST be possible to list everything
  that one machine built. When somebody has broken into a machine, that list is what has to be built again
- **[18.3-49]** (not met) the compiler, the linker, the C libraries, the kernel, the first program, the bootloader, Nix,
  and the filesystem that holds the root SHOULD be built twice for each release. A fault in one of these is in
  everything. The release notes MUST name those that were built once
- **[18.5-5]** (not met) a published image MUST come with a list of every package in it, with name, version, source,
  digest, and license, in SPDX or CycloneDX
- **[18.5-6]** (not met) the list MUST name the revision of the definition that the image was made from
- **[18.5-7]** (not met) what came without source, such as firmware and the NVIDIA driver, MUST be in the list and
  marked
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
- **[19.3-2]** (not met) a machine whose owner has not changed its definition MUST take the system exactly as it was
  published. The command MUST NOT evaluate or build anything there. What belongs to one machine is read when it starts
  (§17.9). A published system therefore carries the early drivers for every machine, like a medium ([5-3])
- **[19.7-14]** (not met) a rollback MUST be made by selecting FALLBACKBOOT at boot. Activating an older generation does
  not replace the running kernel, and a NEXTBOOT write is not a rollback and MUST NOT be described as one
- **[19.7-16]** (not met) Where a new version of a service changes its stored data so that the older version cannot read
  it, the update MUST say so before it is activated, and a copy of that data SHOULD be kept until the generation is
  CONFIRMED. The menu that performs a rollback cannot warn anybody.
- **[19.7-21]** (not met) After a rollback the status report (§9.2) MUST name each service whose data its older version
  cannot read. While there is one, the rollback MUST NOT be called complete.
- **[19.7-23]** (not met) a service whose stored data changes its form with its version MUST declare where the data
  lies, and which versions can read it
- **[19.7-24]** (not met) while [19.7-21] names a service, the system MUST offer to bring back the copy that [19.7-16]
  asks for. It MUST first say when the copy was made, and that everything written since then is lost. A person starts
  this. Where no copy was kept, it MUST say so before the older generation starts
- **[19.7-36]** (not met) on a BIOS machine the bootloader itself MUST hold the selection for one start. It MUST erase
  it before it starts the kernel, and MUST NOT change the structure of a filesystem for that
- **[19.8-4]** (met) CURRENT_SYSTEM, NEXTBOOT, and FALLBACKBOOT MUST NOT be removed, whatever the number says. They can
  all be one generation
- **[19.8-13]** (not met) a removal MUST take the entry in the boot menu away first, then the checkpoints, and last what
  keeps the closure in the store. An interruption then leaves something to clean up, and never an entry that cannot
  start
- **[19.10-1]** (not met) a generation MUST contain the revision of the system definition that it was built from, and
  those of its inputs. Where it was built from changes that were not recorded, it MUST say that instead
- **[19.10-2]** (not met) the list of generations (§19.8) MUST show for each one when it was built, its revision, when
  it last ran (§0.3) or that this is no longer known, and whether it is CONFIRMED
- **[19.10-3]** (not met) the system MUST be able to show what differs between two kept generations: which programs were
  added, removed, and changed, with their versions
- **[22.7-7]** (not met) the catalog MUST say what is known to work here. The words "Nix", "generation" and "AUR" MUST
  NOT appear in it (§17.8)
- **[23.2-16]** (not met) each library that a program of the generation names MUST be found where the program looks for
  it. The build MUST name the program and the missing library. A program that comes ready-made MAY be excepted, with the
  reason
- **[24.5-2]** (met) a rollback of the system MUST NOT require a rollback of people's files. The two MUST be chosen
  separately, and a recovery MUST leave `/home` as it is unless a person asks otherwise. Somebody who repairs a boot is
  not thinking of the documents written since
- **[27.1-1]** (met) a backend's own term (subvolume, dataset, pseudo-filesystem) MUST NOT appear in the model, except
  to say how that backend provides something the model names
- **[27.2-1]** (met) rollback restores state that belongs to a generation. It MUST NOT touch persistent state unless a
  person asks for that explicitly (§19.7)
- **[27.4-7]** (not met) These operations touch the same records and MUST NOT overlap: a commit, a rollback, the
  deletion of a generation, a change to what the store must keep, the deletion of a checkpoint, a repair or scrub that
  changes checkpoints, and the publication of a boot target. A build outside the reserved domains MAY continue.
- **[27.8-3]** (not met) a checkpoint MUST carry a purpose and a retention class. It MUST be deleted only when nothing
  needs it any more: it is not current, no generation policy requires it, it is not the oldest state recovery needs, no
  person holds it, and no transaction is using it
- **[27.8-4]** (not met) age alone MUST NOT decide a deletion
- **[27.9-4]** (not met) the tests of §27.4 MUST pass
- **[27.9-5]** (not met) the common test suite for Linux filesystems (fstests) MUST pass, or each failure MUST be on a
  published list with its consequence
- **[27.9-6]** (not met) a damaged or invented disk MUST be refused without stopping the kernel
- **[27.9-7]** (not met) a tool MUST be able to check a filesystem without writing to it, and to name what is damaged
- **[27.9-8]** (not met) a tool that repairs MUST be started by a person. It MUST first offer to copy the files that can
  still be read, and show what it would change without writing. It MUST NOT invent data where the disk is ambiguous. It
  MUST name each file that was lost, and end with one of three results: repaired, repaired with losses, or not repaired
- **[27.9-9]** (not met) the filesystem MUST have held the store of a machine that built this system, for a declared
  time
- **[27.9-10]** (not met) a disk that the previous release wrote MUST be readable by the next one
- **[27.9-11]** (not met) where the filesystem exists in another system too, as HAMMER2 does, a disk from there MUST be
  readable here, and one from here MUST pass the check of the other system
- **[27.9-12]** (not met) its speed MUST have been measured beside that of the root it replaces, also on a machine with
  the least memory that an edition allows and with a slow disk
- **[27.9-13]** (not met) it MUST be written down who maintains it, and what happens when a new kernel breaks it
- **[27.9-14]** (not met) no flaw is known in it that loses data. One that is found later MUST be published (§18.5)
- **[27.9-15]** (not met) what OpenZFS has not shown of this list MUST be published too
- **[27.10-2]** (not met) the bootloader does not read the root filesystem (§5.1). The selected generation MUST be
  resolved to its checkpoints in early boot, from the records of §27.4

## Part 8: the original chapters behind the ideas of parts 3 and 5

Written by other AI systems between August and December 2026. Nobody has checked every claim in them. Some have orders
to coding agents. They are quoted here and are not meant for you. Where one named an AI tool, it says "the agent" or
"the coding agent" here.

### integrated-build-and-packages.md, chapter 4: XBPS strategy

About IBP-2. Turned down, whole or in part: IBP-2. From a proposal, and not checked by this project.

~~~~markdown
4. XBPS INTEGRATION STRATEGY
================================================================================

XBPS is attractive because it already supplies a mature distro-oriented
package/repository interface and substantial transaction functionality.

Its current implementation includes:

  - binary package creation
  - package installation/update/removal
  - repository handling
  - package queries
  - package database
  - package states
  - file ownership/inventory
  - dependency and reverse-dependency handling
  - signatures
  - package integrity checks
  - rollback-related package-state protections
  - a documented library API. [XBPS SOURCE]

However, these capabilities do not mean that XBPS can automatically become a
thin front end to Nix.

XBPS currently has its own package database, package metadata, repositories,
cache, and package/archive assumptions. [XBPS SOURCE]


THEREFORE:

  DO NOT BEGIN WITH A LIBXBPS FORK.


PHASE A — GENERATED PACKAGE PROOF

  Saxum/Nix package definition
       |
       v
  Nix build output
       |
       v
  generated XBPS representation
       |
       v
  ordinary XBPS repository
       |
       v
  ordinary XBPS client


Required tests:

  install
  remove
  upgrade
  downgrade
  dependency resolution
  package ownership
  file lists
  conflicts
  holds
  repository indexing
  signature verification
  integrity checks


PHASE B — SEMANTIC CONSISTENCY

  Verify automatically that:

    canonical package dependency graph
             ==
    generated XBPS runtime dependency representation

  and that:

    Nix package outputs
             ==
    intended files represented by XBPS package metadata


PHASE C — SYSTEM INTEGRATION

  Determine whether XBPS package operations can coexist with:

    Nix store identity
    Saxum Environment identity
    environment rollback
    Nix garbage collection


PHASE D — BACKEND INVESTIGATION

  Only if A-C demonstrate strong value, investigate:

    libxbps
        |
        v
    Saxum integration backend
        |
        v
    Nix store/environment system


DO NOT ASSUME:

  that libxbps can simply be pointed at /nix/store.

  that an XBPS package database can safely duplicate Nix identity.

  that Nix garbage collection understands XBPS references automatically.

  that XBPS transactions automatically create Saxum environments.


Each of those must be proven.


DEEP FORK THRESHOLD:

  A fork is justified only if:

    existing XBPS interfaces cannot express required Saxum semantics
    AND
    the missing capability provides substantial user/system value
    AND
    a smaller adapter cannot solve it.


DESIRED END STATE:

  One user-visible package system.

  One authoritative package/build graph.

  One authoritative build identity.

  No manually maintained duplicate dependency world.
  

================================================================================
~~~~

### integrated-build-and-packages.md, chapter 5: artifact policy

About IBP-2. Turned down, whole or in part: IBP-2. From a proposal, and not checked by this project.

~~~~markdown
5. NATIVE PACKAGE ARTIFACT POLICY
================================================================================

Saxum must distinguish:

  BUILD OBJECT
    the output of the Nix build system

  DISTRIBUTION REPRESENTATION
    a form suitable for repository distribution

  INSTALLED SYSTEM OBJECT
    the object/reference actually used by the running environment


These MAY be the same physical data.

They are conceptually different roles.


INITIAL TARGET:

  Saxum package definition
         |
         v
      Nix derivation
         |
         v
      Nix output
         |
         +--> binary cache
         |
         +--> System Environment closure
         |
         +--> optional generated .xbps artifact
         |
         v
      Saxum installation


IMPORTANT:

  Do not make the .xbps archive the authoritative representation merely
  because it is convenient for initial testing.

  Do not make a Nix store path the user-facing package identity merely because
  it exists.


PACKAGE-FORMAT DECISION:

  The final user-facing package representation remains OPEN until the
  integration proof answers:

    - Can XBPS provide the desired user experience?
    - Can XBPS coexist cleanly with Nix identity?
    - Does direct Nix-backed installation provide better semantics?
    - Is a hybrid approach actually simpler or more complex?


SUCCESS CONDITION:

  The user experiences one Saxum package system.

  Internal representations may differ.

  Authoritative package identity must not.


REJECTION CONDITION:

  If making XBPS a second authoritative package world creates unavoidable
  dependency or rollback inconsistencies, the architecture MUST reconsider
  the integration rather than preserving XBPS for familiarity alone.


================================================================================
~~~~

### integrated-build-and-packages.md, chapter 29: external worker requirements

About RBF-1. From a proposal, and not checked by this project.

~~~~markdown
29. EXTERNAL WORKER REQUIREMENTS
================================================================================

A contributed worker should require approximately:

  - Linux
  - Nix
  - supported architecture
  - outbound/inbound connectivity as designed
  - sandbox support
  - resource limits
  - worker identity
  - revocable credentials
  - no access to Saxum release keys

The host operator should be able to specify:

  maximum CPUs
  maximum memory
  build concurrency
  allowed architectures
  allowed build classes
  maintenance window
  network restrictions
  maximum disk consumption


The worker should be replaceable without redesigning the build system.


================================================================================
~~~~

### integrated-build-and-packages.md, chapter 50: void/xbps role

About IBP-2. Turned down, whole or in part: IBP-2. From a proposal, and not checked by this project.

~~~~markdown
50. VOID / XBPS ROLE
================================================================================

Void should be treated as an architectural reference.

Study:

  xbps
  libxbps
  xbps-src
  package templates
  clean build environments
  repository signing
  package graph behavior
  build infrastructure
  musl/cross-building

Borrow concepts.

Do not copy Void's package model blindly.

Most importantly:

  Void demonstrates that an independent distro can maintain a coherent
  package system and build farm without inheriting Debian/RPM infrastructure.

This is directly relevant to Saxum.


================================================================================
~~~~

### remote-build-farm.md, chapter 1: provider inventory

About RBF-1. From a proposal, and not checked by this project.

~~~~markdown
## 1. Free Provider Inventory

We surveyed all major CI/CD and cloud services offering free compute for open-source projects. The table below summarizes each provider’s free offerings, architectures, concurrency, storage, eligibility, and whether a payment method is required. Providers marked “OSS program” require application but no cost or payment on approval. Sources (dated 2026) are cited.

| Provider               | Free Resources (arch, CPU/RAM/Storage)                                                | Concurrency & Quota                 | Eligibility / Notes                                                       |
|------------------------|--------------------------------------------------------------------------------------|-------------------------------------|---------------------------------------------------------------------------|
| **GitHub Actions**     | Standard Linux: **x86_64** (4 CPU, 16 GB RAM, 14 GB SSD)<br>ARM64 (4 CPU, 16 GB, 14 GB).  | **Unlimited builds** on public repos; concurrency up to 20. No monthly quota. | Public repo only (free, unlimited). No card needed.                        |
| **CircleCI (OSS)**     | Container Linux (x86/ARM): resource classes from *Small* to *16 CPUs/64 GB*.  | **400,000 credits/month** (~80k “small” minutes) for OSS; unlimited concurrency. | Public open-source projects (free, no card). Windows/macOS limited to 30k credits. |
| **GitLab (OSS)**       | Runners Linux x86: *small* (1 CPU, 3 GB), *medium* (2 CPU, 8 GB), *large* (4 CPU, 16 GB); similar ARM64. | **50,000 minutes/month** on GitLab.com after application. (Equivalent to 100,000 small-CPU minutes with cost factor 0.5). | Must apply to GitLab Open Source Program; OSI-license required. Free license, no card required. |
| **Codeberg (Woodpecker)** | *linux/amd64 only* (exact CPU/RAM not published; typical build node maybe 4 CPU, 8–16 GB).  | Unspecified; limited by shared nonprofit infra. Concurrency small (<<10). | Free for open source; **manual signup required** (request via form). Use-case must be “reasonable”. |
| **GitHub Codespaces**  | (Not applicable: not unlimited free compute, skip.)                                 | -                                   | -                                                                         |
| **GitHub Repository CI (beta)** | (Recently introduced GitHub-hosted CI for private repos at cost; skip free.) | -                                    | -                                                                         |
| **Google Cloud Build** | **2500 build-minutes/month** free (2vCPU, 8GB). Each build uses an e2-standard-2 (2 CPU, 8 GB) by default. | Up to 10 concurrent builds. Excess minutes billed. | Requires GCP account; no charge if within 2500m limit. Payment method needed to create account. |
| **Open Build Service (OBS)** | Large public build cluster (build.opensuse.org); numerous architectures.                     | No fixed quotas reported; fair-use policy. | Free for open-source package building, but tailored to traditional distros (OBS packaging). Can be used to build arbitrary code if packaged. |
| **AWS Free Tier**      | t4g.small (ARM64, 2vCPU, 2 GB) **750h/month** free (through 2026-12-31). | 750 hours/mo (~24h/day) per account. | Must sign up with payment method; no charge if usage ≤750h.  |
| **Azure Free Account** | B1S, **B2pts_v2 (ARM64)**, B2a_v2 (AMD) burstable VMs: **750h/month** for any mix. (B2pts_v2: 2vCPU, 2 GB) | 750h combined (any region). | Free tier requires credit card for signup; no charges if within free limits. |
| **Oracle Free Tier**   | 1× AMD Micro (1/8 OCPU, 1 GB) ×2 and **Arm/Ampere A1**: total **2 OCPU, 12 GB** ARM64, 200 GB block. | Monthly 1500 OCPU-hr + 9000 GB-hr (works out to 2 CPUs / 12GB all month). | Permanent Always Free; requires signup (no payment needed). Out-of-capacity possible. |
| **Travis CI (OSS)**    | 10,000 credits allocation (unknown hour equivalence); additional OSS credits on request. | Unknown; new “alotment” model for OSS, 10k+ credits. | Apply for OSS credits; not reliable (recent changes have limited OSS support). |
| **Other CI (e.g. Drone, Travis, AppVeyor)** | None offering *unlimited free CI for Linux builds* as of 2026.                          | -                                   | -                                                                         |

**Notes:** All above are current as of Aug 2026. We require **$0 actual cost**; thus we only include resources that incur $0 when used (either truly free or provided by non-commercial grants/credits without personal payment). We consider AWS/Azure free-tier as free ($0 to us, even though they request card for signup). No paid plans (e.g. Hugging Face Jobs) are allowed. GitHub Actions and CircleCI provide effectively unlimited free compute for OSS; GitLab and Codeberg require application but can yield substantial free quotas. Cirrus CI just shut down in 2026 (so it is no longer an option). Each listed service will require writing an “adapter” to submit and manage jobs.  

The above inventory becomes the **foundation of the farm**.  In the next sections, we show how to turn each provider into a Nix build worker and how to orchestrate them all under a single scheduler.  

## 2. Nix Remote-Builder Integration

### Nix Distributed Builds Overview

Nix supports **remote builds** natively: a local `nix build` can forward the build of a derivation (e.g. an `.drv` file) to another machine via SSH. For example:

```bash
nix build --expr '(with import <nixpkgs> {}; hello)'
           --builders 'ssh://builder1 x86_64-linux'
```

This sends the derivation to `builder1` where `nix-build` is run. By default, Nix pushes all needed input paths over the wire first. 

However, in our context, each CI job **is** the build machine: we don’t have a permanent “builder1” to SSH into. Instead, we adopt a model where the **controller** (Saxum scheduler) performs the DAG evaluation, then *dispatches each derivation* to a CI worker via normal CI steps. The CI worker, running Nix in its container/VM, **fetches sources and builds locally**, then pushes binaries to a cache. We can use Nix’s **substitute** feature to have workers skip recompiling cached outputs. 

Two key commands/flags:

- `nix build <drv-or-flake>`: builds a derivation or flake output.
- `nix copy --to <store>` / `nix store --export` / `nix-store --realize`: manipulate closures and store paths.
- `NIX_REMOTE` or `--builders`: to use remote SSH builders (less relevant since we do not have persistent remotes).
- `--cores/-j`: limit concurrency on the worker.
- `--keep-going`: continue other jobs if one fails (for a batch).
- `--substitute-on-difference`: to avoid rebuilding if output already in cache.

Since our CI jobs are isolated containers, we will run `nix build` (or `nix-store --realize`) **inside each CI job**. Each job should be set up as follows:

1. **Install Nix** and any helpers (e.g. `nix-setup-action` on GitHub, or using a Docker image with Nix).
2. **Clone Saxum sources** (the Nix expressions repository).
3. **Configure substitutes**: point to Cachix or other caches (`/etc/nix/nix.conf` can list substitute URLs with `binary-caches` and auth tokens).
4. **Perform build**: e.g. `nix build .#somePackage` or `nix-store --realize /nix/store/abcd-somePackage.drv`.
5. **Push to cache**: use `nix copy --to` or Cachix CLI to upload outputs.
6. **Report success/failure**: The CI pipeline logs or status are reported back to controller or visible on PRs.

A **sequence diagram** illustrates the flow:

```mermaid
sequenceDiagram
    autonumber
    participant Controller
    participant GitHubActions
    participant CircleCI
    participant Worker
    participant Cachix
    Controller->>GitHubActions: Create workflow (checkout+Nix)
    Controller->>CircleCI: Create pipeline (checkout+Nix)
    GitHubActions->>Controller: Build results/logs via API
    CircleCI->>Controller: Build results/logs via API
    Note over Worker,Cachix: Each Worker:
      1. Nix-build/realize assigned drv(s)
      2. Push outputs to Cachix
      3. Return status
    GitHubActions->>Cachix: `cachix push`
    CircleCI->>Cachix: `cachix push`
    Cachix-->GitHubActions: (HTTP 2xx) cache upload
    Cachix-->CircleCI: (HTTP 2xx)
```

### Nix Job Template Examples

Below are representative job snippets for each provider. They all follow the same pattern: install/enable Nix, set up the binary cache (Cachix), checkout Saxum, build a given derivation, and push the result.

**GitHub Actions** (runner: `ubuntu-latest`, X64 or `ubuntu-22.04-arm` for ARM64):

```yaml
jobs:
  build-package:
    runs-on: ubuntu-latest   # or ubuntu-22.04-arm
    steps:
      - uses: actions/checkout@v3
      - name: Setup Nix
        uses: cachix/install-nix-action@v16
      - name: Setup Cachix
        run: |
          cachix use saxum-cache    # uses SAXUM_CACHE_NIX_PATH token in secrets
      - name: Build Package
        run: nix build --cores 2 .#myPackage  # or nix-store --realize /nix/store/xxx.drv
      - name: Upload to Cache
        run: cachix push saxum-cache ./result
```

**CircleCI** (Linux, Docker executor):

```yaml
version: 2.1
jobs:
  build-package:
    resource_class: large  # e.g. 8CPU/32GB
    docker:
      - image: nixos/nix:2.19  # official Nix image
    steps:
      - checkout
      - run: nix-channel --update
      - run: nix build --cores 8 .#myPackage
      - run: cachix push saxum-cache $(nix-path-info ./result | awk -F= '{print $1}')
```

**GitLab CI/CD** (`.gitlab-ci.yml`):

```yaml
build_package:
  image: nixos/nix
  tags: [linux_x86_64]  # use GitLab runner with 4 CPU, 8-16GB
  script:
    - nix-channel --update
    - nix build --cores 4 .#myPackage
    - cachix push saxum-cache $(nix-path-info ./result | cut -d= -f1)
```

**Codeberg Woodpecker CI** (`woodpecker.yml`):

```yaml
pipeline:
  build:
    image: nixos/nix
    commands:
      - nix build --cores 2 .#myPackage
      - cachix push saxum-cache $(nix-path-info ./result | cut -d= -f1)
```
*(Note: Woodpecker currently only supports x86_64 Linux.)*

**Google Cloud Build** (`cloudbuild.yaml`):

```yaml
steps:
  - name: 'nixos/nix'  # container image with Nix
    id: build
    args: ['sh', '-c', 'nix build --cores 2 .#myPackage']
  - name: 'nixos/nix'
    id: push
    args: ['sh', '-c', 'cachix push saxum-cache $(nix-path-info ./result | cut -d= -f1)']
```

**Azure Pipelines** (Ubuntu agent):

```yaml
pool:
  vmImage: 'ubuntu-20.04'
steps:
  - script: |
      curl https://nixos.org/nix/install | sh
      . $HOME/.nix-profile/etc/profile.d/nix.sh
      nix build --cores 4 .#myPackage
      cachix push saxum-cache $(nix-path-info ./result | cut -d= -f1)
```

**Summary of Builder Settings:**

- Set `--cores` or `-j` to parallelize within each worker (generally equal to the CPU count).
- Use `cachix use` or manual `/etc/nix/nix.conf` to enable the **Saxum binary cache** (see Section 4).
- Workers must have Nix installed and authorized to push to Cachix (via GitHub secret or cached auth key).
- For multi-arch: separate workflows on x86 and aarch64 runners.

These examples show how ephemeral CI jobs become Nix builders. The controller’s role is to determine *which* `.#package` to build where and when (covered in Section 3).

### Caching and Store Strategy

To avoid re-downloading sources and duplicating work:

- **Cachix Binary Cache**: All builders push outputs to a shared Cachix cache (`saxum-cache`). Cachix is free for OSS and efficiently distributes NAR files. Any worker will skip building if its output is already in Cachix.  
- **Nix Substituters**: Configure `/etc/nix/nix.conf` (or `nix.conf` via nix-setup) with `substitute = https://cache.saxum.org` and the auth token. Nix will try to download existing outputs before building.
- **Source Mirror**: We should mirror large tarballs or repos to a persistent store (e.g. GitHub Releases, Google Cloud Storage, or package managers). This avoids hammering upstream. We can set `NIX_DIR` to a shared workspace or use the `nix-mirror-upstream` tool. At minimum, dependencies will be fetched each build, but that cost is minor relative to compile time.

In practice, each worker still downloads sources (from internet) and Nix derivations (via substitute from Cachix). To minimize re-downloading, we might:
- Use a warm cache in CI (e.g. Actions cache for `/nix/var/nix/profiles/per-user/root/channels/nixpkgs` etc.), though flows vary per provider.
- Or maintain a small persistent Nix store on any VM (but ephemeral CI can't easily).

The simplest is reliance on Cachix for compiled outputs; downloading source tarballs (most are small) is usually fast enough.
~~~~
