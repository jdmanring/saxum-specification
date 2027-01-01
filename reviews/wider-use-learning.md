# The wider use of Saxum: learning, teaching, and research

`wider-use-learning.md`, made on 2027-01-01 from draft 0.14 of the specification.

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
| B03-5 | What a course may do is said and limited | When Flatpak or `bubblewrap` confines programs (§18.4). First step: Flatpak on one edition |
| B05-3 | Seeing and helping the pupils' screens | Veyon is made for this, and has no package in nixpkgs, which I looked for on 2026-12-31. First step: package it |
| B05-6 | Filters for the web | A list of names that `dnsmasq` refuses, for one account or the whole machine (§18.12). First step: try it on one guest. Encrypted questions from the browser go around it, and that has to be said |
| B06-7 | Everybody can add entries of their own | When the store exists. First step: the store reads a second list from the person's own folder |
| B08-4 | Languages on the text console | Kmscon draws the console with ordinary fonts. In nixpkgs it is built against `libsystemd`. First step: see whether it can be built without |
| B08-9 | Captions for films and conversations | The players show captions that exist. `whisper-cpp`, which nixpkgs carries, writes a transcript of speech as it goes. First step: try it with one film and one call |
| B09-5 | Free manuals of real vehicles | Manuals of the United States Army for its trucks may be complete and free. First step: read the statement on the title page of three of them |

## Part 4: waiting

| idea | what it is | for what |
|---|---|---|
| B07-6 | Moving a course into a school's learning platform | When somebody needs it. First step: a script that writes the format Common Cartridge from the course folder |
| B09-6 | A record that a pupil can do something, signed by the teacher | When a school asks. First step: a signed text file beside the pupil's work |
| B12-4 | A reviewer runs the work without the private data | When somebody uses the folder. First step: a line in its description that says who may see the data, and made-up data in their place |

## Part 5: turned down

The editor's judgment, with what speaks for each and against it. Rebut it where it is wrong.

An idea below marked (first judgment) comes from a proposal later than the catalog that was reviewed before this file,
so no earlier verdict exists to check its reason against.

| idea | what it is | why |
|---|---|---|
| B06-5 (first judgment) | A mark for quality | For it: a teacher chooses faster. Against it: a number says more than anybody knows. What is kept: one honest sentence why the entry is there ([22.7-20]) |
| B11-1 (first judgment) | LTI, OneRoster, Common Cartridge, and four others | For it: schools ask for them, and a school picks its system by them. Against it: they say how a learning platform and a school's records exchange data, so the thing that can meet one is a program and not an operating system, and the claim that this system meets them is what the row refuses. Not all seven are only for web applications: OneRoster 1.2 has a CSV mode beside its REST mode (briefs40/education.md, read 2026-12-24). Kept: a page in the guide names which programs meet which, and writing a course as a file (B07-6) is not closed |

## Part 6: given to another project

| idea | what it is | to whom |
|---|---|---|
| B04-6 | A plan for the week, a record of what was done, a list for reading | implementation. A folder of plain text files with a box to check for each lesson. A small reader for it comes when a family has used the folder for a term |
| B06-4 | Links that no longer work | implementation. A script asks each address four times a year, and a person reads the exceptions |
| B07-2 | A teacher hands over a course without knowing Nix | implementation. An example course for Python, which was run |
| B07-5 | Lessons, competences, and frameworks as data | implementation. A file in the course folder has weeks, lessons, and an optional line for a standard. No framework is imposed |
| B09-1 | Drawing, circuits, measuring, and vehicle networks as one collection | implementation. The list of programs, among them KiCad, FreeCAD, QElectroTech, PulseView, and can-utils |
| B09-2 | A simulated car, for a room without one | implementation. Linux has a made-up vehicle network (`vcan`), and a recorded trace can run on it |
| B10-2 | A paper that can be calculated again years later | implementation. A folder to copy, with the lock file, the text, the data by digest, and one command |
| B10-4 | Who wrote what | implementation. The folder has a description in the format RO-Crate, which names people and roles |
| B11-2 | A digital certificate that anybody can check | implementation. A sentence in the guide: the browser shows and keeps it, in the formats of the W3C. The system needs nothing for that |
| B12-3 | Workflow programs, notebooks, and queues for large machines | implementation. Snakemake and DVC inside the folder. A queue belongs to the large machine |
| B12-5 | Formats that last | implementation. Text, CSV, PNG, and PDF beside the lock file |

## Part 7: what the specification has already

| idea | what it is | where |
|---|---|---|
| B03-3 | Work stays when the machine or the course changes | [24.5-2] |
| B03-4 | Managed machines and private ones on one system | [11.1-1], §24.5 |
| B03-6 | Accessible, usable without a network, and in several languages | [2.1-11] |
| B03-7 | Every program of a course can be traced to its source | [18.3-2], [18.5-5] |
| B04-7 | Family files stay at home | [18.11-1], [18.11-4] |
| B04-8 | Each person's files apart, and copies of them | [18.2-9], [27.13-1] |
| B05-1 | Old and cheap machines, and rooms without a network | [17.7-2], [18.11-1] |
| B05-2 | One teacher sets up a room, and it is clean again the next morning | [17.7-7], [19.11-1]. An installation without questions, and a start that keeps nothing |
| B05-4 | No advertising, no profile of a pupil | [18.11-1], [18.11-2] |
| B05-5 | Machines that are lent and come back | [17.7-15], [17.7-16] |
| B08-4 | Languages on the text console | [6.5-14], [17.4-2] |
| B08-6 | Translations with their origin, and marked when a machine made them | [2.1-19] |
| B08-7 | A language is not a country | [17.4-2], [17.4-3]. Language, keyboard, and time zone are separate questions |
| B08-10 | Larger text and high contrast from the login screen on | [2.1-11] |
| B10-5 | Data about people stays where it is | [18.11-1] |
| B10-6 | Records that cannot be changed unnoticed | §18.10.1. The audit record can go to another machine |
| B11-3 | Never the word "accredited" | [18.10-13], [18.10-14] |
| B03-1 | Course laboratories that can be built again, without rights over the machine | [3.4.3-1], [3.4.3-4] |
| B03-2 | What the campus has: logins, printers, storage, a learning platform | [18.6-14]. Accounts from a directory. The learning platform runs in the browser, or as a service on a server of this system |
| B03-3 | Work stays when the machine or the course changes | [18.6-13]. The files of an account in one ordinary archive |
| B03-6 | Accessible, usable without a network, and in several languages | [2.1-26], [2.1-27] |
| B04-1 | Roles: parent, teacher, pupil, guest | [18.12-1], [18.12-5]. As limits that somebody sets for an account. The role itself decides nothing |
| B04-2 | Rules for ages, by country | [18.12-8] to [18.12-10]. No age and no identity document is asked for, kept, or passed on, in any country. James decided this, and it is not open to a proposal |
| B04-3 | What a parent can see, and what stays the child's | [18.12-2]. The limits permit or refuse, and do not watch |
| B04-4 | Several adults, several children, two households | [18.12-5]. More than one person can set limits |
| B04-5 | Limits that can be undone and never cost a child's work | [18.12-3], [18.12-4] |
| B05-1 | Old and cheap machines, and rooms without a network | [22.7-22], [22.7-25]. Lists and copies that work without a network |
| B05-3 | Seeing and helping the pupils' screens | [9.3-17]. Asked and shown |
| B05-4 | No advertising, no profile of a pupil | [22.7-21], [22.7-23] |
| B05-5 | Machines that are lent and come back | [18.6-13] |
| B06-1 | A list of courses, books, and libraries, by subject, level, and language | [22.7-20], [22.7-22]. The project's own first list names 94 sources, and 42 of them have not been looked at |
| B06-2 | Free to look at is not free to pass on | [22.7-25] |
| B06-3 | Copies for places without a network | [22.7-25]. The project Kiwix makes them, and each shows its date |
| B06-6 | No course looks like a degree | [22.7-25] |
| B07-1 | A course names its programs, and stays as it was when the year began | [3.4.3-1] |
| B07-2 | A teacher hands over a course without knowing Nix | [3.4.3-5] |
| B07-3 | How much a pupil's machine must download or compile | [3.4.3-3]. The first example would have compiled 206 packages, counted by the project |
| B07-4 | A program checks exercises | [3.4.3-7]. Plain words, no score, nothing sent |
| B08-1 | Letters for the common scripts, everywhere | [2.1-26]. Also at the login screen |
| B08-2 | Typing Chinese, Japanese, and Korean | [2.1-27]. With fcitx5 |
| B08-3 | Text from right to left, and joined letters | [2.1-26]. The toolkits do the work. The sample text shows whether it reaches the screen |
| B08-4 | Languages on the text console | [6.5-18]. English, where no font can do it |
| B08-5 | The keyboard layout is visible where a password is typed | [6.5-19] |
| B08-6 | Translations with their origin, and marked when a machine made them | [2.1-28] |
| B08-8 | A published list of what each language gets | [2.1-26]. The test of each script gives the list |
| B08-11 | Reading with the fingers (braille) | [2.1-29] |
| B08-11 | Reading with the fingers (braille) | §2.1. The interface that a screen reader uses is named (AT-SPI) |
| B09-1 | Drawing, circuits, measuring, and vehicle networks as one collection | [22.7-20] |
| B09-2 | A simulated car, for a room without one | [25.3-16] |
| B09-3 | Simulation and the real thing are never mixed up | [25.3-16] |
| B09-4 | Manuals and programs of a maker that cost money | [22.7-10], [22.7-11]. The school brings them. They are in no cache |
| B09-7 | No claim that a course gives a certificate | [22.7-25] |
| B10-1 | Literature, data, calculation, writing | [22.7-20]. One collection, with Zotero, Quarto, Jupyter, and LaTeX |
| B10-2 | A paper that can be calculated again years later | [3.4.3-6] |
| B10-3 | Honest words for how far a result can be repeated | [3.4.3-6] |
| B11-3 | Never the word "accredited" | [22.7-25] |
| B12-1 | A record of each experiment: program, data, machine, random numbers | [3.4.3-6] |
| B12-2 | To the last bit, within a difference, or by the same method | [3.4.3-6] |
| B12-5 | Formats that last | [3.4.3-6] |

### The rules in full

- **[0.9-19]** (checked in part) systemd code MUST NOT be executed: not as PID 1, not as a supervisor, not as a service,
  and not as a library that a running process calls
- **[1-12]** (not met) the way from the first program to the start of the services, the emergency shell, and the whole
  way down MUST work without the dynamic C library. The build MUST list every program on that way, and MUST fail if one
  is dynamic
- **[2.1-11]** (not met) An edition MUST provide all of these, or say in its release notes which it does not. A settings
  page MUST NOT be shown for something that is not there.
- **[2.1-19]** (not met) its texts MUST be translatable. A program for a shell keeps the parts that other programs read,
  such as codes and names of fields, the same in every language
- **[2.1-26]** (not met) a desktop edition MUST show Latin, Greek, Cyrillic, Arabic, Hebrew, Devanagari, Thai, Chinese,
  Japanese, and Korean without an empty box in place of a letter: at the login screen, in programs of both toolkits, and
  in the browser. A test MUST show a sample text of each script there and find a letter for each of its characters
- **[2.1-27]** (not met) a person MUST be able to type Chinese, Japanese, and Korean in programs of both toolkits, in
  the browser, and in an X11 program. The input method is part of the session, and MUST NOT need a part of systemd
- **[2.1-28]** (not met) a translation that a machine made MUST be marked as such, for the reader too, until somebody
  who speaks the language has read it
- **[2.1-29]** (not met) a screen reader of an edition SHOULD also be able to drive a braille display, on the desktop
  and on the text console
- **[3.4.3-1]** (not met) the folder MUST name its programs, with their versions fixed in a lock file. Using it MUST NOT
  change the generation or the machine declaration. Fetching its programs needs an account that may use the Nix daemon
  (§18.10). Once they are on the machine, every account MUST be able to use the folder without a privilege and without
  the daemon
- **[3.4.3-3]** (not met) beside a folder that this project publishes it MUST say how much a new machine downloads for
  it, and how many packages it has to compile. A version that the public cache does not have can turn a lesson into a
  night of compiling
- **[3.4.3-4]** (not met) it MUST be possible to put the folder and its programs on a removable disk with one command,
  and to use them from there on another machine with the same kind of processor and no network
- **[3.4.3-5]** (not met) the store (§22.7) MUST be able to install such a folder, so that a pupil or a teacher needs no
  terminal
- **[3.4.3-6]** (not met) a folder that holds a result of research, if this project publishes it, MUST name the
  hardware, the drivers, and the starting values of its random numbers. It MUST say how far it can be repeated: to the
  last bit, within a stated difference, or only by the same method
- **[3.4.3-7]** (not met) a program that checks a pupil's work, if this project publishes it, MUST run that work without
  a network and with a limit of time, and MUST say in plain words what differs from what was asked. It MUST NOT keep or
  send a score
- **[6.5-14]** (not met) its font MUST have the letters of the chosen language, as far as a font for the console has
  them, and a size that can be read on this screen. A person MUST be able to choose a larger one. The kernel's own font
  lacks letters of French, Polish, Russian, and many other languages
- **[6.5-18]** (checked in part) where no font for the console has the letters of the chosen language, as with Chinese
  or Arabic, the console MUST show its messages in English and MUST say why. It holds 512 characters at most and does
  not join letters
- **[6.5-19]** (not met) where a password is typed, on the console, at the login screen, and when a disk is unlocked,
  the screen MUST show which keyboard layout is in force
- **[8.2-1]** (met) an edition MUST be complete without any preset. It includes the desktop, a browser, and the everyday
  programs
- **[8.2-9]** (not met) a preset MUST be one of the collections of the store (§22.7), so that the installer and the
  store show the same programs
- **[9.3-17]** (not met) a program that lets somebody on another machine see or use the desktop MUST ask the person who
  sits at it, each time. While it lasts, the desktop MUST show who is connected, and the person MUST be able to end it
  with one action. For a machine where nobody sits, the operator MUST be able to allow it in the definition
- **[11.1-1]** (met) Where a rule depends on the audience, it MUST serve the strictest case and not the most common one.
  On a personal computer, a user who overrides a default MUST win. In a managed deployment the operator is not the user,
  and a value or a control MUST reach every account. §24.5 separates a default from a policy for this reason, and §9
  requires a surface to be where every account can find it.
- **[17.4-2]** (checked in part) the chosen language MUST be the language of the text console, the login screen, and the
  desktop. [6.5-18] has the exception for a console without its letters
- **[17.4-3]** (not met) the chosen keyboard layout MUST hold in the installer, when a disk is unlocked, on the console,
  at the login screen, and in the desktop. A layout that cannot type a password in ASCII is installed second, behind
  `us`
- **[17.7-2]** (checked in part) each edition MUST state the least memory and storage it needs, and the installer MUST
  refuse a machine that has less
- **[17.7-7]** (met) an unattended installation MUST be given a machine declaration. Without one the installer MUST
  refuse, because the accounts built into an edition have no password (§18.2)
- **[17.7-15]** (not met) a live medium MUST offer to erase a disk for good, as an action of its own and behind the gate
  of [17.7-12]
- **[17.7-16]** (not met) it MUST use the disk's own command for this where there is one. On an encrypted disk it MUST
  also destroy every copy of the key, and check that neither the passphrase nor the recovery key opens the disk
- **[18.2-9]** (met) a home directory MUST NOT be readable by another ordinary account
- **[18.3-2]** (checked in part) A package that this project makes itself, because nixpkgs lacks it, is built under the
  same rules. Where its source comes from MUST be recorded.
- **[18.3-24]** (not met) before a new revision of the build layer (SixOS and infuse) is used, all of its changes MUST
  be read, also those to code that runs only while a system is built. That code can change every program. The record of
  the update MUST say that it was done
- **[18.5-5]** (not met) a published image MUST come with a list of every package in it, with name, version, source,
  digest, and license, in SPDX or CycloneDX
- **[18.6-13]** (not met) an administrator MUST be able to remove an account together with everything that belongs to
  it, and MUST be offered beforehand to put its files into one ordinary archive. The system MUST then say which
  checkpoints and which backups still contain them
- **[18.6-14]** (not met) where accounts come from a directory service, the machine declaration MUST name it. A name
  that the service has MUST NOT be a local account too. Somebody who has logged in on this machine before MUST still be
  able to when the service does not answer
- **[18.10-13]** (not checked) a published text MUST NOT call the system secure, certified, or compliant without naming
  what was tested, by whom, and against which revision of which standard
- **[18.10-14]** (met) a standard such as CMMC certifies a company and never an operating system. A text that speaks of
  support for one MUST say that
- **[18.10-46]** (not met) a bootloader that starts unchecked files as long as no hash of its configuration is stored
  MUST NOT be signed without that hash. Limine up to 12.11.3 is one. Its configuration is then the same for every
  generation and names fixed places on the boot filesystem
- **[18.11-1]** (not met) a machine MUST NOT send a report about itself, the people who use it, or what they do, unless
  a person switched that on after being told what is sent and to whom. A request for the time or for a package is not
  such a report
- **[18.11-2]** (not met) a program of an edition that can do this MUST be shipped with it switched off
- **[18.11-4]** (not checked) installing, using, and updating the system MUST NOT need an account with any company
- **[18.12-1]** (not met) a limit MUST be shown to the person whose account it is, in plain words, with who set it and
  since when
- **[18.12-2]** (not met) the system MUST NOT report to whoever set a limit what the person does, reads, or writes. It
  MAY count the time that the limit is about, and both MUST see that number
- **[18.12-3]** (not met) a limit that ends a session MUST say so at least five minutes before, and MUST let the person
  save
- **[18.12-4]** (not met) setting, changing, or removing a limit MUST NOT change or remove a file of the account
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
- **[19.7-36]** (not met) on a BIOS machine the bootloader itself MUST hold the selection for one start. It MUST erase
  it before it starts the kernel, and MUST NOT change the structure of a filesystem for that
- **[19.11-1]** (not met) a person MUST be able to start any kept generation so that nothing which is written during
  that session is there after the next start
- **[22.7-10]** (not met) the catalog MUST have the license of the program, and of each part that has another one, such
  as pictures, music, or text. For each it MUST say where the license was read and when. A part without proof MUST be
  replaced or left out, or the program is not offered as complete
- **[22.7-11]** (not met) a program that is "free of charge" or "from its makers" MUST NOT be on an installation medium,
  because somebody may sell the medium. The project's cache MUST NOT hold a file of the kind "from its makers", and a
  test MUST ask the cache for each
- **[22.7-20]** (not met) a collection MUST be a file in the project's repository, with one line for each entry. The
  line has one honest sentence that says why it is there, and the date on which somebody looked at it
- **[22.7-21]** (not met) a collection MUST NOT be sorted by who paid, and MUST NOT show a score
- **[22.7-22]** (not met) it MUST be readable without a network
- **[22.7-23]** (not met) the page MUST say whether a program shows advertising, sells something, reports what a person
  does, or lets strangers talk to them. Where an entry is offered for children, by a collection or by its own words, the
  page MUST also say for which age it is made and how much a child has to read. It MUST name who says so: a rating body,
  the makers, or the person who chose the entry
- **[22.7-25]** (not met) a source for learning MUST say what it costs, what a person may do with it, and what they may
  not. A copy for use without a network MUST show its date. The list MUST NOT suggest that a source gives a degree where
  it does not
- **[24.5-2]** (met) a rollback of the system MUST NOT require a rollback of people's files. The two MUST be chosen
  separately, and a recovery MUST leave `/home` as it is unless a person asks otherwise. Somebody who repairs a boot is
  not thinking of the documents written since
- **[25.3-16]** (not met) a program or a course of this project that exists for a real machine and for a simulated one
  MUST show all the time which of the two it is. The simulated one MUST NOT need the group of the real one
- **[27.13-1]** (not met) a backup MUST contain the persistent domain (§27.2), or the part of it that the person chose,
  the machine declaration (§17.9), and what the machine keeps outside both: the passwords, the identity (§24.7.1), and
  the networks that it knows, except where [27.13-6] leaves these out. The list of [24.5-10] names their files

### Ideas of other files that are named here

- **B21-5**, in `wider-use-media.md`: One search over all services
- **B27-7**, in `wider-use-media.md`: NDI
- **B31-2**, in `wider-use-working.md`: An edition for routers
- **B34-6**, in `wider-use-working.md`: A promise of time for repairs
- **B39-3**, in `wider-use-working.md`: Points and a winner

## Part 8: the original chapters behind the ideas of parts 3 and 5

Written by other AI systems between August and December 2026. Nobody has checked every claim in them. Some have orders
to coding agents. They are quoted here and are not meant for you. Where one named an AI tool, it says "the agent" or
"the coding agent" here.

### 03-universities.md

About B03-5. From a proposal, and not checked by this project.

~~~~markdown
## 1. Mandate

Define how Saxum can serve as a practical academic computing platform for students, educators, departments, and institutions, with reproducible environments and supportable administration.

## 2. Scope context and boundaries

The discussion covered university use and integration rather than simply bundling educational applications. It contemplated institutional profiles and interoperable course and identity/data workflows. Existing campus systems remain authoritative unless an institution explicitly chooses otherwise.

## 3. Investigation and research tasks

- Map user journeys for students, faculty, lab technicians, librarians, accessibility staff, and central IT.
- Identify campus integration boundaries: identity/SSO, directory, LMS, student information systems, library services, storage, printing, device management, research compute, and endpoint security.
- Compare desktop/lab, BYOD, loaner device, virtual lab, kiosk, and remote-workstation deployments.
- Determine how course-specific environments can be delivered reproducibly without granting students broad host privileges.
- Research institutional procurement, support, accessibility, privacy, retention, and data residency constraints.
- Define how local data and course work survive profile changes, device replacement, and graduation.

## 4. Candidate requirements and design constraints

The following are requirements or design constraints to validate and refine against repository evidence and the project’s governing decisions:

- Institutional systems are integrated through documented, least-privilege interfaces; Saxum does not become an undocumented shadow SIS or LMS.
- Course and lab environments are versioned and reproducible, with explicit resource, network, and data permissions.
- Support managed and unmanaged devices without assuming the institution owns every endpoint.
- Accessibility, assistive technology, offline/low-bandwidth use, and multilingual needs are core design inputs.
- Provide clear separation between institutional policy, course configuration, and user preferences.
~~~~

### 05-schools.md

About B05-3, B05-6. From a proposal, and not checked by this project.

~~~~markdown
## 1. Mandate

Develop a coherent K–12 computing and learning environment that can be deployed in classrooms, school labs, libraries, and student take-home devices.

## 2. Scope context and boundaries

The prior scope included children’s education and school environments. This brief covers the operating environment and integration needs, not the unilateral creation of a complete curriculum or claims of educational efficacy.

## 3. Investigation and research tasks

- Map grade-band needs without assuming identical development across learners.
- Inventory classroom workflows: teacher presentation, shared screens, assignments, assessment, accessibility, collaboration, device checkout, and classroom management.
- Investigate district procurement, network filtering, identity management, device policies, student data privacy, and records retention by jurisdiction.
- Evaluate low-cost/older hardware and offline operation for schools with constrained connectivity.
- Define managed deployment, imaging, updates, repair, replacement, and secure device return.
- Research safe coding, science, media, and maker environments with sandbox boundaries.

## 4. Candidate requirements and design constraints

The following are requirements or design constraints to validate and refine against repository evidence and the project’s governing decisions:

- Age-appropriate defaults without hard-coded assumptions about every child.
- Strong separation between student, teacher, administrator, and guest privileges.
- Minimize collection of student data; avoid advertising, behavioral profiling, and unnecessary telemetry.
- Provide accessible interfaces, keyboard navigation, captions, screen-reader support, and language accommodations.
- Support classroom-scale provisioning and predictable recovery.
~~~~

### 06-learning-sources.md

About B06-5, B06-7. Turned down, whole or in part: B06-5. From a proposal, and not checked by this project.

~~~~markdown
## 1. Mandate

Create a curated, searchable map of legitimate educational sources, courses, lectures, textbooks, open educational resources, labs, and learning communities worldwide.

## 2. Scope context and boundaries

The discussion envisioned global access to university lectures and course material, including the possibility of auditing courses. Discovery must distinguish freely accessible materials, open licenses, enrollment-only resources, and content that is merely publicly viewable.

## 3. Investigation and research tasks

- Define source categories: universities, open courseware, MOOCs, public libraries, national education portals, scholarly repositories, OER repositories, vocational providers, museums, and public lectures.
- Establish metadata fields for subject, level, language, format, duration, accessibility, prerequisites, licensing, region, update date, and enrollment/certificate conditions.
- Design source verification, link health checks, stale-content handling, and duplicate reconciliation.
- Determine whether catalog metadata can be indexed or redistributed; separate metadata rights from content rights.
- Identify quality signals that do not falsely imply accreditation or institutional endorsement.
- Design discovery for low bandwidth, multilingual search, and offline catalog snapshots.

## 4. Candidate requirements and design constraints

The following are requirements or design constraints to validate and refine against repository evidence and the project’s governing decisions:

- Prefer authoritative sources and explicit license information.
- Never imply that a learner is enrolled, audited, credentialed, or certified merely because content is discoverable.
- Store provenance, retrieval date, canonical URL, source identity, and license evidence.
- Avoid scraping behind authentication or circumventing access controls.
- Allow users and institutions to curate local catalogs while preserving global identifiers.
~~~~

### 08-languages-and-access.md

About B08-4, B08-9. From a proposal, and not checked by this project.

~~~~markdown
## 1. Mandate

Make multilingual operation a system-wide capability, including discovery, educational content, input, assistive technologies, and culturally appropriate localization.

## 2. Scope context and boundaries

The Saxum educational scope includes global multilingual lectures and learning access. Language support must extend beyond translated menus: metadata, fonts, input methods, captions, transcripts, search, layout, and content rights matter.

## 3. Investigation and research tasks

- Inventory language and script support across boot, desktop, installer, applications, search, documents, subtitles, and accessibility tools.
- Define translation workflow, source strings, glossary, review, fallback, and contribution attribution.
- Assess right-to-left layout, bidirectional text, complex scripts, font fallback, IME/input methods, and locale-specific formats.
- Plan captions, transcripts, audio description, and translation metadata for media.
- Explore translation assistance with human review, confidence labels, and source preservation.
- Prioritize languages transparently using reach, underserved needs, partner capacity, and maintenance feasibility.

## 4. Candidate requirements and design constraints

The following are requirements or design constraints to validate and refine against repository evidence and the project’s governing decisions:

- No machine translation should silently replace source text or be presented as authoritative without labeling.
- Preserve original content and identify translation provenance/version.
- Use standard localization formats and upstream translation systems where viable.
- Accessibility and script rendering must be tested on real representative content.
- Avoid reducing localization to geographic stereotypes or assuming one language per country.
~~~~

### 09-trades-and-cars.md

About B09-5. From a proposal, and not checked by this project.

~~~~markdown
## 1. Mandate

Design reproducible vocational-learning profiles that support hands-on trades, technical instruction, diagnostics, safety training, and industry-recognized learning evidence.

## 2. Scope context and boundaries

The Saxum educational scope explicitly includes vocational education and automotive instruction. The brief should treat automotive as a concrete validation domain while keeping the model extensible to electrical, manufacturing, construction, IT, healthcare support, and other regulated fields.

## 3. Investigation and research tasks

- Map classroom, workshop, apprenticeship, remote theory, and assessment workflows.
- Identify required tools and content types: CAD, simulation, wiring diagrams, diagnostic software, service manuals, parts catalogs, measurement, safety procedures, and equipment interfaces.
- Determine licensing and access restrictions for proprietary service information and vendor diagnostic tools.
- Investigate hardware interfaces and isolation requirements for connecting to vehicles, industrial controllers, and training equipment.
- Define competency evidence, instructor sign-off, practical assessment, and work-placement records.
- Identify jurisdiction-specific safety and credential authorities; do not imply Saxum grants trade licenses.

## 4. Candidate requirements and design constraints

The following are requirements or design constraints to validate and refine against repository evidence and the project’s governing decisions:

- Safety-critical tasks require validated content, clear warnings, and instructor oversight where appropriate.
- Separate simulation from real equipment and make the mode unmistakable.
- Do not facilitate unauthorized access to vehicles or industrial systems.
- Protect proprietary manuals, customer data, and diagnostic logs.
- Course profiles should reproduce approved software and known-good lab configurations.
~~~~

### 11-certificates-and-standards.md

About B11-1. Turned down, whole or in part: B11-1. From a proposal, and not checked by this project.

~~~~markdown
## 1. Mandate

Define a standards-based interoperability strategy for course delivery, learner records, credentials, identity, and institutional recognition while clearly separating technical compatibility from accreditation.

## 2. Scope context and boundaries

The defined Saxum scope explicitly includes standards-based institutional integration. Candidate standards mentioned in the discussion inventory include LTI, Common Cartridge, OneRoster, EduAPI, Open Badges/CLR, and W3C Verifiable Credentials. Their current versions, adoption status, governance, scope, and legal implications must be researched rather than assumed.

## 3. Investigation and research tasks

- Verify the current status, version, ownership, licensing, and conformance requirements of each candidate standard.
- Map use cases to standards: tool launch, course package interchange, roster/synchronization, education API, badges/credentials, identity, and verifiable claims.
- Determine which standards are mature and appropriate for implementation versus future compatibility.
- Research accreditation agencies and jurisdictional authorities; distinguish accreditation of an institution/program from a platform feature.
- Define issuer, holder, verifier, revocation, expiration, correction, and privacy models for credentials.
- Assess interoperability with existing LMS/SIS systems and institutional procurement requirements.

## 4. Candidate requirements and design constraints

The following are requirements or design constraints to validate and refine against repository evidence and the project’s governing decisions:

- Implement standards only where they solve a defined use case and can be tested against conformance requirements.
- Never label a course, certificate, or Saxum installation accredited absent authoritative evidence.
- Credential data should be minimal, user-portable, verifiable, and revocable/correctable where appropriate.
- Avoid centralizing identity or academic records unnecessarily.
- Document version support and migration.
~~~~
