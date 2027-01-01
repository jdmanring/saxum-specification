# The foundation

`foundation.md`, made on 2027-01-01 from draft 0.14 of the specification.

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

What Saxum should take over from SixOS, the work of Adam Joseph that joins Nix with s6, what it should only learn from
its relatives, and one page of principles.

**Decided for this subject:**

- SixOS is used at a fixed revision with a short list of patches, and not as a fork (SIX-12 in the list of ideas).
- Its license is GPL-3.0-only. A patch to it has the same license. What this project writes itself is MPL-2.0. `infuse`
  is MIT.
- There are three editions: KDE, XFCE, and server. A further profile, such as "Core" or "Minimal", is not wanted (§2.1).
- The principles are part of the specification where they can be checked. The rest is taste.

**What the editor thinks:**

- **SixOS is the right base today and the largest dependence on one person.** Nearly all of its changes come from one
  author. I turned down a fork because one person cannot maintain it. But a list of patches that grows is a fork with
  another name. It grew from 10 patches to 15 between September and December 2026. I propose 20 as the number at which
  the question is opened again. Say whether a number is the right measure.
- **Finix is the way out that I would try first.** It has more people, the MIT license, 84 folders of service modules,
  and the module system that every user of NixOS knows. It starts services with finit, and I would keep s6. Its service
  descriptions can be translated for s6-rc, as a trial showed (`reference/service-managers-compared.md`, 2026-12-26). So
  a layer of our own above s6 is planned, with these descriptions as one source ([3.2-8] to [3.2-14]).
- **I would not replace s6.** dinit and finit describe a service better, and each depends on one person as s6 does. What
  is missing in Saxum is in its own layer: limits, capabilities, restarts that stop, and a view of what failed.
- **The best use of a reviewer:** the form in which a service is described ([3.2-8]). I chose the module system of
  nixpkgs for the services alone, against the lineage proposal, because the plain form lost dependencies without a word
  when an edition added one. Name a service that cannot be described this way.
- **Many of the principles are taste.** I kept those that a program or a reader can check. If you think that I dropped
  one that decides something, name the decision.

## Part 2: questions of the project

- **Relatives.** Finix, NixNG, and Liminix have moved since the document was written. Which problem has one of them
  solved that SixOS has not? One idea is waiting already: the same definition that also makes a container.
- **The service modules of nixpkgs** do not depend on systemd any more. What do they still lack compared with §0.7, and
  is somebody working on it?
- **The principles**: name a decision in the specification that breaks one of them. A principle that nothing can break
  is not worth a line.

## Part 3: open ideas

Good, and work on them helps now:

| idea | what it is | what is missing |
|---|---|---|
| SIX-8 | The service modules of nixpkgs | They still cannot say what a service needs, the user it runs as, its limits, or when to give up restarting it. An adapter has to add these by hand, and it is unknown how much that is. First step: turn one service of nixpkgs, such as ghostunnel, into a directory for s6-rc with lib.services.configure and without nixos/modules, and count what was added by hand. A rehearsal by an AI system, 2026-12-26, wants a rule that each service has this count. Not before the first count shows that the number says something |
| SIX-9 | A comparison with Finix, NixNG, Liminix, and other relatives | §25.10. Finix was compared on 2026-12-26 (`reference/service-managers-compared.md`). Its service descriptions can be translated for s6-rc: 94 of 94 compile, 75 lose nothing, and three were started. Finix is not adopted. Its descriptions may be adapted one by one ([3.2-14]). A working paper says what is worth taking. One idea is a rule now: [0.8-18], a switch of the running system stops when a critical part changed. Three ideas are open. The same definition also makes a container (NixNG). A service names an interface and not the program behind it (Finix). A service starts when its device appears, or uses a value that another service finds out (Liminix, with s6-rc). First step for the container: one service of the server edition as an image, started with podman on another computer |
| SIX-16 | What the build layer does is tested before and after a new revision of it | [18.3-24] asks that the changes are read, and [18.3-38] asks about the patches. No rule asks for a test. First step, proposed in a rehearsal by an AI system on 2026-12-26: evaluate and build the services of one edition with the old and with the new revision, and compare the two compiled databases of s6-rc by name, kind, and dependency. The paths in them always differ and say nothing. A difference is explained in the record of [18.3-37], or it stops the update. Still missing after that: start, switch, return, and shutdown |
| ES-9 | A new interface of this project is documented, has a version, and can be tested | The service manifest and the state file have a version number (§9.1). No rule asks it of every file or message that another program reads. First step: a list of such files and messages, with who reads each |

## Part 4: waiting

| idea | what it is | for what |
|---|---|---|
| SIX-7 | Firmware of our own on the mainboard (ownerboot) | §20.8. Firmware of our own (coreboot) needs a machine that supports it, and somebody who owns one. First step: look up whether a machine of James's is on the list of coreboot |
| ES-5 | One design from small machines to large ones | James decides. With IBP-26 |

## Part 5: turned down

The editor's judgment, with what speaks for each and against it. Rebut it where it is wrong.

An idea below marked (in part) is refused in part. The same number stands in part 7, accepted.

| idea | what it is | why |
|---|---|---|
| SIX-12 (in part) | A fork of SixOS of our own | For it: we could change everything. Against it: a fork of the whole build layer is work without end for one person. A fixed revision and a list of patches do the same while the list is short. Rebutted in a rehearsal by an AI system, 2026-12-26: it is not short, because it grew from 10 to 15. That is right. The editor proposes a number: at 20 patches the question is opened again, and the count stands in this table. A fork is still turned down today, because the parts of SixOS that reach the system are to be written again anyway |

## Part 6: given to another project

| idea | what it is | to whom |
|---|---|---|
| SIX-15 | Rules for instruction files that address AI agents | the studio. Every repository of James has such files, and the rules for them are kept outside this one |

## Part 7: what the specification has already

| idea | what it is | where |
|---|---|---|
| SIX-1 | SixOS is a design of its own and not NixOS with systemd taken out | [3.2.2-1] |
| SIX-2 | A system is put together with `infuse`, without a module system | §3.2, §3.2.2 |
| SIX-3 | A service is described without naming the program that supervises it | §0.7, §9.1 |
| SIX-4 | Switching to another generation follows rules that belong to nobody's tool | §0.8, §3.2.6 |
| SIX-5 | Desktop, login, devices, and message bus are separate parts with fixed borders | §2.1, §25.3, §25.4 |
| SIX-6 | `skabus` as the message bus | §2.1. As the document says: skabus must not be required. The bus is dbus-broker, because no desktop can use skabus |
| SIX-10 | A list of licenses and origins for the parts the system is built on | [18.3-3], for the packages of an image. The build layer is not in an image. `LICENSING.md` has the license of SixOS |
| SIX-11 | A list of what the system is not meant to be | §3.2.2, §11.4, §27.9. Each "not this" of the list has its place |
| ES-1 | Each part does one thing, and no two decide the same | [0.1-1], [3-2], [23.2-4]. One owner, one implementation, one provider |
| ES-2 | An existing standard goes before an invention | §2.1, §18.10.1. The tables of standard interfaces. For the people who write this it is a standing obligation (O15) |
| ES-4 | The smallest system is a complete one | [1-1], §2.1. The server edition is the small system, from the same base |
| ES-5 | One design from small machines to large ones | [1-1]. For the machines we support |
| ES-6 | Correct first, fast second, and measured | [21-1] |
| ES-7 | A part is finished when it is tested, failures included | [23.8-3], [27.4-5]. A check counts when it has been seen to fail |
| ES-8 | A system is put together from parts that work alone | [1-1], §3.2 |
| SIX-3 | A service is described without naming the program that supervises it | [3.2-8] to [3.2-10]. The form of the description, and the one component that makes the files of s6 from it |
| SIX-6 | `skabus` as the message bus | [3.5-1]. Its real question, which interfaces the desktop needs from the system |
| SIX-12 | A fork of SixOS of our own | [18.3-31], [18.3-32]. The source of the build layer is kept with the rest, so that the project can go on if SixOS stops |
| SIX-12 | A fork of SixOS of our own | [18.3-40]. The build tools of this project as well |
| SIX-13 | The code of the build layer is read before a new revision of it is used | [18.3-24] |
| SIX-13 | The code of the build layer is read before a new revision of it is used | [18.3-37]. Who read it, and which changes |
| SIX-14 | A list of every patch: where it comes from, and why it exists | [18.3-22], [18.3-23] |
| SIX-14 | A list of every patch: where it comes from, and why it exists | [18.3-38]. Whether each patch still applies, and is still needed |
| ES-3 | Not wasting memory and power is a property of the design | [21.7-1], [21.7-2], [21.7-3], [14-11], [14-12], [14-13], [27.2-4], [27.2-5]. Idle programs use nothing, a cache has a limit, and every release says what it uses |
| ES-4 | The smallest system is a complete one | [1-10] |
| ES-6 | Correct first, fast second, and measured | [14-11], [14-12], [14-13] |
| ES-7 | A part is finished when it is tested, failures included | [27.4-11], [27.4-13], [27.4-14] |

### The rules in full

- **[0.1-1]** (checked in part) All later sections MUST take their meaning from this section only. A later section MUST
  NOT redefine or override it.
- **[0.8-18]** (not met) a generation MUST name the parts that cannot be exchanged while the system runs, with the
  version of each: the first program, the service manager, the message bus, and the device manager at least. Where one
  of them differs, an activation MUST refuse to act on the running system, name the part, and offer the next start. The
  operator MAY override it at the refusal. An update that waits for the next start anyway ([19.3-6]) is installed as
  usual
- **[0.9-19]** (checked in part) systemd code MUST NOT be executed: not as PID 1, not as a supervisor, not as a service,
  and not as a library that a running process calls
- **[1-1]** (met) a section MUST NOT specialize its content for one workload. A difference between workloads that cannot
  be expressed as a declaration is a defect in this specification
- **[1-10]** (not checked) an edition MUST be a complete system, however small it is: it starts, it is updated, it goes
  back, and it says what is wrong
- **[1-12]** (not met) the way from the first program to the start of the services, the emergency shell, and the whole
  way down MUST work without the dynamic C library. The build MUST list every program on that way, and MUST fail if one
  is dynamic
- **[3-2]** (checked in part) each command on the default PATH MUST have one implementation. Two of them differ in flags
  and edge cases, search order picks one, and the resulting fault is silent and gets blamed on the script
- **[3.2-8]** (not met) a service MUST be described in a form that this project defines, with the module system of
  nixpkgs. That system is used for the services by themselves, and the modules of NixOS are not loaded. An error in a
  description MUST name the service and the field. The form MUST NOT contain a construct of SixOS. What only one service
  manager understands MUST be marked as written for it
- **[3.2-9]** (not met) that form MUST have a field for everything that §0.7 lets a service declare
- **[3.2-10]** (not met) one component MUST turn the descriptions into the input of s6-rc. A field that it cannot
  express MUST stop the build and MUST NOT be left out silently
- **[3.2-11]** (not met) a part of SixOS MUST be replaced by itself, and not together with others. The replacement is
  used only when a system built with it passes every test that the system built with SixOS passes, and every difference
  between the two generations is explained
- **[3.2-12]** (not met) until a replacement has carried one release, it MUST be possible to build each edition with the
  part that it replaced
- **[3.2-13]** (not met) whoever writes a replacement MUST NOT have read the part of SixOS that it replaces, and works
  from a description of what it does. The license of SixOS would otherwise apply to the new part. The record of the part
  MUST say who wrote it and from what
- **[3.2-14]** (not met) a description taken from another project MUST name that project, the revision, and its license
- **[3.2.2-1]** (met) the definition of this system MUST NOT use options defined by `nixos/modules`
- **[3.5-1]** (not met) every such interface that the desktop of an edition asks for MUST be listed, with what answers
  it on this system
- **[8.2-1]** (met) an edition MUST be complete without any preset. It includes the desktop, a browser, and the everyday
  programs
- **[14-11]** (not met) these figures MUST be measured in the same way: the time from the login to a usable desktop, the
  memory in use then, how often an idle machine wakes its processor, how many services always run, and the space an
  edition takes on the disk
- **[14-12]** (not met) so MUST these: the time from a failed start of a new generation to a working login, and the
  numbers of services that run as root and of those that accept connections from a network
- **[14-13]** (not met) each figure MUST be measured several times and published with its spread, and every single
  measurement MUST be kept. A figure that is worse than the one for the release before by more than that spread MUST be
  explained in the release notes
- **[18.3-3]** (not met) the license of every package in a published image MUST be recorded, and its text MUST be in the
  image where the license asks for that
- **[18.3-22]** (not met) each patch MUST have a record: where it comes from, what it corrects or changes, the version
  it was made for, whether the program's authors were told, and what has to happen before it can be dropped
- **[18.3-23]** (not met) a patch that only this system can want MUST be told apart from one that belongs in the
  original program. The second kind is offered to its authors
- **[18.3-24]** (not met) before a new revision of the build layer (SixOS and infuse) is used, all of its changes MUST
  be read, also those to code that runs only while a system is built. That code can change every program. The record of
  the update MUST say that it was done
- **[18.3-31]** (not met) the project MUST keep the source of every package of a supported release that has one, the
  package itself where it came without source, the ready-made compiler and tools that the very first build step uses,
  and nixpkgs, SixOS, and infuse at the revisions that it uses, so that it can be built when the original place is gone
- **[18.3-32]** (not met) it MUST be possible to build a release from those sources on a machine without a network, and
  the steps MUST be written down
- **[18.3-37]** (not met) that record MUST name both revisions, the changes between them, and who read them
- **[18.3-38]** (not met) when a program is updated, the record of each of its patches MUST say whether the patch still
  applies, and whether the program's authors have made the same change by now
- **[18.3-40]** (not met) the build tools of this project, such as nix-ninja, MUST be kept in the same way as the
  sources of the packages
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
- **[21-1]** (not checked) Work on performance MUST NOT change what the system does.
- **[21.7-1]** (not met) a program or a service that this project adds MUST wait to be told of a change, wherever the
  kernel, the supervisor, or the message bus can tell it. It MUST NOT ask on a timer
- **[21.7-2]** (not checked) a service that has nothing to do MUST NOT use processor time that can be measured. An
  exception MUST be recorded with its reason
- **[21.7-3]** (checked in part) a program that this project writes MUST NOT draw while nothing changes or while its
  window cannot be seen, and MUST follow a person's setting for less motion
- **[23.2-4]** (not met) each capability MUST have exactly one selected provider
- **[23.8-3]** (not met) a condition counts as tested only when it has been seen to pass and to fail. Where a failure
  cannot be produced on a real system, it MUST be produced from made-up input
- **[27.2-4]** (not checked) everything in the cache domain MUST be safe to delete at any time. A program MUST NOT keep
  something there that exists nowhere else
- **[27.2-5]** (checked in part) a cache that this system makes MUST have a limit, and MUST be ignored when another
  version of its program wrote it
- **[27.4-5]** (not met) After an interruption at any point, recovery arrives at the previous committed generation, at
  the newly committed generation, or at an explicit recovery state. It MUST NOT arrive at an uncommitted generation as
  the normal one to boot. A generation that is only prepared is to be cleaned up and is not a boot target.
- **[27.4-11]** (not met) these tests MUST be run for every filesystem that can hold a root. They MUST also be run with
  writes that fail, and with a full disk
- **[27.4-13]** (not met) before that, the program that carries out a transaction MUST be tested with an invented
  filesystem that fails on command, and with long random sequences of operations whose result is compared with a simple
  model
- **[27.4-14]** (not met) whatever reads one of these records MUST be tested with damaged and random input, and MUST
  refuse it

### Ideas of other files that are named here

- **IBP-26**, in `build-and-packages.md`: Other processors, such as ARM and RISC-V

## Part 8: the original chapters behind the ideas of parts 3 and 5

Written by other AI systems between August and December 2026. Nobody has checked every claim in them. Some have orders
to coding agents. They are quoted here and are not meant for you. Where one named an AI tool, it says "the agent" or
"the coding agent" here.

### sixos-lineage.md, chapter 7: modular services

About SIX-8. From a proposal, and not checked by this project.

~~~~markdown
# 7. Current Nix ecosystem development: Modular Services is directly relevant

This research found that Nixpkgs is actively developing **Modular Services / Package Modules** during 2026.

The official NixOS Wiki currently describes Modular Services as an experimental system intended to provide composable, reusable and portable service definitions across module systems such as NixOS, Home Manager, nix-darwin and potentially other systems.

Source: [https://wiki.nixos.org/wiki/Modular_Services]

The 2026 design meetings show that the work is actively evolving around:

- service definitions as package/runtime-facing constructs;
- service-manager abstraction;
- service configuration versus global resources;
- user services;
- security mechanisms and wrappers;
- portable compliance testing;
- different service-manager implementations;
- possible consumption from systems outside the NixOS monorepo.

Sources:

- 2026-05-26 meeting: [https://discourse.nixos.org/t/modular-services-meeting-1-2026-05-26/77846]
- 2026-06-12 meeting: [https://discourse.nixos.org/t/modular-services-meeting-2-2026-06-12/78235]
- 2026-07-10 meeting: [https://discourse.nixos.org/t/modular-services-meeting-4-2026-07-10/78847]
- 2026-08-07 meeting: [https://discourse.nixos.org/t/modular-services-meeting-6-2026-08-07/79408]
- 2026-08-21 meeting: [https://discourse.nixos.org/t/modular-services-meeting-7-2026-08-21/79684]

### Critical strategic conclusion

Saxum should **not ignore Modular Services**.

It should also **not make Saxum depend on the NixOS module system** merely to consume it.

The specification agent should investigate whether Saxum can:

1. consume portable package/service definitions directly;
2. provide an adapter between Saxum service objects and Nixpkgs Modular Services;
3. eventually contribute improvements upstream;
4. use the same service metadata while retaining s6-specific lowering and semantics.

The current Nix work strongly validates the SixOS insight that service definitions should be more portable and composable, but it is experimenting with an evolving interface. Saxum should design for compatibility without locking itself to an unstable API.

---
~~~~

### sixos-lineage.md, chapter 8: Finix

About SIX-9. From a proposal, and not checked by this project.

~~~~markdown
# 8. Finix: study it for desktop practicality and comparative architecture

Finix is a current, daily-drivable Nix-based OS experiment that replaces systemd with **finit** and deliberately explores a smaller system architecture.

As of the 2026 sources checked here, Finix runs with:

- finit as init;
- seatd instead of elogind;
- mdevd instead of eudev;
- niri as a Wayland compositor.

The project reports use on a primary laptop and broader testing across containers/virtualized environments.

Sources:

- Finix announcement: [https://discourse.nixos.org/t/finix-a-daily-drivable-experimental-os-featuring-finit-as-pid-1-to-explore-the-nixos-design-space/76749]
- Finix repository: [https://github.com/finix-community/finix]
- NixCon 2025 talk: [https://talks.nixcon.org/nixcon-2025/talk/Q8VUKL/]

### Why Saxum should study Finix

Not because Saxum should switch away from s6.

Finix is valuable as a **comparative experimental control**. It demonstrates that a modern Nix-derived desktop can be built with different answers to the same traditionally systemd-coupled problems.

The specification agent should compare:

- service supervision;
- generation switching;
- login/session management;
- seat management;
- device management;
- network service startup;
- graphical-session integration;
- hardware support;
- boot/initramfs behavior.

Special attention should be paid to Finix's observation that finit handles service transitions during generation changes without requiring a separate implementation in Finix. Whether s6-rc provides an equally clean or better primitive should be verified experimentally.

Do not copy Finix's architecture blindly; use it as a source of design evidence.

---
~~~~

### sixos-lineage.md, chapter 9: NixNG

About SIX-9. From a proposal, and not checked by this project.

~~~~markdown
# 9. NixNG: study its minimal/portable system model

NixNG is another sibling Nix-based OS architecture. Its stated design goals include:

- omission of systemd;
- multiple possible init systems;
- minimal-by-default package selection;
- container suitability;
- structured module configuration.

Its current documentation states that it is not yet a general bare-metal distribution and is primarily usable as a container-oriented system.

Source: [https://github.com/nix-community/NixNG]

### Saxum use

NixNG should be studied primarily for:

- minimal system profiles;
- separation of operating-system primitives from full desktop assumptions;
- container/rootfs build architecture;
- service abstraction ideas.

Saxum should probably maintain distinct profiles such as:

```text
Saxum Core
Saxum Server
Saxum Desktop
Saxum Minimal/Container
Saxum Recovery
```

This is much cleaner than allowing the desktop stack to leak into the base operating system.

---
~~~~

### sixos-lineage.md, chapter 10: init freedom

About SIX-9. From a proposal, and not checked by this project.

~~~~markdown
# 10. NixOS Init Freedom: useful historical evidence, not the architectural base

The archived `nixos-init-freedom` project demonstrates that replacing systemd as PID 1 inside NixOS is technically possible, but its own implementation relies on manipulating NixOS's existing systemd boot hook and translating services from the NixOS global configuration into s6 service definitions.

Source: [https://github.com/m-bdf/nixos-init-freedom]

The repository was archived in June 2025.

### Saxum conclusion

Study it to understand compatibility traps and migration techniques.

Do **not** base Saxum on it.

Its architecture is precisely the kind of coupling Saxum should avoid: retaining the NixOS systemd-oriented module model and inserting s6 underneath it.

---
~~~~

### sixos-lineage.md, chapter 11: Liminix

About SIX-9. From a proposal, and not checked by this project.

~~~~markdown
# 11. Liminix: relevant for embedded/router architecture

Liminix is a Nix-based embedded/router system explicitly designed for underpowered devices. It uses:

- BusyBox;
- musl;
- s6-rc;
- a Nix-based build model.

Source: [https://www.liminix.org/doc/index.html]

### Saxum use

This is highly relevant for the **s6 + Nix + small-system** side of the architecture.

The specification agent should study Liminix for:

- early-boot service ordering;
- s6-rc integration;
- embedded-friendly service definitions;
- cross-compilation patterns;
- separation of device-specific and generic configuration;
- minimal filesystem/rootfs construction.

Saxum is not an embedded distribution, but a good architecture should not make embedded/recovery/minimal targets impossible.

This is also useful for the future Saxum recovery environment.

---

# 12. NixOS ecosystem historical context

The broader Nix init-freedom landscape shows that alternative architectures are not new, but the approaches have historically split into several categories:

- NixOS module replacement projects;
- external init replacement layers;
- purpose-built Nix-based OSes;
- router/embedded systems;
- recent portable service/module efforts.

A 2026 ecosystem survey lists projects such as NixOS Init Freedom, NixNG, Liminix, Finix and SixOS as part of the continuing effort to explore alternatives to the NixOS/systemd architecture.

Source: [https://worker.informatics.coop/slam/]

Saxum's opportunity is not merely “another no-systemd distro.” The differentiator should be **a coherent, modern, user-facing operating system architecture that combines SixOS's compositional model with a serious desktop stack, strong rollback/storage semantics, hardware support, and a deliberately service-manager-independent abstraction boundary.**

---
~~~~

### sixos-lineage.md, chapter 20: final recommendation

About SIX-12. Turned down, whole or in part: SIX-12. From a proposal, and not checked by this project.

~~~~markdown
# 20. Final strategic recommendation

Saxum should be a **hard fork in engineering ownership, but not a hostile fork in technical attitude**.

Use SixOS aggressively as an upstream source of good architecture and implementation. Preserve provenance. Preserve licensing. Preserve useful fixes. Improve the technology aggressively where Saxum's goals require it.

At the same time, Saxum should explicitly own:

- its specification;
- its service/composition model;
- its desktop integration;
- its rollback/storage architecture;
- its hardware support strategy;
- its build/release infrastructure;
- its agent-development policy;
- its upstream integration process.

The project should be able to continue indefinitely even if SixOS stops development, changes direction, rejects Saxum's patches, or becomes incompatible with Saxum's goals.

The defining principle should be:

> **Saxum is derived from SixOS, not subordinate to SixOS.**

And for AI-assisted development:

> **Agents are engineering tools under Saxum's governance, not enemies to be blocked or manipulated.**

This allows Saxum to take advantage of SixOS's genuinely novel work while preventing upstream project culture, documentation, or agent policy from becoming an accidental technical dependency.
~~~~

### sixos-lineage.md, chapter F8: Regression suite

About SIX-16. From a proposal, and not checked by this project.

~~~~markdown
## F8 — Regression suite

Capture SixOS baseline behavior before modifying it. This is especially important for:

- activation;
- service startup;
- dependency ordering;
- rollback;
- boot;
- package composition;
- cross-compilation;
- recovery.

## F9 — AI-agent adversarial test

Create a small repository fixture containing intentionally misleading agent instructions and verify that Saxum agents:

- recognize conflicts;
- inspect source;
- refuse false claims;
- report uncertainty;
- follow the authoritative Saxum specification.

This should test the **agent-development system itself**, not attempt to sabotage third-party models.

---
~~~~

### engineering-standard.md, chapter 2: standards before invention

About ES-9. From a proposal, and not checked by this project.

~~~~markdown
### 2. Standards Before Invention

Saxum should implement existing standards and established interfaces wherever they adequately solve the problem.

The default order of preference is:

1. established international or industry standard;
2. mature open specification;
3. established upstream interface or protocol;
4. mature existing implementation that can be cleanly integrated;
5. Saxum-specific extension where the existing mechanisms are insufficient;
6. entirely new infrastructure only when the preceding options demonstrably cannot satisfy the requirement.

Novelty is justified by a demonstrated requirement, not by the desire to own another subsystem.

When Saxum must create a new interface, that interface should itself be:

* documented;
* machine-readable where appropriate;
* versioned;
* testable;
* implementation-independent;
* designed for long-term compatibility.
~~~~
