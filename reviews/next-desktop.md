# The next desktop: neXtFCE

`next-desktop.md`, made on 2027-01-01 from draft 0.14 of the specification.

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

A modern desktop that grows out of XFCE: as capable as KDE Plasma, as light as XFCE, on Wayland and X11, and made of
parts that can be replaced one by one.

**Decided for this subject:**

- This is the direction of the XFCE edition (§2.1). None of it is built. The edition of today is XFCE's development
  series 4.21 on Wayland, with small corrections of our own. XFCE 4.22 is expected early in 2027 (phoronix.com,
  2026-11-18).
- Research comes first, and the owner reads it before a new part is written.
- The compositor is xfwl4, the one that the XFCE project makes ([3.1-1]). Arranging windows belongs into it. Its authors
  take only what makes it equal to XFCE on X11 for now, and they want no issue text written by an AI system.
- The programs that come with the edition are from XFCE or made with GTK ([3.1-15]). Everybody can add others.
- Send nothing to the XFCE project yourself. What belongs there goes to James, and he files it.
- A part that this project writes asks for an interface, and never for the name of the system. So it works on other
  systems too ([3.5-3]).

**What the editor thinks:**

- **This is the plan that I doubt most as a whole.** "As capable as Plasma and as light as XFCE" is a wish until
  somebody says which abilities cost the memory. In our measurement the whole system used 850 MiB with Plasma and 570
  MiB with XFCE. The gap between the two figures is 280 MiB, which does not say that a third desktop fits in it.
- **I would begin with repairs to XFCE as it is**, and give them to its authors. A new part should be written only where
  they decline, or where XFCE cannot do it.
- **Research before code is decided, and I think that it has lasted long enough.** Several first steps in part 3 take a
  day and repair something that people notice now.
- **Arranging windows belongs into the compositor.** I am sure of that. That we therefore wait for its authors is a
  consequence that I do not like. A better way that needs no fork would be welcome.
- **What would change my mind:** one new part, small and finished, that is measurably better than the one it replaces.

## Part 2: questions of the project

- **Qt or GTK**, for the first new part: which one, and why, for exactly that part?
- **Plugins of the panel** that crash take the panel with them. Which of them already run as programs of their own, and
  what does it cost to move the others?
- **Look at what exists now**: XFCE 4.22 in development, xfwl4, labwc, COSMIC. What of it could be used as it is?
- **A table of features** against Plasma, GNOME, and COSMIC, each field with a source and a date. Empty fields are fine,
  and points are not wanted.

## Part 3: open ideas

Good, and work on them helps now:

| idea | what it is | what is missing |
|---|---|---|
| XA-1 | As capable as Plasma and as light as XFCE | neXtFCE. The goal of neXtFCE itself. Research comes first and is read before a part is written. First steps, each useful alone: a list of what the edition has and lacks ([2.1-21]), a record of the interfaces that it needs ([3.1-13], [3.5-1]), a copy before a panel or the shortcuts are replaced ([24.5-15]), and a command that describes the desktop ([9.3-1]) |
| XA-4 | Small programs on the panel and the desktop that cannot bring it down | neXtFCE. The panel can already run every plugin as a program of its own on Wayland, and starts it again after a crash. XFCE ships with this switched off (the setting `force-all-external` of its panel). First step: switch it on in a guest, end one plugin, and write down what looks wrong and how much memory it takes |
| XA-5 | One search field for programs, files, settings, and windows | neXtFCE. The search field, after the command of [9.3-1] exists. First step: that command, reading only |
| XA-6 | Whole workplaces to switch between, such as Work and Gaming | neXtFCE. A panel arrangement, a set of settings, and a group of programs together, after [24.5-16] and [24.5-19]. First step: a script that starts such a group |
| XA-14 | Each arrangement of screens is remembered | neXtFCE. Workspaces, panels, and wallpaper of its own for each screen. First step: write down which of these xfwl4, the panel, and xfdesktop can do today |
| XA-14 | Each arrangement of screens is remembered | neXtFCE. Arrangements with names, such as "docked". First step: the copy of [24.5-15], which is the same file with a name |
| XA-16 | The settings program also manages the system | §9. The pages of the control center, with services, updates, features, and logs first. First step: the commands behind them, which a page only calls |
| XA-22 | Fewer effects on battery, in a game, and when memory is short | neXtFCE. A setting, off as shipped, that also uses fewer effects on battery or in a game. The person switches it on, so nothing changes unasked. First step: measure what the effects cost on battery |
| XA-30 | A table that compares every feature with the best one elsewhere | neXtFCE. The best program for each task. First step: the list of [2.1-21]. Its gaps say where to look |
| XA-31 | What a file manager has to be able to do | neXtFCE. The editor recommends Thunar, the file manager of XFCE. It has tabs, two panes, undo, a file highlight, and an editor for the order of its menu. First step: compare the list in chapter 24 with Thunar 4.21.9 and name what is missing, then open a folder with 100,000 files and write down the time and the memory |
| XA-40 | Which toolkit and which language a new part of the desktop uses | neXtFCE. The two documents disagree. One wants Qt first, the other the best one for each part. First step: for the first new part, write down which one was chosen and why |
| XN-1 | A modern desktop made from XFCE | neXtFCE. With XA-1 |
| XN-7 | One settings program that finds every setting | neXtFCE. One program for all of them. First step: one searchable list that opens the pages which exist |
| XN-17 | Disks, their health, and free space in the settings | §9. A page about disks in the control center, after the first pages of XA-16. First step: one command that reports the health of each disk and its free space ([26.1-8], [27.5-7]) |
| XN-32 | Ready-made layouts, such as traditional, Windows, and macOS | neXtFCE. The arrangements themselves. First step: write our own panel into such a file, and one more |
| XN-33 | A program on the panel that crashes does not take the panel with it | neXtFCE. The same work as XA-4, and answered there. [6.5-13] asks that the panel is started again, which does not say which plugin was at fault |
| XN-34 | A welcome page that shows where things are | neXtFCE. The page. First step: the list of [2.1-21], which says what the edition has and lacks |

## Part 4: waiting

| idea | what it is | for what |
|---|---|---|
| XA-11 | One interface to windows for X11 and Wayland | With XA-13. Windows that arrange themselves belong into the compositor |
| XA-13 | Windows can be arranged side by side automatically | For xfwl4. It places windows on half of the screen already. Its authors take no new functions until it equals XFCE on X11. After XFCE 4.22 James can ask them |
| XN-8 | Windows that snap into zones | With XA-13 |
| XN-35 | A look of its own, and no copy of another system | neXtFCE. James asked for the look of his own workstation, and the edition is made to look like it. The question comes back when neXtFCE has parts of its own |
| XN-36 | The desktop as a package for other distributions | James decides. Whether this project makes such packages is a question for James. First step: the list of [3.5-1], which such a package needs |
| XN-37 | The list that says when the next desktop is finished | neXtFCE. For the plan of its first version. Most of the points are release tests of §14 already |

## Part 5: turned down

The editor's judgment, with what speaks for each and against it. Rebut it where it is wrong.

An idea below marked (in part) is refused in part. The same number stands in part 7, accepted.

| idea | what it is | why |
|---|---|---|
| XA-15 (in part) | Programs can ask what the hardware can do | For the programs of others. For it: they would adapt by themselves. Against it: they would have to ask a service that only this system has. Kept: the standard interfaces, each listed with what answers it ([3.5-1]) |

## Part 6: given to another project

None.

## Part 7: what the specification has already

| idea | what it is | where |
|---|---|---|
| XA-2 | What XFCE lacks is taken from the best existing program, and written only as a last step | §3.1. The system is put together from existing parts |
| XA-5 | One search field for programs, files, settings, and windows | §2.1. Both desktops ship a launcher that finds programs |
| XA-11 | One interface to windows for X11 and Wayland | §3.1. The library of XFCE for this is among the packages that the edition declares |
| XA-18 | Accessibility is planned from the beginning | §2.1, §14 |
| XA-20 | When a part of the desktop crashes, the rest goes on and says so | [26.1-4], §6.5. Every crash leaves a record |
| XA-22 | Fewer effects on battery, in a game, and when memory is short | [21.7-3]. A person's setting for less motion is followed |
| XA-24 | A table of what Plasma can do and XFCE cannot | reference/xfce-and-plasma-measured.md. What both cost |
| XA-25 | Every command can also answer in a form for programs | [9-17]. For the system |
| XA-29 | Ten questions to answer before writing code | neXtFCE. The implementation's ROADMAP.md stops after the research until James has read it |
| XA-31 | What a file manager has to be able to do | §2.1. A file manager is part of every desktop |
| XA-36 | While a game runs, the desktop keeps out of the way | §7.1. GameMode gives the game the processor |
| XA-37 | The desktop is good as it is installed, before anybody changes a setting | [8.2-1] |
| XA-38 | Sound, networks, printers, cameras, and sharing the screen work through the common interfaces | §2.1, [7.1-2] |
| XA-39 | The settings of the desktop can be written down like the rest of the system | §24.5. The settings that an edition ships are files in its definition |
| XN-2 | Begin with the newest XFCE and check every fact | §3.1. It is the Wayland generation of XFCE |
| XN-3 | xfwl4, XFCE's own compositor | [3.1-1] |
| XN-11 | Desktop, session, devices, and login are separate | §25.4 |
| XN-12 | Sound through PipeWire, with a way for older programs | §3.7 |
| XN-13 | NVIDIA is tested with Wayland | §3.6, §14. Gaming and streaming are tested on an NVIDIA card |
| XN-14 | Ready for work with AI, without a model inside the desktop | §1, §3.6, §25.10 |
| XN-16 | A way to repair the system from the outside | §19.7, [24.5-2], §6.5 |
| XN-18 | An update says whether it is about security, the kernel, or a program | §9. An update is announced with what it fixes and whether it needs a restart |
| XN-19 | Programs of every kind run: GTK, Qt, SDL, Electron | §2.1, §22.4 |
| XN-21 | Several screens, different sharpness, and recording work in Wayland | [2.1-11], §14. An edition has these or says in its notes which it lacks |
| XN-22 | The first start asks little, and needs no account in a cloud | §17.4. The installer asks everything, and nothing is left to ask afterward |
| XN-23 | What a Flatpak program may do, and the space it takes, can be seen | §9. The control center manages Flatpak programs |
| XN-25 | A broken settings program does not prevent a login | [6.3-3], §6.5 |
| XN-26 | A crash record says which program, card, driver, and session it was | §26.1, §26.2. The program and the start of the machine |
| XN-28 | Nothing opens a port or weakens a protection silently | [18.2-5], [18.6-1] |
| XN-30 | A table of cards, screens, and filesystems to test with | §14 |
| XN-30 | A table of cards, screens, and filesystems to test with | [14-14], [14-15]. A release names the machines it was tested on |
| XN-31 | The license of foreign code is read before it is copied | [18.3-3], The project's writing rules |
| XA-3 | Every part of the desktop can be exchanged | [3.1-13]. It is known what each part needs of the others |
| XA-4 | Small programs on the panel and the desktop that cannot bring it down | [6.5-13]. A part that crashes is started again |
| XA-5 | One search field for programs, files, settings, and windows | [9.3-1]. What such a search would ask |
| XA-7 | Settings, the running state, and the state of a session are kept apart | [6.6-1]. The state of a session. The others have their places already |
| XA-8 | A change of the desktop's settings can be undone | [24.5-14], [24.5-15] |
| XA-9 | The desktop keeps earlier versions of its settings | [24.5-15]. Each copy is an earlier version |
| XA-10 | One place for colors, fonts, icons, and the pointer, for every program | §2.1. Programs of both toolkits look alike |
| XA-10 | One place for colors, fonts, icons, and the pointer, for every program | [24.5-18]. One place that counts, for each setting |
| XA-12 | Another compositor can be chosen | [3.1-13]. Xfwl4 stays the compositor of the edition, as the document says too, and it is recorded what another one would have to offer |
| XA-14 | Each arrangement of screens is remembered | §2.1 |
| XA-14 | Each arrangement of screens is remembered | [24.5-15]. The way back to the earlier arrangement |
| XA-15 | Programs can ask what the hardware can do | [9.2-14], [3.6-5]. For our own programs and for reports |
| XA-17 | Extensions with rights and a version that fits | [9.3-4], [9.3-5], [9.3-6], [9.3-7]. For programs. An extension inside the panel has all the rights of the panel |
| XA-17 | Extensions with rights and a version that fits | [6.5-17]. An extension that does not fit is left out and named |
| XA-18 | Accessibility is planned from the beginning | [2.1-15], [2.1-17], [2.1-20], [2.1-16], [2.1-18], [2.1-19] |
| XA-19 | The clipboard, messages, and open programs after a login | [18.2-17], [6.6-1], [6.6-2] |
| XA-20 | When a part of the desktop crashes, the rest goes on and says so | [6.5-13] |
| XA-21 | The speed of the desktop is measured, as a person feels it | [14-17] |
| XA-23 | Nobody is locked in to one part | [2.1-15], [2.1-17], [2.1-20], [2.1-16], [2.1-18], [2.1-19]. Our own programs use the common Wayland protocols, so that another compositor remains possible |
| XA-23 | Nobody is locked in to one part | [3.1-13] |
| XA-24 | A table of what Plasma can do and XFCE cannot | [2.1-21] |
| XA-25 | Every command can also answer in a form for programs | [9.3-1], [24.5-19]. For the desktop |
| XA-26 | A broken desktop can be repaired without going back with the whole system | [24.5-14] |
| XA-27 | No button "Fix everything". A dangerous act is explained first | [9-21] |
| XA-28 | Improvements go to the authors of XFCE first | [18.3-22], [18.3-23] |
| XA-30 | A table that compares every feature with the best one elsewhere | [2.1-21]. What the edition has |
| XA-32 | Panels, docks, and other places on the screen, arranged as a person likes | [24.5-16] |
| XA-33 | Keyboard shortcuts that can be searched, and that warn when two collide | [24.5-17] |
| XA-34 | The desktop says what is broken, why, and what to do | [9.2-13] |
| XA-35 | Other programs can ask and steer the desktop, with levels of permission | [9.3-1], [9.3-2], [9.3-3], [9.3-4], [9.3-5], [9.3-6], [9.3-7], [9.3-8] |
| XA-36 | While a game runs, the desktop keeps out of the way | [7.1-3] |
| XA-39 | The settings of the desktop can be written down like the rest of the system | [24.5-19] |
| XN-4 | X11 and Wayland sessions with the same settings | [3.1-12], [3.1-14]. The X11 session waits for XLibre to be packaged |
| XN-5 | A theme changes everything at once | [24.5-18], [24.5-21] |
| XN-6 | Layouts of the panel and desktop to save and share | [24.5-16], [24.5-20]. One file, which holds data and no program |
| XN-7 | One settings program that finds every setting | [2.1-21]. The settings show what is missing |
| XN-9 | The desktop asks what a system can do and not which system it is | [3.5-3] |
| XN-10 | The desktop does not care which program starts the services | [3.5-1], [3.5-2], [3.5-3]. The missing interface is named, and nothing is made up |
| XN-15 | The desktop shows which services of this machine others can reach | [18.2-12] |
| XN-16 | A way to repair the system from the outside | [5-5], [5-6] |
| XN-17 | Disks, their health, and free space in the settings | [26.1-8], [27.5-6], [27.5-7], [27.5-8]. The health of the disks, and the space on them |
| XN-20 | Nothing is reported to anybody unless a person asks for it | [18.11-1], [18.11-2], [18.11-3], [18.11-4], [18.11-5] |
| XN-21 | Several screens, different sharpness, and recording work in Wayland | §2.1. Several screens with different sharpness, and one that is plugged in while working |
| XN-22 | The first start asks little, and needs no account in a cloud | [18.11-1], [18.11-2], [18.11-3], [18.11-4], [18.11-5]. No account with a company is ever needed |
| XN-23 | What a Flatpak program may do, and the space it takes, can be seen | §9 |
| XN-24 | The settings of the desktop can be saved and used again | [24.5-19], [24.5-22]. Without passwords and keys |
| XN-26 | A crash record says which program, card, driver, and session it was | [9.2-14], [9.2-15]. The card, its driver, and the session |
| XN-27 | One report about the machine to attach to a request for help | [9.2-14], [9.2-15] |
| XN-28 | Nothing opens a port or weakens a protection silently | [9-21] |
| XN-29 | Messages can be read later, and silenced | [2.1-24]. Held back, and read afterward |
| XN-29 | Messages can be read later, and silenced | [18.2-17], [7.1-3]. The history ends after a time, and a game is not interrupted |
| XN-32 | Ready-made layouts, such as traditional, Windows, and macOS | [24.5-16]. The form |
| XN-34 | A welcome page that shows where things are | [2.1-21]. The list that such a page would show |
| XN-36 | The desktop as a package for other distributions | [3.5-3]. Nothing in the desktop prevents it |

### The rules in full

- **[0.9-19]** (checked in part) systemd code MUST NOT be executed: not as PID 1, not as a supervisor, not as a service,
  and not as a library that a running process calls
- **[1-12]** (not met) the way from the first program to the start of the services, the emergency shell, and the whole
  way down MUST work without the dynamic C library. The build MUST list every program on that way, and MUST fail if one
  is dynamic
- **[2.1-11]** (not met) An edition MUST provide all of these, or say in its release notes which it does not. A settings
  page MUST NOT be shown for something that is not there.
- **[2.1-15]** (not met) a graphical program MUST follow the interface guidelines of the desktop it is made for
- **[2.1-16]** (not met) it MUST be usable with the keyboard alone and with a screen reader
- **[2.1-17]** (not checked) it MUST use a standard Wayland protocol where one exists, and not one that a single
  compositor has
- **[2.1-18]** (not met) one that runs in a terminal MUST be usable with 80 columns and 24 lines
- **[2.1-19]** (not met) its texts MUST be translatable. A program for a shell keeps the parts that other programs read,
  such as codes and names of fields, the same in every language
- **[2.1-20]** (not met) one that runs with special rights, or reads what strangers wrote, SHOULD be written in a
  language that prevents errors of memory. §18.8 is stricter for one that has more rights than its caller
- **[2.1-21]** (not met) each edition MUST contain this list in a form for programs. It says for each area whether the
  edition has it, and what a person can use instead where it does not. The settings pages MUST agree with it
- **[2.1-24]** (checked in part) a person MUST be able to hold back the notices that are not urgent, all of them or
  those of one program, and to read afterward what was held back
- **[3.1-1]** (met) the compositor MUST be xfwl4, by decision of the system owner. It implements the protocols private
  to XFCE. labwc, the other candidate, is not shipped
- **[3.1-12]** (not met) The system MUST provide all three, by decision of the system owner.
- **[3.1-13]** (not met) it MUST be recorded which Wayland protocols each part of the edition needs, and which
  compositors offer them. For one that only xfwl4 offers, the record MUST say what would replace it. Nobody can
  otherwise say what a different compositor would break
- **[3.1-14]** (met) where a desktop offers both, a setting that both sessions can carry out MUST hold in both, so that
  a change made in one session applies in the other. The settings that hold in only one MUST be listed
- **[3.1-15]** (met) the edition MUST come with an image viewer, an archive tool, a calculator, and a document viewer,
  each from XFCE or made with GTK as XFCE is
- **[3.5-1]** (not met) every such interface that the desktop of an edition asks for MUST be listed, with what answers
  it on this system
- **[3.5-2]** (not checked) where nothing answers, a program that this project writes or changes MUST say which
  interface is missing. It MUST NOT go on with a made-up value
- **[3.5-3]** (checked in part) a part of a desktop that this project writes MUST ask for an interface and never for the
  name of the distribution or of its init system. It then works on every system that has the interface
- **[3.6-5]** (not met) a program MUST be able to ask which parts of the machine can compute, and how much free memory
  each has
- **[5-5]** (not met) a live medium MUST be able to open the disk of an installed system, encrypted or not, list its
  generations, write its boot entries again, and copy a person's files to another disk. It MUST NOT run or trust
  anything from that system to do so
- **[5-6]** (not met) each of these MUST be an action that a person starts, and MUST say beforehand what it will write
- **[6.3-3]** (checked in part) The failure model holds only while the per-user supervisor is absent from the
  authentication path. A per-user supervision failure MUST NOT be able to: block authentication for any user; block the
  administrative session required to repair it
- **[6.5-13]** (not met) A panel, a file manager, or another part of the desktop that crashes MUST be started again, and
  everything else goes on. What runs inside such a part, as an extension of the panel can, ends and starts with it. The
  compositor is the exception: the session ends with it.
- **[6.5-17]** (not met) where a part of the desktop ends again and again because of an extension that a person added,
  it MUST be started without that extension, and the person MUST be told which one it is. An extension that a person
  added is not updated with the system, and can stop fitting.
- **[6.6-1]** (not met) a desktop that remembers a session, such as the windows to open again at the next login, MUST
  let a person see where that is kept, erase it, and turn it off
- **[6.6-2]** (not met) where such a desktop could not open a program again, it MUST say which one after the login
- **[7.1-2]** (not met) Every desktop edition MUST install both. A portal backend can arrive as another package's
  dependency while nothing brings the frontend. That state reports no error. KDE's own capture interface is no
  substitute, because it does not exist outside Plasma. Where several portal backends are installed, the edition's
  portal configuration MUST name the one that serves ScreenCast. Without that, capture fails and does not say why.
- **[7.1-3]** (not met) notices that are not urgent MUST wait until it no longer fills the screen, and MUST be shown
  then
- **[8.2-1]** (met) an edition MUST be complete without any preset. It includes the desktop, a browser, and the everyday
  programs
- **[9-17]** (met) the two MUST NOT be mixed, and neither is read from output meant for people
- **[9-21]** (checked in part) an action that changes the system MUST say beforehand what it will change, and MUST leave
  a record. An action that cannot say it, such as "repair everything", MUST NOT be offered
- **[9.2-13]** (not met) A fault that is shown to a person MUST say what does not work, the cause as far as it is known,
  and what the person can do. It MUST NOT be only a code.
- **[9.2-14]** (not met) one command MUST write a report that a person can attach to a request for help: the generation,
  the hardware, the session, the graphics driver, the text console with its font and keyboard layout, the faults, and
  the last lines of the logs that belong to them. What it cannot find out it MUST show as unknown
- **[9.2-15]** (not met) it MUST NOT contain a password, a key, or the contents of a person's files. The person MUST be
  able to read it before it goes anywhere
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
- **[14-14]** (not met) a criterion about hardware MUST be tested on hardware of that kind. A virtual machine does not
  count for it
- **[14-15]** (not met) the results MUST be published with the release: what was tested, on which generation and
  machine, when, and whether it passed, failed, or was not tested. They MUST also say what these tests do not show
- **[14-17]** (not met) on a desktop edition the time from a key press or a click to the first picture that shows its
  effect MUST be measured in the same way: for the menu, a new terminal window, and a change of workspace
- **[18.2-5]** (not met) the system MUST declare a default-deny position at the network interface for each posture, and
  MUST name what each posture opens. A machine that opens nothing declares that too. Otherwise nobody can tell a
  decision from an omission, and a component added later opens a port unnoticed
- **[18.2-12]** (not met) the status report (§9.2) MUST list everything that accepts connections from a network, with
  the service it belongs to and whether this section permits it. It MUST name a management controller on the mainboard,
  if there is one. That one can answer while the system is off
- **[18.2-17]** (not met) the history of notices and of the clipboard MUST end after a stated time, and a person MUST be
  able to erase it and to turn it off
- **[18.3-3]** (not met) the license of every package in a published image MUST be recorded, and its text MUST be in the
  image where the license asks for that
- **[18.3-22]** (not met) each patch MUST have a record: where it comes from, what it corrects or changes, the version
  it was made for, whether the program's authors were told, and what has to happen before it can be dropped
- **[18.3-23]** (not met) a patch that only this system can want MUST be told apart from one that belongs in the
  original program. The second kind is offered to its authors
- **[18.3-24]** (not met) before a new revision of the build layer (SixOS and infuse) is used, all of its changes MUST
  be read, also those to code that runs only while a system is built. That code can change every program. The record of
  the update MUST say that it was done
- **[18.6-1]** (met) A change to the system MUST go through a new generation (§0.8). A person starts one from the
  control center or from a shell. The control center is a path and not an authority. It runs without privilege and asks
  for what it cannot do itself (§9).
- **[18.10-46]** (not met) a bootloader that starts unchecked files as long as no hash of its configuration is stored
  MUST NOT be signed without that hash. Limine up to 12.11.3 is one. Its configuration is then the same for every
  generation and names fixed places on the boot filesystem
- **[18.11-1]** (not met) a machine MUST NOT send a report about itself, the people who use it, or what they do, unless
  a person switched that on after being told what is sent and to whom. A request for the time or for a package is not
  such a report
- **[18.11-2]** (not met) a program of an edition that can do this MUST be shipped with it switched off
- **[18.11-3]** (met) the record of a crash (§26) MUST stay on the machine until a person sends it
- **[18.11-4]** (not checked) installing, using, and updating the system MUST NOT need an account with any company
- **[18.11-5]** (not met) the user guide (§14) MUST list every place that a machine contacts by itself, such as the time
  server and the package cache, with what each one learns from it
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
- **[21.7-3]** (checked in part) a program that this project writes MUST NOT draw while nothing changes or while its
  window cannot be seen, and MUST follow a person's setting for less motion
- **[24.5-2]** (met) a rollback of the system MUST NOT require a rollback of people's files. The two MUST be chosen
  separately, and a recovery MUST leave `/home` as it is unless a person asks otherwise. Somebody who repairs a boot is
  not thinking of the documents written since
- **[24.5-14]** (not met) a person MUST be able to return the desktop to the settings of the edition, all of them or one
  part, without losing a document. The settings that are replaced MUST be kept as a copy
- **[24.5-15]** (not met) before a program of the desktop replaces a whole arrangement, such as the panel, the keyboard
  shortcuts, or the screens, the earlier one MUST be kept as a copy. It MUST be possible to bring that back from the
  text console, because the change can be what made the desktop unusable
- **[24.5-16]** (not met) an arrangement of the panel MUST exist as one file that can be applied, given to somebody
  else, and taken back. Where it names a part that is not installed, the person MUST be told
- **[24.5-17]** (not met) the keyboard shortcuts MUST be shown in one place, each with the program that it belongs to. A
  key that two of them use MUST be shown as a conflict
- **[24.5-18]** (not met) where two programs or two toolkits keep the same setting, one place MUST be named that counts.
  The other is written from it, and never the reverse
- **[24.5-19]** (not met) a person MUST be able to write out the settings of the desktop as text, and to apply that text
  on another machine
- **[24.5-20]** (not met) such a file MUST hold data and no program, and applying it MUST change nothing but the panel.
  The format that KDE has for this is a script, which can write into any settings file, so a panel from a stranger could
  start a program. Such a script MUST be turned into data when it is taken in, and what is not about the panel MUST be
  left out and named
- **[24.5-21]** (not met) a change between light and dark, or to another theme, MUST reach the programs of both
  toolkits, the frames of the windows, and the panel by one action. What cannot follow, or follows only after it is
  started again, MUST be named
- **[24.5-22]** (not met) what is written out under [24.5-16] and [24.5-19] MUST NOT contain a password or a key. Where
  one was left out, the person MUST be told which program needs it
- **[26.1-4]** (not met) every program that crashes MUST leave one record. The kernel starts the recorder at that
  moment, so no daemon has to be running
- **[26.1-8]** (not met) Each disk that can report its own health MUST be asked by a declared schedule. A disk that
  expects to fail is a fault object, and a desktop edition MUST show it to the person.
- **[27.5-6]** (not met) a build MUST NOT be able to use up the reserve
- **[27.5-7]** (not met) the status report (§9.2) MUST show what is total, what is free for data and for metadata, how
  many more files fit where that is limited, the reserve and whether it is complete, what kept checkpoints hold, and
  what the next transaction needs. A value that the filesystem cannot give MUST be shown as unknown
- **[27.5-8]** (not met) it MUST also name one of four states: enough; warning, when the next transaction fits and the
  one after it does not; no new generation, when the next one would touch the reserve; and recovery only, when the
  reserve is in use and nothing but a deletion or a rollback is allowed

## Part 8: the original chapters behind the ideas of parts 3 and 5

Written by other AI systems between August and December 2026. Nobody has checked every claim in them. Some have orders
to coding agents. They are quoted here and are not meant for you. Where one named an AI tool, it says "the agent" or
"the coding agent" here.

### addendum.md, chapter 1: Purpose

About XA-1. From a proposal, and not checked by this project.

~~~~markdown
# 1. Purpose

The original XFCE Next handoff establishes the project's engineering foundation:

* upstream-first development
* modularity
* XFCE compatibility
* Wayland + X11
* xfwl4 as the official Wayland target
* xfwm4 for X11
* systemd independence
* distribution neutrality
* professional administration
* recovery
* strong testing
* conservative security
* low resource consumption

This addendum expands the **product ambition**.

The objective is no longer merely:

> "Modern XFCE."

The objective is:

> **A complete, professional, highly configurable desktop platform capable of competing directly with KDE Plasma and GNOME while retaining the architectural efficiency, modularity, portability, and systemd independence that distinguish XFCE.**

The project must not achieve this by becoming a monolithic desktop.

The central engineering challenge is:

> **Deliver maximum desktop capability with the minimum necessary architectural complexity.**

---
~~~~

### addendum.md, chapter 2: Gold-Standard Product Definition

About XA-1. From a proposal, and not checked by this project.

~~~~markdown
# 2. Gold-Standard Product Definition

neXtFCE should combine the strongest characteristics of the world's major desktop environments and compositors.

Study and selectively incorporate ideas from:

* XFCE
* KDE Plasma
* GNOME
* Cinnamon
* LXQt
* COSMIC
* MATE
* Zorin
* Linux Mint
* Xubuntu
* MX Linux
* Linux Lite
* Labwc
* Wayfire
* Sway
* Niri
* Hyprland
* Smithay
* wlroots ecosystem projects
* freedesktop.org/XDG standards
* other mature open-source desktop projects discovered during research

Do not assume that the largest or most famous implementation is automatically the best implementation.

For every subsystem, determine:

1. What problem is being solved?
2. Which existing implementations solve it?
3. Which implementation is technically strongest?
4. Which is most mature?
5. Which has the lowest maintenance burden?
6. Which has the best licensing compatibility?
7. Which integrates cleanly with XFCE?
8. Which works under Wayland and X11?
9. Which has the lowest resource cost?
10. Should neXtFCE:

* use it directly,
* integrate it,
* wrap it,
* contribute improvements upstream,
* implement an abstraction,
* or implement a new solution?

Do not implement a subsystem merely because XFCE historically lacks it.

---
~~~~

### addendum.md, chapter 4: Core Product Philosophy

About XA-1. From a proposal, and not checked by this project.

~~~~markdown
# 4. Core Product Philosophy

neXtFCE must satisfy all of the following simultaneously:

### XFCE principles

* lightweight
* modular
* stable
* predictable
* configurable
* Unix-like
* distribution-neutral
* standards-oriented

### Plasma-class capabilities

* widgets
* powerful search
* extensive customization
* sophisticated window management
* advanced display management
* rich desktop integration
* session restoration
* global shortcuts
* contextual workflows
* polished system integration

### GNOME-class discipline

* coherent UX
* strong accessibility
* careful interaction design
* sensible defaults
* integrated settings
* polished hardware support
* consistent application behavior

### Modern Linux architecture

* Wayland-first development
* X11 compatibility
* XDG/freedesktop compliance
* portals
* PipeWire
* D-Bus
* modern graphics stack
* fractional scaling
* HDR/VRR where available

### Unix philosophy

* composability
* replaceable components
* transparent interfaces
* no unnecessary central daemon
* no mandatory init system
* no mandatory distribution
* no vendor lock-in

---
~~~~

### addendum.md, chapter 8: Widget Architecture

About XA-4. From a proposal, and not checked by this project.

~~~~markdown
# 8. Widget Architecture

Widgets must become a first-class neXtFCE capability.

Widgets should be able to operate on:

* panels
* desktop
* docks
* shell overlays
* contextual surfaces

Widget requirements:

* lightweight
* restartable
* independently configurable
* DPI-aware
* accessible
* Wayland-compatible
* X11-compatible where applicable
* scriptable
* localizable
* theme-aware

Widgets should have a documented API.

Where practical, widgets should be able to consume standardized data sources instead of requiring custom daemons.

Examples:

```text
CPU
GPU
Memory
Network
Audio
Battery
Weather
Calendar
System health
Storage
Sensors
```

A widget must not require a permanent background daemon merely to display information that can be queried on demand.

---
~~~~

### addendum.md, chapter 9: Widget Fault Isolation

About XA-4. From a proposal, and not checked by this project.

~~~~markdown
# 9. Widget Fault Isolation

A widget failure must not crash:

* the entire desktop
* the session
* the panel
* unrelated widgets

Where practical:

```text
Panel
 |
 +-- widget A
 +-- widget B
 +-- widget C
```

should allow:

```text
widget B crashes
       |
       v
widget B restarts
       |
       v
panel remains operational
```

Backward compatibility with existing XFCE panel plugins must be preserved where reasonably possible.

---
~~~~

### addendum.md, chapter 10: Universal Desktop Search

About XA-5. From a proposal, and not checked by this project.

~~~~markdown
# 10. Universal Desktop Search

Create a first-class universal launcher/search subsystem.

Working name:

`neXtLauncher`

It should be capable of searching:

* applications
* files
* directories
* settings
* windows
* workspaces
* contexts
* commands
* bookmarks
* recent files
* clipboard history
* system actions
* calculations
* unit conversions
* plugins

Potential actions:

```text
Launch application
Open file
Move window
Switch workspace
Change display
Change volume
Enable Bluetooth
Activate profile
Change theme
Suspend
Lock
Reboot
```

The system must remain fast.

Do not introduce a heavyweight indexing daemon solely to provide application search.

Indexing should be incremental and capability-driven.

---
~~~~

### addendum.md, chapter 11: Universal Command Interface

About XA-5. From a proposal, and not checked by this project.

~~~~markdown
# 11. Universal Command Interface

The universal launcher must have a corresponding CLI/API.

Example conceptual interface:

```text
nextctl window move --workspace 3
nextctl workspace create
nextctl workspace activate 4
nextctl display profile gaming
nextctl theme set dark
nextctl layout apply traditional
nextctl context activate development
nextctl audio volume 40
```

The GUI, CLI, scripts, accessibility tooling, and automation systems should ultimately interact with the same underlying API.

The GUI must not be the canonical source of desktop state.

---
~~~~

### addendum.md, chapter 12: Contexts

About XA-6. From a proposal, and not checked by this project.

~~~~markdown
# 12. Contexts

Add a first-class concept called:

**Context**

A Context represents a user workflow or environment.

Examples:

```text
Work
Gaming
Development
Media
Travel
Presentation
```

A Context may contain:

* applications
* windows
* workspaces
* layouts
* widgets
* wallpapers
* shortcuts
* display profiles
* notification policy
* power policy
* audio configuration
* window rules

Contexts must be optional.

Users who do not want contextual workflows should never have to interact with them.

---
~~~~

### addendum.md, chapter 13: Contexts vs Workspaces

About XA-6. From a proposal, and not checked by this project.

~~~~markdown
# 13. Contexts vs Workspaces

Do not conflate:

**Workspace**

with:

**Context.**

Workspace:

> A spatial desktop subdivision.

Context:

> A complete workflow environment.

For example:

```text
Development Context

Workspace 1:
editor

Workspace 2:
terminal

Workspace 3:
browser

Workspace 4:
documentation
```

Switching contexts may therefore change the entire working environment without requiring a single giant workspace topology.

---
~~~~

### addendum.md, chapter 22: Display Topology

About XA-14. From a proposal, and not checked by this project.

~~~~markdown
# 22. Display Topology

Treat monitor configuration as a first-class desktop object.

Represent:

```text
Outputs
Position
Scale
Refresh rate
VRR
HDR
Rotation
Color profile
Workspace association
Panel association
Wallpaper association
```

Support:

* mixed DPI
* mixed refresh
* fractional scaling
* hotplugging
* docking
* undocking
* laptop displays
* projector layouts
* per-monitor configuration
* persistent monitor profiles

Display profiles should include scenarios such as:

```text
Laptop
Office
Docked
Gaming
Presentation
Media
```

Profiles must be transactional and reversible.

---
~~~~

### addendum.md, chapter 23: Per-Output Desktop Configuration

About XA-14. From a proposal, and not checked by this project.

~~~~markdown
# 23. Per-Output Desktop Configuration

Where technically supported, permit independent:

* workspaces
* panels
* widgets
* wallpapers
* scaling
* layout

per display.

Also provide a simple shared-workspace mode.

The user should not be forced into a single workspace topology.

---
~~~~

### addendum.md, chapter 24: File Manager Requirements

About XA-31. From a proposal, and not checked by this project.

~~~~markdown
# 24. File Manager Requirements

Thunar remains the lightweight reference file manager.

However, the gold-standard target must be capable of competing with Dolphin.

Required capability areas:

* tabs
* split views
* previews
* search
* bulk rename
* archive integration
* network locations
* permissions
* bookmarks
* removable devices
* filesystem operations queue
* undo/redo where safely possible
* terminal integration
* file metadata
* accessibility
* large-directory performance

Do not fork Dolphin simply to acquire features.

Determine whether:

1. Thunar can evolve,
2. functionality can be integrated independently,
3. an abstraction can permit multiple file managers,
4. or a new implementation is justified.

---
~~~~

### addendum.md, chapter 25: Desktop Integration Layer

About XA-16. From a proposal, and not checked by this project.

~~~~markdown
# 25. Desktop Integration Layer

Create a coherent integration layer for:

* audio
* Bluetooth
* networking
* displays
* removable media
* power
* notifications
* clipboard
* printing
* cameras
* screen capture
* screen sharing
* accessibility
* portals

The objective is not to replace the underlying Linux subsystems.

The objective is to provide a coherent desktop interface to them.

---
~~~~

### addendum.md, chapter 28: Hardware Capability Layer

About XA-15. Turned down, whole or in part: XA-15. From a proposal, and not checked by this project.

~~~~markdown
# 28. Hardware Capability Layer

Define a hardware capability abstraction consumed by System Center, diagnostics, and desktop services.

Potential domains:

```text
Displays
GPU
Audio
Input
Bluetooth
Network
Storage
Power
Firmware
Camera
Sensors
```

Applications should query capabilities instead of independently reverse-engineering hardware state.

---
~~~~

### addendum.md, chapter 29: System Center Expansion

About XA-16. From a proposal, and not checked by this project.

~~~~markdown
# 29. System Center Expansion

The original System Center remains mandatory.

Expand it into a coherent administrative platform.

Categories:

```text
Overview
Hardware
Displays
GPU
Drivers
Kernel
Boot
Services
Storage
Network
Firewall
Users
Security
Updates
Firmware
Snapshots
Recovery
Logs
Diagnostics
```

The UI must clearly separate:

**desktop configuration**

from:

**system administration.**

---
~~~~

### addendum.md, chapter 35: Professional Workstation Profile

About XA-6. From a proposal, and not checked by this project.

~~~~markdown
# 35. Professional Workstation Profile

Provide a corresponding workstation profile.

Potential coordination:

* multi-monitor topology
* display scaling
* audio
* notification policy
* power
* contexts
* widgets
* workspace layout

Potential profiles:

```text
Development
Creative
Engineering
AI/ML
Office
Presentation
```

These are configuration profiles, not separate desktop editions.

---
~~~~

### addendum.md, chapter 51: Adaptive Effects

About XA-22. From a proposal, and not checked by this project.

~~~~markdown
# 51. Adaptive Effects

Provide effect policies:

```text
Off
Minimal
Standard
Enhanced
Adaptive
```

Adaptive mode may respond to:

* battery
* thermal pressure
* GPU load
* low memory
* gaming
* screen recording

Do not silently change user-visible behavior without appropriate explanation.

---
~~~~

### addendum.md, chapter 55: Best Implementation Matrix

About XA-30. From a proposal, and not checked by this project.

~~~~markdown
# 55. Best Implementation Matrix

Create:

`docs/world-class-feature-matrix.yaml`

For every major capability:

```yaml
feature:
  name:
  requirement:
  xfce:
  plasma:
  gnome:
  cinnamon:
  lxqt:
  cosmic:
  labwc:
  wayfire:
  niri:
  sway:
  other:
  best_known_implementation:
  maturity:
  license:
  dependencies:
  performance:
  portability:
  wayland:
  x11:
  accessibility:
  integration_strategy:
  neXtFCE_target:
```

This matrix is a decision-making instrument, not merely documentation.

---
~~~~

### addendum.md, chapter 56: Research Requirements

About XA-30. From a proposal, and not checked by this project.

~~~~markdown
# 56. Research Requirements

Phase 0 must now include comprehensive reconnaissance of:

### Desktop environments

* XFCE
* KDE Plasma
* GNOME
* Cinnamon
* MATE
* LXQt
* COSMIC

### XFCE distributions

* MX Linux
* Linux Mint XFCE
* Xubuntu
* Zorin
* Linux Lite
* Manjaro XFCE

### Wayland/compositor projects

* xfwl4
* labwc
* Wayfire
* Niri
* Sway
* Hyprland
* Smithay ecosystem
* wlroots ecosystem

### Standards

* Wayland
* XDG
* freedesktop.org
* portals
* D-Bus
* PipeWire
* AT-SPI
* relevant desktop specifications

### Standalone utilities

Search for the best mature open-source implementations of:

* file management
* search
* display management
* clipboard
* notifications
* Bluetooth
* audio
* networking
* screenshot
* recording
* system administration
* recovery
* backup
* snapshot management
* hardware diagnostics
* firmware management
* power management

Do not assume the answer exists inside a desktop environment.

---
~~~~

### addendum.md, chapter 59: Toolkit Strategy

About XA-40. From a proposal, and not checked by this project.

~~~~markdown
# 59. Toolkit Strategy

Do not impose an ideological requirement that every component use GTK or every component use Qt.

The correct question is:

> Which toolkit produces the best result for this component while maintaining coherent integration?

Existing XFCE components should generally retain their established toolkit.

New components should evaluate:

* GTK
* Qt
* Rust-native UI technologies
* existing XFCE libraries

based on actual requirements.

Do not rewrite mature code merely for language/toolkit uniformity.

---
~~~~

### addendum.md, chapter 70: Gold-Standard Success Criterion

About XA-1. From a proposal, and not checked by this project.

~~~~markdown
# 70. Gold-Standard Success Criterion

The final product should make this statement credible:

> **"neXtFCE provides the functionality of a modern flagship Linux desktop without requiring the architecture, dependency graph, init system, distribution, compositor, or vendor ecosystem of any particular desktop."**

It should feel:

* lighter than expected
* faster than expected
* more configurable than expected
* more coherent than traditional XFCE
* more modular than Plasma
* less restrictive than GNOME
* more approachable than tiling-first desktops
* more capable than traditional lightweight desktops

It must not feel like:

> XFCE with a new theme.

It must not feel like:

> Plasma stripped down until features disappear.

It must not feel like:

> GNOME with extensions.

It must not feel like:

> A distribution-specific customization bundle.

It must feel like:

> **XFCE's next architectural generation.**

---
~~~~

### addendum.md, chapter 71: Ultimate Design Principle

About XA-1. From a proposal, and not checked by this project.

~~~~markdown
# 71. Ultimate Design Principle

The project should continuously optimize:

```text
                         User capability
                              /
                             /
                    neXtFCE value
                         /
                        /
      -----------------------------------
       Architectural complexity / cost
```

The goal is not minimum code.

The goal is not maximum features.

The goal is:

> **Maximum useful capability per unit of complexity, resource consumption, maintenance burden, and security surface.**

A feature that costs very little and provides enormous value should be adopted.

A feature that provides little value but requires a permanent daemon, massive dependency graph, or substantial maintenance burden should be rejected.

A large subsystem should be accepted when its value genuinely justifies its cost.

---
~~~~

### addendum.md, chapter 73: Expanded Phase 0

About XA-30. From a proposal, and not checked by this project.

~~~~markdown
# 73. Expanded Phase 0

The original Phase 0 remains mandatory.

Add:

### Desktop feature reconnaissance

Compare:

* XFCE
* Plasma
* GNOME
* Cinnamon
* MATE
* LXQt
* COSMIC

### Wayland reconnaissance

Compare:

* xfwl4
* labwc
* Wayfire
* Niri
* Sway
* Hyprland
* Smithay
* wlroots

### Standalone capability reconnaissance

Find the strongest open-source implementations for:

* file management
* search
* display management
* widgets
* clipboard
* notifications
* audio
* Bluetooth
* network management
* screenshot
* screencast
* system administration
* storage
* recovery
* firmware
* hardware diagnostics

### Produce additionally

17. World-class feature matrix.
18. Desktop shell architecture proposal.
19. Widget architecture proposal.
20. Context architecture proposal.
21. Windowing API proposal.
22. Desktop state model.
23. Configuration transaction model.
24. Extension security model.
25. Public API model.
26. Performance baseline.
27. Dependency-cost analysis.
28. Best-available-component decisions.
29. Plasma/GNOME capability-gap analysis.
30. neXtFCE product-priority matrix.

---
~~~~

### next-desktop.md, chapter 1: Mission

About XN-1. From a proposal, and not checked by this project.

~~~~markdown
1. Mission

Create a modernized XFCE-derived desktop environment that preserves the
fundamental strengths of XFCE while incorporating the strongest ideas from
the most successful XFCE distributions and adjacent Wayland projects.

The project must NOT become a collection of copied distribution components.

The objective is a coherent desktop platform:

XFCE architecture
    +
modern Wayland architecture
    +
polished UX
    +
professional system administration
    +
recovery/snapshot tooling
    +
modular distribution integration
    +
systemd-independent operation

The project should feel like a natural evolution of XFCE rather than a
theme applied to stock XFCE.

Working name:

XFCE Next

Do not assume this name is final.
~~~~

### next-desktop.md, chapter 3: Architectural Principle

About XN-1. From a proposal, and not checked by this project.

~~~~markdown
3. Architectural Principle

Use upstream XFCE wherever possible.

Do not unnecessarily fork:

Thunar
xfce4-panel
xfdesktop
xfce4-settings
xfce4-session
xfce4-power-manager
xfconf
garcon
tumbler
libxfce4ui
libxfce4util
libxfce4windowing

Fork only when there is a demonstrated product requirement that cannot
reasonably be achieved upstream.

Preferred strategy:

upstream component
       |
       +-- upstream contribution when generally useful
       |
       +-- XFCE Next integration when product-specific
       |
       +-- fork only when necessary

Every fork must have a written justification.
~~~~

### next-desktop.md, chapter 11: Zorin-derived UX

About XN-32. From a proposal, and not checked by this project.

~~~~markdown
11. Zorin-derived UX

Study Zorin's strongest ideas:

layout presets
coherent desktop layouts
beginner-friendly appearance configuration
Windows-like layout
macOS-like layout
traditional desktop layout
panel/dock presets
consistent theme application
integrated first-run setup

Do not copy proprietary branding.

Do not require a paid edition.

All XFCE Next layout presets should be implemented as reusable configuration
profiles.

Example:

XFCE Next Layouts

[ Traditional ]
[ Modern Desktop ]
[ Windows ]
[ macOS-like ]
[ Compact ]
[ Tablet ]
[ Custom ]

Changing a layout must modify a known set of configuration values rather
than installing a pile of unrelated extensions.
~~~~

### next-desktop.md, chapter 12: MX Linux-derived system administration

About XN-7. From a proposal, and not checked by this project.

~~~~markdown
12. MX Linux-derived system administration

MX Linux provides the strongest reference model for XFCE system tooling.

Study and reproduce the underlying capabilities rather than copying
branding or implementation blindly.

Desired capabilities:

System Center

    Hardware
    Drivers
    Kernels
    Boot
    Services
    Storage
    Users
    Network
    Updates
    Repositories
    Logs
    Snapshots
    Backup
    Recovery
    System Information

Additional utilities:

MX-style snapshot capability
hardware information
boot repair
package management integration
kernel management
live-system tooling

The resulting tools should be native XFCE Next utilities rather than a
collection of separately branded utilities.
~~~~

### next-desktop.md, chapter 13: Linux Lite-derived usability

About XN-34. From a proposal, and not checked by this project.

~~~~markdown
13. Linux Lite-derived usability

Study Linux Lite's approach to:

welcome center
simplified maintenance
software installation
update management
driver management
system tweaking

Extract the useful interaction model.

Do not duplicate its entire application set.
~~~~

### next-desktop.md, chapter 16: Manjaro XFCE-derived ideas

About XN-7. From a proposal, and not checked by this project.

~~~~markdown
16. Manjaro XFCE-derived ideas

Study:

hardware detection
graphical hardware configuration
graphical system management
accessible package management

Do not inherit Manjaro-specific package-management assumptions.
~~~~

### next-desktop.md, chapter 19: XFCE Next Control Center

About XN-7. From a proposal, and not checked by this project.

~~~~markdown
19. XFCE Next Control Center

Create a unified control center.

Categories:

Appearance
Desktop
Windows
Panels
Workspaces
Keyboard
Mouse & Touchpad
Displays
Power
Notifications
Sound
Applications
Privacy
Accessibility
Network
Users
System
Recovery

The control center should invoke existing XFCE configuration infrastructure
where possible rather than replacing every existing settings panel.

The goal is discovery and organization, not needless rewriting.
~~~~

### next-desktop.md, chapter 22: Panel Architecture

About XN-33. From a proposal, and not checked by this project.

~~~~markdown
22. Panel Architecture

Preserve xfce4-panel where possible.

Improve:

panel configuration UI
layout profiles
multi-panel management
monitor-specific panels
high-DPI behavior
Wayland support
plugin isolation where possible
crash recovery
plugin compatibility diagnostics

Important Wayland limitation:

GTK plug/socket behavior does not map directly onto Wayland.

Do not solve this by pretending the old architecture is native.

Use a deliberate compatibility architecture and document plugin isolation
tradeoffs.

Where practical, move toward a safer plugin model.
~~~~

### next-desktop.md, chapter 23: Plugin Isolation

About XN-33. From a proposal, and not checked by this project.

~~~~markdown
23. Plugin Isolation

Investigate a future plugin model supporting:

internal plugins
external process plugins
D-Bus plugins
Wayland-compatible embedding

A crashing panel plugin should ideally not terminate the entire panel.

This is a significant architectural opportunity.

Do not compromise existing plugin compatibility prematurely.
~~~~

### next-desktop.md, chapter 34: Storage Management

About XN-17. From a proposal, and not checked by this project.

~~~~markdown
34. Storage Management

System Center should expose:

disks
partitions
filesystems
mounts
SMART/NVMe health
encryption
RAID where appropriate
LVM where appropriate
snapshots
free space

Do not create a dangerous "one-click optimize disk" feature.

Destructive operations require explicit confirmation.
~~~~

### next-desktop.md, chapter 42: Search and Launcher

About XA-5. From a proposal, and not checked by this project.

~~~~markdown
42. Search and Launcher

Improve xfce4-appfinder.

Potential capabilities:

applications
files
settings
recent items
commands
system actions

Search should remain fast.

Do not build a resource-heavy indexing daemon merely for application
launching.
~~~~

### next-desktop.md, chapter 54: Code Language Policy

About XA-40. From a proposal, and not checked by this project.

~~~~markdown
54. Code Language Policy

Follow upstream component language.

For new GTK/XFCE components:

C

is acceptable where upstream integration is important.

For new Wayland/compositor code:

Rust

should be strongly preferred.

xfwl4 already establishes the Rust/Smithay direction.

Do not rewrite mature C components merely to use Rust.

55. Repository Structure

Proposed repository:

xfce-next/
    docs/
    architecture/
    branding/
    profiles/
    themes/
    tools/
    control-center/
    system-center/
    recovery/
    diagnostics/
    distro-adapters/
    tests/
    integration/
    packaging/
    ci/

Do not immediately fork the entire XFCE source tree into one repository.

Track upstream components independently.
~~~~

### next-desktop.md, chapter 73: Success Criterion

About XN-1. From a proposal, and not checked by this project.

~~~~markdown
73. Success Criterion

The finished product should make the following statement true:

"This is XFCE, but it feels like XFCE finally received the modern
 desktop engineering investment that GNOME and KDE have received."

It should NOT feel like:

"Zorin themes on XFCE."

It should NOT feel like:

"MX Linux with different branding."

It should NOT feel like:

"XFCE applications running inside another compositor."

It should feel like:

"A coherent next-generation XFCE platform."
74. Immediate First Task

Do NOT begin implementation immediately.

First produce:

1. Current upstream XFCE component inventory.
2. Current xfwl4 4.21.1 feature inventory.
3. Current xfwl4 dependency inventory.
4. Current Wayland feature matrix.
5. MX Linux component inventory.
6. Zorin Lite customization inventory.
7. Linux Lite utility inventory.
8. Linux Mint XFCE customization inventory.
9. Xubuntu customization/integration inventory.

10. Labwc feature inventory.
11. Wayfire feature inventory.
12. KDE/GNOME features worth borrowing conceptually.
13. License compatibility matrix.
14. Upstream-vs-downstream decision matrix.
15. Proposed repository structure.
16. Proposed milestone plan.
17. Risk register.

Then stop and present the research findings for review.

Do not begin large-scale coding until the architecture has been validated.

END HANDOFF
~~~~
