# The wider use of Saxum: television, radio, music, and films

`wider-use-media.md`, made on 2027-01-01 from draft 0.14 of the specification.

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
| B21-3 | Controlling a Roku | Its rules have a sentence against programs of others. First step: read them again and ask |
| B21-6 | Speaking to the television, with nothing leaving the house | `whisper-cpp` understands speech on this machine. First step: join it with the sealed assistant ([9.3-11]) |
| B22-5 | One program that records for the house | TVHeadend has no package in nixpkgs, which I looked for on 2026-12-31. First step: package it, and only this one |
| B25-7 | Warnings in other countries | Which of them publish a form to fill is not recorded. First step: a list with the address of each authority and its form |
| B26-4 | A project that still opens in ten years | A check that names missing files and effects. First step: a text file beside one project that lists them |
| B27-5 | Colors that are right | KDE's own display settings load a color profile for a screen. First step: say in the list of [2.1-21] that XFCE cannot |

Not in this form. Only an answer to what stands behind **To remove** helps:

| idea | what it is | the objection |
|---|---|---|
| B21-5 | One search over all services | For it: nobody knows where a film is. Against it: it would have to read pages that forbid it. What is kept: search over one's own films and recordings. **To remove:** Name a source of this data whose terms allow the use |
| B25-6 | Warnings that telephones get | For it: they reach nearly everybody. Against it: a computer has no such receiver. What is kept: the guide says that a telephone does this better ([7.5-9]). **To remove:** Name a receiver that people can buy, and a free program that reads these warnings from it |

## Part 4: waiting

| idea | what it is | for what |
|---|---|---|
| B20-3 | Switching the television on through its cable (HDMI-CEC) | Most graphics cards cannot do it. First step: James buys an adapter, or not |
| B20-6 | KDE's own surface for televisions | Plasma Bigscreen is under development again. First step: try it when its player is finished |
| B20-7 | Very bright pictures (HDR) | When Kodi 22 is out. First step: try it on a real screen |

## Part 5: turned down

The editor's judgment, with what speaks for each and against it. Rebut it where it is wrong.

An idea below marked (first judgment) comes from a proposal later than the catalog that was reviewed before this file,
so no earlier verdict exists to check its reason against.

| idea | what it is | why |
|---|---|---|
| B21-4 (first judgment) | Roku's own system on this machine | For it: people know it. Against it: it is closed and made for its own devices. What is kept: a television that a Roku drives is still a screen |
| B25-8 (first judgment) | An archive of public broadcasts with full text search | For it: much is lost each year. Against it: it needs rights, people, and storage that nobody here has. What is kept: each person's own recordings, in a form that an archive could take |
| B27-7 (first judgment) | NDI | For it: studios use it. Against it: its program library is closed. What is kept: SRT, which does the same and is free |

## Part 6: given to another project

| idea | what it is | to whom |
|---|---|---|
| B26-5 | Effects made for Windows | implementation. `yabridge`, which nixpkgs carries, runs them by its own description. It is an entry in the list and never needed |
| B27-4 | Formats without fees, and which ones cost some | implementation. AV1 and FFV1 for keeping. A page of the guide |

## Part 7: what the specification has already

| idea | what it is | where |
|---|---|---|
| B20-5 | Several people, and guests | [18.2-9], §19.11 |
| B22-3 | A list of receivers that work | [14-30]. The list of machines that were tried |
| B23-5 | Nothing is uploaded | [18.11-1] |
| B26-2 | Short delay, and a fixed rate | §25.6, [14-31] |
| B26-6 | A machine that does not change during a production | [0.8-1]. Nobody has to update |
| B27-3 | Recording the screen on both desktops | [7.1-2] |
| B20-1 | A computer that is used from the couch | [7.4-1], [22.7-20]. A collection with Kodi, and no edition |
| B20-2 | The remote control is lost | [7.4-2] |
| B20-3 | Switching the television on through its cable (HDMI-CEC) | §25.3. The device has a group |
| B20-4 | Nothing is shown first because somebody paid | [22.7-21]. For what this project makes |
| B21-1 | One's own films for the whole house | [22.7-20]. Jellyfin, as a service that a person turns on |
| B21-2 | What quality the services show on Linux | [7.4-4]. Said before somebody buys something |
| B22-1 | Receiving what is broadcast without encryption | §25.3, [7.4-3], [25.3-13] |
| B22-2 | Encrypted channels | [7.4-4]. The guide says which cannot be shown. No way around the protection is offered |
| B22-4 | Watching without the internet | [7.4-3] |
| B23-1 | A power cut costs seconds | [7.4-5] |
| B23-2 | A full disk stops the recording and deletes nothing | [7.4-6] |
| B23-3 | It says why it failed | [7.4-7] |
| B23-4 | Files that any player opens, with a description beside them | [7.4-8] |
| B24-1 | Receiving, with a stick for a few dollars | §25.3, [25.3-13], [22.7-20] |
| B24-2 | Transmitting is something else | [7.5-1], [25.3-14]. Off at every start, and shown while it is on |
| B24-3 | What the law says | [7.5-2] |
| B24-4 | Programs for radio amateurs | [22.7-20] |
| B24-5 | Digital radio | [22.7-20]. `dablin` and `nrsc5` are free. The second may touch a patent, and the entry says so |
| B24-6 | Radio stations over the internet | [22.7-20]. A list as data |
| B25-1 | Station, time, and device beside each recording | [7.4-8] |
| B25-2 | Recording gives no right to pass it on | [7.4-8] |
| B25-3 | Official warnings, also without the internet | [7.5-3], [7.5-6] |
| B25-4 | Old warnings, false ones, and tests | [7.5-4], [7.5-5] |
| B25-5 | Silence is not safety | [7.5-7] |
| B26-1 | A studio as a collection | [22.7-20]. Ardour, Carla, Hydrogen, MuseScore, and effects |
| B26-2 | Short delay, and a fixed rate | [3.7-4], [14-33] |
| B26-3 | Programs that want JACK | [3.7-3] |
| B26-4 | A project that still opens in ten years | [3.4.3-1]. The programs |
| B27-1 | A collection for cutting and recording | [22.7-20]. Kdenlive, OBS Studio, HandBrake, and Blender |
| B27-2 | The recording survives when the network fails | §14. The criterion for streaming |
| B27-6 | DaVinci Resolve | [22.7-9]. From its makers |

### The rules in full

- **[0.8-1]** (not checked) configuration MUST NOT be changed in place
- **[0.9-19]** (checked in part) systemd code MUST NOT be executed: not as PID 1, not as a supervisor, not as a service,
  and not as a library that a running process calls
- **[1-12]** (not met) the way from the first program to the start of the services, the emergency shell, and the whole
  way down MUST work without the dynamic C library. The build MUST list every program on that way, and MUST fail if one
  is dynamic
- **[2.1-21]** (not met) each edition MUST contain this list in a form for programs. It says for each area whether the
  edition has it, and what a person can use instead where it does not. The settings pages MUST agree with it
- **[3.4.3-1]** (not met) the folder MUST name its programs, with their versions fixed in a lock file. Using it MUST NOT
  change the generation or the machine declaration. Fetching its programs needs an account that may use the Nix daemon
  (§18.10). Once they are on the machine, every account MUST be able to use the folder without a privilege and without
  the daemon
- **[3.7-3]** (not met) PipeWire MUST also serve programs that use JACK or PulseAudio, and the servers of those two MUST
  NOT run in an edition
- **[3.7-4]** (not met) for recording music, a person MUST be able to fix the sampling rate and the block size in the
  settings, to see the delay that follows from them, and to go back
- **[7.1-2]** (not met) Every desktop edition MUST install both. A portal backend can arrive as another package's
  dependency while nothing brings the frontend. That state reports no error. KDE's own capture interface is no
  substitute, because it does not exist outside Plasma. Where several portal backends are installed, the edition's
  portal configuration MUST name the one that serves ScreenCast. Without that, capture fails and does not say why.
- **[7.4-1]** (not met) everything that the collection offers MUST be usable with arrows, one key to choose, and one to
  go back. Nearly every remote control has these
- **[7.4-2]** (not met) a person whose remote control is lost or empty MUST be able to go on with a keyboard, or with a
  telephone on the same network that was paired by a number on the screen
- **[7.4-3]** (not met) live television MUST work without the internet, also when no list of programs can be loaded
- **[7.4-4]** (not met) the user guide MUST say, with the date on which it was checked, which film services show how
  good a picture on Linux, and which broadcasts are encrypted so that no computer can show them. A person needs to know
  that before buying a receiver
- **[7.4-5]** (not met) a power cut MUST NOT cost more than the last ten seconds of a recording. The rest MUST play
- **[7.4-6]** (not met) a recording MUST stop before the space that is declared as a reserve is used up. It MUST NOT
  delete another recording to make room, unless a person allowed that for the other one
- **[7.4-7]** (not met) a recording that did not begin or that stopped early MUST say why, in the place where the person
  looks for it: the disk, the receiver, the signal, or two programs at one time
- **[7.4-8]** (not met) a recording MUST play in an ordinary player, without the program that made it. A text file
  beside it MUST say the station, the region, the time with its zone, and the device. It MUST also say that recording
  something gives no right to pass it on
- **[7.5-1]** (not met) a radio that can transmit on a frequency that a person or a program chooses MUST have its
  transmitter off after each start of the machine. A person turns it on, and the desktop MUST show the frequency and the
  device for as long as it is on. Wi-Fi, Bluetooth, and a modem for mobile networks are not meant
- **[7.5-2]** (not met) the user guide MUST say that transmitting needs a license in most countries, and where to ask
- **[7.5-3]** (not met) a warning MUST come from a source that the authority itself names. A social network is no such
  source
- **[7.5-4]** (not met) each warning MUST show who sent it, for which area, when, until when, and whether it is a test.
  One that has ended MUST NOT be shown as current, and one that was shown MUST NOT appear again unless it has changed
- **[7.5-5]** (not met) a warning for the area that the person chose, if it is no test, MUST be sent with the highest
  urgency that the desktop's interface for notices has. It MUST appear over a film or a game, and while notices are held
  back ([2.1-24], [7.1-3]). A test MUST wait
- **[7.5-6]** (not met) where a radio receiver is connected, warnings MUST work without the internet
- **[7.5-7]** (not met) the program MUST show when it last heard from each source, and MUST say when one has been silent
  for longer than usual. An empty list would otherwise look like safety
- **[7.5-9]** (not met) where it is turned on it MUST say that it does not replace a siren, a telephone, or a radio with
  a battery, since this machine can be off
- **[8.2-1]** (met) an edition MUST be complete without any preset. It includes the desktop, a browser, and the everyday
  programs
- **[8.2-9]** (not met) a preset MUST be one of the collections of the store (§22.7), so that the installer and the
  store show the same programs
- **[9.3-11]** (not met) a person MUST be able to start an assistant sealed. It and the model that computes for it
  (§3.6) then have no network, and MUST reach other programs only through this interface
- **[14-30]** (not met) the project MUST publish a list of the machines on which the system was tried: the model, the
  version of its firmware, and the release. For the start, Secure Boot, the security chip, graphics, network, sound, and
  sleep it says whether each worked, failed, or was not tried. The reports of [9.2-14] and [18.10-30] name the machine
  and its firmware, so that others can add theirs. What worked, a person adds
- **[14-31]** (not met) the longest time that a program which plays sound waits for the processor while all of them are
  busy MUST be measured in the same way
- **[14-33]** (not met) it MUST also be measured with a program that records sixteen tracks in blocks of 256 samples.
  Playing hides a delay that a musician hears
- **[18.2-9]** (met) a home directory MUST NOT be readable by another ordinary account
- **[18.3-24]** (not met) before a new revision of the build layer (SixOS and infuse) is used, all of its changes MUST
  be read, also those to code that runs only while a system is built. That code can change every program. The record of
  the update MUST say that it was done
- **[18.10-46]** (not met) a bootloader that starts unchecked files as long as no hash of its configuration is stored
  MUST NOT be signed without that hash. Limine up to 12.11.3 is one. Its configuration is then the same for every
  generation and names fixed places on the boot filesystem
- **[18.11-1]** (not met) a machine MUST NOT send a report about itself, the people who use it, or what they do, unless
  a person switched that on after being told what is sent and to whom. A request for the time or for a package is not
  such a report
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
- **[22.7-9]** (not met) the page of a program MUST say its kind in plain words before anything else
- **[22.7-20]** (not met) a collection MUST be a file in the project's repository, with one line for each entry. The
  line has one honest sentence that says why it is there, and the date on which somebody looked at it
- **[22.7-21]** (not met) a collection MUST NOT be sorted by who paid, and MUST NOT show a score
- **[25.3-13]** (not met) a receiver for television or radio MUST NOT be in the group `video`. Whoever may listen to the
  radio would otherwise see the room
- **[25.3-14]** (not met) an account MUST NOT be in `radio-tx` or `actuator` before an administrator has added it

### Ideas of other files that are named here

- **B06-5**, in `wider-use-learning.md`: A mark for quality
- **B11-1**, in `wider-use-learning.md`: LTI, OneRoster, Common Cartridge, and four others
- **B31-2**, in `wider-use-working.md`: An edition for routers
- **B34-6**, in `wider-use-working.md`: A promise of time for repairs
- **B39-3**, in `wider-use-working.md`: Points and a winner

## Part 8: the original chapters behind the ideas of parts 3 and 5

Written by other AI systems between August and December 2026. Nobody has checked every claim in them. Some have orders
to coding agents. They are quoted here and are not meant for you. Where one named an AI tool, it says "the agent" or
"the coding agent" here.

### 21-streaming-services.md

About B21-3, B21-4, B21-5, B21-6. Turned down, whole or in part: B21-4. From a proposal, and not checked by this
project.

~~~~markdown
## 1. Mandate

Clarify how Saxum integrates with streaming services and media devices, distinguishing native application support from external control of a separate device.

## 2. Scope context and boundaries

Prior discussion explicitly compared Roku Linux integration with Roku ECP external control and considered Kodi and Jellyfin. The agent must preserve this distinction: controlling an external Roku is not equivalent to running Roku’s proprietary platform or services natively on Saxum.

## 3. Investigation and research tasks

- Research current Roku ECP behavior, device discovery, authentication/security model, supported commands, limitations, and official documentation.
- Compare native Linux applications, web clients, casting protocols, HDMI input, external device control, Kodi, Jellyfin, and other media-server clients.
- Assess service DRM, certification, Widevine/PlayReady constraints, HDCP, resolution/HDR limits, and whether browser/app routes are officially supported.
- Define discovery and pairing UX for external devices, including explicit consent and household network security.
- Determine where a universal media library can aggregate metadata without violating service terms or scraping protected endpoints.
- Document what cannot be supported because of proprietary app, DRM, or hardware restrictions.

## 4. Candidate requirements and design constraints

The following are requirements or design constraints to validate and refine against repository evidence and the project’s governing decisions:

- Never claim that Roku OS can be installed or run natively on generic Linux hardware unless verified by authoritative evidence.
- Treat ECP as a remote-control integration with only documented capabilities.
- Do not bypass DRM, geoblocking, access controls, or subscription requirements.
- Keep Jellyfin/Kodi local-library support distinct from commercial streaming service support.
- Provide a graceful fallback when vendors change protocols or disable control.
~~~~

### 22-television-reception.md

About B22-5. From a proposal, and not checked by this project.

~~~~markdown
## 1. Mandate

Specify how Saxum can receive and present digital television through supported tuner hardware and standards, with clear regional and hardware boundaries.

## 2. Scope context and boundaries

The discussion included digital television as part of a broader TV/radio ecosystem. Reception standards and regulatory requirements vary by region; the design should not assume one tuner, broadcast format, or country.

## 3. Investigation and research tasks

- Identify relevant terrestrial, cable, and satellite standards by deployment region and verify current tuner support.
- Evaluate USB, PCIe, network tuners, driver support, firmware, signal diagnostics, and multi-tuner operation.
- Map channel scan, guide metadata, conditional access, encryption, subtitle/audio tracks, and regional numbering requirements.
- Determine backend/frontend responsibilities and integration choices with existing TV software.
- Consider antenna placement, signal quality, and user-facing diagnostic workflows.
- Define privacy implications of channel history and metadata services.

## 4. Candidate requirements and design constraints

The following are requirements or design constraints to validate and refine against repository evidence and the project’s governing decisions:

- Use supported hardware and documented interfaces; no circumvention of conditional access.
- Separate broadcast signal reception from internet guide enrichment.
- Preserve recordings and metadata independently of tuner replacement.
- Make regional support explicit and avoid presenting unverified standards as supported.
~~~~

### 25-broadcast-archives.md

About B25-6, B25-7, B25-8. Turned down, whole or in part: B25-8. From a proposal, and not checked by this project.

~~~~markdown
## 1. Mandate

Preserve broadcast content and metadata as cultural records while supporting resilient access to trusted emergency information.

## 2. Scope context and boundaries

The prior topic combined broadcast preservation and emergency broadcasting. These functions have different trust, safety, licensing, and availability needs and should be designed as related but distinct services.

## 3. Investigation and research tasks

- Define preservation capture targets: public radio/TV, local broadcasts, public meetings, educational programming, news, and other authorized material.
- Research source rights, recording permissions, retransmission restrictions, archive access, and deposit agreements.
- Specify capture metadata: station, channel/frequency, region, time source, timezone, program metadata, signal quality, device, codec, and provenance.
- Design fixity, redundancy, indexing, transcript/caption preservation, and long-term format migration.
- Map emergency alert standards and official alert sources by region; verify current authorities and required behavior.
- Define failure modes: internet outage, power loss, corrupted receiver, stale alert, false alert, and conflicting sources.

## 4. Candidate requirements and design constraints

The following are requirements or design constraints to validate and refine against repository evidence and the project’s governing decisions:

- Emergency alerts must prioritize official, authenticated sources and avoid unverified crowdsourced claims.
- Preservation capture does not imply redistribution rights.
- Clearly distinguish live alert, archived broadcast, commentary, and user-generated information.
- Emergency mode must be resilient, accessible, low-bandwidth, and not dependent solely on cloud services.
- Record time and source provenance; disclose uncertainty and stale information.
~~~~

### 26-music.md

About B26-4. From a proposal, and not checked by this project.

~~~~markdown
## 1. Mandate

Define a robust music workstation and audio-production profile supporting composition, recording, editing, mixing, mastering, MIDI, and preservation.

## 2. Scope context and boundaries

Music creation was included in the prior topic inventory. The brief is to define a reliable toolchain and workflow, not to prescribe one DAW or claim that every plugin/hardware device is supported.

## 3. Investigation and research tasks

- Map workflows for musicians, composers, sound designers, educators, podcasters, and archival transfers.
- Evaluate audio servers, low-latency kernels/configurations, MIDI, JACK/PipeWire interoperability, ALSA, plugin standards, and hardware interfaces.
- Define plugin and sample-library licensing, formats, version pinning, and backup needs.
- Assess latency, xruns, clocking, synchronization, multi-interface setups, and real-time scheduling.
- Plan project portability and long-term preservation of stems, MIDI, notation, presets, automation, and plugin dependencies.
- Consider accessibility, control surfaces, assistive technology, and no-network studio use.

## 4. Candidate requirements and design constraints

The following are requirements or design constraints to validate and refine against repository evidence and the project’s governing decisions:

- Real-time audio requirements must be measured, not assumed from desktop benchmarks.
- A project should declare plugin/sample dependencies and expose missing or proprietary dependencies.
- Preserve source material and stems; do not make archival projects dependent on a single commercial plugin.
- Provide safe plugin isolation and recovery from unstable third-party components.
- Support offline operation and predictable update freezes for active projects.
~~~~

### 27-video.md

About B27-5, B27-7. Turned down, whole or in part: B27-7. From a proposal, and not checked by this project.

~~~~markdown
## 1. Mandate

Specify a repeatable video and live-production environment for editing, compositing, encoding, streaming, and archival delivery.

## 2. Scope context and boundaries

The topic inventory includes video/streaming production. The platform must account for heterogeneous codecs, GPU acceleration, capture hardware, color management, live audio/video synchronization, and destination-specific formats.

## 3. Investigation and research tasks

- Map workflows: ingest, edit, color, effects, audio post, subtitles, live switching, capture, encoding, publishing, and archival master creation.
- Evaluate codec/container support, hardware acceleration, GPU driver constraints, color spaces, HDR, proxies, and media cache management.
- Define project manifests for source media, fonts, LUTs, plugins, timelines, effects, and export settings.
- Assess capture cards, cameras, microphones, switchers, NDI-like network media, and synchronization.
- Plan live-stream resilience: dropped frames, network loss, encoder restart, scene recovery, and recording backup.
- Determine destination platform requirements from authoritative current documentation.

## 4. Candidate requirements and design constraints

The following are requirements or design constraints to validate and refine against repository evidence and the project’s governing decisions:

- Preserve camera originals and create derivatives separately.
- Never represent a low-bitrate streaming copy as an archival master.
- Make codec patents/licensing and proprietary plugin needs visible.
- Separate local recording from network streaming; network failure should not destroy source capture.
- Color and audio monitoring assumptions must be documented.
~~~~
