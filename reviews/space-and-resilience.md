# Space systems and resilience

`space-and-resilience.md`, made on 2027-01-01 from draft 0.14 of the specification.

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

A strategy for systems that must keep working under attack, without a network, or with broken parts: from a ground
station to a spacecraft. It is version 6, by its own status line.

**Decided for this subject:**

- What helps an ordinary computer is in the specification: recovery without a person, a second opinion on what was
  built, keys that can be withdrawn, tests that ask what a person can still do.
- Flying with Linux in place of a real-time system is not planned. Those systems are small enough to be proven.
- Secret work is not planned. It needs a company and cleared people.
- A closed server, without everything that nobody needs while it runs, is the only goal for outside work. Whether and
  when it is published is for the owner to decide.

**What the editor thinks:**

- **The closed server is the useful half**, also for people who never think of space. The spacecraft is a different
  trade.
- **I turned down flying with Linux** (space-52), because the systems that do it are small enough to be proven. That
  reason is narrower than it sounds. Linux flies already where failure is accepted, as in small satellites. If you can
  name such a use that one person could test on a desk, I would look again.
- **The model of the transaction (space-72) is the best first step in the whole package.** It needs no hardware, and it
  can find a mistake in my rules before anybody has written the program.
- **Where I may be wrong:** I dropped whole chapters because nobody here has the machine. A chapter may hold a rule that
  an ordinary computer needs. Name one that I missed.

## Part 2: questions of the project

**The closed server** is the only goal: a small server without everything that nobody needs while it runs. It is called
"closed", and never "secure" or "high assurance". One person can answer each question below in a day or two. An answer
names its evidence.

- **What can go?** From its source, our server contains these parts that no service there uses. Accounts and login files
  of the desktop. Font settings, and a directory for X11. The Nix daemon with its build accounts, and git. Tools for a
  person: vim, less, man, htop, strace, readelf, patchelf. The languages of the whole world. Wi-Fi programs, and
  firmware for sound, television, and old Wi-Fi cards. The guest agent of a virtual machine, and a self-test at each
  start. A kernel made for desktops. For each: what breaks without it, and who would miss it on the day something fails?
- **How is a server without Nix updated?** Today the machine fetches a release with Nix, checks the signatures, and
  starts the new system once on trial. If it does not reach a working login, the next start is the old system. NixOS has
  a profile for appliances that switches Nix off and says "The system cannot be rebuilt". Compare at least three ways:
  Nix without its daemon, a whole image beside the old one, and a store that another machine writes. For each: what
  checks the signature, what happens when the power fails, and how does one go back?
- **How small can the network part be?** Remote login needs only an address. Our server gets it from NetworkManager,
  which brings D-Bus, polkit, and a watchdog with it. What is the smallest replacement for a server on a cable, with a
  fixed address and with DHCP, on a system with s6 and without systemd?
- **The transaction of §27.4 as a small model.** The rules are [27.4-1] to [27.4-25]. Those about space are [27.5-1] to
  [27.5-10], and those about checkpoints are [27.8-1] to [27.8-17]. What a return may change is in [27.2-1]. A program
  tries every order of the steps, with a loss of power at each. Show that [27.4-5] holds, or the shortest sequence that
  breaks it. Then try two faults at once ([27.4-22]). Any free modeling language will do. Send the model, the command
  that runs it, and what it leaves out. This is the most useful first step in the package.
- **Failures that hit two parts at once.** We know these. Every way back uses the same boot partition, bootloader, and
  menu ([19.7-18] to [19.7-20]). The system, its older versions, and the logs that explain a failure lie in one
  filesystem on one disk. Remote login stops when the network service or D-Bus does. One computer builds everything.
  Which pairs are missing? For which of them is there a repair that a small server can afford?
- **Which programs read data from strangers?** On our server: the SSH server, NetworkManager with its DHCP client,
  dnsmasq, chrony, Nix with curl, and the drivers for filesystems and USB. For which of them does a program in a
  language with safe memory do the same work, is maintained, and runs without systemd?
- **What can a person still do?** Design one test each for a virtual machine without a network, with a full disk, and
  with a dead network service. The only ways in are remote login and the console. What must still work, and how does the
  test see it?
- **Which ways in for testing remain open?** Our server always writes to a serial line, and its emergency shell opens
  there. [6.5-12] wants such a line only as a setting, for a machine without a screen. Which such ways does a small
  Linux server have, which can be closed, and what does a person lose with each?

## Part 3: open ideas

Good, and work on them helps now:

| idea | what it is | what is missing |
|---|---|---|
| space-2 | As few parts as possible that have to be trusted | §18.10. A closed server without everything that nobody needs while it runs. The list of what the server contains and no service uses does not exist yet: it is the first step, and saying for each part whether it can go comes after it. It waits for confined services (§25.15) and for James |
| space-7 | Nobody in a control room has direct power | §18.10. The useful half for one person: a second factor for what cannot be undone, such as erasing a disk. Asking for the second factor waits for [18.10-17]. The list of such acts does not. First step: that list, beginning with erasing a disk [17.7-15], new firmware [20.4-6], and deleting a generation (§27.8) |
| space-11 | Tests ask what a person can still do, and not how many flaws there are | What a person can still do while a service is down or the network is gone. First step: one test for each that is easy to make in a virtual machine: no network, a full disk, no sound service |
| space-42 | Two parts that fail for the same reason are not two | [18.3-29]. A second builder that has to agree before a package is signed. The builder itself waits for a second machine. What can be done now: say which packages of a small server are known not to build the same twice, and why |
| space-66 | Which parts are written in a language with safe memory | The project's list of components. For the programs of others: where two do the same work, the safer one. First step: for the programs of a small server that read data from strangers, which are named in the hand-out, say where a safer one does the same work |
| space-72 | Small critical parts are proven correct | §27.4. A small model of the transaction, in which a program tries every order of steps and interruptions. An agent can write it, so nobody has to learn the method first. First step: §27.4 as such a model, before the program exists, with a stop at each of the points that its conformance text names |
| space-74 | Ways in for testing are closed on a machine in use | [6.5-12], [16-1]. The serial line, which opens only where a machine names it, and the mark that opens a test machine. First step: a list of every such way in on a small server, and what each one is for |

## Part 4: waiting

| idea | what it is | for what |
|---|---|---|
| space-20 | Which tests a change makes necessary again | The project's own plan, stage 5. When the register of rules has its checks. Nix knows it already for tests that are builds. First step: the list of these |
| space-31 | Evidence in a form for programs (OSCAL) | The whole format (OSCAL), when NIST publishes the edition that is assessed in it, and somebody is assessed. First step: the report with those numbers |
| space-34 | Who may command a spacecraft | James decides. A command that names who gave it, expires, and is not taken twice, for a tool that manages many machines. First step: with that tool |
| space-58 | Licenses, contributions, and the use of the name | James decides. Who may use the name, and whether our own programs are also offered under Apache-2.0, which has a clause about patents. Both before somebody else contributes. First step: James answers the question about the license |
| space-67 | Signatures that a quantum computer cannot forge | §18.10.1. For packages and Secure Boot, when Nix and the firmware can check them. For releases and the emergency key the program exists, and the keys do not |
| space-74 | Ways in for testing are closed on a machine in use | The checksum. It is work inside our own files, which nobody outside sees. First step: a check that each file there names its source and version |

## Part 5: turned down

The editor's judgment, with what speaks for each and against it. Rebut it where it is wrong.

An idea below marked (in part) is refused in part. The same number stands in part 7, accepted.

| idea | what it is | why |
|---|---|---|
| space-30 | Secret and export-controlled work | Work on secret projects. For it: such customers pay. Against it: it needs a company, cleared people, and separate rooms. A rule here would be a false claim |
| space-39 (in part) | Whether Linux can replace a real-time system is measured | Flying with it. For it: the kernel can do it, and measuring is an evening. Against it: the systems it would replace are a hundred times smaller and proven |
| space-51 | First the ground station, then the spacecraft | A spacecraft as the second step. For it: the order is sensible. Against it: there is no second step here (space-39, space-52). The first step, the closed server, is space-2 |
| space-52 | Replacing VxWorks, RTEMS, and QNX | For it: one system instead of four. Against it: these systems are small enough to be proven, and Linux is not. The measuring that the document asks for first is space-39 |
| space-53 | Five reference configurations | The other four. For it: a claim needs a configuration to be about. Against it: nobody here has such machines. The fifth, the closed server, is space-2 |
| space-54 | Radio protocols and their protection | §22.7. For it: receiving satellites is a hobby with Linux programs. Against it: such programs need nothing from the system that other programs do not need, so there is nothing to require. Kept: the software catalog can offer the programs |
| space-57 | What each customer wants to see | For it: a map of who asks for what saves time later. Against it: nobody asks now, and it ages. The document stays here |
| space-68 (in part) | Everything else about spacecraft and space agencies | The rest. For it: the documents are thorough. Against it: nobody here has such a machine, and a rule without one would never be tested |

## Part 6: given to another project

| idea | what it is | to whom |
|---|---|---|
| space-14 | HAMMER2 holds the states to go back to | HAMMER2 port. Also a proof that a snapshot is genuine: a working paper, section 10 |
| space-30 | Secret and export-controlled work | the studio. Its other half: what came from somebody else's machine is read and cleaned before it goes into a public repository. A working paper, part 5 |
| space-45 | A laboratory for attacks on machines | virtual workbench. It has the virtual machines. What makes an attack and records the result is not there: a working paper, part 4 |
| space-46 | A simulator that says how much it can be believed | virtual workbench. Each result says what a virtual machine cannot show. [14-14] asks for real hardware |

## Part 7: what the specification has already

| idea | what it is | where |
|---|---|---|
| space-1 | Trust that begins in the hardware | §18.10, §25.11 |
| space-2 | As few parts as possible that have to be trusted | [3.2-5], §0.4. A system contains only what its definition names, and the tools that built it are not in it |
| space-3 | More than one wall between programs | §25.15, §25.10 |
| space-4 | States of the system, attacks included | §19.7, §16, §6.5, §26.1. The ordinary ones |
| space-5 | A repair that a broken system cannot spoil | [3-11], [23.2-1], [6.5-4]. A repair does not depend on the part that failed |
| space-6 | Connections that prove who is speaking | [18.3-12], §18.10, §25.7. Certificates, remote login with a key, and a time server that proves who it is |
| space-10 | Tests that run for every change, failures included | [14-1], §23.8 |
| space-10 | Tests that run for every change, failures included | §14. Which tests a release must pass. How they are staged is the implementation's choice |
| space-11 | Tests ask what a person can still do, and not how many flaws there are | [14-26], [18.3-45]. A protection is tested with an attack, and a stolen key by withdrawing it. That a person can still log in is condition C5 of §23.8 |
| space-12 | Figures for how a system survives, instead of a score | [14-12]. No single figure for security, as the document says too |
| space-14 | HAMMER2 holds the states to go back to | §27 |
| space-16 | Requirements have numbers that never change | §0.1, Appendix D. Numbers that never change |
| space-17 | The first requirements of the package | the rules named beside space-1 to space-35. Version 5 has 35 of them, which repeat those ideas |
| space-20 | Which tests a change makes necessary again | [14-1]. Every criterion is tested for every release |
| space-21 | A claim names the configuration it is about | [23.8-5], [1-6] |
| space-24 | Firmware is part of what has to be trusted | §18.1. The mainboard's firmware is named as something this system has to trust |
| space-26 | A wrong clock is a danger | [3.8-24], §25.7 |
| space-27 | A second, different system for repairs | [3-11], [3-6]. The login screen does not share the desktop's compositor, and the console needs neither |
| space-29 | Somebody else can build it and compare | §14. Two machines name the same paths |
| space-33 | An AI never gives a command | [18.6-1], [9-1]. Only a person with the right starts a change, and a program that asks has no more rights than that person |
| space-35 | What happens when a key is stolen | [18.3-14] |
| space-37 | What is found out goes into a file and not into a chat | The project's writing rules. What is found out goes into a file |
| space-38 | Seven gates before a release | [14-1] |
| space-40 | Firmware, controllers, and devices with access to memory count too | §18.1. The firmware |
| space-43 | Several failures at once | [27.4-5]. An interruption at any point, also during a recovery |
| space-48 | How a repository for agents is organized | A file of each repository. A map of the repository and the rules for agents are in it, and a check that every document is named |
| space-55 | Memory errors caused by radiation | §26.1 |
| space-58 | Licenses, contributions, and the use of the name | [18.3-3]. The license of every package |
| space-59 | nix-ninja, and XBPS for people | [3.2-3]. Nix-ninja |
| space-60 | What HAMMER2 is for | §27.9 |
| space-64 | Going back must not bring back a known flaw, and must stay possible | [18.10-7]. An old generation with a known flaw can be kept from starting |
| space-73 | Sources from outside are kept with version, date, license, and checksum | The project's writing rules. Each reading in reference/ begins with where it comes from, and at which version |
| space-74 | Ways in for testing are closed on a machine in use | [18.10-3], [18.10-35]. The open console and the editor of the boot menu |
| space-2 | As few parts as possible that have to be trusted | [0.7-36]. A service names its account, and says why when that is root |
| space-2 | As few parts as possible that have to be trusted | [3.2-5], [3.2-7]. No compiler by accident. Our server had one |
| space-2 | As few parts as possible that have to be trusted | [18.8-7], [18.8-8]. The kernel loads a module on request only when somebody declared it, and a refusal is recorded |
| space-3 | More than one wall between programs | [18.4-4], [18.10-22]. On the desktop as well |
| space-4 | States of the system, attacks included | [9.2-17], [19.8-14], [19.8-15]. A list of certain signs that somebody changed the machine, and nothing that explains one is deleted |
| space-4 | States of the system, attacks included | [18.2-21]. One action that takes the machine off the network |
| space-5 | A repair that a broken system cannot spoil | [5-5], [5-6] |
| space-6 | Connections that prove who is speaking | [18.10.1-15]. With CM-11 |
| space-8 | Evidence of the origin, with every release | [18.5-5], [18.5-6], [18.5-7] |
| space-9 | How far a package can be rebuilt is said for each one | [18.3-29], [18.3-30] |
| space-10 | Tests that run for every change, failures included | [14-25], [14-26]. With fixed numbers, and each protection also switched off |
| space-12 | Figures for how a system survives, instead of a score | [14-11], [14-12], [14-13]. The time back to a working login, and how many services run as root or accept connections |
| space-13 | States such as "suspicious" or "contested" | [9.2-17]. With space-4. A mood of the whole machine is not kept, since nothing could tell when it ends |
| space-15 | A test that repair works without the broken system | [5-5], [5-6], [5-7], §14. The medium runs nothing from the system that it repairs, and is tested on damaged ones. The user guide says what to do after a break-in |
| space-18 | A written argument for why the system is safe enough | [14-28]. The small honest form: one signed record of what was tested. An argument on paper about five configurations comes after it, if ever |
| space-19 | A tested part does not make a certified system | [18.10-13], [18.10-14], [18.10-15] |
| space-21 | A claim names the configuration it is about | [14-15]. With the machine it was tested on |
| space-21 | A claim names the configuration it is about | [14-27]. With the board and its firmware |
| space-22 | Attack and hostile environment at the same time | [27.4-22]. Two ordinary faults at once. Radiation: no |
| space-23 | Faults that cross from computer to machine | §14. Chapter 10 of the user guide says it. The protection itself has to be in that machine |
| space-24 | Firmware is part of what has to be trusted | [20.4-6]. And it can be corrected |
| space-25 | The management controller of a server is a computer of its own | [18.2-12], [18.2-15], [18.2-22]. A management controller is named, and a device cannot read the memory unasked |
| space-26 | A wrong clock is a danger | [25.7-2], [25.7-3], [25.7-4] |
| space-26 | A wrong clock is a danger | [25.7-5], [25.7-6]. More than one server has to agree |
| space-27 | A second, different system for repairs | [5-9], [5-12]. The medium of the release before, and the medium of another distribution, which is a second system that nobody here has to build |
| space-28 | The system can be built without the internet | [18.3-31], [18.3-32] |
| space-28 | The system can be built without the internet | [19.2-1], [19.2-2]. And a machine without a network can be updated |
| space-28 | The system can be built without the internet | [18.3-50]. And it is tried, once a year |
| space-29 | Somebody else can build it and compare | [18.3-31], [18.3-32] |
| space-31 | Evidence in a form for programs (OSCAL) | [18.10-23]. NIST's own numbers in our report, so that it can be converted |
| space-32 | No advertising with words like "secure" | [18.10-13], [18.10-14], [18.10-15] |
| space-33 | An AI never gives a command | [18.10-22], [18.10.1-21]. Also: "the rights of the person" no longer means root |
| space-35 | What happens when a key is stolen | [18.3-34], [18.3-35] |
| space-35 | What happens when a key is stolen | [18.3-42], [18.3-43], [18.3-44], [18.3-45]. With SB-3 |
| space-36 | A bundle of evidence for each release | [18.5-5], [18.5-6], [18.5-7], [14-15]. The list of parts, and the results of the tests |
| space-36 | A bundle of evidence for each release | [14-28]. One signed record that joins them |
| space-38 | Seven gates before a release | [14-15]. The results are published, with what they do not show |
| space-39 | Whether Linux can replace a real-time system is measured | [14-31]. The longest delay under load, for sound |
| space-40 | Firmware, controllers, and devices with access to memory count too | [18.2-12], [18.2-15], [18.2-20], [18.2-22]. A management controller is named, a device cannot read the memory unasked, and a stick cannot type on a locked screen |
| space-41 | Tests break an assumption on purpose | [18.1-1]. The attack is made, once with the protection and once without |
| space-41 | Tests break an assumption on purpose | [18.1-3], [14-26]. It needs no profile |
| space-42 | Two parts that fail for the same reason are not two | [19.7-18], [19.7-19], [19.7-20]. The bootloader, its menu, and the boot filesystem are what every way back shares |
| space-43 | Several failures at once | [27.4-11], [27.4-13], [27.4-14], [27.4-12]. Failing writes, a full disk, and the same tests for a deletion and a return |
| space-43 | Several failures at once | [27.4-22]. Also on purpose |
| space-44 | Papers about the platform and papers about the mission | [14-27]. The half about the hardware. The papers for a mission: no |
| space-47 | A release can be rebuilt years later | [18.3-31], [18.3-32], [18.3-33] |
| space-47 | A release can be rebuilt years later | [18.3-47]. The sources stay until a day that is named |
| space-47 | A release can be rebuilt years later | [18.3-50]. And it is tried, once a year |
| space-49 | Meeting one standard is not meeting another | [18.10-13], [18.10-14], [18.10-15] |
| space-50 | No claim to resist every attacker | [18.10-13], [18.10-14], [18.10-15] |
| space-55 | Memory errors caused by radiation | [26.1-9], [26.1-10], [26.1-11], [26.1-12], [26.1-13]. Memory fails on the ground too |
| space-56 | Position and time from satellites | [25.7-7]. A receiver can be a source of time, which helps a machine without a network most |
| space-59 | nix-ninja, and XBPS for people | [3.4.2-1]. With IBP-2 |
| space-61 | A new machine makes its keys only when good random numbers exist | [24.7.1-4], [24.7.1-5]. Keys that a new machine makes for itself are made only when good random numbers exist |
| space-62 | What shows how a machine was damaged survives the repair | [24.5-12]. A restore does not delete the logs that explain it |
| space-62 | What shows how a machine was damaged survives the repair | [18.10.1-18], [19.8-14]. And a break-in |
| space-63 | Firmware and other parts without source are in the package list | [18.5-5], [18.5-6], [18.5-7]. The package list also names what came without source, such as firmware |
| space-64 | Going back must not bring back a known flaw, and must stay possible | [18.10-18]. The last way back is never closed |
| space-64 | Going back must not bring back a known flaw, and must stay possible | [19.7-28]. A person who goes back learns which flaws return |
| space-65 | An automatic repair does not repeat without end | [0.7-37]. A service that keeps dying is reported. The restart itself has no limit, unless the service declares one |
| space-65 | An automatic repair does not repeat without end | [19.7-29]. Also for a whole system |
| space-66 | Which parts are written in a language with safe memory | [2.1-15], [2.1-17], [2.1-20], [2.1-16], [2.1-18], [2.1-19], [18.8-5]. For programs of this project that have special rights or read what strangers wrote |
| space-66 | Which parts are written in a language with safe memory | [2.1-23]. Programs of ours that read what strangers wrote are tested with random input |
| space-67 | Signatures that a quantum computer cannot forge | [18.3-46]. For releases and the emergency key |
| space-68 | Everything else about spacecraft and space agencies | [18.10.1-18], [19.7-28]. Two of these questions are general: evidence that survives a break-in, and a floor for going back |
| space-69 | Known flaws of the processor are corrected when the machine starts | [20.4-4], [20.4-5], [18.8-4] |
| space-70 | A machine can be erased for good before it is given away | [17.7-15], [17.7-16], [17.7-17], [17.7-18] |
| space-71 | Two purposes, two keys | [18.3-36] |
| space-71 | Two purposes, two keys | [18.3-42]. And a third |

### The rules in full

- **[0.7-36]** (met) every supervised service ([9-19]) MUST declare the account that it starts as, or why it starts as
  root. The build MUST fail for one that declares neither. A oneshot runs as root and declares no reason
- **[0.7-37]** (not met) the system MUST declare a death count and a time. A service that dies more often than that
  count within that time MUST be reported as a fault, also when it has no restart policy and is started again each time
- **[0.9-19]** (checked in part) systemd code MUST NOT be executed: not as PID 1, not as a supervisor, not as a service,
  and not as a library that a running process calls
- **[1-6]** (met) a result MUST name the generation, the kernel, the C library, the version of the suite, and whether
  the tests ran with privilege. A number without them is not a result
- **[1-12]** (not met) the way from the first program to the start of the services, the emergency shell, and the whole
  way down MUST work without the dynamic C library. The build MUST list every program on that way, and MUST fail if one
  is dynamic
- **[2.1-15]** (not met) a graphical program MUST follow the interface guidelines of the desktop it is made for
- **[2.1-16]** (not met) it MUST be usable with the keyboard alone and with a screen reader
- **[2.1-17]** (not checked) it MUST use a standard Wayland protocol where one exists, and not one that a single
  compositor has
- **[2.1-18]** (not met) one that runs in a terminal MUST be usable with 80 columns and 24 lines
- **[2.1-19]** (not met) its texts MUST be translatable. A program for a shell keeps the parts that other programs read,
  such as codes and names of fields, the same in every language
- **[2.1-20]** (not met) one that runs with special rights, or reads what strangers wrote, SHOULD be written in a
  language that prevents errors of memory. §18.8 is stricter for one that has more rights than its caller
- **[2.1-23]** (not met) a program of this project that reads what strangers wrote MUST be tested with random input,
  whatever its language
- **[3-6]** (checked in part) a greeter failure MUST NOT leave the system without a way to log in. §6.5 requires a text
  console that does not depend on the graphical layer
- **[3-11]** (met) it MUST NOT be the compositor of the edition's desktop. A login screen that fails with the desktop
  cannot be used to repair the desktop. The reason is independent failure, not size
- **[3.2-3]** (checked in part) a build that is interrupted MUST keep what it finished. Nix resumes only between
  derivations, so an expensive package is split until each compiled file is a derivation of its own. A build of such a
  package that cannot be resumed MUST be refused
- **[3.2-5]** (not met) a tool that is used only for building, such as a compiler or a linker, MUST NOT be part of a
  generation, unless the edition offers it to a person
- **[3.2-7]** (checked in part) the build MUST search the finished system for such tools and MUST fail when it finds
  one. An exception MUST name who needs it
- **[3.4.2-1]** (not met) each generation MUST contain a list of its packages, made when it is built: name, version,
  description, license, size, files, which other packages of the generation it needs, and whether the machine
  declaration names it. The step that makes the record of [18.5-5] MUST make it too, so that the two cannot differ
- **[3.8-24]** (checked in part) the clock MAY jump at the points that the table in §25.7 names and at no other. The
  size of each jump MUST be recorded. Between two of them the clock MUST be corrected gradually. A jump destroys the
  order of the records. A gradual correction leaves early records wrong by a bounded amount in a known direction
- **[5-5]** (not met) a live medium MUST be able to open the disk of an installed system, encrypted or not, list its
  generations, write its boot entries again, and copy a person's files to another disk. It MUST NOT run or trust
  anything from that system to do so
- **[5-6]** (not met) each of these MUST be an action that a person starts, and MUST say beforehand what it will write
- **[5-7]** (not met) each of these MUST be tested on a disk whose root filesystem cannot be mounted, on one whose boot
  filesystem is damaged, and on one whose machine declaration is invalid. Where the damage makes one impossible, it MUST
  say so
- **[5-9]** (not met) the medium of the release before the newest MUST stay available, and the user guide (§14) MUST
  name it as the way when the newest does not start. It has another kernel and another bootloader
- **[5-12]** (checked in part) the user guide MUST also say how a person opens the disk and copies the files with the
  live medium of another distribution. These steps MUST be tried before each release, with one that is named. A fault
  that this project made is not on that one
- **[6.5-4]** (not met) At least one text console login MUST be reachable and visible without any component of the
  graphical session layer. It MUST NOT depend on the display manager, the compositor, the seat manager, or the per-user
  tree. F2 and F5 both need a shell, and a recovery model whose only entry point is the component that failed is not
  one. §18.10 decides whether the console asks for a password.
- **[6.5-12]** (not met) the definition MUST be able to name a serial line, for a machine without a screen. The boot
  menu, the kernel's messages, the shell of §16, and a login MUST then appear there too
- **[8.2-1]** (met) an edition MUST be complete without any preset. It includes the desktop, a browser, and the everyday
  programs
- **[9-1]** (met) A rebuild and a rollback are not service operations. They run the build and activation programs with
  the privilege that §18.6 grants to a person. The message bus MUST NOT be able to cause either.
- **[9.2-17]** (not met) the status report MUST list each sign that somebody may have changed the machine: what was
  seen, when, and what the person can do. Such signs are a file that differs from what was published, a boot file whose
  signature or digest is wrong, a machine that went back by itself, auditing that was stopped, and more failed logins
  than the number and the time that [18.2-7] declares. Each MUST be a fact that a rule can check, and not a guess. A
  person who may become root can mark one as explained, and that mark MUST be recorded
- **[14-1]** (not met) a release MUST NOT be published while a criterion fails or was not tested. An exception MUST name
  the criterion, the reason, who allowed it, and when it ends, and MUST be in the release notes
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
- **[14-15]** (not met) the results MUST be published with the release: what was tested, on which generation and
  machine, when, and whether it passed, failed, or was not tested. They MUST also say what these tests do not show
- **[14-25]** (not met) the checks of a release MUST be a published list with a version, and the number of a check MUST
  NOT change. Two releases can then be compared
- **[14-26]** (not met) where a check is about a protection, the record MUST have its result with the protection on and
  with it off ([18.1-1]). A check that nobody has seen fail MUST be marked as unproven
- **[14-27]** (not met) the record MUST name the generation, the revision it was built from, the board with the version
  of its firmware, and the corrections that the processor runs ([20.4-5])
- **[14-28]** (not met) the record MUST be signed with the key that signs releases. The machine that was tested MUST NOT
  hold that key
- **[14-31]** (not met) the longest time that a program which plays sound waits for the processor while all of them are
  busy MUST be measured in the same way
- **[16-1]** (not met) A shell that opens because something failed MUST appear on the screen of a computer that has one.
  §18.10 says which deployments refuse such a shell.
- **[17.7-15]** (not met) a live medium MUST offer to erase a disk for good, as an action of its own and behind the gate
  of [17.7-12]
- **[17.7-16]** (not met) it MUST use the disk's own command for this where there is one. On an encrypted disk it MUST
  also destroy every copy of the key, and check that neither the passphrase nor the recovery key opens the disk
- **[17.7-17]** (not met) where the disk was not encrypted and has no such command, or the command failed, it MUST say
  that data may remain. Writing over a solid-state disk MUST NOT be called complete
- **[17.7-18]** (not met) it MUST say that copies on other disks are not affected
- **[18.1-1]** (not met) A row MUST NOT say "in use" before a test has made the attack and seen it refused, for example
  with a path whose signature is wrong. The same test with the protection switched off MUST succeed. Otherwise it shows
  nothing.
- **[18.1-3]** (not met) where something is said to protect still, a test MUST switch the answer off, make the attack,
  and show what held
- **[18.2-12]** (not met) the status report (§9.2) MUST list everything that accepts connections from a network, with
  the service it belongs to and whether this section permits it. It MUST name a management controller on the mainboard,
  if there is one. That one can answer while the system is off
- **[18.2-15]** (not met) where the machine has an IOMMU, the kernel MUST use it to limit which memory a device can
  reach, for the devices inside the computer too. A device that the kernel exempts MUST be listed with the reason
- **[18.2-20]** (not met) a USB device that is connected for the first time while the screen is locked MUST NOT be used
  before somebody has unlocked the screen. A device that was in use before MUST keep working, also after it was
  unplugged, on the same port and as what it was before. A stick can say that it is a keyboard, and type. A device can
  also lie about which one it is, so this does not stop somebody who knows the keyboard on the desk. The status report
  MUST name a device that came back while the screen was locked
- **[18.2-21]** (not met) one action, in the control center and on the text console, MUST cut every network connection
  and keep it cut after a restart, until a person ends it. The session and its programs MUST go on. Somebody who
  suspects an intruder otherwise pulls the plug, and loses their work and the evidence
- **[18.2-22]** (not met) a device on a port that gives access to the memory, such as Thunderbolt, MUST NOT be connected
  before a person who is logged in has allowed it once, unless the kernel says that the IOMMU protects this port. Where
  it does, no question is needed, since a dock can hold the only screen and keyboard. In both cases a new device MUST
  wait while the screen is locked, since it still reaches its driver. A deployment MUST be able to demand the question
  on every machine
- **[18.3-3]** (not met) the license of every package in a published image MUST be recorded, and its text MUST be in the
  image where the license asks for that
- **[18.3-12]** (checked in part) the system MUST provide a certificate bundle, and MUST point every program that
  fetches at it explicitly. For the build daemon that is `ssl-cert-file`, because the daemon does not see the
  environment of the person who calls it. Without the bundle a fetch does not fail: everything is compiled instead
- **[18.3-14]** (not met) The private half of a key that others trust MUST have a recorded custody arrangement: where
  the copies are, who may read them, how a copy is checked without printing it, and how to recover. A backup alone is
  not that.
- **[18.3-24]** (not met) before a new revision of the build layer (SixOS and infuse) is used, all of its changes MUST
  be read, also those to code that runs only while a system is built. That code can change every program. The record of
  the update MUST say that it was done
- **[18.3-29]** (not met) for each package of a release it MUST be recorded whether it was built twice with the same
  result, built twice with a difference whose cause is known, built twice with one that is not, or built once
- **[18.3-30]** (not checked) a package that was built once MUST NOT be called reproducible
- **[18.3-31]** (not met) the project MUST keep the source of every package of a supported release that has one, the
  package itself where it came without source, the ready-made compiler and tools that the very first build step uses,
  and nixpkgs, SixOS, and infuse at the revisions that it uses, so that it can be built when the original place is gone
- **[18.3-32]** (not met) it MUST be possible to build a release from those sources on a machine without a network, and
  the steps MUST be written down
- **[18.3-33]** (not met) where a source or a ready-made package was checked with a signature, the public key for it
  MUST be kept with it
- **[18.3-34]** (not met) before a key that others trust is used for the first time, it MUST be written down what
  happens when it is lost and what happens when it is stolen: who is told, how installed systems learn the next key, and
  what they do with what the old one signed
- **[18.3-35]** (met) an installed system MUST be able to trust two keys at once, so that one can replace the other
- **[18.3-36]** (checked in part) the key of the package cache and the key that signs releases MUST be two keys. The
  loss of one then does not affect the other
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
- **[18.3-46]** (not met) a release and the messages of the emergency key MUST be signed with a method that joins a
  usual signature with one that a quantum computer cannot forge. A second signature of the usual kind MUST stand beside
  that of a release, for people with an older program
- **[18.3-47]** (not met) the sources of a published release MUST be kept until a day that its release notes name, and
  not only as long as the release is supported
- **[18.3-50]** (not met) at least once a year this MUST be done with a supported release, on a machine that has no
  network and only the stored sources. The result MUST be compared with the published one, and what was missing MUST be
  recorded
- **[18.4-4]** (not met) a program that is started from the menu, or by opening a file, SHOULD be started so that
  neither it nor anything it starts can gain privilege. The kernel has a switch for that, `no_new_privs`. The programs
  that cannot work that way MUST be on a declared list, such as a terminal, in which people use `doas`, and an AppImage,
  which mounts itself with `fusermount3`
- **[18.5-5]** (not met) a published image MUST come with a list of every package in it, with name, version, source,
  digest, and license, in SPDX or CycloneDX
- **[18.5-6]** (not met) the list MUST name the revision of the definition that the image was made from
- **[18.5-7]** (not met) what came without source, such as firmware and the NVIDIA driver, MUST be in the list and
  marked
- **[18.6-1]** (met) A change to the system MUST go through a new generation (§0.8). A person starts one from the
  control center or from a shell. The control center is a path and not an authority. It runs without privilege and asks
  for what it cannot do itself (§9).
- **[18.8-4]** (met) the protections of the kernel against flaws of the processor MUST NOT be switched off by an
  edition. A deployment that does so MUST declare it
- **[18.8-5]** (not met) a program that this project writes and that runs with more rights than whoever calls it MUST be
  written in a language that prevents errors of memory. Where it is not, the reason MUST be recorded, and it MUST be
  tested with random input
- **[18.8-7]** (not met) the kernel MUST NOT load a module on request unless the edition or the machine declares it. An
  ordinary account causes such a request when it opens a socket of a rare kind, asks the kernel for a cipher, or makes a
  network device in a namespace of its own. In 2026, three flaws in modules that load this way each let every account
  become root (CVE-2026-31431, CVE-2026-43284 with CVE-2026-43500, and CVE-2026-145930). The module for a device that is
  present comes from the device manager and not from a request, and still loads
- **[18.8-8]** (checked in part) a request that was refused MUST be recorded with the name that was asked for, so that a
  person who misses something can see what to declare
- **[18.10-3]** (not met) a deployment that does not control who can reach the machine MUST be able to refuse the open
  console, and MUST be told what it gives up: the only local way in when no service starts. The refusal is checked on
  the running system, because the service that opens the shell is not in the compiled database (§9)
- **[18.10-7]** (not met) it MUST be possible to stop an older generation with a known flaw from booting, even while its
  files are still in the store
- **[18.10-13]** (not checked) a published text MUST NOT call the system secure, certified, or compliant without naming
  what was tested, by whom, and against which revision of which standard
- **[18.10-14]** (met) a standard such as CMMC certifies a company and never an operating system. A text that speaks of
  support for one MUST say that
- **[18.10-15]** (not checked) evidence for one standard MUST NOT be presented as evidence for another
- **[18.10-17]** (not met) a deployment MUST be able to require a second factor, such as a security key, at every way of
  logging in: the login screen, the text console, and remote login. One that requires it MUST also refuse the open
  console
- **[18.10-18]** (checked in part) the last generation that can be returned to MUST NOT be stopped before another one is
  CONFIRMED
- **[18.10-22]** (not met) a program that a person starts MUST NOT be able to become root, or to act as a trusted user
  of the Nix daemon (§18.2), without that person giving a password or a second factor. A deployment that allows it MUST
  declare it, and the report below MUST show it. While a password is remembered, a program in the same terminal can use
  it
- **[18.10-23]** (not met) in that form each requirement MUST carry the number that NIST gives it, with the revision,
  and each result the time at which it was read
- **[18.10-35]** (not met) a deployment that refuses the open console MUST also switch off the editor of the boot menu,
  with Secure Boot and without. Whoever can change the command line can start a root shell. The user guide MUST say what
  a person does instead when a start needs another setting
- **[18.10-46]** (not met) a bootloader that starts unchecked files as long as no hash of its configuration is stored
  MUST NOT be signed without that hash. Limine up to 12.11.3 is one. Its configuration is then the same for every
  generation and names fixed places on the boot filesystem
- **[18.10.1-15]** (not met) a deployment MUST be able to select such a module. It MUST be built from the unchanged
  source of its certificate, by the steps that its security policy gives, and MUST pass its own test on each machine
- **[18.10.1-18]** (not met) a deployment MUST be able to send its trail to another machine of its owner while the
  events happen. It is off unless the owner turns it on ([18.11-1]). The way MUST be encrypted, and each side MUST prove
  who it is
- **[18.10.1-21]** (met) where a model sorts these records (§3.6), it MUST NOT hide one, and its order MUST be marked as
  a guess. An attacker can write into what the model reads
- **[18.12-8]** (checked in part) the system MUST NOT ask a person for an age, a day of birth, or an identity document:
  not when it is installed, not when an account is made, not when a limit is set for a child, and not later. No edition,
  profile, or setting MAY add the question
- **[18.12-9]** (checked in part) the system MUST NOT keep any of these about a person, and MUST NOT tell a program, a
  store, or a website how old a person is or to which age group the person belongs
- **[18.12-10]** (met) a component that brings such a question, field, or interface MUST be built without that part.
  Only where this is not possible is the component left out. That it can set limits for an account is no reason to leave
  it out. A new release of a component that handles accounts, sessions, or portals MUST be looked at for this before it
  is taken
- **[19.2-1]** (not met) a person MUST be able to update a machine that has no network from a removable disk that
  another machine wrote. The signatures MUST be checked in the same way as those from the network. The disk is never
  trusted for itself
- **[19.2-2]** (not met) before it installs, it MUST show the version and the date of the release on the disk, from a
  statement that the release key has signed. The signatures of the packages do not contain a date. Where there is no
  such statement, it MUST say that the age is unknown. Where the release is older than what the machine runs, a person
  MUST confirm that they want the older one
- **[19.7-18]** (checked in part) on a UEFI machine an update MUST also replace the bootloader with the one of its
  generation. On every machine the status report (§9.2) MUST say when the one on the disk is older
- **[19.7-19]** (checked in part) an update MUST replace the bootloader and its menu so that at every instant a matching
  pair can start the machine. Under Secure Boot the bootloader refuses a menu that does not match (§18.10). This MUST be
  tested by stopping the machine between the writes
- **[19.7-20]** (met) the previous pair MUST stay until the new one has started the machine once
- **[19.7-28]** (not met) after a return to an older generation, the status report MUST name the published flaws
  ([18.5-3]) that it has and that the newer one had corrected
- **[19.7-29]** (not met) when a generation has failed three times in a row to reach the login, CONFIRMED or not, the
  machine MUST start FALLBACKBOOT once, if that is another generation and the firmware, or on a BIOS machine the
  bootloader of [19.7-36], can hold the selection for one start. In every other case, and when that one fails too, the
  boot menu MUST wait without a time limit and say why. A disk that begins to fail can break a system that worked. A
  start that ends before the initramfs runs is not counted, since the bootloader keeps no count. There a person selects
  FALLBACKBOOT in the menu
- **[19.7-36]** (not met) on a BIOS machine the bootloader itself MUST hold the selection for one start. It MUST erase
  it before it starts the kernel, and MUST NOT change the structure of a filesystem for that
- **[19.8-14]** (not met) while the status report lists a fault of the store or of a disk, or a boot file that somebody
  changed, the system MUST NOT delete a generation or a checkpoint by itself. The oldest one may be the last good one.
  When the disk is too full for that, builds and updates MUST stop, the report MUST say so, and a person decides what
  goes. A person who may become root MUST be able to mark a fault as seen. The mark MUST be recorded, as in [9.2-17],
  and the fault then holds nothing back
- **[19.8-15]** (not met) when such a fault is first listed, the logs that exist MUST be copied once to a place where
  they are not replaced, within a declared size. They may be the only explanation. The limits of [3.8-16] stay in force
- **[20.4-4]** (met) a generation MUST carry the corrections (microcode) for every processor that its package set runs
  on, and the kernel MUST load them before any service starts. Many machines never get them from the maker of the
  mainboard
- **[20.4-5]** (not met) the status report (§9.2) MUST show which version the processor runs, and what the kernel says
  about each known flaw. The report of §18.10 MUST have the same
- **[20.4-6]** (not met) a desktop edition MUST be able to show whether the maker of the machine has published newer
  firmware for it, and to install that. A person starts both, because the question tells a company which machine this is
  ([18.11-1]). It MUST say beforehand that a loss of power can damage the machine for good, and MUST NOT install on
  battery. It MUST refuse a file whose signature by the maker is missing or wrong, because forged firmware survives a
  new installation. The next start can ask for the passphrase of the disk ([25.9-10]), and it MUST say that too
- **[23.2-1]** (met) Anything that reports on the service graph MUST NOT depend on the services it reports on. Otherwise
  the boot that hangs is also the one without a report.
- **[23.8-5]** (not checked) "Conforms to Saxum 0.11" is a claim about one generation of one edition. It means that
  every REQUIRED section holds, except the points that the claim lists as not met. A claim without that list MUST NOT be
  made. A system that adds something of its own MAY claim conformance if no rule here is broken by it.
- **[24.5-12]** (not met) a restore MUST keep the logs, the audit trail, and the fault records of the state that it
  replaces. They say why it was needed
- **[24.7.1-4]** (checked in part) a key or an identifier MUST be made only after the kernel reports that its random
  numbers are ready
- **[24.7.1-5]** (checked in part) an image MUST NOT contain a key, an identifier, or a stored random seed. Every
  machine installed from it would have the same one
- **[25.7-2]** (met) a generation MUST carry the date of the newest source that its lock file names. That date is the
  same each time it is built
- **[25.7-3]** (checked in part) a clock that is earlier than that date is wrong. It MUST be set to it before anything
  checks a certificate
- **[25.7-4]** (checked in part) the machine MUST start and offer a login whatever the clock says
- **[25.7-5]** (met) the clock MUST NOT be moved on the word of one server. At least two that belong to different
  operators MUST agree
- **[25.7-6]** (not met) when they do not agree, or too few of them answer, the clock runs on, and the status report
  (§9.2) MUST say since when
- **[25.7-7]** (not met) a deployment MUST be able to declare a receiver for the time of satellites as a source. It
  counts like one server. A deployment MAY declare that the machine has no network. The receiver is then enough alone,
  as an exception to [25.7-5], for as long as no network is connected, and the report MUST say so
- **[26.1-9]** (not met) each such error that the hardware reports MUST become a fault object. It names the part as it
  is printed on the board, where the firmware tells it, and says whether the error was corrected
- **[26.1-10]** (not met) one that was not corrected, and a corrected one that comes back from the same part, MUST be
  shown to the person on a desktop edition, with what to do next
- **[26.1-11]** (met) the kernel MUST stop using a page of memory that keeps failing, where it can
- **[26.1-12]** (not met) a machine whose memory cannot report errors MUST be shown as one that cannot tell, and never
  as free of errors
- **[26.1-13]** (not met) a live medium MUST offer a test of the memory in its boot menu
- **[27.2-1]** (met) rollback restores state that belongs to a generation. It MUST NOT touch persistent state unless a
  person asks for that explicitly (§19.7)
- **[27.4-1]** (not met) a generation MUST count as committed only when its commit record is durable. That a command
  returned success does not show this. Only the flush that the backend declares as durable does
- **[27.4-2]** (not met) a record that was only partly written MUST be detectable
- **[27.4-3]** (not met) the records MUST be readable in early boot, where only basic tools exist (§27.10)
- **[27.4-4]** (not met) the transaction MUST make its checkpoints itself. It MUST NOT rely on something that is
  supposed to run before it
- **[27.4-5]** (not met) After an interruption at any point, recovery arrives at the previous committed generation, at
  the newly committed generation, or at an explicit recovery state. It MUST NOT arrive at an uncommitted generation as
  the normal one to boot. A generation that is only prepared is to be cleaned up and is not a boot target.
- **[27.4-6]** (not met) A generation can be a rollback target only while it is committed, its closure is in the store,
  and its checkpoints can be resolved. If the store no longer has the closure, the system MUST report the generation as
  unavailable.
- **[27.4-7]** (not met) These operations touch the same records and MUST NOT overlap: a commit, a rollback, the
  deletion of a generation, a change to what the store must keep, the deletion of a checkpoint, a repair or scrub that
  changes checkpoints, and the publication of a boot target. A build outside the reserved domains MAY continue.
- **[27.4-8]** (not met) A rollback MUST be such a transaction itself and leave the same records. Changing a pointer
  without a record is not a rollback.
- **[27.4-9]** (not met) the prepared record MUST hold the levels (§27.3) that the backend declared then. A later
  declaration MUST NOT change what an older generation promised
- **[27.4-10]** (not met) a new feature of the root filesystem's format MUST NOT be switched on while a generation is
  kept that cannot read it. The system MUST name those generations. The installer MUST create the filesystem with a
  declared list of features
- **[27.4-11]** (not met) these tests MUST be run for every filesystem that can hold a root. They MUST also be run with
  writes that fail, and with a full disk
- **[27.4-12]** (not met) they MUST be run in the same way for a rollback, for the deletion of a checkpoint and of a
  generation, and for a collection of the store. After each, everything that §19.8 and [27.8-3] protect still exists
- **[27.4-13]** (not met) before that, the program that carries out a transaction MUST be tested with an invented
  filesystem that fails on command, and with long random sequences of operations whose result is compared with a simple
  model
- **[27.4-14]** (not met) whatever reads one of these records MUST be tested with damaged and random input, and MUST
  refuse it
- **[27.4-15]** (not met) the exact form of the records MUST be written down before the first one is made, so that a
  reader can be written by somebody who has not seen the writer
- **[27.4-16]** (not met) a record MUST begin with its length and then the version of its form, so that a truncated copy
  still reports its length
- **[27.4-17]** (not met) a reader that meets a version it does not know MUST pass over that record. It MUST NOT start
  the generation, and MUST NOT delete the record or anything that could belong to it
- **[27.4-18]** (not met) the records of a generation MUST stay readable for the initramfs of that generation as long as
  it is kept, also after a new form was introduced
- **[27.4-19]** (not met) every record MUST be stored twice, in different blocks of the disk, so that one damaged block
  does not take both copies. Two files with the same content are not enough where a filesystem stores equal blocks once,
  as HAMMER2 does. There every block of a copy MUST contain the number of that copy
- **[27.4-20]** (not met) every name in a record MUST say what kind of thing it names, and in which filesystem that lies
- **[27.4-21]** (not met) the tests with a full disk MUST be run one by one: without room for data, without room for
  metadata, and with the reserve in use, as far as the filesystem lets these be told apart
- **[27.4-22]** (not met) the tests of an interruption MUST also be run with two faults at once: a loss of power with a
  full disk, with an encrypted disk, and during a rollback
- **[27.4-23]** (met) a package MUST NOT count as present in the store before its contents are durable. Otherwise a loss
  of power leaves empty files that count as finished, and a committed generation can name one of them
- **[27.4-24]** (not met) a record counts when one copy of it is valid: that copy's length agrees with its own first
  field, and its version is one the reader knows ([27.4-16], [27.4-17]). The damaged copy MUST be reported and written
  again. This MUST be tested by overwriting a block of one copy on the disk
- **[27.4-25]** (not met) the test of a rollback MUST first write, change, and delete files in the persistent domain
  (§27.2) after the update. After the rollback every one of these files MUST be as it was just before it
- **[27.5-1]** (not met) before work that uses space recovery depends on, a transaction MUST verify that there is room
  for its metadata, its checkpoints, its commit record, and its boot files
- **[27.5-2]** (not met) space for data and space for metadata MUST be measured separately. Either can run out while the
  other has room
- **[27.5-3]** (not met) the reserve MUST be derived from the largest measured need of the deployment. No fixed
  percentage is right for all
- **[27.5-4]** (not met) a refusal MUST state its reason
- **[27.5-5]** (not met) a transaction that fails at any point MUST leave the last committed generation in authority
- **[27.5-6]** (not met) a build MUST NOT be able to use up the reserve
- **[27.5-7]** (not met) the status report (§9.2) MUST show what is total, what is free for data and for metadata, how
  many more files fit where that is limited, the reserve and whether it is complete, what kept checkpoints hold, and
  what the next transaction needs. A value that the filesystem cannot give MUST be shown as unknown
- **[27.5-8]** (not met) it MUST also name one of four states: enough; warning, when the next transaction fits and the
  one after it does not; no new generation, when the next one would touch the reserve; and recovery only, when the
  reserve is in use and nothing but a deletion or a rollback is allowed
- **[27.5-9]** (not met) it MUST also say for each filesystem whether damage was found and when all of it was last read,
  or that this is not known
- **[27.5-10]** (not met) from the state "warning" on, it MUST name the generations and checkpoints that may be deleted,
  those first that free the most space. An estimate MUST be marked as one, and an unknown value as unknown. What is
  protected MUST NOT be on this list
- **[27.8-1]** (not met) a commit that boot needs MUST NOT rest on best effort
- **[27.8-2]** (not met) a set across several domains MUST NOT claim to be one instant unless the stack can prove it.
  That it belongs to one committed transaction is the honest claim, and it is enough
- **[27.8-3]** (not met) a checkpoint MUST carry a purpose and a retention class. It MUST be deleted only when nothing
  needs it any more: it is not current, no generation policy requires it, it is not the oldest state recovery needs, no
  person holds it, and no transaction is using it
- **[27.8-4]** (not met) age alone MUST NOT decide a deletion
- **[27.8-5]** (not met) the system MUST be able to say why a checkpoint is kept, naming each reason
- **[27.8-6]** (not met) a deletion is a transaction with the same durable records as a creation. The catalog MUST NOT
  forget a checkpoint before the backend has finished
- **[27.8-7]** (not met) an object on the backend that the catalog does not know MUST be set aside for review. It MUST
  NOT be destroyed because it was found
- **[27.8-8]** (not met) recovery SHOULD preserve rather than destroy
- **[27.8-9]** (not met) the catalog MUST be kept where recovery can reach it. It MUST be possible to rebuild it, at
  least partly, from the generation records, the backend, and the boot data. Losing it MUST NOT make valid checkpoints
  unusable
- **[27.8-10]** (not met) a checkpoint costs little when it is made and more as the live state moves away from it. A
  report of the cost MUST separate what is known from what is estimated. A backend that cannot estimate reports
  "unknown" and never zero
- **[27.8-11]** (not met) a restore MUST NOT delete a checkpoint that is newer than the one it restores. The command of
  a filesystem can do that: `zfs rollback -r` destroys every snapshot in between. The restore MUST then use another way,
  such as a copy that can be written
- **[27.8-12]** (not met) before a restore changes a domain, it MUST make a checkpoint of the state that it replaces
- **[27.8-13]** (not met) a checkpoint that something else on the backend is built on MUST NOT be deleted
- **[27.8-14]** (not met) a checkpoint from which a copy is being made MUST NOT be deleted. One that the next copy to a
  named target compares itself with MUST NOT be deleted by the system itself. A person MAY give up that target, and MUST
  be told that the next copy will be a full one
- **[27.8-15]** (not met) the comparison MUST be made after each start and before each deletion. Its result goes into
  the status report (§9.2)
- **[27.8-16]** (not met) where it cannot be found out whether something still needs a checkpoint, the checkpoint MUST
  be kept
- **[27.8-17]** (not met) while there is a record that the program cannot read ([27.4-17]), it MUST NOT end or remove
  anything for the findings "storage without a commit record" and "boot files without a generation". It MUST report them
  with the number of such records. A person MAY remove them after being told. A program that is older than the record
  would otherwise delete what it cannot explain

### Ideas of other files that are named here

- **IBP-2**, in `build-and-packages.md`: The words and the checks of Void Linux's package tools (XBPS), with Nix doing
  the work
- **CM-11**, in `cmmc.md`: A second factor at the login, and validated cryptography
- **SB-3**, in `secure-boot.md`: Each key has a job, a replacement, and a way to withdraw it

## Part 8: the original chapters behind the ideas of parts 3 and 5

Written by other AI systems between August and December 2026. Nobody has checked every claim in them. Some have orders
to coding agents. They are quoted here and are not meant for you. Where one named an AI tool, it says "the agent" or
"the coding agent" here.

### strategy.md, chapter 6: Ground First, Flight Second

About space-51. Turned down, whole or in part: space-51. From a proposal, and not checked by this project.

~~~~markdown
# 6. Strategic Product Direction: Ground First, Flight Second

## 6.1 Why ground systems are the first target

The ground segment is a natural first product because:

1. It is already Linux-friendly.
2. It has more compute and storage headroom than flight computers.
3. It is large, complex, and security-sensitive.
4. It contains development, simulation, telemetry, command, planning, data, and operator workloads.
5. NIST has an explicit satellite-ground cybersecurity publication. [S10]
6. Space Force is actively integrating commercial providers and promoting reusable/open architectures. [S24][S25]
7. Ground infrastructure is a realistic place to demonstrate measurable security and operational value before seeking the highest flight assurance burdens.

## 6.2 Proposed Saxum Ground product

Saxum Ground should provide a hardened Linux platform for:

- Mission Operations Centers
- telemetry ingest/processing
- command generation
- tracking-station interfaces
- mission planning
- data processing
- spacecraft simulation
- software-in-the-loop
- hardware-in-the-loop
- digital-twin infrastructure
- CI/CD
- software assurance
- security monitoring
- incident response
- archive systems
- operator consoles
- AI/ML workloads
- secure remote administration
- multi-mission infrastructure

The objective is not to replace every aerospace application. The objective is to become the **trusted infrastructure beneath those applications**.

## 6.3 Flight progression

After ground/V&V, Saxum can move toward:

1. instrument and payload controllers;
2. non-safety-critical flight applications;
3. small-satellite mission computers;
4. increasingly critical flight workloads;
5. mixed-criticality systems using strong partitioning;
6. high-assurance configurations.

This allows customers to preserve existing cFS/F´/custom mission software while moving the underlying system substrate toward Saxum.

---

# 7. Architectural Principle: Become the Substrate, Not the Bottleneck

NASA's cFS already uses an OS-abstraction architecture. Its OSAL provides a consistent API and supports different underlying operating systems. The Saxum strategy should exploit rather than fight this pattern. [S2][S3]

The target stack should look like:

```text
+---------------------------------------------------------------+
| Mission Applications / Payloads / Ground Applications         |
+---------------------------------------------------------------+
| cFS / F´ / POSIX / Mission Frameworks / Custom Interfaces     |
+---------------------------------------------------------------+
| Saxum Space Compatibility + Assurance APIs                    |
+---------------------------------------------------------------+
| Saxum Hardened Linux                                         |
|  - kernel                                                      |
|  - service manager / supervision                               |
|  - IPC                                                         |
|  - networking                                                  |
|  - security policy                                             |
|  - storage                                                     |
|  - telemetry/audit                                             |
+---------------------------------------------------------------+
| Trusted Boot / Measured Boot / Hardware Security               |
+---------------------------------------------------------------+
| Hardware / SoC / TPM / HSM / TEE / Secure Element             |
+---------------------------------------------------------------+
```

The operating system should not force every mission to rewrite its flight software.

The migration story should be:

> **Keep the application architecture where practical; replace and improve the underlying assurance substrate.**

---
~~~~

### strategy.md, chapter 11: Ground-System Security

About space-7. From a proposal, and not checked by this project.

~~~~markdown
# 11. Ground-System Security Architecture

Saxum Ground should assume that the ground network is not inherently trusted.

Apply Zero Trust principles to mission infrastructure: NIST SP 800-207 explicitly focuses on resources, identities, assets, and continuous authorization rather than assuming trust from network location. [S28]

Recommended logical zones:

```text
                         External / Untrusted
                                  |
                           Secure Gateway
                                  |
                    +-------------+-------------+
                    |                           |
              Mission DMZ                 Data Ingest DMZ
                    |                           |
            +-------+--------+          +------+-------+
            |                |          |              |
        Command          Telemetry    Archive      Analytics
            |                |          |              |
            +--------+-------+----------+--------------+
                     |
                Mission Core
                     |
        +------------+-------------+
        |                          |
   Mission-Critical           Support/Admin
     Services                   Services
```

No operator workstation should directly possess unrestricted authority over spacecraft command functions.

Use strongly authenticated, separately authorized command workflows.

---
~~~~

### strategy.md, chapter 14: Testing Strategy

About space-11. From a proposal, and not checked by this project.

~~~~markdown
# 14. Testing Strategy Against Strong Adversaries

Testing must focus on **mission impact**, not only CVE counts.

## 14.1 Prevent tests

Examples:

- unauthorized access attempts;
- privilege-boundary tests;
- invalid credential handling;
- command authorization tests;
- boot integrity violations;
- signature/key validation failures;
- malicious configuration attempts;
- unauthorized device/service activation;
- attack-surface inventory verification.

## 14.2 Mitigate tests

Examples:

- compromised process simulation;
- service crash while mission services continue;
- telemetry corruption;
- PNT loss/manipulation simulation;
- network degradation;
- packet anomalies;
- storage corruption;
- resource exhaustion;
- unexpected process behavior;
- suspicious configuration changes.

## 14.3 Recover tests

Examples:

- rollback after failed system update;
- recovery after invalid configuration;
- recovery after simulated compromise;
- reboot after filesystem corruption;
- recovery with primary network unavailable;
- recovery with normal control services unavailable;
- recovery using offline/secondary trust path;
- verification before returning to service.

## 14.4 Adapt tests

Examples:

- deploy patched configuration during operation;
- revoke credentials;
- rotate signing keys;
- change crypto policy;
- update vulnerability mitigation;
- move services into a more restrictive profile;
- alter network segmentation;
- recover from a compromised dependency;
- rebuild from a known-good source state.

---
~~~~

### strategy.md, chapter 16: RTOS Displacement

About space-39, space-52. Turned down, whole or in part: space-39, space-52. From a proposal, and not checked by this
project.

~~~~markdown
# 16. RTOS Displacement Strategy

## 16.1 Do not attack the RTOS market by rhetoric

The project should not claim that RTOS software is obsolete. VxWorks, RTEMS, QNX, and other RTOS technologies have decades of flight heritage and, in some cases, safety/security certification evidence.

The strategy is to **remove the reasons customers need them**.

## 16.2 Capability parity program

For each commonly cited RTOS advantage, define a measured Linux/Saxum target:

| RTOS concern | Saxum research target |
|---|---|
| Determinism | PREEMPT_RT, isolation, measurement, WCET research |
| Startup time | specialized boot profiles |
| Small footprint | minimal images and closures |
| Reliability | transactional deployment + recovery |
| Partitioning | MAC + process + virtualization/hypervisor options |
| Certification evidence | assurance-case/evidence pipeline |
| Hardware support | Linux ecosystem |
| Driver maturity | Linux drivers + deterministic profiles |
| POSIX compatibility | POSIX-focused APIs where appropriate |
| Mission application portability | OSAL/cFS/F´ integration |
| Tooling | Linux compiler/debugger/test ecosystem |
| AI/ML | native modern compute ecosystem |
| Updateability | signed atomic updates |
| Security | defense in depth + measured evidence |

## 16.3 Displacement criterion

Do not ask "Is Linux faster than VxWorks?"

Ask:

> **For this mission class, does Saxum meet or exceed the mission's required timing, safety, security, availability, recovery, assurance, and lifecycle properties at acceptable cost and complexity?**

If yes, an RTOS becomes optional.

---
~~~~

### strategy.md, chapter 25: Reference Architectures

About space-53. Turned down, whole or in part: space-53. From a proposal, and not checked by this project.

~~~~markdown
# 25. Reference Saxum Space Architectures

Saxum should support several architectures rather than forcing one universal security model.

## 25.1 Ground Operations Profile G2

Target:

- mission operations centers;
- ground stations;
- telemetry/command systems;
- simulation/HIL labs;
- engineering workstations;
- data processing.

Properties:

- full Linux ecosystem;
- strong identity and access control;
- Zero Trust-compatible segmentation;
- hardened services;
- secure remote administration;
- offline-capable recovery;
- reproducible builds;
- complete evidence production.

## 25.2 Flight General Linux Profile F2

Target:

- instruments;
- payload computers;
- small spacecraft;
- non-safety-critical or lower-criticality flight workloads;
- high-performance processors.

Properties:

- minimal image;
- locked-down service set;
- measured/secure boot where hardware supports it;
- mandatory access controls where feasible;
- authenticated updates;
- atomic deployment/rollback;
- process isolation;
- watchdog/recovery;
- cFS/F´/POSIX application compatibility where required.

## 25.3 Mixed-Criticality / Partitioned Linux Profile F3

Research target for workloads currently assigned to RTOSes because of isolation or real-time requirements.

Candidate architecture:

```text
Trusted boot
     |
Saxum kernel / hypervisor boundary (research)
     |
+----+-----------------------------+
|                                  |
mission-critical partition     general Linux partition
|                                  |
RT / restricted services       rich ecosystem / AI / tooling
```

The development team must establish when a partitioned Linux design provides sufficient assurance and when an actual separation kernel or RTOS remains warranted.

## 25.4 Dissimilar Recovery Profile F4

Use independent or architecturally dissimilar recovery capabilities where common-mode failures are unacceptable.

NASA's Orion avionics provide a public example of multiple flight-computer modules, continuous health checks, fault isolation/reset/rejoin behavior, and backup software on dissimilar processing hardware. [S40]

Saxum should research whether an analogous architecture can be generalized:

```text
Primary system
   |
health monitor / watchdog
   |
   +--> healthy -> continue
   |
   +--> suspicious -> isolate
   |
   +--> failed -> reset / switch
                    |
             dissimilar recovery path
                    |
              verify known-good
                    |
                 resume
```

The goal is not to copy Orion's implementation. The goal is to learn its architectural principle: **do not let one software/hardware fault become a permanent loss of command or recovery capability**.

## 25.5 High-Assurance Research Profile H2

A research profile based on high-assurance separation principles, historical High Robustness SKPP concepts, modern Common Criteria Protection Profiles, and contemporary platform security.

This profile should initially be a **research/evidence target**, not a marketing certification claim.

---
~~~~

### strategy.md, chapter 29: Customer Qualification/Compliance Lanes

About space-57. Turned down, whole or in part: space-57. From a proposal, and not checked by this project.

~~~~markdown
# 29. Customer Qualification and Compliance Lanes

Saxum must provide **technical evidence and mappings**, not claim that a product itself makes an organization compliant.

## 29.1 NASA lane

Research/apply as applicable:

```text
NPR 7150.2D
NASA-STD-8739.8B
NASA-STD-1006A
NASA Space Security Best Practices Guide Rev B
NASA R&M / dependability standards
NASA modeling/simulation standards
mission-specific Project Protection Plan
```

## 29.2 U.S. DoD / Space Force contractor lane

Research/apply as applicable:

```text
DoDI 5000.82
NIST SP 800-53 Rev 5.2.0
NIST SP 800-160
NIST SP 800-171 Rev 3
NIST SP 800-172 Rev 3
NIST SP 800-172A Rev 3
CMMC / applicable DFARS clauses
DISA STIGs
NIAP/Common Criteria
program-specific RMF / ATO requirements
```

CMMC applies to the covered contractor environment and contractual scope. Saxum can implement technical controls and produce evidence supporting an organization's assessment; it cannot itself confer CMMC status. [S57]

## 29.3 International space lane

Research/apply as appropriate:

```text
ECSS-E-ST-40C Rev.1
ECSS-Q-ST-80C Rev.2
ECSS-Q-ST-30C Rev.1
ECSS-Q-ST-60-15C Rev.1
ENISA Space Threat Landscape 2025
UK Cyber Resilience in Space
applicable national space/cyber requirements
```

## 29.4 Common Criteria lane

Treat Common Criteria as an optional product-evaluation pathway for defined products/configurations, not a universal space-security certificate.

The development team must determine whether a Saxum security target should ever pursue a formal evaluation and, if so, which current Protection Profile actually matches the product.

## 29.5 Export/classification lane

Saxum must maintain separate workflow lanes for:

```text
PUBLIC / OPEN
U.S.-PERSON / CONTROLLED
CUSTOMER PRIVATE
CLASSIFIED
```

The public repository must never become the accidental transport mechanism for export-controlled, CUI, proprietary, or classified information.

NASA's software-release policy demonstrates why this must be explicit: software intended for public/open release can itself have export-control implications, while other software may be restricted for export, defense, munitions, or other reasons. [S34]

---
~~~~

### strategy.md, chapter 34: RTOS Displacement Criteria

About space-39. Turned down, whole or in part: space-39. From a proposal, and not checked by this project.

~~~~markdown
# 34. Objective Criteria for RTOS Displacement

RTOS replacement must become an empirical engineering decision.

Saxum should not claim “RTOS replacement” until a candidate workload passes a documented decision matrix covering:

| Criterion | Required question |
|---|---|
| Timing | Are all required deadlines met under demonstrated worst-case test conditions? |
| Jitter | Is jitter below the workload's actual tolerance? |
| Isolation | Can failure/compromise of one workload be bounded? |
| Recovery | Can the system recover without losing mission authority? |
| Startup | Is boot/restart latency acceptable? |
| Footprint | Is memory/storage/power usage acceptable on target hardware? |
| Certification | Can the required evidence/qualification path be met? |
| Drivers | Are all necessary devices supported with acceptable assurance? |
| Maintenance | Can the platform be sustained for the mission lifespan? |
| Security | Does the Linux design meet or exceed the relevant security objectives? |
| Resilience | Does the platform remain operational or recover under defined faults/attacks? |
| Ecosystem | Does Linux materially reduce mission-development/integration cost? |

A workload that fails any mission-critical criterion may remain on an RTOS or separation kernel without that constituting failure of the overall Saxum strategy.

The strategic success condition is **shrinking the set of workloads for which a separate RTOS is justified**.

---
~~~~

### strategy.md, chapter 8: Security Architecture

About space-2. From a proposal, and not checked by this project.

~~~~markdown
# 8. Saxum Security Architecture

## 8.1 Root of trust

Saxum should support a hardware-rooted chain of trust where hardware permits:

```text
Hardware root / security element
        |
        v
Firmware / immutable trust anchor
        |
        v
Secure boot verifier
        |
        v
Signed bootloader
        |
        v
Signed kernel + device tree + firmware payloads
        |
        v
Signed initramfs / system image
        |
        v
Measured system state
        |
        v
Policy-enforced userspace
```

Requirements:

- signature verification before execution;
- key hierarchy and lifecycle documentation;
- key rotation and revocation;
- rollback protection where appropriate;
- configurable measured-boot measurements;
- attestation interface where platform capabilities exist;
- secure recovery path;
- explicit behavior when verification fails;
- no unaudited bypass path in high-assurance profiles.

## 8.2 Minimal trusted computing base

Saxum should make it possible to construct very small trusted configurations.

The build system should support:

- minimal package closure;
- service minimization;
- kernel feature minimization;
- module minimization;
- optional removal of interpreters/compilers from deployed images;
- attack-surface inventories;
- per-profile capability allowlists;
- explicit device/interface declarations;
- separation of mission-critical and support functions.

The goal is not "small for its own sake." The goal is **reduce the amount of software that must be trusted in a high-assurance deployment**.

## 8.3 Mandatory isolation

Saxum should support multiple isolation layers:

- Linux user/group permissions;
- capabilities;
- namespaces;
- cgroups/resource limits;
- seccomp where appropriate;
- LSM/MAC policy;
- IPC policy;
- filesystem namespace restrictions;
- network namespace or equivalent isolation;
- virtualization/partitioning where appropriate;
- hardware-assisted memory isolation;
- optional separation-kernel/hypervisor research for the highest profile.

The architecture must permit an application compromise without automatically granting unrestricted access to mission-critical services.

## 8.4 Partitioning and mixed criticality

A major research objective is to determine how far Linux can be pushed toward mixed-criticality mission architectures without recreating a small RTOS/separation-kernel universe beside it.

Research candidates include:

- PREEMPT_RT;
- CPU isolation/affinity;
- priority and deadline scheduling;
- cgroups v2;
- real-time memory controls;
- deterministic I/O paths;
- static configuration;
- process/microVM/container isolation;
- hypervisor-assisted partitioning;
- ARINC 653-style partition models where appropriate;
- separation-kernel/hypervisor integration for selected profiles.

The team must measure rather than assume determinism.

---
~~~~

### strategy.md, chapter 22: Requirements/Traceability/Assurance

About space-42. From a proposal, and not checked by this project.

~~~~markdown
# 22. Requirements, Traceability, and Assurance-Case Architecture

The largest process improvement required for Saxum is to make requirements and evidence first-class engineering objects.

## 22.1 Stable requirement taxonomy

Use globally unique, immutable IDs. Recommended namespaces:

```text
STRAT-*     strategic objective
THR-*       threat/adversary requirement or model
MIS-*       mission requirement
SEC-*       cybersecurity requirement
RES-*       resilience/recovery requirement
SAFE-*      functional-safety requirement
REL-*       reliability/dependability requirement
ENV-*       space-environment/radiation requirement
RT-*        real-time/determinism requirement
PLAT-*      hardware/firmware/platform requirement
CRYPTO-*    cryptographic/key-management requirement
COMMS-*     communications/command requirement
SCM-*       supply-chain/provenance requirement
SW-*        software engineering requirement
TEST-*      verification/validation requirement
EVID-*      evidence artifact
ASSUMP-*    explicit assumption
CTRL-*      control implementation statement
CERT-*      external qualification/certification statement
OPEN-*      unresolved question
DEC-*       architecture decision record
RISK-*      risk register item
```

## 22.2 Requirement object minimum schema

Every requirement should carry at least:

```yaml
id: SEC-EXAMPLE-001
statement: "..."
source_type: authoritative | guidance | proposed | derived
source_refs: [Sx, Sy]
scope: ground | flight | both | research
priority: critical | high | medium | low
verification: analysis | inspection | test | demonstration | independent-evaluation
applies_to: [...]
assumptions: [ASSUMP-...]
risks: [RISK-...]
implements: [THR-..., MIS-...]
verified_by: [TEST-...]
evidence: [EVID-...]
status: proposed | accepted | implemented | verified | retired
owner: ...
last_reviewed: YYYY-MM-DD
```

The exact schema can evolve, but the concepts must remain stable.


## 22.3 Initial Saxum-derived requirement seeds

These are **proposed Saxum requirements**, not claims that an external agency already requires these exact formulations. They are intended to give the engineering team concrete starting points. Each must eventually be accepted/rejected through requirements review and traced to tests/evidence.

| ID | Proposed requirement | Scope | Verification |
|---|---|---|---|
| `PLAT-TRUST-001` | Every hardened profile shall define its hardware/firmware root of trust and the complete chain of code that depends on it. | both | inspection + analysis |
| `SEC-BOOT-001` | F2+ profiles shall verify the authenticity/integrity of executable boot artifacts before execution, or record an approved compensating architecture. | flight | test |
| `SEC-TCB-001` | Every profile claiming a defined security property shall publish an explicit TCB inventory and trust-boundary diagram. | both | inspection |
| `SEC-ISO-001` | A compromise of a non-critical workload shall not, by design, provide unrestricted authority over a more critical workload. | both | adversarial test + analysis |
| `SEC-LEAST-001` | Hardened profiles shall ship only the services, interfaces, privileges, and kernel functionality required by the profile. | both | inspection + test |
| `CRYPTO-KEY-001` | Build-signing, update-signing, platform-attestation, and mission-command authority shall be separable identities even when a deployment chooses a shared physical security module. | both | architecture review + test |
| `CRYPTO-REC-001` | Every cryptographic authority used by a deployable profile shall have a documented compromise/revocation/replacement procedure. | both | analysis + demonstration |
| `COMMS-CMD-001` | Mission-command interfaces shall expose cryptographic authentication state and shall not equate network reachability with command authority. | ground + flight | test |
| `COMMS-TIME-001` | Security-sensitive command and event processing shall define behavior for trusted-time loss, disagreement, rollback, and replay-window ambiguity. | both | fault injection |
| `COMMS-PNT-001` | Flight profiles shall expose an explicit PNT trust/health state so mission software can distinguish valid navigation/time from denied, degraded, or suspicious inputs. | flight | HIL + fault injection |
| `RES-REC-001` | Failed activation shall preserve at least one previously verified bootable/known-good recovery state unless an approved mission-specific exception exists. | both | test |
| `RES-REC-002` | Recovery mechanisms shall be evaluated for independence from the failure or compromise they are intended to recover from. | both | analysis + fault injection |
| `RES-ANTIROLL-001` | The update/recovery architecture shall define how security anti-rollback interacts with mission-safe rollback. | both | design review + test |
| `RES-FAULT-001` | Hardened profiles shall define deterministic responses for specified classes of storage, memory, timing, communication, and process faults. | both | fault injection |
| `ENV-RAD-001` | Flight profiles shall explicitly record the radiation/environment assumptions relevant to software recovery behavior; software mitigation shall not be represented as a substitute for hardware radiation assurance. | flight | inspection + test |
| `SAFE-BOUND-001` | Cybersecurity controls shall not silently bypass safety interlocks or mission-authority constraints; security recovery behavior shall be analyzed for safety effects. | flight | hazard analysis + test |
| `RT-EVID-001` | Every real-time claim shall identify target hardware, kernel/build configuration, workload, timing objective, measurement method, and observed worst-case/jitter evidence. | flight | benchmark |
| `SCM-PROV-001` | Every release artifact shall carry machine-readable provenance identifying source revision, declared inputs, toolchain and build identity. | both | automated test |
| `SCM-REPRO-001` | The build system shall record whether each release is byte-for-byte reproducible, explainably non-identical, or not reproducible. | both | automated test |
| `SCM-FW-001` | Platform/peripheral firmware that influences the security boundary shall be inventoried and included in the applicable assurance argument even when it is not open source. | both | inspection |
| `EVID-ID-001` | Every assurance evidence bundle shall be bound to an exact configuration identity and shall declare evidence expiry/revalidation triggers. | both | inspection |
| `TEST-ATTACK-001` | Adversarial testing shall include scenarios in which individual defensive assumptions are deliberately violated rather than testing only the expected attack path. | both | adversarial test |
| `TEST-REC-001` | Recovery testing shall demonstrate restoration after corrupt/failed updates, persistent-state corruption, and loss of normal management connectivity. | both | fault injection |
| `TEST-DIV-001` | Claimed diversity shall be accompanied by a documented common-mode analysis covering shared code, tools, requirements, hardware, data and trust anchors. | flight | analysis |
| `GOV-CLAIM-001` | No Saxum release documentation shall use an unscoped claim that the platform is secure, certified, military-grade, radiation-hardened, or resistant to arbitrary adversaries. | both | documentation review |

## 22.4 Assurance case

Saxum should adopt an explicit **claim-argument-evidence** structure:

```text
TOP CLAIM
  Saxum profile X satisfies its defined security/resilience objectives
      |
      +-- CLAIM: trusted boot boundary is protected
      |      +-- EVID: secure-boot test report
      |      +-- EVID: firmware measurement logs
      |      +-- EVID: key provenance record
      |
      +-- CLAIM: compromise is bounded
      |      +-- EVID: isolation tests
      |      +-- EVID: adversarial test results
      |      +-- EVID: information-flow analysis
      |
      +-- CLAIM: known-good recovery works
      |      +-- EVID: rollback test
      |      +-- EVID: offline-recovery test
      |      +-- EVID: corruption/fault injection test
      |
      +-- CLAIM: build is reproducible and traceable
             +-- EVID: independent rebuild
             +-- EVID: SBOM
             +-- EVID: signed provenance
```

Saxum should not attempt to prove absolute security. It should prove **defined claims under explicit assumptions and test conditions**.

### 22.6 Additional requirement seeds for v4

The following additional seeds close several architecture gaps identified during the v4 review. They are proposed requirements until accepted through normal requirements review.

| ID | Proposed requirement | Scope | Verification |
|---|---|---|---|
| `PLAT-FW-002` | Security-relevant platform and peripheral firmware shall be versioned, provenance-tracked, and included in the applicable trust-boundary/evidence model. | both | inspection |
| `PLAT-DBG-001` | Production profiles shall define the lifecycle state and authorization model of debug, JTAG, SWD, serial boot, recovery consoles, and other privileged physical interfaces. | both | inspection + test |
| `SEC-BMC-001` | Where a BMC or equivalent management controller exists, the threat model shall treat it as an independent computing environment unless independence is demonstrated otherwise. | ground/flight | analysis |
| `SEC-DMA-001` | Device DMA shall be bounded by hardware isolation such as an IOMMU where available, or by an explicitly documented compensating architecture. | both | test + analysis |
| `CRYPTO-PQC-001` | Security-relevant long-lived profiles shall record their PQC migration posture and cryptographic-agility mechanism, including algorithm replacement and artifact/key-size implications. | both | inspection + analysis |
| `RES-DIV-001` | Recovery diversity claims shall identify common firmware, toolchain, libraries, hardware, credentials, data, and operational dependencies that could create common-mode failure. | both | analysis |
| `AI-AUTH-001` | Autonomous or AI-derived actions shall cross an explicit command-authority policy boundary; model output shall not itself constitute mission command authority. | both | architecture review + test |
| `EVID-INVALID-001` | Evidence records shall list revalidation triggers and the claims invalidated by each trigger. | both | inspection |
| `SCM-OFFLINE-001` | A release process intended for controlled/offline customers shall document an independently reproducible rebuild path without reliance on a live Saxum service. | both | demonstration |
| `TEST-CROSS-001` | Verification shall include combined fault/attack scenarios where technically relevant, including storage corruption, radiation-induced upset, power interruption, link loss, and adversarial input. | flight | HIL/fault injection |

### 22.7 Assurance-case structure

For high-assurance profiles, the minimum assurance argument should follow:

```text
CLAIM
  |
  +-- scope/configuration
  +-- threat model
  +-- assumptions
  +-- architectural argument
  |      +-- trust boundaries
  |      +-- isolation
  |      +-- prevention
  |      +-- detection
  |      +-- containment
  |      +-- recovery
  |
  +-- evidence
         +-- analysis
         +-- test
         +-- inspection
         +-- formal result
         +-- independent evaluation

  -> residual risk
  -> acceptance authority
  -> revalidation triggers
```

Agents shall avoid the pattern `requirement -> test passed -> secure`. A passing test is evidence for the behavior tested; it does not prove unstated properties.

## 22.5 Evidence bundle

Every security-profile release should be able to produce an evidence bundle containing:

- immutable build identifier;
- source revision(s);
- input closure/dependency manifest;
- hardware identification;
- firmware versions;
- configuration/profile identifier;
- SBOM;
- provenance attestations;
- vulnerability-scan results;
- static-analysis results;
- tests and logs;
- fault-injection results;
- recovery results;
- cryptographic artifact hashes;
- requirement-to-test traceability;
- open findings;
- residual-risk statements;
- reviewer/independence metadata.

The bundle should be exportable as human-readable Markdown plus machine-readable JSON/YAML, and where practical OSCAL.

---
~~~~

### strategy.md, chapter 26: Command Authority/Comms/Identity/Crypto

About space-54. Turned down, whole or in part: space-54. From a proposal, and not checked by this project.

~~~~markdown
# 26. Command Authority, Communications, Identity, and Cryptographic Lifecycle

The spacecraft command path deserves its own security domain because compromise of command authority can defeat otherwise excellent OS isolation.

NASA-STD-1006A explicitly addresses protection of command and control, backup command paths, PNT resilience, and interference detection. [S4]

Saxum should define:

## 26.1 Identity hierarchy

```text
mission root authority
   |
   +-- operations authority
   +-- maintenance authority
   +-- update authority
   +-- recovery authority
   +-- emergency/safe-mode authority
```

Research must determine when authorities may be merged and when separation is mandatory.

## 26.2 Key lifecycle

Design for:

- provisioning;
- root-key custody;
- rotation;
- revocation;
- expiration;
- compromise response;
- recovery after key loss;
- offline key handling;
- split authority where mission risk requires it;
- anti-rollback interaction;
- cryptographic-agility metadata;
- future algorithm replacement.

## 26.3 Cryptographic agility

Saxum must not bake a single algorithm family into the architecture. Treat algorithms as replaceable policy/configuration components subject to validated implementation choices and mission authority.

PQC should be researched explicitly because NIST finalized its first post-quantum FIPS standards in 2024 and government systems are expected to plan for migration. [S75]

Do not conclude that PQC is automatically appropriate for every flight path; assess message size, processor cost, memory, latency, radiation effects, interoperability, and the required security lifetime.

## 26.4 Command fail-safe behavior

Research and specify what happens when:

- command authentication fails repeatedly;
- command source identity becomes ambiguous;
- the primary ground station disappears;
- the backup command path is unavailable;
- time is inconsistent;
- telemetry authenticity is uncertain;
- cryptographic keys are suspected compromised;
- software update provenance fails;
- a command is valid cryptographically but unsafe operationally.

This last case is critical: **cryptographic authenticity is not equivalent to mission legitimacy or safety**.

---
~~~~

### findings.md, chapter 104: Ground operations

About space-51. Turned down, whole or in part: space-51. From a proposal, and not checked by this project.

~~~~markdown
# 104. Corpus Expansion: Ground Operations Interoperability

### Research answer
NOS3, Open MCT, AMMOS, Yamcs/OpenC3, and OpenSatKit demonstrate that mission operations can be composed from swappable ground components rather than a monolithic operating environment. [S129][S130][S131][S133]

### Implementation consequence
Saxum Ground should be an infrastructure/security layer that hosts and connects established mission applications. Stable interfaces and reproducible integration environments should be prioritized over a new proprietary mission-control stack.

### Remaining proof / action
Build a representative mission packet/command loop and measure interoperability and failure recovery across at least two ground ecosystems.

### Evidence
[S129][S130][S131][S133]
~~~~

### findings.md, chapter 106: Public data from satellites

About space-68. Turned down, whole or in part: space-68. From a proposal, and not checked by this project.

~~~~markdown
# 106. Corpus Expansion: Public Telemetry Datasets

### Research answer
OPSSAT-AD v2 contains real OPS-SAT telemetry and benchmark results across 30 anomaly-detection algorithms; its published MIT license permits reuse, subject to retaining the required notice. The ESA Anomaly Dataset adds curated anomaly data from three missions. [S145][S146]

### Implementation consequence
Use these datasets as fixed regression inputs for anomaly/FDIR research and compare Saxum implementations against the published benchmark methodology. Do not imply that telemetry anomaly detection is itself cybersecurity detection or that these datasets represent every spacecraft class.

### Remaining proof / action
Acquire and locally hash the datasets in the Saxum research environment where allowed; record the license files and exact versions.

### Evidence
[S145][S146]
~~~~

### findings.md, chapter 107: Radiation

About space-68. Turned down, whole or in part: space-68. From a proposal, and not checked by this project.

~~~~markdown
# 107. Corpus Expansion: Radiation Evidence and RadPC

### Research answer
NASA NEPP, ESA's radiation-test database, NASA radiation compendia, and RadPC provide public component/fault evidence and experimental architectures for radiation-induced faults. RadPC particularly demonstrates recovery through redundant FPGA cores, memory scrubbing, ECC, and software-implemented fault tolerance; related work now addresses cyber plus radiation resilience. [S147][S148][S149][S150][S151][S152][S153]

### Implementation consequence
Saxum's radiation strategy must use empirical fault models and data rather than assuming generic random bit flips. Software recovery mechanisms should be evaluated against fault distributions appropriate to the target hardware.

### Remaining proof / action
Select target processor/FPGA technologies and map published SEE/TID/DDD data into a Saxum fault-injection campaign.

### Evidence
[S147][S148][S149][S150][S151][S152][S153]
~~~~

### findings.md, chapter 108: HPSC, a processor for spacecraft

About space-68. Turned down, whole or in part: space-68. From a proposal, and not checked by this project.

~~~~markdown
# 108. Corpus Expansion: HPSC and the Flight Linux Target

### Research answer
NASA's HPSC work is an unusually direct precedent for open RISC-V-based spaceflight computing with hardware security/root-of-trust elements and an optimized Linux software stack. [S139][S140]

### Implementation consequence
HPSC should become a principal reference for Saxum's flight Linux profile when access permits. The comparison must include Linux versus RTOS configurations on the same platform rather than comparing unrelated hardware.

### Remaining proof / action
Obtain the public HPSC BSP/software artifacts, map them to Saxum interfaces, and define a repeatable benchmark suite.

### Evidence
[S139][S140][S141]
~~~~

### findings.md, chapter 110: Isolation with other kernels

About space-68. Turned down, whole or in part: space-68. From a proposal, and not checked by this project.

~~~~markdown
# 110. Corpus Expansion: High-Assurance Isolation Alternatives

### Research answer
seL4, RTEMS qualification, XtratuM/PikeOS, Bao, SELENE, and historical SIFT research demonstrate different approaches to isolation, partitioning, formal assurance, mixed-criticality execution, and fault-tolerant scheduling. [S154][S155][S156][S157][S158][S159][S160][S161]

### Implementation consequence
Saxum should keep a partitioned-Linux/high-assurance research profile instead of assuming the monolithic Linux kernel is the only architecture. The selection criteria are TCB size, evidence cost, determinism, hardware support, recoverability, maintainability, and mission workload fit.

### Remaining proof / action
Create a comparative matrix and run at least one common workload under Linux-only, Linux+partitioning, and a qualified/comparative RTOS configuration.

### Evidence
[S154][S155][S156][S157][S158][S159][S160][S161]

# 111. Corpus Expansion: Machine-Readable Assurance

### Research answer
NIST OSCAL, in-toto, SLSA, and Sigstore provide complementary mechanisms for machine-readable controls/assessments, supply-chain integrity, provenance, signing, and transparency. [S164][S165][S166][S167]

### Implementation consequence
Saxum's assurance artifacts should be designed so that a future authorization/evaluation workflow can consume structured requirements and evidence rather than relying exclusively on prose documents.

### Remaining proof / action
Create an OSCAL component/profile and link it to one build's provenance, SBOM, test reports, and configuration identity.

### Evidence
[S164][S165][S166][S167]
~~~~

### findings.md, chapter 112: Space-link security

About space-54. Turned down, whole or in part: space-54. From a proposal, and not checked by this project.

~~~~markdown
# 112. Corpus Expansion: Space-Link Security

### Research answer
CCSDS SDLS and NASA's CryptoLib/AerLock/GSFC-STD-8012 provide concrete patterns for data-link authentication/confidentiality and mission integration. [S12][S135][S136][S137]

### Implementation consequence
Saxum should treat transport/data-link protection as distinct from command authority. The OS should provide protected primitives and interfaces; mission software must still define who is authorized to command what.

### Remaining proof / action
Prototype a CCSDS-compatible secure command/telemetry path with explicit key lifecycle, replay handling, failure behavior, and operator authorization boundaries.

### Evidence
[S12][S135][S136][S137]
~~~~

### findings.md, chapter 114: Updated communications-security baseline

About space-54. Turned down, whole or in part: space-54. From a proposal, and not checked by this project.

~~~~markdown
# 114. Corpus Expansion: Updated Communications-Security Baseline

### Research answer
GSFC-STD-8012 is a 2026 active GSFC bulk-security standard for spacecraft communications and should be tracked alongside CCSDS SDLS rather than treated as a replacement. [S137]

### Implementation consequence
The communications profile shall record which requirements derive from CCSDS and which are GSFC-specific implementation guidance. The architecture must remain adaptable to customer-specific national/security authority requirements.

### Remaining proof / action
Map GSFC-STD-8012 requirements to the Saxum secure communications profile and identify non-applicable or mission-specific items.

### Evidence
[S137]
~~~~

### findings.md, chapter 109: A package list that also names proofs and licenses

About space-72. From a proposal, and not checked by this project.

~~~~markdown
# 109. Corpus Expansion: High-Assurance SBOM/Proof Integration

### Research answer
NASA EPSCoR's seL4/SBOM project explores multi-tier software bills of materials and signed function-level information while preserving formal proof and licensing relationships, targeting HPSC and related platforms. [S138]

### Implementation consequence
Saxum should research a provenance model that can bind high-assurance components to source revisions, proof artifacts, licenses, build inputs, and binary outputs without requiring every ordinary package to carry function-level proof metadata.

### Remaining proof / action
Prototype the data model on one formally analyzed component and one ordinary component to measure complexity and utility.

### Evidence
[S138]
~~~~

### space-30, no chapter of its own

About space-30. Turned down, whole or in part: space-30. From a proposal, and not checked by this project.

Given to the studio. What is kept of it is a note the project keeps for other projects, and no chapter of the documents
carries it.

### space-66, no chapter of its own

About space-66. From a proposal, and not checked by this project.

Spread over question 52 and questions 17 to 21 of findings.md, and no single chapter carries it.

### space-74, no chapter of its own

About space-74. From a proposal, and not checked by this project.

Spread over questions 49 and 56 of findings.md, and no single chapter carries it.
