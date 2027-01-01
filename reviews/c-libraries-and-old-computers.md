# C libraries and old computers

`c-libraries-and-old-computers.md`, made on 2027-01-01 from draft 0.14 of the specification.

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

Two proposals about the lowest layer. One wants a small C library (musl) for the system and glibc only for applications.
The other wants Saxum on 32-bit computers, with LLVM's C library, Qt 6, and a desktop that also runs without a graphics
driver.

**Decided for this subject:**

- glibc is used everywhere. The desktops, the graphics driver, and Steam need it, so it would be in memory anyway. The
  programs that run before the services are to be static, with musl ([1-12], not built).
- Other processors, 32-bit ones among them, wait until the present platform is finished. What holds only for 64-bit x86
  is marked ([1-11]).
- There is no third desktop. The small one is neXtFCE.

**What the editor thinks:**

- **LLVM's C library is not ready for s6.** I looked on 2026-12-26: 58 of 136 programs find every function that they
  need, and the ones that start the system do not. A small program took more memory with it than with musl
  (`reference/c-library-trial.md`). What would it give us that musl does not?
- **NVIDIA's driver decides the library of the desktops.** The part that programs load needs glibc. The new nvdriver, in
  Rust, keeps that part. Only an open one, such as NVK, could change this (`reference/nvidia-drivers-compared.md`).
- **I turned down a shared musl for the system services** (duallibc-1, duallibc-7). The saving was put at about 96 KB
  for each of a dozen programs in a decision note of 2026-08-17, and that is an estimate: no command and no output stand
  behind it, and the programs it concerns are small already. D-Bus and polkit would have to move as well. A measurement
  on a whole server, with memory and start time, could change my mind.
- **The argument for glibc on the server is about people and not about technology:** they install the same packages as
  on a desktop. A server on which nobody installs anything does not have that reason. Attack it there.
- **32-bit computers wait**, because each further processor doubles the building and the testing. I think that is right
  until one release exists.
- **I turned down a third desktop** (32bit-8). Two are too many for one person already.

## Part 2: questions of the project

- **Drawing without a graphics driver** helps every edition when a driver fails ([20.5-1]). It deserves a short document
  of its own: which settings of Qt, GTK, and the compositors make it bearable?
- **A desktop that fails after the login**: how does the system tell it from a person who logs out quickly?
- **LLVM's C library.** An experiment is wanted. Which functions that s6, s6-rc, execline, and busybox use are missing
  in it today? How large is each program with it and with musl, and how much memory does it take? Is there a
  distribution that already uses it, or another C library besides glibc and musl, and what did they learn?

A rebuttal about the second C library for services is welcome. Designs for 32-bit computers wait until the present
platform is finished.

## Part 3: open ideas

Good, and work on them helps now:

| idea | what it is | what is missing |
|---|---|---|
| 32bit-2 | LLVM's C library as the library of the system | Tried on 2026-12-26 with version 23.1.6: 58 of the 136 programs of execline, s6, and s6-rc find every function that they need. `s6-svscan`, `s6-supervise`, and `s6-rc` do not. A small program took 180 KiB of memory with it and 52 KiB with musl (`reference/c-library-trial.md`). musl stays for the static programs, and glibc for the rest. Ask again when it has `signalfd`, `posix_spawnp`, `ppoll`, and `stat` |
| 32bit-5 | A desktop that also works without a graphics driver | neXtFCE. One setting for simpler drawing on a weak machine, in place of four levels chosen by us. It sets what Qt, GTK, and the compositor each have already. First step: list these settings |
| 32bit-26 | Going back to the last system that worked, after a failure of the desktop too | §19.7. A desktop that fails after the login. First step: decide what counts as a desktop that failed. A person who logs out quickly must not look like one |
| 32bit-33 | The memory of the graphics card is watched separately | neXtFCE. When it has programs of its own. First step: none needed. The figures for each program are in /proc already |
| 32bit-34 | Pictures and fonts are removed from memory when nobody needs them | neXtFCE. With 32bit-33. First step: write it into the checklist for its first program |

Not in this form. Only an answer to what stands behind **To remove** helps:

| idea | what it is | the objection |
|---|---|---|
| 32bit-13 | Fonts and text for all languages, without loading all of them | How a toolkit draws text. For it: on a slow machine it can cost more than the rest. Against it: the work is inside Qt and GTK, and nobody has measured a fault there. **To remove:** Bring a measurement: how much memory or time do Qt or GTK spend on fonts and text that nobody sees? |

## Part 4: waiting

| idea | what it is | for what |
|---|---|---|
| 32bit-1 | A Linux kernel for 32-bit computers, kept alive by this project | James decides. With IBP-26. The document itself is the plan for it |
| 32bit-4 | Qt 6 for 32-bit computers | James decides. With IBP-26 |
| 32bit-19 | Six classes of hardware, from old laptop to workstation | §14. A third class of machines comes with the second package set, for newer processors. The smallest machine is the one that [14-16] names, and it is not tried yet, because no edition states its least memory and storage ([17.7-2]). It is decided: `x86-64-v1` ([18.3-16]). It waits until that set is built |
| 32bit-21 | Old 32-bit programs can read the directories of a new filesystem | James decides. A 32-bit system of our own, with 32bit-1. It counts time and the size of files in 64 bits, and what programs and the kernel exchange has fixed widths. First step: R2.5 to R2.9 of the document, when that system begins |
| 32bit-32 | An honest table of which browser runs on which old computer | James decides. The table for old computers, with 32bit-1 |

## Part 5: turned down

The editor's judgment, with what speaks for each and against it. Rebut it where it is wrong.

An idea below marked (in part) is refused in part. The same number stands in part 7, accepted.

| idea | what it is | why |
|---|---|---|
| 32bit-3 (in part) | glibc only for programs that need it | Glibc only for single programs. For it: less memory, and fewer places for a flaw. Against it: the desktops, the graphics driver, and Steam need it, so it would be everywhere anyway |
| 32bit-8 | A small desktop of our own | For it: control over every megabyte. Against it: neXtFCE is that desktop. The order in which its parts start is kept as [21.7-5] |
| 32bit-22 | A list of what changes in the kernel and what it means for old computers | For it: we do patch the kernel, and an old machine notices what arrives. Against it: [18.3-22] records each patch we carry, which is not the same as a ledger of what arrives from upstream. Kept: the per-patch record. The intake ledger would be a second list, and nobody has asked what decision it would change |
| 32bit-23 | Proof that nobody needs a piece of code before it is removed | For it: old drivers would not be lost. Against it: we remove nothing from the kernel |
| 32bit-30 | How programs with two kinds of Qt interface share their inner part | For it: less work done twice. Against it: we write no program with two interfaces |
| 32bit-42 (in part) | A serious failure cannot be talked down, whatever machine it is on | Five words for the grades. For it: everybody sees at once how bad a failure is. Against it: only one line decides anything, the one between what can be excepted and what cannot |
| 32bit-43 | Ways of working for whoever writes the code | For it: agents need rules. Against it: each repository has them in a file of its own |
| duallibc-1 (in part) | Three groups of programs: a static one for starting and repair, system services on a shared musl, and applications on glibc | The second. For it: small services would share one small library in memory. Against it: that would save little, and the message bus, polkit, and the network services are written for glibc. Decided by James (§1). Kept: starting, stopping, and the emergency shell work without glibc ([1-12]) |
| duallibc-7 | The system services move to a shared musl in steps | For it: each step could be tested alone. Against it: these are the steps to the second group of duallibc-1. The first of them, the static programs for the start, is kept as [1-12] |

## Part 6: given to another project

| idea | what it is | to whom |
|---|---|---|
| 32bit-12 | The file manager is fast in folders with very many files | neXtFCE. As a test: a folder with 100,000 files, time and memory |
| 32bit-13 | Fonts and text for all languages, without loading all of them | implementation. As a test: no font is in an edition twice, and the index of fonts is made when the edition is built |
| 32bit-21 | Old 32-bit programs can read the directories of a new filesystem | HAMMER2 port. Also files with holes, and a full disk |

## Part 7: what the specification has already

| idea | what it is | where |
|---|---|---|
| 32bit-3 | glibc only for programs that need it | §1. The boundary runs between the boot programs and the applications |
| 32bit-7 | Wayland first, and X11 kept for what needs it | [3.1-6], [3.1-10] |
| 32bit-13 | Fonts and text for all languages, without loading all of them | §2.1. Fonts for the scripts in common use, and input methods |
| 32bit-14 | Take a finished compositor and do not write one | [3-10], [3.1-1]. KWin, xfwl4, and Weston, none of our own |
| 32bit-15 | Accessibility and languages are never optional | §2.1, [0.9-18], [17.4-4] |
| 32bit-17 | The installer finds out what the hardware can do | [17.6-1], [3.2.2-3]. The installer and the machine find out what is there |
| 32bit-18 | A place where speed is measured, with all raw figures kept | [14-2] |
| 32bit-24 | Text says whether it is a fact, a guess, a decision, or open | front matter. "Not met", "Not decided", and "Not chosen" are the marks for it |
| 32bit-25 | An order of documents, so that it is clear which one is right | [0.1-1] |
| 32bit-26 | Going back to the last system that worked, after a failure of the desktop too | §19.7. The system that worked is started again when nobody can log in |
| 32bit-27 | A system is identified by everything in it, the kernel included | §9.1, §0.4. A generation names everything it consists of |
| 32bit-29 | A release has criteria, and all of them have to be met | [14-1], [14-9] |
| 32bit-38 | A program that needs another system's libraries gets no more rights for it | §18.4, §25.10. A program that brings the libraries of another system gets no more rights for it |
| 32bit-40 | A test that could not run is not a test that passed | [9.2-9], [23.8-3]. A test that could not run is not a test that passed |
| 32bit-41 | A release is tested on real hardware | [14-1]. Nothing is released untested |
| duallibc-1 | Three groups of programs: a static one for starting and repair, system services on a shared musl, and applications on glibc | §1, [1-3], [1-12]. The first and the third |
| duallibc-3 | Steam works on such a system | [20.3-2], §7 |
| duallibc-4 | Containers work on such a system | §25.10 |
| duallibc-9 | A second library is no protection by itself | §18.3, [18.8-1]. The same rules hold for both sides |
| 32bit-5 | A desktop that also works without a graphics driver | [20.5-1], [20.5-2]. The desktop appears without a working driver |
| 32bit-5 | A desktop that also works without a graphics driver | [20.5-3], [20.5-4], [20.5-5]. An entry in the boot menu for a driver that loads and then shows nothing |
| 32bit-6 | The way of drawing is chosen by what the hardware can do | [20.5-3]. The case in which that choice fails |
| 32bit-9 | Rules for how every program on the desktop looks and behaves | [2.1-15], [2.1-17], [2.1-20], [2.1-16], [2.1-18], [2.1-19] |
| 32bit-10 | Programs in the background wait for events, and nothing is drawn that nobody sees | [21.7-1], [21.7-2], [21.7-3] |
| 32bit-11 | Searching files is optional and does not slow the machine | [21.7-4] |
| 32bit-16 | An idle machine uses little power | [21.7-1], [21.7-2], [21.7-3] |
| 32bit-18 | A place where speed is measured, with all raw figures kept | [14-11], [14-12], [14-13] |
| 32bit-20 | Limits for memory and time that every release has to meet | [14-11], [14-12], [14-13]. Figures for memory and time in every release |
| 32bit-20 | Limits for memory and time that every release has to meet | [14-20]. A limit for each figure, before the second release |
| 32bit-21 | Old 32-bit programs can read the directories of a new filesystem | [27.9-27]. The programs are here already, with Steam and Wine |
| 32bit-28 | Every patch and fork has a reason, and a condition for ending it | [18.3-22], [18.3-23] |
| 32bit-31 | Patches are recorded and sorted, so that they stay few | [18.3-22], [18.3-23] |
| 32bit-32 | An honest table of which browser runs on which old computer | [22.7-8]. A program that this processor cannot run is not offered |
| 32bit-35 | The time until the first picture appears is measured | [21.7-5]. What the desktop can do without does not delay it |
| 32bit-35 | The time until the first picture appears is measured | [14-11], [14-17]. The time is measured |
| 32bit-36 | A cache has a limit and can be deleted at any time | [27.2-4], [27.2-5] |
| 32bit-37 | A machine that helps to build does not decide anything | [18.3-25], [18.3-26], [18.3-27], [18.3-28] |
| 32bit-39 | The size of each edition and its running services are counted | [14-11], [14-12], [14-19]. The size, and what is in it for no reason |
| 32bit-41 | A release is tested on real hardware | [14-14]. A criterion about hardware is tested on hardware |
| 32bit-42 | A serious failure cannot be talked down, whatever machine it is on | [14-29]. An exception never covers lost data, a machine that cannot start or go back, or a weaker protection |
| duallibc-2 | Programs with different C libraries talk only through messages | [1-13] |
| duallibc-5 | The build checks that no program mixes two C libraries | [1-9] |
| duallibc-6 | The build checks that a static program is static | [1-9], [1-12] |
| duallibc-8 | Starting, stopping, and repair do not need the second library | [1-12]. The scripts that start and stop the machine still use the other library |

### The rules in full

- **[0.1-1]** (checked in part) All later sections MUST take their meaning from this section only. A later section MUST
  NOT redefine or override it.
- **[0.9-18]** (not checked) the capability MUST be kept. Giving it up is not a remedy, and this binds accessibility
  without exception. Where no remedy has succeeded yet, the case stays open
- **[0.9-19]** (checked in part) systemd code MUST NOT be executed: not as PID 1, not as a supervisor, not as a service,
  and not as a library that a running process calls
- **[1-3]** (not checked) the application side MUST stay dynamic. A static build would turn each security fix in a
  library into a rebuild of everything that contains it
- **[1-9]** (not met) one process MUST NOT load two C libraries, and a program of the application side MUST NOT become
  static because a build found a static library. The build MUST check the finished programs for both
- **[1-11]** (checked in part) a rule, a check, or a patch that holds only for x86-64 MUST say so. A check that meets
  another processor MUST fail with that reason
- **[1-12]** (not met) the way from the first program to the start of the services, the emergency shell, and the whole
  way down MUST work without the dynamic C library. The build MUST list every program on that way, and MUST fail if one
  is dynamic
- **[1-13]** (not checked) a file or a message that programs of both sides read MUST have a layout of its own. It MUST
  NOT be a structure from a C library's header, because the two libraries may lay it out differently
- **[2.1-15]** (not met) a graphical program MUST follow the interface guidelines of the desktop it is made for
- **[2.1-16]** (not met) it MUST be usable with the keyboard alone and with a screen reader
- **[2.1-17]** (not checked) it MUST use a standard Wayland protocol where one exists, and not one that a single
  compositor has
- **[2.1-18]** (not met) one that runs in a terminal MUST be usable with 80 columns and 24 lines
- **[2.1-19]** (not met) its texts MUST be translatable. A program for a shell keeps the parts that other programs read,
  such as codes and names of fields, the same in every language
- **[2.1-20]** (not met) one that runs with special rights, or reads what strangers wrote, SHOULD be written in a
  language that prevents errors of memory. §18.8 is stricter for one that has more rights than its caller
- **[3-10]** (met) it MUST be named here, apart from the desktop's compositor. It runs before any user has a session,
  and the login layer starts it
- **[3.1-1]** (met) the compositor MUST be xfwl4, by decision of the system owner. It implements the protocols private
  to XFCE. labwc, the other candidate, is not shipped
- **[3.1-6]** (met) the display protocol is a property of the session and MUST follow the same rules. A Wayland session
  and an X11 session of one desktop can be in one generation
- **[3.1-10]** (not met) the standalone X server MUST belong to the generation together with its input and video
  drivers, and §6 governs its access to consoles and devices
- **[3.2.2-3]** (not met) a setting whose correct value depends on the machine MUST be worked out by the machine itself
  when it starts, or be part of the machine declaration (§17.9). How many programs are built at once is such a setting.
  It follows from the processors and the free memory
- **[8.2-1]** (met) an edition MUST be complete without any preset. It includes the desktop, a browser, and the everyday
  programs
- **[9.2-9]** (not met) a check that could not run, or was not permitted to read something, MUST be reported as a fault
  of its own and never as healthy
- **[14-1]** (not met) a release MUST NOT be published while a criterion fails or was not tested. An exception MUST name
  the criterion, the reason, who allowed it, and when it ends, and MUST be in the release notes
- **[14-2]** (not met) these figures MUST be measured for each release, on a named machine and by a stated method: the
  time from power-on to the login screen, the time an update takes to become active, and the share of late frames in a
  named game. A release that is worse than the one before MUST say so
- **[14-9]** (not met) every release MUST have notes: what changed, what a person has to do, what is known not to work,
  and which flaws are fixed and which are not (§18.5)
- **[14-11]** (not met) these figures MUST be measured in the same way: the time from the login to a usable desktop, the
  memory in use then, how often an idle machine wakes its processor, how many services always run, and the space an
  edition takes on the disk
- **[14-12]** (not met) so MUST these: the time from a failed start of a new generation to a working login, and the
  numbers of services that run as root and of those that accept connections from a network
- **[14-13]** (not met) each figure MUST be measured several times and published with its spread, and every single
  measurement MUST be kept. A figure that is worse than the one for the release before by more than that spread MUST be
  explained in the release notes
- **[14-14]** (not met) a criterion about hardware MUST be tested on hardware of that kind. A virtual machine does not
  count for it
- **[14-16]** (not met) every criterion MUST also be tested on a machine with the least memory and storage that the
  edition states ([17.7-2]). Where one fails there and passes with more memory or storage, the stated number is wrong
- **[14-17]** (not met) on a desktop edition the time from a key press or a click to the first picture that shows its
  effect MUST be measured in the same way: for the menu, a new terminal window, and a change of workspace
- **[14-19]** (not met) an edition MUST NOT contain files that only a compiler needs, such as static libraries. An
  exception MUST be listed with its reason. The ten largest packages MUST be published with the size of the edition
- **[14-20]** (not met) after the first release has been measured, and before the second is published, a limit MUST be
  set for each figure of [14-2] and [14-11]. A release beyond a limit fails a criterion
- **[14-29]** (not checked) an exception MUST NOT cover a failure that loses a person's data, that keeps a supported
  machine from starting or from going back, or that makes a protection weaker than in the release before. That a machine
  is old is no reason for one
- **[17.4-4]** (not met) the live medium MUST offer the same aids as the installed desktop: a screen reader,
  magnification, and high contrast (§2.1)
- **[17.6-1]** (not met) The installer MUST determine, about the machine it installs on: the graphics processor (NVIDIA,
  AMD, or Intel); the audio hardware; the network interfaces; the storage devices; the processor and the memory
- **[17.7-2]** (checked in part) each edition MUST state the least memory and storage it needs, and the installer MUST
  refuse a machine that has less
- **[18.3-16]** (checked in part) Saxum Linux MUST have both sets. The reach set exists so that a machine that is not a
  Zen 4 can run this system
- **[18.3-22]** (not met) each patch MUST have a record: where it comes from, what it corrects or changes, the version
  it was made for, whether the program's authors were told, and what has to happen before it can be dropped
- **[18.3-23]** (not met) a patch that only this system can want MUST be told apart from one that belongs in the
  original program. The second kind is offered to its authors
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
- **[18.8-1]** (checked in part) every program in a generation MUST be built with address randomization and stack
  protection, and without memory that is both writable and executable. An exception MUST be listed with its reason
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
- **[20.3-2]** (met) the search path for drivers names a directory for 64-bit and one for 32-bit programs. The
  generation MUST create both. Without the second, Steam does not start
- **[20.5-1]** (checked in part) a desktop edition and its live medium MUST still show a desktop. The processor draws it
  then, on the simple framebuffer, and it is slower
- **[20.5-2]** (checked in part) such a session MUST tell the person that the card is not in use, and why
- **[20.5-3]** (checked in part) the boot menu of a desktop edition and of its live medium MUST have an entry that
  starts the same system without the driver of the graphics card. Its name MUST say in plain words what it is for. Most
  black screens come from a driver that loads and then fails, and not from one that is absent
- **[20.5-4]** (not met) before each release that entry MUST be started on hardware, once for each maker of graphics
  cards that the edition supports
- **[20.5-5]** (checked in part) a start through this entry MUST NOT make a generation CONFIRMED (§19.7). The driver was
  not tried, and a new system whose screen stays black would become the one that starts by default
- **[21.7-1]** (not met) a program or a service that this project adds MUST wait to be told of a change, wherever the
  kernel, the supervisor, or the message bus can tell it. It MUST NOT ask on a timer
- **[21.7-2]** (not checked) a service that has nothing to do MUST NOT use processor time that can be measured. An
  exception MUST be recorded with its reason
- **[21.7-3]** (checked in part) a program that this project writes MUST NOT draw while nothing changes or while its
  window cannot be seen, and MUST follow a person's setting for less motion
- **[21.7-4]** (not met) an index of what is in a person's files MUST be off until the person turns it on. Finding a
  program, a setting, or a file by its name MUST work without it
- **[21.7-5]** (met) a service that the desktop can be used without MUST NOT delay the login screen or the desktop. It
  starts beside them or after them. The audit rules are the one exception, because [18.10.1-2] orders them first
- **[22.7-8]** (not met) a program that cannot run on this machine's processor MUST NOT be offered, and a person who
  looks for it MUST be told why
- **[23.8-3]** (not met) a condition counts as tested only when it has been seen to pass and to fail. Where a failure
  cannot be produced on a real system, it MUST be produced from made-up input
- **[27.2-4]** (not checked) everything in the cache domain MUST be safe to delete at any time. A program MUST NOT keep
  something there that exists nowhere else
- **[27.2-5]** (checked in part) a cache that this system makes MUST have a limit, and MUST be ignored when another
  version of its program wrote it
- **[27.9-27]** (not met) a program built for 32 bits without support for large files, as many older games are, MUST be
  able to list a directory, and to open each file in it that is smaller than 2 GiB. A filesystem MAY fail in this where
  it made more than four billion files, because it gives each one a new number

### Ideas of other files that are named here

- **IBP-26**, in `build-and-packages.md`: Other processors, such as ARM and RISC-V

## Part 8: the original chapters behind the ideas of parts 3 and 5

Written by other AI systems between August and December 2026. Nobody has checked every claim in them. Some have orders
to coding agents. They are quoted here and are not meant for you. Where one named an AI tool, it says "the agent" or
"the coding agent" here.

### 32-bit-and-qt-desktop.md, chapter 0: Executive Summary

About 32bit-2, 32bit-5. From a proposal, and not checked by this project.

~~~~markdown
## 0. Executive Summary

Saxum should make low-resource and 32-bit computing a first-class engineering target rather than treating it as a legacy compatibility problem.

The objective is ambitious: preserve a modern, standards-oriented Linux platform across hardware ranging from modern workstations and servers to embedded systems and late-1990s/early-2000s 32-bit machines, while minimizing software overhead and maintaining a high-quality user experience.

This proposal combines five tightly related initiatives:

1. **A living Saxum 32-bit Linux kernel lineage.** Fork Linux for selected 32-bit architectures, remove obsolete baggage where dependency analysis proves it unnecessary, modernize retained code, and continuously integrate relevant upstream security/correctness work. This is not a frozen historical kernel.

2. **A native libc evaluation centered on LLVM libc and musl.** LLVM libc is now a serious production-used project, including targeted static-linked Linux server/container deployments, GPU compute, bare-metal embedded targets, and LLVM ecosystem integrations. Its remaining risk for Saxum is primarily coverage/ecosystem completeness. Saxum should evaluate LLVM libc as a possible native default rather than dismissing it as immature, while keeping musl as a mature alternative/reference. [LLVM libc documentation](https://libc.llvm.org/)

3. **A maintained modern Qt 6 target for 32-bit desktop systems.** Current Qt 6.11 officially supports Linux desktop configurations centered on x86-64 and arm64; configurations outside the official matrix are unsupported by the Qt Project even though Qt may run on them. Saxum should carry a small, explicit 32-bit build/compatibility layer rather than freezing on an older Qt or creating an uncontrolled permanent fork. [Qt Supported Platforms](https://doc.qt.io/qt-6/supported-platforms.html)

4. **A rendering architecture that uses the GPU where useful but never requires it.** Qt Quick should be the preferred technology for dynamic, animated, highly polished shell UI. Qt Quick's scene graph and Qt RHI are designed to exploit hardware graphics APIs, while Qt also provides a software scene-graph adaptation. Qt Widgets remains valuable for conventional, static, form-heavy, and raster-friendly interfaces. [Qt Quick Scene Graph](https://doc.qt.io/qt-6/qtquick-visualcanvas-scenegraph-renderer.html) [Qt Scene Graph Adaptations](https://doc.qt.io/qt-6/qtquick-visualcanvas-adaptations.html)

5. **A modular desktop architecture spanning Wayland and X11/XLibre.** Modern systems should favor Wayland when their hardware/software stack supports it. Very old or poorly accelerated systems should be able to use X11 through XLibre. 32-bit must not automatically mean X11: Wayland is not inherently 64-bit-only; actual support is determined by graphics, compositor, input, and driver capability.

The intended result is:

> **One Saxum architecture, one product identity, one interaction language, and multiple hardware-appropriate execution profiles.**

A modern GPU-equipped workstation should get a polished GPU-accelerated Qt Quick desktop. A capable 32-bit machine should get the same design using its best available rendering path. A machine without useful acceleration should fall back to software Qt Quick when that is efficient enough, and then to a raster/Widgets profile when that is the better engineering choice.

The project should never confuse "small" with "good," "GPU-accelerated" with "efficient," or "old hardware" with "old software." Every important claim must be measured.

---

# 1. Saxum Engineering Doctrine

The guiding doctrine for this initiative is:

> **Do one thing. Do it well. Conserve resources. Follow standards. Verify the result. Compose the system.**

The engineering rules are:

- Prefer established standards and mature interfaces over invented infrastructure.
- Invent new infrastructure only when existing mature systems cannot meet a demonstrated requirement.
- Preserve old architectures when their continued value is real and the maintenance cost is bounded.
- Do not preserve obsolete implementation merely because it is old; preserve useful interfaces and behavior, then modernize the implementation.
- Minimize duplicated functionality and competing sources of truth.
- Prefer composable components with clear boundaries.
- Optimize after establishing a reproducible baseline.
- Benchmark representative workloads, not only synthetic tests.
- Never remove accessibility, internationalization, correctness, or security merely for cosmetic resource savings.
- Document every long-lived fork, carried patch, and upstream divergence.
- Make architecture-specific support first-class in builds, tests, signing, rollback, and release.
- Treat third-party build capacity as computation, never as release authority.

A useful mental test for every proposed dependency is:

> **What does this component uniquely provide, what does it cost, and can the same requirement be met more simply without reducing quality?**

---
~~~~

### 32-bit-and-qt-desktop.md, chapter 3: 32-bit kernel strategy

About 32bit-22, 32bit-23. Turned down, whole or in part: 32bit-22, 32bit-23. From a proposal, and not checked by this
project.

~~~~markdown
# 3. 32-Bit Linux Kernel Strategy

## 3.1 Living parallel kernel lineage

Saxum should maintain a parallel 32-bit Linux lineage.

Conceptually:

```text
                         Linux upstream
                              |
                 relevant fixes/features
                              v
                  Saxum kernel integration
                         /           \
                        /             \
               64-bit Saxum       32-bit Saxum
               mainline-oriented maintained lineage
```

The 32-bit lineage is not a frozen historical kernel. It is a living downstream kernel whose job is to preserve and modernize architectures that Saxum intentionally supports.

The policy is:

- follow upstream where useful;
- preserve what upstream abandons when Saxum still needs it;
- modernize what is preserved;
- remove what is proven unnecessary;
- maintain explicit tests for the resulting divergence.

## 3.2 What may be removed

Potential removal candidates include:

- 64-bit-only mechanisms irrelevant to the 32-bit build;
- dead compatibility layers with no supported consumer;
- obsolete CPU support outside Saxum's architecture floor;
- obsolete drivers no longer required by the supported hardware policy;
- redundant architecture-specific implementations;
- unused debug/build machinery;
- historical code with no reachable path;
- redundant wrappers that increase hot-path complexity without serving a supported interface.

Removal is never based only on age or code appearance.

Before deleting code, determine:

1. Callers and consumers.
2. Driver dependencies.
3. Userspace ABI/UAPI dependencies.
4. Module dependencies.
5. Boot/initramfs dependencies.
6. Security implications.
7. Firmware dependencies.
8. Architecture-specific assumptions.
9. Upstream replacement status.
10. Test coverage for the resulting behavior.

## 3.3 Modernize retained infrastructure

Saxum should not simply carry abandoned Linux code unchanged.

Where retained, investigate:

- modern synchronization;
- memory allocation patterns;
- error paths;
- dead code removal;
- static analysis;
- concurrency annotations;
- architecture abstraction;
- testability;
- diagnostics;
- invariant documentation;
- consolidation of duplicate code.

The project should aim to make preserved old support **cleaner than the code was when upstream stopped maintaining it**.

## 3.4 Performance hypothesis

Removing unnecessary baggage may improve:

- kernel image size;
- instruction-cache locality;
- data-cache footprint;
- branches and branch misses;
- boot work;
- memory pressure;
- module load time;
- idle behavior.

These are hypotheses, not guarantees.

The kernel project must measure:

- `.text`, `.rodata`, `.data`, and total image size;
- boot timing;
- memory use;
- representative syscall/workload performance;
- scheduler behavior;
- cache metrics where hardware permits;
- application-visible performance.

A smaller source tree is not automatically a faster kernel.

## 3.5 32-bit architecture tiers

Initial policy should be deliberately bounded.

### Tier 1

- x86 32-bit

### Tier 2

- ARM32
- RISC-V 32-bit where toolchain, kernel, userspace, and hardware/emulation support justify it

### Tier 3

Other 32-bit architectures only after a concrete Saxum use case exists.

An architecture enters a supported tier only when Saxum has:

- compiler/toolchain support;
- kernel boot support;
- libc support;
- base userspace support;
- networking;
- storage;
- tests;
- CI or emulation;
- a security update path;
- a defined owner.

---
~~~~

### 32-bit-and-qt-desktop.md, chapter 4: Userspace continuity

About 32bit-3. Turned down, whole or in part: 32bit-3. From a proposal, and not checked by this project.

~~~~markdown
# 4. 32-Bit Userspace Continuity

Saxum must distinguish three different compatibility questions:

### Kernel continuity

Can the kernel still boot and operate the hardware?

### Userspace continuity

Can modern Saxum software be compiled and run on that architecture?

### Application compatibility

Can a third-party application built against another libc/runtime ABI still operate?

These are not the same problem.

A 32-bit kernel is not useful if the userspace is frozen in the past. Conversely, a modern userspace should not force the kernel to retain unrelated historical infrastructure.

The implementation should therefore keep the layers explicit:

```text
Application ecosystem
        |
   native Saxum
        |\
        | compatibility boundary
        |             \
 native libc          glibc/runtime environment
        |
 Linux UAPI
        |
 Saxum 32-bit kernel
```

---
~~~~

### 32-bit-and-qt-desktop.md, chapter 5: Native libc strategy

About 32bit-2. From a proposal, and not checked by this project.

~~~~markdown
# 5. Native libc Strategy

## 5.1 Candidate set

The native libc decision should be evidence-driven and should initially keep at least two serious candidates:

- **LLVM libc**
- **musl**

glibc should primarily be considered as an application compatibility/runtime environment unless testing demonstrates a reason to make it the native base.

## 5.2 Requirements

Evaluate libc on:

- ISO C behavior;
- POSIX-facing APIs;
- correctness;
- security;
- code quality;
- auditability;
- static linking;
- dynamic linking;
- startup time;
- memory footprint;
- threads;
- TLS;
- signals;
- sockets;
- filesystem APIs;
- process control;
- locale;
- Unicode/wide-character behavior;
- regex;
- name service;
- compiler runtimes;
- language runtimes;
- Qt;
- GTK;
- graphics libraries;
- browsers;
- containers;
- HPC software;
- 32-bit architectures;
- embedded targets;
- cross compilation;
- maintenance cost.

---
~~~~

### 32-bit-and-qt-desktop.md, chapter 6: LLVM libc

About 32bit-2. From a proposal, and not checked by this project.

~~~~markdown
# 6. LLVM libc: First-Class Candidate

LLVM libc should be treated as a serious Saxum candidate.

The current LLVM libc project explicitly documents production use for targeted workloads including static-linked Linux servers and containers at Google on x86-64 and AArch64, GPU compute, bare-metal embedded ARM/RISC-V/AArch64, LLVM ecosystem internals, and toolchain integrations. It also explicitly says coverage is still growing. This means its key Saxum risk is **coverage and ecosystem completeness**, not simply that it is a research project. [LLVM libc](https://libc.llvm.org/)

This aligns strongly with Saxum because the project wants:

- modern implementation;
- strong LLVM integration;
- multi-architecture support;
- embedded deployment;
- static linking;
- 32-bit preservation;
- toolchain control.

## 6.1 Why not declare LLVM libc the default immediately?

Because a libc can implement a large API surface and still fail important workloads because applications depend on:

- obscure functions;
- GNU extensions;
- locale behavior;
- regex;
- wide-character functionality;
- NSS/name service;
- ABI details;
- historical behaviors;
- language-runtime assumptions.

The decision must be based on the actual Saxum workload.

## 6.2 LLVM libc evaluation levels

### Level 1: Core system

Build and test:

- core headers;
- memory;
- strings;
- stdio;
- stdlib;
- time;
- signals;
- threads;
- TLS;
- sockets;
- filesystem;
- process APIs;
- dynamic linking.

### Level 2: Build ecosystem

Build:

- LLVM/Clang;
- GCC where needed;
- CMake;
- Meson;
- Ninja;
- pkg-config;
- Nix;
- core utilities;
- compression libraries;
- crypto libraries;
- networking libraries.

### Level 3: GUI

Build/test:

- Qt Core;
- Qt GUI;
- Qt Widgets;
- Qt Quick;
- Qt QML;
- Qt DBus;
- Qt Network;
- Qt SVG;
- Qt Wayland;
- X11/XCB dependencies;
- Mesa;
- Vulkan loader where applicable;
- fonts and text stack.

### Level 4: Applications

Test:

- terminal;
- file manager;
- settings;
- editor;
- browser;
- multimedia applications;
- development tools.

### Level 5: Runtimes

Evaluate as relevant:

- Python;
- Perl;
- Ruby;
- Java;
- Node.js;
- Rust;
- Go;
- .NET;
- JVM/native agents.

### Level 6: 32-bit

Repeat the matrix for:

- x86 32-bit;
- ARM32;
- RISC-V32 where supported.

### Level 7: Static/embedded

Test:

- rescue utilities;
- minimal init environments;
- embedded applications;
- static services;
- container workloads.

---
~~~~

### 32-bit-and-qt-desktop.md, chapter 7: Decision rule

About 32bit-2. From a proposal, and not checked by this project.

~~~~markdown
# 7. LLVM libc vs musl Decision Rule

Do not choose on ideology.

Use a decision matrix:

| Criterion | LLVM libc | musl |
|---|---|---|
| Core correctness | Measure | Measure |
| Standards behavior | Measure | Measure |
| Static linking | Strong candidate | Strong candidate |
| Embedded | Strong candidate | Mature |
| 32-bit | Validate by target | Mature on many targets |
| Toolchain integration | Strong LLVM integration | Mature external ecosystem |
| Application coverage | Growing | Broad |
| Qt desktop | Must validate | Mature enough for many workloads |
| Long-term leverage | Potentially high | High |
| Maintenance risk | Coverage/divergence risk | Ecosystem/ABI expectations |

Possible outcomes:

### A. LLVM libc wins

LLVM libc becomes native Saxum libc; musl remains a supported/compatibility/reference target.

### B. musl wins

musl remains native; LLVM libc becomes an alternate target for selected environments.

### C. Both win different workloads

One is system-native while the other receives first-class support for selected profiles.

The architecture should avoid irreversible coupling so this decision can evolve.

---
~~~~

### 32-bit-and-qt-desktop.md, chapter 8: glibc boundary

About 32bit-3. Turned down, whole or in part: 32bit-3. From a proposal, and not checked by this project.

~~~~markdown
# 8. glibc Compatibility Boundary

Saxum should not make glibc a foundation-wide dependency merely because one application requires it.

Principle:

> **Compatibility belongs at the boundary of the application that requires it, not in the foundation of the entire operating system.**

Candidate mechanisms:

- application-local runtime closure;
- glibc compatibility root;
- container;
- dedicated runtime environment;
- isolated launcher-managed environment.

The exact mechanism must be selected by application testing.

The important architectural boundary is:

```text
Native Saxum application -> native libc
Legacy/foreign application -> compatibility libc/runtime
```

---
~~~~

### 32-bit-and-qt-desktop.md, chapter 9: Qt strategy

About 32bit-30. Turned down, whole or in part: 32bit-30. From a proposal, and not checked by this project.

~~~~markdown
# 9. Qt 6 Strategy

Qt should be the primary native GUI framework for Saxum's desktop architecture.

The reason is not that GTK is undesirable. Qt gives Saxum one mature framework that includes traditional Widgets and a modern dynamic UI stack through Qt Quick, together with graphics abstraction and desktop integration.

Current Qt 6.11 officially supports Linux desktop configurations centered on x86-64 and arm64. Qt explicitly states that configurations not listed are not officially supported by the Qt Project, although Qt may still run on them. Qt also documents source builds for custom/unsupported configurations and cross-compilation to embedded targets, including 32-bit or 64-bit ARM examples. [Qt Supported Platforms](https://doc.qt.io/qt-6/supported-platforms.html) [Qt Embedded Linux](https://doc.qt.io/qt-6/configure-linux-device.html)

Therefore Saxum should not pretend 32-bit Linux desktop is an upstream-supported Qt configuration. It should deliberately maintain it as a Saxum target.

---
~~~~

### 32-bit-and-qt-desktop.md, chapter 11: Qt Quick vs Widgets

About 32bit-5. From a proposal, and not checked by this project.

~~~~markdown
# 11. Qt Quick vs Qt Widgets: Correct Architecture

Qt Quick is newer and is specifically suited to dynamic visual interfaces.

Qt 6's default Qt Quick rendering path uses the Qt Rendering Hardware Interface (RHI), which abstracts graphics backends such as OpenGL, Vulkan, Metal, and Direct3D. The scene graph builds a retained rendering representation and can process/render it separately from the GUI side on many platforms. [Qt Quick Scene Graph](https://doc.qt.io/qt-6/qtquick-visualcanvas-scenegraph-renderer.html)

Qt Quick also has a **software** scene-graph adaptation. Qt documents that this uses a raster paint engine and is selected explicitly as the software adaptation. [Qt Quick Scene Graph Adaptations](https://doc.qt.io/qt-6/qtquick-visualcanvas-adaptations.html)

Therefore:

> **Qt Quick is not GPU-only.**

The right model is:

```text
Qt Quick
  |
  +-- RHI -> Vulkan/OpenGL/etc. -> GPU
  |
  +-- Software scene graph -> CPU/raster
```

Qt Widgets remains useful because conventional desktop applications often benefit from a raster-oriented, traditional widget model rather than a continuously retained animated scene graph.

Qt's 2D graphics documentation describes the traditional QPainter path as software-rendered and particularly appropriate for small or partial updates and mostly static desktop interfaces. [Qt graphics documentation](https://doc.qt.io/qt-6/topics-graphics2d.html)

---
~~~~

### 32-bit-and-qt-desktop.md, chapter 12: Rendering policy

About 32bit-5. From a proposal, and not checked by this project.

~~~~markdown
# 12. Rendering Policy: Use the Cheapest Correct Model

Saxum should reject both simplistic rules:

> Always use Qt Quick.

and:

> Always use Qt Widgets.

The rule should be:

> **Use the cheapest rendering architecture capable of delivering the required UX for that workload and hardware.**

The workload should determine the toolkit role.

## Qt Quick preferred for

- desktop shell;
- panel;
- launcher;
- workspace overview;
- task switcher;
- animated notifications;
- visual dashboards;
- touch UI;
- animated controls;
- dynamic visual surfaces;
- effects that have measurable value.

## Qt Widgets preferred for

- settings forms;
- traditional configuration tools;
- static administration tools;
- dialog-heavy utilities;
- some file manager surfaces;
- low-resource applications where raster rendering is demonstrably cheaper;
- systems where software Quick is not efficient enough.

This is intentionally a **hybrid architecture**.

---
~~~~

### 32-bit-and-qt-desktop.md, chapter 13: Rendering profiles

About 32bit-5. From a proposal, and not checked by this project.

~~~~markdown
# 13. Rendering Profiles

Saxum should make rendering a system capability/profile, not an application-by-application guessing contest.

## 13.1 Accelerated

```text
Qt Quick
   |
Qt RHI
   |
Vulkan/OpenGL
   |
GPU
```

Use on modern hardware.

Features:

- normal animation;
- rich transitions;
- efficient GPU composition;
- selected effects;
- high-DPI scaling;
- modern Wayland composition.

## 13.2 Balanced

```text
Qt Quick
   |
available accelerated backend
   |
reduced effects and animation
```

Use on older but accelerated systems.

## 13.3 Software Quick

```text
Qt Quick
   |
software scene graph
   |
CPU
```

Use when hardware acceleration is unavailable or unreliable, but CPU resources are sufficient.

Animations and effects should become capability-aware.

## 13.4 Raster

```text
Qt Widgets
   |
QPainter/raster
   |
CPU
```

Use for severely constrained hardware or workloads where it measures better.

This should not be considered an embarrassment or an architectural failure. It is a legitimate rendering strategy.

---
~~~~

### 32-bit-and-qt-desktop.md, chapter 17: Qt/Widgets integration

About 32bit-30. Turned down, whole or in part: 32bit-30. From a proposal, and not checked by this project.

~~~~markdown
# 17. Qt Quick and Widgets Integration

Both technologies should share the same:

- data models;
- services;
- settings schema;
- terminology;
- accessibility model;
- UX rules.

Conceptually:

```text
                    Shared application model
                           /         \
                          /           \
                     Qt Quick      Qt Widgets
                         |               |
                  accelerated or       raster
                   software path       path
```

Do not automatically build two complete UIs for every program. Dual presentation should be prioritized for the core desktop shell and high-value system tools.

Avoid indiscriminate `QQuickWidget` embedding where it introduces unnecessary rendering overhead. Prefer clear boundaries such as a Qt Quick shell surface or a Widgets application surface, with explicit integration only where needed.

---

# 18. Saxum Human Interface Specification

The rendering backend must not determine the product's quality.

Create a common Saxum HIG covering:

- typography;
- spacing;
- dimensions;
- iconography;
- color roles;
- high contrast;
- hit targets;
- mouse behavior;
- keyboard navigation;
- focus behavior;
- touch behavior;
- dialogs;
- menus;
- notifications;
- errors;
- accessibility;
- reduced motion;
- high DPI;
- localization;
- RTL layouts;
- responsive behavior.

The same specification should guide:

- Qt Quick;
- Qt Widgets;
- GTK application integration;
- legacy desktop profiles.

---
~~~~

### 32-bit-and-qt-desktop.md, chapter 19: Desktop architecture

About 32bit-8. Turned down, whole or in part: 32bit-8. From a proposal, and not checked by this project.

~~~~markdown
# 19. Saxum Desktop Architecture

Saxum should create a small modular desktop shell rather than turning an XFCE fork into a monolith.

Conceptual architecture:

```text
                         SAXUM DESKTOP
                              |
          +-------------------+-------------------+
          |                   |                   |
      saxum-shell       saxum-session       applications
          |                   |                   |
       Qt Quick          session/services       Qt/GTK
          |                   |
          +-----------+-------+
                      |
               display abstraction
                  /          \
             Wayland         X11
                |              |
          compositor         XLibre
```

The user-visible desktop can be highly polished without requiring every machine to run every KDE service.

---
~~~~

### 32-bit-and-qt-desktop.md, chapter 20: Desktop components

About 32bit-8. Turned down, whole or in part: 32bit-8. From a proposal, and not checked by this project.

~~~~markdown
# 20. Desktop Components

## `saxum-session`

Responsible for:

- login/session startup;
- session shutdown;
- environment setup;
- desktop lifecycle;
- power integration;
- portal/session integration;
- recovery behavior.

It should remain a coherent service rather than a collection of unnecessary micro-processes.

## `saxum-shell`

Initial responsibilities:

- panel;
- task switcher;
- application menu;
- launcher surface;
- workspace UI;
- notifications;
- status indicators;
- tray compatibility where applicable;
- desktop widgets;
- accessibility.

Primary presentation: Qt Quick.

Fallback: software Qt Quick, then simplified/raster presentation as required.

## `saxum-settings`

One coherent settings application.

Recommended internal model:

- shared C++ service/model layer;
- Qt Quick presentation on capable systems;
- Qt Widgets/raster presentation on low-resource systems where worthwhile.

## `saxum-launcher`

Search:

- applications;
- files where indexed;
- settings;
- commands;
- recent items;
- calculator/functions;
- system actions;
- help/documentation where useful.

Do not require a heavyweight full-content indexer merely to launch applications.

## File manager

Initially evaluate mature components such as:

- PCManFM-Qt;
- Thunar;
- selected KDE/Dolphin technology where justified.

Only replace mature software when testing demonstrates a clear Saxum-specific requirement.

---
~~~~

### 32-bit-and-qt-desktop.md, chapter 24: Desktop profiles

About 32bit-8. Turned down, whole or in part: 32bit-8. From a proposal, and not checked by this project.

~~~~markdown
# 24. Modern Desktop Profiles

## Saxum Plasma

Purpose: flagship/high-end desktop.

- KDE Plasma;
- Qt 6;
- Wayland preferred;
- KWin or appropriate compositor;
- GPU-accelerated rendering.

## Saxum Desktop

Purpose: Saxum's native resource-efficient polished desktop.

- custom modular shell;
- Qt Quick shell;
- Qt Widgets system tools where advantageous;
- Wayland/X11 backend abstraction;
- XLibre legacy support.

## Saxum Legacy

Purpose: very constrained systems.

- minimal shell;
- Qt Widgets/raster-first;
- XLibre/X11;
- reduced services;
- minimal effects;
- optional software Qt Quick where benchmarked superior.

## Saxum Embedded

Purpose: devices and specialized systems.

- only necessary services;
- direct DRM/Wayland or suitable embedded graphics path;
- Qt Quick where dynamic UI requires it;
- Widgets/raster where appropriate;
- no unnecessary desktop services.

---
~~~~

### 32-bit-and-qt-desktop.md, chapter 28: Text/font/asset

About 32bit-13. From a proposal, and not checked by this project.

~~~~markdown
# 28. Text, Font, and Asset Optimization

Text rendering and fonts can dominate CPU use on low-end hardware.

Measure:

- font discovery;
- font cache startup;
- shaping;
- fallback selection;
- complex-script rendering;
- large-document scrolling.

Avoid:

- repeatedly scanning the same font paths;
- shipping duplicate fonts unnecessarily;
- repeatedly generating the same assets.

Do not sacrifice internationalization or Unicode to obtain trivial memory savings.

Asset policy:

- reuse icons;
- cache immutable imagery;
- avoid duplicate asset trees;
- limit SVG complexity where it is demonstrably costly;
- choose texture/image formats based on actual rendering cost.

---
~~~~

### 32-bit-and-qt-desktop.md, chapter 30: Graphics stack

About 32bit-5. From a proposal, and not checked by this project.

~~~~markdown
# 30. Graphics Stack

Target architecture:

```text
Applications / desktop shell
            |
           Qt
            |
       Qt Quick / Widgets
            |
       RHI / QPainter
            |
   Wayland / X11 / XLibre
            |
    compositor / X server
            |
        DRM / KMS
            |
        kernel driver
            |
         hardware
```

Exact legacy paths must be determined by actual hardware tests rather than assumptions.

---
~~~~

### 32-bit-and-qt-desktop.md, chapter 39: LLVM libc matrix

About 32bit-2. From a proposal, and not checked by this project.

~~~~markdown
# 39. LLVM libc Test Matrix

At minimum:

```text
                   LLVM libc
                       |
          +------------+------------+
          |                         |
        native                   static
          |                         |
   +------+-------+                 +--------+
   |              |                 |        |
 Qt/desktop    server          rescue      embedded
   |
32-bit + 64-bit
```

Success is not just "LLVM libc builds."

It must demonstrate:

- base system viability;
- toolchain viability;
- Nix viability;
- Qt viability;
- desktop viability;
- 32-bit viability;
- required runtime viability;
- acceptable performance;
- acceptable maintenance burden.

---
~~~~

### 32-bit-and-qt-desktop.md, chapter 41: libc+Qt cross-matrix

About 32bit-2. From a proposal, and not checked by this project.

~~~~markdown
# 41. libc + Qt Cross-Matrix

The build farm must test combinations, not isolated components.

Example matrix:

| libc | UI stack | x86-64 | x86-32 | ARM64 | ARM32 | RISC-V32 |
|---|---|---:|---:|---:|---:|---:|
| LLVM libc | Qt Quick | required | required | required | target | target |
| LLVM libc | Qt Widgets | required | required | required | target | target |
| musl | Qt Quick | required | required | required | required | target |
| musl | Qt Widgets | required | required | required | required | required |
| glibc compat | selected apps | required | required | target | target | target |

"Target" means it must be evaluated before the architecture is declared production-ready; it is not permission to leave the combination permanently untested.

---
~~~~

### 32-bit-and-qt-desktop.md, chapter 46: Static linking

About 32bit-2. From a proposal, and not checked by this project.

~~~~markdown
# 46. Static Linking

Static linking deserves first-class attention for:

- initramfs;
- rescue tools;
- embedded workloads;
- independent recovery environments;
- selected security-critical utilities.

Benchmark:

- startup;
- binary size;
- memory sharing;
- update propagation;
- deployment simplicity;
- reproducibility.

Do not make every desktop application static without evidence; process-shared dynamic libraries can reduce aggregate memory.

---
~~~~

### 32-bit-and-qt-desktop.md, chapter 49: Failure/recovery

About 32bit-26. From a proposal, and not checked by this project.

~~~~markdown
# 49. Desktop Failure and Recovery

The desktop should have defined degraded modes.

Examples:

### Renderer failure

GPU -> software Quick -> Widgets/raster.

### Wayland failure

Wayland -> XLibre/X11 where supported.

### Shell failure

Restart shell without tearing down unrelated user services.

### Service failure

Restart or disable optional service without taking down the desktop.

### Low memory

Reduce caches and optional background work before degrading core usability.

Recovery should be observable and diagnosable.

---
~~~~

### 32-bit-and-qt-desktop.md, chapter 51: Rollback integration

About 32bit-26. From a proposal, and not checked by this project.

~~~~markdown
# 51. Rollback Integration

Updates touching any of these components should be treated as environment-level candidates:

- kernel;
- libc;
- compiler/toolchain;
- Qt;
- graphics stack;
- compositor;
- XLibre;
- desktop shell.

The existing Saxum update model should:

1. plan;
2. checkpoint relevant state;
3. build candidate;
4. assemble candidate;
5. preflight;
6. activate;
7. boot;
8. health-check;
9. commit;
10. rollback on failure.

A graphical candidate should not be considered healthy merely because boot succeeded. Health should include:

- session creation;
- display initialization;
- input;
- shell launch;
- settings launch;
- file manager launch;
- networking;
- basic application execution.

---
~~~~

### 32-bit-and-qt-desktop.md, chapter 52: Nix integration

About 32bit-3. Turned down, whole or in part: 32bit-3. From a proposal, and not checked by this project.

~~~~markdown
# 52. Nix Integration

Nix remains the canonical build/dependency substrate.

Do not create a second package/dependency graph merely to support 32-bit or desktop profiles.

Profile variation should use:

- build flags;
- feature options;
- module selection;
- target-specific derivations only where dependency closure reduction is meaningful.

nix-ninja remains an optional development/incremental compilation accelerator, not the sole release path.

---
~~~~

### 32-bit-and-qt-desktop.md, chapter 57: LLVM libc acceptance

About 32bit-2. From a proposal, and not checked by this project.

~~~~markdown
# 57. LLVM libc Acceptance Criteria

LLVM libc becomes native by default only if it meets a defined threshold in:

- base system build;
- compiler/runtime stack;
- Nix;
- core utilities;
- Qt;
- desktop;
- 32-bit architectures;
- static/rescue workloads where required;
- security testing;
- performance;
- maintenance cost.

A buildable libc is not a release-ready libc.

---
~~~~

### 32-bit-and-qt-desktop.md, chapter 59: Desktop acceptance

About 32bit-8. Turned down, whole or in part: 32bit-8. From a proposal, and not checked by this project.

~~~~markdown
# 59. Saxum Desktop Acceptance Criteria

The desktop is successful when it provides:

- high-quality visual design;
- coherent interaction;
- accessibility;
- internationalization;
- keyboard-first operation;
- responsive pointer/touch behavior where applicable;
- low idle overhead;
- fast enough startup;
- Wayland support;
- XLibre/X11 support;
- renderer fallback;
- low-resource profiles.

The benchmark is **quality at lower cost**, not superficial similarity to KDE.

---
~~~~

### 32-bit-and-qt-desktop.md, chapter 68: Target architecture

About 32bit-5. From a proposal, and not checked by this project.

~~~~markdown
# 68. Target Architecture

The combined architecture is:

```text
                           SAXUM OS
                              |
          +-------------------+-------------------+
          |                   |                   |
       64-bit              32-bit             embedded
          |                   |                   |
    upstream-oriented    maintained fork       target kernel
          |                   |                   |
          +-------------------+-------------------+
                              |
                         native libc
                     LLVM libc / musl
                              |
                 compatibility boundaries
                    glibc/runtime only as needed
                              |
                            Qt 6
                              |
               +--------------+---------------+
               |                              |
           Qt Quick                       Qt Widgets
               |                              |
      dynamic shell / UX              conventional apps
      animation / effects             forms / raster
               |                              |
               +--------------+---------------+
                              |
                     Saxum UI specification
                              |
                     Saxum Desktop shell
                              |
                 +------------+-------------+
                 |                          |
              Wayland                     X11
                 |                          |
        selected compositor              XLibre
                 |                          |
                 +------------+-------------+
                              |
                          DRM/KMS
                              |
                          hardware
```

---
~~~~

### 32-bit-and-qt-desktop.md, chapter 69: Preferred positions

About 32bit-2, 32bit-5. From a proposal, and not checked by this project.

~~~~markdown
# 69. Preferred Technology Position Today

Based on the current evidence, the **directional** recommendation is:

### Kernel

Maintain the 32-bit fork and modernize it rather than freezing it.

### Native libc

Evaluate LLVM libc aggressively as a possible primary Saxum libc. Keep musl fully viable until the matrix proves which should win.

### glibc

Keep as a boundary compatibility technology rather than a foundation-wide dependency unless evidence changes that decision.

### Qt

Use Qt 6 as the main native GUI framework.

Maintain a bounded 32-bit target with current Qt releases.

### Shell

Use Qt Quick as the default technology for the dynamic Saxum shell.

### Conventional applications

Use Qt Widgets where static/raster-oriented behavior is more efficient or simpler.

### Rendering

Support accelerated Quick, software Quick, and Widgets/raster.

### Display

Prefer Wayland where it works well; support XLibre/X11 for legacy and constrained systems.

### Desktop architecture

Build a small modular Saxum Desktop rather than a monolithic XFCE/KDE amalgamation.

### UX

One visual language across hardware tiers.

### Optimization

Measure the complete stack rather than optimizing one toolkit in isolation.

---

# 70. What Success Looks Like

Saxum succeeds when:

1. A maintained 32-bit Linux lineage remains capable of receiving modern security/correctness work.
2. Modern userspace software can be built for the target 32-bit architectures.
3. Current Qt can remain available rather than forcing an old 32-bit-only desktop stack.
4. LLVM libc is either proven viable as the native default or rejected for evidence-based reasons.
5. The desktop can dynamically select the appropriate rendering path.
6. Qt Quick exploits GPUs where that is beneficial.
7. Qt Quick can fall back to CPU/software rendering.
8. Widgets can provide a lower-complexity raster path where it wins.
9. Wayland and XLibre are backend choices rather than ideological camps.
10. Modern and old machines share the same Saxum UX identity.
11. Low-resource systems have materially lower idle/background overhead than conventional stacks on the same hardware.
12. Forks remain bounded and maintainable.
13. Accessibility and standards remain intact.
14. The resulting environments are reproducible, testable, and rollback-safe.

---

# 71. Core Product Principle

Saxum should **not** make old systems modern by pretending their hardware is modern.

It should make them modern by refusing to waste what they have.

Likewise, Saxum should not make modern systems needlessly heavy simply because they have resources to spare.

The architecture should therefore scale **implementation complexity**, not **product quality**.

A modern workstation can render a rich animated shell with a GPU.

A capable 32-bit machine can use the same shell with an older graphics backend.

A CPU-only machine can use software Qt Quick where measured efficient.

A severely constrained machine can use Widgets/raster while retaining the same Saxum interaction language.

That is the intended meaning of:

> **One architecture. Many execution profiles. One product identity.**

---

# 72. Final coding agent Instruction

Treat this document as an architectural specification and engineering decision framework, **not as permission to blindly implement every proposed component**.

The correct first behavior is:

1. Inspect the current Saxum repositories.
2. Map existing work to this document.
3. Identify conflicts and duplicated infrastructure.
4. Establish baseline benchmarks.
5. Verify current upstream assumptions.
6. Build the 32-bit kernel/test foundation.
7. Run LLVM libc and musl side-by-side.
8. Bring up the current Qt release on x86-32 with the smallest possible patchset.
9. Prove Quick accelerated, Quick software, and Widgets/raster paths independently.
10. Prove Wayland and XLibre paths independently where hardware permits.
11. Build a minimal Saxum Desktop shell.
12. Measure it against established desktops.
13. Only then optimize and expand.

When evidence contradicts a recommendation in this proposal, update the proposal and architecture decision record rather than forcing an implementation to match an outdated assumption.

Never substitute speculation for measurement.

Never substitute a new abstraction for a mature standard without a demonstrated need.

Never discard 32-bit support merely because an upstream project no longer prioritizes it.

Never allow 32-bit preservation to become an excuse for an uncontrolled fork.

Never allow low-resource optimization to become an excuse for low-quality software.

---

# Appendix A — Current External References

These URLs should be rechecked by the implementation agent because upstream projects change.

- LLVM libc: https://libc.llvm.org/
- Qt supported platforms: https://doc.qt.io/qt-6/supported-platforms.html
- Qt for Linux: https://doc.qt.io/qt-6/linux.html
- Qt embedded Linux/cross-compilation: https://doc.qt.io/qt-6/configure-linux-device.html
- Qt Quick scene graph renderer: https://doc.qt.io/qt-6/qtquick-visualcanvas-scenegraph-renderer.html
- Qt Quick rendering adaptations: https://doc.qt.io/qt-6/qtquick-visualcanvas-adaptations.html
- Qt 2D graphics: https://doc.qt.io/qt-6/topics-graphics2d.html
- Xfce 4.20 tour: https://xfce.org/about/tour
- XLibre source/releases: https://github.com/X11Libre/xserver/releases

---

# Appendix B — First Deliverables

The first implementation package should contain:

1. `docs/32bit-strategy.md`
2. `docs/libc-evaluation.md`
3. `docs/qt-32bit-strategy.md`
4. `docs/desktop-rendering.md`
5. `docs/desktop-architecture.md`
6. `docs/desktop-hig.md`
7. `benchmark/baseline/`
8. `benchmark/libc/`
9. `benchmark/qt/`
10. `benchmark/desktop/`
11. `benchmark/graphics/`
12. `profiles/hardware/`
13. `profiles/rendering/`
14. CI jobs for x86-32, x86-64, and admitted ARM/RISC-V targets.

The first milestone is not a flashy desktop screenshot. It is a reproducible proof that Saxum can maintain the target architecture.

---

# Appendix C — One-Sentence Mission

> **Saxum will maintain a modern, standards-oriented Linux platform that scales from modern accelerated systems to severely constrained 32-bit hardware by preserving useful architectures, minimizing unnecessary software overhead, and dynamically selecting the simplest system and rendering components capable of delivering a high-quality experience.**

---

# REVISION 2 — IMPLEMENTATION-GRADE ADDENDUM

This addendum upgrades the earlier architecture proposal into a more operational implementation specification. The earlier sections remain in force except where this addendum is more precise. Where the two conflict, this addendum controls.
~~~~

### 32-bit-and-qt-desktop.md, chapter R4: upstream control

About 32bit-22, 32bit-23. Turned down, whole or in part: 32bit-22, 32bit-23. From a proposal, and not checked by this
project.

~~~~markdown
# R4. KERNEL UPSTREAM-INTEGRATION CONTROL

## R4.1 Upstream Intake Ledger

The 32-bit kernel repository MUST maintain a machine-readable upstream intake ledger.

Minimum fields:

```text
upstream_commit
category
selected
reason
saxum_patch
conflict
security_relevance
test_status
```

## R4.2 Security Priority

For every relevant upstream security fix:

1. identify affected Saxum code;
2. classify impact;
3. port or prove unaffected;
4. test;
5. record disposition.

“Not cherry-picked” MUST have a reason.

## R4.3 UAPI Changes

A kernel change affecting userspace ABI MUST trigger an ADR/review before release.

This includes:

- syscall ABI;
- ioctl structures;
- proc/sysfs ABI used by supported software;
- device UAPI;
- signal ABI;
- time ABI.

## R4.4 Removal Proof

For significant deleted kernel code, retain evidence showing:

```text
previous code
reachability analysis
affected configs
affected architectures
userspace consumers
replacement
tests
resource measurement
```

This creates an auditable reason for the downstream divergence.

---
~~~~

### 32-bit-and-qt-desktop.md, chapter R5: libc contract

About 32bit-2, 32bit-3. Turned down, whole or in part: 32bit-3. From a proposal, and not checked by this project.

~~~~markdown
# R5. LIBC ARCHITECTURE CONTRACT

## R5.1 libc Selection Must Be Reversible During Evaluation

Until the native libc decision is finalized, Saxum MUST support side-by-side build evaluation.

Do not bake one libc into source-level assumptions unnecessarily.

## R5.2 Native API Rule

New Saxum code SHOULD prefer:

1. ISO C/C++;
2. POSIX;
3. standardized Linux interfaces;
4. documented platform abstractions;
5. libc-specific extensions only when the requirement is explicit.

## R5.3 LLVM libc Promotion Gate

LLVM libc becomes the native default only after passing all required Saxum workload gates.

At minimum:

- C library tests;
- compiler/runtime;
- Nix;
- core userspace;
- networking;
- Qt Core;
- Qt GUI;
- Qt Widgets;
- Qt Quick;
- desktop shell;
- required runtimes;
- x86-32;
- x86-64;
- required ARM/RISC-V tiers;
- static/rescue;
- ABI;
- security;
- performance;
- maintenance.

No single benchmark can override a critical compatibility failure.

## R5.4 LLVM libc Coverage Tracking

Because LLVM libc explicitly documents growing coverage, Saxum MUST maintain a generated compatibility report identifying:

- implemented APIs used by Saxum;
- missing APIs;
- implemented-but-failing APIs;
- unsupported extensions;
- application blockers;
- upstream issue references.

The report should be regenerated against each LLVM libc update.

## R5.5 Overlay Mode

LLVM libc overlay mode SHOULD be used for controlled experiments where useful.

The overlay result MUST NOT be interpreted as proof that LLVM libc can replace the native system libc unless the complete loader/ABI/environment requirements are also satisfied.

---
~~~~

### 32-bit-and-qt-desktop.md, chapter R6: musl tracking

About 32bit-2. From a proposal, and not checked by this project.

~~~~markdown
# R6. MUSL COMPATIBILITY AND SECURITY TRACKING

musl remains a maintained candidate/reference.

The release process MUST monitor current musl security advisories and ABI changes.

The current musl release history records security advisories affecting older releases and the 32-bit time64 transition. These are examples of why Saxum must track upstream release notes rather than freezing a historical snapshot.

Source:
https://musl.libc.org/

---
~~~~

### 32-bit-and-qt-desktop.md, chapter R8: rendering contract

About 32bit-5. From a proposal, and not checked by this project.

~~~~markdown
# R8. QT QUICK RENDERING CONTRACT

## R8.1 Supported Renderers

Saxum SHOULD treat these as separate tested capabilities:

```text
RHI + Vulkan
RHI + OpenGL
software scene graph
Widgets/QPainter
```

Available backends vary by platform; the profile system must reflect actual availability.

## R8.2 No Renderer Assumption in Application Logic

Application state/business logic MUST NOT depend on whether the UI is GPU- or CPU-rendered.

A renderer failure is not an application-data failure.

## R8.3 Software Quick Is a Real Target

Software Quick MUST be exercised with:

- shell startup;
- panel;
- launcher;
- animations on/off;
- scrolling;
- menu open/close;
- window/task switching;
- accessibility.

The project should identify the hardware point where software Quick stops being preferable to Widgets.

## R8.4 Quick Effects Budget

Every effect that adds continuous rendering work SHOULD have an explicit budget and disable/reduction behavior.

Examples:

- blur;
- shadow;
- glow;
- translucent layers;
- particle effects;
- complex shaders.

---
~~~~

### 32-bit-and-qt-desktop.md, chapter R12: shell interfaces

About 32bit-8. Turned down, whole or in part: 32bit-8. From a proposal, and not checked by this project.

~~~~markdown
# R12. SAXUM SHELL INTERFACES

The core shell SHOULD be broken into explicit services/models without becoming a microservice swarm.

Minimum conceptual interfaces:

```text
SessionModel
DisplayModel
WindowModel
WorkspaceModel
ApplicationModel
NotificationModel
PowerModel
SettingsModel
LauncherModel
```

Presentation consumes these models.

The models own policy/state access.

Hardware/display-specific mechanisms remain below the model boundary.

---
~~~~

### 32-bit-and-qt-desktop.md, chapter R13: presentation contract

About 32bit-30. Turned down, whole or in part: 32bit-30. From a proposal, and not checked by this project.

~~~~markdown
# R13. QUICK/WIDGETS PRESENTATION CONTRACT

## R13.1 Shared Behavior

Quick and Widgets implementations MUST consume equivalent models and expose equivalent operations.

## R13.2 Where Dual UIs Are Justified

Prioritize dual presentations for:

- settings;
- core administration tools;
- launcher where necessary;
- key recovery UI.

Do not require every third-party app to implement two interfaces.

## R13.3 Shared Design Tokens

Create machine-readable tokens for:

- spacing;
- font sizes;
- colors;
- corner radii;
- control heights;
- focus styles;
- icon sizes;
- animation durations.

Quick and Widgets should derive from the same token source where practical.

---
~~~~

### 32-bit-and-qt-desktop.md, chapter R20: graphics memory

About 32bit-33. From a proposal, and not checked by this project.

~~~~markdown
# R20. GRAPHICS MEMORY MANAGEMENT

GPU memory must be treated separately from system RAM.

Track:

- textures;
- buffers;
- render targets;
- caches;
- compositor allocations;
- Qt Quick scene resources.

On constrained systems avoid retaining assets indefinitely.

---
~~~~

### 32-bit-and-qt-desktop.md, chapter R21: asset lifetime

About 32bit-34. From a proposal, and not checked by this project.

~~~~markdown
# R21. ASSET LIFETIME POLICY

Desktop assets should have explicit lifetime classes:

```text
static shared
session cached
window cached
transient
regenerable
```

Use the shortest useful lifetime consistent with UX.

This reduces old-machine memory pressure without making interactions sluggish.

---
~~~~

### 32-bit-and-qt-desktop.md, chapter R26: rollback/health

About 32bit-26. From a proposal, and not checked by this project.

~~~~markdown
# R26. ROLLBACK HEALTH MODEL

A candidate graphical environment has these states:

```text
ASSEMBLED
BOOTABLE
DISPLAY-READY
SESSION-READY
INTERACTIVE
HEALTHY
KNOWN-GOOD
```

A candidate does not become `KNOWN-GOOD` merely because the kernel booted.

Repeated graphical failure must trigger rollback according to the existing Saxum transaction model.

---
~~~~

### 32-bit-and-qt-desktop.md, chapter R29: dependency review, R30 third-party adoption, R31 owners

About 32bit-43. Turned down, whole or in part: 32bit-43. From a proposal, and not checked by this project.

~~~~markdown
# R29. DEPENDENCY REVIEW GATE

Adding a dependency requires answering:

```text
What unique function?
Why current implementation insufficient?
Why not standard API?
Why not existing Saxum service?
Runtime cost?
Closure cost?
Security cost?
Maintenance cost?
32-bit status?
Wayland/X11 status?
```

The answers should be recorded in the change description or ADR for significant dependencies.

---

# R30. THIRD-PARTY COMPONENT ADOPTION

Before adopting a component from KDE/Xfce/LXQt/EFL/another project:

1. inspect license;
2. inspect maintenance activity;
3. inspect supported architectures;
4. inspect dependencies;
5. inspect test coverage;
6. inspect release cadence;
7. inspect security response;
8. benchmark its real cost;
9. determine whether integration or forking is required.

Reuse is preferred, but uncritical reuse is not.

---

# R31. DESKTOP CODE OWNERSHIP

Each desktop component must have one clear owner.

Example:

```text
shell        Desktop owner
session      System/Desktop owner
renderer     Graphics owner
Qt port      Toolchain/Desktop owner
libc         Toolchain owner
XLibre       Graphics/platform owner
kernel       Kernel owner
benchmarks   Performance owner
```

Ownership can be one person initially but must be explicit.

---
~~~~

### 32-bit-and-qt-desktop.md, chapter R33: grades of failure

About 32bit-42. Turned down, whole or in part: 32bit-42. From a proposal, and not checked by this project.

~~~~markdown
# R33. CI FAILURE SEVERITY

Classify CI failures:

```text
BLOCKER    release impossible
CRITICAL   target unusable / security / ABI break
MAJOR      required function broken
MINOR      noncritical regression
INFO       measurement variation/documentation
```

Do not allow “old architecture” to downgrade a CRITICAL ABI/security failure into INFO.

---
~~~~

### 32-bit-and-qt-desktop.md, chapter R37: to R52 rules for coding agents

About 32bit-43. Turned down, whole or in part: 32bit-43. From a proposal, and not checked by this project.

~~~~markdown
# R37. AI CODING-AGENT CHANGE CONTROL

The coding agent is an implementation agent, not the architecture authority.

For significant changes it MUST produce:

```text
problem
current behavior
proposed change
files affected
upstream relationship
tests
benchmark
rollback
risk
```

The agent MAY make small low-risk implementation decisions without an ADR, but MUST stop and record an ADR for architectural decisions listed in this specification.

---

# R38. AGENT SEARCH REQUIREMENTS

Before implementing functionality, the coding agent should search:

- current repository;
- existing Saxum abstractions;
- current upstream source;
- current documentation;
- current tests;
- existing dependencies.

Do not implement a duplicate component because the agent failed to discover an existing one.

---

# R39. AGENT PATCH DISCIPLINE

Prefer:

- small commits;
- one logical change per commit;
- tests with fixes;
- no drive-by formatting;
- no unrelated refactors;
- no broad source rewrites merely to change style.

This keeps AI-generated patches reviewable.

---

# R40. AGENT STOP CONDITIONS

The coding agent should stop implementation and produce an ADR/report when it discovers:

- incompatible ABI assumptions;
- major upstream divergence;
- security regression;
- duplicate architecture;
- unexpectedly large patchset;
- missing test infrastructure;
- unclear ownership;
- irreversible migration;
- inability to validate a hardware-sensitive change.

The agent should still continue useful research; “stop” means stop speculative implementation, not abandon the task.

---

# R41. AGENT NO-SILENT-ARCHITECTURE-DRIFT RULE

The coding agent MUST NOT silently change:

- native libc;
- ABI;
- CPU baseline;
- rendering policy;
- display backend architecture;
- system environment model;
- package authority;
- rollback semantics.

Those changes require an ADR.

---

# R42. AGENT TEST COMPLETENESS RULE

For every code change, the agent should ask:

```text
What is the fastest test?
What is the relevant unit test?
What is the integration test?
What is the regression test?
What is the failure-path test?
What is the performance implication?
```

Not every change needs every category, but the omission should be deliberate.

---

# R43. AGENT PERFORMANCE RULE

The agent MUST NOT call a code change an “optimization” unless there is measured evidence or a defensible complexity/resource rationale.

Before optimization:

```text
baseline
profile
bottleneck
change
benchmark
regression check
```

---

# R44. AGENT UPSTREAM RULE

When a change is applicable outside Saxum:

- determine whether upstream accepts contributions;
- prepare upstream-quality code where practical;
- reference the upstream issue/PR;
- retain a temporary Saxum patch only as needed.

---

# R45. AGENT DOCUMENTATION RULE

Every significant architectural discovery should update documentation while the context is fresh.

Do not create a large undocumented “temporary” implementation that later becomes permanent.

---

# R46. REQUIRED FIRST coding agent PROMPT

The implementation agent should effectively be instructed:

```text
You are implementing Saxum, not inventing a generic Linux distro.

Treat the supplied Saxum architecture specification as the desired architectural contract.
Treat the current repository as the source of truth for what actually exists.
Treat primary upstream sources as the authority for current upstream behavior.

Do not blindly implement the entire specification.
First inventory the repository and identify what is already implemented.
Create an architecture gap report using IMPLEMENTED/PARTIAL/MISSING/CONFLICTING/UNKNOWN.

Before changing architecture:
  inspect existing code,
  inspect tests,
  inspect upstream equivalents,
  identify standards,
  identify ownership,
  identify rollback implications.

Before optimizing:
  establish a reproducible baseline,
  profile the real bottleneck,
  make the smallest justified change,
  rerun the benchmark.

The 32-bit target is a first-class platform, not a frozen compatibility mode.
Maintain it as a living Linux lineage.
Use a modern 32-bit ABI with time64 and large-file support.
Treat UAPI layout and C/C++ ABI as explicit contracts.

Evaluate LLVM libc and musl objectively.
Do not make LLVM libc the default merely because the architecture favors it.
Do not preserve musl merely because it is familiar.
Let the workload matrix decide.

Maintain current Qt 6 on 32-bit with a bounded patchset.
Do not create a giant private Qt fork.

Use Qt Quick for dynamic shell workloads when it measures well.
Use Widgets where static/raster workloads measure better.
Support software Qt Quick.
Do not equate GPU presence with GPU superiority.

Treat Wayland and XLibre as display backends selected by capability and policy.
Do not scatter display-specific code through applications.

Build Saxum Desktop as a modular shell and service layer.
Do not create duplicate KDE/Xfce services merely to obtain familiar features.
Reuse mature components before rewriting them.

Every significant change must leave the system more testable and more understandable.
Every long-lived fork must have an owner, patch inventory, test matrix, and rebase plan.
Never silently change architecture.
```

---

# R47. FIRST IMPLEMENTATION DELIVERABLES

The first coding agent milestone SHOULD create:

```text
docs/architecture/implementation-status.md
docs/architecture/32bit-abi.md
docs/architecture/32bit-cpu-policy.md
docs/architecture/kernel-lineage.md
docs/architecture/libc-decision.md
docs/architecture/qt-32bit.md
docs/architecture/rendering.md
docs/architecture/display.md
docs/architecture/desktop.md
docs/architecture/hig.md

docs/adr/ADR-0001-x86-32-cpu-baseline.md
docs/adr/ADR-0002-32bit-abi-time64.md
docs/adr/ADR-0003-kernel-lineage.md

docs/benchmarks/baseline.md
profiles/hardware/*.json
profiles/rendering/*.json
```

The exact paths can follow the existing repository layout.

---

# R48. FIRST RESEARCH REPORT CONTENT

The architecture gap report must answer:

### Kernel

- What is the current Saxum kernel?
- Is a 32-bit fork already present?
- Which architectures exist?
- What upstream baseline?
- What has already been removed?
- What is already modernized?

### libc

- Current libc?
- Where is it selected?
- Can LLVM libc build?
- Can musl build?
- What breaks?
- What ABI assumptions exist?

### Qt

- Current Qt version?
- Current patches?
- x86-32 status?
- Current graphics backend?
- Quick status?
- Widgets status?

### Desktop

- Current shell?
- Existing XFCE-derived work?
- Existing KDE reuse?
- Existing services?
- X11/Wayland?
- XLibre?

### Performance

- Current idle RSS?
- CPU?
- wakeups?
- startup?
- first frame?
- application launch?

---

# R49. SUCCESS CRITERIA FOR THE FIRST IMPLEMENTATION STAGE

The first stage succeeds when the project has **evidence**, not merely code:

- x86-32 is reproducibly buildable;
- ABI is documented;
- time64 path is understood;
- large-file path is verified;
- current libc baseline is measurable;
- LLVM libc can be evaluated;
- Qt 6 32-bit build status is known;
- Quick/Widgets renderer capabilities are known;
- Wayland/XLibre status is known;
- existing desktop work is mapped;
- benchmark baseline exists;
- major architectural conflicts are recorded as ADRs.

---

# R50. FINAL ENGINEERING STANDARD

Saxum should aspire to the quality bar of serious infrastructure projects:

- explicit requirements;
- explicit assumptions;
- explicit interfaces;
- reproducible evidence;
- bounded complexity;
- measurable performance;
- controlled change;
- traceable provenance;
- robust failure recovery;
- security-aware design;
- maintainable upstream relationships.

The project is not successful because it has many features.

It is successful when its features compose into a system whose behavior can be explained, tested, reproduced, optimized, recovered, and maintained.

---

# R51. FINAL ARCHITECTURE STATEMENT

The recommended Saxum direction is:

```text
Modern Linux kernel + maintained 32-bit lineage
                    |
             explicit 32-bit ABI
                    |
          LLVM libc / musl evaluation
                    |
       glibc compatibility at boundary
                    |
                   Qt 6
                    |
          +---------+---------+
          |                   |
      Qt Quick            Qt Widgets
          |                   |
     dynamic UI          conventional UI
          |                   |
    GPU or software          raster
          |                   |
          +---------+---------+
                    |
              Saxum Desktop
                    |
           +--------+--------+
           |                 |
        Wayland            X11
           |                 |
      compositor          XLibre
           |                 |
           +--------+--------+
                    |
                 DRM/KMS
                    |
                  kernel
                    |
                 hardware
```

This architecture is deliberately capable of serving both modern and extremely constrained machines without turning either into a second-class platform.

---

# R52. Final Directive to the coding agent

**Do not confuse ambition with permission to rewrite everything.**

Preserve working architecture where it satisfies the requirements.
Replace components only when evidence shows the replacement improves the system.
Preserve 32-bit capability deliberately.
Modernize retained infrastructure.
Measure resource cost.
Keep current Qt.
Evaluate LLVM libc seriously.
Maintain musl as a credible alternative until the evidence decides.
Use Quick where dynamic rendering benefits.
Use Widgets where raster/static workloads benefit.
Use software Quick when it wins.
Use XLibre where legacy systems need it.
Use Wayland where modern systems benefit from it.
Keep the desktop modular.
Keep compatibility at boundaries.
Keep the build graph authoritative.
Keep environments rollback-safe.
Keep every fork explainable.

The target is not the smallest possible Linux system.

The target is:

> **The highest-quality, lowest-resource, standards-oriented, maintainable Saxum system that can realistically be engineered across the full supported hardware spectrum.**
~~~~

### two-c-libraries.md, chapter 1: Executive decision

About duallibc-1. Turned down, whole or in part: duallibc-1. From a proposal, and not checked by this project.

~~~~markdown
# 1. Executive decision

Saxum shall use **three libc/linking domains**:

```text
                         SAXUM
                            │
             ┌──────────────┴──────────────┐
             │                             │
       BOOTSTRAP PLANE                NORMAL ROOT
             │                             │
       static musl                 ┌───────┴────────┐
                                   │                │
                              SYSTEM PLANE     APPLICATION PLANE
                                   │                │
                             dynamic musl      dynamic glibc
                                   │                │
                              SixOS / s6         KDE / Qt
                              base utilities     Steam
                              lightweight        browsers
                              services           games
                                                  developer tools
```

This is the canonical architecture.

Do **not** implement Saxum as:

```text
everything = musl
```

Do **not** implement Saxum as:

```text
everything = glibc
```

Do **not** implement Saxum as:

```text
every binary is statically linked
```

Do **not** attempt to make musl and glibc libraries interchangeable.

The libc boundary is an intentional architectural boundary.

---
~~~~

### two-c-libraries.md, chapter 2: Core principle

About duallibc-1. Turned down, whole or in part: duallibc-1. From a proposal, and not checked by this project.

~~~~markdown
# 2. Core design principle

The operating system should be understood as a set of **Nix dependency closures**, not as a traditional distribution where `/usr/lib` determines the system ABI.

The fundamental model is:

```text
package
    │
    ├── build environment
    │
    ├── libc domain
    │
    ├── dynamic loader
    │
    └── dependency closure
```

A musl executable carries a dependency closure containing musl.

A glibc executable carries a dependency closure containing glibc.

Nix already operates in this general model: dynamically linked Nixpkgs binaries have their ELF interpreter pointing into `/nix/store`, and library dependencies are similarly resolved from store paths rather than relying on a traditional global `/lib64`.

This should be treated as a feature, not worked around.

---
~~~~

### two-c-libraries.md, chapter 3: Three domains

About duallibc-1. Turned down, whole or in part: duallibc-1. From a proposal, and not checked by this project.

~~~~markdown
# 3. The three domains

## 3.1 Bootstrap domain

### Purpose

Provide the minimum environment necessary to:

* boot the kernel;
* discover storage;
* mount filesystems;
* locate `/nix/store`;
* load required kernel modules;
* initialize basic devices;
* launch the real root;
* recover from a damaged normal userspace.

### libc

```text
musl
```

### Linking

```text
static
```

### Typical components

* BusyBox
* minimal shell
* mount
* switch_root
* modprobe
* filesystem tools
* static s6 components where useful
* emergency/recovery utilities

### Rule

**Keep this environment static unless there is a compelling technical reason not to.**

The static bootstrap exists specifically so that the system can function before its normal dynamic runtime is available.

---
~~~~

### two-c-libraries.md, chapter 4: Dynamic-musl system

About duallibc-1, duallibc-7. Turned down, whole or in part: duallibc-1, duallibc-7. From a proposal, and not checked by
this project.

~~~~markdown
# 4. Dynamic-musl system domain

This domain replaces the current assumption that SixOS's normal userspace should be static-musl.

SixOS should become a **dynamic-musl environment**.

### Primary responsibilities

* system supervision;
* service management;
* basic POSIX environment;
* system utilities;
* lightweight daemons;
* network initialization;
* logging;
* time synchronization;
* device/event handling;
* system maintenance;
* recovery from normal userspace failures.

### Examples

```text
s6
s6-rc
execline
BusyBox
core utilities
network utilities
logging
getty
cron
small daemons
```

The exact package list should be determined empirically rather than blindly converting every existing package.

### Rule

If a component primarily exists to operate the machine rather than to provide the graphical/application environment, **prefer dynamic musl**.

---
~~~~

### two-c-libraries.md, chapter 8: Nix boundary

About duallibc-1. Turned down, whole or in part: duallibc-1. From a proposal, and not checked by this project.

~~~~markdown
# 8. Nix is the boundary mechanism

Do not create a traditional global libc selection mechanism.

Do not implement:

```text
/etc/libc.conf
```

Do not use `LD_LIBRARY_PATH` globally to select libc.

Do not make `/lib/libc.so` dynamically switch between musl and glibc.

Do not make users manually select loaders.

Instead:

```text
Nix derivation
      ↓
ELF interpreter
      ↓
Nix store
      ↓
correct libc closure
```

Nixpkgs already patches dynamically linked binaries so their interpreter points to an appropriate store path; this is fundamental to the Nix model.

---
~~~~

### two-c-libraries.md, chapter 17: Package classification

About duallibc-1. Turned down, whole or in part: duallibc-1. From a proposal, and not checked by this project.

~~~~markdown
# 17. Package classification

Every Saxum package should eventually fall into one of four categories:

```text
bootstrap-static-musl
system-dynamic-musl
application-dynamic-glibc
dual-build
```

## `bootstrap-static-musl`

Examples:

```text
initramfs BusyBox
emergency tools
minimal recovery shell
```

## `system-dynamic-musl`

Examples:

```text
s6
s6-rc
execline
system utilities
lightweight daemons
```

## `application-dynamic-glibc`

Examples:

```text
KDE
Qt
KWin
Steam
Firefox
development environments
```

## `dual-build`

Some libraries may eventually need:

```text
foo-musl
foo-glibc
```

when both domains consume the same upstream project.

This is expected.

---
~~~~

### two-c-libraries.md, chapter 29: System profile

About duallibc-1. Turned down, whole or in part: duallibc-1. From a proposal, and not checked by this project.

~~~~markdown
# 29. System profile

The system profile should expose:

```text
/nix/store/...-system-profile/
```

with links to:

```text
bin/
lib/
share/
```

as appropriate.

The user should see a normal operating system.

Internally, the store retains the ABI separation.

---
~~~~

### two-c-libraries.md, chapter 42: Rebuild policy

About duallibc-7. Turned down, whole or in part: duallibc-7. From a proposal, and not checked by this project.

~~~~markdown
# 42. Rebuild policy

Do not define:

```text
libc changed → rebuild entire world
```

Instead:

```text
libc changed
    │
    ├── update libc
    │
    ├── evaluate affected closures
    │
    └── rebuild consumers only when required by ABI/API/build policy
```

Nix's content-addressed dependency model should determine what actually needs rebuilding.

The agent should not implement a simplistic "rebuild everything" policy.

---
~~~~

### two-c-libraries.md, chapter 45: Dependency direction

About duallibc-1. Turned down, whole or in part: duallibc-1. From a proposal, and not checked by this project.

~~~~markdown
# 45. Dependency direction

The preferred dependency direction is:

```text
BOOTSTRAP
    ↓
SYSTEM / MUSL
    ↓
DESKTOP / GLIBC
    ↓
APPLICATIONS
```

Do not create:

```text
musl system service
    ↓
KDE library
```

unless there is a compelling architectural reason.

Prefer the opposite:

```text
system service
    ↓
kernel / IPC
    ↓
desktop
```

The base should be able to exist without KDE.

---
~~~~

### two-c-libraries.md, chapter 46: SixOS relationship

About duallibc-7. Turned down, whole or in part: duallibc-7. From a proposal, and not checked by this project.

~~~~markdown
# 46. SixOS relationship

SixOS should be treated as the **system userspace abstraction layer**.

Conceptually:

```text
SixOS
 │
 ├── Nix compatibility
 ├── POSIX environment
 ├── s6
 ├── system utilities
 ├── base services
 └── musl runtime
```

The graphical desktop should not become part of SixOS itself.

Instead:

```text
SixOS
    ↓
Saxum system configuration
    ↓
glibc desktop closure
```

This keeps SixOS useful for:

* headless systems;
* servers;
* containers;
* recovery;
* minimal installations;
* Saxum desktop installations.

---

# 47. SixOS should not expose libc implementation details unnecessarily

A SixOS package should not need to say:

```text
I am a musl package
```

in its user-facing interface.

The package/build infrastructure knows.

For example:

```text
sixos.s6
sixos.busybox
sixos.networking
```

should resolve to their musl-native implementations through the package definitions.

The ABI should be visible to developers and build tooling, not users performing normal system administration.

---
~~~~

### two-c-libraries.md, chapter 48: Source tree

About duallibc-1. Turned down, whole or in part: duallibc-1. From a proposal, and not checked by this project.

~~~~markdown
# 48. Recommended source tree

A possible Saxum source layout:

```text
saxum/
├── flake.nix
├── flake.lock
│
├── lib/
│   ├── platforms.nix
│   ├── libc.nix
│   ├── package-policy.nix
│   └── closure-checks.nix
│
├── pkgs/
│   ├── bootstrap/
│   ├── sixos/
│   ├── system/
│   ├── desktop/
│   ├── compatibility/
│   └── overlays/
│
├── modules/
│   ├── system/
│   ├── services/
│   ├── desktop/
│   └── compatibility/
│
├── tests/
│   ├── boot/
│   ├── libc/
│   ├── closures/
│   ├── desktop/
│   └── recovery/
│
└── systems/
    └── x86_64-linux/
```

The exact structure may differ from the existing Saxum repository. Preserve existing project conventions where they are sound.

---
~~~~

### two-c-libraries.md, chapter 49: Policy module

About duallibc-1. Turned down, whole or in part: duallibc-1. From a proposal, and not checked by this project.

~~~~markdown
# 49. Suggested libc policy module

Conceptually define:

```text
libcPolicy = {
    bootstrap = "musl-static";

    system = "musl-dynamic";

    desktop = "glibc-dynamic";

    applications = "glibc-dynamic";
};
```

This should be declarative policy, not scattered conditionals.

Packages can then be classified centrally.

---
~~~~

### two-c-libraries.md, chapter 59: gcompat not primary

About duallibc-1. Turned down, whole or in part: duallibc-1. From a proposal, and not checked by this project.

~~~~markdown
# 59. Do not use `gcompat` as the primary architecture

Saxum should not make:

```text
glibc application
    ↓
gcompat
    ↓
musl
```

the normal desktop strategy.

If a program genuinely requires glibc, provide glibc.

The whole point of the application plane is to avoid unnecessary ABI emulation.

Compatibility layers remain useful for isolated cases but should not become the foundation.

---
~~~~

### two-c-libraries.md, chapter 60: Don't duplicate OS

About duallibc-1. Turned down, whole or in part: duallibc-1. From a proposal, and not checked by this project.

~~~~markdown
# 60. Do not duplicate the entire operating system

The goal is not:

```text
musl distro
+
glibc distro
```

installed side by side.

The goal is:

```text
one Saxum system
+
two native dependency domains
```

Only packages actually required by both domains are duplicated.

The Nix store makes this natural.

---
~~~~

### two-c-libraries.md, chapter 64: Hardware scalability

About duallibc-1. Turned down, whole or in part: duallibc-1. From a proposal, and not checked by this project.

~~~~markdown
# 64. Hardware scalability

The architecture should allow Saxum to produce profiles.

## Minimal Saxum

```text
static bootstrap
+
dynamic musl SixOS
+
s6
+
minimal services
```

## Desktop Saxum

```text
minimal system
+
dynamic glibc
+
KDE Plasma
```

## Full workstation

```text
desktop
+
Steam
+
development
+
multimedia
```

This allows the same underlying architecture to target substantially different hardware without changing the fundamental ABI design.

---
~~~~

### two-c-libraries.md, chapter 70: Migration

About duallibc-7. Turned down, whole or in part: duallibc-7. From a proposal, and not checked by this project.

~~~~markdown
# 70. Migration from current SixOS

Current:

```text
SixOS
    ↓
BusyBox
    ↓
static musl
```

Target:

```text
SixOS
    ↓
dynamic musl
    ↓
shared musl runtime
```

The conversion should occur in stages.

## Stage A

Identify every SixOS package currently statically linked.

Produce:

```text
package
ELF type
interpreter
libc
runtime dependencies
```

## Stage B

Separate:

```text
initramfs-only
```

from:

```text
normal-rootfs
```

## Stage C

Keep initramfs packages static.

## Stage D

Build normal-rootfs packages dynamically against musl.

## Stage E

Validate that no normal SixOS package unexpectedly depends on glibc.

## Stage F

Introduce the glibc application closure.

---
~~~~

### two-c-libraries.md, chapter 71: Migration not blind rebuild

About duallibc-7. Turned down, whole or in part: duallibc-7. From a proposal, and not checked by this project.

~~~~markdown
# 71. Migration should not be a blind rebuild

Do not simply change:

```text
-static
```

to:

```text
-dynamic
```

and rebuild everything.

The agent must inspect:

* build flags;
* compiler wrapper;
* linker;
* runtime interpreter;
* library search paths;
* package fixups;
* generated wrappers;
* tests;
* service launchers.

Nixpkgs' standard environment performs substantial build/fixup work automatically, including dynamic linking and shebang handling, so the correct approach is to integrate with that machinery rather than manually recreating it.

---
~~~~

### two-c-libraries.md, chapter 72: Package graph target

About duallibc-1. Turned down, whole or in part: duallibc-1. From a proposal, and not checked by this project.

~~~~markdown
# 72. Package graph target

The final graph should resemble:

```text
                         ┌───────────────┐
                         │ Linux Kernel  │
                         └───────┬───────┘
                                 │
                    ┌────────────┴────────────┐
                    │                         │
             Bootstrap                  Normal system
             static musl                     │
                                             │
                                      ┌──────┴──────┐
                                      │             │
                                   SixOS         Desktop
                                    musl          glibc
                                      │             │
                                   s6/rc          KDE
                                      │             │
                                  services        Qt
                                      │             │
                                      └──────┬──────┘
                                             │
                                         Applications
```

The key property is:

```text
Desktop → System → Bootstrap
```

not:

```text
System → Desktop
```

---

# 73. What success looks like

A successful Saxum installation should behave like a normal Linux desktop to the user.

The user should be able to:

```text
boot
login
start KDE
run applications
install packages
compile software
run Steam
run containers
```

without knowing which libc each component uses.

Internally:

```text
s6                    → musl
SixOS                 → musl
system services       → musl
KDE                   → glibc
Qt                    → glibc
Steam                 → glibc
applications          → glibc
initramfs             → static musl
```

The separation should be visible primarily to developers and the package system.

---

# 74. Architectural rationale

This design deliberately combines the strongest properties of the three approaches.

### Static musl

Used where it is actually valuable:

```text
bootstrap
recovery
```

Advantages:

* self-contained;
* tiny;
* reliable before the root filesystem exists;
* easy recovery.

### Dynamic musl

Used where simplicity and smallness matter:

```text
SixOS
s6
system services
```

Advantages:

* small libc;
* shared runtime;
* no mass static rebuild requirement;
* small base closure;
* good fit for minimal services.

### Dynamic glibc

Used where compatibility matters:

```text
KDE
Qt
Steam
games
browsers
development
third-party software
```

Advantages:

* maximum Linux application compatibility;
* mature desktop ecosystem;
* broad binary compatibility;
* fewer surprises with proprietary software.

Nix provides the mechanism that allows all three to coexist without requiring the filesystem itself to pretend that they are one ABI.

---

# 75. Final architectural statement

Saxum should be implemented as a **single Nix-managed operating system containing multiple explicitly separated runtime ABI domains**.

The system is not a musl distribution with glibc compatibility.

It is not a glibc distribution with a musl compatibility layer.

It is:

```text
                 SAXUM
                   │
          ┌────────┴────────┐
          │                 │
       MUSL DOMAIN       GLIBC DOMAIN
          │                 │
     system plane      application plane
          │                 │
       SixOS/KDE?         KDE/apps
          │                 │
          └────────┬────────┘
                   │
                 kernel
```

with a third static-musl bootstrap domain below both.

More precisely:

```text
                    APPLICATIONS
                         │
                    dynamic glibc
                         │
                KDE / Qt / desktop
                         │
                 dynamic glibc
                         │
────────────────────────────────────────
                 PROCESS BOUNDARY
────────────────────────────────────────
                    SixOS/system
                         │
                    dynamic musl
                         │
                      s6/s6-rc
                         │
────────────────────────────────────────
                    BOOTSTRAP
                         │
                    static musl
                         │
                       kernel
```

The **Nix store is the actual separation mechanism**.

Do not construct artificial global libc directories.

Do not make libc selection global.

Do not mix the two ABIs in one process.

Do not rebuild the world when a libc changes unless dependency analysis actually requires it.

Do not compromise the system plane to accommodate application compatibility.

Instead, let Nix construct independent closures and let the Linux kernel provide the common process boundary.

This should be considered the canonical Saxum libc architecture going forward.
~~~~
