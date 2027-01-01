# Games and their preservation

`games.md`, made on 2027-01-01 from draft 0.14 of the specification.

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

Games that may be passed on, how each is checked, how they are kept for later, and a list of 415 entries.

**Decided for this subject:**

- Five kinds of entry tell a person what they get: from a complete game to a link ([22.7-9]).
- A game is offered with the evidence for its license ([22.7-10]). There is no panel of people who sign each game, so a
  program checks what a program can, and the evidence is public.
- The list that counts is `games.tsv`, which comes with this file. It was joined from two lists. `games-README.md`
  explains it.

**What the editor thinks:**

- **Proof of the license for each game is the heart of this**, and the part that I would defend longest. A free program
  with pictures of unknown origin is not a free game.
- **I turned down points for quality** (G-13). I am less sure about this one: a list of 415 entries without any order
  helps nobody choose. One honest sentence is better than a number, but a sentence cannot sort a list. A way of sorting
  that nobody has to invent would change my mind.
- **I turned down the formats of archives** (G-14), because Nix records digest and origin. Nix does not say who may
  still read the data in thirty years. Somebody who knows archives may see a loss that I do not.
- **Doubt about the whole:** the list is large, and I have seen no record of a game that went through all the checks.
  One finished game would teach more than a hundred further entries.

## Part 2: questions of the project

- **Licenses that rest on a hint.** In `games.tsv`, take the entries of the kind COMPLETE whose `license_data` names
  Debian and no other license. There are 45 of those, counted from `games.tsv` on 2026-12-31. For each: the sentence
  that covers pictures, sounds, and levels, the address of the file, and the day. Known: the entry names Debian's free
  part and no more. Ten of the 45 are a good answer, and say which ten you took.
- **Fields that nobody has tried.** Take the entries with FLAGSHIP or CATALOG where `players` or `input` has a `?` or
  "verify". Start the game, or read its handbook or source, and say how many people can play on one screen and with
  what. Known: SuperTux has a local mode for several players since 0.7.0. For how many is not known.
- **Two people on one sofa.** Which of these work with two game controllers and no keyboard, from the start of the game
  to the next round: SuperTuxKart, SuperTux, C-Dogs SDL, Blobby Volley 2, Jump 'n Bump, Hedgewars, Frozen Bubble? Known:
  the list has more than forty entries for one screen, and `input` does not say whether the menus need a mouse.
- **Small children who cannot read.** For GCompris, KTuberling, Gamine, Tux Paint, Blinken, and KLettres: can a child of
  three start it, play, and not leave it by accident, without reading a word? In which languages does it speak? What is
  missing between the ages of two and five?
- **People who cannot see.** Play one hour with the screen reader Orca on any Linux: NetHack with the settings of its
  own guidebook, a text adventure in Frotz, and one more from the list. Write down where it stops. Known: NetHack's
  guidebook has a part for blind players, and Frotz can be built so that it prints line by line. Which other game was
  made for the ear, has a free license for its sounds too, and runs on Linux? Known: SoundRTS is no answer yet, because
  its README says that the license of everything but the program "is unclear at the moment".
- **People who use one hand, or one button.** Which entries can be played with a mouse alone, with one hand on the
  keyboard, or with one button, and do any need a quick reaction or a key held down? Known: 24 of the entries with
  CATALOG name only the mouse, Pax Britannica needs one button for each player, and Tux Paint has settings for this.

`games-README.md` also describes three other lists. They are not part of this hand-out.

Send corrections in the form that `games-README.md` describes: one row for each changed field, and a whole line only for
a new game.

## Part 3: open ideas

Good, and work on them helps now:

| idea | what it is | what is missing |
|---|---|---|
| G-7 | Mods run boxed | No game is confined here yet, because Flatpak is not built (§18.4 says that no application is confined). First step, on any Linux with Flatpak: one game with mods that are programs. Write down which files and which network a mod can reach, and what stops working when both are taken away |
| G-22 | What a game asks of a body: sight, hearing, hands, speed | No rule asks about play with one hand, words for sounds, meaning by color alone, or flashing pictures. First step: answer these four for ten entries, each by playing |

## Part 4: waiting

| idea | what it is | for what |
|---|---|---|
| G-23 | Letters to owners of old games | James decides. After the first release |

## Part 5: turned down

The editor's judgment, with what speaks for each and against it. Rebut it where it is wrong.

An idea below marked (first judgment) comes from a proposal later than the catalog that was reviewed before this file,
so no earlier verdict exists to check its reason against.

| idea | what it is | why |
|---|---|---|
| G-12 (first judgment) | A lawyer, an engineer, an archivist, and a tester sign each game | For it: four pairs of eyes. Against it: nobody has these four people, so nothing would ever ship. What is kept: the evidence is public with each game, a program checks what it can, and James releases |
| G-13 (first judgment) | A number from 0 to 5 for quality | For it: weak games stay out. Against it: a number says more than anybody knows. What is kept: one honest sentence by somebody who played it |
| G-14 (first judgment) | Formats of large archives (OCFL, PREMIS) | For it: libraries know them. Against it: Nix has the digest and the origin of every source already. What is kept: a second copy in another place, and a test that builds from it |
| G-15 (first judgment) | A folder of our own for all saved games | For it: one place to save. Against it: games look where their makers chose, and saved games could not move to another system. What is kept: [22.7-19] |
| G-17 (first judgment) | A number for each game that never changes | For it: names change. Against it: the name of the package does this already. What is kept: the old name stays as an entry that points on |

## Part 6: given to another project

| idea | what it is | to whom |
|---|---|---|
| G-10 | One whole game first | implementation. OpenTTD with OpenGFX, from the source to its page |
| G-19 | The list of 359 games | implementation. Joined with ours to 415. The two were compared, and where they disagreed the source decided |

## Part 7: what the specification has already

| idea | what it is | where |
|---|---|---|
| G-1 | Four sentences on the page of a game | [22.7-9]. Five kinds |
| G-2 | "Ready to play" is a test | [22.7-13] |
| G-3 | A game never loads a needed part at its first start | [22.7-12] |
| G-4 | What is left when the server is gone | [22.7-14] |
| G-5 | Game Night | [7.3-1], [7.3-2], [7.3-3], [7.3-4], [7.3-5], [7.3-6], [7.3-7] |
| G-6 | A record for each part, with its proof | [22.7-10]. A part without proof is replaced or left out, or the game is not offered as complete |
| G-7 | Mods run boxed | [18.4-6]. Off at first |
| G-8 | Checks for streaming a game | §14. The criterion for streaming |
| G-9 | Taking a game back | [22.7-15] |
| G-11 | Shelves for terminal games and for board games | [22.7-20], [22.7-24]. The rule. The files are still to be chosen from the list |
| G-16 | Nineteen profiles | [22.7-20]. As shelves of the store |
| G-18 | Data from shops and discs the person owns | [22.7-16], [22.7-17], [22.7-18] |
| G-20 | How many people, which controllers, which keys, which languages | [22.7-31], [22.7-34]. What nobody has tried is marked as not known |
| G-21 | For which age, how much reading, advertising, purchases, and strangers | [22.7-23] |
| G-22 | What a game asks of a body: sight, hearing, hands, speed | [22.7-24], [22.7-31]. A screen reader, keys that can be changed, and the size of text |

### The rules in full

- **[0.9-19]** (checked in part) systemd code MUST NOT be executed: not as PID 1, not as a supervisor, not as a service,
  and not as a library that a running process calls
- **[1-12]** (not met) the way from the first program to the start of the services, the emergency shell, and the whole
  way down MUST work without the dynamic C library. The build MUST list every program on that way, and MUST fail if one
  is dynamic
- **[7.3-1]** (not met) where a game has a server program, it MUST be a LATENT service (§0.7) that comes with the
  package of the game, with an account of its own and without privileges. Starting it is then an ordinary action of §9
- **[7.3-2]** (not met) while others can join, a game MUST be reachable from the local network and from no other, and it
  MUST NOT be reachable any more when the game or its server has stopped. The system MUST NOT ask a router to open a
  port by itself
- **[7.3-3]** (not met) the desktop MUST show the address that the others need, and how to join
- **[7.3-4]** (not met) a game that the store recommends for this MUST have been played by two machines on a network
  without the internet and without an account
- **[7.3-5]** (not met) where the game of the host is the server, as in most games that are played at home, [7.3-2] and
  [7.3-3] MUST hold for the program that the host started, for as long as others can join. It needs no service
- **[7.3-6]** (not met) the desktop MUST have one place where a person picks a game, starts it for the others, sees the
  address, and ends it. A keyboard alone MUST be enough to use it, and so MUST one game controller. Where the game tells
  who has joined, that place shows it
- **[7.3-7]** (not met) where a game announces itself on the network, the desktop MUST say so before the game is opened
  for others
- **[8.2-1]** (met) an edition MUST be complete without any preset. It includes the desktop, a browser, and the everyday
  programs
- **[18.3-24]** (not met) before a new revision of the build layer (SixOS and infuse) is used, all of its changes MUST
  be read, also those to code that runs only while a system is built. That code can change every program. The record of
  the update MUST say that it was done
- **[18.4-6]** (not met) where a game or another program can load additions from strangers that contain programs, the
  store MUST offer it with these switched off, and MUST say that such an addition can do whatever the program can do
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
- **[22.7-9]** (not met) the page of a program MUST say its kind in plain words before anything else
- **[22.7-10]** (not met) the catalog MUST have the license of the program, and of each part that has another one, such
  as pictures, music, or text. For each it MUST say where the license was read and when. A part without proof MUST be
  replaced or left out, or the program is not offered as complete
- **[22.7-12]** (not met) the machine MUST fetch such a file while it installs the program, and MUST compare it with a
  recorded digest. When its makers have changed it, the store MUST say so and stop. A program that this project packages
  MUST NOT fetch a part that it needs at its first start. Where a program of other makers does that and cannot be
  changed, as with a client that updates itself (§7.1), the page MUST say so, and how much it fetches
- **[22.7-13]** (not met) a game MUST NOT be called complete before a new account on a machine without a network has
  started it and played a round, in the session that the edition starts by itself. The page MUST name the release on
  which that was done. Where the game needs another session, the page MUST say which. A game of another kind MUST have
  been tried in the same way after its files were fetched or brought
- **[22.7-14]** (not met) the page MUST say whether a program needs an account somewhere, also one that it asks for by
  itself, and whether a person's progress is kept only there. It MUST say what is left when the servers of its makers
  are gone: playing alone, on one screen, on a local network, or with a server of one's own
- **[22.7-15]** (not met) it MUST be possible to take an entry back without a new release. Whoever has the program MUST
  be told why, and their saved files stay
- **[22.7-16]** (not met) the store MUST say which version of the game is needed. It MUST compare the files with known
  digests, and MUST say what is missing. A file that it does not know MUST be named, and the person MAY go on
- **[22.7-17]** (not met) the files that the person brought MUST NOT be changed. A translation or another change goes
  beside them
- **[22.7-18]** (not met) the program that takes the files in MUST NOT ask for a password of a shop, and MUST NOT copy
  them to another place than the one that the person chose
- **[22.7-19]** (not met) the page MUST say where a program keeps saved games, as far as that is known. Removing the
  program MUST NOT delete them, and the backup (§27.13) MUST find them. Where it is known that a new release cannot read
  the old ones, the person MUST be told before the update
- **[22.7-20]** (not met) a collection MUST be a file in the project's repository, with one line for each entry. The
  line has one honest sentence that says why it is there, and the date on which somebody looked at it
- **[22.7-23]** (not met) the page MUST say whether a program shows advertising, sells something, reports what a person
  does, or lets strangers talk to them. Where an entry is offered for children, by a collection or by its own words, the
  page MUST also say for which age it is made and how much a child has to read. It MUST name who says so: a rating body,
  the makers, or the person who chose the entry
- **[22.7-24]** (not met) the page MUST say whether a program runs in a plain terminal, and, as a separate fact, whether
  it can be used with a screen reader. A terminal game that paints its screen anew at each step can be unreadable for
  one. Each of the two MUST have been tried: in a terminal of 80 columns and 24 lines, and with the screen reader on
- **[22.7-31]** (not met) the page of a game MUST say how many people can play on one screen and on a local network,
  which controllers it takes, whether its keys and the size of its text can be changed, and in which languages its text
  and its voices are. What nobody has tried MUST be marked as not known
- **[22.7-34]** (not met) a person MUST be able to search the entries by name, kind, number of players, controller, and
  language, and by whether a network or an account is needed. This MUST work without a network

## Part 8: the original chapters behind the ideas of parts 3 and 5

Written by other AI systems between August and December 2026. Nobody has checked every claim in them. Some have orders
to coding agents. They are quoted here and are not meant for you. Where one named an AI tool, it says "the agent" or
"the coding agent" here.

### founding-specification.md, chapter 3: Distribution classes and admission gates

About G-12. Turned down, whole or in part: G-12. From a proposal, and not checked by this project.

~~~~markdown
# 3. Distribution classes and admission gates

## 3.1 Catalog classification

Use these workflow classes:

- **FLAGSHIP CANDIDATE:** Strong enough to justify a full package audit. Not approved.
- **DISCOVERY LEAD:** Worth researching; facts, rights or technical maturity may be unknown.
- **RIGHTS REVIEW:** License/permission/asset ownership is uncertain, restrictive or conflicting.
- **EXTRAS / BYOD:** Useful engine, port or framework but original proprietary data or other user-owned content is required.
- **PLATFORM / CONTENT REVIEW:** A content platform or framework; each included title/content pack needs individual evaluation.
- **PRESERVATION ONLY:** Preserve records and lawful artifacts, but no current full-game distribution plan.
- **COMMERCIAL REFERENCE:** Commercial title/franchise or externally distributed product documented for historical context.
- **REJECT:** Not worthwhile, legally incompatible, unsafe, abandoned beyond reasonable maintenance, or technically not suitable.

A candidate may change classification as evidence is gathered. Classification is not the same field as legal status or quality.

## 3.2 Mandatory flagship admission gates

All gates are conjunctive. There is no weighted score that can compensate for missing rights or missing game data.

**Gate 1 — Rights:** The exact release package has a documented legal basis for Saxum to distribute it. Code and each required asset/content component are covered.

**Gate 2 — Completeness:** All required game content is present in the installed Nix closure. No original commercial files, user-supplied data, proprietary launcher or post-install content download is required.

**Gate 3 — Operation:** Offline single-player or LAN/self-hosted multiplayer works as applicable, without dependence on outside services.

**Gate 4 — Native integration:** Saxum has a maintainable Linux build or a well-understood native runtime package. Wayland/XWayland, audio, graphics and controls are tested.

**Gate 5 — Security:** Build provenance, dependency review, unprivileged runtime and server exposure have been reviewed. Mods/plugins are separately classified as executable content.

**Gate 6 — Quality:** A curator and tester have verified that the game deserves the proposed experience tier. A historically important preservation item may still be offered in the preservation shelf without being marketed as a showcase game.

**Gate 7 — Human sign-off:** A designated legal/licensing reviewer and senior engineering maintainer sign off the exact package and release manifest. QA and preservation review are recorded as well.

No record in this research snapshot passes all gates. `approved_for_distribution` is `false` for every record.

## 3.3 What does not qualify as proof

None of the following is sufficient by itself:

- The title is old or “abandonware.”
- The executable can be downloaded for free.
- A third-party archive hosts it.
- A source repository has a GPL/MIT license while the assets are unlicensed.
- A game is called open source by a community page.
- A mod has a standalone installer.
- An engine supports the original game.
- A game is available on Flathub, Steam, itch.io or SourceForge.
- The maintainer assumes that assets are covered by the engine license.

---
~~~~

### founding-specification.md, chapter 12: Preservation architecture

About G-14. Turned down, whole or in part: G-14. From a proposal, and not checked by this project.

~~~~markdown
# 12. Preservation architecture

The preservation repository must preserve the evidence and artifacts needed to reconstruct a known release, not merely a moving Git branch.

## 12.1 Preserve these object types where legally possible

- Upstream source archive and/or VCS snapshot.
- Release binary and checksum.
- Game data archive.
- Engine/runtime source.
- Data/content repository snapshots.
- Patch series and build instructions.
- Dependency manifest and SBOM.
- License texts and copyright notices.
- Rights/permission dossier.
- Manuals, maps, artwork and screenshots (only if licensed).
- Save format documentation and sample saves where lawful.
- Dedicated server source and data.
- Configuration defaults and port/protocol information.
- Original release metadata and developer/publisher history.
- Build provenance and test results.

## 12.2 Archival storage and metadata

Investigate OCFL as an application-independent versioned storage layout and PREMIS as a preservation metadata model (Objects, Events, Rights, Agents). [R87–R88]

Each preserved object should have:

- Persistent identifier.
- Original title and alternate titles.
- Version/release date.
- Origin/source URL.
- Acquisition date and method.
- SHA-256 or stronger integrity checksum.
- File manifest.
- Rights statement and evidence.
- Preservation actions/events.
- Format identification.
- Relationships to source, engine, content, mod and replacement.
- Current accessibility status.

Do not mirror material where permission is absent. A preservation record with an official link, checksum, metadata and rights status is valuable even when Saxum cannot host the bytes.

## 12.3 Source and binary preservation

Keep original artifacts immutable. Modernized source trees and patches should be stored as new versions with clear lineage. Do not rewrite a historical original in place. Link the modern package derivation to the archived original, patch set and resulting build.

## 12.4 Save and world preservation

Document save compatibility for updates, platform changes and engine forks. Before major upgrades, optionally back up worlds/server databases. Provide migration tooling and downgrade notes. A preserved multiplayer game includes more than the client: maps, world data, protocol documentation and server operation matter.

---
~~~~

### founding-specification.md, chapter 13: Quality scoring and curation

About G-13. Turned down, whole or in part: G-13. From a proposal, and not checked by this project.

~~~~markdown
# 13. Quality scoring and curation

## 13.1 Quality dimensions

Use a 0–5 rubric, with evidence and written notes:

1. Gameplay/use quality and depth.
2. Historical significance and cultural value.
3. Technical quality/stability.
4. Content completeness.
5. Linux integration and runtime quality.
6. Accessibility and input flexibility.
7. Multiplayer quality (where relevant).
8. Maintainability/upstream health.
9. Documentation and user support.
10. Performance and hardware accessibility.

Do not calculate a final average until legal and completeness gates pass.

## 13.2 Non-compensatory gates

A title cannot become a flagship because it has high gameplay scores if its data license is unknown or its package is incomplete.

Minimum requirements for Showcase:

- All legal and complete-content gates passed.
- Offline or LAN/self-host test passed.
- Native Linux run verified on supported Saxum environment.
- Security review complete.
- No unresolved critical defects.
- Average quality score at least 4.0/5, with no core dimension below 3, unless a documented historical-preservation exception is approved.
- Named maintainer or maintainership plan.

Curated tier may use a lower threshold, but must still pass rights, content and technical gates. Preservation tier may intentionally contain obsolete/limited software and must be labeled accordingly.

## 13.3 Preservation priority is separate

- **P5 Critical:** Immediate loss risk; no reliable source/asset access or dependent infrastructure is failing.
- **P4 High:** Access or compatibility is deteriorating; project at risk of becoming practically unplayable.
- **P3 Moderate:** Still obtainable, but weakly documented, poorly packaged or technically fragile.
- **P2 Low:** Relatively available and working, but still historically valuable.
- **P1 Already preserved:** Actively maintained and easily obtainable with stable Linux support.

Preservation priority is not a quality rating or permission to distribute. A P5 title can be Rights Review or Preservation Only.

---
~~~~

### founding-specification.md, chapter 15: Security and software supply chain

About G-7. From a proposal, and not checked by this project.

~~~~markdown
# 15. Security and software supply chain

Game packages are ordinary untrusted application code. Server components and user-generated mods increase risk.

Requirements:

- No privilege escalation or root execution for game clients.
- Service isolation for servers.
- Review upstream security advisories and dependency vulnerabilities.
- Pin and hash source artifacts.
- Preserve build provenance and package SBOMs.
- Verify signatures where upstream provides them.
- Avoid bundling abandoned vulnerable libraries without a documented risk/patch plan.
- Treat scripts/mods/plugins as code; no automatic execution from a downloaded content pack.
- Keep game saves and custom content separate from immutable binaries.
- Use network sandboxing for security-training games and questionable legacy clients when practical.
- Document network ports and telemetry behavior.
- Make analytics/telemetry opt-in or disable it when feasible.
- Do not embed account credentials or tokens in Nix store paths.

For emulators, no copyrighted firmware/ROM images may be included without an explicit rights basis. A lawful emulator package is not a license for the emulated software.

---
~~~~

### founding-specification.md, chapter 25: Legal and package-promotion state machine

About G-12. Turned down, whole or in part: G-12. From a proposal, and not checked by this project.

~~~~markdown
# 25. Legal and package-promotion state machine

The catalog classification is not approval. Implement an explicit release workflow:

```text
DISCOVERED
  -> SOURCE_IDENTIFIED
  -> EXACT_RELEASE_PINNED
  -> COMPONENT_MANIFEST_COMPLETE
  -> RIGHTS_REVIEWED
  -> CONTENT_CLOSURE_TESTED
  -> BUILD_AND_RUNTIME_TESTED
  -> SECURITY_REVIEWED
  -> QUALITY_CURATED
  -> HUMAN_APPROVED
  -> RELEASED
```

Any state may move to `BLOCKED`, `RIGHTS_REJECTED`, `TECHNICALLY_UNSUPPORTED` or `PRESERVATION_ONLY`. A new upstream release, new asset, changed license, changed distribution scope, modified binary, new mod pack or new service dependency invalidates the relevant downstream approvals and triggers review.

## 25.1 Evidence rules

- Store the exact URL, title, publisher/owner, retrieval date, relevant section/file path and the claim supported.
- Distinguish primary evidence from secondary discovery references.
- Retain local copies of license/permission documents when lawful and compute hashes.
- Rights-holder permissions must identify the work, assets, territories, media, distribution methods, commercial use, modification, sublicensing and duration/termination terms.
- “Freeware”, “free download”, “source available”, “open source engine”, “fan made” and “abandonware” are not sufficient legal conclusions.
- A complete engine package is not a complete game if it downloads mandatory content on first launch.
- A total conversion is not a legal safe harbor from underlying franchise trademarks or copied third-party assets.

## 25.2 Commercial compatibility and license exceptions

For each package, record whether the exact license permits Saxum's intended modes: free download, mirrored binaries, institutional image deployment, commercial distribution/resale, hosted repositories, modifications and derivative assets. Noncommercial and NoDerivatives terms need explicit handling. Do not silently relicense a project or use a “community consensus” as a substitute for permission.
~~~~

### founding-specification.md, chapter 26: Digital preservation and archival engineering

About G-14. Turned down, whole or in part: G-14. From a proposal, and not checked by this project.

~~~~markdown
# 26. Digital preservation and archival engineering

## 26.1 Object model

Treat a game as a linked preservation collection rather than one ZIP:

- Intellectual entity: the game/work and its historical identity.
- Representations: platform/release variants, language editions and data formats.
- Files/bitstreams: source, binaries, content, media, manuals and save examples.
- Rights statements: copyright owners, licenses, permissions and restrictions.
- Events: acquisition, fixity check, migration, repair, build, testing and release.
- Agents: developer, publisher, maintainer, reviewer and preservation service.
- Derivatives: Nix package, compatibility wrapper, port, reimplementation or conversion.

Map metadata to PREMIS where useful; use OCFL as a candidate storage layout for versioned archival objects; capture Software Heritage identifiers when the exact source snapshot has actually been archived; use SLSA provenance for build lineage. [R135–R138]

## 26.2 Fixity and recovery

- Generate SHA-256 checksums for every archived file and package artifact; optionally use a second modern digest for independent corruption detection.
- Verify on ingest, after transfer, on scheduled audit and before release.
- Preserve redundant copies across independent failure domains.
- Test restore procedures, not just backup creation.
- Keep originals immutable and modernized derivatives separate.
- Track bit rot, format obsolescence, missing toolchains, unavailable dependencies and licensing changes as preservation risks.
- If content cannot be hosted legally, preserve catalog metadata, rights status, official link, checksum (where lawful), provenance and a future contact/recovery task instead of copying it.
~~~~

### founding-specification.md, chapter 27: Runtime security and multiplayer operations

About G-7. From a proposal, and not checked by this project.

~~~~markdown
# 27. Runtime security and multiplayer operations

## 27.1 Untrusted game content

Maps, mods, scripts, custom campaigns, plugins and save files can be attack surfaces. Treat them as untrusted input. Never auto-run downloaded scripts. Where practical, isolate executable mods in restricted runtime profiles or user namespaces, with minimal filesystem/network permissions. Validate archives for path traversal, symlink escape, decompression bombs and unexpected executables before installation.

## 27.2 Dedicated server contract

A server package must declare:

- Service user/group and ownership.
- Configuration directory.
- Writable world/save path.
- Log/state path.
- Bind address and default port.
- Required capabilities/privileges (ideally none).
- LAN/public exposure policy.
- Firewall guidance.
- Backup/restore procedure.
- Startup/readiness/shutdown behavior.
- Version compatibility and update/migration notes.

Default to loopback or explicit LAN interface. Public listening must require a clear administrator action. Do not auto-enable port forwarding, UPnP, cloud relay, external account or telemetry. Do not assume every game server is safe to expose to the Internet.

## 27.3 Multiplayer preservation levels

- **MP0:** no multiplayer.
- **MP1:** local/hot-seat/split-screen.
- **MP2:** direct LAN.
- **MP3:** self-hosted remote server.
- **MP4:** mixed client-server but requires external identity/lobby/master service.
- **MP5:** third-party service dependent, not preserved if service disappears.

Record actual tested mode. A multiplayer-first flagship must pass an isolated-LAN test and not require a third-party account/master server for private play.
~~~~

### founding-specification.md, chapter 29: Catalog schema and data-governance rules

About G-17. Turned down, whole or in part: G-17. From a proposal, and not checked by this project.

~~~~markdown
# 29. Catalog schema and data-governance rules

The v7 catalog adds `package_boundary` and `evidence_assessment` to make completeness and evidence limitations explicit. Keep the JSON as the canonical machine-readable source; CSV is a review/export projection. The JSON Schema is versioned and checked in CI.

Required governance:

- Stable `record_id`; never reuse IDs.
- Canonical title plus aliases and record type.
- Explicit relationships between engine/game, mod/base game, platform/content pack, franchise/title and collection/member title.
- Evidence refs must resolve to the evidence register.
- Evidence register records must state what they support and what they do not support.
- Each release is a separate versioned package decision; avoid overwriting prior audit history.
- No record can be approved if component manifest is empty or the exact release hash is null.
- Every `APPROVED` signoff has reviewer identity, date, scope and linked artifact.
- Regenerate CSV, counts, summary and SHA-256 after each catalog change.
- Schema changes require migration notes and compatibility tests.
~~~~

### founding-specification.md, chapter 30: Senior-level acceptance criteria and release gate

About G-12. Turned down, whole or in part: G-12. From a proposal, and not checked by this project.

~~~~markdown
# 30. Senior-level acceptance criteria and release gate

A game can be released as a Saxum Flagship only when all of the following are true:

1. Exact upstream version/commit and every archive/data hash are pinned.
2. Complete component manifest covers executable, content, assets, audio, music, fonts, maps, scripts, translations, third-party code and docs.
3. Rights evidence supports redistribution, modification as packaged and commercial use where Saxum requires it; exceptions are explicit and approved.
4. No mandatory proprietary data, account, store purchase, external first-run download or third-party service is needed.
5. Isolated offline test passes; multiplayer-first title passes isolated LAN test with bundled client/server/content.
6. Native Linux build runs on declared Saxum architecture/graphics/audio stack.
7. No writes occur under `/nix/store`; XDG/save migration and rollback tests pass.
8. Build provenance and dependency inventory are generated; source and notices are available in the package/repository as required.
9. Security review passes, including server/mod/archive handling.
10. Gameplay/curation QA signs off; the quality label matches tested results.
11. Preservation record contains source/artifact manifest, hashes, rights, provenance and recovery notes.
12. Legal reviewer and senior Saxum engineer sign the exact package version and manifest.

Failure of any hard gate means the game remains a candidate, rights review, BYOD or preservation-only item. No score can override a hard gate.

# 31. Expert review status and limitations

This specification has been examined from multiple specialist perspectives, but the review is a structured AI-assisted critique. It is not a substitute for:

- A senior Saxum/Nix engineer validating the design against the current repository, build farm and nix-ninja implementation.
- An open-source licensing attorney reviewing ambiguous rights, custom licenses and bundled assets.
- A professional digital archivist reviewing the actual storage, redundancy, preservation and restoration implementation.
- A QA/security team running the acceptance suite against actual packages and hardware.
- Upstream maintainers confirming technical claims, support and permission scope where relevant.

The companion signoff form records these as `NOT PERFORMED` until real people complete them. No game in the catalog is approved for distribution by this document.

---

\newpage
~~~~

### founding-specification.md, chapter 33: Package architecture contract for Nix

About G-15. Turned down, whole or in part: G-15. From a proposal, and not checked by this project.

~~~~markdown
# 33. Package architecture contract for Nix

## 33.1 Canonical packaging rule

Nix remains the canonical package/build/dependency/provenance graph. Flatpak, AppImage and upstream binary archives are research inputs or compatibility options; they must not become competing unmanaged dependency universes. Prefer native Nix derivations built from pinned, verified source and separately pinned content artifacts. Where an upstream binary-only release is the only viable path, wrap it transparently and document why a source build is not yet feasible.

Nix's sandbox and immutable dependency graph are useful foundations for reproducibility, but neither a Nix derivation nor a successful rebuild proves bit-for-bit reproducibility. Run independent rebuild comparisons and use diffoscope for unexplained differences. [R151]

## 33.2 Package split

Use distinct derivations or clearly separable outputs where it improves rights boundaries and runtime composition:

- `game-engine` or `game-runtime`: executable and required libraries.
- `game-content`: complete redistributable game data.
- `game-content-<pack>`: optional independently licensed content.
- `game-client`: graphical client.
- `game-server`: dedicated server, if upstream supports it.
- `game-docs`: manuals, licenses, credits, provenance and configuration reference.
- `game-source`: corresponding source for binary distribution and archival reproduction, where required.
- `game-preservation-source`: immutable upstream source snapshot and historical build material.

Do not split a package merely to create artificial complexity. The split is valuable when it expresses a real license, optionality, client/server or lifecycle boundary. A flagship profile must install the full required closure, including mandatory content.

## 33.3 Immutable and mutable paths

Never write saves, configs, user mods, screenshots or logs into `/nix/store`. Use XDG paths and document their schema:

- Config: `$XDG_CONFIG_HOME/saxum/games/<game-id>/` or documented upstream-compatible location.
- Data/saves: `$XDG_DATA_HOME/saxum/games/<game-id>/`.
- Cache/shaders: `$XDG_CACHE_HOME/saxum/games/<game-id>/`.
- Runtime sockets/PIDs: `$XDG_RUNTIME_DIR/saxum/games/<game-id>/`.

Preserve upstream save layouts where practical. If migration is required, implement versioned migration with backup, rollback, and no destructive conversion before successful validation.

## 33.4 Package metadata and provenance

Each package definition must pin:

- Exact upstream release/tag/commit.
- Source URL and immutable hash.
- Content archive URLs, immutable hashes and versions.
- Patch set with rationale and upstream status.
- Build inputs and toolchain versions.
- License manifest and attribution/notice files.
- Upstream release notes and security advisories.
- Reproducibility result and test evidence.

Generate SBOM/provenance data for the packaged closure. Preserve upstream source revision identifiers (SWHID when available) and build provenance records. Use the Nix reproducibility guidance as a baseline, not a substitute for project-specific tests. [R135–R136, R151]

## 33.5 Profiles

Make gaming profiles composable and declarative. Profiles must not duplicate dependencies or create one-off stateful installation scripts. Recommended profile names:

- `saxum-gaming-classics`
- `saxum-gaming-strategy`
- `saxum-gaming-space`
- `saxum-gaming-simulation`
- `saxum-gaming-roguelikes`
- `saxum-gaming-adventure`
- `saxum-gaming-action`
- `saxum-gaming-racing`
- `saxum-gaming-multiplayer`
- `saxum-gaming-tabletop`
- `saxum-gaming-party`
- `saxum-gaming-hacker`
- `saxum-gaming-educational`
- `saxum-gaming-development`
- `saxum-gaming-server`
- `saxum-gaming-preservation-extras`

Do not put all profiles in the default install. The software center should allow users to select a profile or individual title; the profile is a reproducible package set, not a new distribution.
~~~~

### founding-specification.md, chapter 35: Runtime, graphics, audio and controller QA

About G-22. From a proposal, and not checked by this project.

~~~~markdown
# 35. Runtime, graphics, audio and controller QA

A game package is not accepted merely because it builds. Test the actual executable and content on supported Saxum profiles.

## 35.1 Graphics

- OpenGL/Vulkan requirements and driver assumptions documented.
- Wayland-native behavior tested; XWayland fallback documented when needed.
- HiDPI/scaling, multi-monitor, full-screen/windowed transitions tested.
- Resolution fallback and safe mode documented.
- Shader cache placed in XDG cache, never in store.
- Suspend/resume and GPU reset behavior investigated for longer sessions.
- Avoid assumptions that NVIDIA, AMD and Intel use identical paths.

## 35.2 Audio

- PipeWire-compatible output verified.
- Device switching, mute, volume and latency tested.
- Optional MIDI/sound packages identified separately.
- No first-launch online asset fetch for the flagship baseline.

## 35.3 Input and accessibility

- Keyboard/mouse baseline.
- Common SDL gamepads/controllers where supported.
- Hotplug/reconnect behavior.
- Remapping and persistent mappings.
- Joystick/flight stick/wheel/pedals for relevant simulations.
- Screen-reader, text scaling, subtitle/caption, color-contrast and reduced-motion status documented honestly.
- Do not claim accessibility support without actual tests.

## 35.4 Resource tiers

Record minimum and recommended CPU, RAM, GPU/API, VRAM, disk and display requirements. Test at least one low-resource configuration and one contemporary reference workstation. Do not inflate minimum requirements based only on the maintainer's development machine.
~~~~

### founding-specification.md, chapter 37: Preservation engineering and archival lifecycle

About G-14. Turned down, whole or in part: G-14. From a proposal, and not checked by this project.

~~~~markdown
# 37. Preservation engineering and archival lifecycle

SDPP should align its object model with established preservation concepts while keeping the implementation proportionate.

- Preserve original source/data archives as immutable objects.
- Verify fixity at ingest, replication, migration and restore.
- Keep original bitstreams separate from normalized, patched and modernized derivatives.
- Record each preservation event, agent, tool/version, date and outcome.
- Store rights statements and evidence with the object.
- Retain the dependency/toolchain environment needed to rebuild historical versions when legally possible.
- Preserve build logs, patches, source IDs, checksums, SBOMs, provenance, test results and known limitations.
- Use OCFL for object layout/inventory where a full archive implementation is adopted; use PREMIS concepts for objects/events/rights/agents; use SWHID for source-origin identity where possible. [R135, R137–R138, R152]

A preservation copy is not the same as a public download. Access control, rights restrictions and takedown/legal-hold procedures must be representable without deleting provenance history.

## 37.1 Fixity and replication

- SHA-256 or stronger current approved digest for ingest and transfer.
- Periodic fixity schedule with automatic alerting.
- At least two independently administered copies for important materials; a geographically separate copy for high-priority objects where feasible.
- Restore drills, not just backup-success notifications.
- Retain a machine-readable inventory and signed manifests.
- Never mutate original archived objects in place.

## 37.2 Lifecycle states

`DISCOVERED → EVIDENCE_GATHERED → RIGHTS_REVIEW → CONTENT_AUDIT → BUILDABLE → QA_PASSED → HUMAN_APPROVED → PUBLISHED → MONITORED → SUPERSEDED/ARCHIVED`

A change in source version, assets, license, packaging or distribution model can move the item back to an earlier state. Human approvals are version- and package-specific, not perpetual.
~~~~

### founding-specification.md, chapter 38: Security, supply chain and untrusted content

About G-7. From a proposal, and not checked by this project.

~~~~markdown
# 38. Security, supply chain and untrusted content

Games and mods are code-execution surfaces. A preservation repository must not become a trusted source for malicious archives or unchecked community scripts.

- Verify upstream signatures/checksums where published; otherwise preserve the download and record the verification method.
- Pin source and build inputs; avoid mutable branches in release derivations.
- Build in sandboxed derivations and compare independent rebuilds where possible.
- Scan archive paths for traversal, symlink escapes, decompression bombs and case-collision issues before extraction.
- Do not run installers or asset scripts during ingest.
- Treat mods, maps, user servers and downloaded content as untrusted.
- Keep server processes unprivileged; use filesystem/network isolation where practical.
- Track vulnerabilities in engines and bundled libraries, not only the game title.
- Define an emergency disable/withdrawal process for compromised games and servers.
- Keep security advisories and affected versions attached to catalog records.
- Do not silently reintroduce an outdated vulnerable binary to preserve historical fidelity; preserve it as an archival object but deliver a patched runtime or explicit isolated legacy mode.
~~~~

### founding-specification.md, chapter 40: Catalog and governance rules

About G-17. Turned down, whole or in part: G-17. From a proposal, and not checked by this project.

~~~~markdown
# 40. Catalog and governance rules

- Catalog is canonical JSON; CSV/Markdown/category views are generated projections.
- Stable `record_id` values are never reused.
- Titles are not conflated with engines, collections, mods, servers or franchises.
- Aliases and relationships are explicit.
- Evidence references must resolve to source-register entries.
- Every factual claim is tagged to one or more sources and limitations.
- Do not copy source values into generated projections if they can be derived from the canonical catalog.
- Classification changes require a change note and reviewer identity.
- Approval is tied to exact package manifest hashes and distribution channel.
- No default status implies approval.
- Retain history of prior classifications; do not erase past decisions.
- Schema changes require migration notes, compatibility tests and changelog.
~~~~

### founding-specification.md, chapter 41: Multidisciplinary review and human sign-off required

About G-12. Turned down, whole or in part: G-12. From a proposal, and not checked by this project.

~~~~markdown
# 41. Multidisciplinary review and human sign-off required

This handoff applies expert design perspectives but has not been externally signed off. Before adopting the architecture or publishing a flagship, assign and obtain review from the following people:

**Discipline: Senior Linux distribution architect**

**Required review:** Base/profile boundaries, package lifecycle, update/rollback and system integration.

**Discipline: Nix/build engineer**

**Required review:** Derivations, sandboxing, fixed inputs, reproducibility, cache/provenance and architecture support.

**Discipline: FLOSS licensing counsel/compliance reviewer**

**Required review:** Code, data, asset, media, trademark, permission, NGPL and commercial-distribution interpretation.

**Discipline: Digital archivist**

**Required review:** Fixity, provenance, object model, preservation events, rights/access controls and restore practices.

**Discipline: Game historian/curator**

**Required review:** Historical importance, title lineage, context and curation quality.

**Discipline: Graphics/runtime engineer**

**Required review:** Vulkan/OpenGL, Wayland/XWayland, GPU drivers, frame pacing, display and capture.

**Discipline: Audio/input engineer**

**Required review:** PipeWire, MIDI, controllers, joysticks, wheels, hotplug and latency.

**Discipline: Multiplayer/network engineer**

**Required review:** Protocols, self-hosted servers, discovery, operations, moderation, LAN resilience and security.

**Discipline: Product security engineer**

**Required review:** Archive parsing, game sandboxing, server isolation, vulnerability response and supply chain.

**Discipline: QA/release engineer**

**Required review:** Automated launch, offline, regression, save migration, hardware matrix and release evidence.

**Discipline: Accessibility specialist**

**Required review:** Assistive technology, input alternatives, captions, color and interaction.

**Discipline: Family-safety/content specialist**

**Required review:** Age ratings, user-generated content, moderation and parental controls.

**Discipline: UX/product designer**

**Required review:** Search, taxonomy, installation, metadata, onboarding, server setup and streamer flows.

**Discipline: Upstream/community liaison**

**Required review:** Patch quality, upstream contribution, license notices, ownership and sustainable maintenance.


No artificial claim of “senior developer approved” may appear until a named human reviewer signs the exact version and scope. Counsel's legal approval and senior engineering approval are separate gates.
~~~~
