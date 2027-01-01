# The wider use of Saxum: companies, developers, devices, and the project itself

`wider-use-working.md`, made on 2027-01-01 from draft 0.14 of the specification.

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

Forty briefs about what people could do with Saxum: learn and teach, do research, watch and record television, make
music and films, program, run a company.

**Decided for this subject:**

- One system, with collections in a store. A collection is a list of programs with a sentence for each, and the
  installer shares it ([8.2-9], [22.7-20]).
- No marks, points, or grades for quality. One honest sentence of somebody who used it ([22.7-20]).
- No consortium, no promise of time, and no edition for routers.
- Children, schools, and accounts for guests have rules of their own in §7.

**What the editor thinks:**

- **Forty briefs are too many for one person, and I kept too many of them open.** I would rather hear which three to do
  than how to improve all of them.
- **Learning:** I turned down the claim that this system meets the standards of school platforms (B11-1). A school may
  still ask for one before it looks at anything else. What does a teacher need in the first week?
- **Playing:** two people with two controllers on one sofa is the test that I would hold everything else against.
- **Media:** I turned down NDI (B27-7) for its closed library. I sent back one search over all services (B21-5), and I
  am less sure of that. The reason was the terms of others, which change.
- **Companies:** I turned down an edition for routers (B31-2) and a promise of time for repairs (B34-6). The second is
  James's decision. A company that wants a contract for support will not find it here. One that repairs by itself can
  use the system. What would it need from us for that?
- **Marks and points (B06-5, B39-3):** I turned them down because they are easily made up. If you know a measure that is
  not, I will take it.

## Part 2: questions of the project

- **One page for each subject**: three people who would use it, what each does today and with which program, what is
  missing for them on Linux, and one thing that Saxum could do about it.
- **Evidence.** Laws, licenses, and terms of services differ by country and change. Give the address, the country, and
  the day.
- **Try it.** A program that was started once on an ordinary computer counts for more than ten that were found in a
  list.

## Part 3: open ideas

Good, and work on them helps now:

| idea | what it is | what is missing |
|---|---|---|
| B02-2 | One sheet for a school or a library that thinks about it: what it gets, who answers, what is not promised | When a release can be installed. First step: write the sheet from §18.5 and the release notes |
| B29-5 | Debugging a small device through a cable | A probe with a rule of its own. First step: a list of the ones that people own |
| B31-6 | Separate networks for guests and devices | The firewall is written and has to be seen on a built system. First step: one template of rules |
| B33-3 | Tests with devices that are not there | A laboratory is not needed. First step: a recorded or made-up device in a virtual machine, as the tests for keyboards already do |
| B34-1 | Accounts from a directory | The program for it, and a small server. First step: two machines and kanidm or Samba |
| B34-3 | A device that keeps the company's keys (HSM) | [18.3-14] asks who keeps a key and where, and not for a device. First step: sign one package with a key inside a security key, over the interface that larger devices also have (PKCS#11) |
| B34-5 | A list of ten machines and their state | James decides. One command that asks each over a remote login and changes nothing. First step: the report of [9.2-8] in a form for programs, from two machines |
| B35-3 | Each file of our own says its license (REUSE) | The license file covers each repository. First step: a line for the figures and the fonts |
| B37-5 | A look like Windows or macOS with one click | A few finished ones. First step: one for each desktop |

Not in this form. Only an answer to what stands behind **To remove** helps:

| idea | what it is | the objection |
|---|---|---|
| B02-1 | A consortium, a foundation, or a sponsor that holds the money | For it: money and people. Against it: each needs paid staff, a charter, and a second person who decides, and there is one. What is kept: the next two lines. **To remove:** Only for a sponsor that holds money: name one that takes a project of one person, with its conditions and its fee. A consortium or a foundation of our own stays out |

## Part 4: waiting

| idea | what it is | for what |
|---|---|---|
| B02-3 | A first partner | A library's public computer, before a school: it holds no data of pupils and has a person in charge. First step: the sheet above |
| B02-4 | Grants | NLnet gives to single people, and asks how much of an application a machine wrote. First step: James reads its rules. It is a question about money and his |
| B02-5 | Machines and hours that somebody gives | When a second machine builds. First step: serve the cache to other machines |
| B13-5 | A second copy in another place | First step: James chooses it, with the place for the packages (James decides) |
| B29-6 | Programs for other processors | James decides. Building for them from here works in nixpkgs. First step: evaluate one small package for ARM with `--max-jobs 0`, which builds nothing. The decision waits until James calls the present platform finished |
| B32-4 | Real-time | A kernel for it. First step: a machine that needs one |
| B33-4 | Releases that stay the same for years | One person promises no time (§18.5). First step: somebody who needs it and pays for it |
| B35-5 | Changes by others, and by AI | James decides. When somebody else wants to contribute. First step: James decides about the license |
| B36-3 | One login for many places | After version 1.0. First step: one guest that takes its accounts from a small directory, and starts again while the directory is off |
| B40-3 | Channels for tests and for daily use | When there are users. First step: the first release |

## Part 5: turned down

The editor's judgment, with what speaks for each and against it. Rebut it where it is wrong.

An idea below marked (first judgment) comes from a proposal later than the catalog that was reviewed before this file,
so no earlier verdict exists to check its reason against.

| idea | what it is | why |
|---|---|---|
| B01-8 (first judgment) | A second C library for a small footprint | For it: smaller programs. Against it: James decided on glibc everywhere, and each program would have to be tested twice. What is kept: the static programs of the boot path ([1-12]) |
| B31-2 (first judgment) | An edition for routers | For it: a router that goes back after a bad update. Against it: drivers and rules for each country, and a whole network that depends on it. What is kept: this machine as a gateway, said honestly |
| B34-6 (first judgment) | A promise of time for repairs | For it: companies need it. Against it: James decided, and one person cannot keep it. What is kept: the list of what is not repaired ([18.5-2]) |
| B39-3 (first judgment) | Points and a winner | For it: easy to read. Against it: the points would be made up. What is kept: a source and a date in every field |
| B40-2 (first judgment) | Dates | For it: people plan with them. Against it: one person cannot keep them. What is kept: the order, and what ends each step |

## Part 6: given to another project

| idea | what it is | to whom |
|---|---|---|
| B13-6 | What the law allows for old games | implementation. A page with the sentences of the law in the United States and the European Union. No law lets us pass on a copied game |
| B38-4 | Repairs for security first | implementation. A column in the list of changes that marks them |
| B40-5 | Research ends on a day that was named before | implementation. For its open studies |

## Part 7: what the specification has already

| idea | what it is | where |
|---|---|---|
| B01-1 | One source for every kind of machine, combined and never copied | §0.8, §3.2, [8.2-4] |
| B01-2 | A scheme for profiles that a program can read, with inheritance | [8.2-5], [8.2-6], [17.9-1]. The declared settings and the machine declaration do this. Inheritance between profiles is not wanted: a preset only checks boxes (§8.1) |
| B01-3 | Combinations that contradict each other are refused, and it is said why | [0.7-16], [0.7-18]. A conflict stops the build |
| B01-4 | A small core, and everything else by choice | [8.2-6], [1-10] |
| B01-5 | Every service says how it starts, stops, and recovers | §0.7, §9.1, §9.2 |
| B01-6 | s6-rc, OpenRC, or runit | §3.2, §5.2. S6-rc was chosen. The comparison with dinit, finit, and nitro was made on 2026-12-26: `reference/service-managers-compared.md`. OpenRC and runit are not in it |
| B01-7 | No systemd, and hidden assumptions about it are found | §0.9, §25.14 |
| B01-9 | Secure Boot, reproducible builds, and updates that go back | §18.10, [18.3-1], §19.7 |
| B01-10 | One product from a small computer to a large one | [1-10], [17.7-2]. The least memory is not measured yet |
| B02-6 | No partner decides alone, and everybody can leave with their data | [27.13-4], [18.11-4]. The license lets everybody go on without us |
| B02-7 | Contributions with a clear origin and license | [18.3-2], [18.3-3] |
| B13-4 | Digests of everything, and sources that are kept | [18.3-47], [18.3-31]. Nix has the digest of each |
| B29-4 | Languages, editors, and tools | §3.4, §22.4. Everybody chooses. No editor is named |
| B29-5 | Debugging a small device through a cable | §25.3. The cable is in `dialout` |
| B29-7 | Building without a network | [18.3-13], [18.3-32] |
| B30-1 | One place that runs models | [3.6-4], [3.6-5]. Not built |
| B30-3 | Where a model comes from, and what it allows | [3.6-7] |
| B30-6 | An assistant that cannot do harm | [9.3-4], [9.3-11] |
| B30-7 | Nothing is sent to a company unasked | [18.11-1], [3.6-6] |
| B30-8 | Never a silent change to another model | [3.6-6], [3.6-8] |
| B31-4 | Everything closed at first | [18.2-5], [18.2-12]. Not built |
| B31-5 | VPN | [25.8-1] |
| B31-7 | Keys are not in the definition | [18.2-10], [17.9-5] |
| B33-1 | Kinds of machines, from small to flight | §1. The file `space-and-resilience.md` has every idea of its kind |
| B33-2 | Never "ready for flight" without proof | [18.10-13], [18.10-16] |
| B33-5 | Rules of today that would stand in the way later | §1, [3.6-1], §18.5, §25.9. Only x86-64, every maker's driver in one system, only the newest release repaired, no disk images. None is wrong today |
| B34-4 | Copies, logs, encryption, records | §27.13, §18.10.1, §25.9 |
| B34-7 | No claim that covers everything | [18.10-13], [18.10-14] |
| B35-1 | One list of licenses for each image | [18.5-5], [18.3-3] |
| B35-4 | What the license of SixOS and BusyBox asks | [18.3-3]. BusyBox says of itself, in its license file, that "Version 2 is the only version of this license which this version of BusyBox (or modified versions derived from this one) may be distributed under" (<https://raw.githubusercontent.com/mirror/busybox/master/LICENSE>, read on 2026-12-31), and not version 3 as the proposal says |
| B35-7 | Doubt stops the release | [18.3-4] |
| B36-2 | Everything works without a center | [18.11-4] |
| B36-5 | Taking back trust | [18.3-34] |
| B37-3 | What would change, before it happens | [3.4.2-3], [9-21] |
| B37-4 | One place for all settings | §9, §24.5 |
| B37-5 | A look like Windows or macOS with one click | [24.5-16]. The arrangement is a file |
| B37-7 | A person who knows the system can still do everything | §3.4, [9-8] |
| B38-1 | A list of all changes to other people's programs, with reasons | [18.3-22], [18.3-23] |
| B38-3 | Nothing is shipped because a program said so | [18.3-37], [18.3-41] |
| B38-4 | Repairs for security first | [18.5-3], [18.5-11] |
| B38-5 | Small changes, and no copies that go their own way | §3.1 |
| B39-2 | No "best" without a measurement | [14-2], [14-13] |
| B39-4 | Taking over instead of building | §3.1, §11.4 |
| B40-1 | What comes first, and what waits for what | [14-1]. The implementation's ROADMAP.md has the versions, each with its tests. This document has its own |
| B40-4 | Every step ends with something that can be tried | [14-1], [14-25] |
| B01-11 | A set for each kind of person: laptop, workstation, AI, development | [22.7-20], [8.2-9]. As collections, which the installer shares |
| B13-1 | What belongs to a game that is to last: program, data, manual, saved games, machine | [22.7-10], [22.7-16] |
| B13-2 | How it runs: as it was, in an emulator, or written anew | [22.7-14]. The page says it in a sentence |
| B13-3 | What was changed from the original | [22.7-17]. The original files stay, and a change lies beside them |
| B13-7 | A plan for when this project ends | [14-36]. The page says what remains. The files are in git, and everybody may copy them |
| B29-1 | The programs of a project come with the project | [3.4.3-1], [3.4.3-3] |
| B29-2 | A folder does not run anything unasked | [3.4.3-2] |
| B29-3 | Containers | [25.10-1], [25.10-2], [25.10-3], [25.10-4]. Podman, without root |
| B30-2 | Several models and the desktop share one card | [3.6-9], [3.6-10] |
| B30-3 | Where a model comes from, and what it allows | [3.6-11] |
| B30-4 | A list of good models for each size of card | [22.7-20]. It changes every month, so it is data |
| B30-5 | Honest comparisons | [14-34] |
| B31-1 | A network change that goes back when nobody confirms it | [25.8-6] |
| B31-3 | This machine as the gateway of a small network | [25.8-7] |
| B32-1 | Nothing here is an emergency stop | [14-35] |
| B32-2 | A machine that moves or heats has its own permission | [25.3-14], [25.3-15] |
| B32-3 | Simulated or real is always visible | [25.3-16] |
| B32-4 | Real-time | [21.4-2]. The word needs a measurement |
| B32-5 | Programs for robots and printers | [22.7-20]. Klipper and the programs that cut a model into layers are in nixpkgs. ROS 2 is not |
| B34-1 | Accounts from a directory | [18.6-14] |
| B34-2 | Smart cards | [18.10-40]. The programs exist, `pcsc-lite` and OpenSC |
| B35-2 | Each part of a package | [22.7-10] |
| B35-6 | Available is not allowed | [22.7-10] |
| B35-7 | Doubt stops the release | [22.7-10]. The part in doubt is left out, and the rest ships |
| B36-1 | Finished packages from the machine next to it | [3.3-1], [3.3-2], [3.3-3], [3.3-4] |
| B36-4 | Lists and copies that somebody else keeps | [22.7-20], [22.7-22] |
| B36-5 | Taking back trust | [3.3-2]. A key that a person added can be removed |
| B37-1 | Why is this program here | [3.4.2-7] |
| B37-2 | What happens when it is removed | [3.4.2-8] |
| B37-6 | Categories for roles, families, and media | [22.7-20]. As collections |
| B38-2 | Authors who no longer answer | [18.5-12] |
| B39-1 | A page "Is it for me?" | [14-36]. Our column comes from this specification, with everything that is missing |
| B39-2 | No "best" without a measurement | [14-36], [14-34] |

### The rules in full

- **[0.7-16]** (not met) where two services provide one capability, exactly one MUST be selected during evaluation
- **[0.7-18]** (not met) a role MUST be held by exactly one service in a generation. Two holders, or none where the role
  is required, is a build failure. The build declares which roles are required
- **[0.9-19]** (checked in part) systemd code MUST NOT be executed: not as PID 1, not as a supervisor, not as a service,
  and not as a library that a running process calls
- **[1-10]** (not checked) an edition MUST be a complete system, however small it is: it starts, it is updated, it goes
  back, and it says what is wrong
- **[1-12]** (not met) the way from the first program to the start of the services, the emergency shell, and the whole
  way down MUST work without the dynamic C library. The build MUST list every program on that way, and MUST fail if one
  is dynamic
- **[3.3-1]** (not met) a machine MUST NOT offer its finished packages to others before a person turns that on. It
  announces nothing (§25.8), and the other machine is given its address by hand
- **[3.3-2]** (not met) the other machine MUST accept packages only with the key of the first, which a person adds with
  the privilege of §18.6 after comparing it on both screens. The person MUST be told that whoever has this key decides
  what runs here
- **[3.3-3]** (not met) a machine MUST NOT offer a path that was made from its machine declaration (§17.9), or one whose
  license does not permit passing it on
- **[3.3-4]** (not met) when the first machine does not answer within a declared time, the other one MUST go on without
  it
- **[3.4.2-3]** (not met) before it changes something, the command MUST say what is added, replaced, and removed, how
  much is downloaded, what has to be compiled here, and whether a restart is needed. Then it asks
- **[3.4.2-7]** (not met) asked why a program is here, the command MUST answer in one sentence: a person asked for it,
  it belongs to the edition, or another program needs it. For the last it MUST name the whole way back to what a person
  or the edition named. The list of [3.4.2-1] MUST therefore also say which packages the edition names
- **[3.4.2-8]** (not met) before it removes a program, the command MUST say what goes with it and what needs it, and
  that the person's own files stay
- **[3.4.3-1]** (not met) the folder MUST name its programs, with their versions fixed in a lock file. Using it MUST NOT
  change the generation or the machine declaration. Fetching its programs needs an account that may use the Nix daemon
  (§18.10). Once they are on the machine, every account MUST be able to use the folder without a privilege and without
  the daemon
- **[3.4.3-2]** (not met) a tool that runs commands because a person entered a folder MUST ask once for that folder, and
  again when the commands have changed. Until then it MUST NOT run any of them
- **[3.4.3-3]** (not met) beside a folder that this project publishes it MUST say how much a new machine downloads for
  it, and how many packages it has to compile. A version that the public cache does not have can turn a lesson into a
  night of compiling
- **[3.6-1]** (not met) the driver is a property of the hardware present, not of the system. A generation MUST NOT be
  specialized for one vendor. It contains the drivers of every vendor that its edition supports, and the hardware
  decides which is used, so nobody is asked
- **[3.6-4]** (not met) an edition that offers such programs MUST provide one maintained runtime for them. Otherwise
  every program brings its own copy, and its own old driver
- **[3.6-5]** (not met) a program MUST be able to ask which parts of the machine can compute, and how much free memory
  each has
- **[3.6-6]** (not checked) a program that this project writes and that computes on another part than the one asked for
  MUST say so, and why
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
- **[8.2-4]** (met) a separate image for each audience MUST NOT be made. One computer is often used for games,
  development, and audio work at once
- **[8.2-5]** (not met) a setting MUST name something this system builds, or say that there is nothing yet, and
  something in the build MUST read it
- **[8.2-6]** (met) a tag that nobody sets MUST be false. A service that exists only under a tag is therefore missing
  wherever the tag was forgotten
- **[8.2-9]** (not met) a preset MUST be one of the collections of the store (§22.7), so that the installer and the
  store show the same programs
- **[9-8]** (met) every surface MUST use the names and the model of the command-line tools
- **[9-21]** (checked in part) an action that changes the system MUST say beforehand what it will change, and MUST leave
  a record. An action that cannot say it, such as "repair everything", MUST NOT be offered
- **[9.2-8]** (met) the status report MUST list what is wrong, each fault with a fixed code, and its command MUST return
  failure when there is one
- **[9.3-4]** (not met) a permission MUST name the program that has it. All of them MUST be shown in one place, where
  the person can take each one back
- **[9.3-11]** (not met) a person MUST be able to start an assistant sealed. It and the model that computes for it
  (§3.6) then have no network, and MUST reach other programs only through this interface
- **[14-1]** (not met) a release MUST NOT be published while a criterion fails or was not tested. An exception MUST name
  the criterion, the reason, who allowed it, and when it ends, and MUST be in the release notes
- **[14-2]** (not met) these figures MUST be measured for each release, on a named machine and by a stated method: the
  time from power-on to the login screen, the time an update takes to become active, and the share of late frames in a
  named game. A release that is worse than the one before MUST say so
- **[14-13]** (not met) each figure MUST be measured several times and published with its spread, and every single
  measurement MUST be kept. A figure that is worse than the one for the release before by more than that spread MUST be
  explained in the release notes
- **[14-25]** (not met) the checks of a release MUST be a published list with a version, and the number of a check MUST
  NOT change. Two releases can then be compared
- **[14-34]** (not met) a published comparison of models MUST name the runtime and its version, the form in which the
  numbers of the model are stored, the hardware, the memory that the model had, and whether something else used the card
  meanwhile
- **[14-35]** (not met) the user guide MUST NOT call any part of this system an emergency stop. Where a machine can hurt
  somebody, it MUST say that the stop is a switch outside the computer, and how to try it while the computer is off
- **[14-36]** (not met) a page that compares Saxum Linux with other systems MUST take what it says about Saxum Linux
  from the rules of this document and their "Not met". Each statement about another system MUST have its source and the
  date on which it was read. The page MUST say how many people maintain Saxum Linux, and what remains if they stop
- **[17.7-2]** (checked in part) each edition MUST state the least memory and storage it needs, and the installer MUST
  refuse a machine that has less
- **[17.9-1]** (checked in part) A machine declaration MUST NOT define any field another section owns. It carries
  values. What a value means, what limits it, and what its default is stay with the owner. A tool that changes one of
  these on the installed system MUST change this file, or one that §25.6 puts before it. Otherwise the next start undoes
  the change.
- **[17.9-5]** (checked in part) on an installed machine the file MUST NOT hold a password or its hash. A rebuild copies
  the file into the store, where every account can read it ([18.2-10])
- **[18.2-5]** (not met) the system MUST declare a default-deny position at the network interface for each posture, and
  MUST name what each posture opens. A machine that opens nothing declares that too. Otherwise nobody can tell a
  decision from an omission, and a component added later opens a port unnoticed
- **[18.2-10]** (checked in part) a password hash MUST NOT be readable by ordinary accounts. Whoever can read one can
  guess at it without being slowed down
- **[18.2-12]** (not met) the status report (§9.2) MUST list everything that accepts connections from a network, with
  the service it belongs to and whether this section permits it. It MUST name a management controller on the mainboard,
  if there is one. That one can answer while the system is off
- **[18.3-1]** (not met) All system packages, an AUR-translated one among them, MUST be built in the Nix sandbox,
  reproducible, and hash-verified. An AUR-translated package is also rebuilt into the Nix store, and never executed
  directly from a PKGBUILD
- **[18.3-2]** (checked in part) A package that this project makes itself, because nixpkgs lacks it, is built under the
  same rules. Where its source comes from MUST be recorded.
- **[18.3-3]** (not met) the license of every package in a published image MUST be recorded, and its text MUST be in the
  image where the license asks for that
- **[18.3-4]** (checked in part) an image or a package cache MUST NOT be published with a package whose license does not
  permit redistribution, or does not permit it in the form that the build gives the package. The installed system MAY
  fetch such a package from its maker
- **[18.3-13]** (not met) the system MUST remain buildable with no such source configured. Fetching saves time and MUST
  NOT become a requirement for making a generation
- **[18.3-14]** (not met) The private half of a key that others trust MUST have a recorded custody arrangement: where
  the copies are, who may read them, how a copy is checked without printing it, and how to recover. A backup alone is
  not that.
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
- **[18.3-34]** (not met) before a key that others trust is used for the first time, it MUST be written down what
  happens when it is lost and what happens when it is stolen: who is told, how installed systems learn the next key, and
  what they do with what the old one signed
- **[18.3-37]** (not met) that record MUST name both revisions, the changes between them, and who read them
- **[18.3-41]** (not met) before a cache is offered to other people, a machine that did not fill it MUST have fetched a
  package from it, started with that package in a new generation, and gone back. The record of the release MUST say
  which machine that was. Nobody else would notice a cache that only its writer can read
- **[18.3-47]** (not met) the sources of a published release MUST be kept until a day that its release notes name, and
  not only as long as the release is supported
- **[18.5-2]** (not met) it MUST publish which serious flaws are known and not yet fixed. That replaces the promise: a
  person can see where they stand
- **[18.5-3]** (not met) for any supported generation the project MUST be able to list the published flaws that affect
  its packages. The build knows every package, so what is missing is the comparison with a public list
- **[18.5-5]** (not met) a published image MUST come with a list of every package in it, with name, version, source,
  digest, and license, in SPDX or CycloneDX
- **[18.5-11]** (not met) the release notes MUST name each known flaw that the release fixes, with the day on which it
  became public and the day of the release. That shows afterward what is not promised beforehand
- **[18.5-12]** (not met) the project MUST publish which parts of the system have had neither a release nor an answer
  from their authors for two years, and what depends on each. For one that reads data from strangers, the list MUST say
  what would replace it, or who repairs it here
- **[18.6-14]** (not met) where accounts come from a directory service, the machine declaration MUST name it. A name
  that the service has MUST NOT be a local account too. Somebody who has logged in on this machine before MUST still be
  able to when the service does not answer
- **[18.10-13]** (not checked) a published text MUST NOT call the system secure, certified, or compliant without naming
  what was tested, by whom, and against which revision of which standard
- **[18.10-14]** (met) a standard such as CMMC certifies a company and never an operating system. A text that speaks of
  support for one MUST say that
- **[18.10-16]** (met) a machine MUST NOT claim to be another operating system, or to be in a state that it did not
  measure
- **[18.10-40]** (not met) a smart card MUST be able to serve as the second factor too. Companies and public offices
  give them to people who work there
- **[18.10-46]** (not met) a bootloader that starts unchecked files as long as no hash of its configuration is stored
  MUST NOT be signed without that hash. Limine up to 12.11.3 is one. Its configuration is then the same for every
  generation and names fixed places on the boot filesystem
- **[18.11-1]** (not met) a machine MUST NOT send a report about itself, the people who use it, or what they do, unless
  a person switched that on after being told what is sent and to whom. A request for the time or for a package is not
  such a report
- **[18.11-4]** (not checked) installing, using, and updating the system MUST NOT need an account with any company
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
- **[21.4-2]** (not checked) A text of this project MUST NOT call this system real-time. A statement that a program
  waits no longer than some time MUST name the kernel, the machine, the work that ran beside it, and the longest time
  that was measured.
- **[22.7-10]** (not met) the catalog MUST have the license of the program, and of each part that has another one, such
  as pictures, music, or text. For each it MUST say where the license was read and when. A part without proof MUST be
  replaced or left out, or the program is not offered as complete
- **[22.7-14]** (not met) the page MUST say whether a program needs an account somewhere, also one that it asks for by
  itself, and whether a person's progress is kept only there. It MUST say what is left when the servers of its makers
  are gone: playing alone, on one screen, on a local network, or with a server of one's own
- **[22.7-16]** (not met) the store MUST say which version of the game is needed. It MUST compare the files with known
  digests, and MUST say what is missing. A file that it does not know MUST be named, and the person MAY go on
- **[22.7-17]** (not met) the files that the person brought MUST NOT be changed. A translation or another change goes
  beside them
- **[22.7-20]** (not met) a collection MUST be a file in the project's repository, with one line for each entry. The
  line has one honest sentence that says why it is there, and the date on which somebody looked at it
- **[22.7-22]** (not met) it MUST be readable without a network
- **[24.5-16]** (not met) an arrangement of the panel MUST exist as one file that can be applied, given to somebody
  else, and taken back. Where it names a part that is not installed, the person MUST be told
- **[25.3-14]** (not met) an account MUST NOT be in `radio-tx` or `actuator` before an administrator has added it
- **[25.3-15]** (not met) the machine declaration (§17.9) MUST be able to name the device of a machine that can hurt
  somebody, by its serial number or its port. The device MUST then belong to `actuator` and MUST NOT belong to
  `dialout`, also not for the moment after it was plugged in. A printer that melts plastic looks like any other serial
  port
- **[25.3-16]** (not met) a program or a course of this project that exists for a real machine and for a simulated one
  MUST show all the time which of the two it is. The simulated one MUST NOT need the group of the real one
- **[25.8-1]** (not met) names inside the local network and inside a VPN MUST be found, and the sign-in page of a public
  Wi-Fi MUST open. The resolver MUST therefore ask the servers that a network offers for the names that belong to it
- **[25.8-6]** (not met) a change of the connections that is made from another machine MUST go back by itself after a
  declared time, unless the person confirms it over the changed network. What it replaced MUST be on the disk, so that
  it also goes back when the machine restarts meanwhile. The status report MUST show that a change waits, and MUST show
  it as a fault when going back failed
- **[25.8-7]** (not met) where the user guide shows how to use this machine as the gateway of a network, it MUST name
  the programs that forward and filter, and MUST say what happens to the network while this machine restarts
- **[25.10-1]** (not met) a person MUST be able to run a container without becoming root, and the container MUST NOT
  have more rights than the person
- **[25.10-2]** (not met) a container that a person starts belongs to that person's session or to the per-user tree
  (§6.3). A switch to a new generation MUST NOT stop it
- **[25.10-3]** (not met) a container that the machine itself needs MUST be a service in the system definition like any
  other (§0.7), with its image named by digest
- **[25.10-4]** (not met) a limit on a container that this system cannot enforce (§21.4) MUST be refused, and MUST NOT
  be accepted without effect
- **[27.13-4]** (not met) it MUST be possible to restore it on another machine, and on another root filesystem than the
  one it came from. What the other filesystem cannot hold, such as extended attributes, MUST stay in the backup and MUST
  be named before the restore begins

### Ideas of other files that are named here

- **B06-5**, in `wider-use-learning.md`: A mark for quality
- **B11-1**, in `wider-use-learning.md`: LTI, OneRoster, Common Cartridge, and four others
- **B21-5**, in `wider-use-media.md`: One search over all services
- **B27-7**, in `wider-use-media.md`: NDI

## Part 8: the original chapters behind the ideas of parts 3 and 5

Written by other AI systems between August and December 2026. Nobody has checked every claim in them. Some have orders
to coding agents. They are quoted here and are not meant for you. Where one named an AI tool, it says "the agent" or
"the coding agent" here.

### 01-core-platform.md

About B01-8. Turned down, whole or in part: B01-8. From a proposal, and not checked by this project.

~~~~markdown
## 1. Mandate

Specify the operating-system architecture that allows one Saxum definition and one maintained platform to serve very different classes of hardware and deployment environments.

## 2. Scope context and boundaries

The project direction is a Nix-based, non-systemd operating system with a profile-driven architecture. The intended range has included low-resource laptops, desktops/workstations, AI datacenters, mainframes, spacecraft, and embedded systems. This is a unifying ambition, not evidence that every target is currently feasible or implemented. The architecture must avoid turning each target into a separately maintained distro or embedded fork.

## 3. Investigation and research tasks

- Map the current repository and distinguish implemented architecture from aspirations, prototypes, inherited SixOS behavior, and proposals.
- Define the platform boundary: boot chain, init/service supervision, service orchestration, package/build layer, storage, networking, security, desktop/session, device management, and profile composition.
- Define profile dimensions: hardware class, deployment role, user role, security posture, latency/availability needs, update policy, and optional capabilities. Determine which combinations are valid.
- Compare candidate service-management and session components (including s6/s6-rc, OpenRC, runit, elogind alternatives, and other non-systemd components) against actual requirements; do not pick by ideology alone.
- Specify how Nix remains the canonical dependency/build/provenance model while user-facing package management and operational administration remain coherent.
- Define an approach to dynamic musl for selected Saxum components and glibc compatibility where required, including ABI boundaries and test strategy.
- Model boot, recovery, rollback, upgrade, image creation, and remote deployment as first-class lifecycle paths.

## 4. Candidate requirements and design constraints

The following are requirements or design constraints to validate and refine against repository evidence and the project’s governing decisions:

- One canonical source of truth for platform definitions; profiles compose shared components rather than fork them.
- Explicit, machine-readable profile schema with validation, inheritance, conflict detection, and explainable resolution.
- Minimal core; optional capabilities stay out of images that do not need them. No hidden global services or implicit dependencies.
- Every service has declared lifecycle, supervision, health, resource, privilege, dependency, and recovery behavior.
- No systemd dependency in the supported base architecture; detect accidental systemd assumptions in upstream packages and integration tests.
- Secure Boot and signed artifacts are architectural requirements to plan for, not claims to be solved by a checkbox.
- Support reproducible builds, atomic deployment/rollback where the selected storage and boot design permit it, and auditable state transitions.
- Profiles must scale down to constrained hardware and up to high-performance systems without separate product identities.
~~~~

### 02-partnerships.md

About B02-1, B02-2. From a proposal, and not checked by this project.

~~~~markdown
## 1. Mandate

Design a credible partnership and governance structure through which universities, schools, preservation institutions, public-interest organizations, and technical contributors can collaborate without surrendering autonomy.

## 2. Scope context and boundaries

The partnership workstream should evaluate institutional collaboration and shared infrastructure that could improve educational access, preservation, research, and project sustainability. No specific partner, agreement, or commitment is asserted by this brief. Build a current evidence-based partner landscape and qualification framework; do not invent historical commitments or attempt to reconstruct an unavailable prior shortlist.

## 3. Investigation and research tasks

- Identify stakeholder classes and their distinct incentives: universities, community colleges, K–12 districts, libraries, museums, archives, public broadcasters, research labs, vocational schools, nonprofits, foundations, and commercial suppliers.
- Compare governance models: informal working group, fiscal sponsor, nonprofit, standards consortium, university-hosted center, foundation, or hybrid.
- Define participation levels, voting rights, technical authority, conflict-of-interest rules, exit rights, and data/IP ownership.
- Investigate funding paths: grants, institutional hosting, donated compute, equipment, student projects, research agreements, and paid support; separate realistic prospects from speculative ones.
- Define pilot selection and evaluation to avoid launching a large consortium before a demonstrable, bounded result exists.
- Specify partner due diligence, security reviews, accessibility expectations, privacy obligations, and public reporting.

## 4. Candidate requirements and design constraints

The following are requirements or design constraints to validate and refine against repository evidence and the project’s governing decisions:

- Open governance and transparent decisions; no partner receives undocumented unilateral control of core architecture.
- Participation must not require exclusive adoption of Saxum or forced migration of existing institutional systems.
- Use open standards and portable interfaces where practicable; maintain an exit path and data export.
- Define contribution licensing and provenance before accepting code, content, datasets, or institutional materials.
- Separate project governance, technical maintainer authority, and institutional deployment authority.
- Treat donated resources and grants as conditional and time-bounded; core services must have continuity plans.
~~~~

### 29-developers.md

About B29-5. From a proposal, and not checked by this project.

~~~~markdown
## 1. Mandate

Define Saxum as a productive software-development platform with consistent toolchains, project isolation, test environments, and reliable integration with modern development workflows.

## 2. Scope context and boundaries

Saxum is built around Nix and reproducible configuration. Developer environments should be declarative and composable while allowing practical workflows across languages, compilers, IDEs, terminals, debuggers, containers, and hardware targets.

## 3. Investigation and research tasks

- Inventory language ecosystems, compilers, build systems, editors, debuggers, profilers, test frameworks, documentation, and source control.
- Specify project-level dev environments and lock/version behavior, including offline cache and garbage collection.
- Evaluate containers, VMs, cross-compilation, emulation, remote development, and hardware debugging.
- Define supply-chain controls for dependencies, binary caches, build provenance, signatures, and vulnerability response.
- Support low-resource machines and high-performance workstations through profiles.
- Ensure development environments do not require systemd or assume one libc/runtime globally.

## 4. Candidate requirements and design constraints

The following are requirements or design constraints to validate and refine against repository evidence and the project’s governing decisions:

- Project dependencies are explicit, pinned, auditable, and reproducible where upstream allows.
- Separate host, project, CI, and production runtime environments.
- Preserve user freedom to use editors and tools without hard-coding one preferred stack.
- Do not silently fetch untrusted code or run project hooks with elevated privileges.
- Support offline builds and deterministic test environments where possible.
~~~~

### 31-networks-and-routers.md

About B31-2, B31-6. Turned down, whole or in part: B31-2. From a proposal, and not checked by this project.

~~~~markdown
## 1. Mandate

Define networking as a reusable platform capability across desktop, server, classroom, media, laboratory, and embedded deployments.

## 2. Scope context and boundaries

The inventory included router/gateway functionality. The brief should determine whether Saxum needs integrated gateway profiles, management UI, or simply reliable integration with existing network stacks and appliances; do not assume a consumer-router replacement is automatically in scope.

## 3. Investigation and research tasks

- Map deployment modes: endpoint, workstation, server, router, firewall, access point controller, VPN gateway, lab network, and isolated embedded network.
- Evaluate network stack, firewall, DNS, DHCP, routing, VLAN, VPN, Wi-Fi, monitoring, and service-discovery components.
- Define declarative network configuration, remote management, recovery access, and safe change/rollback.
- Research modern security protocols, hardware offload, multi-WAN, IPv6, and regional/enterprise requirements.
- Plan network segmentation for IoT, guests, students, media devices, and production systems.
- Define observability without unnecessary packet/content collection.

## 4. Candidate requirements and design constraints

The following are requirements or design constraints to validate and refine against repository evidence and the project’s governing decisions:

- Remote changes must not permanently lock out administrators; require staged commit/rollback and out-of-band recovery.
- Default-deny boundaries for services not explicitly exposed.
- Separate control plane from data plane.
- Secrets are managed securely and never embedded in public profile files.
- LAN discovery is scoped and opt-in where appropriate.
~~~~

### 33-embedded-and-space.md

About B33-3. From a proposal, and not checked by this project.

~~~~markdown
## 1. Mandate

Define a disciplined path for extending Saxum’s declarative architecture into embedded and aerospace contexts without claiming certification or mission suitability prematurely.

## 2. Scope context and boundaries

Spacecraft and embedded deployment were stated as long-range platform ambitions. These targets are safety- and assurance-intensive and must be treated as separate qualification programs, not simply small desktop images.

## 3. Investigation and research tasks

- Classify target classes: resource-constrained embedded, industrial edge, avionics support, ground systems, simulation/test benches, and flight-critical execution.
- Determine boot, hardware abstraction, memory, storage, fault containment, watchdog, telemetry, update, and recovery requirements per class.
- Evaluate real-time Linux limits, RT patches, microkernel/hypervisor options, redundancy, and radiation/hardware fault considerations.
- Identify relevant aerospace/industrial standards, certification authorities, assurance levels, and current evidence requirements.
- Define software bill of materials, provenance, reproducible build, signing, secure update, and long-term support.
- Plan environmental and hardware-in-loop testing, fault injection, and independent verification.

## 4. Candidate requirements and design constraints

The following are requirements or design constraints to validate and refine against repository evidence and the project’s governing decisions:

- Do not represent a general-purpose Saxum build as flight-qualified, safety-certified, or standards-compliant without independent evidence.
- Separate ground tooling and simulations from flight/mission-critical systems.
- Use explicit failure containment and safe-state design.
- No network or update path may bypass mission safety controls.
- Prefer stable, frozen, auditable releases over continuously rolling updates for critical deployments.
~~~~

### 34-companies.md

About B34-1, B34-3, B34-5, B34-6. Turned down, whole or in part: B34-6. From a proposal, and not checked by this
project.

~~~~markdown
## 1. Mandate

Assess whether Saxum can meet enterprise and financial-sector requirements through secure administration, auditability, compatibility, support lifecycle, and controlled change.

## 2. Scope context and boundaries

Enterprise and financial deployments were included as possible target profiles. The brief does not establish that Saxum is presently suitable for regulated production workloads; it sets an evidence-based path to determine suitability.

## 3. Investigation and research tasks

- Map enterprise roles: endpoint fleet, developer workstation, VDI, server, secure workstation, trading/research environment, branch appliance, and regulated operations.
- Research identity, directory, endpoint management, logging, SIEM, backup, secrets, encryption, device posture, and audit requirements.
- Identify application compatibility needs, hardware security modules, smart cards, accessibility, and vendor support constraints.
- Define release channels, long-term maintenance, vulnerability response, patch SLAs, rollback, and change control.
- Investigate regulatory frameworks relevant to specific proposed use cases; do not create a generic compliance claim.
- Design support escalation, incident response, asset inventory, and lifecycle replacement.

## 4. Candidate requirements and design constraints

The following are requirements or design constraints to validate and refine against repository evidence and the project’s governing decisions:

- Security controls must be verifiable and auditable.
- No blanket claim of financial/enterprise compliance.
- Administrative privilege, key custody, and logging have explicit ownership.
- Critical upgrades are staged, tested, signed, and recoverable.
- Support and patch commitments must be operationally funded.
~~~~

### 35-licenses.md

About B35-3. From a proposal, and not checked by this project.

~~~~markdown
## 1. Mandate

Establish a project-wide legal and technical governance system for code, binaries, content, models, media, educational resources, datasets, and third-party services.

## 2. Scope context and boundaries

The user has a strong preference for permissive licensing where feasible and concern about GPLv3 obligations in inherited components. This is a preference to analyze, not a license conclusion: compatibility, upstream rights, contributor agreements, patents, trademarks, and copyleft obligations must be reviewed component by component.

## 3. Investigation and research tasks

- Inventory licenses and copyright notices throughout the repository and build graph.
- Distinguish source license, binary redistribution rights, content/media rights, trademark permissions, patents, model/data licenses, and service terms.
- Review GPLv3 and other copyleft obligations without assuming that commercial use is prohibited; explain actual obligations and compatibility trade-offs.
- Compare Apache-2.0, MIT, BSD, MPL, LGPL, GPL-family, CC licenses, and other candidates for specific component classes.
- Define contributor provenance, DCO/CLA options, generated code, AI-assisted contributions, third-party patches, and inbound=outbound policy.
- Design SBOM, license scanning, source offers/notices where required, binary attestations, signatures, and vulnerability tracking.
- Create a policy for AI-generated assets/models and training/data provenance where relevant.

## 4. Candidate requirements and design constraints

The following are requirements or design constraints to validate and refine against repository evidence and the project’s governing decisions:

- Never change or relicense upstream code without authority from all relevant rights holders.
- Do not infer redistribution permission from public availability or noncommercial project framing.
- Track license at file/component/artifact level when mixed licensing requires it.
- Keep a full audit trail of imported patches and generated artifacts.
- Make legal uncertainty a release blocker for affected artifacts, not an undocumented assumption.
~~~~

### 37-system-setup.md

About B37-5. From a proposal, and not checked by this project.

~~~~markdown
## 1. Mandate

Create a coherent way for users and administrators to discover, compose, inspect, apply, and recover system profiles without requiring direct edits to low-level configuration for routine tasks.

## 2. Scope context and boundaries

Prior work includes neXtFCE ideas: upstream XFCE with a Wayland compositor direction (xfwl4/Smithay), no systemd, profile-driven configurations, and an MX-like System Center with Zorin-like layout profiles. Treat these as project concepts to verify in the repository, not assumed completed features. The terminal preference recorded for the user is kitty and xterm; desktop tooling must not force a terminal choice as an architectural requirement.

## 3. Investigation and research tasks

- Map user journeys for profile discovery, preview, conflict resolution, activation, rollback, and advanced editing.
- Define profile categories: desktop/layout, device role, education/family, media, developer, AI, server, networking, and specialized hardware.
- Determine which settings belong in UI, declarative files, CLI, or institutional policy.
- Design explainability: why a package/service/setting is active, which profile introduced it, and what depends on it.
- Plan accessibility, keyboard-only operation, localization, low-resource performance, and safe defaults.
- Assess integration with XFCE/Wayland/Smithay direction and upstream constraints.

## 4. Candidate requirements and design constraints

The following are requirements or design constraints to validate and refine against repository evidence and the project’s governing decisions:

- UI edits must map to reviewable declarative changes; avoid a second hidden configuration database.
- Preview impacts before activation and provide reliable rollback.
- Conflicting profiles must fail with clear diagnostics rather than last-writer-wins surprises.
- Advanced users retain direct configuration control.
- Do not turn visual layout preferences into separate distro editions.
~~~~

### 39-comparison.md

About B39-3. Turned down, whole or in part: B39-3. From a proposal, and not checked by this project.

~~~~markdown
## 1. Mandate

Evaluate comparable operating systems, educational platforms, preservation projects, media systems, and infrastructure tools to identify genuine gaps and measurable Saxum opportunities.

## 2. Scope context and boundaries

The user wants Saxum to meet or exceed industry-leading standards. This requires honest comparison against current alternatives, not aspirational claims. The scope spans multiple domains; comparisons must be specific to use cases and periodically refreshed.

## 3. Investigation and research tasks

- Identify direct and adjacent alternatives for each capability area, including mature open-source and commercial systems.
- Define use-case-specific evaluation criteria: reliability, security, performance, accessibility, interoperability, maintainability, licensing, user experience, cost, and ecosystem.
- Use current authoritative documentation, release notes, conformance tests, issue trackers, and credible independent evaluations.
- Compare actual delivered features, not marketing claims or roadmaps.
- Identify where adopting an existing project is better than building a Saxum-specific replacement.
- Record evaluation date, tested version, hardware, methodology, confidence, and evidence links.

## 4. Candidate requirements and design constraints

The following are requirements or design constraints to validate and refine against repository evidence and the project’s governing decisions:

- No unsupported “best”, “first”, “exceeds all”, or “industry-leading” claim.
- Compare equivalent scopes and disclose exclusions.
- Use measurable acceptance criteria and independently repeatable tests.
- Give upstream reuse a fair evaluation.
- Do not confuse feature count with quality, security, or maintainability.
~~~~

### 40-roadmap.md

About B40-2. Turned down, whole or in part: B40-2. From a proposal, and not checked by this project.

~~~~markdown
## 1. Mandate

Convert the full Saxum program into an executable, dependency-aware roadmap that sequences foundational platform work before optional vertical expansion and prevents aspiration from being mistaken for delivery.

## 2. Scope context and boundaries

The preceding topics are a broad program portfolio. The agent should consolidate them into a roadmap that respects the actual state of repositories, maintainers, available compute, legal capacity, testing, and user demand. A single project definition is the architectural goal; the roadmap may still sequence capabilities over time.

## 3. Investigation and research tasks

- Audit all repositories, issues, milestones, design documents, build results, known defects, and active experiments.
- Map dependency relationships across platform core, build system, boot/security, storage, desktop, profiles, packaging, CI, governance, and vertical domains.
- Classify work as required foundation, enabling platform, pilot, optional capability, research, or deferred ambition.
- Define measurable acceptance gates, owners, risk, evidence, and rollback for each milestone.
- Identify critical-path and parallelizable work, resource constraints, and long-term support obligations.
- Establish release channels and criteria for experimental, preview, stable, and specialized profiles.
- Add post-release maintenance, support, security response, documentation, and deprecation planning.

## 4. Candidate requirements and design constraints

The following are requirements or design constraints to validate and refine against repository evidence and the project’s governing decisions:

- Do not commit to a calendar date without capacity and dependency evidence.
- Do not start broad vertical implementations before the platform primitives they depend on are stable.
- Every milestone must produce a testable artifact or decision.
- Keep uncertain research as a time-boxed investigation with explicit exit criteria.
- A “complete” roadmap includes maintenance, migration, documentation, security, and support—not only feature implementation.
~~~~
