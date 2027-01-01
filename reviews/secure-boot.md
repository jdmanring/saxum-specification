# Secure Boot

`secure-boot.md`, made on 2027-01-01 from draft 0.14 of the specification.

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

A computer that starts only software that somebody trusted has signed, that measures what it started, and that can still
be repaired.

**Decided for this subject:**

- The rules are in §18.10 and §25.11. Nothing of it is built, and Secure Boot has to be off today.
- The owner of a computer uses their own keys. Having our own programs signed with Microsoft's key is not planned: the
  review asks for an organization and an expensive certificate.
- A published generation is one signed file with kernel, early system, and command line. Limine shows the menu and
  starts these files, and the firmware checks them. Nobody who takes the system as published needs a private key on the
  computer ([18.10-42] to [18.10-49]).

**What the editor thinks:**

- **I was wrong about SB-5**, one signed file with kernel, early system, and command line. I had put it aside because I
  thought that Limine would then lose its menu, the one trial start, and old computers. It loses none of them: it can
  start such a file like any other entry. The proposal was right.
- **It works with Limine as it is**, with a menu that never changes: it names fixed places, and the firmware checks the
  file that lies there. Such a menu cannot show the version of a system. The next Limine, 13, refuses unchecked files by
  itself, so its menu can change and show versions. Both were tried in a virtual machine with real signatures.
- **A kernel must never be signed alone** ([18.10-48]). With either Limine, the kernel was signed and the initramfs it
  starts with was not. With the newer one it even reported that Secure Boot was on. What else do we sign, or trust, that
  opens such a door?
- **Microsoft's key (SB-2):** in my judgment the review and the certificate are too much for a project of one person.
  Without it, the hardest step is left to the person who knows the least. I have no good answer to that.
- **None of this is built.** So the most useful rebuttal is one that makes the first step smaller.
- **What would change my mind:** a small distribution that does this with one or two people, and how.

## Part 2: questions of the project

- **The first visit to the menus of the firmware** is the hardest step for a person. How do other systems make it
  bearable without Microsoft's key, and how many makers support "setup mode" properly?
- **Going back to an old system with a known flaw**: how can the bootloader refuse it without a second copy of the list
  of systems? [18.10-44] asks for it, and the list in the firmware is short. Shim and GRUB use generation numbers inside
  each program for this (SBAT). Can Limine or the firmware compare such a number without shim? Would a counter in the
  security chip do?
- **Signatures that a quantum computer cannot forge**: which firmware can check one today?
- **Which measurements to rely on**, and what happens to a disk key when the firmware is updated.

## Part 3: open ideas

Good, and work on them helps now:

| idea | what it is | what is missing |
|---|---|---|
| SB-20 | Games with cheat protection, and a machine that can prove what it runs | A game that accepts such a statement from a Linux system, and measured boot. The owner's own server could ask the owner's machine earlier. First step: a small program that shows a code at the start, to compare with one on the phone, in a virtual machine |

Not in this form. Only an answer to what stands behind **To remove** helps:

| idea | what it is | the objection |
|---|---|---|
| SB-2 | Four ways to use it: with Windows, with own keys, for developers, for companies | §18.10. A mode with Microsoft's key. For it: nobody would have to visit the menus of the firmware. Against it: the review asks for an organization and an expensive certificate, and the usual signed starter refuses our bootloader. Kept: Microsoft's keys stay beside the owner's ([18.10-24]). **To remove:** Find a way that needs no organization and no certificate, and that still starts our bootloader, Limine |

## Part 4: waiting

None.

## Part 5: turned down

The editor's judgment, with what speaks for each and against it. Rebut it where it is wrong.

None.

## Part 6: given to another project

None.

## Part 7: what the specification has already

| idea | what it is | where |
|---|---|---|
| SB-1 | Secure Boot is a chain, and each link is written down | §18.10, §25.11 |
| SB-2 | Four ways to use it: with Windows, with own keys, for developers, for companies | §18.10. With the owner's own key |
| SB-3 | Each key has a job, a replacement, and a way to withdraw it | [18.10-6], [18.3-14] |
| SB-4 | The machine that builds never holds the most important keys | [18.10-6], [18.3-14] |
| SB-5 | Kernel, early system, and command line in one signed file | [18.10-42] to [18.10-49], §25.11. For every published generation. The earlier judgment was wrong: Limine keeps its menu and the one trial start, because it can start such a file |
| SB-6 | The command line of the kernel cannot be changed unnoticed | §18.10. The command line is in the configuration that the signature covers |
| SB-7 | The early system is checked too | §18.10 |
| SB-8 | All this works without systemd | §0.9, §5.1 |
| SB-9 | The security chip records what was started | §18.10. Measuring is required |
| SB-10 | The security chip can keep secrets, and nobody has to use it | [25.9-3] |
| SB-11 | The encrypted disk opens by chip, by password, or by a spare key | [25.9-2], [25.9-3] |
| SB-12 | An update never damages the system that works | §0.8, §19.7 |
| SB-13 | Going back works with Secure Boot on | §18.10, [19.8-4] |
| SB-14 | A system with a known flaw can be kept from starting | [18.10-7] |
| SB-16 | Somebody else can build the same files and compare | [18.3-1], §14 |
| SB-18 | A list of attacks, and what the system does against each | §18.1. Who might do harm, and what answers it |
| SB-20 | Games with cheat protection, and a machine that can prove what it runs | [22.7-7]. The catalog says what is known to work |
| SB-22 | The bootloader Limine, and what it means for signing | §5.1 |
| SB-26 | Documentation for beginners, for experts, and for security engineers | [14-3], §18.1. The user guide for everybody, and this specification for whoever examines the security |
| SB-2 | Four ways to use it: with Windows, with own keys, for developers, for companies | [18.10-37]. What a person does before the first start, when Secure Boot is on |
| SB-3 | Each key has a job, a replacement, and a way to withdraw it | [18.3-34], [18.3-35] |
| SB-3 | Each key has a job, a replacement, and a way to withdraw it | [18.3-42], [18.3-43], [18.3-44], [18.3-45]. The withdrawal itself, and not only a text about it |
| SB-6 | The command line of the kernel cannot be changed unnoticed | [18.10-35]. Without Secure Boot the editor of the boot menu is switched off, where the console is closed too |
| SB-9 | The security chip records what was started | [25.9-8]. §18.10 names the measurements, with a reason for each |
| SB-11 | The encrypted disk opens by chip, by password, or by a spare key | [25.9-10] |
| SB-11 | The encrypted disk opens by chip, by password, or by a spare key | [25.9-7], [25.9-9]. A chip that opens the disk is no help while a root shell stands open, or while a thief can exchange the disk |
| SB-14 | A system with a known flaw can be kept from starting | [18.10-26], [18.10-27]. Also for an old bootloader that is copied back |
| SB-14 | A system with a known flaw can be kept from starting | [18.10-38]. And a test that the refusal works |
| SB-15 | Every boot file says where it comes from | [18.10-9], [18.10-10], [18.10-12] |
| SB-16 | Somebody else can build the same files and compare | [18.3-29], [18.3-30] |
| SB-17 | A command that says whether the protection works | [18.10-9], [18.10-10], [18.10-12] |
| SB-17 | A command that says whether the protection works | [18.10-30], [18.10-31], [18.10-32]. Also the ways back, and that it is the machine's own word |
| SB-17 | A command that says whether the protection works | [18.10-36]. And whether the disk is encrypted, and what opens it |
| SB-18 | A list of attacks, and what the system does against each | [18.1-2], [18.1-3]. What is left when the protection fails |
| SB-19 | A person can switch Secure Boot on without knowing its terms | [18.10-19], [18.10-20] |
| SB-19 | A person can switch Secure Boot on without knowing its terms | [18.10-24]. And the warning that a wrong step can damage the machine for good |
| SB-20 | Games with cheat protection, and a machine that can prove what it runs | [18.10-16]. A machine says only what is true about itself |
| SB-21 | The whole life of the keys is tested in a virtual machine | [18.10-34]. The cases that have to be carried out in a virtual machine |
| SB-21 | The whole life of the keys is tested in a virtual machine | [18.10-38]. And that a stopped system, and an old key, are refused |
| SB-23 | The tool for repair works while Secure Boot is on | [18.10-28], [5-8], [5-10], [5-11]. The machine makes its own repair stick, and the stick checks itself |
| SB-23 | The tool for repair works while Secure Boot is on | [5-13], [5-14]. And an entry in the boot menu, for whoever has no stick |
| SB-24 | A plan for the worst: keys lost, the firmware forgets, the boot disk is damaged | [18.10-21] |
| SB-24 | A plan for the worst: keys lost, the firmware forgets, the boot disk is damaged | [18.10-34]. The plan is carried out, by the words of the guide |
| SB-25 | A change of a key or of the start is confirmed first and recorded | [18.10-19], [18.10-20], [18.10.1-14] |
| SB-27 | A list of the machines on which it was tried, and what worked | [14-30]. Others can add their machines with one report |
| SB-28 | The kernel loads only its own modules, and root cannot change the kernel | [18.10-39]. A deployment can turn it on |

### The rules in full

- **[0.9-19]** (checked in part) systemd code MUST NOT be executed: not as PID 1, not as a supervisor, not as a service,
  and not as a library that a running process calls
- **[1-12]** (not met) the way from the first program to the start of the services, the emergency shell, and the whole
  way down MUST work without the dynamic C library. The build MUST list every program on that way, and MUST fail if one
  is dynamic
- **[5-8]** (not met) a live medium MUST compare its system image with a digest that its boot menu carries, before or
  while it reads the image. When they differ it MUST stop and say so. This finds a medium that was written badly. Where
  the menu is signed (§18.10), it also finds an image that somebody exchanged
- **[5-10]** (not met) with Secure Boot (§18.10), a live medium MUST be able to put back a boot file that the owner's
  key has signed before. For a new one it MUST ask the person for the key. It MUST NOT use a key that it finds on the
  disk without asking. It MUST NOT put back a file whose menu can start a generation that was stopped ([18.10-7]),
  unless it names that generation and the person confirms it
- **[5-11]** (not met) it MUST also be tested on a disk that somebody has changed so that the medium runs or trusts
  something from it
- **[5-13]** (not met) an installed disk SHOULD have an entry in its boot menu that starts this tool without the root
  filesystem, for a person who has no medium at hand. It offers the same actions under the same rules. Where the boot
  filesystem has no room for it, the installer MUST say so and offer to write a medium
- **[5-14]** (not met) on a machine that refuses the open console ([18.10-3]), this entry MUST ask for the recovery key
  of the disk before it shows or changes anything. Where the disk is not encrypted, nothing outside the root filesystem
  can check who asks. Such a machine MUST NOT have the entry: the installer does not add it, and a generation that
  refuses the console removes it. The person MUST be told that a live medium offers the same repairs
- **[8.2-1]** (met) an edition MUST be complete without any preset. It includes the desktop, a browser, and the everyday
  programs
- **[14-3]** (not met) every edition MUST carry the user guide with every chapter that applies to it
- **[14-30]** (not met) the project MUST publish a list of the machines on which the system was tried: the model, the
  version of its firmware, and the release. For the start, Secure Boot, the security chip, graphics, network, sound, and
  sleep it says whether each worked, failed, or was not tried. The reports of [9.2-14] and [18.10-30] name the machine
  and its firmware, so that others can add theirs. What worked, a person adds
- **[18.1-2]** (met) for each row of the first table it MUST be said what still protects the person when its answer
  fails, or that nothing does
- **[18.1-3]** (not met) where something is said to protect still, a test MUST switch the answer off, make the attack,
  and show what held
- **[18.3-1]** (not met) All system packages, an AUR-translated one among them, MUST be built in the Nix sandbox,
  reproducible, and hash-verified. An AUR-translated package is also rebuilt into the Nix store, and never executed
  directly from a PKGBUILD
- **[18.3-14]** (not met) The private half of a key that others trust MUST have a recorded custody arrangement: where
  the copies are, who may read them, how a copy is checked without printing it, and how to recover. A backup alone is
  not that.
- **[18.3-24]** (not met) before a new revision of the build layer (SixOS and infuse) is used, all of its changes MUST
  be read, also those to code that runs only while a system is built. That code can change every program. The record of
  the update MUST say that it was done
- **[18.3-29]** (not met) for each package of a release it MUST be recorded whether it was built twice with the same
  result, built twice with a difference whose cause is known, built twice with one that is not, or built once
- **[18.3-30]** (not checked) a package that was built once MUST NOT be called reproducible
- **[18.3-34]** (not met) before a key that others trust is used for the first time, it MUST be written down what
  happens when it is lost and what happens when it is stolen: who is told, how installed systems learn the next key, and
  what they do with what the old one signed
- **[18.3-35]** (met) an installed system MUST be able to trust two keys at once, so that one can replace the other
- **[18.3-42]** (not met) every installed system MUST carry the public half of an *emergency key*. That key signs only
  one kind of message: do not trust this key any more, and trust that one. The public half of every key that such a
  message names MUST be carried inside the message. A key that is added in any other way comes in an update, and the
  thief can sign updates
- **[18.3-43]** (not met) the private half of the emergency key MUST NOT be on a machine that is ever connected to a
  network
- **[18.3-44]** (not met) a system that reads such a message MUST stop accepting what the withdrawn key signed, and MUST
  accept the key that the message names in its place. It MUST tell the person, and MUST name the installed packages that
  only the withdrawn key vouches for
- **[18.3-45]** (not met) before each release a withdrawal MUST be carried out with test keys, and then an update that
  only the new key has signed. One of the machines in this test MUST receive only the second of two messages
- **[18.10-6]** (checked in part) the project's build machines MUST NOT hold an owner's key
- **[18.10-7]** (not met) it MUST be possible to stop an older generation with a known flaw from booting, even while its
  files are still in the store
- **[18.10-9]** (not met) one command MUST report every row of the table of postures above and of the table in §18.10.1
  for the running machine: what is declared, what is in force, and where the two differ. A value that was not read MUST
  be shown as unknown and never as good
- **[18.10-10]** (not met) it MUST say what the machine started: the generation, the signed boot file with its digest
  and who signed it, whether the signature is valid now and the stored hash is right now, the kernel, and the initramfs
- **[18.10-12]** (not met) the report MUST also exist in a form for programs (§9)
- **[18.10-16]** (met) a machine MUST NOT claim to be another operating system, or to be in a state that it did not
  measure
- **[18.10-19]** (not met) a person MUST be able to turn Secure Boot on from the control center (§9). It says what to do
  in the menus of the firmware, in words that need no knowledge of keys. Afterward it shows whether Secure Boot is in
  force, is off, or will be in force after the next start
- **[18.10-20]** (checked in part) an action that changes a key in the firmware, or turns Secure Boot off, MUST say
  beforehand which systems may no longer start
- **[18.10-21]** (not met) The user guide (§14) MUST say what happens, and what a person does, when the firmware forgets
  the keys, when the owner's key is lost or stolen, when the security chip fails, and when the boot filesystem is
  damaged.
- **[18.10-24]** (not met) when the owner's key is added, the keys that the maker of the machine put there MUST stay,
  those of Microsoft included, of every year. The firmware of some graphics cards and laptops is signed with them.
  Removing them MUST be an action of its own, and MUST say that the screen may stay dark and that the machine may be
  damaged for good
- **[18.10-26]** (not met) a generation that is stopped ([18.10-7]) MUST be missing from the menu, and from every menu
  that is signed afterward
- **[18.10-27]** (not met) an older bootloader that was signed with its own older menu can still start what is in that
  menu. While one can start a generation that was stopped, the report MUST say so, and a person MUST be able to have the
  firmware refuse that bootloader. That changes what the chip measures ([25.9-10]). Where the chip cannot be prepared,
  the action MUST say that the next start asks for the passphrase, and MUST have the person type it once before it goes
  on
- **[18.10-28]** (not met) a machine with Secure Boot MUST offer to make a repair medium that starts on it while Secure
  Boot stays on: the published medium, signed with the owner's key. It MUST offer this when a person turns Secure Boot
  on
- **[18.10-30]** (not met) it MUST also show the version of the firmware, and the date of the firmware's list of
  programs that it refuses
- **[18.10-31]** (not met) it MUST show which ways back exist at this moment, and when each last started
- **[18.10-32]** (not met) it MUST say that it is the word of the machine itself, and that somebody who is root can
  change it
- **[18.10-34]** (not met) Each of these cases MUST have been carried out in a virtual machine by the words of the
  guide, before a release that supports Secure Boot. What the guide did not say MUST be added.
- **[18.10-35]** (not met) a deployment that refuses the open console MUST also switch off the editor of the boot menu,
  with Secure Boot and without. Whoever can change the command line can start a root shell. The user guide MUST say what
  a person does instead when a start needs another setting
- **[18.10-36]** (not met) it MUST show for each filesystem and for swap whether it is encrypted, and what opens it: the
  passphrase, the recovery key, or the security chip. It MUST show whether the machine has such a chip, whether the
  start was measured, and which measurements the disk's key depends on
- **[18.10-37]** (not met) where the medium is offered, and in the first chapter of the user guide, it MUST be said that
  the medium does not start while Secure Boot is on, as it is on most new computers. It MUST say what the screen shows
  then, how to switch it off, and that another system on the machine may ask for its recovery key after this change.
  Where the installed release starts with Secure Boot on, it MUST say how to switch it on again, and otherwise that it
  has to stay off
- **[18.10-38]** (not met) before such a release it MUST also have been shown there that a generation which was stopped
  ([18.10-7]) does not start, that a bootloader which the firmware was told to refuse ([18.10-27]) does not start, and
  that after a change of the owner's key the system starts with the new one and a bootloader signed with the old one is
  refused
- **[18.10-39]** (not met) a deployment with Secure Boot MUST be able to have the kernel refuse every module that does
  not belong to its generation, and every change of the running kernel by root. What stops working then, such as
  hibernation, MUST be said before it is turned on. A test MUST show that a foreign module is refused and that the
  graphics driver of the edition loads
- **[18.10-42]** (not met) While Secure Boot is on, the bootloader MUST start only what was checked, in one of these two
  ways. With a signature on the bootloader alone it starts and checks nothing that it loads.
- **[18.10-43]** (not met) a machine that takes the system as it was published ([19.3-2]) MUST be able to run with
  Secure Boot on without any private key on it. The project signs the bootloader and the file of each published
  generation. The owner enrolls the public half
- **[18.10-44]** (not met) a published generation that is stopped ([18.10-7]) MUST be refused by the firmware or the
  bootloader, and not only be missing from the menu. Otherwise whoever can write to the boot filesystem can put its
  signed file back. The firmware has a list of files that it refuses. A new entry in it has to be signed, so the project
  publishes one with the release that withdraws a generation. How many entries that list can hold differs between
  machines, and nobody here has measured it
- **[18.10-45]** (not met) a bootloader MUST take the command line and the initramfs from inside the signed file that
  carries them, and from no other source. Whoever can change the menu, or add an entry to that of the firmware, can hand
  others over, and a command line can start a shell as root
- **[18.10-46]** (not met) a bootloader that starts unchecked files as long as no hash of its configuration is stored
  MUST NOT be signed without that hash. Limine up to 12.11.3 is one. Its configuration is then the same for every
  generation and names fixed places on the boot filesystem
- **[18.10-47]** (not met) such a fixed configuration has places for two generations, one of them FALLBACKBOOT, and an
  entry for [20.5-3] with each. Which one is the default MUST be stored outside the configuration, and the menu or the
  screen after it MUST show which generation starts
- **[18.10-48]** (not met) a kernel MUST NOT be signed by itself, neither by the project nor on the owner's machine.
  Whoever can change the menu can give a signed kernel an initramfs of their own, which then runs as root. With a
  bootloader that checks the kernel, the kernel even reports that Secure Boot is on
- **[18.10-49]** (not met) Where the firmware checks one joined file ([18.10-42]), the key of the disk MUST also depend
  on the record of that file. No other record says which generation started, so the chip would open the disk for a
  stopped one too, which has a valid signature.
- **[18.10.1-14]** (not met) so MUST these: a refused use of `doas` or of polkit, a change of generation, a restore, a
  change of a key that the system trusts, and a change of the state of Secure Boot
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
- **[19.8-4]** (met) CURRENT_SYSTEM, NEXTBOOT, and FALLBACKBOOT MUST NOT be removed, whatever the number says. They can
  all be one generation
- **[22.7-7]** (not met) the catalog MUST say what is known to work here. The words "Nix", "generation" and "AUR" MUST
  NOT appear in it (§17.8)
- **[25.9-2]** (not met) the installer MUST give the person a recovery key, separate from the passphrase, and MUST say
  that without either the data is lost
- **[25.9-3]** (not checked) a security chip MAY open the disk. It MUST NOT be the only way
- **[25.9-7]** (not met) a machine whose disk opens without a passphrase MUST NOT offer a shell without a password: not
  on the text console, not from the initramfs, and not through an entry of the boot menu. Whoever steals it only has to
  switch it on. Such a shell MUST accept the recovery key of the disk, so that the owner keeps a way in when no service
  starts
- **[25.9-8]** (not met) the chip MUST give the key only for the measurements that §18.10 names
- **[25.9-9]** (not met) once the initramfs hands over to the system, the chip MUST NOT give that key again before the
  next start, whether or not it was the chip that opened the disk. Otherwise somebody can put in a disk of their own
  with the expected label, open it with their own passphrase, and ask the chip for the real key. This MUST be tested
  with an exchanged disk
- **[25.9-10]** (not met) every action that changes what the chip measures MUST prepare the chip before the next start:
  an update, the confirmation of a generation, a change of the boot menu, and a change of the firmware's keys or lists.
  It MUST do so for each start that can come next: the new generation, the same one after it is CONFIRMED, and
  FALLBACKBOOT. If that fails, and for any other entry of the boot menu, the passphrase is asked for, or the recovery
  key where [5-14] demands it, and the screen MUST say why

## Part 8: the original chapters behind the ideas of parts 3 and 5

Written by other AI systems between August and December 2026. Nobody has checked every claim in them. Some have orders
to coding agents. They are quoted here and are not meant for you. Where one named an AI tool, it says "the agent" or
"the coding agent" here.

### secure-boot.md, chapter 3: Secure Boot Modes

About SB-2. From a proposal, and not checked by this project.

~~~~markdown
# 3. Secure Boot Modes

Support multiple operating modes.

## 3.1 Interoperability Mode

Designed for ordinary consumer machines.

Possible trust path:

```text
UEFI
 ↓
existing Microsoft-trusted infrastructure
 ↓
Saxum boot component
 ↓
Saxum signed kernel/UKI
```

This maximizes compatibility with machines shipped with Microsoft keys.

Do not unnecessarily remove Microsoft's trust database from consumer systems.

---

## 3.2 Owner-Controlled Mode

For users who want complete control.

Example:

```text
UEFI
 ↓
User Platform Key
 ↓
User KEK
 ↓
Saxum signing key
 ↓
Saxum boot artifact
```

The user should be able to generate and own the relevant keys.

No Saxum server should possess the private key controlling a user's personal machine.

---

## 3.3 Developer Mode

Permit rapid local development without destroying the production security architecture.

Developer workflows should support:

* local signing
* test certificates
* disposable keys
* development UKIs
* local Secure Boot enrollment
* automatic regeneration

But development keys must be clearly distinguishable from production keys.

---

## 3.4 Enterprise/Institutional Mode

Support organizations that want their own trust root.

Example:

```text
Organization PK
       ↓
Organization KEK
       ↓
Saxum artifact-signing authority
       ↓
approved Saxum builds
```

This is particularly valuable for controlled fleets.

---
~~~~

### secure-boot.md, chapter 29: Anti-Cheat Compatibility

About SB-20. From a proposal, and not checked by this project.

~~~~markdown
# 29. Anti-Cheat Compatibility

One practical goal is compatibility with software that demands modern Windows-style hardware security properties.

However, **do not compromise Linux architecture simply to satisfy one anti-cheat implementation**.

Saxum should provide genuine:

* UEFI Secure Boot
* TPM 2.0 support
* measured boot
* standardized EFI artifacts
* normal hardware trust infrastructure

rather than attempting to spoof security state.

If a proprietary anti-cheat rejects Linux because it specifically requires a Windows environment, that is a compatibility issue—not something Saxum should solve by lying about its security state.

---
~~~~
