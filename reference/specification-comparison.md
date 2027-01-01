# How this specification compares with others

This page compares the Saxum specification with the documents that other systems and standards bodies publish. It says
where they are better, where this specification stands, and what was changed because of them. The comparison was made
with version 0.9. The rule numbers are permanent, so they lead to the present text. It binds nothing. A rule that came
from here is in the specification under its own number.

All documents were read on 2026-12-23. "In part" means that only some chapters were read, and nothing
is said here about the rest.

## What was read

| document | edition | kind | read |
|---|---|---|---|
| POSIX.1-2024, Base Definitions | Issue 8 | standard for the interfaces of an operating system | in part |
| ISO/IEC Directives, Part 2 | 8th, 2018 | rules for writing international standards | the text of the 8th edition. The 9th was not read |
| FreeBSD Handbook, manual pages, security page, and Documentation Project Primer | live pages, 15.1-RELEASE | guide, reference pages, and rules for writing them | in part |
| Debian Policy Manual | 4.7.4.1 | rules for the packages of a distribution | in part |
| Fedora Release Criteria: overview, Basic, Beta, and Final | Fedora 45 | conditions for publishing a release | in full |
| Fedora Packaging Guidelines | commit b23ee7d | rules for packages | in part |
| Gentoo Package Manager Specification | EAPI 9 | interface specification | in part |
| Gentoo Developer Manual | live pages | working rules for packages | in part |
| NixOS manual, GNU Guix manual | 26.11, 1.5.0 | manuals for users | in part |
| Alpine release table and security tracker, openSUSE lifetime and testing pages | live pages | support periods, whole-system tests | in full |
| Android Compatibility Definition | Android 17 | numbered requirements for a device, with a test suite | in part |
| Protection Profile for General Purpose Operating Systems | 4.3 | security requirements, each with an evaluator's test | in part |
| Filesystem Hierarchy Standard | 3.0 | standard for directories | in part |
| Linux Standard Base | 5.0 | standard for binary programs | table of contents |
| UAPI Group specifications | 1.0, two drafts at 0.1 | boot, partitions, images, configuration files | eight, seven of them nearly in full |
| freedesktop.org specifications | current index | desktop interfaces | index, and samples of nine |
| Fuchsia, Qubes OS, Apple Platform Security | current pages | descriptions of an architecture and its security | in part |
| Rust Reference, Ferrocene Language Specification, RISC-V manuals and tests, ECMAScript and Test262 | current drafts | specifications whose rules are tied to tests | in part |
| RFC 2119, RFC 8174 | 1997, 2017 | the key words MUST, SHOULD, and MAY | in full |
| W3C Specification Guidelines | 2005 | rules for conformance clauses | in part |
| NASA Systems Engineering Handbook, Appendix C | 2016 | how to write a requirement | that appendix in full |

Among the distributions named in the table above, none publishes one document of requirements for the finished system.
Others may: the end of this page says what was not read. Debian and Fedora publish rules for packages, Fedora adds
conditions for a release, and FreeBSD publishes a handbook and reference pages. The nearest relatives of this document
are the Android definition and the protection profile.

## Where others are better

| subject | who, and how | what this project does about it |
|---|---|---|
| A guide for the person at the keyboard | FreeBSD, with a handbook in many languages | §14 requires one [14-3]. It is not written |
| A reference page for every command | FreeBSD, with manual pages in one fixed order | §14 requires them [14-4] and says what each contains. None exists |
| A test for every requirement, found by its number | Android, Test262, RISC-V, and the protection profile | every rule has a number now. Stage 5 of the roadmap ties the tests to them |
| Years of use by outside readers | all of them | there is no substitute. Errors are found by being read, and few people have read this |
| Published pages and a printable book | all of them | a web page and a PDF with figures are made from the text. Trying them with people's tools is stage 4 of the roadmap |
| A promised time for security fixes, and a support period | Debian, Alpine, openSUSE, Fedora | declined while one person maintains the system. Known serious flaws are published instead [18.5-2] |
| A public process for changing the document | Debian, Gentoo, and Fuchsia | one person decides, and gives the reason. A process with roles for a committee does not fit one maintainer |
| A test of the finished system on real machines before each release | Fedora and openSUSE | §14 has the criteria. The tests that exist run in virtual machines |

## Where this one is stronger

| subject | what it does | what the others do |
|---|---|---|
| The difference between required and true | a rule that the system does not meet says so where it stands, and one command lists all of them | not found in the documents read |
| Reach | one document covers the start of the machine, services, sessions, security, updates, storage, the desktop, and installation | each of the others covers a part: packages, a release, one interface, or security |
| Taking a component out | §25 names every part of systemd and says what replaces it, what is left out, and what is missing. A script compares the list with systemd's source | no other list of this kind was found |
| A generation that has worked | an update is confirmed by a test and goes back by itself if it fails [19.7-1] | Android and Fuchsia do this too, and Fedora names a service for it on one edition. NixOS and Guix keep the old system and leave the choice to a person |
| Claims about storage | a filesystem has to declare what it guarantees, and nothing may be presented as stronger than its measurement [27.3-4] | not found elsewhere |
| Examples that are checked | each file format has an example, and a script compares it with its table | FreeBSD's rules ask for tested examples. The others were not seen to check theirs by program |

## Every gap that was found

The first column says what others require and version 0.8 did not. The second says where it is now.

### The system

| gap | now |
|---|---|
| a support period, a time for fixes, a place to report a flaw | §18.5: no period is promised, and the place and the known flaws are published |
| telling a person that an update exists, what it fixes, and whether a restart is needed | §9 |
| conditions that have to pass before a release | §14 [14-1] |
| figures for speed, with the method | [14-2] |
| the installer shows the disk it will erase and leaves the others alone | [17.7-4] |
| the processor, the memory, and the storage are checked before anything is written | [17.7-1] [17.7-2] |
| encryption offered by the installer, swap included | [17.7-6] and §25.9 |
| the chosen keyboard layout works when a disk is unlocked | [17.4-3] [25.9-1] |
| a system beside another one on the same disk, and both in one start menu | [17.7-19] to [17.7-23] |
| partitions made by hand, and a refusal of those that cannot start | [17.7-19] [17.7-24] [17.7-25] |
| an installer for the terminal beside the graphical one | [17-1] |
| erasing a person's data before a machine is given away | not decided (§17.7) |
| a changed password survives a restart, an update, and a return | [18.6-9] |
| number ranges for accounts, and service numbers that never change | [18.6-10] [18.6-11] |
| which files in `/etc` belong to the machine | [24.5-10] |
| which directories exist, and what a program does not find | §24.2 |
| the interfaces an application can rely on, in one table | §2.1 |
| programs that were built for another Linux | §2.1 and §3.4 |
| the program that opens a type of file, and removable media | [2.1-14] and §2.1 |
| accessibility from the login screen on, and in the installer | §2.1, [17.4-4] |
| the chosen language, input methods, and fonts | [17.4-2] and §2.1 |
| printing and Bluetooth, or a statement that they are missing | [2.1-11] |
| the name of the release and the edition in `/etc/os-release` | [2.1-12] |
| IPv6, WPA3, names inside a VPN, and the sign-in page of a public network | [25.8-1] to [25.8-3] |
| a user guide, manual pages, and notes for each release | [14-3] [14-4] [14-9] |

### Security

| gap | now |
|---|---|
| failed logins are slowed down, and the screen locks | [18.2-7] and §18.2 |
| home directories are closed to other people | [18.2-9] |
| remote login is safe on every machine that is not for tests | [18.2-6] |
| an application is confined, or shown as not confined | §18.4 and [22.7-1] |
| programs are built with the protections of the compiler, and a check reads the finished files | §18.8 |
| an old version with a known flaw can be stopped from starting | [18.10-7] |
| what is measured into which register of the security chip | §25.11 |
| the events that are recorded, and for how long | [18.10.1-5] and §18.10.1 |
| the threats, and what answers each | §18 |
| licenses, and the right to pass a package on | [18.3-3] [18.3-4] |

### The document

| gap | now |
|---|---|
| a permanent number for every rule | done, checked by `scripts/docform.py` |
| rule and explanation kept apart | rules stand in lists of their own, and what follows them explains |
| what a claim of conformance says | §23.8 |
| what a reader does where the text is silent | front of the document |
| who the document is for, and where to begin | front of the document |
| outside standards with their editions, and abbreviations | front of the document |
| an example of every format | Appendix C |
| rules that were removed | Appendix D |
| a test named beside each rule | stage 5 of `ROADMAP.md` |
| who may grant an exception | [14-1] for a release |
| how to report an error, and who approves a change | stage 6 of `ROADMAP.md` |

## Looked at and not taken over

- **Extension images, a kernel in one signed file, and drivers in separate processes.** They answer the
  same questions as generations, a signed bootloader, and the kernel's own drivers, in another way.
- **The whole Filesystem Hierarchy Standard.** Programs live in the store, so most of its directories
  would be empty. §24.2 says which ones exist.
- **An installer that fetches packages.** §17.7 forbids it and says what would reopen the question.
- **A separate volume for reasons**, as POSIX has. The reason stands beside its rule here, because an
  implementer who does not see the reason repeats the mistake that led to the rule.
- **A named owner, parent, and method for each rule**, as NASA's handbook asks. There is one owner. The
  method comes with stage 5 of the roadmap.

## What was not read

The Linux Standard Base beyond its contents. Most of the Android definition's chapters on devices. The
bodies of the ECMAScript, Rust, and Ferrocene specifications. The MIME Applications specification and
the manual page of `/etc/os-release`. The 9th edition of the ISO directives. Void Linux, Chimera Linux,
OpenBSD, NetBSD, and the Windows hardware requirements. A later reading that finds something better
belongs in the first table of this page.

## Sources

Most of these are the current text and move on. The editions that were read are in the table above. The sites marked
with a star refuse programs, so those addresses were not opened again on 2026-12-27:

- POSIX.1-2024: <https://pubs.opengroup.org/onlinepubs/9799919799/>
- ISO/IEC Directives, Part 2 *: <https://www.iso.org/directives-and-policies.html>
- FreeBSD: <https://docs.freebsd.org/en/books/handbook/>, <https://docs.freebsd.org/en/books/fdp-primer/>, and
  <https://www.freebsd.org/security/>
- Debian Policy: <https://www.debian.org/doc/debian-policy/>
- Fedora: <https://fedoraproject.org/wiki/Fedora_Release_Criteria>,
  <https://fedoraproject.org/wiki/Fedora_45_Final_Release_Criteria>, and *
  <https://docs.fedoraproject.org/en-US/packaging-guidelines/>
- Gentoo: <https://projects.gentoo.org/pms/9/pms.html> and <https://devmanual.gentoo.org/>
- NixOS: <https://nixos.org/manual/nixos/stable/>. GNU Guix: <https://guix.gnu.org/manual/en/html_node/>
- Alpine: <https://alpinelinux.org/releases/> and <https://security.alpinelinux.org/>
- openSUSE: <https://en.opensuse.org/Lifetime> and <https://openqa.opensuse.org/>
- Android 17: <https://source.android.com/docs/compatibility/17/android-17-cdd>
- Protection profile 4.3:
  <https://www.niap-ccevs.org/static_html/protection-profile/469/OS%204.3%20PP/index.html>
- Filesystem Hierarchy Standard: <https://specifications.freedesktop.org/fhs/latest/>
- Linux Standard Base *: <https://refspecs.linuxfoundation.org/lsb_5.0.0/>
- UAPI Group: <https://uapi-group.org/specifications/>
- freedesktop.org: <https://specifications.freedesktop.org/>
- Fuchsia: <https://fuchsia.dev/fuchsia-src/concepts>. Qubes OS:
  <https://doc.qubes-os.org/en/latest/developer/system/architecture.html>. Apple:
  <https://support.apple.com/guide/security/welcome/web>
- Rust: <https://doc.rust-lang.org/reference/> and <https://rust-lang.github.io/fls/>
- RISC-V: <https://docs.riscv.org/reference/home/index.html> and
  <https://github.com/riscv-software-src/riscv-tests>
- ECMAScript: <https://tc39.es/ecma262/> and <https://github.com/tc39/test262>
- RFC 2119 and RFC 8174: <https://www.rfc-editor.org/info/bcp14>
- W3C Specification Guidelines: <https://www.w3.org/TR/2005/REC-qaframe-spec-20050817/>
- NASA, Appendix C: <https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/>
