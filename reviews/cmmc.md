# CMMC and NIST SP 800-171

`cmmc.md`, made on 2027-01-01 from draft 0.14 of the specification.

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

How a system can help a company to meet the security standard of the U.S. defense industry. The standard certifies a
company and never an operating system.

What the government of the United States publishes, and what counts:

| document | where |
|---|---|
| SP 800-171, revision 2, the requirements | <https://doi.org/10.6028/NIST.SP.800-171r2> |
| SP 800-171A of 2018, the questions of an assessor for them | <https://doi.org/10.6028/NIST.SP.800-171A> |
| SP 800-171, revision 3 | <https://doi.org/10.6028/NIST.SP.800-171r3> |
| SP 800-171A, revision 3 | <https://doi.org/10.6028/NIST.SP.800-171Ar3> |
| the CMMC program, 32 CFR part 170 | <https://www.ecfr.gov/current/title-32/subtitle-A/chapter-I/subchapter-G/part-170> |

**Decided for this subject:**

- There is no switch with the name of a standard (§18.10). What a company needs can be turned on by anybody, each thing
  by itself: a second factor, a tested cryptographic module, a copy of the audit trail on another machine. Some defaults
  of the workstation are looser, such as the open console.
- Both Revision 2 and Revision 3 of NIST SP 800-171 are answered by this specification.
- [18.10-13] to [18.10-16] say what may be claimed without a certificate. One person cannot promise a time for repairs,
  and the documents say so.

**What the editor thinks:**

- **The goal is good and the claim is too large.** "Easier than any other operating system" cannot be shown today. What
  can be shown is a report that answers an assessor's questions with evidence from the machine.
- **The deadlines are those of the company.** 3.14.1 asks the company to set the times for finding, reporting, and
  correcting flaws, and to keep them. I first called that a conflict with a project that promises no time. James
  corrected me on 2026-12-26: the system provides the tools, and compliance comes from what the company does.
- **What the system owes, then,** is to say soon and honestly which flaws are open and which are fixed (§18.5), to make
  an update and its proof little work, and to let the company replace a part when it cannot wait. The last is the
  weakest. Show the shortest way for a company to repair one package by itself.
- **One requirement is about the product.** 3.13.11 asks for validated cryptography. No action of the company replaces
  the certificate of the module, and this system was not among those on which the module was tested.
- **I turned down a setting with the name CMMC**, because a company would take it for a certificate. A setting with
  another name that turns on the same things together might be useful. I did not weigh that enough.
- **What would change my mind:** the words of an assessor, or of a small company that went through it, about what cost
  them the most time.

## Part 2: questions of the project

- **A table**: requirement, what the system does for it, what only the company can do, and which file or command proves
  it. `sp800-171r2-evidence-inventory.md`, which comes with this file, has begun with it.
- **The state of the program** changes. Say what is in force on the day of writing, with the source at the department
  itself.
- **Cryptography with a certificate** (FIPS 140-3): which module could a small distribution use as it is, and what does
  each patch do to its certificate?

## Part 3: open ideas

None is open. Part 2 is the work.

## Part 4: waiting

None.

## Part 5: turned down

The editor's judgment, with what speaks for each and against it. Rebut it where it is wrong.

An idea below marked (in part) is refused in part. The same number stands in part 7, accepted.

| idea | what it is | why |
|---|---|---|
| CM-2 (in part) | A strict configuration for such companies | [18.10-14]. A setting with the name CMMC. For it: a company looks for that word. Against it: a company is certified and never a system, and strict settings that only one switch brings are missing for everybody else. Kept: the report says for each requirement what this machine shows |
| CM-2 (in part) | A strict configuration for such companies | §18.5. A promised time for fixes. For it: it is the first thing that a careful buyer reads. Against it: one person cannot keep it. Kept: afterward the notes say how long it took ([18.5-11]) |

## Part 6: given to another project

None.

## Part 7: what the specification has already

| idea | what it is | where |
|---|---|---|
| CM-2 | A strict configuration for such companies | §18.10. The Server posture |
| CM-3 | The security rules of the U.S. government (NIST SP 800-171) as an input | §1.1, §25.6. The goal, and the records of logins |
| CM-4 | A program gives up the rights it does not need | §25.15. For services |
| CM-5 | Logins, privileges, and changes are recorded | [18.10.1-2], [18.10.1-5] |
| CM-6 | It can be shown which system ran at a given time | §0.3, §19.8. The order of the systems |
| CM-7 | The machine finds out when it does not run what it claims | [9-15], [9.2-6]. For services and permissions |
| CM-8 | Signed packages from known sources that can be rebuilt | §18.3 |
| CM-10 | Which edition of the rules applies | front matter. Revisions 2 and 3 are both named. [18.10-11] says which one a machine is measured against |
| CM-1 | An operating system cannot be certified for CMMC, and can help a company to be | [18.10-13], [18.10-14], [18.10-15] |
| CM-3 | The security rules of the U.S. government (NIST SP 800-171) as an input | §1.1, [18.10-11] |
| CM-4 | A program gives up the rights it does not need | [18.4-4], [18.4-5]. Two steps that need no Flatpak |
| CM-4 | A program gives up the rights it does not need | [18.10-22]. And no program becomes root without the person |
| CM-5 | Logins, privileges, and changes are recorded | [18.10.1-14] |
| CM-5 | Logins, privileges, and changes are recorded | [18.10.1-18], [18.10.1-19], [18.10.1-20]. The record is kept where an intruder cannot delete it |
| CM-6 | It can be shown which system ran at a given time | [0.3-12]. The time of each |
| CM-7 | The machine finds out when it does not run what it claims | [18.5-8], [18.5-9], [18.5-10]. When a person asks for it. For our server it takes about half a minute |
| CM-8 | Signed packages from known sources that can be rebuilt | [18.3-29], [18.3-30] |
| CM-9 | A report that answers the questions of an assessor | [18.10-9], [18.10-10], [18.10-12] |
| CM-9 | A report that answers the questions of an assessor | [18.10-23]. With the numbers that NIST gives the requirements |
| CM-11 | A second factor at the login, and validated cryptography | [18.10-17]. The second factor |
| CM-11 | A second factor at the login, and validated cryptography | [18.10-29], [18.10-33]. Also for the locked screen and for `doas` |
| CM-11 | A second factor at the login, and validated cryptography | [18.10.1-15], [18.10.1-16], [18.10.1-17]. Validated cryptography. Certificate 5586 names the systems on which OpenSSL 3.5.9 was tested, and this one is not among them (<https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5586>) |
| CM-12 | Rules that the newer edition adds are met now | §1.1, [18.10-11]. Both revisions count, and the stricter one holds |

### The rules in full

- **[0.3-12]** (not met) each entry of ACTIVATION_HISTORY MUST carry the time at which it was made and the kernel's
  identifier for that boot (§3.8). Otherwise nobody can say later which system ran at a given hour
- **[0.9-19]** (checked in part) systemd code MUST NOT be executed: not as PID 1, not as a supervisor, not as a service,
  and not as a library that a running process calls
- **[1-12]** (not met) the way from the first program to the start of the services, the emergency shell, and the whole
  way down MUST work without the dynamic C library. The build MUST list every program on that way, and MUST fail if one
  is dynamic
- **[8.2-1]** (met) an edition MUST be complete without any preset. It includes the desktop, a browser, and the everyday
  programs
- **[9-15]** (checked in part) the system MUST be able to report, for each service, whether the permission in force is
  the declared one, reading the same declaration that the applying step reads. If it cannot tell, it MUST say that
- **[9.2-6]** (met) `generation` MUST come from the running system. Reading it from the manifest would compare the
  manifest with itself
- **[18.3-24]** (not met) before a new revision of the build layer (SixOS and infuse) is used, all of its changes MUST
  be read, also those to code that runs only while a system is built. That code can change every program. The record of
  the update MUST say that it was done
- **[18.3-29]** (not met) for each package of a release it MUST be recorded whether it was built twice with the same
  result, built twice with a difference whose cause is known, built twice with one that is not, or built once
- **[18.3-30]** (not checked) a package that was built once MUST NOT be called reproducible
- **[18.4-4]** (not met) a program that is started from the menu, or by opening a file, SHOULD be started so that
  neither it nor anything it starts can gain privilege. The kernel has a switch for that, `no_new_privs`. The programs
  that cannot work that way MUST be on a declared list, such as a terminal, in which people use `doas`, and an AppImage,
  which mounts itself with `fusermount3`
- **[18.4-5]** (not met) a program that reads a file which nobody has opened, such as one that makes preview pictures,
  MUST be confined to that file and its own cache, and MUST NOT reach the network. Opening a folder is enough to start
  one
- **[18.5-8]** (not met) a person MUST be able to have every file of a kept generation compared with what was published.
  The result MUST name each package that differs, and each one without a signature, such as those that the machine built
  itself
- **[18.5-9]** (not met) a live medium MUST offer the same for an installed disk. It MUST use its own list of trusted
  keys, and not the one on the disk
- **[18.5-10]** (not met) the check on a running system MUST say that it finds damage, and cannot find an attacker who
  is root
- **[18.5-11]** (not met) the release notes MUST name each known flaw that the release fixes, with the day on which it
  became public and the day of the release. That shows afterward what is not promised beforehand
- **[18.10-9]** (not met) one command MUST report every row of the table of postures above and of the table in §18.10.1
  for the running machine: what is declared, what is in force, and where the two differ. A value that was not read MUST
  be shown as unknown and never as good
- **[18.10-10]** (not met) it MUST say what the machine started: the generation, the signed boot file with its digest
  and who signed it, whether the signature is valid now and the stored hash is right now, the kernel, and the initramfs
- **[18.10-11]** (not met) for each requirement of NIST SP 800-171 that a machine can meet, in revision 2 and in
  revision 3, the command MUST say what this machine shows for it and which part of the system does that. Where there is
  nothing it MUST say "none". A requirement that only one revision has MUST be shown for that one. Where both have it
  and one asks for more, the machine MUST be measured against that one
- **[18.10-12]** (not met) the report MUST also exist in a form for programs (§9)
- **[18.10-13]** (not checked) a published text MUST NOT call the system secure, certified, or compliant without naming
  what was tested, by whom, and against which revision of which standard
- **[18.10-14]** (met) a standard such as CMMC certifies a company and never an operating system. A text that speaks of
  support for one MUST say that
- **[18.10-15]** (not checked) evidence for one standard MUST NOT be presented as evidence for another
- **[18.10-16]** (met) a machine MUST NOT claim to be another operating system, or to be in a state that it did not
  measure
- **[18.10-17]** (not met) a deployment MUST be able to require a second factor, such as a security key, at every way of
  logging in: the login screen, the text console, and remote login. One that requires it MUST also refuse the open
  console
- **[18.10-22]** (not met) a program that a person starts MUST NOT be able to become root, or to act as a trusted user
  of the Nix daemon (§18.2), without that person giving a password or a second factor. A deployment that allows it MUST
  declare it, and the report below MUST show it. While a password is remembered, a program in the same terminal can use
  it
- **[18.10-23]** (not met) in that form each requirement MUST carry the number that NIST gives it, with the revision,
  and each result the time at which it was read
- **[18.10-29]** (not met) it MUST be able to require it for unlocking the screen and for `doas` too
- **[18.10-33]** (met) it MUST NOT be possible to turn this on before a second key, or a recovery code, has opened a
  login on this machine once. Whoever loses the only key is locked out
- **[18.10-46]** (not met) a bootloader that starts unchecked files as long as no hash of its configuration is stored
  MUST NOT be signed without that hash. Limine up to 12.11.3 is one. Its configuration is then the same for every
  generation and names fixed places on the boot filesystem
- **[18.10.1-2]** (met) the audit rules MUST be loaded at boot, before anyone can log in. Some of what they watch
  happens before the first session
- **[18.10.1-5]** (not met) these events MUST be recorded: a login and a failed one, the use of `doas`, a change of an
  account or a group, a mount, and the start and stop of auditing itself. Each record says what, when, where, from which
  source, with what outcome, and by whom
- **[18.10.1-14]** (not met) so MUST these: a refused use of `doas` or of polkit, a change of generation, a restore, a
  change of a key that the system trusts, and a change of the state of Secure Boot
- **[18.10.1-15]** (not met) a deployment MUST be able to select such a module. It MUST be built from the unchanged
  source of its certificate, by the steps that its security policy gives, and MUST pass its own test on each machine
- **[18.10.1-16]** (not met) the report of §18.10 MUST name the certificate, the version, and the programs that use the
  module, and MUST list what encrypts without it, such as the kernel for the disk
- **[18.10.1-17]** (not checked) the words "validated" and "FIPS" MUST NOT be used for the system
- **[18.10.1-18]** (not met) a deployment MUST be able to send its trail to another machine of its owner while the
  events happen. It is off unless the owner turns it on ([18.11-1]). The way MUST be encrypted, and each side MUST prove
  who it is
- **[18.10.1-19]** (not met) what was sent MUST NOT be changeable from the machine that sent it. Whoever is root there
  can delete the trail that stayed
- **[18.10.1-20]** (not met) while the other machine cannot be reached, records MUST be kept and sent later, and the
  status report MUST say so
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

### cmmc.md, chapter CMMC-aware system profiles

About CM-2. Turned down, whole or in part: CM-2. From a proposal, and not checked by this project.

~~~~markdown
# One particularly interesting possibility: CMMC-aware system profiles

This is something I'd seriously consider for Saxum.

Instead of one generic system:

```text
Saxum Desktop
Saxum Server
```

you could have:

```text
Saxum
├── workstation
├── server
├── development
├── hardened
└── cmmc
```

The `cmmc` profile could turn on a predefined security baseline:

```text
mandatory auditing
strict authentication
least privilege
application sandboxing
secure logging
network restrictions
disk encryption
secure boot integration
automatic security updates
controlled removable media
configuration locking
immutable system generations
cryptographic verification
```

while producing **machine-readable evidence** about what is configured.

That last part is extremely important.

---
~~~~
