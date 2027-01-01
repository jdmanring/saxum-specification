# The wider use of Saxum: games, and playing together

`wider-use-playing.md`, made on 2027-01-01 from draft 0.14 of the specification.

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
| B15-3 | Joysticks, throttles, and wheels | A page that shows and corrects every axis, with inversion and the dead middle. First step: try the page of each desktop with two sticks of one model |
| B15-4 | Editors and additions of a game | A column in the list. First step: fill it for the 24 games that are shown first |
| B15-5 | Whole new games made from old ones, with their own terms | Which release of the old game it needs, as a field. First step: the 17 entries that are only links |
| B16-1 | Old versions stay beside new ones and are told apart | A drawing of the family tree. First step: a column in the list for the older game |
| B16-2 | Games in a plain terminal | The letters with which old games draw walls. First step: one roguelike on the text console at 80 by 24, with two language settings |
| B16-5 | A source of 1990 that no compiler of today accepts | Kept sources are of no use then. First step: build one of them and write down what it needed |
| B17-5 | Finding a game in the network by itself | The firewall is written and has to be seen on a built system. First step: the address on the screen ([7.3-3]) |
| B17-9 | Two screens, two sets of controllers | §6 gives a person one session and says nothing about two screens. First step: one screen that is shared, which works |
| B17-10 | Talking from room to room while playing | A small voice server for the house, such as Mumble. First step: two machines and an evening |
| B18-7 | Networks, secret writing, and good manners online as subjects | No entry of `games.tsv` is a course on any of them. First step: a table of six subjects with "none" where nothing is |
| B18-9 | A detective game about countries, as nobody has made one freely | When somebody wants to write it. First step: one case with ten countries, with every clue and its source in a table |
| B28-4 | Guests see nothing of the host | Such an account beside the host's running session, without a password. First step: §6.3 for a second person |
| B28-5 | Controllers of several makers | A page with their charge and order. First step: a test with three controllers, two of them of one model, and one that says it is a keyboard |
| B28-6 | A controller belongs to whoever sits there | A group does not know who sits at the screen ([25.3-18]). First step: see what the session program can hand over at login |

## Part 4: waiting

| idea | what it is | for what |
|---|---|---|
| B14-6 | Letters to owners, as with Zork | When James wants to send them. First step: three owners whose games are sold nowhere |
| B19-7 | Reviews by people | When there are users. First step: none before that. One sentence of somebody who played it is there already |

## Part 5: turned down

The editor's judgment, with what speaks for each and against it. Rebut it where it is wrong.

An idea below marked (first judgment) comes from a proposal later than the catalog that was reviewed before this file,
so no earlier verdict exists to check its reason against.

| idea | what it is | why |
|---|---|---|
| B16-3 (first judgment) | Which variant is the real one | For it: a beginner needs a first choice. Against it: nobody can decide that for NetHack or Angband. What is kept: a collection of four to begin with, each with its reason |

## Part 6: given to another project

| idea | what it is | to whom |
|---|---|---|
| B14-8 | A few games that are shown first | implementation. The 297 CATALOG and FLAGSHIP entries of `games.tsv`, each with its evidence |
| B15-1 | A list by kind of game, with what each needs | implementation. 415 titles in `games.tsv`, among them Freespace 2 Open, Endless Sky, and Space Nerds in Space. A second table of the empty places by kind and decade is a short script |
| B16-6 | Zork | implementation. Microsoft released the three games under the MIT license on 20 November 2025, with the story files (<https://opensource.microsoft.com/blog/2025/11/20/preserving-code-that-shaped-generations-zork-i-ii-and-iii-go-open-source/>). Their name and logo are not |
| B18-6 | A free replacement for the learning games people remember | implementation. A table: Number Munchers is GCompris "Gnumch", and so on |
| B19-2 | The same facts for a Nix package and a Flatpak | implementation. The format AppStream has no field for "needs your own copy", as far as I can find. Its free fields can carry that instead |
| B19-3 | Saved games stay, whatever happens to the program | implementation. `ludusavi`, which nixpkgs carries, keeps a list of where games put their saved files |

## Part 7: what the specification has already

| idea | what it is | where |
|---|---|---|
| B15-3 | Joysticks, throttles, and wheels | [25.3-2]. Separate pedals have no button and are not recognized yet |
| B17-6 | The world of a game is saved before an update | [19.7-23], [19.7-24]. Where the game runs as a service |
| B19-3 | Saved games stay, whatever happens to the program | [24.5-2] |
| B28-3 | Guests change nothing on the host's machine | §19.11. A start that keeps nothing. The host's files can still be read there, unless the disk is encrypted |
| B28-4 | Guests see nothing of the host | [18.2-9]. With an account of their own |
| B28-5 | Controllers of several makers | [25.3-2] |
| B14-1 | The license of each part, and where it was read | [22.7-10] |
| B14-2 | Whole game, engine, or only a link | [22.7-9], [22.7-11]. Five kinds |
| B14-3 | "Abandoned" and "free to download" are no permission | [22.7-10] |
| B14-4 | Art that may not be sold | [22.7-11]. Offered in the store, and never on a medium |
| B14-5 | Only the makers may pass it on | [22.7-11], [22.7-12]. The person's machine fetches it from them |
| B14-7 | Somebody objects | [22.7-26], [22.7-27], [22.7-28] |
| B14-8 | A few games that are shown first | [22.7-20] |
| B15-2 | Controllers, keys, players, and languages are on the page | [22.7-31] |
| B15-5 | Whole new games made from old ones, with their own terms | [22.7-10], [18.4-6]. Each has a line of its own |
| B15-5 | Whole new games made from old ones, with their own terms | [22.7-33]. It names the work it comes from, and does not look as if those makers stood behind it |
| B15-6 | Finding a game by kind, players, or controller | [22.7-34]. Also without a network |
| B15-7 | Old games that need a server | [22.7-14] |
| B15-8 | The settings with which an old game ran | [22.7-35]. Kept beside the entry, so that a new version of the emulator can be compared |
| B16-1 | Old versions stay beside new ones and are told apart | [22.7-20], [22.7-33]. A line for each, with its year and the work it comes from |
| B16-2 | Games in a plain terminal | [22.7-24]. They work over a remote login. Whether a screen reader can follow is said apart, because many of them paint the whole screen anew |
| B16-4 | Manuals, essays, and the history of a game | [22.7-10]. A text is a part with a license of its own |
| B17-1 | A game for the whole house, without the internet or an account | [7.3-1], [7.3-2], [7.3-4] |
| B17-2 | The host plays too, and there is no server program | [7.3-5]. This is the usual case at home |
| B17-3 | One place to pick, start, see the address, and end | [7.3-6]. Also with a controller in the hand |
| B17-4 | Everybody has the same release | [22.7-32]. The most common reason why somebody cannot join |
| B17-5 | Finding a game in the network by itself | [7.3-7]. A game that announces itself is named as such |
| B17-6 | The world of a game is saved before an update | [22.7-19]. For all others: a warning, when the new release cannot read the old files |
| B17-7 | What is left when a company turns its servers off | [22.7-14] |
| B17-8 | Checks against cheating, and protected games | [22.7-36]. Nothing is gone around, and the page says when a game refuses Linux |
| B17-11 | Board games | [22.7-20]. A collection |
| B18-1 | Advertising, purchases, reports, and talk with strangers are said first, for every program | [22.7-23] |
| B18-2 | For which age, how much reading, and who says so | [22.7-23]. The marks of a rating body (OARS) where there are some, and otherwise the name of the person who chose it |
| B18-3 | A game about hacking attacks only what it brought along, and can be set back | [22.7-30] |
| B18-4 | "Teaches children to read" says what it rests on | [22.7-37]. A study, or only the words of its makers |
| B18-5 | Progress that lives only on somebody's server | [22.7-14] |
| B18-6 | A free replacement for the learning games people remember | [22.7-29] |
| B18-8 | Parents and teachers choose and limit | §18.12, [18.12-5], [18.12-1], [18.12-2], [22.7-23]. Whoever is limited is told so, and what a parent reads before choosing is on the page |
| B19-1 | One entry with sources, license, requirements, and state | [22.7-9], [22.7-10], [22.7-14] |
| B19-2 | The same facts for a Nix package and a Flatpak | [22.7-10] |
| B19-3 | Saved games stay, whatever happens to the program | [22.7-19] |
| B19-4 | Mods are programs of strangers | [18.4-6] |
| B19-5 | A list that works without a network | [22.7-22] |
| B19-6 | Taking a game back quickly | [22.7-15] |
| B28-1 | Pick, start, invite, and close again | [7.3-3], [7.3-6] |
| B28-2 | How many can play, with which controllers | [22.7-31] |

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
- **[8.2-9]** (not met) a preset MUST be one of the collections of the store (§22.7), so that the installer and the
  store show the same programs
- **[18.2-9]** (met) a home directory MUST NOT be readable by another ordinary account
- **[18.3-24]** (not met) before a new revision of the build layer (SixOS and infuse) is used, all of its changes MUST
  be read, also those to code that runs only while a system is built. That code can change every program. The record of
  the update MUST say that it was done
- **[18.4-6]** (not met) where a game or another program can load additions from strangers that contain programs, the
  store MUST offer it with these switched off, and MUST say that such an addition can do whatever the program can do
- **[18.10-46]** (not met) a bootloader that starts unchecked files as long as no hash of its configuration is stored
  MUST NOT be signed without that hash. Limine up to 12.11.3 is one. Its configuration is then the same for every
  generation and names fixed places on the boot filesystem
- **[18.12-1]** (not met) a limit MUST be shown to the person whose account it is, in plain words, with who set it and
  since when
- **[18.12-2]** (not met) the system MUST NOT report to whoever set a limit what the person does, reads, or writes. It
  MAY count the time that the limit is about, and both MUST see that number
- **[18.12-5]** (not met) a limit MUST NOT be set, changed, or removed without the privilege of §18.6. More than one
  person MAY have it
- **[18.12-8]** (checked in part) the system MUST NOT ask a person for an age, a day of birth, or an identity document:
  not when it is installed, not when an account is made, not when a limit is set for a child, and not later. No edition,
  profile, or setting MAY add the question
- **[18.12-9]** (checked in part) the system MUST NOT keep any of these about a person, and MUST NOT tell a program, a
  store, or a website how old a person is or to which age group the person belongs
- **[18.12-10]** (met) a component that brings such a question, field, or interface MUST be built without that part.
  Only where this is not possible is the component left out. That it can set limits for an account is no reason to leave
  it out. A new release of a component that handles accounts, sessions, or portals MUST be looked at for this before it
  is taken
- **[19.7-23]** (not met) a service whose stored data changes its form with its version MUST declare where the data
  lies, and which versions can read it
- **[19.7-24]** (not met) while [19.7-21] names a service, the system MUST offer to bring back the copy that [19.7-16]
  asks for. It MUST first say when the copy was made, and that everything written since then is lost. A person starts
  this. Where no copy was kept, it MUST say so before the older generation starts
- **[19.7-36]** (not met) on a BIOS machine the bootloader itself MUST hold the selection for one start. It MUST erase
  it before it starts the kernel, and MUST NOT change the structure of a filesystem for that
- **[22.7-9]** (not met) the page of a program MUST say its kind in plain words before anything else
- **[22.7-10]** (not met) the catalog MUST have the license of the program, and of each part that has another one, such
  as pictures, music, or text. For each it MUST say where the license was read and when. A part without proof MUST be
  replaced or left out, or the program is not offered as complete
- **[22.7-11]** (not met) a program that is "free of charge" or "from its makers" MUST NOT be on an installation medium,
  because somebody may sell the medium. The project's cache MUST NOT hold a file of the kind "from its makers", and a
  test MUST ask the cache for each
- **[22.7-12]** (not met) the machine MUST fetch such a file while it installs the program, and MUST compare it with a
  recorded digest. When its makers have changed it, the store MUST say so and stop. A program that this project packages
  MUST NOT fetch a part that it needs at its first start. Where a program of other makers does that and cannot be
  changed, as with a client that updates itself (§7.1), the page MUST say so, and how much it fetches
- **[22.7-14]** (not met) the page MUST say whether a program needs an account somewhere, also one that it asks for by
  itself, and whether a person's progress is kept only there. It MUST say what is left when the servers of its makers
  are gone: playing alone, on one screen, on a local network, or with a server of one's own
- **[22.7-15]** (not met) it MUST be possible to take an entry back without a new release. Whoever has the program MUST
  be told why, and their saved files stay
- **[22.7-19]** (not met) the page MUST say where a program keeps saved games, as far as that is known. Removing the
  program MUST NOT delete them, and the backup (§27.13) MUST find them. Where it is known that a new release cannot read
  the old ones, the person MUST be told before the update
- **[22.7-20]** (not met) a collection MUST be a file in the project's repository, with one line for each entry. The
  line has one honest sentence that says why it is there, and the date on which somebody looked at it
- **[22.7-22]** (not met) it MUST be readable without a network
- **[22.7-23]** (not met) the page MUST say whether a program shows advertising, sells something, reports what a person
  does, or lets strangers talk to them. Where an entry is offered for children, by a collection or by its own words, the
  page MUST also say for which age it is made and how much a child has to read. It MUST name who says so: a rating body,
  the makers, or the person who chose the entry
- **[22.7-24]** (not met) the page MUST say whether a program runs in a plain terminal, and, as a separate fact, whether
  it can be used with a screen reader. A terminal game that paints its screen anew at each step can be unreadable for
  one. Each of the two MUST have been tried: in a terminal of 80 columns and 24 lines, and with the screen reader on
- **[22.7-26]** (not met) the store MUST show an address for objections to an entry
- **[22.7-27]** (not met) what an objection names MUST be hidden from new installations as soon as somebody has read it,
  and before anybody decides who is right. No time is promised (§18.5). An objection that does not say which work it is
  about and who writes does not count
- **[22.7-28]** (not met) the entry's public record MUST say when the objection came, what was done, and why
- **[22.7-29]** (not met) a person who looks for a well-known program that is not here MUST be shown what does the same
  work, with what is missing in it, where the catalog knows one
- **[22.7-30]** (not met) a game or a course about attacking computers MUST bring its own targets, and MUST be able to
  put them back to how they were. It MUST NOT open a connection to another machine, or accept one, unless the person
  names a machine that may be attacked
- **[22.7-31]** (not met) the page of a game MUST say how many people can play on one screen and on a local network,
  which controllers it takes, whether its keys and the size of its text can be changed, and in which languages its text
  and its voices are. What nobody has tried MUST be marked as not known
- **[22.7-32]** (not met) where the players on a network need the same release of a game, the page MUST say so, and so
  MUST the place of [7.3-6]
- **[22.7-33]** (not met) an entry that is a version, a continuation, or an imitation of another work MUST name that
  work. It MUST NOT look as if the makers of that work stood behind it
- **[22.7-34]** (not met) a person MUST be able to search the entries by name, kind, number of players, controller, and
  language, and by whether a network or an account is needed. This MUST work without a network
- **[22.7-35]** (not met) where a program needs an emulator or another layer, the settings with which it was tried MUST
  be kept beside the entry, with the version of that layer
- **[22.7-36]** (not met) the store MUST NOT offer a program that works only by going around a protection of a work, a
  payment, or a check against cheating. Where such a check refuses this system, the page MUST say so
- **[22.7-37]** (not met) an entry MUST NOT say that a program teaches something without saying what that rests on: a
  study that can be read, or the words of its makers
- **[24.5-2]** (met) a rollback of the system MUST NOT require a rollback of people's files. The two MUST be chosen
  separately, and a recovery MUST leave `/home` as it is unless a person asks otherwise. Somebody who repairs a boot is
  not thinking of the documents written since
- **[25.3-2]** (met) game controllers and security keys MUST therefore have a group of their own
- **[25.3-18]** (checked in part) a group does not end at logout and does not know who sits at the screen. A machine
  with accounts for more than one person MUST NOT grant cameras and microphones by group. The group `audio` opens the
  microphone together with the loudspeakers, and `video` a phone together with the cameras, so this holds for all four

### Ideas of other files that are named here

- **B06-5**, in `wider-use-learning.md`: A mark for quality
- **B11-1**, in `wider-use-learning.md`: LTI, OneRoster, Common Cartridge, and four others
- **B21-5**, in `wider-use-media.md`: One search over all services
- **B27-7**, in `wider-use-media.md`: NDI
- **B31-2**, in `wider-use-working.md`: An edition for routers
- **B34-6**, in `wider-use-working.md`: A promise of time for repairs
- **B39-3**, in `wider-use-working.md`: Points and a winner

## Part 8: the original chapters behind the ideas of parts 3 and 5

Written by other AI systems between August and December 2026. Nobody has checked every claim in them. Some have orders
to coding agents. They are quoted here and are not meant for you. Where one named an AI tool, it says "the agent" or
"the coding agent" here.

### 15-strategy-flight-space.md

About B15-3, B15-4, B15-5. From a proposal, and not checked by this project.

~~~~markdown
## 1. Mandate

Evaluate and organize strategy, management simulation, flight, space, and open-world space games as a focused preservation and playable-software collection.

## 2. Scope context and boundaries

The catalog scope includes obscure strategy, flight, space, and Freelancer-like games, including total conversions where technically and legally supportable. Preserve historical breadth without claiming that every work is distributable or currently runnable.

## 3. Investigation and research tasks

- Build a fresh research slate of candidate titles across the genres named in this brief. Clearly label it as a new evidence-based catalog; do not attempt to reconstruct an unavailable historical list.
- Classify by genre, era, platform, controls, multiplayer, mission/editor tooling, mod ecosystem, campaign structure, and preservation status.
- For each candidate, verify rights, source availability, data requirements, compatibility, modern input/display support, and community maintenance.
- Identify source ports, open recreations, mission editors, total conversions, and legally distributable alternatives.
- Assess whether modern compatibility can preserve the original experience without making the game dependent on online services.
- Document hardware, joystick, HOTAS, gamepad, mouse, and keyboard requirements.

## 4. Candidate requirements and design constraints

The following are requirements or design constraints to validate and refine against repository evidence and the project’s governing decisions:

- Preserve original scenario/campaign files and mod provenance.
- Do not imply an unofficial total conversion is endorsed by the original publisher.
- Separate original game data, community modifications, and independent reimplementations.
- Provide control mappings and accessibility options without altering canonical assets.
~~~~

### 16-roguelikes-and-classics.md

About B16-1, B16-2, B16-3, B16-5. Turned down, whole or in part: B16-3. From a proposal, and not checked by this
project.

~~~~markdown
## 1. Mandate

Build a preservation strategy for roguelikes and classic computer games that values source, mechanics, documentation, variants, and historical context.

## 2. Scope context and boundaries

Prior discussion covered roguelikes and classics as a distinct preservation area. Many such games may have source availability or permissive licenses, but each fork, variant, data file, and port needs its own verification.

## 3. Investigation and research tasks

- Recover previously identified classics and distinguish canonical releases from derivatives and forks.
- Catalog lineage, authorship, release chronology, license, source repositories, data formats, terminal requirements, and platform history.
- Evaluate terminal-first play, keyboard accessibility, Unicode/ASCII rendering, save migration, and deterministic/replay modes.
- Preserve manuals, changelogs, design essays, source snapshots, and known historical bugs.
- Determine how forks and variants are represented without declaring one universally canonical.
- Investigate text-game accessibility and localization.

## 4. Candidate requirements and design constraints

The following are requirements or design constraints to validate and refine against repository evidence and the project’s governing decisions:

- Preserve historical versions and avoid silently replacing them with modern forks.
- Make license and provenance visible at title and component level.
- Provide modern convenience layers as optional profiles or launch modes.
- Keep terminal compatibility and old hardware performance in the test matrix.
~~~~

### 17-playing-together.md

About B17-10, B17-5, B17-9. From a proposal, and not checked by this project.

~~~~markdown
## 1. Mandate

Support local and shared play for multiplayer games and digital board games, with a focus on dependable LAN operation, discoverability, and user privacy.

## 2. Scope context and boundaries

Earlier discussions included multiplayer/LAN and board-game experiences, including game-night use. The goal is not to build a universal game server or bypass commercial matchmaking and authentication systems.

## 3. Investigation and research tasks

- Classify multiplayer modes: local hot-seat, split-screen, LAN discovery, dedicated server, peer-to-peer, internet matchmaking, asynchronous play, and tabletop companion.
- Identify titles with legally distributable clients/server components and titles requiring proprietary data or accounts.
- Design LAN discovery with explicit user consent and safe network boundaries.
- Consider local server lifecycle, backups, updates, moderation, and parental controls.
- Evaluate controller sharing, couch UI, guest access, and multiple displays.
- Document NAT, firewall, router, and network troubleshooting without encouraging unsafe exposure of services.

## 4. Candidate requirements and design constraints

The following are requirements or design constraints to validate and refine against repository evidence and the project’s governing decisions:

- LAN features should be opt-in and disclose what is advertised on the network.
- Do not circumvent DRM, paid services, anti-cheat, or platform authentication.
- Separate public internet services from local private games.
- Support graceful operation when online services disappear, where lawful and technically possible.
- Protect children and guests through clear host controls and minimal data collection.
~~~~

### 18-childrens-games.md

About B18-7, B18-9. From a proposal, and not checked by this project.

~~~~markdown
## 1. Mandate

Curate age-appropriate games and educational software that teach reasoning, programming, systems thinking, and cybersecurity through safe, bounded experiences.

## 2. Scope context and boundaries

The discussion included children’s games, educational games, and hacking games. “Hacking” must be disambiguated into legitimate defensive learning, puzzle-based systems exploration, and potentially harmful real-world capability; only safe, authorized environments belong in this scope.

## 3. Investigation and research tasks

- Define age/content metadata, accessibility, reading requirements, ads/telemetry, purchases, online interactions, and moderation.
- Identify educational goals and evidence for learning claims; do not market entertainment as proven instruction without evidence.
- Assess programming, logic, networking, cryptography, digital citizenship, and cybersecurity puzzle environments.
- Separate simulated targets and intentionally vulnerable labs from real networks and devices.
- Design parent/teacher selection and classroom launch workflows.
- Review game licenses and data collection independently of educational value.

## 4. Candidate requirements and design constraints

The following are requirements or design constraints to validate and refine against repository evidence and the project’s governing decisions:

- No default connection to real targets for cyber exercises; use local sandbox, intentionally provided lab, or explicitly authorized challenge infrastructure.
- Avoid dark patterns, ad tracking, predatory purchases, and undisclosed chat.
- Give adults meaningful content information without covert surveillance of children.
- Keep progress local/exportable where possible.
- Use accurate age-rating and jurisdictional labeling; do not invent ratings.
~~~~

### 28-game-night.md

About B28-4, B28-5, B28-6. From a proposal, and not checked by this project.

~~~~markdown
## 1. Mandate

Create a household-friendly shared entertainment mode that lowers the friction of choosing, launching, and playing games or media together.

## 2. Scope context and boundaries

The prior inventory identified game night as a distinct creative/household experience. It should reuse the ten-foot UI, controller support, local multiplayer catalog, and family controls rather than introduce a competing platform.

## 3. Investigation and research tasks

- Map host and guest flows: discover games, inspect player count, join, choose controllers, configure teams, pause, switch games, and clean up.
- Define couch co-op, local multiplayer, party games, digital board games, trivia, music/video sharing, and remote guests where supported.
- Plan controller pairing, player assignment, battery status, accessibility, and mixed input devices.
- Set up guest sessions that do not expose host accounts, files, or purchase credentials.
- Evaluate local-network service discovery and optional online services.
- Include household content preferences and clear multiplayer age/content details.

## 4. Candidate requirements and design constraints

The following are requirements or design constraints to validate and refine against repository evidence and the project’s governing decisions:

- Guests should not need privileged accounts for ordinary local play.
- Make player count, input requirements, network requirement, and BYOD content visible.
- No automatic exposure of personal libraries or accounts to guests.
- Use documented local network protocols and safe teardown after a session.
- Keep the experience usable if optional online services fail.
~~~~
