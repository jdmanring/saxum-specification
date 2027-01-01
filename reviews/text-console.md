# The text console

`text-console.md`, made on 2027-01-01 from draft 0.14 of the specification.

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

The text console as a complete place to work: readable, in every language, over a serial line or a remote login, and
useful when the desktop fails.

**Decided for this subject:**

- The console is a full surface and not a fallback (§9, [6.5-4]).
- Each desktop keeps its own terminal, and kitty can be offered beside it. There is no chain of terminals that replace
  each other: the text console works without a terminal at all.
- tmux keeps work alive when a connection breaks (§3).

**What the editor thinks:**

- **This is the subject where I agree most.** A console that works when the desktop does not is worth more than most
  features.
- **Speech for blind people is the largest gap**, and I have no good plan. A person who cannot see has no way in before
  the login today. That should weigh more than fonts and colors.
- **I turned down a chain of four terminals** (console-13), because the text console works without any of them. I am
  sure.
- **Where I may be wrong:** I count on kmscon for scripts that the kernel cannot draw. If it cannot be built without
  systemd, or nobody maintains it, there is no second plan. Name one.

## Part 2: questions of the project

- **Languages.** The kernel's console cannot draw Chinese, Arabic, or Hindi. kmscon can, and nixpkgs builds it with
  systemd. Does it build without, and who maintains it?
- **People who cannot see.** Which screen reader or Braille display works before anybody has logged in, and what has to
  be running for that?

## Part 3: open ideas

None is open. Part 2 is the work.

## Part 4: waiting

None.

## Part 5: turned down

The editor's judgment, with what speaks for each and against it. Rebut it where it is wrong.

An idea below marked (in part) is refused in part. The same number stands in part 7, accepted.

| idea | what it is | why |
|---|---|---|
| console-13 (in part) | A console that is too small or has no font still works | A chain of four terminals that replace each other. For it: one always works. Against it: the text console is there without any of them |

## Part 6: given to another project

| idea | what it is | to whom |
|---|---|---|
| console-6 | tmux is always there, so that work survives a lost connection | implementation. What is good about Zellij is that it shows its keys. The tmux that is shipped can do that too, with the four most important ones in its bottom line |

## Part 7: what the specification has already

| idea | what it is | where |
|---|---|---|
| console-1 | The text console is a complete place to work | [6.5-4], §9. The terminal is a full surface and not a fallback |
| console-2 | kitty as the terminal, and xterm as the reserve | §22.7. Kitty can be offered beside the terminal that each desktop has |
| console-3 | The console has a font and a keyboard for every language | [17.4-3]. The keyboard |
| console-7 | The control center also exists as a text program | §9. The text surface is required and is a full one. What is still missing from it is listed there |
| console-8 | Serial line and remote login are equal to the screen | §18.10. Remote login on the server, with a key |
| console-9 | Hardware, job, and appearance are chosen separately | §8.2, §18.10, §17.6. What a person selects, how it is secured, and what hardware is there are three separate things |
| console-10 | What the console needs is done by services that finish | §0.7, §6.5 |
| console-11 | The speed of the console is measured before limits are set | [14-2]. The time to the login is measured, which is a text login on the server |
| console-12 | Text in a terminal cannot run commands or read the clipboard | [18.10-3]. Somebody at the machine, or on its serial line |
| console-13 | A console that is too small or has no font still works | [2.1-18], [6.5-11] |
| console-2 | kitty as the terminal, and xterm as the reserve | [3-15]. A person can log in from kitty |
| console-3 | The console has a font and a keyboard for every language | [6.5-14], [6.5-11] |
| console-4 | The font and the colors of the console can be chosen, and nothing is said by color alone | [6.5-14], [6.5-16] |
| console-4 | The font and the colors of the console can be chosen, and nothing is said by color alone | [2.1-25]. For every program that this project writes |
| console-4 | The font and the colors of the console can be chosen, and nothing is said by color alone | [6.5-15]. And words that say what to do |
| console-5 | What a terminal can do is found out and not guessed from its name | [9.2-16]. For the report. The other programs of this project use plain text, and asking would only make them wait |
| console-6 | tmux is always there, so that work survives a lost connection | [3-14]. On the server |
| console-8 | Serial line and remote login are equal to the screen | [6.5-12]. The serial line |
| console-8 | Serial line and remote login are equal to the screen | [3-15]. A remote login from every common terminal |
| console-11 | The speed of the console is measured before limits are set | [14-11], [14-12], [14-13] |
| console-12 | Text in a terminal cannot run commands or read the clipboard | [18.4-2], [18.4-3]. Also not change the clipboard, which is the danger that the document names |
| console-14 | A command that explains what is wrong with the console | [9.2-14], [9.2-15]. The report for a request for help also describes the console, and says "unknown" where it does not know |
| console-14 | A command that explains what is wrong with the console | [9.2-16]. Which terminal it was |

### The rules in full

- **[0.9-19]** (checked in part) systemd code MUST NOT be executed: not as PID 1, not as a supervisor, not as a service,
  and not as a library that a running process calls
- **[1-12]** (not met) the way from the first program to the start of the services, the emergency shell, and the whole
  way down MUST work without the dynamic C library. The build MUST list every program on that way, and MUST fail if one
  is dynamic
- **[2.1-18]** (not met) one that runs in a terminal MUST be usable with 80 columns and 24 lines
- **[2.1-25]** (not met) it MUST NOT say anything by color alone. A word, a sign, or a shape says the same, for whoever
  cannot tell the colors apart
- **[3-14]** (not met) the server edition MUST have tmux. What runs in it MUST go on when the connection breaks. At the
  next login the person MUST be told that it still runs, and which command returns to it
- **[3-15]** (not met) a machine that accepts remote logins MUST know the terminals in common use by their names.
  Without its name, a terminal such as kitty or Ghostty cannot show a full-screen program
- **[6.5-4]** (not met) At least one text console login MUST be reachable and visible without any component of the
  graphical session layer. It MUST NOT depend on the display manager, the compositor, the seat manager, or the per-user
  tree. F2 and F5 both need a shell, and a recovery model whose only entry point is the component that failed is not
  one. §18.10 decides whether the console asks for a password.
- **[6.5-11]** (not met) where that font or the keyboard layout cannot be loaded, the console MUST keep the one that it
  had and stay usable
- **[6.5-12]** (not met) the definition MUST be able to name a serial line, for a machine without a screen. The boot
  menu, the kernel's messages, the shell of §16, and a login MUST then appear there too
- **[6.5-14]** (not met) its font MUST have the letters of the chosen language, as far as a font for the console has
  them, and a size that can be read on this screen. A person MUST be able to choose a larger one. The kernel's own font
  lacks letters of French, Polish, Russian, and many other languages
- **[6.5-15]** (not met) before anyone logs in, the console MUST say which system and generation this is, and which
  commands show what failed, go back to the previous generation, and restart the machine. Most people see it only when
  something is broken
- **[6.5-16]** (not met) a person MUST be able to choose colors with high contrast for it, and the choice MUST hold
  after a restart
- **[8.2-1]** (met) an edition MUST be complete without any preset. It includes the desktop, a browser, and the everyday
  programs
- **[9.2-14]** (not met) one command MUST write a report that a person can attach to a request for help: the generation,
  the hardware, the session, the graphics driver, the text console with its font and keyboard layout, the faults, and
  the last lines of the logs that belong to them. What it cannot find out it MUST show as unknown
- **[9.2-15]** (not met) it MUST NOT contain a password, a key, or the contents of a person's files. The person MUST be
  able to read it before it goes anywhere
- **[9.2-16]** (not met) a report that was started in a terminal MUST also name that terminal, its size, its number of
  colors, and whether it shows letters outside ASCII
- **[14-2]** (not met) these figures MUST be measured for each release, on a named machine and by a stated method: the
  time from power-on to the login screen, the time an update takes to become active, and the share of late frames in a
  named game. A release that is worse than the one before MUST say so
- **[14-11]** (not met) these figures MUST be measured in the same way: the time from the login to a usable desktop, the
  memory in use then, how often an idle machine wakes its processor, how many services always run, and the space an
  edition takes on the disk
- **[14-12]** (not met) so MUST these: the time from a failed start of a new generation to a working login, and the
  numbers of services that run as root and of those that accept connections from a network
- **[14-13]** (not met) each figure MUST be measured several times and published with its spread, and every single
  measurement MUST be kept. A figure that is worse than the one for the release before by more than that spread MUST be
  explained in the release notes
- **[17.4-3]** (not met) the chosen keyboard layout MUST hold in the installer, when a disk is unlocked, on the console,
  at the login screen, and in the desktop. A layout that cannot type a password in ASCII is installed second, behind
  `us`
- **[18.3-24]** (not met) before a new revision of the build layer (SixOS and infuse) is used, all of its changes MUST
  be read, also those to code that runs only while a system is built. That code can change every program. The record of
  the update MUST say that it was done
- **[18.4-2]** (not met) a program that this project writes MUST remove control characters from text that it did not
  make, before it shows it in a terminal
- **[18.4-3]** (not met) nothing that a terminal program of an edition shows MAY read or change the clipboard, or start
  a program, unless the person has turned that on. Whoever can change the clipboard can choose what the person pastes
  next
- **[18.10-3]** (not met) a deployment that does not control who can reach the machine MUST be able to refuse the open
  console, and MUST be told what it gives up: the only local way in when no service starts. The refusal is checked on
  the running system, because the service that opens the shell is not in the compiled database (§9)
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

### console.md, chapter 14: Failure/degradation

About console-13. Turned down, whole or in part: console-13. From a proposal, and not checked by this project.

~~~~markdown
# 14. Failure and Degradation State Machine

    preferred graphical terminal

Kitty available + supported | yes v Kitty | fail/unsupported v xterm
(if X11) | fail/unavailable v Linux VT / console | unavailable v SSH /
serial / safe shell

workspace selection Zellij available + profile allows | yes -> Zellij
| no -> tmux | fail -> bare shell Every transition must be testable.
Failure should produce a concise diagnostic in the current interface and
never strand the user without a shell if a shell is otherwise available.

## 14.1 Terminal too small Applications must downgrade layout
complexity at small dimensions. Define thresholds such as: full layout
>= 120x32, standard >= 100x28, compact >= 80x24, emergency list mode
\< 80x24. Exact values are tunable per application but the principle is
mandatory.

## 14.2 Broken font/profile Keep a known-good fallback
font/profile. A failed font load MUST not leave the console unreadable.
The console setup tool should retain the previous configuration until
the new configuration verifies.
~~~~
