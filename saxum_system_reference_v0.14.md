# Saxum System Reference

## Version

Draft 0.14

- **replaces**: version 0.13
- **editor**: James Manring
- **source**: <https://github.com/jdmanring/saxum-specification>
- **license**: the text is under CC BY-SA 4.0
  (<https://creativecommons.org/licenses/by-sa/4.0/>), and the code in it under
  MPL-2.0 (<https://www.mozilla.org/MPL/2.0/>). A system that is built from
  this text may have any license
- **errors**: in an issue on this repository, with the section and the words
  that are wrong. CONTRIBUTING.md says what else makes one usable

Products are named because the system uses them or was compared with them.
Their names are the trademarks of their owners.

## Purpose

Define a reproducible, systemd-free Linux architecture with:

- a system compiled from one declaration by Nix
- a strict separation between build time and run time
- s6 as PID 1 and service supervisor
- the Limine bootloader (§5.1)
- desktop editions on KDE Plasma 6 and XFCE, and a server edition (§2)
- NVIDIA graphics for gaming and streaming
- applications from Nix, Flatpak, and converted packages (§22.4)

This document states what the system must be and why. What has been built, how
to build it, and how to run it are in the implementation repository, `saxum`.
`README.md` says whether it is public. Where the two disagree about what is
required, this document is right. Where they disagree about what exists, the
implementation is.

## Scope

This document covers the whole installed system and the medium that installs
it: how it is built, how it starts and stops, its services, its storage, its
security, its updates, and what a person meets on its screen.

It does not cover:

- the inner workings of the programs it is made of. It says which are used,
  what is required of them, and how they are joined
- instructions. A person who uses the system reads the user guide (§14), and a
  person who builds it reads the implementation's own documents
- other systems. Where one is named, that is a reason or a comparison

## Who this document is for

| reader | where to start |
|---|---|
| a person or a program that builds the system | section 0, then the section at hand and the sections it points to |
| a person who audits it | §23.8, §18, and every "Not met" |
| a person who packages software for it | §3, §4, §25 |
| a person who administers it | §9, §17.9, §18.10, §19 |
| a person who decides whether to use it | §1, §11, §14 |

## Normative language

The key words MUST, MUST NOT, REQUIRED, SHALL, SHALL NOT, SHOULD, SHOULD NOT,
RECOMMENDED, MAY, and OPTIONAL are to be interpreted as described in BCP 14
(RFC 2119, RFC 8174) when, and only when, they appear in all capitals.

Lowercase uses of the same words carry their ordinary English meaning and
state no requirement.

**Section status** is a separate vocabulary that BCP 14 does not cover. It
describes the section, never an obligation inside it:

- **REQUIRED**: the section specifies part of the system being built
- **DEFERRED**: specified, and deliberately not in the current build
- **VISION**: not a build artifact of this system
- **ADOPTED**: a decision taken, with its owner named

A REQUIRED section does not depend on a DEFERRED or VISION section to be
correct. Pointing at one is not depending on it.

A qualifier may follow any of them, for example "REQUIRED, NOT BUILT". The
qualifier is part of the status. A status quoted without it misreports the
section.

REQUIRED appears in both vocabularies. On a STATUS line it says that the
section is in scope for the build. In a sentence it is the BCP 14 synonym for
MUST. The dependency classes of §0.7 are also named REQUIRED and OPTIONAL.
There the words are names and state no requirement.

## How to read this document

Each section states what holds now, once. A concept is defined in one section
and every other section points to that one. Section 0 defines what is true for
the whole document, and no later section may redefine it.

A section has its status first, then what it is about, then the facts as
tables, then its rules. A reason stands beside the rule it explains and binds
nothing.

**Rules have numbers**. `[9.1-2]` is the second rule that was numbered in §9.1.
A test, a commit, or another document cites a rule by it. The number says
nothing about rank. It is permanent: a rule keeps it when the text around it
changes, and a new rule gets the next free one, wherever it stands. When a rule
is withdrawn, or changed so that something which met it no longer does, its
number is retired and listed in Appendix D.

Every rule has at least one key word, which says how strongly it binds. MUST
and MUST NOT leave no choice, SHOULD needs a reason to be set aside, and MAY
permits. "Can" says that something is possible and permits nothing. Text
without a number explains, and binds nobody.

Three phrases have a fixed meaning:

- **"Not met"**: required, and not true of the present system. What follows is
  work that remains
- **"Not decided"**: open. Nothing may be built as if it were settled
- **"Not chosen"**: considered and turned down, with the reason

A rule without "Not met" is one that the source of the system fulfills, as far
as reading it can tell. `rule_register.tsv` says which rules were also tested
on a running system, and with what result.

**Where the document is silent**, whoever builds the system chooses, and
records the choice in the implementation where the next person will look. If
the choice would bind another section, or change what a person can rely on, the
silence is a defect in this document and is settled here first.

A section number is permanent. Other repositories cite sections by number, so
a section is never renumbered, and a number whose subject is gone is not used
again.

The reason for a decision stands beside the rule that follows from it, or under
"Not chosen". The editor keeps the earlier versions, and the record of the work
behind each statement.

## Outside standards

A standard binds only as far as the section that names it says.

| standard | edition | used in | published at |
|---|---|---|---|
| BCP 14 (RFC 2119 and RFC 8174) | 1997, 2017 | the whole document | <https://www.rfc-editor.org/info/bcp14> |
| POSIX.1 | 2024 | §1 | <https://pubs.opengroup.org/onlinepubs/9799919799/> |
| XDG Base Directory | 0.8 | §2.1, §6.2.1 | <https://specifications.freedesktop.org/basedir/0.8> |
| Desktop Entry | 1.5 | §2.1 | <https://specifications.freedesktop.org/desktop-entry/1.5> |
| Menu | 1.1 | §2.1 | <https://specifications.freedesktop.org/menu/1.1> |
| Icon Theme | 0.13 | §2.1 | <https://specifications.freedesktop.org/icon-theme/0.13> |
| Shared MIME-info | 0.22 | §2.1 | <https://specifications.freedesktop.org/shared-mime-info/0.22> |
| MIME Applications | 1.0.1 | §2.1 | <https://specifications.freedesktop.org/mime-apps/1.0.1> |
| Autostart | 0.5 | §2.1, §25.2 | <https://specifications.freedesktop.org/autostart/0.5> |
| Desktop Notifications | 1.3 | §2.1 | <https://specifications.freedesktop.org/notification/1.3> |
| Trash | 1.0 | §2.1 | <https://specifications.freedesktop.org/trash/1.0> |
| Common Alerting Protocol | 1.2 | §7.5 | <https://docs.oasis-open.org/emergency/cap/v1.2/CAP-v1.2-os.html> |
| TAI64N time labels | undated | §3.8 | <https://cr.yp.to/libtai/tai64.html> |
| NIST SP 800-171 | revision 2 | §18.10, §25.6, as a measure and not as a claim | <https://doi.org/10.6028/NIST.SP.800-171r2> |
| NIST SP 800-171 | revision 3 | §18.10, §25.6, as a measure and not as a claim | <https://doi.org/10.6028/NIST.SP.800-171r3> |
| CMMC, 32 CFR part 170 | in force | §18.10, as a measure and not as a claim | <https://www.ecfr.gov/current/title-32/subtitle-A/chapter-I/subchapter-G/part-170> |

What this document says about programs, laws, and projects of others has its
sources in `reference/sources.md`. Where no source is given there, the
statement was read or measured by this project and is only as good as that.

## Abbreviations

The terms of this system are defined in section 0. These are general:

- **ALSA**: the kernel's sound interface
- **ASCII**: the 128 basic characters
- **AT-SPI**: how a screen reader learns what a program shows
- **AUR**: the Arch User Repository, a public collection of package recipes
- **BBR**: a method of controlling how fast TCP sends
- **BIOS**: the older kind of firmware
- **DNS**: the system that turns names into network addresses. DNSSEC signs its
  answers
- **GBM**: how a graphics program gets memory from the driver
- **GPU**: a graphics processor
- **JACK**: an interface for sound programs that musicians use
- **JSON**: a text format for structured data
- **LUKS**: the format of an encrypted disk on Linux
- **MIME**: names for types of file
- **NVENC**: the video encoder in NVIDIA hardware
- **OBS**: OBS Studio, a program for recording and streaming
- **PAM**: Pluggable Authentication Modules, through which programs log people
  in
- **PID**: the number of a process. PID 1 is the first one
- **RHEL**: Red Hat Enterprise Linux
- **SDDM**: the login screen
- **TPM**: Trusted Platform Module, a security chip
- **UEFI**: the newer kind of firmware
- **UTC**: the time that has no zone
- **VPN**: a private network carried over a public one
- **WPA2, WPA3**: the ways a Wi-Fi network is protected
- **XDG**: the group that writes the common standards for desktops

## Target upstream versions

Statements about supervision mechanics hold for these versions of the s6 suite:

- **s6**: 2.15.1.1
- **s6-rc**: 0.8.0.2
- **s6-linux-init**: 1.2.0.2
- **execline**: 2.10.0.0
- **skalibs**: 2.16.0.0

This block is the only place in the document that lists them. The versions the
system is built from are set by the implementation's flake, and that is the
authority: when it moves one of them, the statements that depend on it are
checked against the new release and this block follows.

## Changes in 0.14

Five rules are new. [6.3-7] makes the per-user tree one definition, made at
build time and the same for every person. [7.1-4] holds a component this text
lists to what the list says it does, on the edition that carries it. [18.7-1]
to [18.7-3] pin a driver for a generation, build a module against one named
kernel, and say what answers a driver that fails once the system has started.
[6.3-6] is retired into [6.3-7]: it asked for a tree for each of the first
account numbers, and the number of a new person can lie above any such count.

Seven rules left a population to the reader and now say which they mean, as
[9-19] requires: [0.7-6], [0.7-25], [0.7-36], [0.7-37], [6.5-7], [23.8-4] and
[25.6-9].

The rules that are not met now stand in the act that clears each of them, in
`rule_gate.tsv`, and every one was read against the implementation with the
result recorded in `rule_register.tsv`. `ROADMAP.md` counts them and says
which hold the first release.

## Changes in 0.13

The second collection of ideas is in: forty briefs about the wider use of
Saxum, and a pack about games and their preservation. Each idea was judged by
itself.

| section | new rules | what they are about |
|---|---|---|
| §2.1 | 26 to 39 | a choice of three browsers, letters for the world's common scripts, typing Chinese, Japanese, and Korean, translations made by a machine, documents from Windows, and programs that were built for another distribution |
| §3.3 | 1 to 4 | a second computer takes finished packages from the first |
| §3.4.2 | 7, 8 | why a program is here, and what goes when it is removed |
| §3.4.3 | 1 to 7 | a folder that brings its programs, for a developer, a course, or a paper |
| §3.6 | 9 to 11 | models leave the desktop its share of the graphics card, and come with a digest and a license |
| §3.7 | 3, 4 | sound for musicians |
| §5 | 15 | the live medium opens the desktop without a password |
| §6.5 | 18, 19 | a console that falls back to English, and the keyboard layout beside the password |
| §7.3 | 1 to 7 | playing together at home |
| §7.4 | 1 to 8 | a computer at the television, and recordings that survive |
| §7.5 | 1 to 9 | radio, and warnings that work without the internet |
| §8.2 | 9 | the installer and the store share their lists |
| §9.2 | 18 to 21 | a check that sees a change in memory, and one list of everything that starts by itself |
| §9.3 | 17 | help from somebody who is elsewhere |
| §14 | 33 to 39 | delay for musicians, honest comparisons, nothing here is an emergency stop, and a build that a stranger can repeat |
| §17.2 | 2 to 4 | an installed system leaves the partition table alone, and starts without a further disk that is missing |
| §18.2 | 23 to 25 | a dock that was there when the system was installed, a program that keeps its windows out of recordings, and a login delay that nobody can turn against somebody else |
| §18.3 | 52 to 56 | a public record of every release, in which a stolen key shows, and the license of a program that comes ready-made |
| §18.4 | 6 | additions to games are programs of strangers |
| §18.5 | 12 to 18 | parts whose authors no longer answer, what an alpha, a beta, and a final release are, and no outdated browser |
| §18.6 | 13, 14 | removing an account, and accounts from a directory |
| §18.8 | 7, 8 | the kernel loads a module on request only when it is declared |
| §18.10 | 40 | a smart card as the second factor |
| §18.12 | 1 to 6, 8 to 15 | an account that somebody else looks after, and no check of age or identity |
| §19.3 | 1 to 8 | the one command that updates an installed machine, and the one that goes back |
| §20.4 | 7 to 10 | firmware for radio and sound, a list of what is missing, and a kernel that finds it |
| §20.5 | 6, 7 | a computer with two graphics cards |
| §20.6 | 1, 2 | surround sound over a digital cable |
| §21.4 | 2 | the word "real-time" |
| §22.7 | 9 to 37 | what a person gets, their own copy of a game, collections, and objections |
| §25.3 | 13 to 17 | radios, machines that can hurt somebody, and cameras where several people share a machine |
| §25.6 | 23 | a failed login is not a login |
| §25.8 | 6, 7 | a network change that goes back by itself |
| §25.10 | 1 to 7 | containers without root, and virtual machines that a person adds |

Three old rules are looser. [19.7-35] says what two updates at once must not
do, and no longer how. [18.2-22] asks about a device on Thunderbolt only where
the machine cannot protect its memory. [3.8-24] allows the clock to jump at
each point that §25.7 names, where it said once. §25.3 has corrections for
single models of keyboard and touchpad, and the switch for Bluetooth. §25.10
names the engine for containers. [18.2-15] counts the devices inside the
computer, and lets the kernel exempt one if a list says why.

## 0. System authority kernel

### 0.1 System kernel purpose

Defines authoritative system semantics:

- what the system is
- how system state is defined
- what execution authority exists
- what invariants are globally binding

**Rule:**

[0.1-1] All later sections MUST take their meaning from this section only. A
later section MUST NOT redefine or override it.

### 0.2 System ontology

#### Naming

> Saxum is the brand, the project, and the architecture this document
> specifies. Saxum Linux is the distribution that architecture produces. The
> two are not interchangeable. A statement about the architecture, its
> invariants, or its build model names Saxum; a statement about the shipped
> operating system a person installs and boots names Saxum Linux. Where a
> section is about the architecture and its deployment at once, it names both
> rather than letting one stand for the other.

Saxum is a deterministic Linux system architecture defined as:

```text
declarative configuration evaluation
-> build-time resolution
-> immutable system generation
-> execution-only environment
```

#### Core abstraction

System = Nix evaluation result -> immutable generation -> execution runtime

#### System classification

- generation-based operating system
- split-phase architecture (build-time vs runtime)
- declarative configuration system

#### Terms

- **generation**: one complete system, built by Nix from a definition: the
  kernel, the programs, the services, and their settings. It never changes
  after it was built
- **system definition**: the text, in the language of Nix, from which
  generations are built. The machine declaration of §17.9 is one of its inputs
- **store path**: a file or a directory under `/nix/store`. Its name contains a
  hash of everything it was made from
- **closure**: a store path together with everything it refers to, directly or
  through others
- **service**: a program that the supervisor keeps running, or a piece of work
  that it does once
- **supervisor**: s6. It runs the services, watches them, and starts one again
  that died. s6-rc starts and stops them, in the order that was compiled
  (§5.2.1)
- **operator**: a person who may change the system of a machine (§18.6)
- **system owner**: the person who decides for this project

Runtime takes no part in definition or evaluation (§0.6).

### 0.3 System truth model

The authoritative state of a system is its generations. A running system is
identified by five references to them. No later section may redefine one.

#### Terms

- **BOOTED_SYSTEM**: the generation that booted. Boot selection establishes it
  and it does not change while the system runs. Its kernel and initrd are the
  ones executing
- **CURRENT_SYSTEM**: the generation that is activated. Boot establishes it and
  every successful activation changes it. Everything that reports a running
  generation reports this one
- **NEXTBOOT**: the generation last selected to be the default. Boot selection
  offers it at the next boot, and at every later boot once it is CONFIRMED
- **FALLBACKBOOT**: a generation that booted, was CONFIRMED, and then ran a
  NEXTBOOT write for some generation, possibly itself. It is the recovery
  target
- **ACTIVATION_HISTORY**: the ordered record of generations activated on this
  machine, kept to a declared length. CURRENT_SYSTEM is its newest entry

*CONFIRMED* is a recorded property of a generation on one machine, and not a
sixth reference. A generation is CONFIRMED on a machine when it booted there
and then passed the confirmation test of §19.7. Booting shows that a kernel
and an initrd ran. It does not show that anybody could log in.

**Rules:**

- [0.3-1] BOOTED_SYSTEM MUST change only at boot selection
- [0.3-2] CURRENT_SYSTEM MUST change at boot, and at a successful activation on
  the running system. A failed activation MUST leave it unchanged (§0.8)
- [0.3-3] when a boot completes, BOOTED_SYSTEM and CURRENT_SYSTEM MUST be equal
- [0.3-4] an activation MUST NOT change BOOTED_SYSTEM, because it cannot
  replace the executing kernel or initrd
- [0.3-5] NEXTBOOT and FALLBACKBOOT MUST change only when the boot selection is
  written. An activation changes neither
- [0.3-6] a NEXTBOOT write made from a generation that is not CONFIRMED MUST
  leave FALLBACKBOOT unchanged
- [0.3-7] ACTIVATION_HISTORY grows at activation. The NEXTBOOT write shortens
  it, oldest first, to the count §19.8 sets, and MUST NOT remove FALLBACKBOOT
- [0.3-12] each entry of ACTIVATION_HISTORY MUST carry the time at which it was
  made and the kernel's identifier for that boot (§3.8). Otherwise nobody can
  say later which system ran at a given hour
- [0.3-8] runtime state other than these references is an observation and MUST
  NOT be given authority
- [0.3-9] a generation MUST NOT ship a program that replaces the executing
  kernel and initrd outside boot selection. A kexec would establish a new
  BOOTED_SYSTEM while writing none of these references

Not met ([0.3-6], [0.3-12]): the build layer sets FALLBACKBOOT whether or not
the generation was CONFIRMED (§19.7). An entry of the history carries its time
and not the boot.

CURRENT_SYSTEM is not a recovery target. Activation exercises the services and
never the kernel or the initrd, so CURRENT_SYSTEM may name a generation whose
kernel has never run. For the same reason rollback changes the boot selection
and then boots. Activating an older generation changes what is running and
cannot repair a system whose kernel does not start.

[0.3-10] Deploying a generation is two operations: activation changes what runs
now, and the NEXTBOOT write changes what boots. Doing only the first produces
no error anywhere. The system runs the new generation until the next reboot,
and then appears to downgrade itself. An implementation MUST be able to report
that the two differ.

[0.3-11] ACTIVATION_HISTORY is written by two paths, and an implementation MUST
provide both. An activation on a running system writes the entry itself. An
activation during boot cannot, because the root filesystem is still read-only,
so a oneshot writes the entry once the root is writable.

The first four names are the build layer's own. The bootloader is not named
here; §5.1 chooses it, and these rules bind whichever one is chosen.

66 is not prior art for this model. Its `current` names the tree a command acts
on. It versions the configuration of services and has no generation of the
whole system.

#### What is not system state

The state of processes, of applications, of memory, and of a person's session.
It exists while the system runs, no generation contains it, and [0.3-8] applies
to it.

### 0.4 Authoritative state source

The state of the system is defined by the output of the Nix evaluation, and by
nothing else. A filesystem snapshot is a means of recovery and defines nothing.

#### Which generation is meant

It is read from two sources:

| source | gives |
|---|---|
| the generation that the boot selected | BOOTED_SYSTEM (§0.3) |
| the record of the last activation | CURRENT_SYSTEM (§0.3) |

They have separate names because one name cannot serve both: an activation
changes CURRENT_SYSTEM and leaves BOOTED_SYSTEM as it is. NEXTBOOT and
FALLBACKBOOT come from neither source. Each is a record of the boot selection.

**Rules:**

- [0.4-1] system identity MUST come from a generation, derived from the two
  sources above
- [0.4-2] a filesystem snapshot MUST NOT be a source of identity. It is a
  recovery artifact

### 0.5 Temporal execution model

A generation passes through three phases, and none runs into the next:

| phase | what happens |
|---|---|
| declaration | the configuration is written. Nothing is evaluated |
| build | Nix evaluates it and resolves the dependencies, the derivations are built, and s6-rc compiles the service graph |
| runtime | what was built is executed |

**Rule:**

[0.5-1] Runtime MUST NOT evaluate the configuration, resolve a dependency, or
construct a generation. A build that a person starts on a running machine is
the build phase of another generation, and not a part of runtime (§0.6).

Some things cannot be known when the system is built: how a graphics driver
behaves, how a compositor times its frames, whether a session is stable. They
are properties of the execution and define nothing about the system.

### 0.6 Execution authority model

There are three authorities. An act on the system belongs to exactly one:

| authority | held by | what it covers |
|---|---|---|
| build | the Nix build, started by a person whom §18.10 permits | evaluates the configuration, resolves dependencies, compiles the service graph, and produces generations |
| activation | an operator who holds root through §18.6 | makes a generation the running one, writes the boot selection, and deletes old generations |
| runtime | the supervisor, its services, and every session | the three permissions below |

#### Runtime has exactly three permissions

1. **Process execution**: run programs that the active generation contains
2. **Service lifecycle**: start, stop, reload, and restart the services of the
   compiled database, by their declared policy
3. **Observation**: read logs, show diagnostics, and report the state of
   services

**Rules:**

- [0.6-3] runtime MUST NOT change what the system is. It does not define its
  structure, change a derivation or the service graph, create or delete a
  generation, or write the boot selection
- [0.6-1] the programs of activation MUST NOT be invoked by runtime.
  `bin/activate` moves CURRENT_SYSTEM. `bin/nextboot` writes the boot
  selection, moves NEXTBOOT and FALLBACKBOOT, and deletes old generations. Both
  are programs of the generation. What decides is the privilege of whoever
  calls them, and not the process tree they run in
- [0.6-4] at boot there is no operator. The init script runs `bin/activate`
  once, for the generation that the boot selected, and a oneshot writes the
  entry in the history ([0.3-11]). Both complete that selection and MUST NOT
  choose another generation
- [0.6-2] the confirmation step of §19.7 runs under the authority of
  activation. It completes a boot selection that an operator already made and
  MUST NOT make one: it acts only on the running generation, and only when that
  generation is NEXTBOOT
- [0.6-5] a change that a running program makes outside the generation belongs
  to the application domain, such as an effect of the message bus or a file
  that a daemon writes for a person. It MUST NOT be given authority over the
  system or be used as its identity
- [0.6-6] another section MUST NOT add an authority, extend one, or describe
  one as partial or limited

#### Validation

[0.6-7] A generation MUST NOT be created unless the Nix evaluation, every
derivation, and the compilation by s6-rc have succeeded. A partial result MUST
NOT be kept as a generation.

### 0.7 Service model

A service is defined when the system is built, compiled into the service
database, and executed at runtime. It is never defined or constructed at
runtime.

**Rule:**

[0.7-1] Core service dependencies MAY participate in control flow, but MUST NOT
define system state or identity.

#### Service readiness

#### Terms

- **STARTED**: the process has been executed
- **READY**: the process has signaled that it can serve

Readiness is a declared property of a service definition. It reaches a service
by one of two routes, both declared at build time:

1. the daemon signals readiness itself. A daemon that signals in another
   protocol is on this route when the service manager supplies a receiver
   that translates the signal
2. a readiness check polls the daemon from outside, and the supervisor
   reports readiness when the check succeeds

**Rules:**

- [0.7-2] a dependent MUST be ordered against READY wherever the service can
  signal it
- [0.7-3] a service with neither route is ordered as READY at STARTED, because
  nothing better exists to wait for. That settles an edge in the graph and
  nothing else: such a service MUST NOT be reported as ready (§9.2)
- [0.7-4] a readiness check MUST exercise the service: connect, request,
  observe a reply. It MUST NOT test something that outlives the service, such
  as a socket file, a process number, or an open port. A check that is too weak
  succeeds, and the fault appears later in a service that did nothing wrong
- [0.7-5] a service that declares readiness MUST bound the wait for it, in its
  own definition. The service manager otherwise waits without limit, and one
  daemon that dies before signaling holds up everything behind it. A translated
  signal does not move or weaken this bound
- [0.7-6] the compiled graph ([9-19]) MUST NOT require readiness of every
  service (§23.8). Some daemons can neither signal nor be polled, and a check
  can run out of attempts

Not met ([0.7-2], [0.7-4]): polkit, rtkit, and NetworkManager wait until
ConsoleKit has started and not until it is ready. Its readiness check asks the
message bus whether the name is taken, and asks ConsoleKit nothing.

#### Service reload

A running service can re-read its configuration without restarting.

**Rules:**

- [0.7-7] reload MUST be declared in the service definition. A service that
  does not declare it does not support it, and nothing is inferred. `s6-svc -l`
  sends SIGHUP to a service that declared nothing, and what that does is
  undefined
- [0.7-8] a reloaded service MUST read its configuration from a path that stays
  the same in every generation
- [0.7-9] a reload MUST be used only when the files that differ are exactly
  those the service declared for it. Any other change to the definition is a
  restart. Otherwise the daemon keeps running the old definition
- [0.7-10] reload MUST NOT alter the service graph. Changing what a service is
  needs a new generation (§0.8)
- [0.7-11] reload does not propagate. The dependency classes below order
  startup, and a reload is not a startup. A service that must react to a change
  in another MUST declare its own reload and be reloaded explicitly

#### Service enablement

Being present in a generation and starting at boot are separate facts. Every
service is in exactly one of four states:

#### Terms

- **MASKED**: absent from the compiled database. Nothing may depend on it
- **LATENT**: present and startable, and not started at boot
- **ACTIVE**: present, and started at boot
- **ESSENTIAL**: always active

**Rules:**

- [0.7-12] an ESSENTIAL service MUST NOT be masked or made latent, and MUST NOT
  depend on a service that is not itself essential
- [0.7-13] enablement MUST be resolved during evaluation and compiled into the
  database. A runtime command MUST NOT change what starts at boot

Not met ([0.7-12]): the device manager is marked as essential and depends on
three steps that are not: two mounts and the paths for foreign programs.

#### Dependency classes

#### Terms

- **REQUIRED**: the dependent starts only after the dependency is READY
- **OPTIONAL**: the dependent starts whether or not the dependency exists.
  Where it exists, it is ordered first

**Rules:**

- [0.7-14] both classes MUST be resolved during evaluation and compiled into
  the graph. Neither is evaluated at runtime
- [0.7-15] an ordering MUST NOT be assumed. A session component that requires
  another to be READY MUST declare it. An order that holds only because one
  program starts faster is not a contract

#### Capabilities, roles and conflicts

#### Terms

- **CAPABILITY**: something a service declares it provides. A dependency can
  name the capability instead of the service. §25.4 is the worked case
- **ROLE**: a designation held by the one service that performs a function for
  the whole system
- **CONFLICT**: a declaration that two services or capabilities cannot be in
  one generation

**Rules:**

- [0.7-16] where two services provide one capability, exactly one MUST be
  selected during evaluation
- [0.7-17] where a capability covers what a dependent needs, the dependency
  MUST name the capability and MUST NOT name the provider. Otherwise replacing
  the provider means editing every place that named it
- [0.7-18] a role MUST be held by exactly one service in a generation. Two
  holders, or none where the role is required, is a build failure. The build
  declares which roles are required
- [0.7-19] a role MUST be assigned at build time. Runtime MUST NOT assign,
  move, or infer one
- [0.7-20] two services that conflict MUST NOT be in one generation. Both
  present is a build failure

Not met ([0.7-17], [0.7-19]): no capability and no role is declared, so four
services name ConsoleKit itself.

#### Start authority

**Rules:**

- [0.7-21] exactly one mechanism MUST be able to start a given service
- [0.7-22] a program other than the supervisor MUST NOT be able to start a
  supervised service. Where a component ships the means for another program to
  start it, those means MUST NOT reach that program. Both being present is a
  build failure, and ordering does not repair it. A request that reaches the
  supervisor is not a second starter (§6.2.3)

#### Execution policy

[0.7-23] A service definition MUST be able to declare each property below. They
MUST NOT be set at runtime. A service that declares none gets the system
default, never a value inherited from another service. §3.2.4 states where a
declaration becomes an artifact.

- **stop signal**: the signal that stops the service
- **timeouts**: how long to wait for it to come up, and how long to wait after
  the stop signal before killing it
- **stop scope**: what a stop acts on: the service process alone, every process
  it leads, or every process it contains
- **resource limits**: limits on the process, including the real-time limits
  that audio needs (§25)
- **privilege restriction**: a bound on Linux capabilities, and the
  no-new-privileges bit (§18)
- **restart policy**: when repeated death becomes permanent failure: a window
  in seconds, how many deaths in it, and the causes that count
- **recovery disposition**: what happens at permanent failure: an action and a
  report

**The system defaults** are SIGTERM, two bounds that the system declares, the
service process alone, the kernel's limits, no privilege restriction, restart
without limit, and to remain down with a report.

**Rules for stopping:**

- [0.7-24] a service that SIGTERM does not stop correctly MUST declare the
  signal that does
- [0.7-25] every supervised service ([9-19]) MUST bound the time between its
  stop signal and the kill. A stop that never completes aborts the whole switch
  to a new generation, and every supervised service the switch had not reached
  stays down
- [0.7-26] a finish action MUST exit zero, except to tell the supervisor that
  the restart policy has declared permanent failure (exit code 125 in s6). So
  MUST the down action of a oneshot. It records a failure that it cannot handle
- [0.7-38] the up action of a oneshot MUST exit nonzero when what the oneshot
  provides is not there. Its dependents start when it exits zero, and it is
  then listed as up. Where only a part is missing, and everything that depends
  on it still works, it MAY exit zero, and MUST record the failure
- [0.7-27] the default scope MUST be the service process alone. A service whose
  children outlive it and that declares no wider scope is defective
- [0.7-28] a process can leave the group its leader controls. It cannot leave
  its PID namespace. A service that needs a guarantee about every descendant
  MUST therefore declare the third scope. §25.13 says what each scope reaches

Not met ([0.7-28]): no service declares the third scope. The manifest records
the field and no definition sets it. The one service that needs the
guarantee, the message bus, kills its process group from a finish script
instead, and its own comment says a child that leaves the group escapes.

Three things abort a switch: a stop that outlasts its bound, a oneshot that
exits nonzero, and a service that does not come up in time. The first can be
ruled out when the system is built. The other two are meant to fire: what the
new generation promises is not there.

A oneshot is READY when its up action exits zero. A dependent of a mount
service therefore needs no readiness declaration from it.

**Rules for limits and privilege:**

- [0.7-29] a service that needs more than the kernel's limits MUST declare
  its own limit. The ceiling above it is set for the whole system at boot. A
  definition that appears to raise its own ceiling is a build failure
- [0.7-30] a privilege restriction MUST be declared by the service it binds and
  MUST NOT be applied to the whole system. A service that starts a privileged
  helper cannot work under one, so nobody may assume it for a service that
  nobody has examined
- [0.7-36] every supervised service ([9-19]) MUST declare the account that it
  starts as, or why it starts as root. The build MUST fail for one that
  declares neither. A oneshot runs as root and declares no reason

**Rules for failure:**

- [0.7-31] a supervised service is restarted when it dies, without limit,
  unless it declares a restart policy. Exit codes and signals MUST be
  declarable as separate causes
- [0.7-32] the supervisor MUST keep at least as many recorded deaths as the
  death count that the restart policy declares, or the policy cannot be
  evaluated
- [0.7-33] every service of the compiled graph ([9-19]) MUST have a recovery
  disposition. A service that declares none gets the system's, which is itself
  declared
- [0.7-34] the action is one of two: remain down, or pass the failure to a
  wider scope, which acts on it under its own disposition. The failure record
  MUST go with it. A wider scope is a named set of services that is declared
  when the system is built, such as everything that serves a session, or the
  whole system
- [0.7-35] the report MUST be a fault object (§26). Who may act on a running
  service is decided by §9, not by this field
- [0.7-37] the system MUST declare a death count and a time. A service
  that dies more often than that count within that time MUST be reported as
  a fault, also when it has no restart policy and is started again each time

Not met ([0.7-14], [0.7-16], [0.7-18], [0.7-20], [0.7-23], [0.7-29], [0.7-31]
to [0.7-35]): no service declares an optional dependency, a capability, a role,
a
conflict, a stop scope, a resource limit, a restart policy, or a recovery
disposition. The system declares no disposition of its own, and no ceiling on
resource limits is set at boot. One service declares a privilege restriction.

Not met ([0.7-37]): nothing reports a service that is started again and again.

Not met ([0.7-25]): the four services of the person's own audio tree have no
limit.

### 0.8 Mutation model

The system changes only by the creation of a new immutable generation. §0.3
states which references then move, and when.

**Rules:**

- [0.8-1] configuration MUST NOT be changed in place
- [0.8-2] a part of a system MUST NOT be updated alone
- [0.8-3] its structure MUST NOT change at runtime
- [0.8-17] the contents of a store path MUST NOT change after it was built.
  Only Nix MAY add a path to the store of a running system or remove one
- [0.8-4] the validation conditions of §0.6 MUST hold before activation

#### Order of an activation

An activation performs three steps, in this order:

1. switch the service database to the new generation
2. repoint CURRENT_SYSTEM
3. append to ACTIVATION_HISTORY

**Rules:**

- [0.8-5] a failure at step 1 MUST leave CURRENT_SYSTEM naming the previous
  generation and the history unwritten. The order is what guarantees this.
  Validation cannot, because step 1 can fail for reasons no earlier check can
  exclude
- [0.8-6] a step that prepares state which services read when they start runs
  before step 1. Its failure MUST stop an activation on a running system, which
  has changed nothing yet, and MUST NOT stop a boot
- [0.8-7] a step that restores state which a restarted service lost runs after
  step 1. Its failure MUST NOT be reported as a failed activation
- [0.8-8] a generation that failed to activate MUST stay in the store. It is
  collected by the next boot-selection write that follows a successful
  activation, so failed generations accumulate only while activations keep
  failing

A failed activation protects identity, not availability. Step 1 stops services
before it starts them. When it fails it goes no further, and the services it
had stopped stay stopped. Nothing may conclude from an unchanged
CURRENT_SYSTEM that the system is serving.

#### What an activation disturbs

The *disturbed set* is every supervised service the switch will stop. It is
larger than the set that changed. A service is stopped when it changed, when a
service it depends on is stopped, and when it gains a dependency on a service
that is new in this generation.

**Rules:**

- [0.8-9] an activation MUST report the disturbed set before it acts. The set
  MUST be computed in the new database, from the changed and the added services
  together. A dependent can gain a new dependency through a bundle while its
  own definition stays identical, and only the new database shows that
- [0.8-10] an activation MUST compare that report with what was restarted, and
  report every difference in either direction
- [0.8-11] an activation MUST refuse to compute the set when CURRENT_SYSTEM and
  the live service database disagree, as they can after a failure
- [0.8-12] an activation MUST NOT restart a service that mounts a filesystem. A
  changed mount waits for the next boot, and the activation MUST report how
  many mounts wait
- [0.8-13] an activation MUST report configuration that changed while no
  service did. A daemon that reads a file from a default path names nothing in
  its definition, so it keeps running with the old file. Reporting this is
  required and restarting is not: which daemon reads which file is a guess, and
  a wrong guess about the login screen ends somebody's session
- [0.8-14] an activation MUST NOT report a service as up in a stronger sense
  than it observed. For a service without readiness it reports execution and
  says so
- [0.8-15] a change to how the service manager propagates restarts changes the
  disturbed set, and the rules above MUST then be established again
- [0.8-18] a generation MUST name the parts that cannot be exchanged while the
  system runs, with the version of each: the first program, the service
  manager, the message bus, and the device manager at least. Where one of them
  differs, an activation MUST refuse to act on the running system, name the
  part, and offer the next start. The operator MAY override it at the
  refusal. An update that waits for the next start anyway ([19.3-6]) is
  installed as usual

Not met ([0.8-9], [0.8-10], [0.8-12], [0.8-13], [0.8-18]): an activation
reports none of this, it refuses nothing, and it can restart a service that
mounts a filesystem. Only the tool that
deploys to a test machine computes the set.

Not met ([0.8-11]): `bin/activate` does not compare the two. Only the tool that
deploys to a test machine does. It refuses when they differ, and goes on with a
warning when it cannot read one.

Whether a disturbance is acceptable is the operator's decision. The build
layer's `dry-activate` does not satisfy these rules: it is given no list of
changed definitions, so it leaves those services out.

#### The privilege path

Activation needs privilege, and a generation can change the configuration that
grants it.

**Rule:**

[0.8-16] A way to gain privilege MUST survive a failed activation. The previous
generation's escalation program MUST be kept across an activation, and MUST be
taken from ACTIVATION_HISTORY. CURRENT_SYSTEM does not exist yet on a first
boot, and names the new generation after a switch. A first boot has nothing to
keep, so its program is the one that booted.

Not met ([0.8-16]): the program is kept and its configuration is not. The kept
program reads the new generation's policy through a link into the current
generation.

### 0.9 Runtime constraints

What runtime may do is defined in §0.6. On this system it also carries out
requests of people for actions that need more privilege than they have.

**Rule:**

[0.9-4] A privileged action is process execution under §0.6. Runtime runs a
program that the generation contains, for a requester that the generation
authorizes. Which actions exist and who may request them are declared. A
component that accepts requests MUST NOT be able to grant an action that was
not declared.

#### The session tracker

An edition with a graphical session requires the session tracker of §25.4. An
edition without one does not contain it.

**Rule:**

[0.9-5] What a machine needs to boot, to give a person a text console, or to be
repaired MUST NOT depend on the session tracker. Such a component MUST NOT
refuse an action because the tracker is absent.

#### An answer that is only likely

A program that learned from examples gives its answer with a probability. It
can be right nearly every time, and nobody can say beforehand when it is not.

**Rules:**

- [0.9-20] such an answer MUST NOT decide by itself whether a generation is
  CONFIRMED or returned from, whether a person or a program may do something,
  or whether something is deleted. It MAY sort, describe, and warn. A declared
  rule or a person decides
- [0.9-21] where such an answer was used, the record MUST name the model, its
  version, and the answer
- [0.9-22] the test of a new generation (§19.7) MUST NOT need such a model

#### Failure

- a service may fail. The system stays booted unless PID 1 fails
- recovery is by s6, by a reboot, or by rollback
- when the supervision tree itself dies, the machine writes a message to the
  console, syncs, and reboots by force. That reboot writes no reference (§0.3),
  so a crash does not by itself select another generation

#### systemd execution

**Rules:**

- [0.9-19] systemd code MUST NOT be executed: not as PID 1, not as a
  supervisor, not as a service, and not as a library that a running process
  calls
- [0.9-6] systemd code is identified by where the code came from, never by the
  name it is packaged under. A library extracted from systemd or vendored
  elsewhere is forbidden on the same terms. An independent reimplementation of
  an interface is not systemd code. Which of the two a component is MUST be
  established from its source
- [0.9-7] code MUST be counted as executed when a running program loads it,
  invokes it, or resolves it, whether or not a link record names it. That
  includes a library opened by path at runtime, a program started by a script
  or a wrapper, and a path written into a data file that something executes
  from
- [0.9-8] the prohibition binds every route by which a component enters a
  generation. A generation MUST NOT admit a component through a scope that the
  system's own substitutions do not reach
- [0.9-9] a component that requires systemd code MUST be remedied by the order
  below. There is no exception for a prebuilt third-party binary

Not met ([0.9-8]): three further package sets do not get the substitution that
keeps systemd out. They supply the kernel, the programs of s6, and zlib. No
systemd code is known to have entered that way.

#### Closure purity

[0.9-10] A generation MUST contain no systemd store path. This ranks below the
rule on execution, because a path can be referenced without being executed.

[0.9-11] Every systemd store path in a generation MUST carry one of two
dispositions. §25.16 defines the record that holds them:

#### Terms

- **EXECUTED**: the rule on execution is violated. The dependency is removed by
  the remedy order
- **REFERENCED-ONLY**: recorded with what retains it, and open until removed

**Rules:**

- [0.9-12] a path MUST have a disposition. One without it is a defect
- [0.9-13] where the evidence is incomplete, the path MUST be called EXECUTED.
  No systemd code is built or run to decide the question
- [0.9-14] a path MUST NOT be called REFERENCED-ONLY from a list of link
  records or of package names alone. Both miss routes named above
- [0.9-15] recording a violation tracks its removal and never permits it to
  stay. No schedule, trigger, or pending measurement does either, and a
  violation MUST NOT be recorded as REFERENCED-ONLY to make a check pass

#### Remedy order

The first that applies is taken:

1. substitute a permitted component that provides the same interface
2. rebuild the component with its systemd dependency disabled
3. modify the component to remove the reference
4. replace the component with one that provides the same capability

**Rules:**

- [0.9-16] a remedy MUST be passed over only for a stated reason, recorded with
  the disposition. Cost, effort, and build time are not such reasons
- [0.9-17] a substitution MUST NOT select a second forbidden provider
- [0.9-18] the capability MUST be kept. Giving it up is not a remedy, and this
  binds accessibility without exception. Where no remedy has succeeded yet, the
  case stays open

### 0.10 Layer separation model

| layer | what it is | when it ends |
|---|---|---|
| system | a generation, made by the Nix evaluation. It is immutable | when nothing keeps it any longer (§19.8) |
| application | a program of a person, which may be confined (§18.4) | when that person or its own route of delivery removes it |
| session | the state of one login | at logout. The session tracker deletes its record, and the mechanism of §25.4 kills its processes |

The end of a session is the same after an ordinary logout, after a signal to
its first process, and after the login screen restarts.

### 0.11 Core invariant index

This subsection is an index. It names the globally binding invariants and
points at the subsection that defines each one. It defines nothing itself. Cite
the subsection and not this list.

| number | invariant | defined in |
|---|---|---|
| 1 | Generation invariant | §0.3 |
| 2 | Build-time resolution invariant | §0.6 |
| 3 | Execution separation invariant | §0.6 |
| 4 | Service graph invariant | §0.7 |
| 5 | State authority invariant | §0.3, §0.4 |
| 6 | Layer boundary invariant | §0.12 |
| 7 | External domain invariant | §0.12 |
| 8 | Session initialization invariant | §0.7, rule [0.7-15] |
| 9 | systemd execution invariant | §0.9 |
| 10 | Mutation invariant | §0.8 |
| 11 | Temporal invariant | §0.5 |

The authority rule governing all of the above is stated once, in §0.1.

### 0.12 System boundary layers

| layer | what it does | what it never does |
|---|---|---|
| 1. firmware | initializes the hardware; under the vendor's control | knows about the system |
| 2. initramfs | loads early modules and finds the root filesystem | keeps state |
| 3. kernel runtime | schedules processes, manages memory and devices, provides the system call interface | defines system configuration |
| 4. s6 runtime | PID 1. Executes the compiled service graph and manages service lifecycle only | evaluates configuration |
| 5. user-session runtime | runs a graphical session and its applications, for one user. An edition without a desktop has none | outlives the session |

**Rules:**

- [0.12-1] a lower layer MUST NOT define the semantics of a higher one
- [0.12-2] a higher layer MAY depend on a lower one and MUST NOT modify it
- [0.12-3] system configuration MUST come only from build-time generation
- [0.12-4] the runtime layers MUST only execute

#### External domain boundary

A runtime that is managed independently, such as Flatpak, is excluded from:

- system identity
- the system state model
- the generation lifecycle
- snapshot and rollback logic

The exclusion runs one way. Such a runtime does depend on system services,
among them the message bus, the graphics driver, and the portals.

## 1. Core design goals

STATUS: REQUIRED

### Scope

This system does one thing. It provides a reproducible system whose service
graph is decided at build time, on which nothing systemd does is missed.

### Workload classes

The system is for:

- gaming
- content creation
- audio production
- visual editing
- software development
- system maintenance
- AI workstation
- AI server
- enterprise deployment

These are one system, not nine. They differ in service graph, package set, and
settings, and each difference is a declaration that a deployment selects.
System maintenance is the exception: every deployment does it and nobody
selects it.

**The processor** is 64-bit x86 (x86-64). Others, such as ARM, wait until the
system owner calls this platform finished. §18.3 names the levels of it that
are built.

**Rules:**

- [1-1] a section MUST NOT specialize its content for one workload. A
  difference between workloads that cannot be expressed as a declaration is a
  defect in this specification
- [1-2] a security posture MUST also be a set of declarations that a deployment
  selects. §18.10 defines the postures. None is a constant of the architecture
- [1-10] an edition MUST be a complete system, however small it is: it starts,
  it is updated, it goes back, and it says what is wrong
- [1-11] a rule, a check, or a patch that holds only for x86-64 MUST say so. A
  check that meets another processor MUST fail with that reason

### What particular classes need

| class | need | defined in |
|---|---|---|
| enterprise deployment | encryption at rest | §25.9 |
| enterprise deployment | Secure Boot | §25.11 |
| AI server, enterprise deployment | a container runtime | §25.10 |
| gaming, AI workstation | one stable NVIDIA stack | §6, §20 |
| content creation | recording and streaming with hardware encoding | §7 |

The needs in the table above are the rules of the sections it names, and each
of those stands or falls there. What the table does not name is also missing:
measured boot, identity from a directory service, and several people using one
machine at once. §18.10 collects these. An enterprise does not create local
accounts on every machine, and an AI server with many users is a class named
above.

### C libraries

- **boot and supervision**: static musl: s6, s6-rc, execline, skalibs, busybox
- **everything else**: dynamic glibc, the desktops included

**Rules:**

- [1-3] the application side MUST stay dynamic. A static build would turn each
  security fix in a library into a rebuild of everything that contains it
- [1-4] the C library of the application side MUST NOT change without a
  conformance run against the new one. The same applies to extending static
  linking to any program that such a run covers
- [1-9] one process MUST NOT load two C libraries, and a program of the
  application side MUST NOT become static because a build found a static
  library. The build MUST check the finished programs for both

**Rules for starting, stopping, and repairing, which must not depend on what
the desktop uses:**

- [1-12] the way from the first program to the start of the services, the
  emergency shell, and the whole way down MUST work without the dynamic C
  library. The build MUST list every program on that way, and MUST fail if one
  is dynamic
- [1-13] a file or a message that programs of both sides read MUST have a
  layout of its own. It MUST NOT be a structure from a C library's header,
  because the two libraries may lay it out differently

Not met ([1-9], [1-12]): a script reads the finished programs and no build runs
it. It reads one program at a time, so two C libraries in one process is
something it cannot see. The scripts that start and stop the machine run with
the dynamic `bash`, and the `s6-linux-init` programs are dynamic.

The boot and supervision programs are static because a static program cannot
load the wrong copy of a library, which matters most in the layer that
recovers the system.

Decided by the system owner: there is no third group, of system services on a
shared musl. It would save little memory, and the message bus, polkit, and the
network services are written for glibc.

### POSIX conformance

No conformance is claimed, and certification is not pursued. Certification
binds a product to one machine, and here the driver depends on the hardware
present (§3.6). The test of record is the Open POSIX Test Suite from the Linux
Test Project. It measures the application side.

**Rules:**

- [1-5] the limit on queued POSIX messages MUST be raised above the kernel's
  default, which is too low for an ordinary user's program to pass that suite
- [1-6] a result MUST name the generation, the kernel, the C library, the
  version of the suite, and whether the tests ran with privilege. A number
  without them is not a result
- [1-7] every test that does not pass MUST be given one of these findings: a
  defect of this system, a defect of a component, an optional interface that
  this system does not provide, a fault of the test setup, or a difference that
  is accepted, with the reason. A test without a finding counts as a defect of
  this system
- [1-8] a cause MUST NOT be reported for a failed test until it was removed and
  the test then passed

execline does not weaken this position. Service definitions are written in it.
It is not a shell and does not replace one.

### 1.1 Primary objectives

#### True of every deployment

- reproducible generations. The same inputs yield the same derivations and the
  same store paths. The same bits are not promised: a machine that builds a
  path itself, instead of copying it, can get different bytes under the same
  name, and nothing reports that it has
- no systemd code executes (§0.9)
- the system is constructed deterministically at build time
- applications are widely available, through controlled layers (§3.2, §3.4)

#### True of the classes named

- a stable NVIDIA and Wayland gaming stack (gaming, AI workstation)
- recording and streaming with hardware encoding (content creation)

- less work than any other system causes for a company that is assessed against
  NIST SP 800-171 (CMMC). The system itself gives the evidence that a machine
  can give, so that a small company needs no consultant for that part
  (enterprise deployment). §18.10 has the rules

No objective is stated yet that is specific to audio production, visual
editing, software development, or AI servers. That is work not done. It does
not mean those classes need nothing.

### 1.2 Design philosophy

§0 governs the system's behavior. Each line below says where a rule lives.

- the system is declarative (§0.2)
- runtime has no authority over what the system is, how it is structured, or
  how a generation is built (§0.6). It may act on what is running: §9 lets a
  person start, stop, and reload services in the active generation
- the system changes by creating a new generation (§0.8)

Appendix B records where the design follows established Unix practice, where it
departs from it, and what each departure bought. It has no authority.

## 2. System architecture

STATUS: REQUIRED

### 2.1 System architecture overview

#### Editions

An *edition* is one of the systems that this project publishes. It is chosen
when the system is built.

| edition | desktop | compositor | sessions |
|---|---|---|---|
| saxum-kde | KDE Plasma 6 | KWin | Plasma, console |
| saxum-xfce | XFCE | xfwl4 | XFCE, console |
| saxum-server | none | none | none |

The three share one base system. The desktop editions differ from each other
only in the desktop they select. Both show the SDDM login screen on Weston, and
both offer a console session: one terminal, for a person whose desktop will not
start. The server edition has no login screen, session tracker, seat daemon, or
per-user audio.

**Rules:**

- [2.1-1] an edition MUST offer one desktop and only the sessions that belong
  to it
- [2.1-2] a session MUST NOT be given search paths of its own to separate two
  desktops. A program started by the message bus does not see them

**The direction of the XFCE edition**, decided by the system owner: neXtFCE, a
desktop made from XFCE that does what KDE Plasma does and needs as little as
XFCE. Once it does, it becomes the first desktop of Saxum Linux, and KDE Plasma
stays as the other one. None of it is built. Until then the edition ships XFCE
as its authors release it, on xfwl4.

#### Core services

§3 owns the component inventory.

- **message bus**: dbus-broker
- **devices**: mdevd, with libudev-zero as the libudev interface (§25.3)
- **sessions, seats**: ConsoleKit2 and seatd (§25.4)
- **network**: NetworkManager, wpa_supplicant (§20.7)
- **audio**: PipeWire, WirePlumber
- **graphics**: the NVIDIA driver, and the edition's desktop

#### Message bus

dbus-broker serves both the system bus and the session bus. §6.2.2 defines how
each is started. The broker itself needs only a C library and a kernel. Its
launcher is patched to need no systemd library.

**Rules:**

- [2.1-3] a message bus for this system MUST be able to serve a socket it did
  not open, and MUST NOT require a log destination that does not exist here
- [2.1-4] the supervisor MUST open the listening socket and hand it to the bus.
  The bus therefore needs no readiness declaration
- [2.1-5] the bus MUST be an ordinary supervised service, started early.
  Nothing uses it before PID 1 is running

#### Starting a service that a bus asks for

A program that the session bus starts is another matter. It runs as the person
who is logged in and belongs to the session, like the desktop portals.

**Rules:**

- [2.1-6] every name the system bus can start MUST be declared in the service
  database when the system is built. A name that is not declared MUST fail to
  start
- [2.1-7] the system bus MUST hand a request to the supervisor and MUST NOT
  start the process itself. A process the bus starts is not supervised, not
  restarted, absent from the service graph, and outside the shutdown order
- [2.1-8] a daemon that the session bus starts MUST be a supervised service
  that is down until it is asked for. A helper that does its work and exits
  is not a service. It MUST run through `s6-sudod` with a fixed command,
  behind an access check that admits one user. `s6-sudod` appends the
  arguments of the caller to the command, so the command MUST be a script
  that ignores them
- [2.1-9] a supervised service MUST NOT also be started by the bus itself
  (§6.2.3)

Not met ([2.1-6] to [2.1-8]): the launcher still starts these programs itself.

**Rule:**

[2.1-10] Anything that a service started through the session bus has to read
MUST be reachable from the environment the bus was started with. A session
cannot add
to it. The bus accepts `UpdateActivationEnvironment`, reports success, and
changes nothing. That is deliberate: such configuration belongs in the bus's
search path.

#### The bus's authority

This is its one definition, and others point here:

- it is a core service dependency in the sense of §0.7
- it coordinates communication between programs and nothing more
- it has no system authority and defines no system identity or state

#### What every desktop edition provides

| area | what a person gets |
|---|---|
| everyday tools | a browser, file manager, text editor, terminal, archive tool, viewers for images and documents, a calculator, a program for screenshots, and one for disks |
| accessibility | a screen reader, magnification, high contrast, larger text, and use by keyboard alone, from the login screen on |
| languages | the desktop in the chosen language, fonts for the scripts in common use, and input methods for languages that need one |
| printing | driverless printers, and printing to a file |
| Bluetooth | headphones, keyboards, mice, and controllers |
| media | a USB stick, a disc, a camera, or a phone appears in the file manager when connected, and can be removed safely |
| passwords | a store for a person's passwords, opened by the login |
| notices | updates, damaged disks, and failed services (§9) |
| screens | several at once, each with its own scale, and one that is connected while working. The arrangement is remembered for each set of screens |
| appearance | light or dark, the icons, the font, the size of text, and the pointer look the same in programs of either toolkit |
| backup | copies of a person's files go to another disk by a schedule, and can be brought back |

**Rule:**

[2.1-11] An edition MUST provide all of these, or say in its release notes
which it does not. A settings page MUST NOT be shown for something that is not
there.

**Rules:**

- [2.1-21] each edition MUST contain this list in a form for programs. It says
  for each area whether the edition has it, and what a person can use instead
  where it does not. The settings pages MUST agree with it
- [2.1-24] a person MUST be able to hold back the notices that are not urgent,
  all of them or those of one program, and to read afterward what was held
  back
- [2.1-22] a screen reader MUST NOT be listed as provided unless it says which
  window is active, which control has the focus, and what state the control is
  in, at the login screen and in the desktop
- [2.1-29] a screen reader of an edition SHOULD also be able to drive a braille
  display, on the desktop and on the text console
- [2.1-26] a desktop edition MUST show Latin, Greek, Cyrillic, Arabic, Hebrew,
  Devanagari, Thai, Chinese, Japanese, and Korean without an empty box in place
  of a letter: at the login screen, in programs of both toolkits, and in the
  browser. A test MUST show a sample text of each script there and find a
  letter for each of its characters
- [2.1-30] where a document or a web page names a font that comes with Windows
  and cannot be given away, a desktop edition MUST show it in a free font that
  was made with letters of the same width, as far as there is one. A test MUST
  ask for each such font by its name. This keeps lines and pages where the
  writer saw them end, for the letters that the free font has
- [2.1-27] a person MUST be able to type Chinese, Japanese, and Korean in
  programs of both toolkits, in the browser, and in an X11 program. The input
  method is part of the session, and MUST NOT need a part of systemd

Not met ([2.1-11], [2.1-21], [2.1-22], [2.1-26], [2.1-27], [2.1-29]): printers
on a USB cable are not found. There is no screen reader and no input method.
Both desktops name fonts for all these scripts, and the program that chooses
fonts finds them. Nobody has seen them on the screen of a built system, and
programs from Flatpak do not find them. The login does not open the store for
passwords. XFCE has a network applet in the source, and no edition was built
with it yet. No edition has a program for backups (§27.13), and none contains
the list.

The input method is to be fcitx5. Its source can be built with another event
loop than systemd's. The package in nixpkgs has no setting for that, so it
needs a change here. Nobody has built or tested it.

#### What an application can rely on

| subject | interface | defined in |
|---|---|---|
| which system this is | `/etc/os-release` | [2.1-12] |
| where files belong | XDG Base Directory | §6.2.1 |
| launchers and menus | Desktop Entry, Menu, Icon Theme | this table |
| file types, and which program opens them | Shared MIME-info, MIME Applications | [2.1-14] |
| starting with the desktop | Autostart | §25.2 |
| the trash | Trash | this table |
| notices | Notifications | this table |
| files, camera, and screen | the desktop portals | §3.7 |
| sound and video streams | PipeWire, also as PulseAudio, ALSA, and JACK | §3.7 |
| windows | Wayland. X11 programs run through Xwayland | §3.1 |
| what is on the screen, for a screen reader | AT-SPI, on the accessibility bus | [2.1-22] |
| libraries | glibc. A program built for another distribution finds the few libraries of [2.1-36] | §1 |

Where a row says "this table", the row is the whole requirement, and the
standard it names defines the interface.

**Rules:**

- [2.1-12] `/etc/os-release` MUST name the distribution, the release, and the
  edition, and the addresses in it MUST be those of this project. Every surface
  that shows these MUST read them there
- [2.1-13] each interface MUST be checked on every desktop edition by a program
  that uses it as an application would
- [2.1-14] a person MUST be able to choose which program opens a type of file,
  and an update MUST NOT change that choice

Not met ([2.1-12], [2.1-13]): no such check exists. `/etc/os-release` has no
address for help or for reports of faults, because there is no public one yet.
Programs that use ALSA or JACK have not been tested.

#### A program that was built for another distribution

Many tools for developers come as one finished file: a compiler, a package
manager of a programming language, an assistant for the command line. Such a
file asks for a loader at a fixed address, `/lib64/ld-linux-x86-64.so.2`, and
a Nix system has nothing there. The person then reads "No such file or
directory" about a file that is plainly there.

**Rules:**

- [2.1-36] a desktop edition MUST start a program that a person downloaded, if
  it was built for glibc and needs no other libraries than those of glibc and
  the compiler's own (`libgcc_s`, `libstdc++`, `libatomic`). It runs with the
  rights of that person
- [2.1-37] where such a program needs another library, the message MUST name
  that library, and MUST say that a Flatpak or a container can bring it
- [2.1-38] nothing in a generation may depend on this. A program of the system
  that asks for the loader at that address was packaged wrongly, and a check
  MUST refuse it. What is set for a downloaded program MUST NOT reach programs
  of the system that it starts
- [2.1-39] a posture (§18.10) MUST be able to turn this off for a machine

Not met ([2.1-36] to [2.1-39]): there is no loader at that address. Seventeen
such programs from a developer's computer were started with the glibc and the
compiler's libraries of this system's package set, and needed nothing else.

#### The browser

A person chooses the browser when it is opened for the first time. The system
owner decided on 2026-12-26 which ones are offered:

| browser | engine | what its makers call it |
|---|---|---|
| Brave Origin Nightly | Chromium | a test version that changes daily |
| LibreWolf | Firefox | finished |
| Ladybird | its own | alpha: some pages do not work, and it crashes sometimes |

**Rules:**

- [2.1-31] the choice MUST say for each browser who makes it, what it is built
  on, whether its makers call it finished, how much is loaded, and whether it
  works without a network now. None is selected in advance
- [2.1-32] a browser that its makers do not call finished MUST be marked so,
  and MUST NOT be the only one that is offered
- [2.1-33] the person MUST be able to add another one later and to change the
  choice
- [2.1-34] a browser that the medium may contain ([18.3-4]) SHOULD be on it, so
  that a person without a network can choose at least one
- [2.1-35] where the browser cannot be fetched, the page MUST say why, MUST
  offer to try again, and MUST NOT leave a button that does nothing

The choice is built, and has been tried with a made-up browser only. LibreWolf
is part of both desktop editions. The other two are fetched from their makers.

#### A program that this project writes

**Rules:**

- [2.1-15] a graphical program MUST follow the interface guidelines of the
  desktop it is made for
- [2.1-16] it MUST be usable with the keyboard alone and with a screen reader
- [2.1-25] it MUST NOT say anything by color alone. A word, a sign, or a shape
  says the same, for whoever cannot tell the colors apart
- [2.1-17] it MUST use a standard Wayland protocol where one exists, and not
  one that a single compositor has
- [2.1-18] one that runs in a terminal MUST be usable with 80 columns and 24
  lines
- [2.1-19] its texts MUST be translatable. A program for a shell keeps the
  parts that other programs read, such as codes and names of fields, the same
  in every language
- [2.1-28] a translation that a machine made MUST be marked as such, for the
  reader too, until somebody who speaks the language has read it
- [2.1-20] one that runs with special rights, or reads what strangers wrote,
  SHOULD be written in a language that prevents errors of memory. §18.8 is
  stricter for one that has more rights than its caller
- [2.1-23] a program of this project that reads what strangers wrote MUST be
  tested with random input, whatever its language

Not met ([2.1-15], [2.1-16], [2.1-18], [2.1-19], [2.1-23], [2.1-25], [2.1-28]):
none of the project's own programs has been tested for this, and none is
translated.

Not met ([2.1-20]): four programs of this project that run as root are written
in C: the one for the power button, two that the device manager calls, and the
date and time service.

#### Failure

If the message bus or the session tracker fails, the graphical session and the
Flatpak portals fail with it. The system stays booted in a degraded state.

#### 2.1.1 Session design influence model

These influenced the design. They define no behavior.

| from | what was taken |
|---|---|
| Alpine | a strict boundary around a session. A graphical session starts only after the interfaces it needs are ready, and its state is temporary and belongs to one user |
| Artix | services are visible, and nothing hidden sits between s6 and them |
| Guix | the state of a system is a graph of evaluated definitions, and a session's environment is derived from it |
| SixOS | the system is composed by constructing attributes directly at evaluation time, without a module system. SixOS is not a layer of the running system |

The result is a session system that is deterministic and fully resolved before
the machine boots.

## 3. Core technologies

STATUS: REQUIRED

This section names the components of the system and the job each one has. How
they behave is defined in the sections it points to.

### Components

| job | component |
|---|---|
| build | Nix and nixpkgs |
| system definition | SixOS, used as a host overlay (§3.2) |
| kernel | Linux with the CachyOS patches, built here (§20) |
| supervision | s6, whose `s6-svscan` is PID 1 (§5.2) |
| service manager | s6-rc (§0.7) |
| boot loader | Limine (§5.1) |
| root filesystem | OpenZFS or Btrfs (§3.1) |
| message bus | dbus-broker (§2.1) |
| devices | mdevd, with libudev-zero as the libudev interface (§25.3) |
| sessions and seats | ConsoleKit2 for sessions, seatd for devices (§25.4) |
| network | NetworkManager with wpa_supplicant. iwd is the named alternative (§20.7) |
| audio | PipeWire with WirePlumber (§3.7) |
| graphics | the NVIDIA driver, or the one that the hardware present needs (§3.6) |
| desktop | KDE Plasma 6 or XFCE, both on Wayland (§3.1) |
| login screen | SDDM with the Breeze theme, on Weston |
| input method | fcitx5, not built yet (§2.1) |
| remote sessions | tmux, which keeps a session alive when the connection breaks |

### s6 packages

| package | what it is for |
|---|---|
| s6 | supervision |
| s6-rc | the service manager and its compiled database |
| s6-linux-init | starts `s6-svscan` as PID 1, and shuts the system down |
| execline | the language service scripts are written in |
| skalibs | the library the others are built on |
| s6-portable-utils | small tools that the build layer uses |
| s6-rc-man-pages | manual pages |

s6-networking and s6-dns are OPTIONAL. A deployment adds them when it offers
network services built on them, and no edition does.

### General-purpose userland

The commands on a user's PATH are the GNU set. Build systems and developers
expect it. busybox has three jobs. A static copy serves the boot path (§1), the
service scripts use its tools, and it is the fallback for commands the GNU set
does not provide.

**Rules:**

- [3-1] the userland MUST be named here. Otherwise the build layer decides it,
  and that choice was made by another project for another purpose
- [3-2] each command on the default PATH MUST have one implementation. Two of
  them differ in flags and edge cases, search order picks one, and the
  resulting fault is silent and gets blamed on the script
- [3-3] the fallback MUST NOT shadow a command the GNU set provides. Any
  package added to the system profile can break this
- [3-4] a command written for a different init MUST NOT be on the default PATH,
  whatever provides it. The busybox `reboot` signals PID 1 the way its own init
  expects. Here nothing handles that signal, and the command reports success.
  The rule covers `reboot`, `halt`, `poweroff`, `init`, and `telinit`. §25.2
  names the commands this system provides instead

Not met ([3-4]): `init` on the default PATH is the busybox one.

### A remote login

**Rules:**

- [3-14] the server edition MUST have tmux. What runs in it MUST go on when the
  connection breaks. At the next login the person MUST be told that it still
  runs, and which command returns to it
- [3-15] a machine that accepts remote logins MUST know the terminals in common
  use by their names. Without its name, a terminal such as kitty or Ghostty
  cannot show a full-screen program

Not met ([3-14], [3-15]): no edition has tmux, and none knows the names of
kitty and Ghostty.

These rules cover a user's PATH. They do not cover what a package calls by
absolute path.

### Login

SDDM is three programs: the `sddm` daemon, the privileged `sddm-helper` that
starts sessions, and `sddm-greeter-qt6`, which draws the login screen. In this
document "the greeter" means that third program.

**Rules:**

- [3-5] the program that starts sessions MUST be separate from the greeter. The
  greeter can then be replaced without changing how a session starts
- [3-6] a greeter failure MUST NOT leave the system without a way to log in.
  §6.5 requires a text console that does not depend on the graphical layer
- [3-7] the login screen MUST show only the accounts meant for interactive
  login, and this system MUST declare what selects them. The login manager's
  own default was chosen for another account layout. Where strangers can reach
  the machine, the list itself is a disclosure, and §18.10 lets a deployment
  decide it
- [3-8] the greeter MUST be able to offer more than one session
- [3-9] which greeter and which compositor the login layer starts MUST be fixed
  when the system is built. A fallback chosen at login by inspecting the
  running system is forbidden (§0.6). SDDM looking on the bus for the session
  tracker is not such a choice: it finds an interface and changes no
  configuration

**The greeter's compositor** is Weston with its kiosk shell, which shows one
application at full screen.

**Rules:**

- [3-10] it MUST be named here, apart from the desktop's compositor. It runs
  before any user has a session, and the login layer starts it
- [3-11] it MUST NOT be the compositor of the edition's desktop. A login screen
  that fails with the desktop cannot be used to repair the desktop. The reason
  is independent failure, not size
- [3-12] switching to a text console MUST work from the login screen. Without
  it a user can be locked out of the machine
- [3-13] the seat daemon MUST run for a login. Weston cannot be built to drive
  a display without libseat, and libseat gets the devices from `seatd` (§25.4)

### Why not the alternatives

- greetd with a separate greeter also keeps the two jobs apart, and is the
  recorded contingency. It is not needed to avoid logind, because
  SDDM accepts ConsoleKit
- cage, another kiosk compositor, runs one command and exits with it. SDDM
  starts the compositor first and connects the greeter to it afterwards

### 3.1 Distro integration baseline

Saxum composes existing Linux components and does not reimplement them. §3
lists them, §2.1 defines the three editions, and §2.1.1 records what
influenced the design.

#### The XFCE edition

This is the Wayland generation of XFCE. It is to gain features drawn from
other distributions, and is meant to become the primary desktop.

| part | component |
|---|---|
| compositor | xfwl4, XFCE's own |
| panel | xfce4-panel |
| desktop | xfdesktop |
| session | xfce4-session |
| libraries | libxfce4ui, libxfce4windowing |
| settings | xfconf, xfce4-settings |
| devices | libseat, chosen when the compositor is built |

**Rules:**

- [3.1-1] the compositor MUST be xfwl4, by decision of the system owner. It
  implements the protocols private to XFCE. labwc, the other candidate, is not
  shipped
- [3.1-2] xfce4-panel MUST come from a revision later than 4.21.1. That release
  does not compile against libxfce4ui 4.21.8
- [3.1-15] the edition MUST come with an image viewer, an archive tool, a
  calculator, and a document viewer, each from XFCE or made with GTK as XFCE is
- [3.1-13] it MUST be recorded which Wayland protocols each part of the edition
  needs, and which compositors offer them. For one that only xfwl4 offers, the
  record MUST say what would replace it. Nobody can otherwise say what a
  different compositor would break

#### Sessions

The desktop is not a supervised service. The service graph contains the login
manager, which holds the session entry point role of §0.7. It starts a user's
session, and the compositor runs inside that session.

**Rules:**

- [3.1-4] the sessions a generation offers MUST be decided when it is built. A
  generation with one desktop is legitimate
- [3.1-5] choosing among the sessions a generation offers MUST NOT require a
  different generation. The choice belongs to the user and is not part of the
  system's identity (§0.3). If it were, a rollback that undoes a system change
  would also change the user's desktop
- [3.1-6] the display protocol is a property of the session and MUST follow the
  same rules. A Wayland session and an X11 session of one desktop can be in one
  generation
- [3.1-14] where a desktop offers both, a setting that both sessions can carry
  out MUST hold in both, so that a change made in one session applies in the
  other. The settings that hold in only one MUST be listed

#### Display protocols

[3.1-12] The system MUST provide all three, by decision of the system owner.

| role | component | used for |
|---|---|---|
| Wayland | the compositor | the login screen, and every session that is not an X11 session |
| X server on Wayland | Xwayland | X programs inside a Wayland session. §7 depends on it |
| standalone X server | XLibre | an X11 session. It drives the display itself |

**Rules:**

- [3.1-7] the two X roles MUST be named separately, and neither can stand in
  for the other. XLibre publishes no X server for Wayland
- [3.1-8] the greeter's display protocol MUST be stated apart from the
  sessions'. It is Wayland, so the login screen does not need the standalone X
  server
- [3.1-9] the compositor MUST start Xwayland. It is part of the session, not a
  session of its own
- [3.1-10] the standalone X server MUST belong to the generation together with
  its input and video drivers, and §6 governs its access to consoles and
  devices
- [3.1-11] XLibre MUST be packaged locally, with its provenance recorded under
  §18.3, until the package set provides it

Not met ([3.1-10] to [3.1-13]): XLibre is not built, and no record names the
protocols.

Not decided: which edition offers the X11 session. XFCE has one. KDE Plasma has
had none since version 6.8.

#### Root filesystem

OpenZFS is the root until HAMMER2 can hold it. Btrfs is the other supported
root. See §27.

#### Packages

Nix builds the system generation. Flatpak installs sandboxed applications
outside it (§3.4.1).

### 3.2 Declarative system engine

The engine is the path from a system definition to a system generation. All of
it runs at build time.

```text
Nix evaluates the SixOS host overlay         §3.2.2, §3.2.3
-> the service graph is fully resolved
-> s6 service directories are written        §3.2.4
-> s6-rc compiles them into a database       §3.2.5, §3.2.6
-> a system generation exists                §3.2.7
```

#### Validation

There is no separate validation stage. The conditions are those of §0.6, and a
failure in any of them produces no generation.

| step | what its success shows |
|---|---|
| Nix evaluation | every package dependency resolves |
| the builds | every script and artifact of the compiled graph was produced |
| s6-rc compilation | the service graph is valid |

Success shows that the generation is well formed. It does not show that the
generation works (§23.6).

#### SixOS

SixOS builds a system definition from nixpkgs. It composes attributes with a
library called `infuse` and uses no module system. Saxum supplies one overlay
for each edition. SixOS resolves the dependencies and the order between
services, and turns each definition into files that s6-rc can compile. What
builds this system is a pinned revision of SixOS and the patches that this
project keeps over it.

**Rules:**

- [3.2-1] every SixOS construct MUST be reduced to evaluation output before
  s6-rc compiles the graph. An abstract service, an unresolved dependency, or a
  pending transformation MUST NOT remain
- [3.2-2] SixOS MUST NOT be treated as a runtime layer, a system component, an
  execution environment, or a service manager. What it leaves behind is files:
  the service directories, the compiled database, and the programs that
  activate a generation

#### A build layer of the project's own

SixOS is the base today. This project puts a layer of its own above it for the
descriptions of the services, and replaces those parts of SixOS whose text
reaches the finished system. s6 and s6-rc stay below. The reasons are that
SixOS depends on one person, that the patches over it grow, and that its way of
describing a service has no place for most of what §0.7 asks.

The descriptions of the services come first, because every later step needs
them and they are useful with SixOS too.

**Rules:**

- [3.2-8] a service MUST be described in a form that this project defines, with
  the module system of nixpkgs. That system is used for the services by
  themselves, and the modules of NixOS are not loaded. An error in a
  description MUST name the service and the field. The form MUST NOT contain a
  construct of SixOS. What only one service manager understands MUST be marked
  as written for it
- [3.2-15] when two parts of a definition give one field different values, the
  build MUST stop, unless one of them says that it overrides the other. A list
  that a second part adds to MUST keep the entries of the first
- [3.2-9] that form MUST have a field for everything that §0.7 lets a service
  declare
- [3.2-10] one component MUST turn the descriptions into the input of s6-rc. A
  field that it cannot express MUST stop the build and MUST NOT be left out
  silently
- [3.2-11] a part of SixOS MUST be replaced by itself, and not together with
  others. The replacement is used only when a system built with it passes every
  test that the system built with SixOS passes, and every difference between
  the two generations is explained
- [3.2-12] until a replacement has carried one release, it MUST be possible to
  build each edition with the part that it replaced
- [3.2-13] whoever writes a replacement MUST NOT have read the part of SixOS
  that it replaces, and works from a description of what it does. The license
  of SixOS would otherwise apply to the new part. The record of the part MUST
  say who wrote it and from what
- [3.2-14] a description taken from another project MUST name that project,
  the revision, and its license

Not met ([3.2-8] to [3.2-15]): the services are written as an overlay of SixOS,
and no replacement exists. A trial translated 94 service descriptions of
another project for s6-rc and started three of them.

#### Building

**Rules:**

- [3.2-3] a build that is interrupted MUST keep what it finished. Nix resumes
  only between derivations, so an expensive package is split until each
  compiled file is a derivation of its own. A build of such a package that
  cannot be resumed MUST be refused
- [3.2-4] a compiler cache outside Nix MUST NOT be used. A wrong hit would put
  a wrong program into a signed store path
- [3.2-5] a tool that is used only for building, such as a compiler or a
  linker, MUST NOT be part of a generation, unless the edition offers it to a
  person
- [3.2-7] the build MUST search the finished system for such tools and MUST
  fail when it finds one. An exception MUST name who needs it
- [3.2-6] a component that is not finished MUST NOT be reachable from any
  edition. One that fails to build stops every edition that names it

Not met ([3.2-5]): the server that was last built carries a complete C
compiler. The static libraries of elfutils name the compiler's folder, and that
is enough to bring it in. That server also has a linker and an assembler on the
PATH. The source no longer brings these in, and no server was built from it
yet.

#### 3.2.1 Purpose

The engine turns a system definition into a system generation,
deterministically. What it completes is the definition. A generation can build,
boot, and present no session (§23.6).

#### 3.2.2 Input model

The input is:

1. the SixOS host overlay of an edition
2. the service definitions in that overlay
3. the machine declaration: host name, users, locale, keyboard, and time zone.
    An installed machine supplies its own, written by the installer (§17)
4. extension modules, optional. None are defined

Not decided: whether this architecture needs extension modules.

An edition's overlay is the shared base with that edition's differences infused
on top. It is a function, and it has no fixed schema.

##### Why this is not a NixOS configuration

Every option in a NixOS configuration is defined by `nixos/modules`, and the
implementations there emit systemd units. That is the whole reason. The module
system itself does not depend on systemd: `lib.evalModules`, `mkOption`, and
`lib.types` come from `nixpkgs/lib` alone and import nothing from `nixos`.
`nixos/modules` enters only because `nixos/lib/eval-config.nix` loads it by
default.

**Rules:**

- [3.2.2-1] the definition of this system MUST NOT use options defined by
  `nixos/modules`
- [3.2.2-2] `lib.evalModules` and the option types MAY be used, for example to
  check the types in a table written by hand

##### Inheritance

An edition shares every setting it does not name. That is right for policy,
because it keeps the editions from drifting apart. It is wrong for a setting
whose correct value depends on the machine: the value is inherited without
warning, and nothing marks it as chosen for other hardware.

**Rules:**

- [3.2.2-3] a setting whose correct value depends on the machine MUST be worked
  out by the machine itself when it starts, or be part of the machine
  declaration (§17.9). How many programs are built at once is such a setting.
  It follows from the processors and the free memory
- [3.2.2-4] everything that a running system contains MUST follow from the
  definition, the machine declaration, or an act of a person that §10 or §3.4
  allows. Anything else that is found MUST be reported as a fault

Not met ([3.2.2-3], [3.2.2-4]): how many programs are built at once is worked
out at every start, from the processor count and the memory the machine has
free, and written to `/run/nix/sizing.conf` over a static pair that stays in
force where that file cannot be written, so that half of the rule is met. What
still comes from the definition is the rest of `system-features` in the same
file: `kvm` is claimed by every edition whether or not the machine has it, and
the Zen 4 architecture features are named by the edition rather than by the
machine declaration that §17.9 allows. The mount option for a solid-state disk
is no longer a marking of the edition; the initrd adds `ssd` to a guest's
`/dev/vd*` disk and to nothing else. The status report names services that
nobody declared, and no other foreign file.

#### 3.2.3 Evaluation phase (Nix)

Nix performs:

- evaluation of the overlay, by constructing attributes
- resolution of dependencies between packages
- construction and checking of the derivation graph

The output is the build graph and its derivations. No service starts and
nothing of the system runs in this phase.

#### 3.2.4 Service emission phase

Each service definition becomes files in the store when the system is built.

##### Emitted artifacts

1. **Service directories**, at `<generation>/six/s6-rc/source/<service>/`. On a
    running system the path is `/run/current-system/six/s6-rc/source/`.

- **run, finish**: what a supervised service runs, and what runs after it dies
- **up, down**: what a oneshot runs to start and to stop
- **dependencies.d**: the services this one needs
- **contents.d**: in a bundle, its members

Each property that the service declares adds something, which is not always a
file ("Execution policy" below).

2. **Environment definitions**, fixed at build time.
3. **s6-rc source graph**, the input to compilation.
4. **Bundles**, which group services so that startup happens in stages.

**Rule:**

[3.2.4-1] All service semantics MUST be resolved before s6-rc compiles the
graph. No layer between SixOS and s6-rc exists, and nothing is left for runtime
to interpret or resolve.

##### Execution policy

§0.7 defines the properties a service can declare about how its process is run
and stopped. This phase is the only place where a declaration can take effect,
because runtime may not construct anything (§0.6).

A property becomes one of three things:

- a file in the service directory
- part of the command that starts the service
- part of the script that runs when the service dies

**Rules:**

- [3.2.4-2] every property §0.7 allows a service to declare MUST have a way to
  be emitted here
- [3.2.4-3] a service that declares a property MUST receive its artifact. A
  declaration without one has no effect, and the definition still looks correct

Not met ([3.2.4-2], [3.2.4-3]): the build layer accepts two properties and
writes neither. They are the number of deaths the supervisor records and the
lock descriptor.

##### Conformance

- two questions are checked separately: whether each property can be emitted,
  and whether each declaration was
- [3.2.4-4] a check MUST look for each property in the form it takes. A check
  that looks only for files reports a correct system as broken
- a small number of artifacts is not a violation. It shows that nobody has
  decided which services need which policy

Not met ([3.2.4-4]): the checks read two of the three forms. The files of the
service directory and the command that starts it are each asserted. Nothing
reads the third, the script that runs when a service dies: the manifest records
only whether one exists, not what the declared property became.

##### Which services need which policy

This is a judgment about each service, and no build or check can make it. It is
owed, and §23.2 records it.

| property | owed where |
|---|---|
| wider stop scope | the service leaves work behind when it dies |
| restart policy | repeated death says something about the system, not only about the service |
| privilege restriction | the service holds authority it does not use |

#### 3.2.5 Service graph construction

§0.7 defines the dependencies between services. The graph is constructed only
when the system is built.

| what | where |
|---|---|
| compiled database | `<generation>/six/s6-rc/db`, a directory |
| live directory | `/run/s6-rc`, s6-rc's state on the running system |
| link between them | `/run/s6-rc/compiled`, a symlink to the database |
| scan directory | `/run/service`, which `s6-svscan` watches |

`s6-rc-init` creates the live directory when the machine starts. It resolves
the path of the database fully, so the link names the database of one
generation and does not follow `/run/current-system` when that changes.

#### 3.2.6 s6-rc compilation stage

The service directories that SixOS emits are compiled into the s6-rc database
that the generation carries. §3.2.5 owns where that database lies.

```text
SixOS output -> s6 service directories -> s6-rc source graph
-> s6-rc-compile -> compiled database
```

##### What this stage is given

- every service of the compiled graph exists as files
- every dependency is resolved
- every ordering constraint is explicit

##### The tools

- **s6-rc-compile**: builds the compiled database from the source graph
- **s6-rc-init**: sets up the live state when the machine starts
- **s6-rc**: starts and stops services
- **s6-rc-update**: replaces the live database. The replacement is atomic and
  the change of services is not (§0.8)

**Rules:**

- [3.2.6-1] once the graph is emitted, it MUST NOT be transformed or
  interpreted further
- [3.2.6-2] a generation MUST be compiled by the toolchain pinned in that
  generation, and by no other. The database format changes between s6-rc
  releases. A new generation absorbs such a change, and an existing one MUST
  NOT be converted
- [3.2.6-3] a rollback across a format change MUST need nothing special,
  because the older generation carries the older tools

s6-rc also offers repositories and named sets, with which an administrator
chooses what starts by itself from services that packages installed. This
system does not use them. Nix answers that question when the system is built,
and two mechanisms would then own one decision.

#### 3.2.7 System generation output

```text
SystemGeneration = {
  nix_store,
  kernel,
  initramfs,
  service_artifacts,
  s6_rc_database,
  boot_configuration,
}
```

A generation is immutable (§0.8).

Nobody declares which store paths belong to it. They are found by scanning
what was built for references to other store paths. A reference in a form that
the scan does not recognize is missed: the path is not copied to the machine
and nothing reports it.

**Rule:**

[3.2.7-1] A component that needs a store path MUST name it in a form the scan
finds. A generation in which one does not is incomplete, and that is a defect
in the build.

The failure hides well. Most paths arrive because something else also needs
them, so it appears first with a path that nothing else uses, and the newest
addition is blamed. Scanning the output again in the encodings that the build
does not read finds exactly the paths it will omit.

#### 3.2.8 Runtime handoff model

§5.2 defines how a boot proceeds. After the handoff nothing is evaluated.

##### A service has two locations

- **definition**: what the build produced. It is immutable
- **working copy**: made from the definition at each start, on a filesystem
  that is lost at power-off. The supervisor runs from it and keeps its status
  there

**Rules:**

- [3.2.8-1] the definition MUST NOT be the directory that is supervised. The
  supervisor writes into every directory it watches
- [3.2.8-2] the working copy MUST NOT be edited to change what a service does,
  or to repair it (§6.5)
- [3.2.8-3] a program that reports on services MUST NOT present one as the
  other (§9.1)
- [3.2.8-4] the working copy MUST NOT hold anything that is needed after a
  reboot. It is runtime state and has no authority (§0.3)

Every daemon in the compiled database is supervised, including one that is
LATENT (§0.7), which is supervised and down. A oneshot and a bundle have no
process, so nothing supervises them.

Not met ([3.2.8-3]): the status report gives the account and the dependencies
from the new definition beside the state of the running service, and does not
mark them as declared.

### 3.3 Binary cache & substitution model

A store path is taken from the local store if it is there, then requested from
the configured caches, and built locally only if no cache has it. Each cache
states its own priority, and the lowest number is asked first.

§18.2 names the caches that are trusted, with their keys. §18.3 says how one
is added, which package sets exist and what processor each is built for.

#### What to expect

- a package set built as nixpkgs builds it is downloaded, for the most part
- a package set built for a particular processor is in no public cache. It
  comes from the caches of §18.2 or is compiled
- a compiler that is used as nixpkgs builds it comes from the public cache. gcc
  and LLVM are built by this project, so they do not

#### Another machine in the same house

A second computer can take finished packages from the first. That spares a slow
connection, and it spares compiling the same thing twice.

**Rules:**

- [3.3-1] a machine MUST NOT offer its finished packages to others before a
  person turns that on. It announces nothing (§25.8), and the other machine is
  given its address by hand
- [3.3-2] the other machine MUST accept packages only with the key of the
  first, which a person adds with the privilege of §18.6 after comparing it on
  both screens. The person MUST be told that whoever has this key decides what
  runs here
- [3.3-3] a machine MUST NOT offer a path that was made from its machine
  declaration (§17.9), or one whose license does not permit passing it on
- [3.3-4] when the first machine does not answer within a declared time, the
  other one MUST go on without it

Not met ([3.3-1] to [3.3-4]): nothing offers this to a person.

### 3.4 Application delivery model

#### Sources

§22.4 decides their order:

- optimized builds, and ordinary Nix packages
- AUR packages, converted to Nix (§4)
- Flatpak, which is outside the system (§3.4.1)

On a desktop a person uses the store of §22.7. What follows is for a terminal.

#### How to install a program, in the order to try

1. add it to the system definition, as the store does. It survives a
   reinstall, and the system's own status report sees it
2. run it once from a temporary shell
3. install it with `nix profile`, for software that belongs to one person
   and not to the machine

**Rules:**

- [3.4-1] software that a service depends on MUST be in the system definition
- [3.4-2] a personal profile is outside the generation. The status report does
  not see it, and a report about the system MUST NOT read a person's profile
- [3.4-3] every place that composes a search path MUST be changed together: the
  login shell, the desktop session, and the variable that finds menu entries.
  None is derived from another, and a program found by one and not by the
  others runs without appearing in the menu
- [3.4-4] the directory of privileged programs MUST come before any directory
  that a user can write to. Otherwise the user decides what a privileged name
  runs
- [3.4-5] where two tools do one job and using either disables the other, the
  user documentation MUST name the supported one. `nix-env` refuses a profile
  that `nix profile` created, and most published instructions name `nix-env`

A declarative layer for each user's own programs was considered and not
adopted. It would add a dependency for something the three steps above cover.

#### 3.4.1 Flatpak system boundary model

Flatpak is an external runtime. It installs, updates, and isolates its
applications by itself. §0.12 excludes it from system identity, generations,
snapshots, and rollback.

| what the system provides | what it does not promise |
|---|---|
| the Flatpak runtime | that an application survives a system update or rollback |
| the message buses and the desktop portals | compatibility between generations |
| the graphics driver | recovery after a rollback |

Flatpak applications also depend on the kernel's interfaces and on permission
to read files on the host. Their state stays as it is when the system is
updated or rolled back.

**Recovery**, by the user: `flatpak repair`, then `flatpak update`, then
reinstall the application.

#### 3.4.2 The command for programs

STATUS: REQUIRED, NOT BUILT

The store of §22.7 needs a desktop. This command does the same work in a
terminal, on every edition. Its words and what it can answer follow the package
tools of Void Linux (XBPS). Nix does the work underneath, and there is no
second package manager.

| what a person wants to know or do | where the answer comes from |
|---|---|
| find a program | the catalog of §22.7 |
| what is this, and which version | the list of packages, below |
| which files belong to it, and which package has this file | the same list |
| what needs it | the same list |
| what would change | the plan that Nix makes, without doing it |
| add it, or remove it | the machine declaration (§17.9) |
| go back | the generations (§19.7) |

**Rules:**

- [3.4.2-1] each generation MUST contain a list of its packages, made when it
  is built: name, version, description, license, size, files, which other
  packages of the generation it needs, and whether the machine declaration
  names it. The step that makes the record of [18.5-5] MUST make it too, so
  that the two cannot differ
- [3.4.2-2] about the machine, the command MUST answer from that list and from
  the machine declaration. About the programs of the person who runs it, it
  MUST ask that person's profile and Flatpak, and MUST mark them as theirs. It
  MUST NOT keep a record of its own
- [3.4.2-3] before it changes something, the command MUST say what is added,
  replaced, and removed, how much is downloaded, what has to be compiled here,
  and whether a restart is needed. Then it asks
- [3.4.2-4] a program for the machine MUST be added to the machine declaration.
  One for a single person goes into that person's profile or comes as a
  Flatpak. The command MUST say which of the two it is doing. An account that
  may not use the Nix daemon (§18.10) can only have the Flatpak, and the
  command MUST say so
- [3.4.2-5] a question about the running system MUST be answered without a
  network, and in less than a second
- [3.4.2-6] in its own texts the command MUST NOT use the words that [22.7-7]
  forbids, or show a store path that nobody asked for. It shows the name of a
  package as it is
- [3.4.2-7] asked why a program is here, the command MUST answer in one
  sentence: a person asked for it, it belongs to the edition, or another
  program needs it. For the last it MUST name the whole way back to what a
  person or the edition named. The list of [3.4.2-1] MUST therefore also say
  which packages the edition names
- [3.4.2-8] before it removes a program, the command MUST say what goes with it
  and what needs it, and that the person's own files stay

Not met ([3.4.2-1] to [3.4.2-8]): neither the command nor the list exists.

#### 3.4.3 A folder that brings its programs

STATUS: DEFERRED

A developer, a teacher, and a researcher need the same thing: a folder that
names the programs it works with, so that it works the same on another machine
and years later. Nix builds such a set beside the system, and `flake.nix` with
its lock file describes it. A course, a paper with its calculations, and a
program under development are three uses of one form.

**Rules:**

- [3.4.3-1] the folder MUST name its programs, with their versions fixed in a
  lock file. Using it MUST NOT change the generation or the machine
  declaration. Fetching its programs needs an account that may use the Nix
  daemon (§18.10). Once they are on the machine, every account MUST be able to
  use the folder without a privilege and without the daemon
- [3.4.3-2] a tool that runs commands because a person entered a folder MUST
  ask once for that folder, and again when the commands have changed. Until
  then it MUST NOT run any of them
- [3.4.3-3] beside a folder that this project publishes it MUST say how much a
  new machine downloads for it, and how many packages it has to compile. A
  version that the public cache does not have can turn a lesson into a night of
  compiling
- [3.4.3-4] it MUST be possible to put the folder and its programs on a
  removable disk with one command, and to use them from there on another
  machine with the same kind of processor and no network
- [3.4.3-5] the store (§22.7) MUST be able to install such a folder, so that a
  pupil or a teacher needs no terminal
- [3.4.3-6] a folder that holds a result of research, if this project publishes
  it, MUST name the hardware, the drivers, and the starting values of its
  random numbers. It MUST say how far it can be repeated: to the last bit,
  within a stated difference, or only by the same method
- [3.4.3-7] a program that checks a pupil's work, if this project publishes it,
  MUST run that work without a network and with a limit of time, and MUST say
  in plain words what differs from what was asked. It MUST NOT keep or send a
  score

Not met ([3.4.3-1] to [3.4.3-7]): Nix can do the first today, for an account
that may use its daemon. One example of a course exists. It is not published,
and the store that would install it does not exist.

### 3.5 Desktop environment

§2.1 names the editions, with the desktop, compositor, and sessions of each.
A graphical session is a Wayland session, or an X11 session on the X server of
§3.1.

#### What a desktop asks of the system

A desktop asks for things that it does not have itself: whether the machine is
a laptop, who is logged in, what the time zone is. Where nobody answers, many
programs go on with a value of their own, and the fault shows itself somewhere
else.

**Rules:**

- [3.5-1] every such interface that the desktop of an edition asks for MUST be
  listed, with what answers it on this system
- [3.5-2] where nothing answers, a program that this project writes or changes
  MUST say which interface is missing. It MUST NOT go on with a made-up value
- [3.5-3] a part of a desktop that this project writes MUST ask for an
  interface and never for the name of the distribution or of its init system.
  It then works on every system that has the interface

Not met ([3.5-1]): there is no such list.

### 3.6 Graphics stack

- buffers are managed through GBM
- the kernel sets the display mode

**Rules:**

- [3.6-1] the driver is a property of the hardware present, not of the system.
  A generation MUST NOT be specialized for one vendor. It contains the drivers
  of every vendor that its edition supports, and the hardware decides which is
  used, so nobody is asked
- [3.6-2] NVIDIA hardware MUST use the open kernel modules, which support
  Turing and newer. The proprietary modules are a fallback, used only where the
  open ones do not support the hardware. A vendor's recommendation is not such
  a reason
- [3.6-3] AMD and other current hardware MUST be supported

Not met ([3.6-1], [3.6-2]): the NVIDIA driver is behind a setting that no
edition turns on, so no generation contains it, and it has never been loaded.

[NVIDIA's license](https://www.nvidia.com/en-us/drivers/nvidia-license/linux/)
allows passing the driver on with a free operating system, "provided that (i)
the binary files thereof are not modified in any way". The package of nixpkgs
writes other paths into these files, so it may be in no image and no cache.
The files work unchanged when a small library in front of them holds the paths.
That was tried on 2026-12-28 with one card and driver 620.85.02, for OpenGL and
Vulkan in 64-bit and 32-bit programs, and not yet with a whole desktop.

#### Models that run on this machine

A program can use a trained model without sending anything away, on the
graphics card, on the processor, or on a part made for it.

**Rules:**

- [3.6-4] an edition that offers such programs MUST provide one maintained
  runtime for them. Otherwise every program brings its own copy, and its own
  old driver
- [3.6-5] a program MUST be able to ask which parts of the machine can compute,
  and how much free memory each has
- [3.6-6] a program that this project writes and that computes on another part
  than the one asked for MUST say so, and why
- [3.6-8] such a program MUST compare what a model needs with the memory that
  is free before it loads it. When it does not fit, it MUST use a smaller one
  and say so, or refuse and say what is missing. A model that fills the memory
  of the graphics card takes the desktop with it
- [3.6-7] a model MUST NOT be part of an edition unless its license permits
  passing it on, also in a product that is sold
- [3.6-9] a person MUST be able to keep a part of the graphics card's memory
  free for the desktop. A program that this project writes MUST count it as not
  free ([3.6-8])
- [3.6-10] where a program of this project limits the memory that a program may
  take on the card, it MUST name what enforces the limit. Where nothing does,
  it MUST say that the limit is not enforced. For a container, [25.10-4]
  applies instead
- [3.6-11] a model that a program of this project downloads MUST be compared
  with a recorded digest. Before the download the person MUST see its license,
  where it comes from, and its size

Not met ([3.6-4], [3.6-5], [3.6-9] to [3.6-11]): no edition has a runtime for
models, and nothing answers that question. Newer kernels can limit the memory
of a card for a group of programs. Whether the driver of this system takes part
in that has not been tried.

### 3.7 Audio/video stack

- **audio**: PipeWire, WirePlumber, and ALSA as a fallback
- **portals**: xdg-desktop-portal, with xdg-desktop-portal-gtk on both desktop
  editions, xdg-desktop-portal-kde on KDE, and xdg-desktop-portal-luminous on
  XFCE

**Rules:**

- [3.7-1] WirePlumber MUST manage PipeWire's sessions, and nothing else does
- [3.7-2] the audio programs MUST be services of the user and not of the
  system. §6.3 defines how they are supervised
- [3.7-3] PipeWire MUST also serve programs that use JACK or PulseAudio, and
  the servers of those two MUST NOT run in an edition
- [3.7-4] for recording music, a person MUST be able to fix the sampling rate
  and the block size in the settings, to see the delay that follows from them,
  and to go back

Audio depends on the message bus (§2.1) and not on the session tracker, because
it starts with the machine and belongs to no session (§6.3). The portals belong
to the session and depend on both the bus and the tracker (§25.4).

Not met ([3.7-3], [3.7-4]): programs that use JACK have not been tested, and
neither desktop has such a setting.

### 3.8 Logging + control center integration

A service has a logger of its own, unless it starts before the disks can be
written (below). `s6-log` writes what the service prints to
`/var/log/<service-name>/`, one line to a record:

```text
<time> <boot identifier> <what the service printed>
```

Because every record starts the same way, reading several services in order of
time is a merge of files. No journal and no query language is needed. §25.13
says what this does not provide.

#### What must be logged

| source | how |
|---|---|
| a service | its own logger |
| the kernel | a supervised reader with a logger of its own. The kernel is not a service, so the model above does not cover it by itself |
| a program that writes to the system log socket | an ordinary supervised service opens the socket, and its output goes to a logger like any other |
| a program that crashes | a recorder that the kernel starts writes one record for each crash (§26) |
| the kernel's last messages before a crash | copied to `/var/log` at the next start |
| the supervisor itself, and a service without a logger | one logger that the init starts, which writes to a place in memory with the time of each line |

**Rules:**

- [3.8-1] if any service writes to the system log socket, something MUST open
  that socket. Otherwise the messages disappear without an error
- [3.8-2] a service that writes to it MUST depend on the service that opens it.
  The C library discards what is written before that

Not met ([3.8-2]): ConsoleKit2, `rtkit`, `bluetoothd`, and `auditd` write to
the socket and do not declare the dependency.

#### Time

**Rules:**

- [3.8-3] every logger MUST write a time, and all MUST use the same `s6-log`
  directive. `s6-log` writes none unless it is told to
- [3.8-4] the directive MUST be `t` (TAI64N), or `T` (ISO 8601) on a system
  whose time zone is fixed to UTC. `T` writes local time without saying which.
  This system uses `t`
- [3.8-5] TAI64N is not readable. Everything that shows a log to a person MUST
  convert it, with the tool made for that. The number of leap seconds changes,
  so a program MUST NOT subtract one of its own
- [3.8-6] the conversion depends on options chosen when its library was built.
  They MUST agree with the system's time zone setting. A mismatch gives a
  plausible time that is wrong by a fixed amount
- [3.8-7] the time at the start of the line is the record's time. A tool that
  sorts, filters, or merges MUST read that one, and never a time inside the
  message. Where both are shown, it MUST be clear which is which
- [3.8-8] the time a machine started MUST be read from a recorded boot event.
  Counting back by its uptime gives another time than the early records carry,
  if the clock has jumped since

Not met ([3.8-8]): the status report counts back by the uptime.

#### The clock

**Rules:**

- [3.8-24] the clock MAY jump at the points that the table in §25.7 names and
  at no other. The size of each jump MUST be recorded. Between two of them the
  clock MUST be corrected gradually. A jump destroys the order of the records.
  A gradual correction leaves early records wrong by a bounded amount in a
  known direction
- [3.8-10] a merge across a recorded jump MUST say so

A second, monotonic time on every line is not required.

#### The boot identifier

**Rule:**

[3.8-11] Every logger MUST write the kernel's identifier for the current boot
on every line, and all MUST write the same one. §26.2 uses it too.

Not met ([3.8-11]): loggers that keep the build layer's default do not write
it.

#### Before the disks are writable

[3.8-12] A service that starts before `/var/log` can be written MAY log to a
place in memory.

**Rules:**

- [3.8-13] the service definition MUST name that place
- [3.8-14] something MUST read it at every boot and compare it with what is
  known to be harmless
- [3.8-15] where it is the only record of the order in which services started,
  it MUST be kept after the machine stops. Checking it answers whether
  something is wrong now, and not what happened last time

Not met ([3.8-14], [3.8-15]): the log of early boot is lost at power-off.
Copying it once
the disks are writable is the safest of the possible repairs. Moving the
destination itself risks the boot. Nothing reads the log of the init's own
logger, and on the server edition nothing reads the device manager's.

#### How much is kept

**Rules:**

- [3.8-16] every logger MUST have a limit on the size and number of its files
- [3.8-17] where a fault can repeat as fast as the machine runs, the log MUST
  keep its beginning. Rotation keeps the newest lines, so a flood pushes out
  the line that shows the cause. A higher limit only delays that

Not met ([3.8-17]): every logger keeps the newest lines only.

[3.8-18] A limit in bytes is not a period of time. A service log MUST NOT be
presented as satisfying a rule that asks for records of a given age. §18.10.1
says how long the audit trail is kept.

#### Who may read a log

- **audit trail, failed logins**: the administrator only
- **a crash record**: the user whose program crashed. If that program held
  privilege, the administrator only
- **a service's log**: any local user

**Rule:**

[3.8-19] A service MUST NOT write a secret to its log.

#### Severity

`s6-log` can send lines that match an expression to a second directory as it
writes them. That is how this system separates warnings from the rest, where
it does. Programs do not agree on how a warning looks, so it is set for each
service and is not a property of the system. No service uses it yet.

#### Checking that a service logs

**Rules:**

- [3.8-20] an empty `current` file is not evidence that a service never logged.
  The logger empties it at each rotation, so the older files MUST be read too
- [3.8-21] a service that is expected to have an empty log is exempt from that
  check only if it declares why. If the reason is that it uses the system log
  socket, the dependency above MUST exist in the compiled database
- [3.8-22] an exemption MUST state what the log can contain, and anything else
  MUST still be reported
- [3.8-23] when a line in a log reveals that something is in a wrong state,
  that state MUST get a check of its own. The next time there can be no line at
  all

**Optional**: syslog-ng, to collect the logs of several machines.

The control center can show logs (§9). Nothing in this section needs it.

Not met ([3.8-21]): ConsoleKit is exempt because it uses the system log socket,
and does not depend on the service that offers it. Seven other exemptions carry
no reason that the report could show.

## 4. AUR translation model

STATUS: VISION (No dependency on this system's architecture. Candidate for a
separate project.)

The AUR is an outside source of build instructions, and it is not trusted. A
package from it is read, analyzed, and converted to a Nix derivation, which is
then built in the sandbox.

- **tier 1**: converted directly
- **tier 2**: converted with patches
- **tier 3**: rewritten by hand

**Rules:**

- [4-1] a PKGBUILD MUST NOT be executed
- [4-2] a PKGBUILD that needs the network while it builds, invents its version
  while it builds, or runs steps that are not deterministic MUST fail to
  convert

Conversion is partial by design, and complicated packages are expected to
fail. §22.4 says where the AUR stands among the sources of software.

## 5. Boot and system generation

STATUS: REQUIRED

### Scope

The boot path from firmware to running services. Each boot selects exactly one
immutable generation.

1. firmware and bootloader
2. kernel and initramfs
3. root filesystem
4. s6 as PID 1
5. services, through s6-rc

### What a machine can start from

### Terms

- **installed disk**: a set of generations on a writable root. §27.9 owns which
  filesystem that is
- **live medium**: one edition in a read-only image, with a temporary writable
  layer over it that is lost at power-off

**Rules:**

- [5-1] an installed disk MUST start on UEFI and on BIOS machines, whichever
  kind it was installed from. So MUST a live medium
- [5-2] on a live medium, a service that acts on an installed disk MUST do
  nothing, and remote login MUST be off
- [5-8] a live medium MUST compare its system image with a digest that its boot
  menu carries, before or while it reads the image. When they differ it MUST
  stop and say so. This finds a medium that was written badly. Where the menu
  is signed (§18.10), it also finds an image that somebody exchanged
- [5-9] the medium of the release before the newest MUST stay available, and
  the user guide (§14) MUST name it as the way when the newest does not start.
  It has another kernel and another bootloader
- [5-12] the user guide MUST also say how a person opens the disk and copies
  the files with the live medium of another distribution. These steps MUST be
  tried before each release, with one that is named. A fault that this project
  made is not on that one
- [5-15] the live medium of a desktop edition MUST open the desktop without
  asking for a name or a password, and its screen MUST NOT lock by itself.
  Whoever has just written it to a stick knows neither, and there is nothing on
  it to protect

Not met ([5-8], [5-15]): the medium starts any image that has the right file
name, and compares nothing. It is defined to open its desktop by itself, and
none has been built since.

**A live medium is also the tool for repair**. A person whose machine does not
start has no other:

**Rules:**

- [5-5] a live medium MUST be able to open the disk of an installed system,
  encrypted or not, list its generations, write its boot entries again, and
  copy a person's files to another disk. It MUST NOT run or trust anything from
  that system to do so
- [5-6] each of these MUST be an action that a person starts, and MUST say
  beforehand what it will write
- [5-10] with Secure Boot (§18.10), a live medium MUST be able to put back a
  boot file that the owner's key has signed before. For a new one it MUST ask
  the person for the key. It MUST NOT use a key that it finds on the disk
  without asking. It MUST NOT put back a file whose menu can start a generation
  that was stopped ([18.10-7]), unless it names that generation and the person
  confirms it
- [5-11] it MUST also be tested on a disk that somebody has changed so that the
  medium runs or trusts something from it
- [5-13] an installed disk SHOULD have an entry in its boot menu that starts
  this tool without the root filesystem, for a person who has no medium at
  hand. It offers the same actions under the same rules. Where the boot
  filesystem has no room for it, the installer MUST say so and offer to write a
  medium
- [5-14] on a machine that refuses the open console ([18.10-3]), this entry
  MUST ask for the recovery key of the disk before it shows or changes
  anything. Where the disk is not encrypted, nothing outside the root
  filesystem can check who asks. Such a machine MUST NOT have the entry: the
  installer does not add it, and a generation that refuses the console removes
  it. The person MUST be told that a live medium offers the same repairs
- [5-7] each of these MUST be tested on a disk whose root filesystem cannot be
  mounted, on one whose boot filesystem is damaged, and on one whose machine
  declaration is invalid. Where the damage makes one impossible, it MUST say so

Not met ([5-5] to [5-7], [5-9] to [5-11], [5-13], [5-14]): the medium can only
install, and there is no such entry. No release has been published, so there is
none before the newest.

### Initramfs

It finds the root filesystem, mounts it read-only, mounts the directories that
must exist before any service starts, and hands over to the init program named
on the kernel command line. It may load drivers early.

**Rules:**

- [5-3] a generation on an installation medium MUST carry the early drivers of
  every kind of disk and keyboard that the edition supports, because nobody has
  read the machine yet
- [5-4] a generation built for one machine MAY carry fewer. The list MUST then
  be derived from that machine (§17.6). It MUST NOT be a list written for
  another
- [5-16] the initramfs MUST recognize the root filesystem by the label or the
  pool name that the installer gave it. It MUST NOT take one because it can be
  mounted. Other distributions also call their root subvolume `@`

Not met ([5-4]): one list, written by hand, is used for every machine.

### 5.1 Boot selection model

**Implementation**: Limine.

#### Requirement

[5.1-1] The bootloader MUST present the available generations as entries a
person can select, including a fallback, and MUST perform no evaluation.
Rollback works by selecting a generation (§19.7), so a boot path without a menu
removes rollback and does not satisfy this section.

#### The contract with the build

- the bootloader is given two selections: the generation to boot by default
  and the generation to fall back to. §0.3 defines NEXTBOOT and FALLBACKBOOT,
  and §19.7 says when each is offered
- [5.1-2] the menu MAY list more for a person to read. Nothing else depends on
  it
- a live medium has no set of generations. It carries one entry to start it,
  and those of [20.5-3] and [26.1-13]

**Rules:**

- [5.1-3] an entry MUST be a complete system: a kernel, an initramfs, and a
  command line. The command line MUST name the generation by the path of its
  init program
- [5.1-4] the default and the fallback MAY have different kernels
- [5.1-5] BOOTED_SYSTEM MUST be established by this selection (§0.3)

The bootloader reads the boot filesystem only. Each generation's kernel and
initramfs are copied there. It follows that:

- the root filesystem can be anything the kernel mounts. Changing it is a
  question for the kernel and the initramfs
- the bootloader cannot list snapshots. A bootable snapshot is an entry whose
  command line selects it, written by the build
- the boot filesystem is not encrypted. The initramfs unlocks an encrypted
  root (§25.9)

**Rule:**

[5.1-6] The UEFI variables MUST be mounted read-only while the system runs.
They MAY be writable for as long as it takes to store the selection for one
start (§19.7), to enroll a Secure Boot key (§18.10), or to prepare an update of
the firmware that a person started ([20.4-6]). Deleting the wrong one can stop
a machine from ever starting.

#### Why Limine

Its configuration is a flat list of entries without scripting, which is close
to "performs no evaluation" and simple to generate correctly. It starts UEFI
and BIOS machines, takes a selection for one start from UEFI firmware, and
compares every file that it loads with a stored hash (§18.10). It reads FAT and
ISO 9660 and no other filesystem, so there is little in it to attack.

| not chosen | why |
|---|---|
| GRUB | its configuration is a program in a language of its own. It reads many filesystems, opens an encrypted disk to read the boot files, and holds a selection for one start on BIOS too. The first is not needed here, because the kernel does it. §25.9 says why the second is not needed either. In February 2025 it published 73 patches for security flaws in one series, some of them in code for filesystems |
| systemd-boot | systemd code, and UEFI only |
| rEFInd | UEFI only |
| ZFSBootMenu | it starts systems from OpenZFS only |

What Limine costs: it cannot hold a selection for one start on BIOS
([19.7-36]). In the year before August 2026, about nine of ten of its changes
came from one person, and most of the rest from a second. The reviewers of
shim, the starter that Microsoft signs, say that they "really only have
experience with using GRUB2 or systemd-boot", and that anything else "is going
to require some convincing". The choice is looked at again before the work on
Secure Boot starts.

[5.1-7] Only the step that writes the menu, and the step that installs the
bootloader, MAY know the form of its files. Another bootloader can then take
its place without a change anywhere else.

§27.10 owns what each selection resolves to on disk.

### 5.2 Init model

#### Start

```text
boot selection -> kernel and initramfs -> switch_root -> s6 as PID 1
-> s6-rc loads the service database -> login screen, or console
```

A boot is structurally successful when the kernel loads, the root filesystem
mounts, s6 starts, and the service database loads. That does not show that a
person is offered a way to log in. The test of §19.7 does.

If the root filesystem cannot be mounted, the initramfs opens a root shell. §16
defines each way a boot fails and what a person does next.

#### Stop

```text
a power command -> shutdownd, a supervised service -> rc.shutdown stops
every supervised service in reverse dependency order and syncs
-> SIGTERM to all processes, then SIGKILL after the grace time
-> filesystems unmounted -> halt, power off, or reboot, as asked
```

**Rules:**

- [5.2-1] every way of asking for a shutdown MUST enter this path: the
  commands, the login screen, the desktop, and the session tracker
- [5.2-2] rc.shutdown MUST return. A reboot issued inside it skips the signals
  and the unmount, and turns every request into a reboot
- [5.2-3] the stop order MUST be the start order reversed, from the same
  compiled database. There is no separate shutdown order

#### 5.2.1 Service execution boundary

At runtime s6 executes the compiled services and s6-rc supplies their order.
Nothing is evaluated and no graph is constructed (§0.5, §0.6).

Switching to a new generation does not break this. The switch compares two
databases that were both compiled when their systems were built, computes
which services must stop and start, and installs the new one.

#### 5.3.1 External graph design influence model

The service graph is defined by Nix and SixOS. The systems named in §2.1.1
influenced how it is structured, validated, and read. They do not replace Nix
evaluation, change s6-rc compilation, or add another graph engine.

## 6. NVIDIA + KDE Wayland stack

STATUS: REQUIRED

### Scope

The graphical session on both desktop editions: how it starts, what it needs,
and what happens when it fails. The section keeps the name it had when one
desktop existed.

### 6.1 System model

§0 governs graphics and sessions as it governs everything else. This section
adds no exception. §0.5 says what may vary at runtime.

### 6.2 Core model

§6.2.1 is the contract for a session, §6.2.2 defines its message bus and
§6.2.3 how the bus may start a service.

#### 6.2.1 Session compatibility contract

This contract binds the KDE and XFCE editions, their console sessions, and the
login screen. The server edition has no session.

**Rules:**

- [6.2.1-1] the tracker of §25.4 MUST provide the boundaries of a session. A
  tracker that can take the name `org.freedesktop.login1` MUST be able not to,
  through its configuration
- [6.2.1-2] the system bus MUST be active before a session starts
- [6.2.1-3] s6 MUST NOT stop or restart a single process of a session.
  Restarting the login screen's service ends every session, so it MUST be
  announced first ([6.2.1-18])


##### The runtime directory

`XDG_RUNTIME_DIR` belongs to a person and not to a session.

| directory | made by | for |
|---|---|---|
| `/run/user` | a oneshot, before the login screen starts | everybody |
| `/run/user/<uid>` | the session tracker, which also removes it | a logged-in user |
| `/run/user/<uid>` | `pam_rundir`, in the login screen's stack only | the login screen, which has no session |

**Rules:**

- [6.2.1-4] the directory MUST be owned by the person with mode 0700, MUST
  exist from their first login to their last logout, and MUST be the same for
  every login of theirs. This is the rule of the XDG Base Directory
  specification
- [6.2.1-5] on logout the session's processes MUST be killed. The directory
  MUST be removed after the person's last logout, and never before those
  processes are gone
- [6.2.1-6] the module that kills the processes MUST come before the one that
  owns the directory, and that one MUST be the last session module. The
  authentication library runs its modules in the same order when a session
  closes as when it opens. For a logged-in person that owner is ConsoleKit2,
  through `pam_ck_connector` (§25.4)

##### Display and input devices

| compositor | used by | mediator |
|---|---|---|
| KWin | the KDE edition's sessions | session tracker |
| xfwl4 | the XFCE edition's sessions | seat daemon, through libseat |
| Weston | the login screen | seat daemon, through libseat |

**Rules:**

- [6.2.1-7] a compositor MUST get its devices through the mediator it supports
- [6.2.1-8] every path in the compositor's process that reaches a device MUST
  use this system's libudev. Another libudev finds no devices here and reports
  success, and the result is a desktop that draws correctly and ignores the
  keyboard. §25.3 owns the device layer

##### Search paths

**Rules:**

- [6.2.1-9] every directory where a session looks for resources MUST belong to
  the system profile or to the person's own profile. The script that starts a
  session MAY name these directories in variables, and MUST NOT put a path in
  the store into one. It MAY start a program by such a path
- [6.2.1-10] a program started by the message bus sees the bus's environment,
  not the session's. Whatever it reads MUST be in the system profile
- [6.2.1-11] a variable that the login screen or its compositor needs MUST be
  set in the login manager's own configuration or by the service that starts
  the login manager, or be the program's default
- [6.2.1-12] a file that records a choice of session or a setting MUST name a
  path under `/run/current-system/sw`. A store path belongs to one generation

##### Caches and running sessions

A new generation changes what the profile contains, while every file in the
store carries the same timestamp. A cache that decides by time whether it is
stale is therefore never rebuilt.

**Rules:**

- [6.2.1-13] a cache that records resolved paths MUST be rebuilt when the
  generation changes. The rebuild MUST produce the file that the reading
  process opens, so it runs with that process's environment
- [6.2.1-14] a generation change MUST reach every logged-in session. The work
  for one session MUST be a declared unit of the per-user tree (§6.3), and MUST
  be the same unit that serves a login
- [6.2.1-15] that work rebuilds what the change made stale and nothing more. It
  MUST NOT be able to fail the deployment
- [6.2.1-16] who is logged in MUST be read from the session tracker
- [6.2.1-17] a value that a session reads once, at login, cannot be changed
  from outside. The deployment MUST report that it waits for a logout
- [6.2.1-18] the deployment MUST report what it changed in running sessions.
  Before it acts it MUST be able to say what it will change, and name anything
  that would end a session. Both answers come from the same computation

Not met ([6.2.1-9], [6.2.1-14]): the work for one session is a script that the
deployment runs as each user, and not a unit of the per-user tree. The script
that starts every desktop session puts paths in the store into `PATH`,
`FONTCONFIG_FILE`, and `LD_PRELOAD`, and the XFCE session does so for its
settings schemas.

Not met ([6.2.1-17], [6.2.1-18]): the tool compares `/etc` and the
`XDG_CONFIG_DIRS` cascade, file by file, and reports what moved in each. It is
silent about the language, the keyboard, and the search path, which a session
also reads once at login. It names the services it will restart, warns when the
login screen is one of them, and says that a cascade change waits for a logout,
but it does not say what else changed in a running session.

##### Order

[6.2.1-19] The order of a session's start is expressed only as dependencies of
the login screen's service (§0.7). It MUST depend at least on:

- its own setup oneshot
- the seat daemon
- the device manager, after the devices present at boot are handled
- the session tracker, and a oneshot that waits for its bus name. The
  tracker's process starts before it takes the name
- the system message bus, directly and not through the tracker
- `/run/user`, and the directory for X sockets, which needs `/tmp` mounted
- the compatibility files under `/var`
- the login records. A record that cannot be written fails silently

##### Failure

Nothing holds a session back at runtime. If a condition above does not hold,
the session may fail to start. The system stays booted, and recovery is
through the logs or a rollback. §6.5 classifies session failures.

#### 6.2.2 Session DBUS model

Two buses exist, and `dbus-broker` serves both:

- **system bus**: one per machine, started as a core service (§2.1)
- **session bus**: one per graphical session, on `$XDG_RUNTIME_DIR/bus`. It
  starts with the session and is killed with it (§25.4)

##### How the session bus starts

The supervisor's socket program opens the socket and listens on it, then starts
the session. A program that connects early waits in the kernel until the bus
answers. No readiness signal is needed, and none may be invented from a log
line.

**Rules:**

- [6.2.2-1] `DBUS_SESSION_BUS_ADDRESS` MUST be exported before any program that
  uses the bus can run, and MUST be in the environment of the bus's own
  launcher, which is one of them. A program that finds it unset can start a
  private bus, and the session is then split in two without an error
- [6.2.2-2] the session bus MUST inherit `DBUS_SESSION_BUS_ADDRESS`,
  `XDG_RUNTIME_DIR`, and the user's uid and gid
- [6.2.2-3] the session bus MUST NOT exist before the tracker's session, and
  MUST NOT outlive it
- [6.2.2-4] a bus started in the background MUST be given the socket by an
  explicit redirection. A shell replaces the standard input of a background
  command, and the bus then exits while the session carries on without one
- [6.2.2-5] the session MUST create `$XDG_RUNTIME_DIR/dbus-1/services`. The bus
  does not, and a program that installs a service file at runtime needs it
- [6.2.2-6] a second login of one person at the login screen MUST return to the
  first session, or be refused with the reason. A graphical session that starts
  in some other way beside an open one MUST get a bus of its own. Two on one
  socket cut the programs of the first off from their bus
- [6.2.2-7] what the session bus itself reports MUST have a named destination
- [6.2.2-8] the session bus MUST NOT wait for the per-user tree of §6.3

§2.1 defines the bus's authority.

##### Conformance

- every process that holds a bus's listening socket is `dbus-broker`. Find it
  by the socket, not by a name
- neither `dbus-run-session` nor `dbus-launch` runs in a session
- nobody owns `org.freedesktop.systemd1` on the session bus

The login screen returns a person to the open session. That was tried with its
service and the session tracker, and with a stand-in for the screen and the
desktop. Nobody has seen it on a built edition, or with a desktop that is
locked.

The login check does not cover all of this yet. It finds the bus by the name of
its program and not by the socket, and it does not look for `dbus-launch`.

##### Failure

If the session bus fails, the graphical session and the portals fail, and
applications may not start. The system keeps running.

#### 6.2.3 Optional DBUS activation bridge

Some programs expect the system bus to start a service on request. The *bridge*
is an optional subsystem that turns such a request into the start of a service
that was declared when the system was built.

```text
request on the bus -> bridge, a supervised service -> s6 starts the service
```

**Rules:**

- [6.2.3-1] a service that is not in the compiled graph MUST NOT be started. If
  the name was not declared, the request fails and nothing is created
- [6.2.3-2] the bridge MAY trigger execution. It MUST NOT define or change the
  structure of the system or add a dependency
- [6.2.3-3] the bus itself MUST NOT start the service through a helper program

##### One starter for each service

**Rule:**

[6.2.3-4] A supervised service MUST have one starter, the supervisor. An
activation file that makes the bus run the program itself MUST NOT be in a
directory the bus reads. The set of supervised names and the set of names that
the bus starts itself MUST NOT intersect, and this is computed when the system
is built. A start that the bridge asks the supervisor for is no second starter.

Starting the clients later does not repair an overlap. A service counts as
started before it takes its bus name, so a request in that interval starts a
second copy. Nor does a list of exclusions kept by hand, which covers only the
cases somebody noticed.

A helper that does its work and exits has a bus name and no supervised service
(§2.1), so it does not break this rule.

Not met ([6.2.3-3], [6.2.3-4]):

- the exclusion is a list of names kept by hand, and a script compares a built
  system with it. The status report finds an overlap on the running system,
  when the name is already taken. Nothing computes it when the system is built
- the bus's launcher starts such services itself, outside the service graph.
  The bridge is not built

##### Privileged programs

**Rules:**

- [6.2.3-5] a privileged program MUST NOT live in the store. The build runs
  without privilege and cannot create one. It is placed outside the store when
  a generation is activated (§18.6)
- [6.2.3-6] it MUST be given the owner and mode that its user requires, not
  those of another program that was copied as a pattern

##### Conformance

- this subsystem is verified by starting a service through it
- a working session bus says nothing about this subsystem. It either works on
  the system bus or is absent, and absent is acceptable

§9 defines the other route for a privileged request.

##### Status

- OPTIONAL subsystem
- not required for the base system to be correct
- improves compatibility with software written for systemd

### 6.3 User session supervision model

#### Purpose

Defines how the services that belong to one user are supervised.

#### Model

Each person's account has one *per-user tree*: a second s6 supervision
tree, owned by that user, beside the system's own.

- a service in the system graph starts it when boot completes, whether or not
  that user ever logs in
- it is not a descendant of any session. A logout does not stop it, and
  §25.4 relies on that for a process that must outlive its session

**Rule:**

[6.3-1] Per-user services (audio, session agents, user daemons) MUST be
supervised within the nested tree. They MUST NOT be:

- background processes of a login script, which nothing supervises and
  nothing restarts
- entries in the system service graph, which would break the layer separation
  of §0.10

[6.3-2] The rule binds the services and not the supervisor that hosts them. The
supervisor MAY be a node in the system graph, and here it is one.

#### State rule

The nested tree has no authority (§0.3) and can be recreated from the build at
any time. Its service definitions are produced at build time like all others.

#### Failure model

- a failure within the nested tree ends only that user's services
- the system service graph is unaffected

#### Isolation rule (hard)

[6.3-3] The failure model holds only while the per-user supervisor is absent
from the authentication path. A per-user supervision failure MUST NOT be able
to:

- block authentication for any user
- block the administrative session required to repair it

Marking the supervisor's PAM module `optional` does not satisfy this. That flag
decides what a module's answer does, and a module that hangs never answers.
Every login then waits, the repair waits with it, and only a reboot helps.

#### Satisfying design

- one node in the system service graph, which holds an entry for each person.
  The only job of an entry is to start that person's `s6-svscan` on the
  directory the rooting rule gives that person
- the node depends on boot services and not on a login
- the user's services are defined inside the nested tree only

The authentication path never reaches the supervisor, so a supervisor that
hangs cannot block it.

#### ROOTING rule

[6.3-4] The nested tree MUST root in a directory created and owned by the
supervision mechanism, with system lifetime, under which each user has a
subdirectory owned by that user. The subdirectory is created before the tree
starts.

The implementation roots the tree in `/run/six/user`, one directory for each
account.

[6.3-5] It MUST NOT root in the user's runtime directory. The login stack
creates that directory at login and deletes it at logout, so a supervisor
started at boot cannot root in it.

**Rule:**

[6.3-7] The definition of the per-user tree MUST be made once, at build time,
and MUST be the same for every person. The number of the account is its only
argument. A running system MAY add and remove the entry of an account and
nothing else. There MUST be an entry for each person's account and none for a
number without one. An entry MUST run with the rights of its person and not of
root.

Who the people are is not known at build time, because the machine's file names
them (§17.9). An entry is therefore state, like the account it belongs to. The
service graph and the definition stay as they were built, so [0.8-3] holds.

s6 has this as an *instanced service* (2.11.2.0 or later).
`s6-instance-maker` writes the node at build time, also as a source definition
for s6-rc. `s6-instance-create` and `s6-instance-delete` add and remove an
entry, and `s6-instance-status` shows one. Where the template has a logger,
each
person's tree has a log of its own. The number of entries has a limit, 500
unless the build sets another.

Entries are made anew at each start, and after an activation that replaced the
node. The service manager sees one service, which is up also when the tree of
one person is not. A report about the system therefore has to ask for each
entry ([0.8-14]).

The supervisor that holds the entries is not a common point of failure in the
way it looks. Tried with s6 2.15.1.1: when it is killed, the trees of all
people
go on, and a new one starts. It cannot take them over, says so every second,
and
the removal of an entry then waits without end. Ending the old supervisor of an
entry with `s6-svc -xd` hands that entry over, at the price of one restart for
that person. A removal therefore needs a time limit.

Not chosen: a node for each of the first numbers of the range, made with
`s6-usertree-maker`. The number of a new person lies above that of every home
folder that was left behind, so no count of first numbers is sure to reach it.
Each number without an account would also be a service that is down on purpose.

Many sound cards can be opened by one program at a time. Where two people have
a
tree, both start at boot and try the card. When they do so at the same moment,
one of them can be left without sound, and while one person plays, the other
cannot open the card. [25.3-19] decides whose it is, so the tree of a second
person needs that rule first.

#### Discovery contract

A program that looks for a service in the user's runtime directory does not
find this tree. Discovery is by environment and not by path:

- each daemon in the tree receives the tree's runtime directory and socket
  locations as exported variables, for audio `PIPEWIRE_RUNTIME_DIR` and
  `PULSE_RUNTIME_PATH`
- every graphical session exports the same variables, and its programs find
  the services through them
- a component that cannot take its directory from the environment does not fit
  this tree, and is recorded where it is adopted

### 6.4 Service node model

Service model is defined exclusively in §0.7.

### 6.5 Session failure and recovery model

#### Clarification

- dependency ordering is enforced via the s6-rc compiled database
- no runtime dependency recomputation exists

#### Purpose

A system whose session fails remains booted (§6.2.1). This section defines the
path from there back to a working desktop. §23.5 owns how the system as a whole
handles a failure at build, boot, and run time. This section names the failure
classes of the session layer and binds exactly one recovery path to each.

A service that is not running has not thereby failed. Failure is a service that
cannot reach its declared state.

#### Failure classes

| class | recovery |
|---|---|
| F1  session entry point does not start, or exits | supervision restarts it, within its declared restart policy. If the policy is exhausted, the system remains booted and F5 applies |
| F2  session starts but is unusable | the user reaches a text console, by "Console requirement" below, and proceeds as F5 |
| F3  per-user supervision tree failure | restart within the nested tree. The failure is bounded to that user (§6.3) |
| F4  authentication path blocked | reboot. There is no local recovery |
| F5  the generation is unsound | select FALLBACKBOOT at boot. A generation that was never confirmed is returned from without a person (§19.7) |

F1's exhausted case and F2 both end in F5. That is a referral and not a second
path.

- F1: §0.7 defines the session entry point, and §9.1 reports which service
  holds the role. Supervision detects this class. Readiness does not, because
  the display manager declares none (§23.8 C5). A restart brings back the
  process and not necessarily the desktop. Where no usable output returns, the
  class is F2
- F2: the compositor runs and no usable output reaches the user. Only the user
  can detect it, because nothing verifies what the compositor shows (§23.8)
- F3: the bound depends on the isolation rule of §6.3. Where that rule does not
  hold, the class is F4
- F4: a component of the session layer has become a synchronous dependency of
  authentication and does not answer. No login succeeds, including the one
  needed for the repair. A design that permits F4 is NON-CONFORMANT with §6.3
- F5: the service graph is well-formed (§23.6) and the generation produces no
  usable desktop

#### A second session in the same generation

A user may choose among the sessions a generation offers without changing
generation (§3.1). Where the fault belongs to one session, the user logs out
and selects another at the login screen, before taking the path in the table.
No reboot is needed.

- F2 is recovered this way when the other session does not share the faulty
  component. When the login screen itself has failed, the text console is the
  path
- F5 covers only a generation with no usable desktop. One that has a usable
  desktop and another session that is broken is not unsound
- F1, F3, and F4 are not reached. Every session shares the login screen and the
  authentication path, and F3 is bounded to one user

Each edition has one desktop (§2.1), so the other session it offers is the
console session. That gives the user a terminal and not a desktop.

The user must change the selection by hand. The display manager records the
session when authentication succeeds, not when the session proves usable, so
after a failure the login screen preselects the session that failed.

#### Console requirement (hard)

[6.5-4] At least one text console login MUST be reachable and visible without
any component of the graphical session layer. It MUST NOT depend on the display
manager, the compositor, the seat manager, or the per-user tree. F2 and F5 both
need a shell, and a recovery model whose only entry point is the component that
failed is not one. §18.10 decides whether the console asks for a password.

A getty that runs on a console nobody can see does not satisfy this. The
service graph can guarantee only that the getty exists. The graphics driver
and the kernel's framebuffer console decide whether the picture returns after
the compositor exits.

[6.5-5] A generation MUST NOT be deployed to hardware until this has been
verified on that hardware, by stopping the display manager and reading a prompt
on the console.

Not met ([6.5-4], [6.5-5]): this has not been verified on hardware.

**Rules for the text console:**

- [6.5-14] its font MUST have the letters of the chosen language, as far as a
  font for the console has them, and a size that can be read on this screen. A
  person MUST be able to choose a larger one. The kernel's own font lacks
  letters of French, Polish, Russian, and many other languages
- [6.5-16] a person MUST be able to choose colors with high contrast for it,
  and the choice MUST hold after a restart
- [6.5-11] where that font or the keyboard layout cannot be loaded, the console
  MUST keep the one that it had and stay usable
- [6.5-12] the definition MUST be able to name a serial line, for a machine
  without a screen. The boot menu, the kernel's messages, the shell of §16, and
  a login MUST then appear there too
- [6.5-18] where no font for the console has the letters of the chosen
  language, as with Chinese or Arabic, the console MUST show its messages in
  English and MUST say why. It holds 512 characters at most and does not join
  letters
- [6.5-19] where a password is typed, on the console, at the login screen, and
  when a disk is unlocked, the screen MUST show which keyboard layout is in
  force

- [6.5-15] before anyone logs in, the console MUST say which system and
  generation this is, and which commands show what failed, go back to the
  previous generation, and restart the machine. Most people see it only when
  something is broken

Not met ([6.5-11], [6.5-12], [6.5-14] to [6.5-16], [6.5-19]): every
edition loads one font with the Latin, Greek, and Cyrillic letters, and twice
as large where the dots of the screen are small. A person can choose neither
the size nor the colors. What the console does when the font cannot be loaded
has not been tried. The console shows a prompt and nothing else. A serial line
is not a setting. The kernel's messages always go to the first one, and the
boot menu never does.

#### A part of the desktop that crashes

**Rule:**

[6.5-13] A panel, a file manager, or another part of the desktop that crashes
MUST be started again, and everything else goes on. What runs inside such a
part, as an extension of the panel can, ends and starts with it. The compositor
is the exception: the session ends with it.

**Rule:**

- [6.5-17] where a part of the desktop ends again and again because of an
  extension that a person added, it MUST be started without that extension, and
  the person MUST be told which one it is. An extension that a person added is
  not updated with the system, and can stop fitting.

Not met ([6.5-13], [6.5-17]): nobody has tested it on either desktop.

#### What the user sees

No journal exists. The evidence at recovery time is:

1. the failed service's own log (§3.8), if the service writes to its standard
    output. A daemon that writes its own file leaves this log empty, and that
    is common
2. the daemon's own file, if it has one, in a format that the daemon chooses
3. process state: what is running, on which virtual terminal, with which
    arguments
4. the logs of (1) merged in time order, which the uniform timestamp of §3.8
    makes possible

**Rules:**

- [6.5-3] the format of a daemon's own file MUST NOT be assumed to merge with
  other logs
- [6.5-6] the recovery model MUST NOT assume that a service's own log explains
  its failure. The cause can be visible in process state alone
- [6.5-7] for the login screen's service, every service of the compiled graph
  that it depends on, and the login screen's compositor and greeter, the
  generation MUST record where the output ends up. It MUST record the sink
  reached and not the mechanism used
- [6.5-8] a recorded sink MUST be an absolute path outside world-writable
  space. There a local user can create the file first, and then controls the
  record that the recovery depends on
- [6.5-9] the sink of a system service, and of the login screen, MUST be
  outside every user's home directory. A session runs as its user, and its own
  log belongs in that user's home

Not met ([6.5-7] to [6.5-9]): the generation records a kind of destination for
some services, and no path. A session whose home cannot be written logs to a
file in `/tmp` under a random name, which nobody can create first and no record
names.

The compositor and the greeter are named because they are children of the
display manager, with no logger of their own. A parent that captures a child's
output sends it wherever the parent logs, and a fallback may choose that place
at run time. No declaration shows it. "Its parent captures it" does not name a
file to read.

#### Recovery boundary (hard)

[6.5-1] Recovery MUST NOT use an action that is not permitted at any other
time. These are permitted:

- supervision restarts a service within its declared policy (§0.7)
- an operator starts, stops, or restarts a service (§9)
- an operator activates a built generation (§0.6, §0.8)
- a user logs out and selects another session
- a different generation is selected at boot (§5.1)

[6.5-2] To recover a system, a configuration file MUST NOT be edited, a package
MUST NOT be installed, and a service directory MUST NOT be written to. That
produces a running system that corresponds to no generation, for which
§0.3 defines no identity. Diagnosis is unrestricted; repair is not.

#### Not adopted

- a temporary overlay on the system tree that disappears at reboot. Until then
  the running system corresponds to no generation, and §0.8 has no such state
- a shell whose changes are captured as a new bootable state. This would fit
  §0.8, where a mutation is a new generation, but a generation is produced by
  evaluation and nothing turns an edited filesystem into one. An operation that
  did would reopen this

### 6.6 State model

- service graph is immutable per generation, per §0.8
- runtime state is NON-AUTHORITATIVE, per §0.3. It may not be used to determine
  what the system is, only what it is currently doing
- system health is diagnostic only

Runtime state may outlive a process or a boot. Logs are kept, and the
supervisor's record of a service's deaths is what the restart policy of §0.7 is
evaluated against. Neither has authority over what the system is.

**Rule:**

- [6.6-1] a desktop that remembers a session, such as the windows to open again
  at the next login, MUST let a person see where that is kept, erase it, and
  turn it off
- [6.6-2] where such a desktop could not open a program again, it MUST say
  which one after the login

Not met ([6.6-1], [6.6-2]): a person can turn this off, and neither desktop
shows where it is kept or says what it could not open.

### 6.7 Design goal

Replace init systems with:
"runtime execution of service graphs resolved entirely at build time"

The order of execution is determined, and its timing is not. A supervised
service that fails and is restarted is the design working.

## 7. Gaming + streaming stack

STATUS: REQUIRED

### 7.1 Components

- Steam, which installs and updates Proton in the user's own files. A person
  who wants Proton-GE adds it there
- GameMode
- MangoHud
- OBS Studio (NVENC enabled)

**Rule:**

[7.1-4] a component that this section lists MUST do what the list says it does
on the edition that carries it. Where an edition cannot provide what the list
names, its release notes MUST say which, and why

Not met ([7.1-4]): no edition enables the NVIDIA driver, which NVENC needs
(§3.6).

#### Activation dependency

GameMode is started by the session bus and not by supervision. It runs as the
person who is logged in, so §6.2.3 does not cover it. To change the processor
governor it runs a helper as root through `pkexec`.

Not met ([7.1-4]): GameMode does not change the governor, because `pkexec`
cannot become root on this system (§18.6).

**Rule:**

[7.1-1] A component listed here that is activated rather than supervised MUST
be identified as such. Supervision does not report a component that it does not
start.

#### Screen capture dependency

On Wayland, OBS Studio captures the screen through the ScreenCast interface of
the desktop portal. That takes two parts: the portal frontend, which programs
call, and a portal backend that implements ScreenCast for the desktop in use.
The session bus starts both, and no service supervises them.

**Rule:**

[7.1-2] Every desktop edition MUST install both. A portal backend can arrive as
another package's dependency while nothing brings the frontend. That state
reports no error. KDE's own capture interface is no substitute, because it does
not exist outside Plasma. Where several portal backends are installed, the
edition's portal configuration MUST name the one that serves ScreenCast.
Without that, capture fails and does not say why.

Not met ([7.1-2]): no screen capture has been verified on either desktop.

#### While a game or a film fills the screen

**Rule:**

- [7.1-3] notices that are not urgent MUST wait until it no longer fills the
  screen, and MUST be shown then

Not met ([7.1-3]): it has not been tested on either desktop.

### 7.2 Design requirement

- Flatpak is excluded from the latency-critical path unless the person who runs
  the machine chooses otherwise

#### Recommendation

[7.2-1] Latency-critical applications SHOULD prefer Nix-native builds. Flatpak
is not guaranteed to meet latency or driver tight-coupling requirements.

### 7.3 Playing together on one network

STATUS: DEFERRED

A person picks a game and starts it for everybody in the house. The others
join. Nobody needs an account, and no company stands in between.

**Rules:**

- [7.3-1] where a game has a server program, it MUST be a LATENT service (§0.7)
  that comes with the package of the game, with an account of its own and
  without privileges. Starting it is then an ordinary action of §9
- [7.3-2] while others can join, a game MUST be reachable from the local
  network and from no other, and it MUST NOT be reachable any more when the
  game or its server has stopped. The system MUST NOT ask a router to open a
  port by itself
- [7.3-3] the desktop MUST show the address that the others need, and how to
  join
- [7.3-4] a game that the store recommends for this MUST have been played by
  two machines on a network without the internet and without an account
- [7.3-5] where the game of the host is the server, as in most games that are
  played at home, [7.3-2] and [7.3-3] MUST hold for the program that the host
  started, for as long as others can join. It needs no service
- [7.3-6] the desktop MUST have one place where a person picks a game, starts
  it for the others, sees the address, and ends it. A keyboard alone MUST be
  enough to use it, and so MUST one game controller. Where the game tells who
  has joined, that place shows it
- [7.3-7] where a game announces itself on the network, the desktop MUST say so
  before the game is opened for others

Not met ([7.3-1] to [7.3-7]): the only game software is Steam's client, which
has
no server program, and no surface on the desktop says that a game has announced
itself. A firewall command exists, `saxum-network`, but no service starts it,
so
nothing would report what a game opened.

### 7.4 Television, films, and recordings

STATUS: DEFERRED

A machine beside a television is used from a couch. The living room collection
of the store (§22.7) turns an ordinary desktop edition into that. It is no
edition of its own.

#### In front of the television

**Rules:**

- [7.4-1] everything that the collection offers MUST be usable with arrows, one
  key to choose, and one to go back. Nearly every remote control has these
- [7.4-2] a person whose remote control is lost or empty MUST be able to go on
  with a keyboard, or with a telephone on the same network that was paired by a
  number on the screen
- [7.4-3] live television MUST work without the internet, also when no list of
  programs can be loaded
- [7.4-4] the user guide MUST say, with the date on which it was checked, which
  film services show how good a picture on Linux, and which broadcasts are
  encrypted so that no computer can show them. A person needs to know that
  before buying a receiver

#### Recordings

**Rules:**

- [7.4-5] a power cut MUST NOT cost more than the last ten seconds of a
  recording. The rest MUST play
- [7.4-6] a recording MUST stop before the space that is declared as a reserve
  is used up. It MUST NOT delete another recording to make room, unless a
  person allowed that for the other one
- [7.4-7] a recording that did not begin or that stopped early MUST say why, in
  the place where the person looks for it: the disk, the receiver, the signal,
  or two programs at one time
- [7.4-8] a recording MUST play in an ordinary player, without the program that
  made it. A text file beside it MUST say the station, the region, the time
  with its zone, and the device. It MUST also say that recording something
  gives no right to pass it on

Not met ([7.4-1] to [7.4-8]): there is no such collection.

### 7.5 Radio and official warnings

STATUS: DEFERRED

#### Receiving and transmitting

A receiver for a few dollars turns a computer into a radio for many kinds of
signal. §25.3 says who may open one.

**Rules:**

- [7.5-1] a radio that can transmit on a frequency that a person or a program
  chooses MUST have its transmitter off after each start of the machine. A
  person turns it on, and the desktop MUST show the frequency and the device
  for as long as it is on. Wi-Fi, Bluetooth, and a modem for mobile networks
  are not meant
- [7.5-2] the user guide MUST say that transmitting needs a license in most
  countries, and where to ask

#### Warnings

An *official warning* is a message from a public authority about a danger. It
arrives over the internet in the Common Alerting Protocol, or over the air. The
weather radio of the United States, for example, sends a code before each
warning, and a program can read it without the internet.

**Rules:**

- [7.5-3] a warning MUST come from a source that the authority itself names. A
  social network is no such source
- [7.5-4] each warning MUST show who sent it, for which area, when, until when,
  and whether it is a test. One that has ended MUST NOT be shown as current,
  and one that was shown MUST NOT appear again unless it has changed
- [7.5-5] a warning for the area that the person chose, if it is no test, MUST
  be sent with the highest urgency that the desktop's interface for notices
  has. It MUST appear over a film or a game, and while notices are held back
  ([2.1-24], [7.1-3]). A test MUST wait
- [7.5-6] where a radio receiver is connected, warnings MUST work without the
  internet
- [7.5-7] the program MUST show when it last heard from each source, and MUST
  say when one has been silent for longer than usual. An empty list would
  otherwise look like safety
- [7.5-8] it MUST be off until a person turns it on and chooses the area. It
  MUST NOT send a place that is more exact than the areas of the authority
- [7.5-9] where it is turned on it MUST say that it does not replace a siren, a
  telephone, or a radio with a battery, since this machine can be off

Not met ([7.5-1] to [7.5-9]): nothing of this is built. The programs that read
the American code, `multimon-ng` and `rtl-sdr`, are in nixpkgs.

## 8. System profiles

STATUS: DEFERRED (The installer page. The declared settings of 8.2 are in use
and are REQUIRED.)

### 8.1 Concept

A *preset* is a choice on the installer's software page, also called a profile.
Choosing one checks a set of boxes, and the person can change any of them
before installing. That is all it does. Nothing boots into a profile, nothing
switches between profiles, and an installed system does not record which one
was chosen.

After the installation the software is part of the system definition like
everything else in it. A person changes it later in the store (§22.7) or on the
"System features" page (§9), and the change is a new generation (§0.8).

### 8.2 Standard Profiles

| preset | what it checks |
|---|---|
| Gaming | Steam, and the tools of §7 |
| Developer | compilers, editors, and container tools |
| Creative | recording, streaming, audio, and image software |
| Balanced | nothing beyond the edition itself. This is the default |

**Rules:**

- [8.2-1] an edition MUST be complete without any preset. It includes the
  desktop, a browser, and the everyday programs
- [8.2-2] presets MAY be combined, because each only checks boxes
- [8.2-3] a preset MUST NOT change how the system starts, how it is secured, or
  which hardware it supports. §18.10 owns security, and the hardware present
  decides the driver (§3.6)
- [8.2-4] a separate image for each audience MUST NOT be made. One computer is
  often used for games, development, and audio work at once
- [8.2-9] a preset MUST be one of the collections of the store (§22.7), so that
  the installer and the store show the same programs

Not met ([8.2-9], §8.2): the installer has no software page, so no preset
exists
for the store's collections to be shown on. A machine is updated, by
`saxum-update`, which says it knows no place to update from until releases are
published (§19.3). [8.2-1] is met: both editions carry a browser and the
everyday programs without a preset at all.

#### Declared settings

Separately from any preset, a machine's definition declares properties that
change what is built. Each is a tag of the build layer, true or false:

| setting | what it brings |
|---|---|
| has-graphical-session | the login screen, seat daemon, and session tracker |
| has-gpu-display | the drivers for graphics cards, with a display path |
| has-gpu-compute | the same drivers, without one |
| has-realtime-audio | rtkit, which grants the priority (§25.6) |
| has-managed-network | NetworkManager |
| has-remote-shell | sshd |
| is-build-host | who may use the Nix daemon and gain privilege (§18.10) |
| is-virtual-guest | the option that tells the filesystem it is on a solid-state disk, which Btrfs names `ssd` |
| has-concurrent-users | nothing yet (§18.10) |
| has-measured-boot | nothing yet (§18.10) |

**Rules:**

- [8.2-5] a setting MUST name something this system builds, or say that there
  is nothing yet, and something in the build MUST read it
- [8.2-6] a tag that nobody sets MUST be false. A service that exists only
  under a tag is therefore missing wherever the tag was forgotten
- [8.2-7] the build layer accepts an order between tags (`after`) and ignores
  it. A definition MUST NOT rely on that order
- [8.2-8] `is-virtual-guest` MUST NOT be set on real hardware. It corrects for
  a virtual disk that reports itself as a rotating one, and a real disk reports
  its own kind

These settings express what the workload classes of §1 need. An AI server, for
example, declares GPU compute and a remote shell and has no desktop.

Not met ([8.2-5]): of the ten settings the table names, four are not tags at
all, and the build layer records that nothing reads the workload ones yet. The
two GPU axes are read only through the `has-nvidia` they imply, and
`is-build-host` is the one setting a service reads directly.
`has-concurrent-users`
and `has-measured-boot` are recorded as deliberately not declared, which this
rule allows where the setting says there is nothing yet.

### 8.3 Behavior

The installer lays down the system that is on the medium and records the
checked software in the machine declaration (§17.9). The first update builds or
fetches it and adds it as a new generation, which needs a network. The person
sees what each preset checks before agreeing to it, and is told when the
software is ready.

## 9. Control center GUI

STATUS: DEFERRED (The graphical surface only. The terminal surface and §9.1 to
§9.3 are REQUIRED.)

### Purpose

One place to see and manage the system. The control center is a client of the
system's services. It controls nothing by its own authority.

### Surfaces

| surface | where | what it is today |
|---|---|---|
| graphical | the desktop editions | on KDE, a page in System Settings and a panel applet. On XFCE, nothing yet |
| terminal | every edition, and the only one on the server | `saxum-status` to see, `s6-svc` to act |

The terminal surface is a full surface and not a fallback. Every rule in this
section binds both.

A generation describes its own services (§9.1, §9.2) whether or not a program
displays the description.

### Capabilities

- see which generation is running, and which one boots next
- see and control services
- read a service's log (§3.8)
- rebuild the system
- request a rollback (§19.7)
- be warned after the system changed to another generation
- be told that an update exists, what it fixes, and whether it needs a
  restart
- see and change which optional parts of the system are installed, on a page
  "System features" with the same list as the installer's (§8). A change is a
  new generation, and the earlier one stays available
- manage Flatpak applications, see which may not work with the current
  system, and repair them (§3.4.1)
- see what each Flatpak application may do, such as reading files or using
  the camera, and change it. The space that each one takes is shown there
  too

[9-1] A rebuild and a rollback are not service operations. They run the build
and activation programs with the privilege that §18.6 grants to a person. The
message bus MUST NOT be able to cause either.

Not met ([9-7]): neither surface shows the running generation, or the one that
boots next, as a fact; both show the report's fault when the next start would
not bring the running system. The page reads a service's log and the applet
does not, and that difference is recorded nowhere, with neither its reason nor
the condition under which the applet lacks it.

### What a surface may do

- **start, stop, restart a service**: yes, by asking the supervisor
- **reload a service**: yes, if the service declares a reload (§0.7)
- **enable or disable a service, or edit its definition**: no. What starts at
  boot is part of the system's definition. Changing it is a new generation
  (§0.8)
- **activate or delete a generation**: no, not as a running service. A person
  does it, through §18.6

The test is whether an action changes the state of the running system or its
definition. Whether it needs privilege is a separate question.

**Rules for what a surface shows:**

- [9-2] a surface MUST NOT offer an action that will not work. If the action
  does not apply to this service, or this user is not allowed to perform it,
  the control is shown disabled with the reason
- [9-3] that depends on the user as well as on the service, so a surface MUST
  be tested with an account that lacks each permission
- [9-4] a surface MUST NOT offer startup types that do not exist here, such as
  "delayed", "manual" or "triggered"
- [9-5] reload does not pass to dependents and start and stop do. A surface
  MUST NOT present the three as the same kind of action
- [9-6] a surface that cannot show a property of a service MUST say so where
  the property would be. An on/off switch cannot show LATENT, for example
- [9-7] a capability that one surface has and another lacks MUST be recorded
  with the reason and the condition under which it is missing
- [9-8] every surface MUST use the names and the model of the command-line
  tools
- [9-9] a surface MUST NOT stop responding while it reads the state of the
  system
- [9-10] a surface MUST be where a person looks for such a thing. Where a
  user's own desktop arrangement can hide it, the condition MUST be recorded. A
  deployment that needs it for every account MUST deliver it another way
- [9-21] an action that changes the system MUST say beforehand what it will
  change, and MUST leave a record. An action that cannot say it, such as
  "repair everything", MUST NOT be offered

Not met ([9-7]): no surface offers reload.

Not met ([9-6]): both views show "down" for each service that does not run.
They neither show LATENT nor say that they cannot.

### Permission to control a service

The supervisor has three separate permissions for each service: to read its
state, to be told when that changes, and to control it. The first two can be
given to everyone. Control can be given only to an owner or a group.

**Rules:**

- [9-11] each of the three MUST be declared for each service as part of the
  generation
- [9-12] a privileged helper MAY carry out requests instead. The kernel tells
  it who asks, its list of actions is fixed when the system is built (§0.9),
  and the request supplies only arguments
- [9-13] the supervisor keeps permissions in its running state and not in the
  service definition. They are lost when that state is made again, by an
  update, a rollback, or an activation by hand. They MUST therefore be applied
  again as part of every activation
- [9-14] applying them MUST fail loudly for any service it did not reach, and
  MUST report what it changed. "Nothing was wrong" and "something was repaired"
  are different answers
- [9-15] the system MUST be able to report, for each service, whether the
  permission in force is the declared one, reading the same declaration that
  the applying step reads. If it cannot tell, it MUST say that

Not met ([9-11], [9-14]): the applying step takes only the names from the
declaration and uses fixed permissions. It does not report what it changed.

### Conformance

- a surface is verified in a real session: it opens, it stays usable while it
  refreshes, its actions work for a user who may perform them and are refused
  for one who may not, and a person can find it
- [9-16] an action is verified by its effect on the system, not by its return
  value. A surface with an action too destructive to test MUST say which one
- that permissions persist is verified by a live switch that redefines a
  service. A reboot does not test it

### The two kinds of fact

- **static**: properties of the generation. The manifest holds them (§9.1)
- **dynamic**: properties of running processes. The supervisor holds them
  (§9.2)

**Rules:**

- [9-17] the two MUST NOT be mixed, and neither is read from output meant for
  people
- [9-18] for every service of both populations ([9-19]) the system MUST be able
  to say whether it is enabled, whether it runs, whether it is ready, its
  process and since when, what it needs and what needs it, and where its
  definition and its working copy are

[9-19] **The two populations**. "Every service" can mean either, so a statement
MUST say which:

- **the compiled graph**: what the service database defines. Most of it is
  oneshots and bundles, which have no process
- **the supervised set**: what has a supervisor. It includes the init system's
  own services, which no database defines

**Rule:**

[9-20] At least one route MUST list the whole supervised set and mark the
entries that no database defines. Such an entry MUST NOT be left out or given
made-up details.

### 9.1 Service manifest (static)

STATUS: REQUIRED

[9.1-1] Each generation MUST contain a machine-readable description of its own
services, made when the system is built and immutable with it. This is the
*manifest*.

| field | meaning |
|---|---|
| schema_version | the version of this format, once for the manifest |
| name | the service's name in the graph |
| type | `longrun` is supervised, `oneshot` runs once, and `bundle` is a name for several services |
| enablement | its state from §0.7 |
| logger | the service that logs for it, or none |
| readiness | how it signals readiness: by itself, by a check, or not at all. The two fail differently, so they are kept apart |
| reload | which files a reload covers, or none |
| provides | the capabilities it offers (§0.7), or none |
| role | the role it holds (§0.7), or none |
| dependencies | what it needs |
| required_by | what needs it, computed from the line above |
| selected_provider | for a capability, the service that was chosen |

These are part of the contract and are added when something reads them:
`description`, `definition_source`, `live_path`, `optional_dependencies`,
`conflicts_with`, and `generation`.

The names in this section and the next are the ones in the files. C.2 and C.3
show an example of each.

**Rules:**

- [9.1-2] every service in the compiled graph MUST be in the manifest. A
  missing one is a build failure
- [9.1-3] the manifest MUST be made without looking at a running system
- [9.1-4] it MUST be made from the service directories the build produced, and
  not from the definitions they came from. A manifest made from the definitions
  could only repeat what they claim
- [9.1-5] it MAY carry further fields. A client ignores those it does not know

Not met ([9.1-1]): `enablement`, `provides`, and `role` are missing, and §23.8
needs them. A readiness check is not told apart from a service that signals by
itself. The reload actions stand once for the manifest and not with each
service.

Not met ([9.1-2]): s6-rc adds two services of its own to the compiled graph.
The manifest is made from the definitions and lacks both, and no build compares
the two.

### 9.2 Runtime state (dynamic)

STATUS: REQUIRED

| field | meaning |
|---|---|
| supervised | whether anything supervises the service |
| satisfied | whether what depends on it can start (§0.7). For a oneshot this is the only state there is |
| up | whether its process runs |
| ready | whether it signaled readiness |
| pid | its process |
| for_seconds | how long it has been in its current state |
| last_exit | how the previous process ended |
| death_tally | recorded deaths, with the time and cause of each, as far back as the restart policy needs (§0.7); for a service that has no restart policy, as far back as the count and the time that the system declares ([0.7-37]) |
| permanently_failed | whether the supervisor gave up on it |
| faults | what is wrong, for each service and for the system |
| generation | once for the system: the generation it reports to be, and the one that was booted |

**Rules:**

- [9.2-1] `ready` MUST NOT be concluded from `up`. A service that declares no
  readiness reports none, and so does one whose process is not running.
  `false` means a process that runs and has not signaled yet
- [9.2-2] `satisfied` MUST NOT be concluded from `up`, in either direction
- [9.2-3] `up` MUST NOT be reported for a service that is not supervised, such
  as a oneshot. A LATENT service is down on purpose, and MUST be shown as
  LATENT and not as a fault
- [9.2-4] a field that does not apply MUST be reported as not applying. A
  oneshot that finished successfully is not stopped
- [9.2-5] the death of a supervisor MUST NOT be reported as its service being
  down. The repair is different. A program that cannot tell MUST say so
- [9.2-6] `generation` MUST come from the running system. Reading it from the
  manifest would compare the manifest with itself
- [9.2-7] this state MUST NOT be given authority (§0.3)

Not met ([9.2-5], [9.2-11], [9.2-12]): both views show a service whose
supervisor died as "down". They ask on a timer and subscribe to nothing. Their
sign follows the process and not its readiness.

#### Reporting faults

**Rules:**

- [9.2-8] the status report MUST list what is wrong, each fault with a fixed
  code, and its command MUST return failure when there is one
- [9.2-9] a check that could not run, or was not permitted to read something,
  MUST be reported as a fault of its own and never as healthy
- [9.2-17] the status report MUST list each sign that somebody may have changed
  the machine: what was seen, when, and what the person can do. Such signs are
  a file that differs from what was published, a boot file whose signature or
  digest is wrong, a machine that went back by itself, auditing that was
  stopped, and more failed logins than the number and the time that [18.2-7]
  declares. Each MUST be a fact that a rule can check, and not a guess. A
  person who may become root can mark one as explained, and that mark MUST be
  recorded

- [9.2-18] the check for a changed file MUST read the file the way a program is
  started, through the kernel's memory. The flaws that [18.8-7] names change a
  file in memory only, and the disk stays correct

Not met ([9.2-17], [9.2-18]): there is no such list, and no such check.

#### What starts by itself

A generation decides what the system starts. It owns nothing in a person's
home directory, so a program that wants to come back after a restart puts
itself there, under a name that looks harmless.

**Rules:**

- [9.2-19] a person MUST be able to see in one list everything that starts with
  their session: which program, which file asks for it, and whether the
  generation brought it. They MUST be able to turn each entry off
- [9.2-20] the list MUST cover every place that the session reads for this
  purpose, the scripts of the shell and of the desktop included
- [9.2-21] when an entry appears that the generation did not bring, the person
  MUST be told, with the program that it starts

Not met ([9.2-19] to [9.2-21]): each desktop shows its own entries, and nothing
shows all of them or reports a new one.

#### Learning of a change

**Rules:**

- [9.2-10] a control center MUST subscribe to the supervisor's events and MUST
  NOT ask on a timer. Between two questions it shows a service as running that
  has already died, which is when somebody is looking
- [9.2-11] it MUST subscribe before it reads the state. A change between
  reading and subscribing is otherwise lost
- [9.2-12] it MUST react to readiness and not to the start of the process
  (§0.7)

#### What a person is told

**Rule:**

[9.2-13] A fault that is shown to a person MUST say what does not work, the
cause as far as it is known, and what the person can do. It MUST NOT be only a
code.

Not met ([9.2-13]): a fault is shown as a code with a description, and rarely
with what the person can do.

#### A report to give away

**Rules:**

- [9.2-14] one command MUST write a report that a person can attach to a
  request for help: the generation, the hardware, the session, the graphics
  driver, the text console with its font and keyboard layout, the faults, and
  the last lines of the logs that belong to them. What it cannot find out it
  MUST show as unknown
- [9.2-15] it MUST NOT contain a password, a key, or the contents of a person's
  files. The person MUST be able to read it before it goes anywhere
- [9.2-16] a report that was started in a terminal MUST also name that
  terminal, its size, its number of colors, and whether it shows letters
  outside ASCII

Not met ([9.2-14] to [9.2-16]): the command `saxum-report` exists, and a report
made with `doas` belongs to the person. It names the terminal, its colors, and
whether it shows letters outside ASCII. No edition has been built with it.

#### Combining the two

The service's name connects them. The manifest decides which services exist,
and the supervisor what they are doing. A supervised service that is in the
manifest of another generation is a fault.

Not met ([9-18], [9.2-1], [9.2-3], [9.2-4], [9.2-9], [9.2-10]): `saxum-status`
lacks `supervised`, `satisfied`, `last_exit`, `death_tally`, and
`permanently_failed`. It reports `ready` for services that declare no readiness
and `up` for oneshots. It does not say where a service's definition and its
working copy are. A report that could not read the AppArmor profiles does not
count that as a fault. The graphical surfaces ask every few seconds.

### 9.3 What a program may see and do on the desktop

STATUS: REQUIRED, NOT BUILT

A screen reader, a script, a test, and an AI helper need the same two things:
to know what is on the desktop, and to act on it. Today each finds a way of its
own, such as reading a picture of the screen or sending key presses, and nobody
asks the person.

#### One description

**Rules:**

- [9.3-1] one command MUST describe the desktop in a form for programs, with
  the version of that form: the windows and workspaces, the screens and how
  they are arranged, the settings in force, the parts of the desktop that run,
  and the portals that answer. What is under `watch`, the titles and places of
  windows, what they contain, and pictures of them, MUST be left out unless the
  program that reads the description has that permission
- [9.3-2] it MUST read each of these where the desktop itself keeps it, and
  MUST NOT keep a copy. What it cannot read MUST be shown as unknown
- [9.3-3] it MUST be the same command on every desktop edition. What only one
  desktop has MUST be marked as such

#### Permission

| level | what it covers | who allows it |
|---|---|---|
| look | the settings, the screens, the parts that run, and the portals | nobody has to. Every program of the person may |
| watch | the titles and places of windows, what they contain, and pictures of them | the person, once for each program |
| act | moving or closing a window, changing the workspace, changing a setting | the person, once for each program |

A rebuild and a rollback are in no level ([9-1]).

**Rules:**

- [9.3-4] a permission MUST name the program that has it. All of them MUST be
  shown in one place, where the person can take each one back
- [9.3-5] one level MUST NOT include another. The permission to act does not
  bring the one to watch. A program can be given both
- [9.3-6] what a program asks for MUST be an action that the desktop itself
  offers, and MUST pass the same checks
- [9.3-7] each action MUST leave a record that the person can read: which
  program, what it did, and when
- [9.3-8] where a program is not confined (§18.4), it can go around all this.
  The place that shows the permissions MUST say so
- [9.3-9] a question that gives a right, such as the one for a password, a
  permission, or a device that can read the memory ([18.2-22]), MUST be asked
  in a window that no other program can cover, move, or answer
- [9.3-10] pictures under `watch` MUST come through the portal ([18.2-18]).
  What a program shows that the person has marked ([18.2-19]) MUST NOT be given
  to `watch`, except to the screen reader that the person turned on, and to a
  sealed assistant (below) that the person allowed to see it

#### Help from somebody who is elsewhere

**Rule:**

- [9.3-17] a program that lets somebody on another machine see or use the
  desktop MUST ask the person who sits at it, each time. While it lasts, the
  desktop MUST show who is connected, and the person MUST be able to end it
  with one action. For a machine where nobody sits, the operator MUST be able
  to allow it in the definition

#### An assistant that cannot tell anybody

An assistant that computes on this machine, sends nothing, and keeps nothing is
no danger to what it sees. Nobody has to take its word for that, because the
system can hold it to it. Such an assistant is *sealed*.

**Rules:**

- [9.3-11] a person MUST be able to start an assistant sealed. It and the model
  that computes for it (§3.6) then have no network, and MUST reach other
  programs only through this interface
- [9.3-12] when a sealed assistant ends, everything that it wrote MUST be gone,
  and what it saw MUST NOT reach the swap space or a record of a crash. An
  assistant MAY remember what the person tells it to through an action of the
  desktop's own, and the desktop keeps each such note. The desktop itself, and
  not the assistant, MUST show each such note and ask before it is kept,
  because an order can also stand in a text on the screen ([9.3-15]). The
  person MUST be able to read and erase every note
- [9.3-13] a sealed assistant MAY be allowed to see all windows, the marked
  ones ([18.2-19]) included. The person decides that once
- [9.3-14] the desktop MUST show whether an assistant is sealed, and MUST know
  it from the system and not from the assistant
- [9.3-15] text on the screen can come from a stranger and can be written to
  give an assistant orders. Before a sealed assistant hands text or a file to
  another program, the person MUST see it and agree. The other program may have
  a network, and the text or the file may carry an order. The same holds before
  it changes a setting, because a setting stays, and every program may read it
- [9.3-16] the seal MUST be tested from the inside, by a program that tries to
  reach the network, to leave a file behind, and to leave text in a setting
  unasked. The same program outside the seal MUST succeed

Not met ([9.3-1] to [9.3-17]): each desktop has parts of the interface, and
none has all of it. Nothing can seal an assistant.

## 10. Update and rollback model

STATUS: REQUIRED

### Core principle

An update does not modify the running system. It builds a new immutable
generation, which is then activated (§0.8). Each update produces a complete,
independent version of the system.

| what | where it is defined |
|---|---|
| the update pipeline | §19.3 |
| the order of the application sources | §22.4 |
| writing the boot selection | §19.7 |
| rollback | §19.7 |

This section defines one thing: how Flatpak applications are brought back into
step with a system that changed underneath them.

### Flatpak reconciliation

Flatpak state is not part of a generation and is not rolled back (§0.12). An
application can therefore meet a system it was not installed on.

**Rules:**

- [10-1] reconciliation MUST happen after a system update, after a rollback,
  and after a change of driver, the graphics driver above all
- [10-2] the system MUST tell the person that it is due, by a notification from
  the control center (§9) and by a warning on the command line
- [10-3] a part of an earlier system MUST NOT be rebuilt to satisfy an
  application

### What it does

- `flatpak repair`
- `flatpak update`
- brings the runtimes back into step with the system, the graphics driver's
  included

If it is not done, applications may break and the system remains valid.

A Flatpak runtime is expected to work with a newer system. Nothing promises
that it works with an older one, which is what a rollback gives it.

Not met ([10-1], [10-2]): Flatpak is not installed on any edition, and nothing
gives either warning.

## 11. Adoption strategy

STATUS: VISION (Not a build artifact.)

### 11.1 Target Users

The audience is not narrowed. The system is for every deployment it can serve,
from one person's computer to a managed fleet, and §1 names the classes.

Among people at a desktop, it is aimed first at:

- Linux gamers
- streamers
- developers of graphics, games, and tools
- advanced desktop users

This is a selection from §1 and excludes nobody. An AI server and an
enterprise deployment have no such person in front of them.

**Rule:**

[11.1-1] Where a rule depends on the audience, it MUST serve the strictest case
and not the most common one. On a personal computer, a user who overrides a
default MUST win. In a managed deployment the operator is not the user, and a
value or a control MUST reach every account. §24.5 separates a default from a
policy for this reason, and §9 requires a surface to be where every account can
find it.

The same audience makes verified boot a requirement and not an option (§18.10,
§25.11).

### 11.2 User Experience Goal

- install once
- select software while installing (§8)
- change that selection later just as easily (§9, §22.7)
- need no knowledge of the system

§17 defines the installation, §19 the updates, and §22.2 what a person coming
from another system should find. A successful build does not show that a
desktop appears (§23.6), so this goal is reached only when §14 is.

### 11.3 Key Value Propositions

| proposition | what stands behind it |
|---|---|
| never break system updates | §19.6 and §19.7 |
| same environment as developers | the same inputs give the same system (§1.1) |
| high software availability | the sources of §22.4 |
| gaming-ready out of the box | §7, and the gaming criterion of §14 |

These describe the system to a person who might choose it. They are not
requirements. The sections they point at are.

### 11.4 Adoption influence strategy

§2.1.1 names the systems that influenced the design. A user should get the
simplicity of Alpine, the clarity of Artix, and the reproducibility of Guix,
without having to know any of them.

#### Who else does this

- **systemd-free**: many distributions, among them Artix, Devuan, Void, Alpine,
  Obarun, and Chimera. None of them is declarative over the whole system
- **declarative over the whole system**: NixOS, Guix, and SixOS. NixOS's
  modules are built on systemd (§3.2.2)

This system is not the only one that is both. Guix is declarative and
reproducible, rolls back by generation, and is supervised by the GNU Shepherd.
SixOS is both as well, and is the layer this system is built with.

#### What is different here

1. SCOPE. Guix ships a distribution "consisting entirely of free software",
   on the Linux-Libre kernel. The proprietary graphics driver, the firmware
   that current hardware needs, and commercial games are outside it. The
   third-party channel that carries them asks not to be promoted on Guix's
   official channels. The classes of §1 need exactly those components. This
   is a difference of policy and not of technique, and it is the largest
2. SUPERVISOR. This system takes s6 and s6-rc as they are and uses their own
   mechanisms. The cost is that the service database is static: a service
   that the message bus can start must be declared when the system is built
   (§2.1)
3. A DISTRIBUTION. SixOS is a build layer. It has no desktop environment, no
   editions, and no installer
4. THE DESKTOP. KDE Plasma 6 on Wayland runs with no owner for the bus name
   `org.freedesktop.login1` (§25.4)

The first three are matters of scope and packaging and not inventions.

#### Composition

s6 is a set of small programs that each do one job, and this system usually
takes an existing one instead of writing its own. It departs from that
tradition in one place: the control center brings services, generations,
packages, and logs together in one program. It uses the names and the model of
the command-line tools (§9), so that it presents those tools and does not
become a second system.

**Rule:**

[11.4-1] A program MUST NOT learn a fact by reading output meant for people
(§9). An interface for people and an interface for programs are two interfaces.
Appendix B records the case against this.

Not met ([11.4-1]): `saxum-update` searches the English messages of Nix in
three places, and the status report takes the output of `s6-svperms` apart.

## 12. Hard system constraints

STATUS: REQUIRED

This section adds no constraint of its own. The system authority hierarchy is
defined exclusively in §0.6.

## 13. Risks and limitations

STATUS: REQUIRED

### 13.1 Technical Risks

- instability of the NVIDIA driver
- the complexity of the build
- external packages move. A watcher reports movement in every upstream project
  this system depends on or intends to contribute to

Converting AUR packages is not a risk to this system, because nothing here
depends on it (§4).

### 13.2 Architectural Risks

- the design behind the desktop is more complicated than it has to be
- the build layer is a pinned revision of SixOS with patches of this project
  over it (§3.2). Upstream moves on, and what was true of the pinned revision
  has to be established again at each update
- the session tracker has no substitute. §25.4 rules out elogind, and `seatd`
  does not track sessions
- an upstream program can have exactly the mechanism this system needs and
  accept only one partner for it. The message bus's launcher hands a start
  request to systemd and to nothing else (§6.2.3)
- a program's documentation can leave out what its source does. A design that
  rests on the documentation alone can be wrong

### 13.3 Adoption Risks

- the system looks complicated if its surfaces show its internals. §9 and
  §17.8 limit what they show
- people doubt that it will be maintained for long

## 14. Success criteria

STATUS: REQUIRED

### Every edition

| criterion | how a person checks it |
|---|---|
| reproducible build | one revision, evaluated on two machines, names the same store paths (§1.1) |
| installation | the published medium installs onto an empty disk under UEFI and under BIOS, and the disk starts by itself |
| first login | the person logs in with the account made while installing, in the language and with the keyboard layout chosen there |
| network | a wired network connects by itself, over IPv4 and over IPv6 |
| update | an update from the previous release reaches a login |
| documentation | a person who was not involved follows the user guide from the empty disk to the first update, and it is right at every step |
| return | FALLBACKBOOT, selected at boot, reaches a login. An update that cannot reach one is returned from as §19.7 says |

### A desktop edition also

| criterion | how a person checks it |
|---|---|
| everyday use | a browser, a file manager, and a text editor work, a USB stick can be read, a page is printed to a file, sound is heard, and a Wi-Fi network is joined |
| sleep | the machine sleeps and wakes with the desktop intact and locked |
| accessibility | a screen reader can be turned on at the login screen, and the desktop can be used with the keyboard alone |
| gaming | on a machine with an NVIDIA card, a game started from the desktop is played for an hour and quit, and the desktop is still usable. After the logout no process of the session remains (§25.4) |
| streaming | OBS Studio records and streams the screen for an hour with hardware encoding (§7), and the recording plays back complete, although the network was cut for a minute in the middle. The sound of the game and the microphone can be set apart |

**Rules:**

- [14-1] a release MUST NOT be published while a criterion fails or was not
  tested. An exception MUST name the criterion, the reason, who allowed it, and
  when it ends, and MUST be in the release notes
- [14-29] an exception MUST NOT cover a failure that loses a person's data,
  that keeps a supported machine from starting or from going back, or that
  makes a protection weaker than in the release before. That a machine is old
  is no reason for one
- [14-2] these figures MUST be measured for each release, on a named machine
  and by a stated method: the time from power-on to the login screen, the time
  an update takes to become active, and the share of late frames in a named
  game. A release that is worse than the one before MUST say so
- [14-11] these figures MUST be measured in the same way: the time from the
  login to a usable desktop, the memory in use then, how often an idle machine
  wakes its processor, how many services always run, and the space an edition
  takes on the disk
- [14-12] so MUST these: the time from a failed start of a new generation to a
  working login, and the numbers of services that run as root and of those that
  accept connections from a network
- [14-13] each figure MUST be measured several times and published with its
  spread, and every single measurement MUST be kept. A figure that is worse
  than the one for the release before by more than that spread MUST be
  explained in the release notes
- [14-14] a criterion about hardware MUST be tested on hardware of that kind. A
  virtual machine does not count for it
- [14-15] the results MUST be published with the release: what was tested, on
  which generation and machine, when, and whether it passed, failed, or was not
  tested. They MUST also say what these tests do not show
- [14-25] the checks of a release MUST be a published list with a version, and
  the number of a check MUST NOT change. Two releases can then be compared
- [14-26] where a check is about a protection, the record MUST have its result
  with the protection on and with it off ([18.1-1]). A check that nobody has
  seen fail MUST be marked as unproven
- [14-27] the record MUST name the generation, the revision it was built from,
  the board with the version of its firmware, and the corrections that the
  processor runs ([20.4-5])
- [14-30] the project MUST publish a list of the machines on which the system
  was tried: the model, the version of its firmware, and the release. For the
  start, Secure Boot, the security chip, graphics, network, sound, and sleep it
  says whether each worked, failed, or was not tried. The reports of [9.2-14]
  and [18.10-30] name the machine and its firmware, so that others can add
  theirs. What worked, a person adds
- [14-28] the record MUST be signed with the key that signs releases. The
  machine that was tested MUST NOT hold that key
- [14-16] every criterion MUST also be tested on a machine with the least
  memory and storage that the edition states ([17.7-2]). Where one fails there
  and passes with more memory or storage, the stated number is wrong
- [14-17] on a desktop edition the time from a key press or a click to the
  first picture that shows its effect MUST be measured in the same way: for the
  menu, a new terminal window, and a change of workspace
- [14-18] speed MUST be compared with work that stays the same from release to
  release: the start of the system, a page in the browser, compiling the
  kernel, a named game, and a named model that runs on the machine
- [14-31] the longest time that a program which plays sound waits for the
  processor while all of them are busy MUST be measured in the same way
- [14-33] it MUST also be measured with a program that records sixteen tracks
  in blocks of 256 samples. Playing hides a delay that a musician hears
- [14-34] a published comparison of models MUST name the runtime and its
  version, the form in which the numbers of the model are stored, the hardware,
  the memory that the model had, and whether something else used the card
  meanwhile
- [14-19] an edition MUST NOT contain files that only a compiler needs, such as
  static libraries. An exception MUST be listed with its reason. The ten
  largest packages MUST be published with the size of the edition
- [14-20] after the first release has been measured, and before the second is
  published, a limit MUST be set for each figure of [14-2] and [14-11]. A
  release beyond a limit fails a criterion

§23.8 defines what is observably true of every generation that booted.
These criteria come on top of that.

Not met ([14-1], [14-9]): the program that tests a release knows none of these
criteria and has no place for an exception. The one that signs a release does
not ask whether that test passed, and accepts a release without notes.

### A test that looks at the screen

A desktop can run, report that it is ready, and show nothing (§23.8).

**Rules:**

- [14-21] such a test MUST first ask the desktop (§9.3) and the interface for
  screen readers, and only then look at a picture. The result MUST say which of
  them answered
- [14-22] a picture counts only when it is known to be new. It MUST show
  something that the test has just changed, or a clock with the present time
- [14-23] an old picture, no picture, and an uncertain answer MUST be reported
  as "not tested" and never as passed
- [14-24] where a model looks at the picture, it MUST be asked one narrow
  question at a time, such as whether the panel can be seen. It MUST have been
  tried on pictures of a broken desktop of the same edition
- [14-32] for a named list of screens, such as the login, the empty desktop,
  the open menu, and the settings, the pictures of a release MUST be compared
  with those of the release before. Each difference that a person can see MUST
  be recorded as wanted or as a fault. A program can find the differences, and
  a person decides

### Documentation that ships with the system

| document | for | where |
|---|---|---|
| user guide | a person at the machine | opened from the menu, the login screen's help, and the text console. It needs no network |
| manual page | a person at a shell | `man` |
| release notes | a person who updates | the update notice, before anything changes |

### The user guide

It has these chapters, in this order:

 1. before installing: what the machine needs, and what will be erased
 2. installing
 3. the first hour: the network, the language, a printer, sound
 4. adding and removing software
 5. updating, and going back
 6. a person's files: where they are, saving copies, getting one back
 7. sharing the machine with other people
 8. keeping it safe: passwords, encryption, what the project fixes and when
 9. when something does not work, starting with a machine that does not
    start. After a break-in: start from a live medium that was checked, copy
    the documents and no programs, install again, and change every password
    and key that was on the machine
10. for administrators: the machine's file, servers, many machines, and why a
    machine that can hurt somebody, such as a printer that melts plastic,
    needs a protection of its own beside this computer

### A manual page

It has these parts, in this order, without those that do not apply:

- **NAME**: the name, and what it is for in one line
- **SYNOPSIS**: how it is called
- **DESCRIPTION**: what it does, then each option
- **FILES**: what it reads and writes
- **EXIT STATUS**: each value it returns, with its meaning
- **EXAMPLES**: at least one
- **DIAGNOSTICS**: what it says when something is wrong, and what to do then
- **SEE ALSO**: related pages, and the section of this document

**Rules:**

- [14-3] every edition MUST carry the user guide with every chapter that
  applies to it
- [14-4] every command, service, and settings file that this project adds MUST
  have a manual page
- [14-5] the build of an edition MUST fail when one of them has no page, or
  when a page names an option or a file that does not exist. Without that check
  a page is written last, or never
- [14-6] the programs of others MUST keep the pages that their authors wrote
- [14-7] an example MUST have been run as shown, on the release it ships with
- [14-8] a chapter that tells a person to do something MUST say what they see
  when it worked, and what to do when it did not
- [14-9] every release MUST have notes: what changed, what a person has to do,
  what is known not to work, and which flaws are fixed and which are not
  (§18.5)
- [14-10] a change that a person can notice MUST NOT be called finished before
  its page and the guide describe it
- [14-35] the user guide MUST NOT call any part of this system an emergency
  stop. Where a machine can hurt somebody, it MUST say that the stop is a
  switch outside the computer, and how to try it while the computer is off
- [14-36] a page that compares Saxum Linux with other systems MUST take what it
  says about Saxum Linux from the rules of this document and their "Not met".
  Each statement about another system MUST have its source and the date on
  which it was read. The page MUST say how many people maintain Saxum Linux,
  and what remains if they stop
- [14-37] the public source MUST come with instructions by which a person who
  has only them, and what they name, can build an image of each edition on
  another Linux distribution. They MUST say what has to be installed and set
  beforehand, how much memory and disk space it takes, and how long it took on
  which machine
- [14-38] before each release, these instructions MUST have been followed word
  for word with an empty Nix store, and without any file, key, or cache of the
  project that they do not name. Whatever had to be guessed MUST be added to
  them
- [14-39] the build MUST NOT need a source that only the project can reach.
  Where a build cannot succeed or is not worth starting, the page where people
  find the source MUST say so, and what it waits for

Not met ([14-2], [14-3], [14-5], [14-11] to [14-28], [14-30] to [14-39]): no
figure is measured, and there is no list of checks and no signed record. A
test cannot ask the desktop yet (§9.3). Gaming and streaming cannot be tested
yet, because no edition has the NVIDIA driver. The other classes of §1 have no
criterion of their own. The user guide has all its chapters, and nobody has
followed it on an installed system. The commands of this project have manual
pages; the build checks their form and that each has one, and a script checks
that a page and its command agree on options, which the build does not run.
The services and the settings files have pages as well, 96 in all and checked
the same way, so [14-4] is checked in part: nothing enumerates the services of
an edition to find one without a page. The instructions for building are
written, nobody has followed them with an empty store, and the source is not
public.

Not met ([14-6]): the programs of CUPS and three programs of binutils are
installed without their pages.

Not met ([14-8]): the chapters about the password and about adding software now
say both what a person sees and what to do when it did not. The ones about the
network, the printer, the sound and the browser say what a person sees and not
what to do when it does not appear.

## 15. State model

STATUS: REQUIRED

Where each kind of state is defined:

| state | section |
|---|---|
| generations, and the references to them | §0.3, §0.4 |
| what keeps a generation from being removed | §19.8 |
| services | §0.7, and §9.2 at runtime |
| how long each kind of stored data lives | §27.2 |
| the root filesystem and its layout | §27.9, and §24.2 for Btrfs |
| checkpoints, and what a snapshot includes | §27.8, §24.5 |
| Flatpak, which none of these cover | §0.12 |
| a machine's own values and its identity | §17.9, §24.7.1 |

### A generation is not a snapshot

A Nix generation is not a filesystem snapshot. The two operate independently
and can be correlated.

## 16. Boot failure model

STATUS: REQUIRED

### Failure handling

| what fails | what happens, and what a person does |
|---|---|
| the kernel stops with an error | the machine restarts by itself. It returns to FALLBACKBOOT while the generation is on trial, and after three failures if the initramfs had started. Otherwise it restarts again and again until a person selects FALLBACKBOOT in the boot menu (§19.7) |
| the kernel hangs before the initramfs runs | switch the machine off and on. It returns to FALLBACKBOOT while the generation is on trial. Otherwise select that in the boot menu (§19.7) |
| it hangs later | a watchdog restarts the machine, where there is one ([19.7-25]). It returns to FALLBACKBOOT |
| the initramfs finds no root filesystem, or not the generation in it | a root shell opens. Restarting returns to FALLBACKBOOT |
| no service starts | a root shell is open on the text console, by the early getty below |
| services run, and no way to log in is offered | the next start is FALLBACKBOOT (§19.7) |
| a way to log in is offered and refuses everybody | nothing returns by itself. A person chooses FALLBACKBOOT in the boot menu |
| the desktop or the login screen | §6.5 |

The return to FALLBACKBOOT without a person is for a generation that was never
CONFIRMED or that keeps failing ([19.7-29]), on a machine whose firmware can
hold a selection for one start, or whose bootloader can ([19.7-36]). In every
other case a person selects the fallback entry in the boot menu (§5.1). Each
entry is a complete system with its own kernel and initramfs, so a broken
kernel in one does not affect the other.

**Rule:**

[16-1] A shell that opens because something failed MUST appear on the screen of
a computer that has one. §18.10 says which deployments refuse such a shell.

Not met ([16-1]): the shell of the initramfs opens on the serial port only.

### The early getty

`s6-linux-init` starts one service of its own at the same moment as the script
that starts all the others. The build layer uses it to open a root shell on the
text console, without a password, at every boot. s6 provides this only when it
is asked for (the `-G` option of `s6-linux-init-maker`), so it is a declaration
of the build and not a property of s6.

It is kept deliberately. When no service starts it is the only local way in,
and it is also the way back after an update that broke the configuration of
`doas`. §18.2 states what it means for security, and §18.10 which deployments
refuse it.

[16-2] The service is supervised and is in no compiled database, so §9.1's
manifest does not list it. The one service that offers root without a password
is therefore the one an audit of the manifest misses. §9 says where it MUST
appear.

## 17. Installer + first boot UX flow

STATUS: REQUIRED, NOT BUILT (The installer works from a medium that was put
together by hand. No published medium exists.)

### Scope

Putting a finished system on a disk, from a live medium, and the first start of
that disk. §5 defines the live medium's own boot.

| path | for whom | what it is |
|---|---|---|
| graphical | a person installing one computer | Calamares, on the medium of a desktop edition |
| text | a person at a computer without graphics, at a serial line, or over the network. The server edition | a program of our own for the terminal |
| unattended | many computers, or nobody in front of one | `saxum-install.sh`, which takes a machine declaration (§17.9) |

All three end in the same program: `saxum-install.sh` lays the system down for
the other two.

**Rules:**

- [17-1] every medium MUST have the text installer. It MUST be able to do what
  the graphical one can: ask the same questions, offer the same ways to use the
  disk ([17.7-19]), refuse the same mistakes, and hand the same machine
  declaration to the same program
- [17-2] the text installer MUST be usable on a text console of 80 by 24
  characters, over a serial line, and with a screen reader

Not met ([17-1], [17-2]): there is no text installer. The server edition has
the unattended path only, and the image of a live medium has never been built
from the system's own definition.

### 17.1 Design goal

```text
start the medium -> answer the installer's pages -> confirm
-> the system is laid down -> restart into it
```

### 17.2 Installation stages

#### Software

- a page offers additional software, with the presets of §8. The installer
  records what was checked. The first update adds it, because §17.7 forbids
  fetching during an installation

#### Storage

- the root filesystem is chosen by what each one declares it can do (§27.3).
  §27.9 names the candidates and what each provides
- the person is offered encryption (§17.7)
- the boot filesystem is §5.1's

**Rules:**

- [17.2-2] the installed system MUST NOT change a partition table by itself.
  Free space can be there on purpose. An image that is made to grow with its
  disk is the exception: it MAY enlarge the partition of the root filesystem
- [17.2-3] a program that changes a disk by itself MUST find that disk from
  what is mounted from it, or by a label. It MUST NOT use the kernel's name for
  it. At the next start that name can belong to another disk
- [17.2-4] a person MUST be able to have a further disk mounted at each start,
  at a place of their choice and without a terminal. When it is absent or
  damaged, the machine MUST start all the same and MUST say which disk is
  missing

Not met ([17.2-4]): neither the declaration nor an edition has a place for such
a disk.

#### System

- the edition was built when the medium was made. The installer copies it
  (§17.7)

#### Bootstrap

- the bootloader is installed for UEFI and for BIOS (§5)
- [17.2-1] the partitions get the labels by which the installed system finds
  them. The labels are an interface between the two and MUST NOT change on one
  side only
- the kernel and the initramfs are copied to the boot filesystem (§5.1)
- both entries of the boot menu start the installed generation, because there
  is no earlier one
- the machine declaration is written to the disk (§17.9)

There is no orchestration engine of this system's own. Calamares runs the
graphical stages.

### 17.3 First boot flow

1. the boot menu starts the installed generation (§5.1)
2. the kernel and the initramfs mount the root filesystem (§5.2)
3. the machine declaration is applied (§17.9)
4. s6 starts the services
5. a desktop edition shows the login screen, and the server edition a text
   console
6. the person logs in with the account made during the installation

### 17.4 First run wizard

The installer asks these questions before it writes the disk, so nothing is
left to ask after the first start:

- language
- keyboard layout
- time zone
- the person's account
- additional software, optional (§8)

**Rules:**

- [17.4-1] they MUST be asked without system-level terminology (§17.8)
- [17.4-2] the chosen language MUST be the language of the text console, the
  login screen, and the desktop. [6.5-18] has the exception for a console
  without its letters
- [17.4-3] the chosen keyboard layout MUST hold in the installer, when a disk
  is unlocked, on the console, at the login screen, and in the desktop. A
  layout that cannot type a password in ASCII is installed second, behind `us`
- [17.4-4] the live medium MUST offer the same aids as the installed desktop: a
  screen reader, magnification, and high contrast (§2.1)

Not met ([17.4-4]): the aids are not tested on the medium. The question about
the software is not asked either.

Not met ([17.4-3]): an unattended installation takes a layout that cannot type
ASCII without adding `us`. No question for a passphrase exists yet when a disk
is unlocked.

### 17.5 Default application state

At the first start the machine has the software of its edition, and whatever
was checked on the software page (§8) after the first update. No preset is
chosen afterward.

### 17.6 Hardware detection model

[17.6-1] The installer MUST determine, about the machine it installs on:

- the graphics processor (NVIDIA, AMD, or Intel)
- the audio hardware
- the network interfaces
- the storage devices
- the processor and the memory

#### What uses it

- the processor and the memory decide whether the installation may go on
  (§17.7)
- the rest is recorded in the machine declaration (§17.9). The generation on
  the medium starts without it, because it carries the early drivers of every
  supported kind of disk (§5). Later generations of this machine use the record

It has no part in deciding whether a session is correct (§6.2.1).

Not met ([17.6-1]): the installer determines the storage devices, the processor
and the memory, and refuses on a processor or a memory size that does not fit.
It determines nothing about the graphics processor, the audio hardware or the
network interfaces.

### 17.7 Installer safety rules

#### Before anything is written

**Rules:**

- [17.7-1] the installer MUST compare the processor with the one that the
  software on the medium was built for (§18.3), and MUST refuse if it does not
  fit, saying why. The program that checks MUST itself run on a processor that
  does not fit
- [17.7-28] on a medium this check MUST come before the first program that was
  built for one kind of processor. The kernel of the medium, and everything
  that runs before the check, MUST run on every 64-bit PC. Otherwise the wrong
  computer shows a black screen in place of the reason
- [17.7-2] each edition MUST state the least memory and storage it needs, and
  the installer MUST refuse a machine that has less
- [17.7-3] the system on the medium MUST be verified, and so MUST the machine
  declaration
- [17.7-4] the installer MUST show which disk it will erase, by maker, model,
  and size, and what is on it now
- [17.7-5] it MUST NOT write to a disk that the person did not select
- [17.7-6] it MUST offer to encrypt everything that holds a person's data, swap
  included, and MUST say what stays unencrypted. On a portable computer it is
  selected in advance. §25.9 owns the encryption
- [17.7-7] an unattended installation MUST be given a machine declaration.
  Without one the installer MUST refuse, because the accounts built into an
  edition have no password (§18.2)

#### During the installation

**Rules:**

- [17.7-8] every path of this section MUST follow the rules below
- [17.7-9] an installer MUST lay down a closure that is already present in the
  environment it is running from, and MUST NOT build or fetch during an install
- [17.7-10] an installation MUST produce a first immutable generation
- [17.7-11] once an installation is committed, the installer MUST NOT modify
  the running system
- [17.7-12] an installer MUST offer cancellation up to an explicit confirmation
  gate, and MUST refuse it once the first destructive action has been taken
- [17.7-13] a failure during an install MUST abandon the install and leave the
  live environment running

#### Why nothing is built or fetched

What was started from the medium and what is installed come from one image. The
image is then the unit of provenance, and what was tested is what is installed.
A fetch would need a source to trust during the install (§18.2). A build would
take an unbounded time and could give a different system. An installer that has
acquired nothing also has nothing to clean up when it fails.

A deployment that installs many machines from one network source reopens this
rule, and the question of trust comes with it. Many machines, or the absence of
an operator, do not reopen it by themselves: a declaration on the medium serves
both and fetches nothing.

#### Why there is a gate

Between the first write and the bootloader the machine has neither its old
contents nor a new system, so an install can be canceled only before the first
write. A refusal to cancel without a gate before it would erase a disk that
nobody agreed to erase. For an unattended install the gate is an explicit
option on the command. A canceled install leaves nothing behind.

Not met ([17.7-1], [17.7-3], [17.7-6], [17.7-8], [17.7-12], [17.7-28]): the
processor check is written and no machine below the level of the medium has
been
put in front of it. The medium's own system is verified before the disk is
touched, by both installers, and only the terminal one verifies the machine
declaration, so the graphical installer divides the disk before it reads it.
The terminal installer can still be interrupted after its first write.
Encryption is not offered.

#### Ways to use the disk

**Rules:**

- [17.7-19] the installer MUST offer four ways: beside another system, whose
  partition is made smaller; in place of one partition, or in free space; the
  whole disk; and partitions made by hand. Each MUST end in a computer that
  starts Saxum
- [17.7-20] each way MUST offer every filesystem that §27.9 allows for the root
- [17.7-21] Saxum MUST have a boot partition of its own. The partitions of
  another system MUST stay as they are, its boot partition included, except the
  one that the person chose to make smaller or to replace
- [17.7-22] the installer MUST NOT change or remove a boot entry of another
  system. The firmware starts Saxum first, and Saxum's boot menu MUST offer the
  other systems
- [17.7-23] where another system can no longer be started afterward, the
  installer MUST say so before the gate of [17.7-12]. This happens on a
  computer
  that starts through BIOS, when the loader of another Linux is in the first
  sectors of the disk
- [17.7-24] partitions from which Saxum could not start MUST be refused before
  the first write, with every reason. A warning that can be passed over is not
  enough
- [17.7-25] what the person gave a place in the system, such as a separate
  `/home`, another disk, or swap, MUST be there at every start. If a separate
  `/home` cannot be mounted, the start MUST NOT put an empty one in its place

- [17.7-26] on a disk that already has partitions, no way that removes one MUST
  be chosen in advance. Whoever only presses "Next" would otherwise lose the
  other system
- [17.7-27] a layout that will be refused MUST be refused on the page where it
  was made, or the person MUST be able to go back to that page with everything
  else that they entered

These rules were tried with the graphical installer in virtual machines, and
the
register says how far. Nobody has tried them on a real computer or
beside a real Windows.

#### Erasing a machine before it is given away

**Rules:**

- [17.7-15] a live medium MUST offer to erase a disk for good, as an action of
  its own and behind the gate of [17.7-12]
- [17.7-16] it MUST use the disk's own command for this where there is one. On
  an encrypted disk it MUST also destroy every copy of the key, and check that
  neither the passphrase nor the recovery key opens the disk
- [17.7-17] where the disk was not encrypted and has no such command, or the
  command failed, it MUST say that data may remain. Writing over a solid-state
  disk MUST NOT be called complete
- [17.7-18] it MUST say that copies on other disks are not affected

Not met ([17.7-15] to [17.7-18]): no medium offers this. Installing again does
not overwrite the old data.

### 17.8 UX principle

[17.8-1] A person SHOULD NOT meet:

- Nix
- s6-rc
- Limine
- package management
- system configuration files

[17.8-2] A person SHOULD see:

- applications
- settings
- updates
- a rollback button

§9 defines the surface for whoever manages the system.

Not met ([17.8-1], [17.8-2]): a person adds software with the commands of Nix.
Updates and going back exist as a command only.

### 17.9 Machine declaration boundary

A *machine declaration* is the one file that gives an installation the values
belonging to one machine. The graphical installer is an editor that produces
it. An unattended install is the same file with nobody present.

It is not a system declaration and defines no structure. The installed system
keeps it as `/etc/saxum/machine.json` and applies it at every start, before any
service starts (§25.6). That needs no new generation, with two exceptions that
are read when a generation is built: the list of additional software (§8.3,
§22.7), and the hardware that §17.6 found, with its early drivers (§5). One
generation therefore serves machines that differ only in the other values,
and a medium does not have to know in advance where it will be installed.

**Rule:**

[17.9-1] A machine declaration MUST NOT define any field another section owns.
It carries values. What a value means, what limits it, and what its default is
stay with the owner. A tool that changes one of these on the installed system
MUST change this file, or one that §25.6 puts before it. Otherwise the next
start undoes the change.

| value | owner |
|---|---|
| accounts and keys | §18.6, and the table below |
| host name, language, keyboard, time zone | §25.6 |
| storage layout | §24, §27 |
| the early driver list | §5, fed by §17.6 |
| what §17.6 found | §17.6 |
| additional software that was checked | §8 |
| the devices that can hurt somebody | §25.3 |

#### Who decides about an account

| property | after the installation |
|---|---|
| name, number, home directory | the file. They do not change |
| groups, full name | the file |
| password | the person. It is in the password file, and not in this one |
| login shell | the system definition |

**Rules:**

- [17.9-5] on an installed machine the file MUST NOT hold a password or its
  hash. A rebuild copies the file into the store, where every account can read
  it ([18.2-10])
- [17.9-6] the installer MUST put the hash that it was given into the password
  file. From then on the entry there counts ([18.6-9])
- [17.9-3] a file that is invalid MUST NOT bring back the accounts that an
  edition was built with. It MUST be reported as a fault (§9.2), and the
  accounts in use stay

The file carries the accounts and the values that the table above names. The
disk and its filesystem are given to the installer separately.

#### Two kinds of identity

- **declared identity**: the host name and the people. It comes from this file
- **identity state**: the host keys and the machine-id. They are made on the
  machine, once, and persist (§24.7.1)

#### What a medium carries

**Rule:**

[17.9-4] A medium MUST carry every closure it can install, because §17.7
forbids acquiring one during an install.

How a medium is made, which filesystem it uses and whether it is a disc or a
USB stick are free.

## 18. Security + trust model

STATUS: REQUIRED

### 18.1 Core principle

The system changes only through generations, and what goes into one is checked.
File permissions protect people from each other. They do not protect the
system's definition by themselves.

#### Who might do harm, and what answers it

| from whom | what answers it | state |
|---|---|---|
| a changed package or mirror | signatures and hashes (§18.3) | in use |
| another account on the machine | permissions, login rules (§18.2) | partly |
| the network | default-deny (§18.2), fixes (§18.5) | not built |
| a program the person runs | confinement (§18.4) | not built |
| somebody with the machine in their hands | disk encryption (§25.9), Secure Boot (§18.10) | not built |
| root on the running system | nothing. It can also change what a rollback returns to (§18.5) | accepted |
| a stolen signing key | custody of the key, and its withdrawal (§18.3) | not built |
| a compromised build machine | the same build on a second machine (§18.3) | not built |
| a hostile USB device | nothing new is used while the screen is locked (§18.2) | not built |
| a device that reads the memory by itself, such as one on Thunderbolt | the IOMMU (§18.2) | not tested |
| a management controller on the mainboard | nothing. The status report names it (§18.2) | accepted |
| the mainboard's own firmware | outside this system (§0.12) | accepted |

**Rule:**

[18.1-1] A row MUST NOT say "in use" before a test has made the attack and seen
it refused, for example with a path whose signature is wrong. The same test
with the protection switched off MUST succeed. Otherwise it shows nothing.

Not met ([18.1-1]): for the first row it is recorded that a path with a wrong
key was refused. The same test with the check switched off is not recorded.

#### What is left when an answer fails

| what failed | what still protects | what does not |
|---|---|---|
| the key of the package cache was stolen | nothing, until the key is withdrawn (§18.3) | every machine that takes updates |
| the key for the releases was stolen | the key of the package cache, which signs each part | a machine can be led to an older release, with the flaws it had |
| Secure Boot was bypassed | a disk that asks for its passphrase | a disk that the security chip opens |
| somebody has the disk's passphrase or its recovery key, and the disk | nothing | everything on the disk |
| the login password is known | an encrypted disk, as long as the machine is off | everything else |
| a program of the person is hostile | the permissions between accounts, and the password for `doas` | that person's files. Where `doas` asks for no password, the whole machine |
| root was taken on the running system | a live medium that was checked, and copies on other machines (§27.13) | the machine, and what a rollback returns to |
| another account got around the permissions | copies on other machines (§27.13) | everything, as with root |
| default-deny failed, so the machine answers on the network | the account that each listening service runs as, and a system that nothing running on it can change | what those accounts may read, and every machine if one of them runs as root |
| a service that listens on the network was taken over | the permissions of the account it runs as | what that account may read. As root, the whole machine |
| a new USB device works while the screen is locked | the login password, and the wait after wrong ones | the kernel's driver for that device, and through it the machine |
| a USB device typed on an unlocked screen | the password for `doas` | that person's files |
| a device read the memory | nothing while the machine runs. An encrypted disk when it is off | all that is open, and the key of the disk |
| a build machine was taken over | the list of what it built ([18.3-48]), so that it can be built again | every machine that installed it |
| the management controller was taken over | nothing | the machine |
| the mainboard's firmware was changed | nothing. A new installation does not remove it | the machine |
| an update is bad | the generation before it | data that a newer program has changed ([19.7-16]) |

**Rules:**

- [18.1-2] for each row of the first table it MUST be said what still protects
  the person when its answer fails, or that nothing does
- [18.1-3] where something is said to protect still, a test MUST switch the
  answer off, make the attack, and show what held

Not met ([18.1-3]): what is here is reasoned from this text, and no test has
shown it.

### 18.2 Trust boundaries

#### Layers

| layer | what it holds | what protects it |
|---|---|---|
| system | immutable generations, made by verified builds | only root changes it, by the routes of §18.6 |
| user | home directories, application data, session state | file permissions |
| application | running programs | REQUIRED: sandboxed execution and controlled access to the system's interfaces |

Not met ([18.2-12], [18.2-13], [18.2-14], [18.2-17], [18.2-18], [18.2-19],
[18.2-20], [18.2-22], [18.2-23], [18.2-24]): nothing confines an application.
A program from the system definition has all of its user's authority: the
files, the session bus, the graphics device, and the network. The
authorization daemon decides who may gain privilege. It does not limit what a
program does with the rights it has. A program may confine itself, and some do.

**Conformance**: confinement is shown by reading the label of the running
process after a cold boot. A profile that is loaded, enforced, and written for
the right path can still confine nothing, because a program that started before
the profile was loaded stays unconfined until it is restarted. A live switch
restarts it, and so hides the fault.

#### The physical console

Whoever is at the machine is root. A root shell opens on the console without a
password, before any service starts. It is the only local way in when the
services do not start (§16). §18.10 says which posture keeps it, and [25.9-7]
where it asks for the recovery key of the disk.

**Rule:**

[18.2-1] A deployment that has to defend against somebody at the machine MUST
be protected from outside the system as well: a firmware password, disk
encryption, or a locked room. Disk encryption is required and not built
(§25.9).

#### The Nix daemon

A *trusted user* of the Nix daemon is equivalent to root. That user can name
another source of store paths and can import paths without a signature.

**Rules:**

- [18.2-2] the configuration MUST declare both who is trusted (`trusted-users`)
  and who may use the daemon at all (`allowed-users`). §18.10 gives the values
- [18.2-3] an account that is in neither list MUST NOT be able to submit a
  build
- [18.2-4] where a person is trusted, every program running as that person has
  the same power, without being at the machine. A deployment with several users
  or an open network MUST NOT inherit the grant unnoticed

Not met ([18.2-2], [18.2-4]): the desktop editions trust one fixed account, and
not the operator whom the installer created. Nothing reports the grant.

#### Sources of built packages

These are the only sources the system trusts. §18.3 has the rules.

| source | key | purpose |
|---|---|---|
| cache.nixos.org | cache.nixos.org-1 | packages that are built as nixpkgs builds them |
| the Saxum cache | artnix-cache-1, saxum-cache-1 | packages that this project builds. New paths are signed with the second key, older ones with the first |

The shipped configuration trusts both Saxum keys. The cache has no public
address, so no installed machine reads it yet.

#### The network

**Rules:**

- [18.2-5] the system MUST declare a default-deny position at the network
  interface for each posture, and MUST name what each posture opens. A machine
  that opens nothing declares that too. Otherwise nobody can tell a decision
  from an omission, and a component added later opens a port unnoticed
- [18.2-12] the status report (§9.2) MUST list everything that accepts
  connections from a network, with the service it belongs to and whether this
  section permits it. It MUST name a management controller on the mainboard, if
  there is one. That one can answer while the system is off
- [18.2-21] one action, in the control center and on the text console, MUST cut
  every network connection and keep it cut after a restart, until a person ends
  it. The session and its programs MUST go on. Somebody who suspects an
  intruder otherwise pulls the plug, and loses their work and the evidence
- [18.2-6] the settings that make a test machine easy to reach MUST NOT be on
  any other machine: an account without a password, remote login as root, and
  remote login with an empty password

Not met ([18.2-5], [18.2-12], [18.2-21]): a firewall is defined, and no edition
has been built with it. The action that cuts every connection is a command,
`saxum-network`, and the control center does not have it. The status report has
the list, and it has not been read on a built system.

The disk of a test machine has a mark. Remote login without a password needs
that mark and a virtual machine, so such a disk is not open when real hardware
starts it. The scripted installer refuses to run without either the accounts of
a machine file or the mark. The live medium has accounts without a password and
an open console, and answers no remote login.

#### Logging in, and people who share a machine

**Rules:**

- [18.2-7] after a declared number of failed logins within a declared time,
  further attempts MUST be delayed. This applies to the login screen, the
  console, the screen lock, and remote login
- [18.2-25] this delay MUST end by itself, and MUST NOT be a way to keep
  somebody else out. A program can hand any account's name to the dialog that
  asks for a password, so failures there MUST be counted apart from those of a
  login
- [18.2-8] the screen MUST lock after an idle time that the person can set, and
  before the machine sleeps
- [18.2-9] a home directory MUST NOT be readable by another ordinary account
- [18.2-10] a password hash MUST NOT be readable by ordinary accounts. Whoever
  can read one can guess at it without being slowed down
- [18.2-11] shared temporary directories MUST be mounted without set-user-ID
  programs and without device nodes
- [18.2-13] a locked screen MUST NOT show what a notification says
- [18.2-14] the history of the clipboard MUST NOT keep what a password store
  marks as secret
- [18.2-17] the history of notices and of the clipboard MUST end after a stated
  time, and a person MUST be able to erase it and to turn it off
- [18.2-18] a program that records the screen and is not part of the desktop
  MUST go through the desktop portal (§3.7). There the person chooses the
  screen or the window, and can refuse. As long as a recording lasts, the
  desktop MUST show it
- [18.2-19] a person MUST be able to mark a program, such as a store for
  passwords, whose windows never appear in a recording
- [18.2-24] a program SHOULD be able to mark its own windows in this way. The
  person MUST be able to see that it did, and to lift the mark
- [18.2-15] where the machine has an IOMMU, the kernel MUST use it to limit
  which memory a device can reach, for the devices inside the computer too. A
  device that the kernel exempts MUST be listed with the reason
- [18.2-22] a device on a port that gives access to the memory, such as
  Thunderbolt, MUST NOT be connected before a person who is logged in has
  allowed it once, unless the kernel says that the IOMMU protects this port.
  Where it does, no question is needed, since a dock can hold the only screen
  and keyboard. In both cases a new device MUST wait while the screen is
  locked, since it still reaches its driver. A deployment MUST be able to
  demand the question on every machine
- [18.2-23] where the question is asked, what was connected to such a port
  while the system was installed MUST count as allowed. The person MUST be able
  to take that back
- [18.2-20] a USB device that is connected for the first time while the screen
  is locked MUST NOT be used before somebody has unlocked the screen. A device
  that was in use before MUST keep working, also after it was unplugged, on the
  same port and as what it was before. A stick can say that it is a keyboard,
  and type. A device can also lie about which one it is, so this does not stop
  somebody who knows the keyboard on the desk. The status report MUST name a
  device that came back while the screen was locked

Not met ([18.2-8], [18.2-13] to [18.2-15], [18.2-17] to [18.2-20], [18.2-22] to
[18.2-24]): where the IOMMU does not protect the port, a device on Thunderbolt
stays off and nobody is asked. Where it does, a new one is connected also while
the screen is locked. No deployment can demand the question, and nothing
records what was connected during the installation. What a locked screen, the
clipboard, and a recording show, and what a device can reach, has not been
tested. The graphics part inside AMD's processors is exempt in the kernel
itself, and no list says so. The XFCE editions built so far do not lock at all,
because their program for it was built for X11 alone. The source has a repaired
one. It locked after its time and before a sleep, and opened for the right
password only, in a test without the rest of the system.

### 18.3 Package trust model

[18.3-1] All system packages, an AUR-translated one among them, MUST be
built in the Nix sandbox, reproducible, and hash-verified. An
AUR-translated package is also rebuilt into the Nix store, and never
executed directly from a PKGBUILD

[18.3-2] A package that this project makes itself, because nixpkgs lacks it, is
built under the same rules. Where its source comes from MUST be recorded.

#### A package's license

**Rules:**

- [18.3-3] the license of every package in a published image MUST be recorded,
  and its text MUST be in the image where the license asks for that
- [18.3-4] an image or a package cache MUST NOT be published with a package
  whose license does not permit redistribution, or does not permit it in the
  form that the build gives the package. The installed system MAY fetch such a
  package from its maker
- [18.3-58] the page that offers an image MUST lead to the source of every
  program in it whose license asks for that: the source as its makers published
  it, each patch, and what builds it. This source MUST be there from the day on
  which the image is offered, and for as long as the license asks. That the
  makers have it on a server of their own is not enough
- [18.3-59] a source MUST be fetched from an address that answers a program.
  One that asks for a browser first counts as an address that does not answer
- [18.3-56] for a program that comes ready-made, the license MUST be read where
  its makers offer the file, and the record MUST say where and when. What
  nixpkgs says about it is not enough. The source can be free while the
  finished file and its name are not

Not met ([18.3-1], [18.3-3], [18.3-58]): no edition has been built
twice and compared. No image has been published, and nothing collects its
sources. A program lists every package with its license, and a release stops at
one that may not be passed on. The license texts of the firmware lie beside it,
and those of the other packages are not collected.

Steam is not in an image. The first start fetches it from Valve. The only terms
that Valve ships with it are the
[Steam Subscriber Agreement](https://store.steampowered.com/subscriber_agreement/).
As read on 2026-12-28 it allows personal use, and its part 2.G says "you may
not, in whole or in part, copy, [...] distribute" the software "without the
prior consent, in writing, of Valve". From 2013 on the package carried a
[license that let every distribution pass it on](https://github.com/ValveSoftware/steam-for-linux/issues/66).
The package of today no longer has it. Debian's
[package](https://packages.debian.org/sid/steam-installer) contains nothing of
Steam and fetches it from Valve.

Two firmware packages come without a permission and are not in an image either:
one file for the microphone of a Chromebook, and
[files for TV receivers](https://github.com/LibreELEC/dvb-firmware). As read on
2026-12-28, only a few of those have a license. Some TV receivers do not work
until a person can have these files fetched.

Brave Origin has such terms too. It is no longer in the image: the person who
chooses it fetches it from its makers.

#### A patch that this project carries

**Rules:**

- [18.3-22] each patch MUST have a record: where it comes from, what it
  corrects or changes, the version it was made for, whether the program's
  authors were told, and what has to happen before it can be dropped
- [18.3-23] a patch that only this system can want MUST be told apart from one
  that belongs in the original program. The second kind is offered to its
  authors
- [18.3-24] before a new revision of the build layer (SixOS and infuse) is
  used, all of its changes MUST be read, also those to code that runs only
  while a system is built. That code can change every program. The record of
  the update MUST say that it was done
- [18.3-37] that record MUST name both revisions, the changes between them, and
  who read them
- [18.3-38] when a program is updated, the record of each of its patches MUST
  say whether the patch still applies, and whether the program's authors have
  made the same change by now
- [18.3-57] a change to a program with which the project builds a release, such
  as the Nix that carries out the build, MUST be published with the source of
  the system, in the same way as a change to a program that is part of it

Not met ([18.3-57]): the changes to the Nix of the build machine are not
published.

Not met ([18.3-22], [18.3-23]): not every entry in the list of patches says
what has to happen before the patch can be dropped, and most patches that
belong in the original program have not been offered to its authors.

Not met ([18.3-24], [18.3-37], [18.3-38]): the update of the build layer on
2026-11-15 was used before its changes had been read. Its record does not list
them and names no reader. Not every entry in the list of patches says whether
the authors have made the change by now.

#### How a package is built

| setting | what it provides |
|---|---|
| `sandbox = true` | a build cannot read the host |
| `sandbox-fallback = false` | a build stops where no sandbox can be made |
| `require-drop-supplementary-groups = true` | a build stops where it would keep the groups of the daemon |
| `filter-syscalls = true` | a build cannot make a set-user-ID file |
| `allow-new-privileges = false` | a build cannot gain rights by starting such a program |
| `accept-flake-config = false` | a flake cannot change these settings unless the caller agrees |
| `build-users-group` | a build runs as an account of its own |
| `require-sigs = true` | a fetched path needs a trusted signature (§18.5) |

**Rules:**

- [18.3-5] the build configuration MUST declare each setting that provides a
  security property, even where the value equals the default. A default can
  change with an upgrade, and nothing in this system would show it
- [18.3-6] where such a setting has a fallback that weakens it, the fallback
  MUST be disabled explicitly. Nix's own default is to continue without a
  sandbox. The cost is accepted: a machine that cannot make a sandbox cannot
  rebuild itself, and says so
- [18.3-7] builds MUST be performed by an account that is neither the build
  daemon's own nor the requesting user's. The first could change the store and
  its database, and the second could influence the result

#### The sandbox exception

A package is split so that each compiled file is a build of its own (§3.2). For
that, the package's build asks the daemon for further builds from inside its
sandbox. The system feature `recursive-nix` allows this.

The exception is permitted. Each further build has its own sandbox, and none of
them can read the host's files, which is what the sandbox is for.

- **who has it**: every package that is split this way. The C compiler and the
  build tool itself are not
- **what lists them**: a program of the implementation that checks each build

**Rule:**

[18.3-8] A system feature that alters the sandbox MUST be declared in the build
configuration, together with the rule that selects the packages and a program
that lists them.

Not met ([18.3-8]): the settings also offer `kvm` and `uid-range`, which open
more of the machine to a build. No rule selects the packages for them, and no
program lists them.

#### Where a built package may come from

**Rules:**

- [18.3-9] every source of built packages MUST be named in §18.2, with its
  purpose and the public key that its contents are verified against. Adding one
  is a trust decision, like adding a package repository
- [18.3-10] making somebody a trusted user is a decision of the same kind, and
  §18.10 MUST record it
- [18.3-11] the declared sources MUST be the ones in force. A file in a user's
  home MUST NOT be what makes a source work. Nix ignores a source that a flake
  names unless the caller accepts it, and carries on without a failure
- [18.3-12] the system MUST provide a certificate bundle, and MUST point every
  program that fetches at it explicitly. For the build daemon that is
  `ssl-cert-file`, because the daemon does not see the environment of the
  person who calls it. Without the bundle a fetch does not fail: everything is
  compiled instead
- [18.3-13] the system MUST remain buildable with no such source configured.
  Fetching saves time and MUST NOT become a requirement for making a generation

**A machine that this project does not control** can help to build. It adds
computing time and no trust.

**Rules:**

- [18.3-25] such a machine MUST NOT hold a key that an installed system trusts

Not met ([18.3-25]): one machine both builds and installs, and it holds the
secret half of both keys that site/release-keys names for packages. An
installed system trusts those two from its first start.
- [18.3-26] what it built MUST be kept in a cache of its own, and no installed
  system MAY be configured to use that one
- [18.3-27] a path that it built MUST NOT be signed for a release unless a
  machine of this project built the same path with the same result
- [18.3-28] trust in a source, in a recipe, in a machine that builds, and in a
  finished package are four decisions. The record of each MUST say which of the
  four it is. A trusted machine does not make an unread source good

Not met ([18.3-10], [18.3-11]): the desktop editions for development name the
account of the developer as a trusted user, and §18.10 allows root only. A file
in the home of that account can therefore decide which sources are in force.
The editions that a medium installs do not name it.

Not met ([18.3-13]): the packages that are built in small steps start their
build through two paths that only the workstation of this project provides. An
installed system cannot build them.

Not met ([18.3-27], [18.3-28], [18.3-39]): the workstation still accepts
packages from the cache of another project and signs whatever a system
contains. No record of second builds exists. No record of trust says which of
the four decisions it is.

#### What can be said about a package

**Rules:**

- [18.3-29] for each package of a release it MUST be recorded whether it was
  built twice with the same result, built twice with a difference whose cause
  is known, built twice with one that is not, or built once
- [18.3-48] for each package of a release it MUST be recorded which machine
  built it, with which version of Nix and which of its experimental features,
  and whether it was split (§3.2). It MUST be possible to list everything that
  one machine built. When somebody has broken into a machine, that list is what
  has to be built again
- [18.3-30] a package that was built once MUST NOT be called reproducible
- [18.3-39] a package that was built twice with a difference whose cause is not
  known MUST NOT be signed for a release
- [18.3-49] the compiler, the linker, the C libraries, the kernel, the first
  program, the bootloader, Nix, and the filesystem that holds the root SHOULD
  be built twice for each release. A fault in one of these is in everything.
  The release notes MUST name those that were built once
- [18.3-31] the project MUST keep the source of every package of a supported
  release that has one, the package itself where it came without source, the
  ready-made compiler and tools that the very first build step uses, and
  nixpkgs, SixOS, and infuse at the revisions that it uses, so that it can be
  built when the original place is gone
- [18.3-47] the sources of a published release MUST be kept until a day that
  its release notes name, and not only as long as the release is supported
- [18.3-32] it MUST be possible to build a release from those sources on a
  machine without a network, and the steps MUST be written down
- [18.3-50] at least once a year this MUST be done with a supported release, on
  a machine that has no network and only the stored sources. The result MUST be
  compared with the published one, and what was missing MUST be recorded
- [18.3-33] where a source or a ready-made package was checked with a
  signature, the public key for it MUST be kept with it
- [18.3-40] the build tools of this project, such as nix-ninja, MUST be kept in
  the same way as the sources of the packages
- [18.3-41] before a cache is offered to other people, a machine that did not
  fill it MUST have fetched a package from it, started with that package in a
  new generation, and gone back. The record of the release MUST say which
  machine that was. Nobody else would notice a cache that only its writer can
  read

Not met ([18.3-29], [18.3-31] to [18.3-33], [18.3-40], [18.3-41], [18.3-47] to
[18.3-50]):
neither the record nor the store of sources exists, and no other machine has
read the cache.

#### The signing key

A lost key cannot be replaced. A new one makes every existing signature
worthless, and every machine must be told to trust it.

**Rule:**

[18.3-14] The private half of a key that others trust MUST have a recorded
custody arrangement: where the copies are, who may read them, how a copy is
checked without printing it, and how to recover. A backup alone is not that.

**Rules:**

- [18.3-34] before a key that others trust is used for the first time, it MUST
  be written down what happens when it is lost and what happens when it is
  stolen: who is told, how installed systems learn the next key, and what they
  do with what the old one signed
- [18.3-35] an installed system MUST be able to trust two keys at once, so that
  one can replace the other
- [18.3-36] the key of the package cache and the key that signs releases MUST
  be two keys. The loss of one then does not affect the other
- [18.3-42] every installed system MUST carry the public half of an *emergency
  key*. That key signs only one kind of message: do not trust this key any
  more, and trust that one. The public half of every key that such a message
  names MUST be carried inside the message. A key that is added in any other
  way comes in an update, and the thief can sign updates
- [18.3-43] the private half of the emergency key MUST NOT be on a machine that
  is ever connected to a network
- [18.3-44] a system that reads such a message MUST stop accepting what the
  withdrawn key signed, and MUST accept the key that the message names in its
  place. It MUST tell the person, and MUST name the installed packages that
  only the withdrawn key vouches for
- [18.3-51] each such message MUST carry a number, and a system MUST refuse one
  whose number is not higher than that of the last one it obeyed. A key that
  was withdrawn MUST NOT become trusted again. Otherwise an old message brings
  it back. Each message MUST name every key that was withdrawn so far and every
  key that is trusted now, because a machine may never see the one before it.
  A key that the message does not name stays as it was. An image and an update
  MUST carry the number of the newest message that they already take into
  account, and a system MUST count that one as obeyed
- [18.3-45] before each release a withdrawal MUST be carried out with test
  keys, and then an update that only the new key has signed. One of the
  machines in this test MUST receive only the second of two messages
- [18.3-46] a release and the messages of the emergency key MUST be signed with
  a method that joins a usual signature with one that a quantum computer cannot
  forge. A second signature of the usual kind MUST stand beside that of a
  release, for people with an older program

These rules withdraw a stolen key. Somebody has to notice the theft first, and
a thief who sends a false release to one person only is noticed by nobody. A
public record that only grows closes that gap: a signature counts only when it
is in the record, and there the owner of the key sees it.

**Rules:**

- [18.3-52] the digest of each release, and of each message of the emergency
  key, MUST be entered in such a record. This project MUST NOT be the one that
  runs it, and others MUST watch that no entry is changed or removed
- [18.3-53] the proof of the entry MUST be published beside the signature. A
  program that checks the signature MUST refuse it without the proof, and MUST
  be able to check both without a network
- [18.3-54] the project MUST watch the record for entries under its keys, with
  a machine that cannot sign. An entry that nobody here made MUST be treated as
  the theft of the key ([18.3-34])
- [18.3-55] what is signed for a release MUST cover the list of its packages
  with their digests ([18.5-5]), so that one exchanged package shows

Not met ([18.3-14], [18.3-34], [18.3-42] to [18.3-46], [18.3-51] to [18.3-55]):
no release is signed, so nothing is in a public record. Both copies of the
cache's key are on one disk, and no recovery is written down. Whether a copy
must be offline, and whether the key that signs releases may stay on a
workstation, are for the system owner to decide before anyone outside this
project uses the cache. The command that updates a machine obeys the message of
an emergency key, and hands Nix the keys that still count. Its test plays a
theft with throwaway keys. The real emergency key does not exist, so no system
accepts such a message yet.

#### Published images

**Rule:**

[18.3-15] A published installation image MUST carry a checksum and a signature
over that checksum, and the document that tells people to verify it MUST name
the key. One signature over the list of all checksums satisfies this.

Not met ([18.3-15]): no image is published, and nothing makes the checksums or
the signature yet.

#### Which processors a package set is built for

| package set | built for | runs on |
|---|---|---|
| flagship | `-march=znver4` | AMD Zen 4 and later. On anything else a program stops with an illegal instruction |
| reach | `x86-64-v1`, the first level of the x86-64 psABI | every PC with a 64-bit processor. One with 32 bits is left out |

**Rules:**

- [18.3-16] Saxum Linux MUST have both sets. The reach set exists so that a
  machine that is not a Zen 4 can run this system
- [18.3-17] the reach set's baseline MUST be one of the psABI levels,
  `x86-64-v1` to `x86-64-v4`. It MUST NOT be a second named microarchitecture,
  which would shut out other machines in the same way
- [18.3-18] the level MUST be stated wherever the set is declared, with what it
  excludes
- [18.3-19] the reach set's baseline MUST cover the kernel as well as the
  userland, and the kernel's level MUST be stated with the set's. The two are
  set in different places. The packages take theirs from the package set. The
  kernel takes its own from `CONFIG_X86_64_VERSION`, which exists only where
  the kernel is configured for a generic processor. The flagship kernel is
  configured for Zen 4 by name, so two sets need two kernel configurations
- [18.3-20] the processor setting applies to the code that is shipped. It MUST
  NOT be applied to a tool that only builds it. That improves nothing on the
  finished system, and no public cache then has the tool
- [18.3-21] an installation image MUST carry one set, and MUST name it in its
  file name and in its boot menu. The installer compares the processor with
  that set (§17.7)

The flagship set exists for speed. CachyOS offers packages for the same
processors since July 2024. It names 5 to 20 percent for `x86-64-v3` over the
lowest level, and more where a program uses AVX-512, which `znver4` adds (its
wiki, read on 2026-12-26). How much one program gains depends on the program.

One set that chooses at run time is rejected. It carries several versions of a
function, which makes the known processor slower, and everything without such
versions stays at the lowest level.

The level is the lowest one for two reasons. Nobody with a 64-bit PC is turned
away, and nixpkgs builds for this level too, so its public cache has every
package that this project does not change. Today that saves nothing. The
kernel headers and the compiler settings of this project change every package,
so the reach set takes as long to build as the flagship. Leaving them out would
spare only a part of the work, so the reach set keeps both.

Not met ([18.3-18], [18.3-21]): the reach set is defined and not built. The
page that offers an image does not exist, and no image has been built that
names its set.

Not met ([18.3-20]): the setting of the flagship applies to the whole package
set, and a list takes single tools out of it again.

### 18.4 Execution sandboxing

What confines an application depends on how it was delivered (§3.4).

| route | confinement |
|---|---|
| the system definition, the default | none (§18.2) |
| Flatpak (§3.4.1) | restricted file access, controlled access to the graphics device, explicit permissions, all of them provided by Flatpak |

A statement about "applications" without a route means the default one, which
has no boundary.

Not met ([18.4-2], [18.4-3], [18.4-4], [18.4-5], [18.4-6]): Flatpak is not
built, so no application is confined.

#### Two protections that need no Flatpak

**Rules:**

- [18.4-4] a program that is started from the menu, or by opening a file,
  SHOULD be started so that neither it nor anything it starts can gain
  privilege. The kernel has a switch for that, `no_new_privs`. The programs
  that cannot work that way MUST be on a declared list, such as a terminal, in
  which people use `doas`, and an AppImage, which mounts itself with
  `fusermount3`
- [18.4-5] a program that reads a file which nobody has opened, such as one
  that makes preview pictures, MUST be confined to that file and its own cache,
  and MUST NOT reach the network. Opening a folder is enough to start one
- [18.4-6] where a game or another program can load additions from strangers
  that contain programs, the store MUST offer it with these switched off, and
  MUST say that such an addition can do whatever the program can do

Not met ([18.4-4], [18.4-5], [18.4-6]): the desktops start every program with
all rights of the person. `no_new_privs` is set on `rtkit`
(site/base/default.nix:12724) and refused on `seatd` (:13007), and on
nothing a person starts from a menu, and no list declares the programs that
could not work that way. The previewers, XFCE's `tumbler` and KDE's
`kdegraphics-thumbnailers`, run with the person's rights and reach the
network. Nothing in the store's Steam entry says that an addition can do
what the program can, and no addition is switched off.

**What a terminal shows can come from a stranger**, by a file or from another
machine.

**Rules:**

- [18.4-3] nothing that a terminal program of an edition shows MAY read or
  change the clipboard, or start a program, unless the person has turned that
  on. Whoever can change the clipboard can choose what the person pastes next
- [18.4-2] a program that this project writes MUST remove control characters
  from text that it did not make, before it shows it in a terminal

Not met ([18.4-2], [18.4-3]): KDE's terminal lets what it shows change the
clipboard, and has no setting for it. The rest has not been tested.

§25.15 owns the confinement of services.

### 18.5 Update trust model

Each system generation is:

- hash-verified: a source or a fetched path that does not match its recorded
  hash is rejected, and no generation is made from it
- reproducible from its configuration (§0)

#### What is signed

Nix accepts a fetched path only with a signature from a key of §18.2, or when
the path's name is computed from its contents, which Nix then checks. A path
that was built on the machine has no signature and needs none. A generation as
a whole is not signed. Under Secure Boot (§18.10) the signed bootloader covers
the kernel, the initramfs, and the command line of every generation that can
boot. It does not cover the store.

Nothing verifies a generation when it is activated or when it boots. The
installer compares every path with its recorded hash before it writes the disk.
That finds a damaged medium and not a forged one, because the hashes come from
the same medium.

#### A check when a person asks for it

**Rules:**

- [18.5-8] a person MUST be able to have every file of a kept generation
  compared with what was published. The result MUST name each package that
  differs, and each one without a signature, such as those that the machine
  built itself
- [18.5-9] a live medium MUST offer the same for an installed disk. It MUST use
  its own list of trusted keys, and not the one on the disk
- [18.5-10] the check on a running system MUST say that it finds damage, and
  cannot find an attacker who is root

`nix store verify` does this. For the server's 531 packages, 3.3 GiB, it took
22 seconds on the project's workstation.

Not met ([18.5-8] to [18.5-10]): nothing offers the check to a person.

#### A generation that works is not therefore trustworthy

| term | what it says | what establishes it |
|---|---|---|
| CONFIRMED | the generation started, and offered a person a way to log in | the test of §19.7 |
| trustworthy | nobody changed it, and its sources and its builder were honest | nothing on this system |

A compromised system can pass every test of §19.7. No component may treat a
CONFIRMED generation as evidence that a system is intact.

A rollback does not remove an attacker. Root on the running system can rewrite
the profile that names FALLBACKBOOT, its store paths, and its kernel on the
boot filesystem. A rollback recovers from a generation that does not work.

#### The list of parts

**Rules:**

- [18.5-5] a published image MUST come with a list of every package in it, with
  name, version, source, digest, and license, in SPDX or CycloneDX
- [18.5-6] the list MUST name the revision of the definition that the image was
  made from
- [18.5-7] what came without source, such as firmware and the NVIDIA driver,
  MUST be in the list and marked

Not met ([18.5-5] to [18.5-7]): no image comes with such a list yet. Every
release makes one for each edition and for its image.

#### Security fixes

Only the newest release receives fixes. The project promises no time within
which a flaw is fixed, because one person maintains it. When more people do,
the promise is to be considered again.

**Rules:**

- [18.5-1] the project MUST publish where to report a flaw, and the two
  statements above in plain words, where a person sees them before installing
- [18.5-2] it MUST publish which serious flaws are known and not yet fixed.
  That replaces the promise: a person can see where they stand
- [18.5-18] an image MUST NOT be published with a browser that is older than
  the newest security fix of its makers, and [18.5-2] MUST name the browser as
  soon as an installed release falls behind. It reads what strangers wrote all
  day, and one that is part of the image cannot update itself
- [18.5-3] for any supported generation the project MUST be able to list the
  published flaws that affect its packages. The build knows every package, so
  what is missing is the comparison with a public list
- [18.5-4] an installed system MUST be able to tell its user that a security
  fix exists (§9)
- [18.5-11] the release notes MUST name each known flaw that the release fixes,
  with the day on which it became public and the day of the release. That shows
  afterward what is not promised beforehand
- [18.5-12] the project MUST publish which parts of the system have had neither
  a release nor an answer from their authors for two years, and what depends on
  each. For one that reads data from strangers, the list MUST say what would
  replace it, or who repairs it here

Not met ([18.5-1] to [18.5-4], [18.5-11], [18.5-12]): none of this exists. The
packages were compared with the public list once, by hand. The list goes by
names and does not recognize every package, so somebody has to read each entry.

#### What a release calls itself

| name | what it means | who it is for |
|---|---|---|
| alpha | parts that the final release needs are missing | developers, and testers who can put another system back |
| beta | nothing is known to be missing, and faults are being looked for | the same, and more of them |
| final | it meets its list of checks (§14) | everybody |

An alpha and a beta are *developer releases*. The first release to other people
is an alpha.

**Rules:**

- [18.5-13] each published release MUST say which of the three it is
- [18.5-14] a developer release MUST say that it is one, and that it is not
  meant for a computer whose files nobody has copied elsewhere. It MUST say so
  where the image is offered, in the boot menu of the medium, and in the
  installer before the confirmation of [17.7-12]
- [18.5-15] the file name of the image and `/etc/os-release` MUST contain the
  word "alpha" or "beta" for such a release
- [18.5-16] a developer release MUST list what it leaves out and what that
  means for the person. Where it cannot encrypt the disk, the installer MUST
  say before the same confirmation that whoever has the computer can read the
  files, and that encryption cannot be added later without installing again
- [18.5-17] a release that does not offer to encrypt the disk ([17.7-6]) MUST
  NOT be called final

Nothing has been published yet. The register says how far these rules were
tried.

### 18.6 Privilege model

[18.6-1] A change to the system MUST go through a new generation (§0.8). A
person starts one from the control center or from a shell. The control center
is a path and not an authority. It runs without privilege and asks for what it
cannot do itself (§9).

#### A person at a shell

`doas` runs a command as root if `/etc/doas.conf` allows it, and §18.10 gives
the policy. A policy without a password still runs the account and session
steps of PAM. If `/etc/pam.d/doas` is missing, every call fails with
"Authentication failed".

An activation keeps the previous generation's `doas` (§0.8). That rescues a
broken program and not a broken policy, because the kept program reads the new
policy.

#### Privileged programs

A store path cannot carry the bits that give a program the rights of another
account or group, so a program that needs one is copied out of the store.

| program | editions | what it is for |
|---|---|---|
| `doas` | all | running a command as root |
| `fusermount3` | desktop | letting a user mount a file system of their own, as AppImages and `sshfs` do |
| `unix_chkpwd` | all | checking a password. It has the group that reads the password file, and not root |
| `ksgrd_network_helper` | KDE | the network use of each program in System Monitor. It may read packets (`cap_net_raw`), and is not root |
| `ksystemstats_intel_helper` | KDE | the load of Intel graphics. It may read the counters of the processor (`cap_perfmon`), and is not root |

**The password dialog**: a desktop program that needs permission asks polkit,
which shows a dialog. The dialog checks the password through a helper that must
be privileged or be reached through a socket.

**Rule:**

[18.6-2] A desktop edition MUST provide that helper. Without it every action
that asks for a password is refused, and the password is never the reason.

**Rules, for every such program:**

- [18.6-3] it MUST NOT be on a filesystem mounted `nosuid`. The option disables
  the bit, and neither the file nor its mode shows it
- [18.6-4] it MUST be put in place atomically. At every instant the final name
  is either absent or a complete program with its intended owner and mode
- [18.6-5] it MUST NOT be written onto an existing path. A write to a symbolic
  link changes the file the link points to
- [18.6-6] the mode MUST be set after the owner. Changing the owner clears the
  bit
- [18.6-7] the directory that holds it MUST have its owner and mode set
  explicitly
- [18.6-8] these rules MUST be followed also where the step that places it runs
  as root

#### Accounts

**Rules:**

- [18.6-9] a password that a person changes on the running system MUST survive
  a restart, an update, and a rollback. §17.9 states, for each property of an
  account, whether the machine's definition or the running system decides it
- [18.6-10] the numbers of accounts and groups MUST come from declared ranges,
  one for people and one for services
- [18.6-11] the number of a service account MUST NOT change between
  generations. The files it owns outlive the generation
- [18.6-13] an administrator MUST be able to remove an account together with
  everything that belongs to it, and MUST be offered beforehand to put its
  files into one ordinary archive. The system MUST then say which checkpoints
  and which backups still contain them
- [18.6-14] where accounts come from a directory service, the machine
  declaration MUST name it. A name that the service has MUST NOT be a local
  account too. Somebody who has logged in on this machine before MUST still be
  able to when the service does not answer

Not met ([18.6-10], [18.6-13], [18.6-14]): services have no declared range. The
command `saxum-people` removes an account and keeps its files. It offers no
archive of them, and does not say which checkpoints and backups have them.
Nothing takes accounts from a directory service.

#### Refusing new privileges

A service can be started so that nothing it runs can gain privilege (§0.7). The
kernel applies this to everything the service starts, for as long as it runs.

**Rule:**

[18.6-12] A service whose work includes starting privileged programs MUST NOT
carry this restriction. The message bus starts other services, and the login
manager starts sessions in which people use `doas`. The failure is silent: the
service starts normally, and what the program was for fails later with nothing
to connect the two.

### 18.7 Driver security model (NVIDIA critical path)

**Rules:**

- [18.7-1] the version of a driver MUST be pinned for a generation, like every
  other input (§0.8)
- [18.7-2] a kernel module MUST be built against one named kernel, and a pair
  that does not match MUST NOT yield a generation that can be installed
- [18.7-3] nothing checks the driver once the system has started. A fault that
  keeps the login screen from appearing MUST be answered by §19.7. Any other
  is for a person to notice, and to answer with a rollback

Not met ([18.7-3]): the trial of §19.7 answers a fault that keeps the login
screen from appearing, and it cannot tell a repeated failure from a single
one, because it keeps no count of failures ([19.7-29], [19.7-32]). The
other two carry readings: a driver is a store path of the pinned inputs,
and a module is built by the kernel's own package set, which no edition
exercises because none sets `has-nvidia`, and no machine with the card
has run it.

### 18.8 Attack surface reduction

Reduced exposure via:

- declarative system changes
- no ad-hoc package installation into the system root
- an ad-hoc write into the system root does not survive into the next
  generation and never becomes part of system identity (§0.8)

This does not prevent the write. Root can write to the running system, and the
console gives root (§18.2). "Immutable" describes a generation's identity and
is not write protection.

#### How programs and the kernel are hardened

**Rules:**

- [18.8-1] every program in a generation MUST be built with address
  randomization and stack protection, and without memory that is both writable
  and executable. An exception MUST be listed with its reason
- [18.8-2] a check MUST read this from the finished programs. A compiler
  setting that was accepted does not show what came out
- [18.8-3] the kernel settings that this system relies on MUST be declared,
  because the kernel leaves several of them off: links and files in shared
  directories are protected, kernel addresses are hidden from users, and a
  packet from an address that cannot be reached is dropped
- [18.8-7] the kernel MUST NOT load a module on request unless the edition or
  the machine declares it. An ordinary account causes such a request when it
  opens a socket of a rare kind, asks the kernel for a cipher, or makes a
  network device in a namespace of its own. In 2026, three flaws in modules
  that load this way each let every account become root (CVE-2026-31431,
  CVE-2026-43284 with CVE-2026-43500, and CVE-2026-145930). The module for a
  device that is present comes from the device manager and not from a request,
  and still loads
- [18.8-8] a request that was refused MUST be recorded with the name that was
  asked for, so that a person who misses something can see what to declare
- [18.8-4] the protections of the kernel against flaws of the processor MUST
  NOT be switched off by an edition. A deployment that does so MUST declare it
- [18.8-5] a program that this project writes and that runs with more rights
  than whoever calls it MUST be written in a language that prevents errors of
  memory. Where it is not, the reason MUST be recorded, and it MUST be tested
  with random input

Not met ([18.8-5]): the date and time service of the desktop editions is
written in C and runs as root. It answers everybody on the system bus, and
polkit decides about each change. No reason is recorded, and its test uses no
random input.

Not met ([18.8-7]): the kernel asks through a script that has a list. It
refuses ten names from which programs became root. It still loads every other
name that is not on the list, and records it, until the built editions have
shown that the list is complete.

Not met ([18.8-2]): nothing reads the finished programs, so nobody knows
whether [18.8-1] holds.

Not met ([18.8-3]): packets from addresses that cannot be reached are dropped
for IPv4 only. The kernel has no such setting for IPv6, and the firewall has no
rule in its place.

### 18.9 Design goal

The system can be reproduced, and it changes only in ways that are known.

### 18.10 Deployment security profiles

STATUS: REQUIRED, NOT BUILT

A *security posture* is a set of declarations in a machine's definition that
says whom the machine trusts. It is fixed when the system is built. It is not
one of §8's presets, and no preset changes it.

#### The postures are a closed set

| property | Workstation | Server |
|---|---|---|
| text console | a root shell without a password, except under [25.9-7] | asks for a password |
| builds its own packages | yes | no |
| trusted by the Nix daemon | root | root |
| may use the Nix daemon | root and `wheel` | root |
| `doas` for `wheel` | with a password, which may be remembered for a short time | with a password, which may be remembered for a short time |
| `doas` for root | always, without a password | always, without a password |
| network | default-deny (§18.2) | default-deny (§18.2) |
| remote login | off | on, with a key and not with a password |
| accounts shown on the login screen (§3) | the deployment declares them | the deployment declares them |
| restart by Ctrl+Alt+Del on the text console | yes | only while somebody who may do it is logged in |
| editor in the boot menu | yes | no |

**Rules:**

- [18.10-1] a security property that differs between two postures MUST be a row
  of this table with a value for each posture. One that is fixed for every
  machine MUST be fixed on purpose
- [18.10-2] a posture is defined by what it declares. It MUST NOT be defined by
  what it leaves out of another
- [18.10-3] a deployment that does not control who can reach the machine MUST
  be able to refuse the open console, and MUST be told what it gives up: the
  only local way in when no service starts. The refusal is checked on the
  running system, because the service that opens the shell is not in the
  compiled database (§9)
- [18.10-35] a deployment that refuses the open console MUST also switch off
  the editor of the boot menu, with Secure Boot and without. Whoever can change
  the command line can start a root shell. The user guide MUST say what a
  person does instead when a start needs another setting
- [18.10-22] a program that a person starts MUST NOT be able to become root, or
  to act as a trusted user of the Nix daemon (§18.2), without that person
  giving a password or a second factor. A deployment that allows it MUST
  declare it, and the report below MUST show it. While a password is
  remembered, a program in the same terminal can use it
- [18.10-41] what a medium installs MUST NOT have the looser setting. The
  looser setting is for the machine on which this system is developed, whose
  tests become root without a person

Building packages does not need it: a person who may use the daemon can build,
and only a trusted one can bring in packages without a signature.

Where strangers can reach the machine, a list of accounts on the login screen
tells them who has one.

Permission to control a service is the same in both postures. The supervisor
checks the caller's group (§9), which needs no session and no desktop. A
control program that asks an authorization agent for each action is rejected: a
machine without a session has no agent, and the program can then do nothing.

A posture for a level of assurance, meaning how much isolation and evidence a
deployment needs, is not in the set. Adding one is the system owner's decision.

Not met ([18.10-1], [18.10-3], [18.10-22], [18.10-35]):

- the boot menu has its editor on every edition, because Limine switches it on
  unless it is told otherwise
- the desktop editions, as the project builds them for its own machine, have
  `doas` without a password and one account that the Nix daemon trusts. What a
  medium installs has neither ([18.10-41]). Nothing shows a deployment that it
  has the looser setting
- nothing selects the console, which is an open root shell on every edition
- the row about Ctrl+Alt+Del is not built. The keys restart every edition, and
  nobody has to be logged in
- the network row is not built (§18.2)
- no deployment can declare which accounts the login screen shows

#### The report on a machine

**Rules:**

- [18.10-9] one command MUST report every row of the table of postures above
  and of the table in §18.10.1 for the running machine: what is declared, what
  is in force, and where the two differ. A value that was not read MUST be
  shown as unknown and never as good
- [18.10-10] it MUST say what the machine started: the generation, the signed
  boot file with its digest and who signed it, whether the signature is valid
  now and the stored hash is right now, the kernel, and the initramfs
- [18.10-11] for each requirement of NIST SP 800-171 that a machine can meet,
  in revision 2 and in revision 3, the command MUST say what this machine shows
  for it and which part of the system does that. Where there is nothing it MUST
  say "none". A requirement that only one revision has MUST be shown for that
  one. Where both have it and one asks for more, the machine MUST be measured
  against that one
- [18.10-12] the report MUST also exist in a form for programs (§9)
- [18.10-30] it MUST also show the version of the firmware, and the date of the
  firmware's list of programs that it refuses
- [18.10-31] it MUST show which ways back exist at this moment, and when each
  last started
- [18.10-36] it MUST show for each filesystem and for swap whether it is
  encrypted, and what opens it: the passphrase, the recovery key, or the
  security chip. It MUST show whether the machine has such a chip, whether the
  start was measured, and which measurements the disk's key depends on
- [18.10-32] it MUST say that it is the word of the machine itself, and that
  somebody who is root can change it
- [18.10-23] in that form each requirement MUST carry the number that NIST
  gives it, with the revision, and each result the time at which it was read

#### What may be claimed

**Rules:**

- [18.10-13] a published text MUST NOT call the system secure, certified, or
  compliant without naming what was tested, by whom, and against which revision
  of which standard
- [18.10-14] a standard such as CMMC certifies a company and never an operating
  system. A text that speaks of support for one MUST say that
- [18.10-15] evidence for one standard MUST NOT be presented as evidence for
  another
- [18.10-16] a machine MUST NOT claim to be another operating system, or to be
  in a state that it did not measure

Not met ([18.10-9] to [18.10-12], [18.10-23], [18.10-30], [18.10-31],
[18.10-32], [18.10-36]): no such command exists.

#### A second factor

**Rules:**

- [18.10-17] a deployment MUST be able to require a second factor, such as a
  security key, at every way of logging in: the login screen, the text console,
  and remote login. One that requires it MUST also refuse the open console
- [18.10-29] it MUST be able to require it for unlocking the screen and for
  `doas` too
- [18.10-33] it MUST NOT be possible to turn this on before a second key, or a
  recovery code, has opened a login on this machine once. Whoever loses the
  only key is locked out
- [18.10-40] a smart card MUST be able to serve as the second factor too.
  Companies and public offices give them to people who work there

Not met ([18.10-17], [18.10-29], [18.10-40]): no edition has one.

#### Secure boot and measured boot

Both are required (§25.11). The bootloader of §5.1 supports them, so neither
needs another bootloader.

1. the bootloader is signed, and the key is enrolled in the firmware, which
   then verifies the bootloader
2. the hash of the bootloader's configuration is stored inside the signed
   program, so the signature covers the configuration too
3. every file the bootloader loads carries its hash in the configuration. It
   stops at a kernel or an initramfs without one, and its editor is disabled

**Rule:**

[18.10-42] While Secure Boot is on, the bootloader MUST start only what was
checked, in one of these two ways. With a signature on the bootloader alone it
starts and checks nothing that it loads.

- the configuration names the hash of every file. It changes with every
  generation, so the bootloader is signed again at every rebuild, and the
  owner's key has to be on that machine
- the firmware checks the signature of every file that the configuration names.
  Kernel, initramfs, and command line are one such file. A new generation is a
  new file, and no key is needed for that

**Rules:**

- [18.10-43] a machine that takes the system as it was published ([19.3-2])
  MUST be able to run with Secure Boot on without any private key on it. The
  project signs the bootloader and the file of each published generation. The
  owner enrolls the public half
- [18.10-46] a bootloader that starts unchecked files as long as no hash of its
  configuration is stored MUST NOT be signed without that hash. Limine up to
  12.11.3 is one. Its configuration is then the same for every generation and
  names fixed places on the boot filesystem
- [18.10-47] such a fixed configuration has places for two generations, one of
  them FALLBACKBOOT, and an entry for [20.5-3] with each. Which one is the
  default MUST be stored outside the configuration, and the menu or the screen
  after it MUST show which generation starts
- [18.10-48] a kernel MUST NOT be signed by itself, neither by the project nor
  on the owner's machine. Whoever can change the menu can give a signed kernel
  an initramfs of their own, which then runs as root. With a bootloader that
  checks the kernel, the kernel even reports that Secure Boot is on
- [18.10-45] a bootloader MUST take the command line and the initramfs from
  inside the signed file that carries them, and from no other source.
  Whoever can change the menu, or add an entry to that of the firmware, can
  hand others over, and a command line can start a shell as root
- [18.10-44] a published generation that is stopped ([18.10-7]) MUST be refused
  by the firmware or the bootloader, and not only be missing from the menu.
  Otherwise whoever can write to the boot filesystem can put its signed file
  back. The firmware has a list of files that it refuses. A new entry in it has
  to be signed, so the project publishes one with the release that withdraws a
  generation. How many entries that list can hold differs between machines, and
  nobody here has measured it
- [18.10-6] the project's build machines MUST NOT hold an owner's key
- [18.10-7] it MUST be possible to stop an older generation with a known flaw
  from booting, even while its files are still in the store
- [18.10-18] the last generation that can be returned to MUST NOT be stopped
  before another one is CONFIRMED
- [18.10-8] when a check fails, the screen MUST say what failed and what the
  person can do. A machine that only stops looks broken
- [18.10-19] a person MUST be able to turn Secure Boot on from the control
  center (§9). It says what to do in the menus of the firmware, in words that
  need no knowledge of keys. Afterward it shows whether Secure Boot is in
  force, is off, or will be in force after the next start
- [18.10-37] where the medium is offered, and in the first chapter of the user
  guide, it MUST be said that the medium does not start while Secure Boot is
  on, as it is on most new computers. It MUST say what the screen shows then,
  how to switch it off, and that another system on the machine may ask for its
  recovery key after this change. Where the installed release starts with
  Secure Boot on, it MUST say how to switch it on again, and otherwise that it
  has to stay off
- [18.10-20] an action that changes a key in the firmware, or turns Secure Boot
  off, MUST say beforehand which systems may no longer start
- [18.10-24] when the owner's key is added, the keys that the maker of the
  machine put there MUST stay, those of Microsoft included, of every year. The
  firmware of some graphics cards and laptops is signed with them. Removing
  them MUST be an action of its own, and MUST say that the screen may stay dark
  and that the machine may be damaged for good
- [18.10-25] a signature MUST be checked by reading the finished file. An
  update whose bootloader is not signed correctly MUST NOT replace the one that
  works
- [18.10-26] a generation that is stopped ([18.10-7]) MUST be missing from the
  menu, and from every menu that is signed afterward
- [18.10-27] an older bootloader that was signed with its own older menu can
  still start what is in that menu. While one can start a generation that was
  stopped, the report MUST say so, and a person MUST be able to have the
  firmware refuse that bootloader. That changes what the chip measures
  ([25.9-10]). Where the chip cannot be prepared, the action MUST say that the
  next start asks for the passphrase, and MUST have the person type it once
  before it goes on
- [18.10-28] a machine with Secure Boot MUST offer to make a repair medium that
  starts on it while Secure Boot stays on: the published medium, signed with
  the owner's key. It MUST offer this when a person turns Secure Boot on

Neither way of [18.10-42] stops somebody who replaces the bootloader with
another program that a key in the firmware accepts. The keys of Microsoft stay
there ([18.10-24]), and many programs carry their signature. Measured boot
notices it: a chip that opens the disk does not release its key then
([25.9-3]).

Measured boot records what was loaded in the machine's security chip, where it
has one. The bootloader does it when `measured_boot` is set, and always when
Secure Boot is on and the hash of its configuration is stored.

Not met ([18.10-7], [18.10-8], [18.10-19], [18.10-24] to [18.10-28],
[18.10-39], [18.10-42] to [18.10-49]): nothing is signed, no key exists, and
`measured_boot` is not set. Both forms of the second way were tried with real
signatures, in a virtual machine with Secure Boot on:

| | Limine 12.11.3 | its development version of 2026-12-26 |
|---|---|---|
| an unsigned kernel, configuration not sealed | starts | refused |
| a signed file, configuration not sealed and changed | starts | starts |
| an unsigned file, sealed fixed configuration | refused | not tried |
| a changed menu, sealed fixed configuration | refused | not tried |
| a signed kernel with a foreign initramfs, not sealed | starts | starts |

The development version is meant to become Limine 13. With it the menu can
change without a key and show the version of each generation, so it is the
better base for this work.

Not decided: which program joins the parts of a generation into one file. The
usual one is systemd code.

**Rule:**

[18.10-21] The user guide (§14) MUST say what happens, and what a person does,
when the firmware forgets the keys, when the owner's key is lost or stolen,
when the security chip fails, and when the boot filesystem is damaged.

**Rule:**

[18.10-34] Each of these cases MUST have been carried out in a virtual machine
by the words of the guide, before a release that supports Secure Boot. What the
guide did not say MUST be added.

**Rules:**

- [18.10-38] before such a release it MUST also have been shown there that a
  generation which was stopped ([18.10-7]) does not start, that a bootloader
  which the firmware was told to refuse ([18.10-27]) does not start, and that
  after a change of the owner's key the system starts with the new one and a
  bootloader signed with the old one is refused
- [18.10-39] a deployment with Secure Boot MUST be able to have the kernel
  refuse every module that does not belong to its generation, and every change
  of the running kernel by root. What stops working then, such as hibernation,
  MUST be said before it is turned on. A test MUST show that a foreign module
  is refused and that the graphics driver of the edition loads

Not met ([18.10-21], [18.10-34], [18.10-37], [18.10-38]): the user guide says
how to switch Secure Boot off, and nothing about keys. No page offers a medium.

#### Which measurements the disk's key depends on ([25.9-3])

| record (PCR) | what is in it | used |
|---|---|---|
| 7 | whether Secure Boot is on, the firmware's lists of keys and of refused programs, and the key that was accepted | yes. An addition to these lists changes it |
| 8 and 9 | the menu, and in the first way of [18.10-42] also the command line, the kernel, and the initramfs | yes. The machine writes the menu itself, also when it confirms a generation. The program that writes it works out the next values |
| 4 | every program that the firmware starts: the bootloader, and in the second way the joined file | in the first way no, because the bootloader is signed again at each rebuild and the others cover what it starts. In the second way yes ([18.10-49]) |
| 0 to 3 | the mainboard's firmware | no. Every update of it would lock the disk |

[18.10-49] Where the firmware checks one joined file ([18.10-42]), the key of
the disk MUST also depend on the record of that file. No other record says
which generation started, so the chip would open the disk for a stopped one
too, which has a valid signature.

Not chosen: a small program signed by Microsoft that starts ours ("shim"), so
that nobody has to add a key. For it: Secure Boot would work without a visit to
the firmware's menus. Against it: the review asks for an organization and an
expensive certificate, and shim refuses every program without a table that
Limine does not have.

#### What a server needs and no section specifies

- a directory service that provides the accounts of [18.6-14]. Looking up names
  is the C library's work and does not depend on the init system, so nothing
  here stands in the way
- several people using one machine at once. §6 is written for one graphical
  seat. Several users without a desktop is the smaller problem

#### 18.10.1 Parity against the enterprise reference systems

The reference is what the RHEL family and comparable server distributions ship.

| capability | this system |
|---|---|
| audit daemon | present: `auditd` |
| mandatory access control | present: AppArmor, with one profile |
| crash capture | present (§26) |
| time synchronization | present (§25.7) |
| firewall | required, not built (§18.2) |
| image signing | required, not built (§18.3) |
| directory client | absent (§18.10) |
| second factor at login | required, not built (§18.10) |
| cryptographic mode switch | required, not built (below) |
| vulnerability feed | absent: published advisories matched to the packages that ship |
| hardening baseline | absent: a profile matched to a published standard. The reference systems offer one as a package and do not install it |
| bill of materials | required, not built (§18.5) |
| signatures that a quantum computer cannot forge | for releases: required, not built (§18.3). For packages and Secure Boot: when Nix and the firmware can check them |
| reproducibility | absent: a statement, with evidence, that an image rebuilds to the same bits |

Few programs hold privilege here (§18.6), and far more do on a reference
system. That follows from placing each one by a declaration.

**Rule:**

[18.10.1-1] Each row MUST be required, deliberately absent, or open for each
posture, and a capability the reference has MUST NOT go unmentioned.

Not met ([18.10.1-1]): the rows have no value for each posture yet.

The reference ships no local model runtime. What the AI classes of §1 need
cannot be read from this table.

##### Validated cryptography

Some rules, such as CMMC, ask that certain data is protected by cryptography
which a laboratory has tested. A certificate belongs to one module and never to
a system. One for OpenSSL 3.5.9 exists (number 5586). It names the systems on
which it was tested, and this one is not among them. NIST lets a user build
the module from its unchanged source for a compatible system, and says nothing
then about whether it works correctly. The module can be used with a newer
OpenSSL, so it is a package of its own.

**Rules:**

- [18.10.1-15] a deployment MUST be able to select such a module. It MUST be
  built from the unchanged source of its certificate, by the steps that its
  security policy gives, and MUST pass its own test on each machine
- [18.10.1-16] the report of §18.10 MUST name the certificate, the version, and
  the programs that use the module, and MUST list what encrypts without it,
  such as the kernel for the disk
- [18.10.1-17] the words "validated" and "FIPS" MUST NOT be used for the system

Not met ([18.10.1-15], [18.10.1-16]): nixpkgs builds OpenSSL with three
patches. One of them changes `include/internal/common.h`, which belongs to the
source of the module. A module built from that tree is not the tested one.
None is built beside it from the unchanged source. Whether the paths of Nix
count as following the policy is a question for a testing laboratory.

##### Audit

**Rules:**

- [18.10.1-2] the audit rules MUST be loaded at boot, before anyone can log in.
  Some of what they watch happens before the first session
- [18.10.1-3] a rule MUST name every system call with which a program can
  mount or unmount: `mount`, `move_mount`, `fsmount`, `open_tree`, and
  `umount2`, and for 32-bit programs `umount` too. The usual tools use the
  newer calls, and `fusermount3` and sandboxes use `mount`. A rule that names
  one kind loads, is listed, and records nothing of the other
- [18.10.1-4] only the administrator MAY read the trail (§3.8)
- [18.10.1-5] these events MUST be recorded: a login and a failed one, the use
  of `doas`, a change of an account or a group, a mount, and the start and stop
  of auditing itself. Each record says what, when, where, from which source,
  with what outcome, and by whom
- [18.10.1-14] so MUST these: a refused use of `doas` or of polkit, a change of
  generation, a restore, a change of a key that the system trusts, and a change
  of the state of Secure Boot
- [18.10.1-6] how long the trail is kept, and what happens when its space is
  full, MUST be declared
- [18.10.1-22] a deployment MUST be able to declare a text that every way of
  logging in shows before it asks for a password. Some rules for companies ask
  for one
- [18.10.1-18] a deployment MUST be able to send its trail to another machine
  of its owner while the events happen. It is off unless the owner turns it on
  ([18.11-1]). The way MUST be encrypted, and each side MUST prove who it is
- [18.10.1-19] what was sent MUST NOT be changeable from the machine that sent
  it. Whoever is root there can delete the trail that stayed
- [18.10.1-20] while the other machine cannot be reached, records MUST be kept
  and sent later, and the status report MUST say so
- [18.10.1-21] where a model sorts these records (§3.6), it MUST NOT hide one,
  and its order MUST be marked as a guess. An attacker can write into what the
  model reads

**Conformance**: perform the operation and find its record. A rule that is
loaded is not evidence that it sees anything.

The open console (§18.1) asks for no login and is there before the rules are
loaded.

Not met ([18.10.1-5], [18.10.1-14], [18.10.1-18] to [18.10.1-20],
[18.10.1-22]): the rules watch mounts only, so a login, a use of `doas`, a
change of generation and a restore are not recorded. Nothing is sent to
another machine, so nothing is kept while one cannot be reached. No
deployment can declare a text that every way of logging in shows before it
asks for a password. How long the trail is kept, and what happens when its
space is full, is declared.

##### Mandatory access control

One program is confined: the agent through which a virtual machine's host
controls it. On a physical machine nothing is.

**Rules:**

- [18.10.1-7] the kernel parameter `lsm=` MUST name every module that is
  wanted, because it replaces the kernel's own list. The modules that it
  MUST name are `landlock`, `lockdown`, `yama`, `integrity`, `apparmor`,
  and `bpf`, and `/sys/kernel/security/lsm` shows what took effect. `bpf`
  MUST come after `apparmor`, or the audit records lose the name of the
  profile
- [18.10.1-8] a profile MUST be generated in the same build as the program it
  confines, so that the path in it is always right
- [18.10.1-9] a profile's name MUST NOT contain a store path. The path changes
  at every rebuild, and the new profile would be loaded beside the old one
  instead of replacing it
- [18.10.1-10] a confined service MUST start after the profiles are loaded
  (§18.2)
- [18.10.1-11] a profile MUST permit the supervisor's signals to the process it
  confines. Without that the service starts and can never be stopped
- [18.10.1-12] a profile MUST be tested with every request the program accepts
  from outside, and that list MUST be recorded beside the profile. A test run
  shows only what was asked of the program
- [18.10.1-13] the profile loader MUST be run directly. nixpkgs' wrapper around
  it brings systemd into the system

Not met ([18.10.1-12]): the requests that the confined agent accepts are not
listed, and only some of them were tried.

**Conformance**: restart the confined service. A start does not show whether
the supervisor may signal it.

A module that is listed is not therefore in effect. `lockdown` is listed and no
mode is set, so it restricts nothing. `bpf` is listed and nothing here loads a
program into it.

### 18.11 What a machine tells others

STATUS: REQUIRED

**Rules:**

- [18.11-1] a machine MUST NOT send a report about itself, the people who use
  it, or what they do, unless a person switched that on after being told what
  is sent and to whom. A request for the time or for a package is not such a
  report
- [18.11-2] a program of an edition that can do this MUST be shipped with it
  switched off
- [18.11-3] the record of a crash (§26) MUST stay on the machine until a person
  sends it
- [18.11-4] installing, using, and updating the system MUST NOT need an account
  with any company
- [18.11-5] the user guide (§14) MUST list every place that a machine contacts
  by itself, such as the time server and the package cache, with what each one
  learns from it

Not met ([18.11-1], [18.11-2], [18.11-5]): the list is in the user guide, and
has not been compared with what a running system contacts. Of the programs,
Plasma's own have been searched for reports, and those of the XFCE edition and
most applications have not.

### 18.12 An account that somebody else looks after

STATUS: DEFERRED

A child, a pupil, or somebody who is not at home with computers can have an
account for which another person sets limits: which programs, which kinds of
content, at which hours, until which day. These limits permit or refuse. They
do not watch.

**Rules:**

- [18.12-1] a limit MUST be shown to the person whose account it is, in plain
  words, with who set it and since when
- [18.12-2] the system MUST NOT report to whoever set a limit what the person
  does, reads, or writes. It MAY count the time that the limit is about, and
  both MUST see that number
- [18.12-3] a limit that ends a session MUST say so at least five minutes
  before, and MUST let the person save
- [18.12-4] setting, changing, or removing a limit MUST NOT change or remove a
  file of the account
- [18.12-5] a limit MUST NOT be set, changed, or removed without the privilege
  of §18.6. More than one person MAY have it
- [18.12-6] where limits are set, it MUST be said what they do not prevent,
  such as another system that is started from a stick

Not met ([18.12-1] to [18.12-6]): no edition has such limits.

#### No check of age or identity

STATUS: REQUIRED

The system never asks how old somebody is, and never asks for an identity
document. A website that asks is one thing, and a person can leave it. A
computer at home that collects such data about the people who use it, and hands
it to programs, is another. It goes around their privacy and their security,
and that is against what free software is for. A project that adds it because a
law asks takes part in that, and this one does not.

What is collected can be demanded, leaked, or used for something else, and what
was never collected cannot. This has happened: the Federal Trade Commission of
the United States charged Facebook and Twitter with using telephone numbers for
advertising that people had given to protect their accounts. [Facebook settled
in
2019](https://www.ftc.gov/news-events/news/press-releases/2019/07/ftc-imposes-5-billion-penalty-sweeping-new-privacy-restrictions-facebook),
and [Twitter agreed to a proposed settlement in
2022](https://www.ftc.gov/news-events/news/press-releases/2022/05/ftc-charges-twitter-deceptively-using-account-security-data-sell-targeted-ads).
Limits for a child are wanted, and need no such data. A parent sets what the
child may use, and nobody else learns of it. An age that the system hands out
does not protect the child. It tells every program that asks that a child is
there.

Companies that live from advertising have supported such laws. Meta said of the
first one in California, AB 1043, that it ["would centralize age verification
within app stores and operating systems, which Meta
supports"](https://wicks.asmdc.org/press-releases/20250909-google-meta-among-tech-leaders-and-child-advocates-voicing-support-wicks).
In 2026 it asked for laws that make stores check the age, and argued for the
check ["at the App Store/OS
level"](https://about.fb.com/news/2026/05/ai-age-assurance-teens/). It is also
the company that said in 2023: ["Age and location will be the only information
about a teen that we'll use to show them
ads."](https://about.fb.com/news/2023/01/age-appropriate-ads-for-teens/) That
was announced as a restriction, and it shows that age is used for advertising.
This project expects that an age which every computer hands out will end up in
advertising too, whatever a law says about its use. That is a judgment and not
a finding. `reference/no-age-checks.md` has
the whole case with its sources, and says what is not proven.

Other projects refuse too, and this one follows them. A developer of Artix
Linux wrote: ["We'll NEVER require any verification or identification from the
user."](https://forum.artixlinux.org/index.php/topic,9304.msg55607.html)
GrapheneOS says that it will ["remain usable by anyone around the world without
requiring personal information, identification or an
account"](https://www.privacyguides.org/news/2026/03/23/grapheneos-wont-implement-age-verification/).
[System76, which makes
Pop!_OS](https://system76.com/blog/post/co-and-ca-exempt-open-source-from-age-attestation/),
leaves such checks out, and helped to write the exceptions for open systems in
the laws of Colorado and California. That is the example to follow where a new
law is being written. [438 scientists who work on security and
privacy](https://csa-scientist-open-letter.org/ageverif-Feb2026) ask that such
checks not be introduced for now, and warn that with a check in the operating
system its makers "would gain even more control".

Parts that come from others can bring such a check. Since March 2026, systemd
has [a field for the day of
birth](https://github.com/systemd/systemd/pull/40954) in its records of users.
The change names laws about age as its reason, and AccountsService and the
desktop portal as related work. That is one more reason for §0.9, but leaving
out systemd is not enough.

**Rules:**

- [18.12-8] the system MUST NOT ask a person for an age, a day of birth, or an
  identity document: not when it is installed, not when an account is made, not
  when a limit is set for a child, and not later. No edition, profile, or
  setting MAY add the question
- [18.12-9] the system MUST NOT keep any of these about a person, and MUST NOT
  tell a program, a store, or a website how old a person is or to which age
  group the person belongs
- [18.12-10] a component that brings such a question, field, or interface MUST
  be built without that part. Only where this is not possible is the component
  left out. That it can set limits for an account is no reason to leave it out.
  A new release of a component that handles accounts, sessions, or portals MUST
  be looked at for this before it is taken
- [18.12-11] the project MUST NOT keep anybody from installing or starting a
  changed version of the system on a machine of their own, neither by technical
  means, Secure Boot included, nor by contract
- [18.12-12] a limit for a child MUST be set by what it permits: programs,
  kinds of content, and hours, and MAY also end on a named day. The age for
  which the makers of a program rate it describes the program, and MAY be
  shown and compared with a limit
- [18.12-13] a program in a sandbox, a store, and a website MUST NOT be able to
  read the limits of an account, because these tell nearly as much as an age.
  They learn only that something was refused.
- [18.12-14] the page that offers the system MUST say, before anything can be
  downloaded, that it is not offered in any place whose law requires a system
  like this one to ask for or check a person's age or identity. It MUST NOT
  find out where a visitor is
- [18.12-15] a program outside a sandbox SHOULD NOT be able to read these
  limits either. The one that applies a limit has to, and Flatpak does so with
  the rights of the account

Not met ([18.12-12]): no edition has a place where such a limit is set.

Not met ([18.12-13]): Flatpak keeps a program from the limits only as long as
the permissions of the program name neither the service that holds them nor the
whole system bus. With the second one, Flatpak filters nothing. Nothing in the
system refuses these two permissions yet.

These rules are about the system. What a person writes into a calendar, or
tells a website, is the person's own matter.

These rules hold for the system in every place, whatever the law there says. [A
law of
Brazil](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/Lei/L15211.htm),
in force since March 2026, makes operating systems find out the age of their
users and offer it to programs, and no exception for open systems was found in
it. Laws of at least three states of the USA ask for such a question.
[California](https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202520260AB1856)
(from 2027, since AB 1856 of 2026) and
[Colorado](https://leg.colorado.gov/bills/sb26-051) (from 2028) leave out
systems that everybody may copy, change, and pass on. In Colorado this holds
only where the provider does not hinder the installation of changed versions,
and [18.12-11] keeps to that.
[Illinois](https://www.ilga.gov/Legislation/PublicActs/View/104-0664) (from
2028) leaves nobody out: its law names every "commercial or non-profit entity"
that controls an operating system. Two bills in the Congress of the United
States, [S.
5090](https://www.govinfo.gov/content/pkg/BILLS-119s5090is/xhtml/BILLS-119s5090is.html)
and [H.R.
8250](https://www.govinfo.gov/content/pkg/BILLS-119hr8250ih/xhtml/BILLS-119hr8250ih.html),
ask for it too, and neither text has an exception for open systems. Neither is
law. This reading is not a lawyer's, and `reference/sources.md` leads to the
texts.

**Where a law demands such a check and leaves no exception, the project stops
offering the system there. It does not add the check.** Whoever wants one can
build it into a copy of their own, which the license allows. The license itself
shuts nobody out by place. The license of the kernel, for one, says to those
who pass it on: ["You may not impose any further restrictions on the
recipients' exercise of the rights granted
herein."](https://www.gnu.org/licenses/old-licenses/gpl-2.0.html)

Not decided: whether the law of Illinois reaches a project of one person.

## 19. Update lifecycle engine

STATUS: REQUIRED

### Core rule

An update does not modify the running system. It creates a new generation.

### 19.1 Core model

```text
update -> sources resolved -> closure taken from caches or built
-> new generation -> activation -> boot selection written
```

§0.8 defines what an activation does, in which order, what it must report, and
what a failed one leaves. §0.3 defines the names of the generations.

| program | what it does |
|---|---|
| `bin/activate` | makes a generation the running one. At boot it also starts the supervision tree, and prepares the root filesystem on the first boot of all |
| `bin/nextboot` | writes the boot selection, and removes old generations (§19.8) |
| `bin/dry-activate` | shows the phases of a switch. §0.8 says why it is not enough. It must be run from the new generation: the running one compares itself with itself |

These are an administrator's tools, and they are separate. The command that a
person uses is in §19.3. §9 defines the control center.

**Rule:**

[19.1-1] CURRENT_SYSTEM MUST be repointed atomically. POSIX `ln` does not
promise that, and `s6-ln` does.

### 19.2 Update sources

| source | what it updates |
|---|---|
| Nix | the kernel, drivers, libraries, system programs, and applications |
| AUR, converted (§4) | additional packages, built into the Nix store |
| Flatpak | sandboxed applications, on their own schedule |

§22.4 owns the order among them.

#### A machine without a network

**Rules:**

- [19.2-1] a person MUST be able to update a machine that has no network from a
  removable disk that another machine wrote. The signatures MUST be checked in
  the same way as those from the network. The disk is never trusted for itself
- [19.2-2] before it installs, it MUST show the version and the date of the
  release on the disk, from a statement that the release key has signed. The
  signatures of the packages do not contain a date. Where there is no such
  statement, it MUST say that the age is unknown. Where the release is older
  than what the machine runs, a person MUST confirm that they want the older
  one

Not met ([19.2-1], [19.2-2]): Nix can read packages from a folder, and nothing
here offers it.

### 19.3 Update pipeline

1. Nix evaluates the definition and builds the closure
2. the services are compiled into the generation's database
3. the conditions of §0.6 are checked. There is no further stage
4. a new generation exists

Flatpak is outside this (§0.12). A system update does not change its state and
does not repair it. §10 says when the two are reconciled.

#### The command that a person uses

The steps above take place where a release is made. A person at an installed
machine only fetches the result.

**Rules:**

- [19.3-1] an installed system MUST have one command that takes it to the
  newest published release of its edition, and one that goes back to an earlier
  generation, which the person picks from a list with the date and the release
  of each. Both MUST be usable by somebody who has never heard of Nix
- [19.3-2] a machine whose owner has not changed its definition MUST take the
  system exactly as it was published. The command MUST NOT evaluate or build
  anything there. What belongs to one machine is read when it starts (§17.9). A
  published system therefore carries the early drivers for every machine, like
  a medium ([5-3])
- [19.3-3] which release is the newest MUST be read from a statement that the
  release key has signed. It MUST name the release, its number, its date, the
  edition, the package set (§18.3), and the store path of the system. The
  command MUST refuse a statement for another edition or for a set that the
  processor cannot run
- [19.3-4] the command MUST remember the highest number that it has seen, and
  MUST refuse a lower one unless the person confirms it. It MUST say so when
  the newest statement that it can get is older than a time that the project
  declares. Otherwise whoever controls the network can hold a machine at a
  release with a known flaw, and nobody notices
- [19.3-5] before it changes anything, the command MUST show the release, its
  date, what its notes ask a person to do ([14-9]), and how much it will load
  and store. Then the person confirms, or has said in the call that no question
  is wanted
- [19.3-6] unless the person asks for a switch of the running system, the new
  generation MUST wait for the next start. Nobody loses a session to an update
  then, and the test of §19.7 judges the whole system, with its kernel
- [19.3-7] wherever the command stops, by a fault, a full disk, a lost network,
  or a loss of power, the machine MUST keep running and starting what it did
  before. The command MUST say at which step it stopped, and MUST continue when
  it is called again
- [19.3-8] where the system in use was not published by this project, the
  command MUST say before the person confirms that the published one lacks what
  they changed

Not met ([19.3-1]): the command `saxum-update` exists and has been tested with
two stores and real keys. No place for releases has been chosen, so it cannot
fetch one yet.

Not met ([19.3-2]): the command fetches a signed release and never evaluates or
builds there, which the test of [19.3-7] runs. That a published system starts
on a machine other than the one that made it has not been tried.

### 19.4 Failure handling

| what fails | what happens |
|---|---|
| evaluation, build | no generation is created |
| activation | §0.8 |
| boot | the machine returns to FALLBACKBOOT (§19.7) |
| Flatpak | only the application is affected |
| AUR conversion | the next source of §22.4, or the package is left out |

### 19.5 Design goal

An update assembles a new system from checked and cached parts. It does not
rebuild the whole operating system.

### 19.6 Update failure guarantees

- a failed update changes none of the references of §0.3. That protects the
  system's identity and not its availability (§0.8)
- an update that does not pass the test of §19.7 is returned from without a
  person. A BIOS machine needs [19.7-36] for that
- an update that was CONFIRMED and is later found to be wrong is not returned
  from automatically. A person selects the older generation

### 19.7 Rollback integration

A *rollback* is the selection of FALLBACKBOOT at boot. It is a safety switch.
It does not merge states and is not part of an update.

#### Confirmation

A new generation gets one start. It becomes the standing default when that
start has passed the test below.

1. an operator writes NEXTBOOT. The boot selection offers that generation at
   the next boot, and FALLBACKBOOT at every boot after the test has given its
   verdict
2. the generation boots, and the confirmation test runs
3. if the test passes, the generation is recorded as CONFIRMED and is offered
   at every boot
4. if it does not pass, nothing is written. The next boot is FALLBACKBOOT.
   [19.7-33] has the one exception

A restart by [19.7-4], [19.7-25] or [19.7-26] does not use up that one start.
The generation is tried again, so a machine that hangs once does not go back
without showing whether the update works. [19.7-29] is what ends such a trial.

The return is prepared before the new generation has run at all. A crash, a
hang, and a loss of power therefore all end the same way at the next start, and
nothing depends on the generation that failed. A machine that hangs does not
start again by itself. The rules about the watchdog below are for that.

#### The confirmation test

**Rule:**

[19.7-17] The test MUST NOT pass before all of these have held for a time that
the implementation declares:

- the root filesystem is mounted and writable
- every ESSENTIAL service (§0.7) is ready
- a person is offered a way to log in: the login screen or a session on a
  desktop edition, the remote or the text login on the server. That does not
  show that a password is accepted (§23.8, C5)

**Rules:**

- [19.7-1] the test MUST run without a person and MUST NOT need a network. A
  machine that is offline has not received a bad update
- [19.7-2] a program that crashes and starts again MUST NOT pass the test
- [19.7-3] a service that is not ESSENTIAL MUST NOT fail the test. One broken
  printer service does not undo an update. It is reported (§9.2)
- [19.7-4] a kernel panic MUST restart the machine after a declared delay, so
  that a machine nobody sits at returns too
- [19.7-5] the next person who logs in MUST be told that the machine went back,
  on every edition. The log MUST name the generation that failed
- [19.7-6] a return MUST NOT change NEXTBOOT or any generation. The failed one
  can still be selected and examined
- [19.7-7] where NEXTBOOT and FALLBACKBOOT are one generation, as after an
  installation, there is nothing to return to and it MUST always be offered
- [19.7-8] an operator MAY confirm a generation by hand, and MAY withdraw that
- [19.7-30] a deployment MUST be able to name further services that have to be
  ready before the test passes, such as the database that a server exists for.
  [19.7-3] does not apply to these
- [19.7-31] a deployment MUST be able to require that a person confirms each
  new generation. Until then the next start is FALLBACKBOOT, and the status
  report MUST say that a confirmation is missing. [19.7-26] does not restart a
  machine that only waits for this
- [19.7-25] where the machine has a *watchdog*, a clock in the hardware that
  restarts it when no program resets the clock in time, every start MUST run
  under it, from the first moment at which the initramfs can start it until the
  test has passed. A hang then leads to a restart without a person. The
  watchdog MUST NOT run out while a shell is open for a repair
- [19.7-26] when the test has not passed within a declared time, the machine
  MUST restart, if another generation is offered next and nobody has logged in.
  Where the next start would be the same generation ([19.7-7]), it MUST NOT,
  because it would restart without end. The declared time MUST be longer than
  the time for which [19.7-17] requires the conditions to have held, or the
  test could not pass and every update would go back
- [19.7-27] the status report (§9.2) MUST say whether the machine has a
  watchdog. Without one, a person has to switch it off and on after a hang, and
  the user guide (§14) MUST say so
- [19.7-28] after a return to an older generation, the status report MUST name
  the published flaws ([18.5-3]) that it has and that the newer one had
  corrected
- [19.7-29] when a generation has failed three times in a row to reach the
  login, CONFIRMED or not, the machine MUST start FALLBACKBOOT once, if that is
  another generation and the firmware, or on a BIOS machine the bootloader of
  [19.7-36], can hold the selection for one start. In every other case, and
  when that one fails too, the boot menu MUST wait without a time limit and say
  why. A disk that begins to fail can break a system that worked. A start that
  ends before the initramfs runs is not counted, since the bootloader keeps no
  count. There a person selects FALLBACKBOOT in the menu
- [19.7-32] from the menu that waits, a person MUST be able to start every
  entry. A start that a person chose, and a start that reaches the login, MUST
  set the count back to zero
- [19.7-33] while the machine waits for the passphrase or the recovery key of
  its disk, the time of [19.7-26] MUST NOT run, and the watchdog MUST NOT run
  out. A start that ends there MUST NOT count for [19.7-29]. The first one MUST
  NOT use up the one start that a new generation has on trial, since its owner
  may just be away. A second one in a row MUST use it up, because an update can
  also break the screen or the keyboard at this question

The firmware of a BIOS machine cannot hold a selection for one start.

- [19.7-36] on a BIOS machine the bootloader itself MUST hold the selection for
  one start. It MUST erase it before it starts the kernel, and MUST NOT change
  the structure of a filesystem for that
- [19.7-37] until the bootloader can do that, the menu of a BIOS machine MUST
  be shown for at least five seconds. The new generation is the default there.
  Its initramfs MUST make FALLBACKBOOT the default again, after the passphrase
  of the disk was accepted and before it mounts the root filesystem. Where the
  start before this one ended at that question, it MUST do so before it asks
  ([19.7-33]). The test makes the new one the default for good

When the kernel fails before the initramfs has come that far, [19.7-37] does
not help. A person selects FALLBACKBOOT in the menu then.

Not met ([19.7-36], [19.7-37]): on a BIOS machine the new generation stays the
default, whether it works or not. Limine never writes to a disk there. A change
to it is offered to its makers first.

Not met ([19.7-5], [19.7-17], [0.3-6], [19.7-25] to [19.7-33]): the test looks
at the login only. It checks neither the root filesystem nor the ESSENTIAL
services. On the server only the status report says that it went back, and the
person who logs in is not told. On the desktop a notification says it, and it
says the update did not start even when somebody chose the fallback in the
menu.
The fallback is written from the generation that started before, and nothing
records a confirmation, because nothing asks for one. No program opens a
hardware watchdog, and the trial keeps no count of failures.

Not decided: what happens when the login screen works and the desktop behind it
does not. The test passes then, and a person has to select FALLBACKBOOT.

A CONFIRMED generation is one that worked. It is not evidence that the
generation is trustworthy: a compromised system passes this test.

#### Writing the boot selection

**Rules:**

- [19.7-10] the boot filesystem MUST be identified by its declared label. If it
  is not found, the write MUST be refused
- [19.7-11] the menu MUST be replaced atomically
- [19.7-34] after every single write of an update, the boot filesystem MUST
  still be able to start the generation that it started before, also when the
  disk carries out its writes in another order. Each step MUST be flushed to
  the disk before the next one, and the space of a replaced file MUST NOT be
  used again before the new name is on the disk. A test MUST record the writes
  and MUST read the filesystem back as it is after each of them. The bootloader
  of a BIOS machine is the exception that is described below
- [19.7-35] the confirmation MUST name the generation that was tested. Another
  one that was installed while the first was waiting for its test MUST stay
  unconfirmed until it has passed the test itself. Two updates MUST NOT mix:
  under one lock an update MUST read once which generations it is about, and
  MUST write everything from that. A confirmation MUST make its comparison
  under the same lock. Whoever changes NEXTBOOT MUST write the boot filesystem
  afterward
- [19.7-18] on a UEFI machine an update MUST also replace the bootloader with
  the one of its generation. On every machine the status report (§9.2) MUST say
  when the one on the disk is older
- [19.7-19] an update MUST replace the bootloader and its menu so that at every
  instant a matching pair can start the machine. Under Secure Boot the
  bootloader refuses a menu that does not match (§18.10). This MUST be tested
  by stopping the machine between the writes
- [19.7-20] the previous pair MUST stay until the new one has started the
  machine once
- [19.7-22] on a BIOS machine an update MUST NOT replace the bootloader. A
  command that a person starts MUST do that, and MUST first say that the power
  has to stay on. The bootloader has two halves there: `limine-bios.sys` on the
  boot filesystem, and the part that `limine bios-install` writes outside every
  filesystem. They start only together, so a power cut between the two writes
  leaves a machine that does not start
- [19.7-12] a system that is only ever activated never writes the selection,
  and has no rollback. Deploying MUST be both operations (§0.3)

Not met ([19.7-34], [19.7-35]): the definition of the system has both, and its
tests pass, in virtual machines too. No system was built from it yet, and two
real updates at once have not been tried.

NEXTBOOT and FALLBACKBOOT share the bootloader, the menu, and the boot
filesystem. When one of these is damaged, neither generation starts. The live
medium is what has to repair it ([5-5]).

Not chosen: two pairs side by side on a BIOS machine. Limine would allow it.
Its first half tries one partition after the other until it finds the matching
second half, and one write of the boot sector could switch from one first half
to another. That needs one more partition on every disk, and a program of this
project that writes boot sectors, for a kind of machine that is no longer made.

#### Choosing what to return to

**Rules:**

- [19.7-13] the target is FALLBACKBOOT. It MUST NOT be CURRENT_SYSTEM, and MUST
  NOT be "the one before", counted by position. A generation that was activated
  and never booted can have a kernel that does not start
- [19.7-14] a rollback MUST be made by selecting FALLBACKBOOT at boot.
  Activating an older generation does not replace the running kernel, and a
  NEXTBOOT write is not a rollback and MUST NOT be described as one
- [19.7-15] a tool that writes NEXTBOOT from a CONFIRMED generation to leave it
  makes that generation the fallback. Such a tool MUST say so and ask before it
  proceeds

Not met ([19.7-15]): the deployment tool's rollback option does this without
asking.

Not met ([19.7-14]): the deployment tool activates the older generation, sets
NEXTBOOT, and calls this a rollback.

#### What a rollback does not do

- **Flatpak applications**: are not reversed, and may not work with the older
  system. §10 reconciles them after the boot
- **a person's files**: are left as they are. Restoring them is a separate
  choice (§24.5)
- **a compromised system**: is not repaired. Whoever controls the running
  generation can also change the fallback, its copy on the boot filesystem, and
  the menu. §18.5 states what closing that would take

**Rule:**

[19.7-16] Where a new version of a service changes its stored data so that the
older version cannot read it, the update MUST say so before it is activated,
and a copy of that data SHOULD be kept until the generation is CONFIRMED. The
menu that performs a rollback cannot warn anybody.

**Rule:**

[19.7-21] After a rollback the status report (§9.2) MUST name each service
whose data its older version cannot read. While there is one, the rollback MUST
NOT be called complete.

**Rules:**

- [19.7-23] a service whose stored data changes its form with its version MUST
  declare where the data lies, and which versions can read it
- [19.7-24] while [19.7-21] names a service, the system MUST offer to bring
  back the copy that [19.7-16] asks for. It MUST first say when the copy was
  made, and that everything written since then is lost. A person starts this.
  Where no copy was kept, it MUST say so before the older generation starts

Not met ([19.7-16], [19.7-21], [19.7-23], [19.7-24]): nothing declares or
reports such a change.

#### Order of a rollback

1. select the generation at boot (§5.1)
2. restore a filesystem checkpoint, if wanted. §24.5 limits it to the system,
   and §27.8 defines it
3. reconcile Flatpak, if needed (§10)

§27.4 defines the durable record that a rollback leaves.

### 19.8 Storage impact

Every update adds a generation. They stay until the retention policy removes
them, and a removed generation cannot be returned to.

#### Retention

The policy is one number, declared when the system is built: how many entries
each of the three system profiles keeps, beyond the generations that are never
removed. The oldest go first. Age plays no part.

**Rules:**

- [19.8-1] the policy MUST be declared. If generations are to be kept without
  limit, that MUST be recorded as the decision
- [19.8-2] FALLBACKBOOT is what makes recovery possible, whatever the number. A
  system that has replaced a CONFIRMED generation MUST have one
- [19.8-3] retention MUST NOT be used as a way to save space. It protects the
  ability to recover
- [19.8-4] CURRENT_SYSTEM, NEXTBOOT, and FALLBACKBOOT MUST NOT be removed,
  whatever the number says. They can all be one generation
- [19.8-5] a generation MUST be removed only when it is proved not to be one of
  the three. Where that cannot be proved, nothing is removed and the tool says
  so
- [19.8-6] a failure to remove one costs disk space. It MUST NOT block an
  activation, a rollback, or a boot
- [19.8-12] a person who may change the system MUST be able to keep a
  generation, with a name and a reason. The number MUST NOT remove it. The list
  of generations MUST show which ones are kept, by whom, and how much space
  each holds alone
- [19.8-13] a removal MUST take the entry in the boot menu away first, then the
  checkpoints, and last what keeps the closure in the store. An interruption
  then leaves something to clean up, and never an entry that cannot start
- [19.8-14] while the status report lists a fault of the store or of a disk, or
  a boot file that somebody changed, the system MUST NOT delete a generation or
  a checkpoint by itself. The oldest one may be the last good one. When the
  disk is too full for that, builds and updates MUST stop, the report MUST say
  so, and a person decides what goes. A person who may become root MUST be able
  to mark a fault as seen. The mark MUST be recorded, as in [9.2-17], and the
  fault then holds nothing back
- [19.8-15] when such a fault is first listed, the logs that exist MUST be
  copied once to a place where they are not replaced, within a declared size.
  They may be the only explanation. The limits of [3.8-16] stay in force

Not met ([19.8-12] to [19.8-15]): nobody can keep a generation, and
the list does not exist. Nothing looks at the faults before it deletes.

Not met ([19.8-5], [19.8-10]): the older entries are removed without a
comparison with these three, and a failure is passed over in silence. Nothing
removes old entries of a person's own profile.

#### When the disk is full

**Rules:**

- [19.8-7] removal MUST NOT be triggered by a lack of space. A full disk is
  when somebody is most likely to need an older generation
- [19.8-8] an automatic path MUST NOT run a collection that deletes
  generations. `nix-collect-garbage -d` and `--delete-older-than` do so without
  a warning. Plain `nix-collect-garbage` does not
- [19.8-9] a build that cannot get enough space from a plain collection MUST
  stop

#### What keeps a generation

| held by | what it holds |
|---|---|
| the `activated` profile | ACTIVATION_HISTORY |
| the `nextboot` profile | NEXTBOOT, and earlier ones |
| the `fallbackboot` profile | FALLBACKBOOT, and earlier ones |
| the links `current-system` and `booted-system` in the gcroots | the running and the booted generation |
| each user's own profile | the packages that person installed |

A generation that none of these names can be collected at any time.

The NEXTBOOT write applies the number to the three system profiles and then
collects. Nix never removes the current entry of a profile by count, which is
what protects NEXTBOOT and FALLBACKBOOT. A machine whose boot selection is no
longer written stops reclaiming space.

**Rules:**

- [19.8-10] users' own profiles MUST have a retention policy too. The NEXTBOOT
  write does not apply it
- [19.8-11] the build MUST keep what is needed to build each generation again
  (`keep-outputs`, `keep-derivations`). A package built here is in no public
  cache, and losing it means compiling it again

Not decided: what applies the policy to users' own profiles, and whether a user
can choose the number.

How much space this takes depends on how different the generations are, and not
only on how many there are.

### 19.9 Design goal

An update creates a new version of the operating system beside the old one. It
does not modify the old one.

### 19.10 What a generation says about itself

A person asks three things about a system: what is running, what changed since
it last worked, and whether exactly this can be built again.

**Rules:**

- [19.10-1] a generation MUST contain the revision of the system definition
  that it was built from, and those of its inputs. Where it was built from
  changes that were not recorded, it MUST say that instead
- [19.10-2] the list of generations (§19.8) MUST show for each one when it was
  built, its revision, when it last ran (§0.3) or that this is no longer known,
  and whether it is CONFIRMED
- [19.10-3] the system MUST be able to show what differs between two kept
  generations: which programs were added, removed, and changed, with their
  versions

Not met ([19.10-1] to [19.10-3]): the running system names no revision. Its
`os-release` has the same build identifier for every build.

### 19.11 A start that keeps nothing

A person can try a driver, a setting, or a program that may not work, and after
the next start it never happened. A guest can use the machine, and a
damaged system can be looked at without changing it. The disks are only read,
and what is written goes to memory. The live medium works in this way already.

**Rules:**

- [19.11-1] a person MUST be able to start any kept generation so that nothing
  which is written during that session is there after the next start
- [19.11-2] in this mode the disks of the machine MUST NOT be written to. That
  includes the boot filesystem, the swap area, and what a filesystem repairs by
  itself when it is mounted. The kernel MUST refuse writes to the disk itself,
  since a filesystem that is mounted read-only does not stop every one. A
  removable disk that the person chooses for saving is not one of these disks
- [19.11-3] the desktop MUST show during the whole session that nothing will be
  kept, and MUST offer to save files on a removable disk
- [19.11-4] it MUST work with every filesystem that can hold the root
- [19.11-5] such a start MUST NOT confirm a generation (§19.7), and MUST NOT
  count as its last run
- [19.11-6] the description of this mode MUST say what it does not do: a
  program that means harm and gets the rights of root can still write to a
  disk, and a change of firmware stays
- [19.11-7] a deployment MUST be able to leave this mode out of the menu. Where
  a record of events is required (§18.10.1), it MUST be left out, or the record
  MUST go to another machine ([18.10.1-18]). The record would otherwise end
  with the session. Such a session MUST NOT start until that machine answers.
  While it waits, the screen MUST say for what, and MUST offer to restart. The
  person MUST be told when that machine stops answering, because what was not
  sent by then ends with the session

Not met ([19.11-1] to [19.11-7]): only the live medium starts in this way.

Not decided: how what was done in such a session can be kept after all. That
needs an early boot which reads the records of §27.4 ([27.10-2]).

## 20. Hardware enablement + driver policy

STATUS: REQUIRED

### 20.1 Core principle

Hardware support is part of the generation. The kernel is Linux with the
CachyOS patches, compiled from a pinned source for one family of processors
(§3, §18.3).

The system is installed on machines that were unknown when it was built.

**Rule:**

[20.1-1] A generation MUST carry what a machine needs to start, for every
machine it is installed on. §5 says how that is done for a medium and for one
machine's own generations, and §17.6 what the installer finds out.

Not met ([20.1-1]): the list of early drivers is written by hand, and the
installer does not determine the devices.

### 20.2 Driver model

Each generation defines its graphics driver (§20.3), its network stack (§20.7)
and its audio stack (§20.6).

**Rule:**

[20.2-1] Drivers are built or fetched by Nix. They MUST NOT be installed from
outside the generation or managed by another package system.

### 20.3 NVIDIA stack

§3.6 selects the driver. It is pinned with the generation and configured for
Wayland when the system is built, with kernel mode setting and the framebuffer
device.

**Rules:**

- [20.3-1] the driver names its libraries by absolute path. If a library moves
  and that name does not follow, the driver is installed and cannot be used,
  and nothing shows the difference. The build MUST check that every such path
  exists
- [20.3-2] the search path for drivers names a directory for 64-bit and one for
  32-bit programs. The generation MUST create both. Without the second, Steam
  does not start
- [20.3-3] every search path that the system sets MUST have each of its entries
  checked, where the path is set. A check in a program that uses the path sees
  only the entries that this program reaches
- [20.3-4] the driver MUST save the graphics memory before the machine sleeps
  and restore it afterward. Without that the desktop comes back damaged
- [20.3-5] a change of driver MUST lead to a reconciliation of Flatpak
  applications (§10). They need user libraries that match it

Not met ([20.3-4]): no edition carries the driver yet, and sleep with it has
not been tried on real hardware.

Not met ([20.3-1], [20.3-3], [20.3-5]): the test of the driver's paths is not
part of a build and does not read the path inside the driver's own file. No
search path is checked where it is set. Nothing reconciles Flatpak
applications.

### 20.4 Firmware

**Rules:**

- [20.4-1] every generation MUST carry the kernel's firmware collection
- [20.4-2] a generation with the open NVIDIA driver MUST carry that driver's
  firmware too. The driver cannot start the card without it
- [20.4-3] firmware that the kernel loads into a device MUST come from the
  system closure, or be fetched during the build by a fixed digest
- [20.4-4] a generation MUST carry the corrections (microcode) for every
  processor that its package set runs on, and the kernel MUST load them before
  any service starts. Many machines never get them from the maker of the
  mainboard
- [20.4-5] the status report (§9.2) MUST show which version the processor runs,
  and what the kernel says about each known flaw. The report of §18.10 MUST
  have the same
- [20.4-6] a desktop edition MUST be able to show whether the maker of the
  machine has published newer firmware for it, and to install that. A person
  starts both, because the question tells a company which machine this is
  ([18.11-1]). It MUST say beforehand that a loss of power can damage the
  machine for good, and MUST NOT install on battery. It MUST refuse a file
  whose signature by the maker is missing or wrong, because forged firmware
  survives a new installation. The next start can ask for the passphrase of the
  disk ([25.9-10]), and it MUST say that too
- [20.4-7] a generation MUST also carry what the kernel asks for by name and
  its firmware collection lacks, as far as that may be passed on. Two of these
  decide whether a portable computer is of use: the table of radio rules
  (`regulatory.db` with its signature), and the firmware for the sound of
  Intel's processors (SOF)
- [20.4-8] the build MUST compare the names that the kernel's modules ask for
  with the files that the generation carries, and MUST list what is missing.
  Before a release somebody MUST look at each name that is new on this list. A
  missing file produces one line in the kernel's log, and a device that seems
  broken
- [20.4-9] the running kernel MUST find these files, which is more than that
  they are there. The status report (§9.2) MUST read where the kernel looks,
  and MUST report a fault when nothing is found at that place. A virtual
  machine asks for almost no firmware, so one that works shows nothing about
  this
- [20.4-10] a driver that the initramfs loads MUST find its firmware in the
  initramfs. The place on the root filesystem does not exist yet, and most
  drivers ask only once

Not met ([20.4-5], [20.4-6], [20.4-8]): the status report shows the version of
the microcode and what the kernel says about each known flaw of the processor,
and the report of §18.10 does not exist. No edition has `fwupd`, the usual
program for the firmware of the maker. No build compares the names.

### 20.5 Fallback graphics model

If the graphics driver fails, the session ends and a person works from the text
console (§6.5). This is a failure of the session and not of the system.
Anything may be diagnosed there. The repair is a new generation or a rollback,
and not a change to the running system.

The kernel's simple framebuffer shows that console only where no graphics
driver has loaded. A driver that loads takes the screen over for good, and
whether the console is visible afterward depends on that driver ([6.5-5]).

#### A card without a working driver

**Rules:**

- [20.5-1] a desktop edition and its live medium MUST still show a desktop. The
  processor draws it then, on the simple framebuffer, and it is slower
- [20.5-2] such a session MUST tell the person that the card is not in use, and
  why

- [20.5-3] the boot menu of a desktop edition and of its live medium MUST have
  an entry that starts the same system without the driver of the graphics card.
  Its name MUST say in plain words what it is for. Most black screens come from
  a driver that loads and then fails, and not from one that is absent
- [20.5-5] a start through this entry MUST NOT make a generation CONFIRMED
  (§19.7). The driver was not tried, and a new system whose screen stays black
  would become the one that starts by default
- [20.5-4] before each release that entry MUST be started on hardware, once for
  each maker of graphics cards that the edition supports

Not met ([20.5-4]): nobody has started the entry on hardware.

KDE Plasma shows its desktop without a driver for the card. The compositor of
XFCE, `xfwl4`, refuses a card that only the processor draws for, and the screen
stays black. The same happens in a virtual machine without 3D graphics. Its
makers have declined to change that, so XFCE carries a patch. Both were seen in
virtual machines with older images of the editions.

#### Two graphics cards

Many processors contain a graphics card of their own, so a computer with a
separate card has two. The kernel numbers them in the order in which it finds
them. A login screen that takes the first one can stay black while the screen
is connected to the other.

**Rules:**

- [20.5-6] the login screen and the desktop MUST appear on every connected
  screen, whichever card it is connected to. No setting of the firmware may be
  needed for this
- [20.5-7] a program MUST find a card by where it is in the machine, or by
  asking which one has a screen. It MUST NOT use the kernel's number for it

Not met ([20.5-6]): never tried. The virtual machines have one card.

### 20.6 Audio hardware model

§3.7 defines the audio stack, and §25.6 the path to realtime priority.

A receiver for surround sound is often connected by an optical cable. That
cable carries two channels, or six that were compressed first. A receiver also
needs a moment to recognize the signal, and when the output was switched off in
a pause, the beginning of the next sound is lost.

**Rules:**

- [20.6-1] a person MUST be able to choose, in the settings of a desktop
  edition, each output and input that a sound card has, and the form in which
  it is used. For a digital output that includes surround sound compressed as
  AC-3. The choice MUST survive a restart
- [20.6-2] a person MUST be able to keep an output switched on in pauses, for
  that output alone

Not met ([20.6-1], [20.6-2]): nothing in an edition compresses sound for such
an output, neither desktop has the second setting, and no sound card outside a
virtual machine has been tried.

### 20.7 Network hardware model

| part | role |
|---|---|
| NetworkManager | decides which network to use, and connects |
| wpa_supplicant | joins Wi-Fi networks. iwd is the named alternative |
| the message bus | how the desktop and `nmcli` reach NetworkManager (§2.1) |
| polkit | who may change a connection |

The build layer offers two others. `netif` fixes one interface when the system
is built, which cannot join a new network. `eiwd` runs iwd by itself, and
NetworkManager wants to manage that too. Both are declined.

**Order of start**: device events settled, then the message bus, then
NetworkManager. The order is compiled (§3.2.6).

#### When it fails

`nmcli` and the text console remain. A connection made there by hand is
allowed, for example to fetch a repair. It is not part of the system
definition, and it stays until somebody removes it (§25.8).

Services start in a fixed order. Whether a network appears depends on cables,
radio, and other people's servers, and no generation can promise it.

### 20.8 Firmware management

Two kinds of firmware exist:

- **device firmware**: loaded by the kernel into a device. It is part of the
  generation (§20.4)
- **platform firmware**: the vendor's, on the mainboard. It is outside this
  system (§0.12). A generation does not contain it, and a person can update it
  ([20.4-6])

A running system can prepare an update of the platform firmware, which the
firmware then applies at the next start. That works with any bootloader and
needs a small signed companion program, and has to write a UEFI variable
([5.1-6]).

Which edition offers it is in [20.4-6].

**Rule:**

- [20.8-1] where Secure Boot is on, the companion program MUST be signed with
  the owner's key, like the bootloader (§18.10)

Not met ([20.8-1]): nothing prepares such an update.

### 20.9 Driver compatibility model

**Rule:**

[20.9-1] The build MUST fail if a kernel module does not build for the kernel
of its generation or cannot be registered with it. The build does not imitate
hardware. A driver that builds and then fails on a machine is answered by
rollback (§19.7).

### 20.10 Design goal

Hardware works, or the generation is rejected when it is built. Nobody repairs
drivers by hand. The build proves that the parts fit together. It cannot prove
that they work on a given machine.

## 21. Performance model

STATUS: REQUIRED

**Rule:**

[21-1] Work on performance MUST NOT change what the system does.

### 21.1 Realistic update behavior

A generation always builds its own service definitions, logger definitions, and
service database. They are unique to it, no cache can hold them, and making
them is quick. A software package comes from a configured cache if one has it,
and is compiled otherwise (§3.3).

**Rule:**

[21.1-1] A statement about how much an update builds MUST count the software
compiled and not the number of build steps, because service definitions are
steps too.

### 21.2 Design implication

Nix costs time when a generation is built, and none while it runs. The service
graph is compiled in advance (§3.2.6), so nothing is resolved at runtime.

### 21.3 Profile-based performance modes

There are none. A profile is a preset of the installer (§8.1) and sets nothing
on a running system. What influences performance are these parts:

| part | what it does, and when |
|---|---|
| GameMode (§7.1) | while a game runs, gives it priority for the disk and keeps the screen on. It is meant to raise the processor governor, and does not yet |
| rtkit and PipeWire (§25.6) | realtime priority for audio |
| the NVIDIA driver (§3.6) | display, compute, and video encoding |

#### Defaults that differ from the kernel's own, or were kept after
consideration

| setting | value and reason |
|---|---|
| processor governor | the kernel's. A fixed "performance" setting uses more power and gains little here |
| TCP congestion control | BBR with the `fq` queue. Streaming is a steady upload into a narrow link, which the usual default handles worst |
| process numbers | the largest range. The usual one is used up within minutes by a large build |
| length of message queues | §1 |

**Rule:**

[21.3-1] A changed default MUST be recorded with the reason and the workload it
serves.

WHAT "OPTIMIZED" MEANS for a package of this system:

**Rules:**

- [21.3-2] a compiler setting that differs from the package set's own MUST have
  been measured on the kind of machine it is for. One that gains nothing there
  MUST be removed
- [21.3-3] such a setting MUST NOT remove a protection that §18.8 requires
- [21.3-4] a package that is built without the settings of the others MUST be
  recorded with the reason
- [21.3-5] before a setting is measured, it MUST be written down which gain is
  enough to keep it

Not met ([21.3-2], [21.3-5]): no setting has been measured.

### 21.4 Resource isolation model

This system does not divide processor time, memory, or graphics between
services and applications. It therefore does not promise that background
services leave a game alone, or that a stream has priority. Realtime audio is
the exception (§25.6).

| resource | why not |
|---|---|
| processor | the kernel has the control. No part of this system hands it to a session or a service |
| graphics | the kernel has no such control for the work a graphics card does. It has one for its memory, which is not used here |

**Rule:**

[21.4-1] A limit MUST name where the work happens and not only the process it
is set on. Work that a service does for a client is not covered by the client's
limit. The limit is accepted, has no effect on that work, and nothing reports
it.

[21.4-2] A text of this project MUST NOT call this system real-time. A
statement that a program waits no longer than some time MUST name the kernel,
the machine, the work that ran beside it, and the longest time that was
measured.

Not decided: whether to promise any of this. The first part of the system that
hands out processor control reopens the question.

### 21.5 Performance regression handling

Nothing detects a loss of performance automatically. A person who notices one
can return to the earlier generation (§19.7).

### 21.6 Design goal

An update changes performance only by changing the software. A generation has
the same software, versions, and services every time, and a rollback brings
them back.

### 21.7 What an idle machine costs

**Rules:**

- [21.7-1] a program or a service that this project adds MUST wait to be told
  of a change, wherever the kernel, the supervisor, or the message bus can tell
  it. It MUST NOT ask on a timer
- [21.7-2] a service that has nothing to do MUST NOT use processor time that
  can be measured. An exception MUST be recorded with its reason
- [21.7-3] a program that this project writes MUST NOT draw while nothing
  changes or while its window cannot be seen, and MUST follow a person's
  setting for less motion
- [21.7-4] an index of what is in a person's files MUST be off until the person
  turns it on. Finding a program, a setting, or a file by its name MUST work
  without it
- [21.7-5] a service that the desktop can be used without MUST NOT delay the
  login screen or the desktop. It starts beside them or after them. The audit
  rules are the one exception, because [18.10.1-2] orders them first

Not met ([21.7-1], [21.7-4]): the control center's page and its panel applet
ask on a timer (§9.2). KDE's index of files is not configured, and it reads
their contents by default.

## 22. Migration strategy (windows / macOS transition model)

STATUS: VISION (A product in its own right, with its own UX.)

### 22.1 Core objective

A person coming from Windows or macOS could move here without knowing Linux.

### 22.2 Migration principle

They would install the system, log in, and continue working.

### 22.3 Data migration model

A guided import would bring over documents, the desktop, browser profiles, and
media, and put each where this system keeps such things.

### 22.4 Application migration model

STATUS: REQUIRED, NOT BUILT (The order below already binds §3.4, §4, and §19.)

#### The sources, in the order in which the system prefers them

1. an optimized build: one that this project compiled for the machine's
   processor, or one made elsewhere, from a cache that §18.2 trusts
2. the ordinary Nix package, or an AUR package converted to Nix (§4)
3. Flatpak (§3.4.1), from Flathub
4. otherwise the program is not available

The first two become part of a generation. Flatpak is outside it.

Flatpak is a full alternative and not only what is left when the others fail.

**Rules:**

- [22.4-1] where a graphical program exists as a Flatpak too, the person MUST
  be offered both. The order decides only which one is selected in advance
- [22.4-2] the catalog of §22.7 MAY select the Flatpak for a program, and MUST
  then record why. Good reasons are that its authors support nothing else, or
  that security fixes reach it sooner
- [22.4-3] a web browser and a mail program MUST NOT be compiled by this
  project while the project promises no time for fixes (§18.5). The build that
  its authors make, or its Flatpak, is used. For every other program that opens
  files from strangers, the catalog of §22.7 MUST say whether this project
  compiles it

The desktops use two browser engines as libraries, `qtwebengine` and
WebKitGTK. They are libraries and not browsers, so [22.4-3] does not forbid
compiling them, and nobody publishes a build of them that fits this
system, so this project compiles them and a fix for them arrives with the
next release. A program that opens pages from strangers with one of them
counts as a browser, and [22.4-3] forbids compiling that program.

Proton and Wine run Windows programs (§7.1). They are not a source of Linux
software and have no place in this order.

§18.3 says how an AUR package is built.

Not met ([22.4-1], [22.4-3]): no edition offers a Flatpak, and the catalog does
not exist. The browser is the build of its authors, and no edition has a mail
program.

### 22.5 User workflow continuity

The Steam library, the scenes of OBS, and the sessions of the browser would
still be there.

### 22.6 File system transparency

A person would see Documents, Downloads, and Pictures, and no mount points or
system directories.

### 22.7 Application Discovery model

STATUS: REQUIRED, NOT BUILT

Every desktop edition has one store, in which a person finds, installs,
updates, and removes programs without a terminal.

**Rules:**

- [22.7-1] a program MUST appear once, with its sources as a choice (§22.4).
  For each source the store MUST say who built it, whether it is confined
  (§18.4), and whether it is older than a version that fixes a known flaw
- [22.7-2] an optimized build or a Nix package MUST be added to the machine
  declaration (§17.9), and the system builds or fetches it as a new generation
  and changes to it. No restart is needed for a program, and the store says
  when one is
- [22.7-3] a Flatpak MUST be installed by Flatpak, for one person or for the
  whole machine
- [22.7-4] adding to the machine MUST need the privilege of §18.6. A person
  without it MUST still be able to install a Flatpak for themselves
- [22.7-5] the desktop MUST stay usable during an installation, and one that
  fails MUST leave the running system as it was
- [22.7-6] the store MUST NOT write to the Nix store except through the Nix
  daemon
- [22.7-7] the catalog MUST say what is known to work here. The words "Nix",
  "generation" and "AUR" MUST NOT appear in it (§17.8)
- [22.7-8] a program that cannot run on this machine's processor MUST NOT be
  offered, and a person who looks for it MUST be told why

#### What a person gets

A program can be of no use without something else, above all a game. The store
says that before it offers a button.

| kind | what it is | where the files come from |
|---|---|---|
| complete | everything is free, and may be passed on in any way | a package. It can be on a medium |
| free of charge | everything is there. The owner lets others pass it on, but not sell it | a package, never on a medium |
| from its makers | everything is there, and only its makers may pass it on | the person's machine fetches it from them |
| bring your own | the program is free. It needs files of a game that the person owns | the person |
| elsewhere | not offered here. It uses names or pictures of somebody else, for example | a link to its makers |

**Rules:**

- [22.7-9] the page of a program MUST say its kind in plain words before
  anything else
- [22.7-10] the catalog MUST have the license of the program, and of each part
  that has another one, such as pictures, music, or text. For each it MUST say
  where the license was read and when. A part without proof MUST be replaced or
  left out, or the program is not offered as complete
- [22.7-11] a program that is "free of charge" or "from its makers" MUST NOT be
  on an installation medium, because somebody may sell the medium. The
  project's cache MUST NOT hold a file of the kind "from its makers", and a
  test MUST ask the cache for each
- [22.7-12] the machine MUST fetch such a file while it installs the program,
  and MUST compare it with a recorded digest. When its makers have changed it,
  the store MUST say so and stop. A program that this project packages MUST NOT
  fetch a part that it needs at its first start. Where a program of other
  makers does that and cannot be changed, as with a client that updates itself
  (§7.1), the page MUST say so, and how much it fetches
- [22.7-13] a game MUST NOT be called complete before a new account on a
  machine without a network has started it and played a round, in the session
  that the edition starts by itself. The page MUST name the release on which
  that was done. Where the game needs another session, the page MUST say which.
  A game of another kind MUST have been tried in the same way after its files
  were fetched or brought
- [22.7-14] the page MUST say whether a program needs an account somewhere,
  also one that it asks for by itself, and whether a person's progress is kept
  only there. It MUST say what is left when the servers of its makers are gone:
  playing alone, on one screen, on a local network, or with a server of one's
  own
- [22.7-15] it MUST be possible to take an entry back without a new release.
  Whoever has the program MUST be told why, and their saved files stay
- [22.7-31] the page of a game MUST say how many people can play on one screen
  and on a local network, which controllers it takes, whether its keys and the
  size of its text can be changed, and in which languages its text and its
  voices are. What nobody has tried MUST be marked as not known
- [22.7-32] where the players on a network need the same release of a game, the
  page MUST say so, and so MUST the place of [7.3-6]
- [22.7-33] an entry that is a version, a continuation, or an imitation of
  another work MUST name that work. It MUST NOT look as if the makers of that
  work stood behind it
- [22.7-34] a person MUST be able to search the entries by name, kind, number
  of players, controller, and language, and by whether a network or an account
  is needed. This MUST work without a network
- [22.7-35] where a program needs an emulator or another layer, the settings
  with which it was tried MUST be kept beside the entry, with the version of
  that layer
- [22.7-36] the store MUST NOT offer a program that works only by going around
  a protection of a work, a payment, or a check against cheating. Where such a
  check refuses this system, the page MUST say so
- [22.7-29] a person who looks for a well-known program that is not here MUST
  be shown what does the same work, with what is missing in it, where the
  catalog knows one

#### The person's own copy

**Rules:**

- [22.7-16] the store MUST say which version of the game is needed. It MUST
  compare the files with known digests, and MUST say what is missing. A file
  that it does not know MUST be named, and the person MAY go on
- [22.7-17] the files that the person brought MUST NOT be changed. A
  translation or another change goes beside them
- [22.7-18] the program that takes the files in MUST NOT ask for a password of
  a shop, and MUST NOT copy them to another place than the one that the person
  chose
- [22.7-19] the page MUST say where a program keeps saved games, as far as that
  is known. Removing the program MUST NOT delete them, and the backup (§27.13)
  MUST find them. Where it is known that a new release cannot read the old
  ones, the person MUST be told before the update

#### Collections

A *collection* is a list of programs or of sources for one purpose, such as a
first evening of games, a music studio, a workshop, a classroom, a living room,
or learning to read. It is data. It changes nothing about the system beyond the
programs that a person takes from it.

**Rules:**

- [22.7-20] a collection MUST be a file in the project's repository, with one
  line for each entry. The line has one honest sentence that says why it is
  there, and the date on which somebody looked at it
- [22.7-21] a collection MUST NOT be sorted by who paid, and MUST NOT show a
  score
- [22.7-22] it MUST be readable without a network
- [22.7-23] the page MUST say whether a program shows advertising, sells
  something, reports what a person does, or lets strangers talk to them. Where
  an entry is offered for children, by a collection or by its own words, the
  page MUST also say for which age it is made and how much a child has to read.
  It MUST name who says so: a rating body, the makers, or the person who chose
  the entry
- [22.7-24] the page MUST say whether a program runs in a plain terminal, and,
  as a separate fact, whether it can be used with a screen reader. A terminal
  game that paints its screen anew at each step can be unreadable for one. Each
  of the two MUST have been tried: in a terminal of 80 columns and 24 lines,
  and with the screen reader on
- [22.7-30] a game or a course about attacking computers MUST bring its own
  targets, and MUST be able to put them back to how they were. It MUST NOT open
  a connection to another machine, or accept one, unless the person names a
  machine that may be attacked
- [22.7-25] a source for learning MUST say what it costs, what a person may do
  with it, and what they may not. A copy for use without a network MUST show
  its date. The list MUST NOT suggest that a source gives a degree where it
  does not
- [22.7-37] an entry MUST NOT say that a program teaches something without
  saying what that rests on: a study that can be read, or the words of its
  makers

#### When somebody objects

**Rules:**

- [22.7-26] the store MUST show an address for objections to an entry
- [22.7-27] what an objection names MUST be hidden from new installations as
  soon as somebody has read it, and before anybody decides who is right. No
  time is promised (§18.5). An objection that does not say which work it is
  about and who writes does not count
- [22.7-28] the entry's public record MUST say when the objection came, what
  was done, and why

#### What exists to build it from

KDE's Discover shows Flatpak programs and has no source for Nix packages. The
usual way to add one is PackageKit, and its Nix part is not usable: nixpkgs
turns it off because it makes the store writable and often fails to build with
a new version of Nix. The store therefore needs a source written by this
project.

Not met ([22.7-1] to [22.7-37]): there is no store. Lists for it exist, of
games and of sources for learning, and nothing shows them.

### 22.8 Migration Risks

The product would keep a way back to the earlier operating system: a backup of
it, or both side by side for a time. That is not the rollback of §19.7. This
system did not make the other one and cannot guarantee its state.

### 22.9 Design goal

It would replace a Windows or macOS desktop without asking the person to adapt.

## 23. Hybrid enforcement spec

STATUS: REQUIRED

### 23.1 Purpose

This system has no separate enforcement engine. It relies on three things:

| what | what it settles |
|---|---|
| the Nix build | the same inputs give the same system, and everything a package needs is present |
| the s6-rc compiler | the service graph has no missing name and no cycle |
| a running system's service state | what cannot be known before the system runs (§23.8) |

The correctness of the programs themselves is assumed. Nothing here guarantees
it.

### 23.2 Validation model

#### Where a requirement is checked

- **when the system is built**: §0.6 has the conditions. A failure means that
  no generation is created
- **while it runs**: s6 supervises the services. §23.8 says what must be
  visible of a system that conforms

Reading that state is not a further stage of validation. It uses what §9
already requires a system to report.

**Rule:**

[23.2-1] Anything that reports on the service graph MUST NOT depend on the
services it reports on. Otherwise the boot that hangs is also the one without a
report.

#### What the build must check

The s6-rc compiler rejects a dependency on a name that does not exist, and a
cycle. It checks none of the following. §0.7 defines each.

**Rules, which the build of this system checks:**

- [23.2-2] a service MUST NOT depend on a MASKED service
- [23.2-3] an ESSENTIAL service MUST depend only on ESSENTIAL services
- [23.2-4] each capability MUST have exactly one selected provider
- [23.2-5] two services that declare a conflict MUST NOT both be present
- [23.2-6] each required role MUST have exactly one holder
- [23.2-7] a supervised service MUST NOT also be started by the message bus
  itself (§6.2.3)
- [23.2-8] a service MUST NOT raise a resource limit above its ceiling
- [23.2-9] a service MUST keep at least as many recorded deaths as its restart
  policy counts
- [23.2-10] a service that declares readiness MUST limit how long it is waited
  for
- [23.2-16] each library that a program of the generation names MUST be found
  where the program looks for it. The build MUST name the program and the
  missing library. A program that comes ready-made MAY be excepted, with the
  reason

Not met ([23.2-2] to [23.2-10], [23.2-16]): the build checks none of them. A
script that a
person runs on a finished build checks [23.2-10], and a running system reports
what breaks [23.2-7]. For [23.2-2] to [23.2-6] the services do not yet declare
what a check would read (§0.7).

#### What no machine can check

These depend on whoever writes the service definition, and are to be read for
when one is reviewed:

- a dependency names a capability and not the service that provides it. The
  compiled graph is the same either way
- a service that needs another to be ready says so
- a service that must react to a changed setting of another says so
- which services need which execution policy (§0.7, §3.2.4)

#### How to settle an execution policy

| field | question, and how it is answered |
|---|---|
| stop signal | does it stop on the usual signal? Stop it and look |
| timeouts | can starting or stopping hang? Both are timed |
| stop scope | do processes outlive it? Stop it and look. One that starts other services on request needs the wide scope |
| restart policy | does it die repeatedly? §9.2 records each death |
| resource limits | what should it be allowed? A judgment |
| privilege restriction | what should it be allowed? A judgment |

**Rules:**

- [23.2-11] the first four are measurements and the last two are decisions. A
  measurement that nobody took MUST NOT be recorded as a decision that nobody
  made
- [23.2-12] where a program's authors ship a unit file for another init system,
  its limits, capabilities, and stop behavior MUST be the starting point, and a
  deliberate difference MUST be recorded
- [23.2-13] the command line in such a file MUST NOT be copied without a reason
  that holds here. An option that did nothing under the other init system can
  act under this one
- [23.2-14] a set of capabilities taken over MUST be verified on the running
  process. One that is too small lets a service start and fail later
- [23.2-15] one value MAY be applied to a whole class of services. The class
  MUST then be stated, and the built result MUST be checked for members that
  escaped it

Not met ([23.2-12]): the Bluetooth service runs as root with every capability.
The unit file of its authors allows three, and no difference is recorded.

### 23.3 Removed components

This system does not build a graph validator, a framework for checking
compatibility, a reporting system for enforcement, or checks in the initramfs.

### 23.4 Design decision

They are not built because Nix and the s6-rc compiler already cover the same
ground before a system exists, and a further layer would add complexity without
making the result more certain. What those two cannot cover is runtime
behavior, and §23.8 addresses it.

### 23.5 Failure handling model

| what fails | what happens |
|---|---|
| the build | no generation is created |
| the boot | the machine returns to FALLBACKBOOT (§19.7) |
| a service | s6 restarts it, by its policy (§0.7) |
| the session | §6.5 |

### 23.6 Design goal

A build that fails rejects the system. A build that succeeds gives a system
that is well-formed: the parts fit and the graph compiled.

Well-formed is not the same as working. A generation can build, start, and show
no session. §23.8 and §19.7 deal with that.

### 23.7 Core integration rule

Section 0 is where every enforced rule comes from.

### 23.8 Conformance model

STATUS: REQUIRED

This section says what has to be true of a BOOTED generation, as far as it can
be read from the manifest (§9.1) and the runtime state (§9.2). A condition that
would need a field that neither defines is a defect in §9.

#### The conditions

#### C1 Identity

- **compares**: the generation the system reports to be, with CURRENT_SYSTEM
- **reads**: `generation` (§9.2), from the running system and not from the
  manifest, and the record of the last activation (§0.4)
- **failure**: the reporting tool belongs to another generation, and nothing
  else it says can be used
- **note**: between an activation and the next boot, BOOTED_SYSTEM is another
  generation. That is not a failure (§0.3)

#### C2 Manifest correspondence

- **compares**: every supervised service with the manifest
- **reads**: `supervised` (§9.2) and the names in the manifest
- **failure**: a service is supervised that the manifest does not have, and
  that is not one of the init system's own (§9)

#### C2.1 Enablement agreement

- **compares**: what is supervised with what should be
- **reads**: `enablement` (§9.1) and `supervised` (§9.2)
- **failure**: an ACTIVE or ESSENTIAL `longrun` is not supervised, or a LATENT
  one is up right after a start, before anybody asked for it. A oneshot has no
  supervisor, and C3 covers it. A MASKED service is not in the manifest, so one
  that runs fails C2
- **note**: C2 can pass while this fails, when every service of the compiled
  graph is known and one of them runs that should not

#### C3 Required dependency satisfaction

- **compares**: each service that is up with what it needs
- **reads**: `dependencies` (§9.1), and `up` and `satisfied` (§9.2)
- **failure**: a service is up and something it requires is not satisfied. A
  oneshot is satisfied by having finished, and is never `up`

#### C4 Provider uniqueness

- **compares**: how many providers of one capability are up
- **reads**: `provides` (§9.1) and `up` (§9.2)
- **failure**: two are up at once, even if both work. None is not a failure of
  this condition

#### C5 Session reachability

- **compares**: the service that holds the role of session entry point with its
  state
- **reads**: the role (§9.1) and `up` (§9.2)
- **failure**: it is not running
- **note**: a pass does not mean that a person can log in. Only a login shows
  that

#### C6 Restart policy not exhausted

- **compares**: the recorded deaths of each service with its restart policy
- **reads**: the policy (§0.7), `death_tally`, and `permanently_failed` (§9.2)
- **failure**: a service died more often than its policy allows
- **note**: a service can have failed permanently for another reason. §9.2
  reports that

**Rules:**

- [23.8-1] the numbers MUST NOT change. Tests and reports cite them
- [23.8-2] a pass of C5 MUST NOT be shown as if a person could log in
- [23.8-3] a condition counts as tested only when it has been seen to pass and
  to fail. Where a failure cannot be produced on a real system, it MUST be
  produced from made-up input
- [23.8-4] a condition MUST NOT require every service of the compiled graph to
  be ready, because §0.7 does not. Only a service that declares readiness can
  be asked for it (§9.2)

- [23.8-6] Secure Boot counts as tested only when a machine has refused each of
  these: a bootloader without a signature, a changed menu, a changed kernel, a
  changed initramfs, and a changed command line. After a kernel or an initramfs
  was refused, the machine MUST still start another generation, if need be
  after a restart. The bootloader, the menu, and the command line are shared by
  all generations (§19.7). After one of these was refused, the repair medium of
  [18.10-28] MUST bring the machine back

Not met (§23.8, [23.8-3], [23.8-6]): only C1 is reported under its own name.
The status report covers C2, C3, and C5 with faults of other names. C2.1 and C4
cannot be read until the manifest has their fields, and C6 not until the state
records deaths. The faults that exist are tested both ways, seen on a broken
machine and absent on a healthy one; the four conditions that cannot be read
have nothing to test.

#### What conforming does not show

- that a running service does its work
- that a picture appears on the screen, or that a person can use the session
- that a person's own services run. They are outside the system's graph (§6.3)
- that any hardware is present or healthy
- that an optional dependency was available
- that the programs behave as documented

A system can meet every condition and still be unusable. §19.7's test and the
release criteria of §14 ask the further questions.

#### Claiming conformance

[23.8-5] "Conforms to Saxum 0.11" is a claim about one generation of one
edition. It means that every REQUIRED section holds, except the points that the
claim lists as not met. A claim without that list MUST NOT be made. A system
that adds something of its own MAY claim conformance if no rule here is broken
by it.

## 24. Btrfs storage policy

STATUS: REQUIRED

This section applies to a machine whose root filesystem is Btrfs. §27.9 names
the filesystems that can hold the root. Rules here that bind every filesystem
say so.

### 24.1 Core principle

Btrfs is one way to provide the storage model of §27. It brings snapshots,
restoring a filesystem from one, and sharing of unchanged data. It does not
replace generations.

### 24.2 Subvolume strategy (normalized)

| subvolume | mounted at | holds |
|---|---|---|
| `@` | `/` | the system's own state, and the machine's identity (§24.7.1) |
| `@home` | `/home` | people's files and settings |
| `@nix` | `/nix` | the store |
| `@var` | `/var` | state of services, logs, system Flatpak data |

Flatpak has no subvolume of its own.

**Rule:**

[24.2-1] Subvolumes MUST be mounted without recording when a file was last
read.

Not met ([24.2-1]): `@` is mounted without `noatime`.

#### The directories, on every root filesystem

| directory | what it is |
|---|---|
| `/etc` | links into the current generation, and a few files that belong to the machine (§24.5) |
| `/run` | in memory, so it is empty at every start |
| `/tmp` | for temporary files of any program. It is in memory and empty at every start. What nobody used for 10 days is deleted |
| `/var/tmp` | for temporary files that are large or have to outlive a restart. What nobody changed for 30 days is deleted |
| `/bin/sh`, `/usr/bin/env`, `/usr/lib/os-release`, `/sbin` | links into the current generation, because programs of others name them. `/sbin` has the four commands that stop or restart the machine. Nothing else is in `/bin`, `/sbin`, or `/usr` |
| `/boot` | the boot filesystem (§5.1) |

A program that expects a library in `/lib` or a tool in `/usr/bin` does not
find it. §3.4 says how software is installed.

### 24.3 Compression policy

**Rules:**

- [24.3-1] the filesystem is compressed with zstd at its default level, 3. The
  level MUST NOT be raised without a measurement
- [24.3-2] compression MUST be named at the first mount that can write, in
  early boot. It applies to the whole filesystem. A first mount that does not
  name it turns it off. An option on a later mount of another subvolume is
  accepted and ignored. A remount that names another compression changes it for
  the whole filesystem and MUST NOT be used
- [24.3-3] files that exclude copy-on-write (§24.4) MUST NOT be compressed. The
  two exclude each other, so they need no list of their own here

Btrfs samples each piece of a file before it compresses it. After one piece
that does not get smaller it stops compressing that file. Large media files
need no exception.

### 24.4 CoW control

Copy-on-write is turned off for data that is constantly rewritten in place:
databases and the disk images of virtual machines.

**Rules:**

- [24.4-1] it MUST be set for a file or a directory, with `chattr +C`, and
  never for a subvolume. A mount option would apply to the whole filesystem
- [24.4-2] a file without copy-on-write has no checksum, so damage to it is not
  found. Only data that protects itself, as a database or a guest's own
  filesystem does, MAY be treated this way

#### Looking for damage, on every filesystem with checksums

**Rules:**

- [24.4-3] damage is noticed only when something reads the data. Every such
  filesystem MUST be read completely on a declared schedule. The present one is
  monthly
- [24.4-4] damage MUST be reported as a fault (§26) and shown to a person on a
  desktop edition, with the names of the files
- [24.4-5] a filesystem that could not be read completely MUST be reported as
  such and never as healthy

Not met ([24.4-3]): the period is a constant in the check's script, thirty
days, and nothing exercises it. The test has no case that moves the marker or
crosses the period, so the schedule is trusted rather than measured.

#### Running out of space

Btrfs keeps data and metadata apart, and metadata can grow only into space that
belongs to neither. A disk can therefore refuse every write while it shows
free space.

**Rule:**

[24.4-6] A declared amount of space MUST stay unassigned. When it falls below
that, the system MUST free some by rebalancing, or report that it cannot.

Not met ([24.4-6]): a script does this and nothing runs it.

### 24.5 Snapshot policy

#### What is in a snapshot

- **included**: `@`, `@home`, and `@var`
- **excluded**: `@nix`. The store has its own model

Snapshots are to become the checkpoints of §27.8. Nothing creates, lists, or
restores one yet, so step 2 of §19.7's rollback is not available. The intended
name is `/@snapshots/<timestamp>-<generation-id>/`, and that subvolume is added
to §24.2 when the producer is built.

[24.5-1] Flatpak data lies in `@var` and `@home` and is therefore in their
snapshots. A restore MUST leave the Flatpak data of the running system as it
is. A snapshot MUST NOT be used to manage or repair Flatpak. §10 owns that.

Not met ([24.5-1], [24.5-3], [24.5-12]): there are no snapshots.

#### People's files, on every root filesystem

**Rules:**

- [24.5-2] a rollback of the system MUST NOT require a rollback of people's
  files. The two MUST be chosen separately, and a recovery MUST leave `/home`
  as it is unless a person asks otherwise. Somebody who repairs a boot is not
  thinking of the documents written since
- [24.5-3] `@home` MUST stay in the snapshots. For a person without a backup
  that is the only way back to their own files
- [24.5-12] a restore MUST keep the logs, the audit trail, and the fault
  records of the state that it replaces. They say why it was needed
- [24.5-13] a snapshot on the same disk MUST NOT be called a backup. It is lost
  with the disk. §27.13 has the rules for a backup

Not decided: how often `/home` is snapshotted, and how a person gets a file
back from one.

#### Settings, on every root filesystem

A setting reaches a person in one of three ways:

| way | who can change it later | use it for |
|---|---|---|
| default in the system's directory | the system, for everybody who has not set it. The person, for themselves | almost everything |
| copy in a new home | only the person | a file that the person is meant to edit |
| default marked so that a person cannot override it | only the system | a value that must hold for every account, as §18.10 may require |

**Rules:**

- [24.5-4] what a person changes is their own state in their home directory. An
  activation MUST NOT change it, and the person's change needs no new
  generation. A cache there is no such state (§27.2)
- [24.5-5] a copy in a new home MUST be used only for a file that the person is
  meant to edit. The copy is made once, and accounts that exist are never
  reached again, so the system cannot change such a setting later. Everything
  else uses the first way, or the third
- [24.5-6] such a copy MUST be an ordinary writable file and not a link into
  the store
- [24.5-7] a statement that a setting is "in force" MUST say which way is
  meant. Only the third prevents a change
- [24.5-8] a default whose override would do harm MUST be recorded as such,
  with whether anything prevents it
- [24.5-9] a generation MUST be able to list the default settings files it
  ships. For each that this project wrote, it MUST record which way it uses
- [24.5-14] a person MUST be able to return the desktop to the settings of the
  edition, all of them or one part, without losing a document. The settings
  that are replaced MUST be kept as a copy
- [24.5-15] before a program of the desktop replaces a whole arrangement, such
  as the panel, the keyboard shortcuts, or the screens, the earlier one MUST be
  kept as a copy. It MUST be possible to bring that back from the text console,
  because the change can be what made the desktop unusable
- [24.5-16] an arrangement of the panel MUST exist as one file that can be
  applied, given to somebody else, and taken back. Where it names a part that
  is not installed, the person MUST be told
- [24.5-20] such a file MUST hold data and no program, and applying it MUST
  change nothing but the panel. The format that KDE has for this is a script,
  which can write into any settings file, so a panel from a stranger could
  start a program. Such a script MUST be turned into data when it is taken in,
  and what is not about the panel MUST be left out and named
- [24.5-17] the keyboard shortcuts MUST be shown in one place, each with the
  program that it belongs to. A key that two of them use MUST be shown as a
  conflict
- [24.5-18] where two programs or two toolkits keep the same setting, one place
  MUST be named that counts. The other is written from it, and never the
  reverse
- [24.5-21] a change between light and dark, or to another theme, MUST reach
  the programs of both toolkits, the frames of the windows, and the panel by
  one action. What cannot follow, or follows only after it is started again,
  MUST be named
- [24.5-19] a person MUST be able to write out the settings of the desktop as
  text, and to apply that text on another machine
- [24.5-22] what is written out under [24.5-16] and [24.5-19] MUST NOT contain
  a password or a key. Where one was left out, the person MUST be told which
  program needs it

On KDE the desktop merges a person's settings with the system's for each single
key, so a new default reaches everybody who has not set that key. What a new
account's panel contains is a different matter. The desktop shell composes it
once, at the first login, and no later generation changes it.

No edition has a skeleton directory. A new home starts empty, and the programs
fill it. Nothing prevents an override today.

Not met ([24.5-9], [24.5-14] to [24.5-22]): the way is recorded for the files
of the KDE edition only, and not for the ones that this project wrote for XFCE.
Nothing returns a desktop to its first settings. Each desktop has parts of the
rest, and nobody has tested them against these rules.

#### Files under `/etc`, on every root filesystem

**Rules:**

- [24.5-10] a file under `/etc` is either a link into the generation or the
  machine's own. Which files are the machine's own MUST be listed. They include
  the machine declaration (§17.9), the passwords, the identity of §24.7.1, and
  the networks that the machine knows
- [24.5-11] an activation replaces the links it owns. If a person has put a
  file in the place of one, it MUST report that and MUST NOT discard the file
  silently

Not met ([24.5-10], [24.5-11]): there is no such list, and nothing reports a
replaced file.

### 24.6 Failure recovery model

Recovery is rollback (§19.7). Flatpak's state stays as it is on every path of
recovery, also when a snapshot is restored, and is reconciled afterward (§10).
That is deliberate. A predictable system comes before undoing an application.

### 24.7 Design goal

The system can be returned to an earlier state as a whole, and applications in
Flatpak are not part of it.

#### 24.7.1 Machine identity is state

The identity of a machine is what others recognize it by: its ssh host keys and
its machine-id. It is not its name or its accounts, which §17.9 declares. This
binds every root filesystem.

**Rules:**

- [24.7.1-1] identity MUST be made once, when it is absent, and MUST NOT be
  made again while it exists. An activation MUST NOT create it as a side effect
- [24.7.1-2] a rollback MUST NOT change it. It lies on `@`, which is in the
  snapshots, so a return to a snapshot MUST leave it out. A restore from a
  backup may bring it back ([27.13-9])
- [24.7.1-3] `/var/lib/dbus/machine-id` MUST be a link to `/etc/machine-id`, so
  that the two cannot differ
- [24.7.1-4] a key or an identifier MUST be made only after the kernel reports
  that its random numbers are ready
- [24.7.1-5] an image MUST NOT contain a key, an identifier, or a stored random
  seed. Every machine installed from it would have the same one

A machine whose ssh key changes teaches people to ignore the warning about a
changed key, and that warning is their only protection against somebody who
pretends to be that machine.

### 24.8 Flatpak policy

| subject | owner |
|---|---|
| what Flatpak is excluded from | §0.12 |
| how applications are delivered and repaired | §3.4.1 |
| reconciliation after an update or a rollback | §10 |
| Flatpak data in snapshots | §24.5 |

## 25. systemd component coverage

STATUS: REQUIRED

### Scope

Operations layer content by role. The numbers 19 to 22 are taken, so the
section stands here.

### Purpose

Make the claim "systemd-free" checkable. Every component that systemd ships is
listed in this section with exactly one disposition. A component without one is
a defect.

### Source

[25-1] The components are the directories under `src/` in the source of systemd
v263. The list MUST be compared with that tree again at every release of
systemd that adds or removes one.

### Dispositions

### Terms

- **REPLACED**: a named equivalent exists and is used
- **REQUIRED, NOT BUILT**: in scope, and the mechanism is known. The
  declaration and the verification are owed
- **OMITTED**: deliberately out of scope, with the reason recorded
- **UNRESOLVED**: no equivalent is known. These are the backlog
- **N/A**: an internal library or build scaffolding, not user-facing

The line at the head of a subsection describes the job as a whole. It can also
say PARTIALLY REPLACED, where only a part of the job has an equivalent, or
PROVIDED, where the job is done here and is not a component of systemd. The
components can have other dispositions, and the table governs.

**Rules:**

- [25-2] OMITTED is a decision and not a gap. It MUST be made against all nine
  workload classes of §1. A capability that one class requires is in scope,
  even where a particular machine has no use for it
- [25-3] a REQUIRED, NOT BUILT row MUST name what is owed, and MUST NOT be
  counted as covered in the coverage statement (§25.14)
- [25-4] an UNRESOLVED component MUST NOT be described as replaced anywhere in
  this specification
- [25-5] a disposition MUST NOT permit systemd code. §0.9 forbids it, and gives
  the order in which a component that needs it is remedied

### What a list of components cannot show

- a library. Other packages bring systemd's libraries with them, usually for
  one optional feature that the package set turns on by default
- a file that a package installs where only systemd looks, such as a unit or a
  sleep hook. It is harmless where this system does the same work, as it does
  for the NVIDIA driver's sleep hook (§25.2). Elsewhere it is a missing
  function

**Rules:**

- [25-6] util-linux, the message bus's client library, the authentication
  library, the seat library, and Qt MUST be built without their systemd
  support. Leaving the option alone selects systemd
- [25-7] Qt's support for the journal MUST be off. Qt sends each message of a
  supervised program to a journal that does not exist, reports success, and the
  message is lost
- [25-8] the seat library's logind backend MUST be off. It cannot open a device
  here
- [25-9] the accounts that the message bus treats as present at the console
  MUST be set for this system's login screen, and not taken from the package
  set

### 25.1 Not a component (internal libraries, build and test scaffolding)

DISPOSITION: N/A

#### Components

- basic
- bpf
- clonesetup
- coverage
- debug-generator
- fundamental
- fuzz
- include
- libc
- libsystemd
- libsystemd-network
- mstack
- rust
- shared
- test
- version

| component | disposition |
|---|---|
| basic | N/A |
| bpf | N/A. Filters that systemd's PID 1 loads for a service. §25.15 owns confinement |
| clonesetup | OMITTED. It sets up dm-clone devices, and nothing here uses one |
| coverage | N/A |
| debug-generator | REPLACED by the compiled service graph (§0.7). The generator adds and masks services from the kernel command line. Here nothing after the build does |
| fundamental | N/A |
| fuzz | N/A |
| include | N/A |
| libc | N/A |
| libsystemd | N/A |
| libsystemd-network | N/A |
| mstack | OMITTED. It mounts layered system images (§25.9) |
| rust | N/A |
| shared | REPLACED by the `dev-symlinks` oneshot, for the one duty in it that a user meets (§25.2, "PID 1 setup") |
| test | N/A |
| version | N/A |

`basu` is systemd's bus library under another name, and is the usual
substitute where a package wants one. §0.9 forbids it like the original, and
the check of the build graph refuses it.

### 25.2 Core supervision and service control

DISPOSITION: PARTIALLY REPLACED

s6 supervises, s6-rc holds the service graph, and s6-linux-init sets up PID 1.
This is the substitution that the whole system exists to make. It does not
answer every component below.

#### Components

- core
- delta
- environment-d-generator
- escape
- fstab-generator
- getty-generator
- gpt-auto-generator
- mount
- notify
- path
- ptybroker
- run
- run-generator
- shutdown
- sleep
- ssh-generator
- system-update-generator
- systemctl
- systemd
- update-helper
- user-sessions
- xdg-autostart-generator

| component | disposition |
|---|---|
| core | REPLACED by `s6-linux-init` and `s6-svscan`. What PID 1 also sets up is listed below |
| delta | OMITTED. It compares unit files, and there are none |
| environment-d-generator | REPLACED by the script that starts every graphical session. Plasma also reads `plasma-workspace/env/*.sh` in its configuration directories. `~/.config/environment.d` has no effect |
| escape | OMITTED. It writes unit names, and there are none |
| fstab-generator | OMITTED. There is no `/etc/fstab`. Each mount is a service in the graph |
| getty-generator | REPLACED by `s6-linux-init-early-getty`, on one console (§16) |
| gpt-auto-generator | OMITTED. It finds partitions by their type. This system names what it mounts |
| mount | OMITTED, like `run`. It mounts through a service made on the spot |
| notify | REPLACED by the readiness routes of §0.7. `s6-notify-fd-from-socket` translates the signal of a daemon that uses `sd_notify` |
| path | OMITTED. It prints standard paths, and nothing here asks it |
| ptybroker | OMITTED. It keeps terminals for other services of systemd |
| run | OMITTED. It turns a command into a service while the system runs. Here every service of the compiled graph is defined by a generation (§0.7) |
| run-generator | OMITTED, like `run`. It takes the command from the kernel command line |
| shutdown | REPLACED by `s6-linux-init-shutdown` |
| sleep | REPLACED by ConsoleKit2, which puts the machine to sleep. Hooks of other packages are not run (below) |
| ssh-generator | OMITTED. It has a connection start the ssh server, which §25.2.1 refuses |
| system-update-generator | OMITTED. It boots into an update. Here an update is a new generation |
| systemctl | REPLACED by `s6-rc`, `s6-svc`, `s6-svstat`, `s6-svok`, `s6-svwait`, and `saxum-status` |
| systemd | REPLACED by `s6-linux-init` and `s6-svscan` |
| update-helper | OMITTED. It restarts services after a package was installed. An activation does that here (§0.8) |
| user-sessions | OMITTED. It refuses logins while the system starts and stops. Here a service that accepts logins depends on what a login needs (§0.7) |
| xdg-autostart-generator | REPLACED by the desktop session, which reads the autostart directories itself |

#### Shutdown and power

The commands on the default PATH are `shutdown`, `reboot`, `poweroff`, and
`halt`. `shutdown` is `s6-linux-init-shutdown`. The other three call it, and
refuse arguments, because the flags people know from other versions mean
something else.

**Rules:**

- [25.2-1] every power operation that a desktop offers MUST name the command
  that performs it. ConsoleKit2's own scripts call `poweroff` and `shutdown`,
  and what those do depends on which package provides them
- [25.2-2] each MUST be verified on a system where the busybox applet is the
  only other provider. The applet reports success and does nothing, so an exit
  status cannot show the failure

#### Conformance

The kernel's last console line is `reboot: Power down` after a shutdown and
`reboot: Restarting system` after a restart. That the machine went down does
not show which of the two ran.

The desktop's restart and shutdown call `s6-linux-init-shutdown`. The build
layer's own shutdown script would end in a restart every time, so this system
patches it.

#### PID 1 setup

**Rule:**

[25.2-3] The setup that systemd's PID 1 does itself MUST be enumerated. It does
not come with the substitution above.

One part is five links, which neither s6-linux-init nor the build layer
creates: `/dev/fd`, `/dev/stdin`, `/dev/stdout`, `/dev/stderr`, and
`/dev/core`. Without `/dev/fd`, process substitution fails in every shell. The
`dev-symlinks` oneshot creates them after `/proc` is mounted, and `/dev/core`
only where `/proc/kcore` exists. No other link is owed.

Not met ([25.2-3]): the rest of that setup has not been enumerated.

#### Sleep

ConsoleKit2 owns the mechanism. The desktop asks for a sleep, and the network
manager listens for it. ConsoleKit2 announces the sleep on the message bus,
lets a client delay it, and then runs one script for each kind of sleep.

Its scripts have the NVIDIA driver save its memory before a sleep and restore
it afterward, and do not sleep if that fails.

#### A hook of another package

A delay is not enough for work that must be finished before the machine sleeps.
It ends after eight seconds whether or not the work is done, and no client can
ask to be last. systemd has a directory of hooks for this. One package here
ships such a hook and finds no directory: the NVIDIA driver's own sleep script.
Its work is done instead by the three scripts of ConsoleKit2 above, which write
to the driver's node before the sleep and after the waking.

**Rules for the day that one does:**

- [25.2-4] the hooks MUST go into a directory, and MUST be called as systemd
  calls them: with `pre` or `post`, and then the kind of sleep. Packages ship
  hooks written for that, and another convention would need a patch in each
- [25.2-5] they MUST run one at a time, in the order of the directory. A `pre`
  call that fails cancels the sleep, and `post` undoes what `pre` did. systemd
  runs them together and ignores failures, which cannot express an order

Not chosen: pm-utils, which passes the kind of sleep first, so that every hook
would need a patch, and an s6-rc oneshot, because oneshots run when the service
graph changes and a sleep does not change it.

#### 25.2.1 Socket activation

DISPOSITION: PARTIALLY REPLACED

##### Components

- socket-activate
- socket-proxy

| component | disposition |
|---|---|
| socket-activate | REPLACED by `s6-ipcserver-socketbinder`, which binds a socket and starts a program with it |
| socket-proxy | OMITTED. It lets a connection start a service that cannot take over a socket, which the rule below refuses |

Socket activation is three separate things:

| part | here |
|---|---|
| a listener that starts a handler for each connection | provided, by an ordinary supervised service such as `s6-ipcserver` |
| a socket bound before the daemon that serves it is ready | provided, by the service's run script or by a service that holds the socket |
| the state of all sockets in PID 1 | refused. It would tie the life of every socket to the init system (§0.10) |

**Rule:**

[25.2.1-1] A service MUST NOT be started by the arrival of a connection. A
handler that a listener starts is part of the listener's service. Where a
service needs a socket to exist before it starts, that is an ordinary
dependency (§0.7).

##### What a bound socket gives

The graph holds a client back only until the daemon is READY, or merely
STARTED where it cannot signal more (§0.7). In the second case a client can
arrive too early and be refused. A socket bound in front of the daemon closes
that gap without any readiness protocol: an early client waits in the queue.

Two arrangements exist:

- the run script binds the socket and then starts the daemon. A restart closes
  the socket, and clients are refused until it is bound again
- a separate service binds the socket once and holds it, and the daemon
  fetches it at every start. The socket is never closed. s6-rc uses the same
  method for the pipes between its services

The message bus is started with a bound socket (§2.1). Which other services
are is a choice for the build layer.

A daemon that expects its socket by the `LISTEN_FDS` convention can be used.
The convention is a descriptor number and environment variables. It needs no
systemd library, and following it is not a dependency on systemd.

### 25.3 Device management

DISPOSITION: PARTIALLY REPLACED

`mdevd` is the device manager. It creates device nodes, sets who may open them,
and loads drivers. libudev-zero provides the libudev interface that programs
use. It reads the kernel's own files under `/sys` and keeps no database.

#### Components

- ac-power
- backlight
- battery-check
- detect-virt
- hwdb
- libudev
- modules-load
- rfkill
- udev

| component | disposition |
|---|---|
| ac-power | OMITTED. The desktop's power daemon owns the power state |
| backlight | REPLACED by the `backlight` oneshot, which keeps the brightness from the last boot on the desktop editions |
| battery-check | OMITTED, no requirement here |
| detect-virt | OMITTED, no requirement here. The one program that asks is the desktop's power daemon (§25.14) |
| hwdb | REPLACED. libudev-zero looks up the names of USB devices in `usb.ids`. The device-label step corrects single models of keyboard, touchpad, and mouse from tables that are copied from systemd as data. A person adds entries in `/etc/udev/hwdb.d`. Sensors for rotation have no correction |
| libudev | REPLACED by libudev-zero |
| modules-load | REPLACED by three routes: a list in the initramfs, `mdevd` for each device it sees, and the kernel's own requests |
| rfkill | REPLACED by the network manager, which keeps the Wi-Fi switch from the last boot, and by the `backlight` oneshot, which keeps the one for Bluetooth |
| udev | REPLACED by `mdevd`. Its programs differ, as listed below |

#### Why not the alternatives

- udev is systemd's code, and eudev is a fork of it. §0.9 forbids both
- gardendevd, which reads udev rules, contains code of udev. keventd, the
  device daemon of finit, reads them with code of its own. It is to be tried
  after the first release, and replaces mdevd only if a real computer works at
  least as well with it. It was not yet run under s6
- mdevd comes from the author of s6 and s6-rc, so supervision and devices
  share one design

#### The programs of `udev`

| program | disposition |
|---|---|
| systemd-udevd | REPLACED by `mdevd`, with `mdevd-coldplug` at boot |
| udevadm | REPLACED by a shim, for the calls that packages here make. It fails on any other call and names it. The packages that need it are given it, and it is not on the default PATH |
| ata_id | REPLACED by the device-label step |
| scsi_id | REPLACED by the device-label step |
| cdrom_id | REPLACED by the device-label step, for the drive and whether it holds a disc. An audio disc or a blank one is not recognized |
| v4l_id | REPLACED by the device-label step |
| fido_id | OMITTED. A rule of this system opens security keys |
| dmi_memory_id | OMITTED. Programs read the kernel's own data |
| mtd_probe | UNRESOLVED |
| iocost | UNRESOLVED. It reads its values from hwdb |

#### Coldplug

`mdevd-coldplug` is a service of its own. It asks the kernel to announce every
device present at boot, and ends when `mdevd` has handled the last of them.
`mdevd` can start it itself, but then reports ready too early. A service that
needs a device present at boot depends on the coldplug step (§0.7).

It takes no device or subsystem as an argument, so it does not replace a
`udevadm trigger` that names one.

#### Who may open a device

| device | who |
|---|---|
| keyboards, mice, and other input devices | the desktop compositor, which asks the session tracker (§25.4) |
| game controllers and security keys | group `controllers` |
| cameras, sound | groups `video` and `audio`, but see [25.3-18] |
| optical drives, serial ports | groups `cdrom` and `dialout` |
| a phone or a camera on USB | group `video`, but see [25.3-18] |
| the brightness of a monitor on a cable (the i2c buses of a graphics card) | group `video` |
| the i2c buses of the mainboard, which lead to memory and voltage | root |
| receivers for television and radio | group `radio` |
| a radio that can transmit, as [7.5-1] means it | group `radio-tx` |
| the adapter that controls a television through its cable (HDMI-CEC) | group `cec` |
| a machine that moves, heats, or cuts something | group `actuator`, when the machine declaration names it |
| a device that no rule names | root |

**Rules:**

- [25.3-1] a person's account MUST NOT be able to open a keyboard directly.
  Whatever that person runs could then read every password typed on the
  machine, also by somebody else
- [25.3-2] game controllers and security keys MUST therefore have a group of
  their own
- [25.3-18] a group does not end at logout and does not know who sits at the
  screen. A machine with accounts for more than one person MUST NOT grant
  cameras and microphones by group. The group `audio` opens the microphone
  together with the loudspeakers, and `video` a phone together with the
  cameras, so this holds for all four
- [25.3-19] on such a machine, access to these devices MUST belong to the
  person whose session is in front on the screen. It MUST end when that session
  ends or another person's comes to the front, also for a program that has the
  device open already. The services that a person has from boot on (§6.3)
  are no exception
- [25.3-4] a rule that denies a device MUST be findable. The program that fails
  says only "Permission denied"
- [25.3-12] an account that may not become root MUST NOT be able to make a
  virtual input device. It can be a keyboard that types into the session of
  somebody else
- [25.3-13] a receiver for television or radio MUST NOT be in the group
  `video`. Whoever may listen to the radio would otherwise see the room
- [25.3-14] an account MUST NOT be in `radio-tx` or `actuator` before an
  administrator has added it
- [25.3-15] the machine declaration (§17.9) MUST be able to name the device of
  a machine that can hurt somebody, by its serial number or its port. The
  device MUST then belong to `actuator` and MUST NOT belong to `dialout`, also
  not for the moment after it was plugged in. A printer that melts plastic
  looks like any other serial port
- [25.3-16] a program or a course of this project that exists for a real
  machine and for a simulated one MUST show all the time which of the two it
  is. The simulated one MUST NOT need the group of the real one

Not met ([25.3-13] to [25.3-16], [25.3-19]): the rules for devices have none
of these
groups. The device-label step reads the serial number and the port of a device
already. It runs after the device got its group, so a device that is named has
to get no group until that step has seen it.

While a machine has one account, the groups have these devices. With a second
one they belong to one person or to root, and a program of the implementation
hands them on when another session comes to the front. A phone keeps mode 0644:
everybody may read what kind of device it is, and only its owner can use it. A
server has no session at a screen, so there they are root's. No built edition
has been tried yet.

Today a changed permission counts when a device is opened, and not for a
program that has it open. PipeWire lets go of a sound device by itself when it
loses the right to it, and a program that records without PipeWire does not
have to. [25.3-19] asks that access end for that program too, and nothing on
a built edition does it yet.

#### Device rules and properties

[25.3-5] Neither mdevd nor libudev-zero reads udev rules. A rule that a driver
or the desktop ships MUST be written again as a rule of this system. That work
returns whenever they change theirs.

The list of devices needs no rules. Many properties of a device do, and
programs choose devices by them. They have two producers here:

| producer | properties |
|---|---|
| libudev-zero | what follows from `/sys`: the kind of input device, and the name, serial number, and place of a device other than a disk |
| device-label step | what needs a probe: what is on a disk and which disk it is, what a camera can do, whether a USB device is a phone, which parts of a tablet belong together |

[25.3-6] The device-label step is a program that `mdevd` runs on the desktop
editions, before it passes an event on. `mdevd` handles no other event
meanwhile, so each probe MUST have a time limit.

Its names for disks under `/dev/disk/by-id` are the ones that udev gives. Where
two devices claim one name, the first keeps it.

**Rule:**

[25.3-7] A requirement in this specification that depends on a udev property
MUST name the producer of that property. "The device manager is replaced" does
not supply one.

#### One libudev per process

libudev-zero and systemd's libudev have the same library name. The loader
accepts a name once in a process, so the first one loaded serves every caller.
systemd's reads properties from a udev database, and none exists here. A
program that chooses devices by their properties then finds none and gets no
error. The result is a desktop that draws correctly and ignores the keyboard.

**Rules:**

- [25.3-8] every program in the system MUST use this system's libudev. The rule
  binds the whole process, with every library loaded into it, and not only the
  package that asks for libudev
- [25.3-9] libudev-zero MUST be the device library of every package set.
  Replacing it in one package leaves the next one open. A graphical session
  also loads it before any other library, which covers a program that the build
  missed
- [25.3-10] where two consumers of one interface library need incompatible
  builds of it, the separation MUST be by address space, and MUST be asserted,
  not arranged. libudev-zero needs no such split: the compositor and the audio
  stack use the same build

#### Conformance

`/proc/<pid>/maps` of a running program names one libudev, and it is this
system's.

The library that a session loads first is 64-bit. A 32-bit program gets
libudev-zero only from its package set.

#### Version floor

libudev-zero 1.0.5 or later. It is the first release with the symbol versions
that programs are linked against. Releases before 1.0.4 misjudge touchpads and
other input devices.

#### Loading modules

The kernel loads a module on request through the program named in
`/proc/sys/kernel/modprobe`. The build layer's program cannot load one, and
nothing then names the cause: a network connection waits forever, or a
filesystem type is unknown. The `modprobe-fix` oneshot names a working one. It
also creates the device nodes whose drivers load only when they are opened.

#### A shell for device rules

`mdevd` runs the commands in its rules through `/bin/sh`. The build layer
creates `/bin/sh` and `/usr/bin/env` only on a root with no `/etc/passwd`, and
a root built as a derivation always has one. Without the shell no rule runs,
no service fails, and the fault looks like a missing driver.

**Rule:**

[25.3-11] A requirement in this specification that assumes a POSIX shell at
`/bin/sh` MUST name what creates it. mdevd and libudev-zero do not.

The `bin-compat` oneshot creates both links before `mdevd` starts.

`mdevd` clears its umask, and every command that it starts inherits that. A
script that creates a file or a directory without setting a umask first leaves
it writable for everybody.

### 25.4 Session and seat management

DISPOSITION: PARTIALLY REPLACED

ConsoleKit2 replaces logind, under the bus name `org.freedesktop.ConsoleKit`.
It tracks sessions and seats, tells the authorization framework which session
is active, mounts and removes each logged-in user's runtime directory, and
opens the display and input devices for the desktop compositor.

The login screen's compositor is Weston, which opens its devices through
`seatd`. `seatd` serves no bus name. elogind is not part of this system. §2.1
defines the login layer and §6.2.1 the order in which a session starts.

#### Components

- login
- machine-id-setup

| component | disposition |
|---|---|
| login | REPLACED by ConsoleKit2. It installs several programs, listed below |
| machine-id-setup | REPLACED by `dbus-uuidgen`, run by a oneshot. §24.7.1 requires the identifier to persist |

The programs of `login`:

| program | disposition |
|---|---|
| systemd-logind | REPLACED by ConsoleKit2's `console-kit-daemon` |
| pam_systemd | REPLACED by ConsoleKit2's `pam_ck_connector.so` |
| systemd-user-runtime-dir | REPLACED by role: ConsoleKit2 mounts and unmounts `/run/user/<uid>` for a logged-in user, `pam_rundir` makes the login screen's directory, and a oneshot makes the parent (§6.2.1) |
| loginctl | the actions exist on the ConsoleKit2 bus interface; no command is shipped for them. `ck-list-sessions` and `ck-history` only report |
| systemd-inhibit | as above, through `Manager.Inhibit` |
| pam_systemd_loadkey | OMITTED. It hands a disk password typed in the initrd to the session, which this system does not do |

**Rules:**

- [25.4-1] the name `org.freedesktop.login1` MUST remain unowned. A program
  that calls it without checking first is not served
- [25.4-2] a graphical session MUST be on seat0 and active. Otherwise the
  authorization framework refuses every action reserved for the active user,
  and the compositor cannot open its devices
- [25.4-3] ConsoleKit2 MUST be built with both libudev and libdrm. With either
  one missing it still tracks sessions, and refuses every request for a device
- [25.4-4] ConsoleKit2's `udev-acl` program and its udev rules MUST NOT be
  enabled. Nothing on this system runs udev rules (§25.3), so the device
  permissions they promise would never be applied

The logout dialog's entries for rebooting into the firmware or into a chosen
boot entry call `org.freedesktop.login1` directly. ConsoleKit2 has neither
capability, so those entries do not appear.

#### Why not the alternatives

- elogind is systemd's logind, extracted. It is the code this section exists
  to leave, and it also fails here: it assigns a device to a seat from a tag
  in the udev database, which `mdevd` does not write
- `seatd` opens devices and does nothing else. It does not track sessions, so
  it cannot answer the authorization framework
- the per-user service tree of §6.3 runs a user's services. It does not track
  sessions either, and a system can run both

#### How each consumer finds the tracker

There are four classes.

- **A**: calls the bus and detects at run time which tracker is present
- **B**: links a client library, so the tracker is fixed when it is built
- **C**: selects the tracker with a build option
- **D**: reads devices through libudev, below the session layer. Without a udev
  database it finds no devices and reports no error

| consumer | class | how |
|---|---|---|
| desktop shell | A | detects the bus name |
| desktop compositor | A, D | tries logind, then ConsoleKit; reads input devices through libinput |
| power daemon | A | carries both interfaces |
| screen locker | A | carries both interfaces |
| login manager | A | detects at run time, built without systemd |
| account service | B | ConsoleKit2's `libconsolekit` |
| authorization framework | C | session-tracking option |
| network manager | C | a session-tracking option, a switch of its own for ConsoleKit, and a separate suspend option |
| battery service | D | through gudev |
| desktop hardware library | D | links libudev directly |

**Rules:**

- [25.4-5] every build option that can select a tracker MUST be set, not only
  the one that names it. The network manager's suspend option defaults to
  whichever library it finds
- [25.4-6] a class D consumer MUST be given this system's libudev. §6.2.1
  states the requirement on the whole process
- [25.4-7] a new component for the session layer MUST be assessed against every
  consumer above. The compositor is the most visible of them and does not
  settle the question

Not met ([25.4-5]): the network manager's switch for ConsoleKit is not set. It
is on by default.

#### Conformance

- device access is verified by making the call, and by making one that must
  be refused. A tracker that owns its name and lists its sessions can still
  refuse every device
- [25.4-8] the refused case MUST be an ordinary user. The authorization
  framework always allows root
- a class D consumer is verified by the number of devices it finds, on a
  machine that has such a device
- [25.4-9] where two components negotiate a capability between them, no
  property exposes the result. A recording of their exchange MUST be running
  before the failure, and MUST be cheap enough to leave on

#### Session teardown

DISPOSITION: PROVIDED

When a session ends, every process it started is killed. The session's record
belongs to ConsoleKit2. Its processes belong to a control group that the
authentication stack makes when the session opens and empties when it closes.
§0.10 states the boundary between the two layers.

A desktop session is not a service, so the stop path of §25.13 does not reach
it. The desktop's own session manager cleans up only after an ordinary logout.
A crash or a reboot leaves its processes running without this group.

**Rules:**

- [25.4-10] the group MUST exist, and the session's first process MUST be in
  it, before the session is registered with ConsoleKit2. A process MUST NOT
  start outside it, except the first process of a login whose group cannot be
  made: that one MUST go on, because the repair needs a login too, and the
  failure MUST be reported
- [25.4-11] the session MUST be ended with the control group's kill control,
  not with a signal to the process group. A program that starts its own session
  escapes a signal
- [25.4-12] the hook that closes the session MUST leave the group before it
  kills it
- [25.4-13] the closing hook runs while the logout waits for it. It MUST NOT
  wait: a delay there holds up every logout, and holds up shutdown behind it
- [25.4-14] a declared grace period MUST come before the kill, and MUST be
  performed by something other than the closing hook
- [25.4-15] the hook MUST be in the authentication stack. A session wrapper
  runs as the user, and the kernel does not let a user move a process between
  groups whose common parent belongs to root
- [25.4-16] a group handed to the user MUST come with its controllers enabled
  at every level above it, and with ownership of the directory and of
  `cgroup.procs`, `cgroup.subtree_control`, `cgroup.threads`,
  `memory.oom.group` and `memory.reclaim`. A group without controllers accepts
  children and limits nothing
- [25.4-19] a sweep of groups left behind MUST test whether the login that made
  a group is still running, and MUST end every process of a group whose login
  is not. It MUST NOT go by the owner. One user can have two sessions
- [25.4-18] teardown MUST be declared at build time. The declaration MUST
  include the grace period and a way for a process to outlive its session. The
  per-user tree of §6.3 is that way; an exemption from the kill is second best

Killing by default is deliberate, and other distributions ship it turned off.
A server that must keep a detached job alive and a workstation that must not
leak processes are different workloads, and §1 requires the difference to be
declared.

Not met ([25.4-14], [25.4-18]): the grace period, and teardown as a declared
policy.

Not met ([25.4-19]): the sweep looks at the name of the program that has the
process number now. When another login got the number, a group that was left
behind stays.

**Conformance**: after a user logs out of a graphical session, no process of
that session remains. Find the processes through the session record, not by
name or parent. A healthy session also has processes whose parent is PID 1.

#### Components

- busctl

| component | disposition |
|---|---|
| busctl | REPLACED by `dbus-send`, which can also list the names on the bus and the process that owns each one |

### 25.5 Logging

DISPOSITION: REPLACED

§3.8 defines the logging model. `s6-log` runs once per service and replaces
the journal's collector. The journal's index over structured fields is not
provided and is not planned (§25.13).

#### Components

- coredump
- journal
- journal-remote
- pstore

| component | program | disposition |
|---|---|---|
| journal | systemd-journald journalctl systemd-cat systemd-bsod | REPLACED by `s6-log` for supervised services, and by `s6-socklog` for programs that write to `/dev/log` OMITTED. Logs are plain files, and `s6-tai64nlocal` converts their timestamps REPLACED by `logger`, for a program outside supervision OMITTED. No full-screen message is shown when a boot fails |
| coredump |  | REPLACED. The kernel hands every crash to a recorder, which writes one record for each and keeps the first memory image of a kind each day. §26 owns the requirements |
| pstore |  | REPLACED. A oneshot copies the kernel's saved crash messages to disk at the next start |
| journal-remote | `audisp-remote` | REPLACED for the audit trail (§18.10.1), not built. Other logs stay on the machine |

### 25.6 Early boot and system setup

DISPOSITION: REPLACED

This is the work that is done once, before the services that need it start.
s6-rc oneshots do it: services that run once and are then finished.

**Rule:**

[25.6-1] A disposition says that a mechanism replaces a component. It does not
say that the rules the component carried are reproduced, such as which
directories it made and who owned them. Those rules MUST be reproduced too.
This holds for every row of §25.

#### Components

- ask-password
- binfmt
- factory-reset
- firstboot
- fsck
- growfs
- hostname
- locale
- mute-console
- quotacheck
- random-seed
- remount-fs
- reply-password
- stdio-bridge
- sulogin-shell
- sysctl
- sysusers
- timedate
- tmpfiles
- tty-ask-password-agent
- update-done
- update-utmp
- vconsole
- volatile-root

| component | disposition |
|---|---|
| ask-password | OMITTED. It passes a request for a password from one service to another. Opening an encrypted disk needs no such service (§25.9) |
| binfmt | OMITTED. Nothing here needs programs of other systems to start by themselves |
| factory-reset | OMITTED. Installing again does this (§17) |
| firstboot | REPLACED by the installer (§17) and `machine-identity` |
| fsck | REPLACED for the root filesystem by `disk-check`, which reads it completely every month (§24.4). Nothing repairs it before it is mounted, and nothing checks the boot filesystem |
| growfs | REPLACED by `grow-root`, which grows the root filesystem to the size of its partition |
| hostname | REPLACED by `set-hostname`. Nothing answers the bus name `org.freedesktop.hostname1` |
| locale | REPLACED by `machine-identity`, which gives the chosen language to the login screen, the desktops, and the login shells |
| mute-console | OMITTED. Nothing asks a question on the console while services start |
| quotacheck | OMITTED. Limits on disk space for each user are not used |
| random-seed | REPLACED by `random-seed`, which keeps random data from one start for the next |
| remount-fs | REPLACED by the build layer's mount service, which makes the root filesystem writable |
| reply-password | OMITTED, like `ask-password` |
| stdio-bridge | OMITTED. It carries the message bus over a remote login, which nothing here does |
| sulogin-shell | REPLACED by the root shells of §16 |
| sysctl | REPLACED by `sysctl-setup` |
| sysusers | REPLACED. Accounts are declared (§18.6) |
| timedate | REPLACED on a desktop edition by `timedate`, which answers the bus name `org.freedesktop.timedate1` |
| tmpfiles | REPLACED by the oneshots `x11-unix-dir`, `run-user-dir`, `var-compat`, and `audit-log-dir`, which make directories, and by `tmp-clean`, which deletes old temporary files once a day (§24.2) |
| tty-ask-password-agent | OMITTED, like `ask-password` |
| update-done | OMITTED. Every generation brings its own `/etc`, so there is nothing to finish after an update |
| update-utmp | REPLACED by `start-record`, which records the start and the stop of the machine (below) |
| vconsole | REPLACED for the keyboard by `console-keymap`. `mdevd` loads the font whenever a console driver appears, since a graphics driver that comes late brings the kernel's own font back (§6.5) |
| volatile-root | REPLACED on a live medium by its temporary writable layer (§5). An installed disk has none |

#### Paths, mounts, and kernel settings

**Rules:**

- [25.6-2] a path that a service writes to MUST be created by something that
  declares it. A path that exists because another service happened to make it
  is present on every machine that has been running, and missing at the first
  start of a new one
- [25.6-3] a directory that several programs share MUST get its owner and mode
  from a oneshot that runs before all of them, the login screen included.
  Otherwise the first program to need it creates and owns it, and the others
  fail with an error that names no directory
- [25.6-4] a kernel interface that this specification relies on and that is
  reached through a mount MUST have that mount declared
- [25.6-5] a kernel setting that this specification relies on MUST be declared,
  with its value and the reason. These include the protections against links
  and files that somebody else planted in a shared directory. The kernel starts
  with them off, and systemd turned them on

What a graphical session needs:

| path | rule |
|---|---|
| `/tmp/.X11-unix`, `/tmp/.ICE-unix`, `/tmp/.XIM-unix`, `/tmp/.font-unix` | root owns it, mode 1777, before the login screen starts |
| `/run/lock` | exists, and `/var/lock` leads to it |
| `/tmp/.X*-lock` | none is left from an earlier start |

**Conformance**: each declared kernel setting, read from `/proc/sys` after a
start, has its declared value.

Not met ([25.6-1], [25.6-4]): only these rules have been listed. What else the
replaced component did on behalf of other programs is not known. `/dev/mqueue`,
where waiting messages can be seen, is not mounted.

Not met ([25.6-3], [25.6-14]): two daemons each create the directory of the
login records, and nothing sets the owner and mode of `/run/lock`. The check of
the record's layout does not reach a program that was built with the header of
the C library.

#### The values of one machine

§17.9 defines the machine declaration. These are its values that belong here.
`machine-identity` applies them at every start, before any service, and before
a live switch.

| value | what it is, and what uses it |
|---|---|
| host name | letters, digits, dots and hyphens, 64 characters at most. The kernel and `/etc/hosts` get it. Without one, the machine has the name of its edition |
| time zone | a name from the time zone database. `/etc/localtime` leads to it |
| keyboard | a layout, with its variant and options. The login screen, the desktops and the text console use it |
| language | a locale. The text console, the login screen, and the desktops use it |

**Rules:**

- [25.6-6] every value of the machine declaration MUST have a named user. A
  value that nothing reads looks exactly like one that works, and the person
  who gave the answer is not told that it was discarded
- [25.6-7] where a program can take a value from an environment variable or
  from a file, writing the file is not enough. The variable goes first, so it
  MUST be known to be unset. `TZ` is such a variable: a service MUST NOT
  inherit one

Where a value is missing or cannot be used, the machine gets the one its
edition was built with. Accounts are the exception (§17.9).

One keyboard layout for all three places is deliberate. A password typed on one
layout does not open a login on another. The text console stays with the US
layout if the chosen one cannot type every letter and digit of ASCII, because
nobody could type a name there.

A time zone chosen later in the desktop's settings is kept in
`/etc/saxum/timezone`, which goes before the machine declaration.

#### Login records

`who` and `last` show who is logged in and who was. utmps provides the records.
Its two daemons, `utmpd` and `wtmpd`, are the only programs that write them,
and every other program asks a daemon through a socket.

**Rules:**

- [25.6-8] the list of present logins and the history MUST be written by
  daemons that alone may write them. A daemon MUST decide by the identity of
  the caller. A user MAY add a line about that user to the history, and to
  nothing else. Only root and the group `utmp` MAY write the list of present
  logins
- [25.6-9] every supervised service through which a person can log in MUST
  start after both daemons
- [25.6-10] the list of present logins MUST start empty. The history MUST be
  kept, and MUST NOT be cut when the machine starts
- [25.6-11] the record of failed logins MUST be readable by root only. People
  type a password where the name belongs
- [25.6-12] the start and the stop of the machine MUST be recorded too
- [25.6-13] a program that uses these records MUST be given the header and the
  library of utmps in one step. The build MUST offer no way to give it one of
  them
- [25.6-22] a failed login MUST be written to its own record and never to the
  history, which everybody can read. The `updwtmpx` of utmps as its author
  publishes it ignores the name of the file and always writes to the history.
  It, or the program that calls it, MUST therefore be changed first
- [25.6-23] a failed login MUST NOT appear in the list of present logins.
  Nobody has logged in
- [25.6-14] the build MUST check that the layout of a record is the same in the
  program and in the daemon, and MUST fail if it cannot tell

Rules 25.6-13 and 25.6-14 exist because half a change is invisible. The C
library declares the same functions with another layout. A program compiled
against one and linked to the other runs, reports no error and writes damaged
records.

A file that is protected only by its mode does not meet [25.6-8]. Anyone
who may write to it can name any user, and a write that fails alerts nobody.
NIST SP 800-171 asks for more: records that lead to one person, an alert when
recording fails, and protection against changes (3.3.2, 3.3.4, 3.3.8, 3.3.9).
These records are one source of evidence. They are not the audit trail
(§18.10.1), and no claim of compliance follows from them.

[25.6-15] **Conformance**: in the finished system, every program that uses
these records takes the functions from utmps and not from the C library. The
check MUST include `utmps_getutxent_r`, which only utmps has. Every other name
exists in both libraries, so finding it proves nothing.

Not met ([25.6-15]): one library of Samba uses the C library's functions. It
cannot be built with utmps as it is, and nothing here runs it. The login screen
takes them from utmps now. A failed login goes to a record of its own, which
was shown with the programs and not yet on a built system.

#### Realtime priority and locked memory

Audio work needs two privileges that an ordinary user does not have.

| privilege | how it is granted |
|---|---|
| realtime priority | PipeWire asks `rtkit` over the message bus. `rtkit` asks the authorization framework, where a rule grants it to the `audio` group |
| locked memory | a limit set at login for the `audio` group. No daemon can grant it |

The rule is needed because the audio services start with the machine (§6.3) and
belong to no session, and `rtkit` refuses a program without one. PipeWire has
no second way: its own limit is zero, and nothing after the change of user can
raise it.

Membership of the `audio` group is therefore a privilege (§18).

The login limit covers realtime priority as well, for a program that asks the
kernel directly instead of `rtkit`.

**Rules:**

- [25.6-16] `rtkit` MUST require a limit on the processor time that a realtime
  thread can use without a pause. The kernel ends a program that exceeds it
- [25.6-17] the limits that are set at login MUST NOT contain that one, because
  the compositor has realtime priority too and would be ended. There the
  kernel's own rule keeps a share of each processor for ordinary programs, and
  that rule MUST stay on
- [25.6-18] the limits MUST be set where a person logs in, and MUST NOT be set
  in the part of PAM that `doas` and the screen locker share. There they would
  be applied at every password prompt
- [25.6-19] the limits file MUST be named by its full path. The PAM module's
  built-in path leads into the store, so nothing reads a file in
  `/etc/security`
- [25.6-20] a privilege whose loss nobody would notice MUST be checked while
  the system runs, and its loss MUST be reported as a fault. Realtime audio is
  one
- [25.6-21] automatic login is off. Where it is switched on, a desktop holds
  these privileges and nobody has given a password. Removing the one MUST
  include a decision about the other

**Conformance**: read the limits of a program that was started from the desktop
after a login at the login screen. A remote login does not run PAM here and
shows the limits of an ordinary user.

### 25.7 Time

DISPOSITION: REPLACED

#### Components

- hibernate-resume
- timesync

| component | disposition |
|---|---|
| timesync | REPLACED by `chronyd` |
| hibernate-resume | OMITTED. It wakes a machine whose memory was written to the disk. That needs encrypted swap (§25.9), because everything in memory lands there |

| when | what keeps the clock right |
|---|---|
| the machine starts | `hwclock` sets the clock from the hardware clock. On hardware without one, the build layer continues from a time that it saved to a file |
| the machine runs | `chronyd` compares it with a server on the network, which has to prove who it is |
| the machine stops | `hwclock` sets the hardware clock from the clock |

**Rule:**

[25.7-1] A desktop MUST NOT offer hibernation while the machine cannot wake
from it. The session would be lost.

Not met ([25.7-1]): the session tracker reports hibernation as possible without
looking for a way to wake.

Both halves of the clock are needed. Without the network the clock drifts by
seconds a day, and each stop writes the error into the hardware clock for the
next start.

The hardware clock always runs in UTC.

**Rules:**

- [25.7-2] a generation MUST carry the date of the newest source that its lock
  file names. That date is the same each time it is built
- [25.7-3] a clock that is earlier than that date is wrong. It MUST be set to
  it before anything checks a certificate
- [25.7-4] the machine MUST start and offer a login whatever the clock says
- [25.7-5] the clock MUST NOT be moved on the word of one server. At least two
  that belong to different operators MUST agree
- [25.7-6] when they do not agree, or too few of them answer, the clock runs
  on, and the status report (§9.2) MUST say since when
- [25.7-7] a deployment MUST be able to declare a receiver for the time of
  satellites as a source. It counts like one server. A deployment MAY declare
  that the machine has no network. The receiver is then enough alone, as an
  exception to [25.7-5], for as long as no network is connected, and the report
  MUST say so
- [25.7-8] the list of servers MUST be such that no two of one operator are
  enough. The program that sets the clock counts servers and knows no operators

Not met ([25.7-6], [25.7-7]): the status report does not say when the servers
disagree. A receiver cannot be declared.

#### Where the clock may jump

The clock may jump at these points and at no other ([3.8-24]):

| when | how far | who records the size |
|---|---|---|
| the clock is earlier than the date of the newest source ([25.7-3]) | to that date | the step that sets it |
| the time service has its first answer that counts, and the clock is off by more than ten minutes | to that time | `chronyd`, in its log |
| a person sets the clock by hand, with network time off | as the person says | the program that sets it |
| a leap second | one second | the kernel, in its messages |

An answer counts when servers of two operators agree ([25.7-5]), or when it
comes from a receiver that is enough alone ([25.7-7]). The first one is counted
from each start of `chronyd`: with the machine, when a person switches network
time on, when a new generation changes the service, and after a fault. Where
the clock is off by less, and for every later answer, the correction is
gradual.

The time that the machine takes at its start, from the hardware clock or, where
there is none, from a file in which it was saved, is no jump, because it had no
time before.

The time service may jump once because an empty battery, or another system that
keeps local time, can leave the clock hours or years wrong. A gradual
correction would then take days or months, and no certificate would be accepted
until it was done. For the same reason the first answers are accepted without
checking the dates in the certificates of the servers. That is why one answer
is not enough.

On a desktop edition a person can switch network time off and set the clock by
hand. While network time is on, setting it by hand is refused.

### 25.8 Network

DISPOSITION: REPLACED

NetworkManager sets up the network (§20.7) and runs `dnsmasq`, which looks up
names.

#### Components

- imds
- network
- nss-myhostname
- nss-mymachines
- nss-resolve
- nss-systemd
- resolve

| component | disposition |
|---|---|
| network | REPLACED by `NetworkManager` |
| resolve | REPLACED by `dnsmasq`, which NetworkManager runs |
| nss-myhostname | REPLACED. `/etc/hosts` holds the machine's name (§25.6) |
| nss-resolve | REPLACED by the C library, which asks `dnsmasq`, and on a desktop by `nsncd` in front of it |
| nss-systemd | REPLACED. Every account is in `/etc/passwd` (§18.6) |
| nss-mymachines | OMITTED. It finds containers by name (§25.10) |
| imds | OMITTED. It reads settings from a cloud provider, and no edition is made for a cloud |

The first two install several programs:

| program | disposition |
|---|---|
| systemd-networkd | REPLACED by `NetworkManager` |
| networkctl | REPLACED by `nmcli`, and by `nmtui` on the text console |
| systemd-networkd-wait-online | OMITTED. No service waits for a network. `nm-online` does this if one ever has to |
| systemd-network-generator | OMITTED. No network is set up from the kernel command line. `nm-initrd-generator` would |
| systemd-resolved | REPLACED by `dnsmasq` |
| resolvectl | REPLACED by `nmcli`, which shows and sets the name servers of a connection |

A network card keeps the name the kernel gives it. On a machine with several
cards the names can change places from one start to the next.

#### Looking up names

NetworkManager writes `/etc/resolv.conf`, which names the machine itself.
There it runs `dnsmasq`, gives it the name servers of each connection, and
starts it again when it ends. The names of a VPN are asked only of the servers
of that VPN.

Printers, televisions, and other computers announce themselves under names that
end in `.local`. On a desktop, `avahi` hears them, and `nsncd` takes the
questions of every program and asks `avahi` for those names. `avahi` announces
nothing about this machine. When one of the two is not running, all other names
are still found.

**Rules:**

- [25.8-1] names inside the local network and inside a VPN MUST be found, and
  the sign-in page of a public Wi-Fi MUST open. The resolver MUST therefore ask
  the servers that a network offers for the names that belong to it
- [25.8-2] a desktop edition MUST tell the person that a network wants a
  sign-in, and open its page
- [25.8-3] IPv4 and IPv6 MUST both work, alone and together. Wi-Fi networks
  protected by WPA2 and by WPA3 MUST both be joined, and an open network MUST
  be shown as one
- [25.8-4] who is asked for names and for the time by default MUST be written
  in the user guide, and a person MUST be able to change both
- [25.8-5] a connection that a person adds is state (§27.2). It MUST survive an
  update and a rollback
- [25.8-6] a change of the connections that is made from another machine MUST
  go back by itself after a declared time, unless the person confirms it over
  the changed network. What it replaced MUST be on the disk, so that it also
  goes back when the machine restarts meanwhile. The status report MUST show
  that a change waits, and MUST show it as a fault when going back failed
- [25.8-7] where the user guide shows how to use this machine as the gateway of
  a network, it MUST name the programs that forward and filter, and MUST say
  what happens to the network while this machine restarts

Not met ([25.8-1] to [25.8-4], [25.8-6], [25.8-7]): nothing notices that a
network wants a sign-in, and nothing opens its page. The user guide names who
is asked for names and for the time, and how to change both. Nobody has tried
that on a built system. A real VPN, IPv6, and WPA3 have not been tested.
Answers are not verified (DNSSEC), and questions are not encrypted.

Accounts from a directory service are a separate matter ([18.6-14]).

NetworkManager can take back a change by itself (`nmcli device checkpoint`). It
keeps what was before in memory only, so a restart loses it.

Not chosen: an edition for routers. For it: a router that goes back by itself
after a bad update. Against it: wireless drivers, rules that differ by country,
and a whole network that stands still when one person makes a mistake. OpenWrt
is made for this. What is kept: a server of this system can be the gateway of a
small network, and the guide says how.

### 25.9 Storage, encryption and images

DISPOSITION: REQUIRED, NOT BUILT

What is required and missing is encryption at rest: nobody can read the disk of
a machine that is switched off without its key. The enterprise class of §1
needs it, and so does every portable computer. §17.7 says what the installer
offers. The other components have a replacement, or are products of systemd
that nothing here requires.

#### Components

- cryptenroll
- cryptsetup
- dissect
- home
- import
- integritysetup
- mountfsd
- repart
- storage
- storagetm
- sysext
- sysupdate
- userdb
- validatefs
- veritysetup
- vpick

| component | disposition |
|---|---|
| cryptsetup | REQUIRED, NOT BUILT. It opens encrypted disks |
| cryptenroll | REQUIRED, NOT BUILT. It adds and removes the keys of an encrypted disk |
| integritysetup | OMITTED. §27.11 owns what may be claimed about integrity |
| veritysetup | OMITTED. As above |
| repart | REPLACED by the installer (§17), and by `grow-root` on a virtual machine whose disk has grown |
| sysupdate | REPLACED by generations (§19) |
| sysext | OMITTED. A generation is changed by building the next one |
| dissect | OMITTED. Systems are not delivered as disk images. A generation of the store does that work |
| mountfsd | OMITTED, like `dissect` |
| validatefs | OMITTED, like `dissect` |
| vpick | OMITTED, like `dissect` |
| storage | OMITTED. It lists storage for systemd's own services |
| storagetm | OMITTED. It offers the machine's disks over the network |
| home | OMITTED. Home directories do not move between machines |
| userdb | OMITTED. Accounts are declared (§18.6) |
| import | OMITTED. It fetches images for containers (§25.10) |

`mstack` is listed at §25.1. It is one of these image tools, and is OMITTED for
the same reason as `dissect`.

**Rules:**

- [25.9-1] the passphrase MUST be asked for on the screen of a machine that has
  one, and typed with the keyboard layout chosen while installing. The machine
  declaration lies on the encrypted disk, so the layout MUST also be kept where
  the initramfs can read it
- [25.9-2] the installer MUST give the person a recovery key, separate from the
  passphrase, and MUST say that without either the data is lost
- [25.9-3] a security chip MAY open the disk. It MUST NOT be the only way
- [25.9-13] a person MUST be able to choose that the disk opens only with two
  things together: the chip or a hardware key, and a passphrase. Whoever has
  the computer then lacks the passphrase, and whoever saw the passphrase lacks
  the computer. The recovery key still opens the disk alone ([25.9-2])
- [25.9-14] the question for the passphrase SHOULD come with a sound, so that a
  person who cannot see the screen knows when to type
- [25.9-10] every action that changes what the chip measures MUST prepare the
  chip before the next start: an update, the confirmation of a generation, a
  change of the boot menu, and a change of the firmware's keys or lists. It
  MUST do so for each start that can come next: the new generation, the same
  one after it is CONFIRMED, and FALLBACKBOOT. If that fails, and for any other
  entry of the boot menu, the passphrase is asked for, or the recovery key
  where [5-14] demands it, and the screen MUST say why
- [25.9-7] a machine whose disk opens without a passphrase MUST NOT offer a
  shell without a password: not on the text console, not from the initramfs,
  and not through an entry of the boot menu. Whoever steals it only has to
  switch it on. Such a shell MUST accept the recovery key of the disk, so that
  the owner keeps a way in when no service starts
- [25.9-8] the chip MUST give the key only for the measurements that §18.10
  names
- [25.9-9] once the initramfs hands over to the system, the chip MUST NOT give
  that key again before the next start, whether or not it was the chip that
  opened the disk. Otherwise somebody can put in a disk of their own with the
  expected label, open it with their own passphrase, and ask the chip for the
  real key. This MUST be tested with an exchanged disk
- [25.9-4] swap MUST be encrypted when the root filesystem is
- [25.9-5] the boot filesystem stays readable, so it MUST be protected by
  signatures (§18.10)
- [25.9-11] the boot filesystem MUST NOT hold anything that is secret or tells
  about a person: a key, a password, or the name of a person, an account, or a
  network. This includes what is inside the initramfs. A test MUST read the
  finished files
- [25.9-12] where Secure Boot is off, or the machine has only BIOS, the
  installer and the report of §18.10 MUST say what encryption then does: it
  protects a computer that was stolen or lost, and not one that somebody had in
  their hands and gave back

#### Why the boot filesystem is not encrypted

GRUB can ask for the passphrase itself, so that the kernel lies on the
encrypted disk. Limine cannot, and its makers do not want it. What that would
add, and what is asked for here instead:

| somebody | GRUB opens the encrypted disk | the rules here |
|---|---|---|
| reads the disk of a computer that is off | sees GRUB, and nothing of the system | sees the kernel, the initramfs, and the menu, and nothing private in them ([25.9-11]) |
| changes the boot files, without Secure Boot | replaces GRUB, which is not encrypted, and reads the passphrase at the next start | replaces the kernel or the bootloader, with the same result |
| changes the boot files, with Secure Boot | the firmware refuses a changed GRUB | the firmware or the bootloader refuses every changed file ([18.10-42]) |
| takes the computer, whose chip opens the disk | the chip gives the key for the expected records only, and GRUB asks for the passphrase before its command line opens | the same ([25.9-7], [25.9-8]) |
| takes the computer, or has seen the passphrase | can ask for a key from the chip together with a passphrase (manual of GRUB 2.16) | asked for by [25.9-13] |

An encrypted boot filesystem hides the kernel. It does not protect the program
that asks for the passphrase, and only a signature does. The initramfs is also
the better place to ask. It has all the memory, the drivers for the screen and
the keyboard, and the layout that the person chose ([25.9-1]).

#### How encryption is built

The build layer has what is needed. The setting `has-initrd-cryptsetup` makes
the initramfs open every LUKS volume whose label is in the list
`boot.initrd.encrypted-root.labels`, and ask for the passphrase. Without a list
the build fails, so a mistake there cannot produce a system that does not
start.

Which volumes are encrypted is declared for each deployment. §27.11 keeps
encryption apart from checksums and signatures.

**Conformance**: the setting decides whether the initramfs opens a disk, so
read the setting. That the program `cryptsetup` is present proves nothing.

Not met ([25.9-1], [25.9-2], [25.9-4], [25.9-5], [25.9-7] to [25.9-14]):
no edition sets it, and the installer does not offer encryption. The initramfs
asks on the serial port only, with the US keyboard layout. Nothing on the boot
filesystem is signed (§18.10). Nobody has read the finished boot files for
private text.

### 25.10 Containers and virtual machines

DISPOSITION: REQUIRED, NOT BUILT

A container runtime is required. The AI server and the enterprise deployment of
§1 receive their software in containers.

#### Components

- machine
- nspawn
- nsresourced
- oom
- portable
- vmspawn

| component | disposition |
|---|---|
| nspawn | REQUIRED, NOT BUILT. podman is to replace it |
| machine | OMITTED. A register of running containers and virtual machines, which a runtime does not need |
| vmspawn | OMITTED. It starts virtual machines |
| nsresourced | OMITTED. It lends user numbers to containers without root |
| portable | OMITTED. It runs services from disk images (§25.9) |
| oom | REPLACED by `memory-guard`. When all programs together stand still for memory 40% of the time, it has the kernel end the largest one. No program can be spared by name |

The engine is to be podman, without root. It needs no service of its own, so a
container is an ordinary process of whoever starts it. It needs two privileged
programs, `newuidmap` and `newgidmap`, and a range of extra user and group
numbers for each person. No two people may share one, and none may overlap the
ranges of [18.6-10].

**Rules:**

- [25.10-1] a person MUST be able to run a container without becoming root, and
  the container MUST NOT have more rights than the person
- [25.10-2] a container that a person starts belongs to that person's session
  or to the per-user tree (§6.3). A switch to a new generation MUST NOT stop it
- [25.10-3] a container that the machine itself needs MUST be a service in the
  system definition like any other (§0.7), with its image named by digest
- [25.10-4] a limit on a container that this system cannot enforce (§21.4) MUST
  be refused, and MUST NOT be accepted without effect

Not met ([25.10-1] to [25.10-4]): no edition has the engine or the two
programs, and nothing gives a person such a range.

Flatpak does not meet it either. It confines applications (§3.4).

#### Virtual machines

A person who develops systems, or who needs one program from another system,
runs that system in a virtual machine. QEMU does this, with the kernel's KVM
and libvirt. An edition need not contain them.

**Rules:**

- [25.10-5] a person MUST be able to add them to the machine declaration as one
  choice. The device that KVM needs, the service, and the network for the
  guests come with it
- [25.10-6] a guest MUST be able to reach the network, and the machine MUST NOT
  accept more connections from outside because of it (§18.2). Which addresses
  and ports are open to the guests MUST be in the list of [18.2-12]
- [25.10-7] a change to a new generation MUST NOT stop a guest that is running.
  Before a restart, the guests MUST be asked to shut down and given a stated
  time

Not met ([25.10-5] to [25.10-7]): no such choice exists. The firewall refuses
what is to be forwarded, so a guest would have no network.

### 25.11 Measured boot, tpm and Secure boot

DISPOSITION: REQUIRED, NOT BUILT

§18.10 owns both requirements and the way they are built.

#### Components

- bless-boot
- boot
- bootctl
- creds
- kernel-install
- keyring-setup
- keyutil
- measure
- pcrextend
- pcrlock
- sbsign
- tpm2-setup
- ukify

| component | disposition |
|---|---|
| boot | REPLACED by Limine (§5.1) |
| bootctl | REPLACED by `boot.loader.update`, the build layer's step that writes the menu |
| kernel-install | REPLACED by the same step, which copies a generation's kernel and initramfs to the boot filesystem |
| bless-boot | REPLACED by `boot-trial`: a new generation gets one start and has to prove itself (§19.7) |
| ukify | REQUIRED, NOT BUILT, by a program that is not systemd code. It joins kernel, initramfs and command line into one signed file (below) |
| sbsign | REQUIRED, NOT BUILT. It signs the bootloader. The signature covers what every generation boots (§18.5) |
| keyutil | REQUIRED, NOT BUILT. It handles the keys for that |
| pcrextend | REQUIRED, NOT BUILT. It records what was started. Limine does so when `measured_boot` is set |
| measure | REQUIRED, NOT BUILT. It works out which records to expect. §18.10 names the ones to rely on |
| creds | UNRESOLVED (§25.13). It keeps the secrets of services so that only this machine can read them |
| tpm2-setup | UNRESOLVED, like `creds`. It prepares the security chip to hold such secrets |
| pcrlock | UNRESOLVED, like `creds`. It releases a secret only to a system that started as expected |
| keyring-setup | OMITTED. It gives the kernel certificates to check signed volumes with, and there are none (§25.9) |

#### What it costs

Where an owner builds a system of their own, Limine carries a hash of its
configuration, and the configuration changes with every generation. The
bootloader is therefore signed again at every rebuild, and the owner's key has
to be on that machine.

A published generation is one file that the project signs once ([18.10-43]), so
no private key lies on the machine. Limine still shows the menu and takes the
selection for one start, and BIOS machines, which have no Secure Boot, are not
affected. An earlier version declined such files, because it took them for a
replacement of the bootloader.

The build layer offers nothing for Secure Boot or measured boot, so this work
is the project's own.

### 25.12 Miscellaneous tools

DISPOSITION: OMITTED

Conveniences that need no equivalent, with one exception. If one is wanted, it
is an ordinary package and not a task of the init system.

#### Components

- id128
- manifest
- ptyfwd
- report
- rpm
- sysinstall
- varlink-monitor
- varlinkctl

| component | disposition |
|---|---|
| id128 | OMITTED. It prints identifiers. `/etc/machine-id` holds the machine's (§24.7.1), and the kernel publishes that of the boot |
| manifest | OMITTED. It lists the files of a directory with their hashes. The store has a hash for each of its paths |
| ptyfwd | OMITTED. It runs a command in a terminal of its own |
| report | OMITTED. It collects figures about the machine, to be sent elsewhere. `saxum-status` tells the owner, and sends nothing |
| rpm | OMITTED. Macros for building RPM packages |
| sysinstall | REPLACED by the installer (§17) |
| varlink-monitor | OMITTED. It watches the connections between systemd's own services |
| varlinkctl | OMITTED. It talks to systemd's own services |

### 25.13 Unresolved

DISPOSITION: UNRESOLVED

This is the backlog of section 25, and the record of abilities of systemd that
this system does without. systemd has some of them in a component and some only
as an option in a unit file, where a list of components cannot show them.

#### Open

| part | what is missing |
|---|---|
| `mtd_probe`, `iocost` | two programs of `udev` (§25.3) |
| `creds`, `tpm2-setup`, `pcrlock` | keeping the secrets of a service so that only this machine, started as expected, can read them (§25.11) |

**Rule:**

[25.13-1] An entry MUST stay open until an equivalent is found, or until a
reason to do without it is recorded.

#### Done without

| ability of systemd | here |
|---|---|
| one store of all logs that can be searched by any field | each service has a log of its own. The records of all of them can be sorted by time and start of the system (§3.8). No recovery step may assume a searchable store |
| a service started by a timer | a supervised service waits until the time has come, as the monthly reading of the disks does. `saxum-status --human` lists these jobs and what each did last. There is no cron, and nothing for a person's own jobs |
| a service started when a file changes | a supervised service would watch the file. Nothing needs this today |
| a service started or stopped because another one changed | not possible. It would decide dependencies while the system runs, which §0.6 forbids |
| a tree of control groups over all services | not used for services (§21.4). A login session has a group of its own (§25.4) |

#### Components

- analyze
- cgls
- cgtop

| component | disposition |
|---|---|
| analyze | REQUIRED, NOT BUILT. §14 requires the time a start takes to be measured, and nothing measures it. The supervisor's own log has the time and the order in which services started (§3.8) |
| cgls | OMITTED. It shows which processes belong to a service. `saxum-status` names the first process of each service, and nothing lists the others |
| cgtop | OMITTED. It shows what each service uses. Nothing reports that here. The usual programs show it for each process |

#### What ends when a service is stopped

§0.7 has each service declare one of three scopes:

| scope | what is ended |
|---|---|
| alone | the process of the service |
| leads | that process and its process group. A child that starts a group of its own escapes |
| contains | every process of the service. It runs in a PID namespace, which the kernel empties when the first process ends |

Only the third is a guarantee.

#### Limits and privileges of a service

The fields of §0.7 become a chain of small programs in front of the service:

| what | program |
|---|---|
| the account it runs as | `s6-envuidgid`, `s6-applyuidgid` |
| resource limits, real-time ones too | `prlimit` |
| the privileges it can ever have | `setpriv` |

**Rule:**

[25.13-2] A service that needs more than the kernel's default limits MUST
declare it. `limits.conf` reaches only people who log in, and not the
supervision tree.

### 25.14 Coverage statement

**Rules:**

- [25.14-1] every component of systemd MUST stand in exactly one list
  of components in section 25, with exactly one disposition
- [25.14-2] a program MUST compare those names with the list of section 25's
  SOURCE. It MUST fail for a name that is missing, that stands twice, or that
  systemd does not have, and for one without exactly one row in the table of
  its section

`scripts/docform.py` is that program. It reads the list of systemd's
directories that the implementation keeps, and `scripts/check-systemd-parts.py`
there asks whether systemd has a newer one.

#### What full coverage does not show

- that an equivalent does the same as the original. §23.8 defines conformance
- that the disposition is right. The program compares names only
- that a row marked REQUIRED, NOT BUILT is built
- that the programs of others do well without systemd

#### A program that asks systemd a question

Some programs ask systemd something, get no answer, and go on as if the answer
were "no". Nothing is missing and nothing fails, and the result can be wrong:

- the desktop's power daemon asks whether the machine is virtual. It then
  treats a virtual machine as a real one
- a desktop module waits to be told that a process was killed because memory
  ran out. Nobody tells it

Others are right by accident: the program that starts Plasma asks whether a
unit exists, and "no" is true here.

**Rules:**

- [25.14-3] for every interface of systemd that programs ask, what each of them
  does without an answer MUST be determined. If that is wrong here, the system
  MUST declare the right value for it
- [25.14-4] where a program stores such an answer in a person's settings, a
  corrected default does not reach the accounts that already have it. They MUST
  be corrected too
- [25.14-5] if a component is left out that reported something, this section
  MUST say what reports it now, or that nothing does

Not met ([25.14-4]): the corrected answer about sleep lies in the system's
defaults. An account that stored the old one keeps it.

### 25.15 Confinement

DISPOSITION: REQUIRED, NOT BUILT

What a service may reach while it runs. systemd restricts that with options in
a unit file, such as `ProtectSystem=` and `PrivateTmp=`. §18.4 covers
applications, and §25.13 what ends when a service is stopped.

#### The mechanisms

| restriction | mechanism | how it is checked |
|---|---|---|
| which files it sees | `bubblewrap`, Landlock | the built run script contains it |
| which devices and other processes it sees | `bubblewrap` | the same |
| which system calls it may make | seccomp | the same |
| which account and limits it has | the programs of §25.13 | the same |
| that it gains no privilege | `setpriv` | the same |
| what the kernel lets it do whatever it asks for | AppArmor (§18.10) | a running process has the profile, read after a cold start (§18.2) |

A service that needs a file, a camera, or a picture of the screen from outside
its bounds asks the desktop portals (§3.7).

**Rules:**

- [25.15-1] the confinement of a service MUST be declared where the service is
  declared, and the build MUST turn it into the chain in front of the service.
  A wrapper that somebody edits on the machine does not count
- [25.15-2] each restriction MUST name its mechanism and its check
- [25.15-3] a mechanism that exists in the kernel confines nothing by that. A
  statement about AppArmor MUST say whether it is active, whether a profile is
  loaded and enforced, or whether a process has it
- [25.15-4] a process whose profile cannot be read MUST be reported as unknown,
  and not as unconfined
- [25.15-5] of the services that need confinement, those that take data from
  a network or from strangers MUST be confined first

Not met ([25.15-1], [25.15-5]): one program is confined, by AppArmor. No
service declares a confinement.

Not decided: which service gets which restriction. That list is made when the
declaration exists.

#### No tool of our own

A tool that combines all of these was proposed and turned down. It would be one
more layer over the same parts of the kernel, and would hide which restriction
comes from where. That is to be reconsidered if a restriction is needed that
none of the mechanisms gives.

Not chosen:

- `firejail`. It is a setuid program, so an error in it can give somebody the
  rights of root. `bubblewrap` needs no such bit here
- `minijail` and `nsjail`. They use the same parts of the kernel as
  `bubblewrap`, which is already here

### 25.16 Closure disposition record

STATUS: REQUIRED, NOT BUILT

§0.9 forbids systemd store paths in a generation, and requires a disposition
for each one that is found. This is the record of them. It is kept in the
implementation repository, in `docs/closure-disposition.md`.

It is a different list from the lists of components. Those name what systemd
consists of, and this one what a built system contains.

| field | content |
|---|---|
| path | the store path. One component can have several |
| disposition | EXECUTED or REFERENCED-ONLY (§0.9) |
| retained by | for REFERENCED-ONLY, what refers to it, exactly enough to look again without a new search |
| generation | the one that was read |
| instrument | what it was read with |

**Rules:**

- [25.16-1] a row MUST have every one of these fields. One without counts as no
  disposition
- [25.16-2] a search for store paths MUST also cover the encodings that Nix
  does not search
- [25.16-3] a generation that was read and has no such path MUST have a row
  that says so. An empty record means that nobody looked
- [25.16-4] a check MUST NOT write the record. Otherwise it could make itself
  pass

Not met ([25.16-1] to [25.16-4]): the file does not exist. A server that was
built earlier has no such path, and nothing records that. The one program that
dispositions a closure path keeps its verdict in its own output and writes no
file, so there is no record for a check to write to.

## 26. Fault management model

STATUS: REQUIRED

### 26.1 The fault object

An error that this system records is a *fault object*: it has a schema, a
stable identity, and enough captured state to diagnose it without making it
happen again. A log line can tell the story of a fault. It is never the fault.

**Rules:**

- [26.1-1] anything that decides whether the system is healthy MUST read fault
  objects and not log text
- [26.1-2] each of these MUST become a fault object: a service that reached its
  restart limit (§0.7), a program that crashed, and an error of the storage or
  the hardware. A foreign program need not know the schema. Its error becomes a
  fault object where this system first records it
- [26.1-3] a fault object MUST NOT change anything about the system. It can be
  the reason to build a new generation, and never alters the current one (§0.8)

Not met ([26.1-1], [26.1-2]): `saxum-status` decides from the size and the
content of logs. The fault log that it should read is not built (§26.5), and
only a program that crashed leaves a record.

#### A disk that is about to fail

**Rule:**

[26.1-8] Each disk that can report its own health MUST be asked by a declared
schedule. A disk that expects to fail is a fault object, and a desktop edition
MUST show it to the person.

Not met ([26.1-8]): no edition asks.

#### Errors of the memory and the processor

Many machines can report them. Without a report, a person with failing memory
blames the system or loses files.

**Rules:**

- [26.1-9] each such error that the hardware reports MUST become a fault
  object. It names the part as it is printed on the board, where the firmware
  tells it, and says whether the error was corrected
- [26.1-10] one that was not corrected, and a corrected one that comes back
  from the same part, MUST be shown to the person on a desktop edition, with
  what to do next
- [26.1-11] the kernel MUST stop using a page of memory that keeps failing,
  where it can
- [26.1-12] a machine whose memory cannot report errors MUST be shown as one
  that cannot tell, and never as free of errors
- [26.1-13] a live medium MUST offer a test of the memory in its boot menu
- [26.1-14] all this MUST be tested with errors that are made on purpose. The
  kernel has a part for that. The test in the boot menu runs without the
  kernel, and is tried on a machine whose memory is known to fail, or on a
  virtual one that is made to

Not met ([26.1-9], [26.1-10], [26.1-12] to [26.1-14]): nothing collects these
errors, and no medium has such a test.

#### What a crash leaves

**Rules:**

- [26.1-4] every program that crashes MUST leave one record. The kernel starts
  the recorder at that moment, so no daemon has to be running
- [26.1-5] the record MUST be written before the memory image. The crash is
  then known even when there is no room for the image
- [26.1-6] the same crash MUST get the same kind on every machine, so that
  reports can be grouped, and crashes in different places MUST get different
  kinds. One memory image for each kind in a day is enough
- [26.1-7] the kernel's last messages before a crash MUST be kept at the next
  start. They are removed from the kernel's own store only once the copy is on
  disk. If it cannot be made, they stay there and the failure is reported

Not met ([26.1-4], [26.1-6]): every deliberate abort of one program gets the
same kind, because the place that is recorded lies in the C library. So does
every crash of one program whose place is not found. A program that crashes
before `/var` is mounted leaves no record.

Not met ([26.1-7]): a UEFI machine keeps them. The `pstore` oneshot moves
what the firmware holds to `/var/log/pstore/` at each start, removes it from
the firmware only once the copy is on the disk, and says on stderr when it
cannot, which is where the logger keeps it. A machine that starts with BIOS
has no such store: there the oneshot finds no directory, exits without a
word, and the messages are gone.

### 26.2 Fault identity

A fault names what failed by an identity that already exists:

- a service, by its name in the graph (§0.7)
- a device or a mount, by the identity that §20, §24, and §27 give it
- the boot in which it was recorded, by the kernel's boot identifier

**Rules:**

- [26.2-1] every fault MUST name its boot by the identifier that §3.8 puts on
  every log line. That boot identity is added to the identity of what failed,
  named in the list above. A second scheme for the same question is a defect. A
  fault that cannot name its boot cannot be matched with the log beside it
- [26.2-2] a record MUST have an identifier that a person can quote

### 26.3 Telemetry and diagnosis are separate

**Rule:**

[26.3-1] Recording a fault and deciding what it means MUST stay separate.
A record is not changed after it was written, and only its declared limit of
age or number removes it. A verdict, such as a health status or "these five
are one fault", is derived, and MUST name the records it came from. A verdict
stored in their place is a defect.

The decision that a service has failed permanently (§0.7) is the smallest such
verdict. It is recorded as a fault object like any other.

Not met ([26.3-1]): the verdict about crashes names the last record and a
number, not each record. The record belongs to the person whose program
crashed, who can change it.

### 26.4 Recovery is declared, not improvised

**Rules:**

- [26.4-1] §0.7 declares what each service does at permanent failure, and a
  failure passed to a wider scope MUST be handled under that scope's own
  declaration. The chain ends at the system. What the system will do about any
  permanent failure can therefore be read from the build before it happens
- [26.4-2] acting on a fault MUST use the control boundary of §9. No part of
  fault management gets control of a service that §9 does not grant

Not met ([26.4-1]): no service declares its recovery disposition (§0.7).

### 26.5 The recorder reports its own failure

A recorder that stopped and a system without faults look the same: an empty
log. That is failure in the reassuring direction, which this document treats
as the worst kind.

**Rules:**

- [26.5-1] the fault log MUST be able to report that it failed to record, by a
  route that does not depend on the recorder. The supervisor's view of the
  service is the least of these
- [26.5-2] a running process is not proof of a working recorder. The recorder
  MUST write a record of its own at a declared interval, and the absence of
  that record is a failure
- [26.5-3] the storage it writes to MUST be a declared dependency. A recorder
  that opens its file before the disk is mounted writes under the mount,
  successfully and out of reach. One that opens files as it needs them can do
  this for some of them only
- [26.5-4] a step of capturing a fault MUST NOT wait without a limit for
  anything outside the declared dependencies. A capture that waits turns a
  crash into a hang, and a hang leaves no record
- [26.5-5] what a step waits for MUST be declared where the build can read it
- [26.5-6] a capture MUST name the code that failed, by its file and the place
  in it at least. One that cannot is a failure to record, and MUST be reported
  as one

Not met ([26.5-1], [26.5-2], [26.5-6]): the fault log is not built, and no
recorder writes a record of its own at an interval. A crash record that names
no place says "unknown", and nothing reports that.

### 26.6 What this section does not define

The fields of the schema, the format on disk, the rules of diagnosis, the way
code is named, and the mechanics of capture belong to the implementation. This
section constrains them.

Sending crash reports off the machine is DEFERRED. What leaves a person's
machine is the owner's decision and needs a record of its own.

## 27. Storage model and generation transaction

STATUS: ADOPTED, NOT BUILT (by the system owner, whose ruling is in §27.9)

This section is the contract that a filesystem must satisfy to hold this
system. §27.9 names the filesystems and their roles. §24 is the policy for one
of them.

### 27.1 Core principle

The filesystem is a *backend*. What a generation is, when it is committed, when
it can be returned to, and how it is recovered are defined by this model, and
never by what a filesystem happens to offer.

**Rules:**

- [27.1-1] a backend's own term (subvolume, dataset, pseudo-filesystem) MUST
  NOT appear in the model, except to say how that backend provides something
  the model names
- [27.1-2] a statement about storage in this document MUST stay true when the
  backend is replaced
- [27.1-3] a backend MUST be admitted only by declaring its capabilities
  (§27.3) and passing the same transaction rules. Resembling an admitted one is
  not enough

### 27.2 Storage domains

State is divided by how long it lives, not by where it is mounted:

- **system**: operating system state that belongs to a generation
- **store**: the Nix store, and what is needed to resolve a generation
- **persistent**: state that is meant to outlive generations
- **build**: large, short-lived state of builds
- **cache**: data that can be made again
- **recovery**: what is needed to recover a system that starts
- **boot**: what is needed to select a generation

**Rules:**

- [27.2-1] rollback restores state that belongs to a generation. It MUST NOT
  touch persistent state unless a person asks for that explicitly (§19.7)
- [27.2-2] a backend MAY keep several domains together physically. Their
  ownership stays separate
- [27.2-3] a domain that a deployment does not provide is absent. It MUST NOT
  be treated as part of a neighboring one
- [27.2-4] everything in the cache domain MUST be safe to delete at any time. A
  program MUST NOT keep something there that exists nowhere else
- [27.2-5] a cache that this system makes MUST have a limit, and MUST be
  ignored when another version of its program wrote it

### 27.3 Backend capability declaration

A backend declares each capability at exactly one level:

- **native**: provided directly, with documented behavior
- **composed**: provided through an explicit lower layer
- **emulated**: built above the backend, at a stated weaker guarantee
- **limited**: available only under stated conditions
- **unavailable**: not provided
- **unsafe**: possible, and not acceptable for a transaction

**Rules:**

- [27.3-1] a backend MUST NOT be reported as giving a guarantee it cannot give
- [27.3-2] an operation that cannot be atomic MUST NOT be called atomic
- [27.3-3] a missing capability MUST be declared, and MUST NOT be silently
  emulated with a weaker guarantee
- [27.3-4] a level is read from a measurement, and changes only when a
  measurement does. A copy of a declaration MUST be checked against the
  original
- [27.3-5] where a capability is needed and missing, the system MUST select
  another backend, or go on with less after the owner explicitly accepts that,
  or refuse to install
- [27.3-6] an error of a backend MUST be passed on as one of these, with the
  backend's own message: no space for data, no space for metadata, not durable,
  damaged, capability missing, busy, device failed, or unknown. "Unknown" MUST
  NOT be treated as success
- [27.3-7] every declaration MUST answer the same questions, so that two can be
  compared: checkpoints, checkpoints that can be written, a hold on one,
  returning to one, which call makes data safe, space for data, space for
  metadata, limits on space, the search for damage, repair, several disks,
  copies to another machine, encryption, what an SSD is told, and what programs
  can use of attributes, access lists, containers, direct access, and swap
  files
- [27.3-8] a declaration MUST exist in a form that a program can read. The
  installer chooses by it ([27.9-3])
- [27.3-9] what was not measured MUST be declared as not measured, and counts
  as unavailable

The list of capabilities belongs to the implementation. This section fixes the
levels and these rules.

Not met ([27.1-3], [27.3-3] to [27.3-9]): neither backend that can hold a root
has a written declaration, so nothing can choose by one. That of HAMMER2 is a
table of its capabilities at one of the six levels, read from the port's own
measurements and held equal to them by a test that the local runner now
carries. A capability the port does not name has no row in it, so what nobody
measured is absent rather than declared unmeasured. No program passes on an
error of a backend in this form.

### 27.4 Generation transaction

A change of generation is a transaction with two durable records:

#### Terms

- **prepared record**: the generation, its parent, its exact Nix closure, its
  checkpoint set (§27.8) and its boot files
- **commit record**: refers to the prepared record by a digest that protects
  its integrity, and carries the sequence number of the commit

**Rules:**

- [27.4-1] a generation MUST count as committed only when its commit record is
  durable. That a command returned success does not show this. Only the flush
  that the backend declares as durable does
- [27.4-23] a package MUST NOT count as present in the store before its
  contents are durable. Otherwise a loss of power leaves empty files that count
  as finished, and a committed generation can name one of them
- [27.4-2] a record that was only partly written MUST be detectable
- [27.4-3] the records MUST be readable in early boot, where only basic tools
  exist (§27.10)
- [27.4-4] the transaction MUST make its checkpoints itself. It MUST NOT rely
  on something that is supposed to run before it
- [27.4-9] the prepared record MUST hold the levels (§27.3) that the backend
  declared then. A later declaration MUST NOT change what an older generation
  promised
- [27.4-10] a new feature of the root filesystem's format MUST NOT be switched
  on while a generation is kept that cannot read it. The system MUST name those
  generations. The installer MUST create the filesystem with a declared list of
  features

**The form of the records**. The program that reads a record in early boot is
another one than the program that wrote it, and it can be older. After an
update that went wrong, last month's system starts with last month's reader and
finds what this month's program wrote.

**Rules:**

- [27.4-15] the exact form of the records MUST be written down before the first
  one is made, so that a reader can be written by somebody who has not seen the
  writer
- [27.4-16] a record MUST begin with its length and then the version of its
  form, so that a truncated copy still reports its length
- [27.4-17] a reader that meets a version it does not know MUST pass over that
  record. It MUST NOT start the generation, and MUST NOT delete the record or
  anything that could belong to it
- [27.4-18] the records of a generation MUST stay readable for the initramfs of
  that generation as long as it is kept, also after a new form was introduced
- [27.4-19] every record MUST be stored twice, in different blocks of the disk,
  so that one damaged block does not take both copies. Two files with the same
  content are not enough where a filesystem stores equal blocks once, as
  HAMMER2 does. There every block of a copy MUST contain the number of that
  copy
- [27.4-24] a record counts when one copy of it is valid: that copy's length
  agrees with its own first field, and its version is one the reader knows
  ([27.4-16], [27.4-17]). The damaged copy MUST be reported and written again.
  This MUST be tested by overwriting a block of one copy on the disk
- [27.4-20] every name in a record MUST say what kind of thing it names, and in
  which filesystem that lies

#### Crash convergence invariant

[27.4-5] After an interruption at any point, recovery arrives at the previous
committed generation, at the newly committed generation, or at an explicit
recovery state. It MUST NOT arrive at an uncommitted generation as the normal
one to boot. A generation that is only prepared is to be cleaned up and is not
a boot target.

**Conformance**: stop the machine at each step of a transaction and start it
again: before the reserve is made, after each checkpoint, after the prepared
record, before and after the commit record is durable, and after the boot files
are written. Each time it arrives at one of the three, and every package of the
generation that starts has the contents that its digest says.

**Rules:**

- [27.4-11] these tests MUST be run for every filesystem that can hold a root.
  They MUST also be run with writes that fail, and with a full disk
- [27.4-12] they MUST be run in the same way for a rollback, for the deletion
  of a checkpoint and of a generation, and for a collection of the store. After
  each, everything that §19.8 and [27.8-3] protect still exists
- [27.4-25] the test of a rollback MUST first write, change, and delete files
  in the persistent domain (§27.2) after the update. After the rollback every
  one of these files MUST be as it was just before it
- [27.4-13] before that, the program that carries out a transaction MUST be
  tested with an invented filesystem that fails on command, and with long
  random sequences of operations whose result is compared with a simple model
- [27.4-14] whatever reads one of these records MUST be tested with damaged and
  random input, and MUST refuse it
- [27.4-21] the tests with a full disk MUST be run one by one: without room for
  data, without room for metadata, and with the reserve in use, as far as the
  filesystem lets these be told apart
- [27.4-22] the tests of an interruption MUST also be run with two faults at
  once: a loss of power with a full disk, with an encrypted disk, and during a
  rollback

Not met ([27.4-1] to [27.4-22], [27.4-24], [27.4-25]): there is no record and
no such test. The installer creates OpenZFS with every feature of its version,
and Btrfs with the defaults of `mkfs.btrfs`.

**Committed and CONFIRMED** are different. A generation is committed before it
has ever booted. It is CONFIRMED (§0.3) when it has passed the test of §19.7.

#### What can be returned to

[27.4-6] A generation can be a rollback target only while it is committed, its
closure is in the store, and its checkpoints can be resolved. If the store no
longer has the closure, the system MUST report the generation as unavailable.

#### One at a time

[27.4-7] These operations touch the same records and MUST NOT overlap: a
commit, a rollback, the deletion of a generation, a change to what the store
must keep, the deletion of a checkpoint, a repair or scrub that changes
checkpoints, and the publication of a boot target. A build outside the reserved
domains MAY continue.

**Rule:**

[27.4-8] A rollback MUST be such a transaction itself and leave the same
records. Changing a pointer without a record is not a rollback.

### 27.5 Reservation and admission

**Rules:**

- [27.5-1] before work that uses space recovery depends on, a transaction MUST
  verify that there is room for its metadata, its checkpoints, its commit
  record, and its boot files
- [27.5-2] space for data and space for metadata MUST be measured separately.
  Either can run out while the other has room
- [27.5-3] the reserve MUST be derived from the largest measured need of the
  deployment. No fixed percentage is right for all
- [27.5-4] a refusal MUST state its reason
- [27.5-5] a transaction that fails at any point MUST leave the last committed
  generation in authority
- [27.5-6] a build MUST NOT be able to use up the reserve
- [27.5-7] the status report (§9.2) MUST show what is total, what is free for
  data and for metadata, how many more files fit where that is limited, the
  reserve and whether it is complete, what kept checkpoints hold, and what the
  next transaction needs. A value that the filesystem cannot give MUST be shown
  as unknown
- [27.5-8] it MUST also name one of four states: enough; warning, when the next
  transaction fits and the one after it does not; no new generation, when the
  next one would touch the reserve; and recovery only, when the reserve is in
  use and nothing but a deletion or a rollback is allowed
- [27.5-9] it MUST also say for each filesystem whether damage was found and
  when all of it was last read, or that this is not known
- [27.5-10] from the state "warning" on, it MUST name the generations and
  checkpoints that may be deleted, those first that free the most space. An
  estimate MUST be marked as one, and an unknown value as unknown. What is
  protected MUST NOT be on this list

Not met ([27.5-1] to [27.5-10]): nothing works out how much space a change of
generation needs, or keeps a reserve. The status report shows nothing about
space. The desktops warn once below 5 GB and once below 1 GB.

### 27.6 Integration points

| subject | owner | what this model adds |
|---|---|---|
| boot entries | §5.1 | no entry may permanently name a generation that the recovery walk cannot resolve |
| activation | §0.8 | activation executes the transaction. The store's own rules do not change |
| identity | §9.1, §23.8 | none. No second set of names is introduced |
| store collection | §19.8 | the closure of a kept generation is a root. Neither side may delete what the other needs |
| snapshots | §24.5 | the producer for Btrfs makes this model's checkpoints |

### 27.7 Non-goals

This section does not:

- require every backend to emulate every capability
- hide differences in guarantees behind a common name
- bring distributed commit into the first implementation
- make documents, databases, or other application data transactional. They keep
  their own rules (§0.12)

### 27.8 Snapshot and checkpoint model

#### Terms

- **checkpoint**: a state of the backend that a transaction, a generation, a
  recovery point, or a person can refer to. A snapshot is one backend's form of
  it, and its name there is not its identity
- **checkpoint set**: the checkpoints that belong to one generation event, one
  for each domain that takes part

Every set declares how consistent it is:

- **atomic**: captured by one operation that guarantees it
- **transactionally coordinated**: made separately and bound by the
  transaction, so that recovery selects one coherent set
- **crash consistent**: each part recovers to a stable state. The parts are not
  provably one instant
- **best effort**: for snapshots a person makes, or for diagnosis

**Rules:**

- [27.8-1] a commit that boot needs MUST NOT rest on best effort
- [27.8-2] a set across several domains MUST NOT claim to be one instant unless
  the stack can prove it. That it belongs to one committed transaction is the
  honest claim, and it is enough

#### Keeping and Deleting

**Rules:**

- [27.8-3] a checkpoint MUST carry a purpose and a retention class. It MUST be
  deleted only when nothing needs it any more: it is not current, no generation
  policy requires it, it is not the oldest state recovery needs, no person
  holds it, and no transaction is using it
- [27.8-4] age alone MUST NOT decide a deletion
- [27.8-5] the system MUST be able to say why a checkpoint is kept, naming each
  reason
- [27.8-6] a deletion is a transaction with the same durable records as a
  creation. The catalog MUST NOT forget a checkpoint before the backend has
  finished
- [27.8-7] an object on the backend that the catalog does not know MUST be set
  aside for review. It MUST NOT be destroyed because it was found
- [27.8-8] recovery SHOULD preserve rather than destroy
- [27.8-11] a restore MUST NOT delete a checkpoint that is newer than the one
  it restores. The command of a filesystem can do that: `zfs rollback -r`
  destroys every snapshot in between. The restore MUST then use another way,
  such as a copy that can be written
- [27.8-12] before a restore changes a domain, it MUST make a checkpoint of the
  state that it replaces
- [27.8-13] a checkpoint that something else on the backend is built on MUST
  NOT be deleted
- [27.8-14] a checkpoint from which a copy is being made MUST NOT be deleted.
  One that the next copy to a named target compares itself with MUST NOT be
  deleted by the system itself. A person MAY give up that target, and MUST be
  told that the next copy will be a full one
- [27.8-9] the catalog MUST be kept where recovery can reach it. It MUST be
  possible to rebuild it, at least partly, from the generation records, the
  backend, and the boot data. Losing it MUST NOT make valid checkpoints
  unusable
- [27.8-10] a checkpoint costs little when it is made and more as the live
  state moves away from it. A report of the cost MUST separate what is known
  from what is estimated. A backend that cannot estimate reports "unknown" and
  never zero

**What a comparison** of the catalog, the backend, the store, and the boot
files can find:

| finding | what follows |
|---|---|
| a checkpoint without an entry | it is set aside ([27.8-7]) |
| an entry without a checkpoint | the generation is no rollback target |
| a commit record without its storage | the generation is no rollback target, and a fault object says so |
| storage without a commit record | an interrupted transaction, which is ended |
| boot files without a generation | the next boot selection removes them |
| a generation in the menu without its boot files | a fault. The files are copied again from the store |

**Rules:**

- [27.8-15] the comparison MUST be made after each start and before each
  deletion. Its result goes into the status report (§9.2)
- [27.8-16] where it cannot be found out whether something still needs a
  checkpoint, the checkpoint MUST be kept
- [27.8-17] while there is a record that the program cannot read ([27.4-17]),
  it MUST NOT end or remove anything for the findings "storage without a commit
  record" and "boot files without a generation". It MUST report them with the
  number of such records. A person MAY remove them after being told. A program
  that is older than the record would otherwise delete what it cannot explain

Not met ([27.8-1] to [27.8-17]): nothing makes, lists, or compares checkpoints.

Replication, promoting a clone, sets across different backends, and moving a
generation between kinds of backend fit the model and are not part of the
first implementation.

### 27.9 Backend strategy

STATUS: ADOPTED

#### Owner's ruling

HAMMER2 is the flagship: the filesystem that this system is meant to have as
its root. OpenZFS is the root filesystem until HAMMER2 has passed the list
below. Btrfs is the other supported root.

| backend | role | declaration | aims at tier |
|---|---|---|---|
| HAMMER2 | the flagship | written, in the port's own tree | 2, later 4 |
| OpenZFS | the root filesystem. Its license is kept apart from the kernel's | owed | 3 |
| Btrfs | the other root, and the case for stress and conformance tests (§24) | owed | 2 |
| XFS | a conventional fallback | owed if adopted | 0 or 1 |
| ext4 | a conventional fallback | owed if adopted | 0 |
| bcachefs | a source of research. Nothing depends on it | none | none |

**Rules:**

- [27.9-1] every backend meets §27.3 on the same terms, HAMMER2 included. It
  MUST NOT be presented as stronger than its declaration, which is kept with
  its measured results in the port's `doc/README.capabilities.md`
- [27.9-2] returning files to an earlier state MUST NOT be claimed for XFS or
  ext4. Returning to an earlier generation works on both, because the store
  holds it
- [27.9-3] the installer MUST offer OpenZFS and Btrfs, and choose by what each
  declares. No choice is fixed in the code
- [27.9-16] a filesystem that the ruling above does not name as a root of today
  MAY be offered by the installer as a test, before it has passed the list
  below. That is HAMMER2. The installer MUST say then that its data can be lost

HAMMER2 comes from DragonFly BSD. A project of its own brings it to Linux, for
every distribution, and this section says what Saxum needs from it. It is
tested as a root when its driver reaches version 1.1. What it can do and no
other filesystem here can is written on that project's own pages, with what was
measured.

[27.9-17] What Linux needs and the original lacks, such as extended attributes,
MAY be added to the format. A disk that has such an extension MUST stay usable
in DragonFly BSD: it can be mounted, read, written, and checked there, and none
of that damages a file. Where a file was changed there, Linux MUST ignore an
attribute that gives it a privilege, and MUST report it. DragonFly BSD does not
know the attribute, and cannot remove it when it replaces the program.

Not met ([27.9-3]): the installer still defaults to Btrfs. OpenZFS becomes the
default after a system built from the current sources has started from it.

**What a filesystem has to show** before it replaces the default root, which is
OpenZFS by the ruling above:

**Rules:**

- [27.9-4] the tests of §27.4 MUST pass
- [27.9-5] the common test suite for Linux filesystems (fstests) MUST pass, or
  each failure MUST be on a published list with its consequence
- [27.9-6] a damaged or invented disk MUST be refused without stopping the
  kernel
- [27.9-7] a tool MUST be able to check a filesystem without writing to it, and
  to name what is damaged
- [27.9-8] a tool that repairs MUST be started by a person. It MUST first offer
  to copy the files that can still be read, and show what it would change
  without writing. It MUST NOT invent data where the disk is ambiguous. It MUST
  name each file that was lost, and end with one of three results: repaired,
  repaired with losses, or not repaired
- [27.9-9] the filesystem MUST have held the store of a machine that built this
  system, for a declared time
- [27.9-10] a disk that the previous release wrote MUST be readable by the next
  one
- [27.9-11] where the filesystem exists in another system too, as HAMMER2 does,
  a disk from there MUST be readable here, and one from here MUST pass the
  check of the other system
- [27.9-12] its speed MUST have been measured beside that of the root it
  replaces, also on a machine with the least memory that an edition allows and
  with a slow disk
- [27.9-13] it MUST be written down who maintains it, and what happens when a
  new kernel breaks it
- [27.9-14] no flaw is known in it that loses data. One that is found later
  MUST be published (§18.5)
- [27.9-15] what OpenZFS has not shown of this list MUST be published too
- [27.9-18] space that was freed MUST become usable again without a command
  from a person
- [27.9-19] a disk that can use the information, as an SSD does, MUST be told
  which blocks are free. On an encrypted disk this shows whoever holds the disk
  how much of it is in use, and nothing of the contents. The installer MUST say
  so, a deployment MUST be able to turn it off, and the status report MUST show
  whether it is on
- [27.9-20] a search for damage MUST be possible while the filesystem is in
  use, and MUST end with the names of the damaged files
- [27.9-21] it MUST have passed a test with millions of small files, builds in
  parallel, checkpoints that are kept, and deletions, on a disk that is nearly
  full and a machine with the least memory that an edition allows
- [27.9-22] a disk that fails to read, fails to write, or disappears MUST NOT
  stop the kernel, and MUST NOT damage what was already safe
- [27.9-23] the tests of §27.4 MUST also pass on an encrypted disk (§25.9)
- [27.9-24] every program of an edition and the containers of §25.10 MUST run
  on it, or be on the list of [27.9-5] with the consequence
- [27.9-25] the origin and the license of every file taken from another project
  MUST be recorded
- [27.9-26] the measurement of [27.9-12] MUST include an update, the removal of
  old generations, and the start of a large program
- [27.9-27] a program built for 32 bits without support for large files, as
  many older games are, MUST be able to list a directory, and to open each file
  in it that is smaller than 2 GiB. A filesystem MAY fail in this where it made
  more than four billion files, because it gives each one a new number

Not met ([27.9-4] to [27.9-15], [27.9-18] to [27.9-27]): no filesystem has been
through this list.

#### What each root provides today (§27.2)

| domain | OpenZFS dataset | Btrfs subvolume |
|---|---|---|
| system | `root` | `@` |
| store | `nix` | `@nix` |
| persistent | `var`, `home` | `@var`, `@home` |
| boot | the boot filesystem (§5.1) | the same |
| build, cache, recovery | absent | absent |

### 27.10 Boot contract

**Rules:**

- [27.10-1] what is selected at boot is a generation, by one of the two
  references of §0.3. A backend's own name MUST NOT appear in a boot entry as
  the thing selected
- [27.10-2] the bootloader does not read the root filesystem (§5.1). The
  selected generation MUST be resolved to its checkpoints in early boot, from
  the records of §27.4

#### The recovery walk

1. the requested generation, if its commit record is durable and its
   checkpoints resolve
2. otherwise FALLBACKBOOT, after a restart (§16, §19.7)
3. where that does not resolve either, an explicit recovery environment

**Rule:**

[27.10-3] Early boot MUST NOT continue with another generation than the one
that was selected. The kernel that is running belongs to the selected one.

An entry that names something unresolvable is therefore harmless: the entry is
a request, and the records decide.

Not met ([27.10-2]): there are no records and no checkpoints to resolve.

### 27.11 Integrity levels and security claims

- **L0**: only what the hardware and the filesystem give anyway
- **L1**: metadata integrity
- **L2**: checksums that detect damage to data and metadata
- **L3**: redundant copies that repair the damage
- **L4**: generation records that are cryptographically authenticated
- **L5**: generation state attested from outside the machine

A backend declares its level, and a deployment declares what it requires. A
level does not replace the ones below it: L2 says nothing about who wrote a
record, and L4 says nothing about damage to a disk.

**Rules:**

- [27.11-1] a storage checksum, a digest over a record, a signature over a
  record, and encryption at rest are four different things. The system MUST NOT
  present one as another
- [27.11-2] the records of §27.4 MUST carry a digest at every level. Signing
  them is L4 and is the deployment's choice
- [27.11-3] protection against a return to an older generation that was once
  valid is L5. It MUST NOT be claimed without something outside the software to
  rely on, such as measured boot or a counter that only goes up

§25.9 and §18.10 own encryption and measured boot. This section says only what
may be claimed.

Not met ([27.11-2]): there are no records.

### 27.12 Profiles and capability tiers

- **tier 0**: starts, can be written, reports damage to its own structures
- **tier 1**: transactional generations and rollback
- **tier 2**: checkpoints, reservations, and accounting of space
- **tier 3**: replication, repair while in use, encryption, compression
- **tier 4**: several devices, failure domains, distributed storage

A tier is a summary. The declaration of §27.3 is the fact, since a backend can
have one capability of a high tier and lack another of a low one.

[27.12-1] **What each workload class needs** (§1), as the least a deployment
for it MUST require. These are defaults, and a class objective in §1.1 replaces
its row:

| class | tier | and |
|---|---|---|
| gaming | 2 | the game library is persistent state |
| content creation | 2 | large media in the persistent domain |
| audio production | 1 |  |
| visual editing | 2 |  |
| software development | 2 | builds respect the reserve of §27.5 |
| system maintenance | 1 | the recovery domain is provided |
| AI workstation | 2 | L2 checksums on the persistent domain |
| AI server | 3 |  |
| enterprise deployment | 3 | L4, signed records |

**Rules:**

- [27.12-2] one hardware rule MUST NOT decide storage for every machine. The
  choice considers the hardware, memory, capacity, number of devices, how the
  machine boots, the integrity level, and rollback it needs, how it is
  maintained, and licenses
- [27.12-3] a benchmark alone MUST NOT decide it
- [27.12-4] where the chosen backend lacks something required, one of the three
  outcomes of §27.3 MUST follow

Not met ([27.12-1], [27.12-4]): no edition says which classes it is for, and
the installer compares nothing.

### 27.13 Copies on another disk or machine

This section is about the backup that §2.1 asks for. The software of this
system can be made again from its definition, so a backup is for what cannot:
people's files, the data of services, and the description of the machine. It
works with files and not with the blocks of a filesystem, so it is the same on
every root and does not wait for §27.4.

**Rules:**

- [27.13-1] a backup MUST contain the persistent domain (§27.2), or the part of
  it that the person chose, the machine declaration (§17.9), and what the
  machine keeps outside both: the passwords, the identity (§24.7.1), and the
  networks that it knows, except where [27.13-6] leaves these out. The list of
  [24.5-10] names their files
- [27.13-2] it MUST name the revision of the definition from which the running
  system was built ([19.10-1]), or say that there is none. It MUST say whether
  the whole machine can be made again from it
- [27.13-3] making one MUST NOT need an ability that only one filesystem has.
  It MAY read from a checkpoint where there is one
- [27.13-10] a service that keeps data MUST declare how a consistent copy of it
  is made: by its own export, while it is stopped, or from one checkpoint that
  holds all its files. A backup MUST use that way. The files of a running
  database, read one after the other, may be of no use
- [27.13-11] a file that changed while it was read MUST be read again, or be
  named in the result. The backup MUST NOT be called complete while one is
  named
- [27.13-4] it MUST be possible to restore it on another machine, and on
  another root filesystem than the one it came from. What the other filesystem
  cannot hold, such as extended attributes, MUST stay in the backup and MUST be
  named before the restore begins
- [27.13-5] a person MUST be able to bring back one file and leave the rest as
  it is
- [27.13-6] a backup that is sent to another machine MUST be encrypted before
  it is sent, and for one on a removable disk encryption MUST be offered. The
  person MUST be told first that nobody can open it without the key, and MUST
  be given the key in a form to keep away from the machine. Otherwise the disk
  that dies takes the only key with it. Who declines encryption MUST be told
  that whoever finds the disk can read it. The passwords, the identity, and the
  networks are then left out, unless the person asks for them. A restore
  without them MUST say what is missing, and MUST ask for a new password
- [27.13-7] before each release a backup of a machine with known contents MUST
  be restored on an empty disk, once for each root filesystem that the release
  offers. Contents, owner, rights, times, links, and attributes MUST be
  compared with a list made before the backup, and a person of that machine
  MUST be able to log in
- [27.13-8] the status report (§9.2) MUST show when the last backup was made,
  when one was last read back, and whether the schedule failed
- [27.13-9] a restore on another machine MUST ask whether that machine replaces
  the old one. Only then does it take over the identity (§24.7.1)
- [27.13-12] a restore MUST NOT end with a machine on which nobody can log in

Copying whole checkpoints from one filesystem to another of its kind is faster
for a server. It is an addition to this and does not replace it.

Not met ([27.13-1] to [27.13-12]): no edition has a program for backups.

## Appendix A - External influence mapping

### Status

NON-AUTHORITATIVE per the section schema. Nothing here defines system behavior,
and no section may cite it as a rule.

| source | what was taken | informs |
|---|---|---|
| Artix Linux, with s6-rc | KDE Plasma runs on s6 without systemd. A daemon is a bundle, a supervised service, and a logger, and declares its own readiness | §0.7, §6.2.1 |
| Obarun, with 66 up to 0.8.2.2 | a declared service compiled into s6 directories, optional dependencies, a supervision tree for each user, and a query that keeps enabled apart from running and started apart from ready | §0.7, §6.3, §9 |

WHY 66 IS NOT USED: it is not in nixpkgs, and it enables and disables services
on the running system, which §0.8 forbids. Its set of fields was adopted and
its program was not.

**The control center** had no model to adopt. No service manager for s6 that
shows the service graph was found. A terminal tool for the supervisor exists,
without dependencies, enablement, readiness, or a manifest.

## Appendix B - Design lineage and deliberate departures

### Status

NON-AUTHORITATIVE per the section schema. Nothing here defines system behavior,
and no section may cite it as a rule.

A departure from common practice that is not written down looks like an
oversight, and somebody will correct it in good faith. This appendix records
the ones that were chosen. Unix practice is not the goal of this system.
Determinism is, and where they conflict determinism wins.

### B.1 Where the design follows Unix practice

The runtime is close to traditional Unix, and s6 was chosen for that:

- each program does one job. One scans a directory, one supervises a service,
  one writes a log
- programs are combined by running one another, not by sharing a library
- a service is a directory with one fact in each file, readable with `cat`
- logs are plain files, written by one logger for each service
- s6-rc orders services and has no opinion about what a desktop needs

The runtime is the layer that has to be repaired by reading files, without a
network, at the worst possible time.

### B.2 Where the design departs

#### B.2.1 System definition is not editable in place

Unix keeps its configuration as text under `/etc`, to be edited there. Here a
change is a new generation (§0.8).

It buys reproducibility, rollback by whole generation, and one identity for
each state of the system. It costs a rebuild for every change, however small.
It is not negotiable: without it the system has no reason to exist.

Rollback here is by whole generations. That does not mean it always succeeds. A
generation can be selected whose kernel does not start (§0.3).

#### B.2.2 The definition language is a monolith

Nix owns the store, the evaluation, and the packages, and cannot be adopted in
part or combined with another tool for the same work. A partial mechanism
cannot make a whole system deterministic. The cost is a layer that fails in its
own ways and cannot be replaced piece by piece. It is confined to build time
(§0.10).

#### B.2.3 Dependency resolution is compiled, not interpreted

The service graph is compiled before it is used, so what happens at boot does
not vary with conditions at boot. The compiled form is derived. The source
directories stay readable, and nothing can be learned only from the binary.

#### B.2.4 The desktop layer is an integrated system

A desktop and a message bus are neither small nor separately replaceable. No
combination of small tools gives a Wayland desktop with the hardware support
this system needs. The departure ends at the session: the bus has no system
authority (§2.1), and a desktop that fails is a session that fails.

### B.3 Departures that remain arguable

These are open. A later version may reverse them.

#### B.3.1 The control surface forbids text

§9 requires structured data and forbids reading output meant for people. Such
output changes without notice and breaks whoever reads it. Against that, text
lets anybody inspect the system with any tool, which is what makes Unix
scriptable by its users. The question worth asking again is whether one form
can serve both.

#### B.3.2 Optional dependencies are resolved at build time

§0.7 decides when a generation is built whether an optional component is
present. One that appears later is not used. Deciding at runtime would let
runtime define the structure of the system. Services that depend on the
hardware present are where this may prove awkward.

#### B.3.3 There is no shell in the runtime path

The heading states the aim. The build layer writes service scripts in execline,
which has no word splitting and no globbing, and leaves no shell running for as
long as the service does. This project's own longer jobs are written for a
POSIX shell. The cost is that few administrators know execline, which is a
common reason for giving up s6.

#### B.3.4 Shared mutable settings prefer immutability over ordering

Where several services would write one settings file, the first choice is to
make it impossible to write, the second is to order the writers, and the third
is to accept the race and say so. An order is correct only until somebody adds
a third writer, and it then fails silently. A file that cannot be written fails
loudly. Some programs do not tolerate one, so this is a preference and not a
rule.

### B.4 Using this appendix

Before removing something listed in B.2, read why it was chosen. If the reason
no longer holds, change the design deliberately, and change this appendix in
the same version.

### B.5 Relationship to upstream projects

Several components here are maintained by very few people and do not yet have
everything this system needs. The answer is to build the missing part, use it,
and send it back.

1. build the system until the desktop works
2. fix what breaks, in place, and send each fix to its project
3. show the working result

The order matters. A maintainer is right to decline work that nothing needs
yet. A running desktop and a measurement change that answer, and an opinion
does not.

If the desktop is reached and no project responds, these changes are carried
permanently. The system works either way, and only the maintenance differs.

### B.6 Why each component was chosen

This table says what a component was preferred to, and why. Where nothing was
compared when it was chosen, the reason is the one that keeps it now. A
component that takes the place of another one in §3 gets its line here.

| component | preferred to, and the reason |
|---|---|
| s6, s6-rc | others, by decision of the system owner before this document existed. What speaks for them now: a service says when it is ready, its log survives its restart, and the graph is compiled before the start (B.2.3). dinit does supervision and ordering in one program, and 66 adds a format and a state of its own |
| s6-linux-init | a first program written by hand, which would do the same work without its author's tests. Nothing supervises it, so an error in it cannot be repaired in place |
| execline | a shell. None stays in memory for each service, and nothing splits words or expands names (B.3.3) |
| SixOS | the service modules of NixOS, which write systemd units (§3.2.2) |
| Limine | GRUB, systemd-boot, rEFInd, and ZFSBootMenu. §5.1 has the reasons |
| mdevd, libudev-zero | systemd's udev, and eudev, which is a fork of it (§0.9) |
| dbus-broker | dbus-daemon, which opens files, looks up users, and starts programs in the process that passes the messages. Here a separate launcher does that (§6.2.3). busd was not ready and could not start a service |
| ConsoleKit2 | elogind, which is systemd code (§0.9), and turnstile, which does not track seats and has no library for programs that ask about sessions |
| seatd | nothing. Weston reaches a screen only through it (§3) |
| polkit | nothing. The desktops ask it by its own interface |
| doas | sudo, which is much larger and reads a much larger language |
| SDDM | greetd with ReGreet, which is kept as the way out if SDDM fails us. SDDM shows the desktop's own theme |
| Weston | cage, which ends with the one program it runs, and the desktop's compositor, so that the two do not fail together |
| KDE Plasma, XFCE | other desktops, by decision of the system owner |
| xfwl4 | labwc, by decision of the system owner. It speaks the protocols that are private to XFCE |
| XLibre | the X.Org server, by decision of the system owner |
| GNU tools | busybox, whose tools lack options that programs and people expect. Faults of that kind were blamed on the scripts |
| PipeWire | PulseAudio with JACK, which was not compared. One program serves the desktop, the studio, and the recording of the screen |
| rtkit | a limit set at login. The audio programs start with the machine and never log in (§25.6) |
| NetworkManager | smaller programs, which were not compared. KDE has its network settings for this one. XFCE has none yet ([2.1-11]) |
| wpa_supplicant | iwd, which was not compared. It is the named alternative |
| dnsmasq | dnscache, which asks the same servers in every network (§25.8) |
| chrony | programs that believe any time server. It makes the server prove who it is, and corrects gradually (§25.7) |
| utmps | the C library's files, which any program with write access can forge (§25.6) |
| AppArmor | SELinux, which was not compared. nixpkgs' own start script for AppArmor brings systemd, so the loader is run directly |
| s6-portable-utils | busybox's tools, in the build layer. `s6-ln` replaces a link in one step, which `ln` does not promise. The service scripts of this system use busybox |
| s6-log | the journal, which is systemd code, and syslog for everything. A log is a plain file for each service (§3.8) |
| OpenZFS, Btrfs | §27.9 |
| NVIDIA's open module | the proprietary module, which is used only for cards the open one does not support (§3.6) |
| Flatpak | nothing. It brings programs for people that this project does not build (§22.4) |
| Calamares | an installer of our own. It is a finished one, and needs only a module for this system |

No other was considered for OpenSSH and `auditd`.

## Appendix C - Examples

One example for each format this document defines. They explain and do not
bind. The section named beside each one does. `<hash>` stands for the first
part of a store path.

### C.1 A service definition (§0.7)

`utmpd` keeps the list of people who are logged in (§25.6). It is short and
uses most of the model: it runs as a user of its own, signals readiness, and
bounds every wait.

```nix
targets.utmpd = six.mkFunnel {
  user = "utmp";                        # not root
  mkdir."/run/utmps" = "0755";          # made first, and owned by it
  run.chdir = "/run/utmps";
  run.argv = [
    "${pkgs.execline}/bin/fdmove" "1" "3"       # readiness goes to 3
    "${pkgs.s6}/bin/s6-ipcserver" "-1"          # ready when it can serve
    "-a" "0777" "--" "/run/utmps/.utmpd-socket"
    "${pkgs.utmps.bin}/bin/utmps-utmpd"
  ];
  notification-fd = 3;                  # where readiness is signaled
  timeout-up = 30000;                   # milliseconds to become ready
  down-signal = "TERM";
  timeout-kill = 5000;                  # then it is killed
  timeout-finish = 5000;
};
```

The socket is open to everyone on purpose, because anybody may ask who is
logged in. The daemon asks the kernel who is calling, and lets only root and
the group `utmp` write.

The build turns the definition into a directory (§3.2.4). These are its files:

| file | content |
|---|---|
| type | longrun |
| run | the command, as an execline script |
| notification-fd | 3 |
| timeout-up | 30000 |
| timeout-kill | 5000 |
| timeout-finish | 5000 |
| down-signal | 15 |
| producer-for | utmpd-log |

### C.2 A manifest entry (§9.1)

```json
{
  "schema_version": 4,
  "services": [
    {
      "name": "utmpd",
      "type": "longrun",
      "enablement": "ACTIVE",
      "logger": "utmpd-log",
      "readiness": { "route": "signal", "notification_fd": "3",
                     "timeout_up": "30000" },
      "reload": null,
      "provides": [],
      "role": null,
      "dependencies": [],
      "required_by": ["default", "sddm", "sshd"],
      "selected_provider": null,
      "store_path": "/nix/store/<hash>-six-service-utmpd",
      "runs_as": "utmp:43"
    }
  ]
}
```

The last two fields are additions, which §9.1 allows.

### C.3 Runtime state (§9.2)

One service works. The other was ended by a signal, and its restart policy
allows no second try.

```json
{
  "schema_version": 1,
  "generation": {
    "current": "/nix/store/<hash>-saxum-kde",
    "booted": "/nix/store/<hash>-saxum-kde"
  },
  "faults": [
    { "service": "chronyd", "code": "not-up", "detail": "longrun is down" }
  ],
  "services": [
    {
      "name": "utmpd",
      "state": {
        "supervised": true, "satisfied": true,
        "up": true, "ready": true, "pid": 812, "for_seconds": 5400,
        "last_exit": null, "death_tally": [], "permanently_failed": false
      }
    },
    {
      "name": "chronyd",
      "state": {
        "supervised": true, "satisfied": false,
        "up": false, "ready": null, "pid": null, "for_seconds": 41,
        "last_exit": { "signal": "SIGSEGV" },
        "death_tally": [
          { "time": "2026-12-23T10:15:30Z", "signal": "SIGSEGV" }
        ],
        "permanently_failed": true
      }
    }
  ]
}
```

`ready` is null where a service declares no readiness, and where its process is
not running. That is not the same as false, which means that a process runs and
has not signaled yet.

### C.4 A machine declaration (§17.9)

```json
{
  "hostname": "workbench",
  "timezone": "Europe/Berlin",
  "locale": "de_DE.UTF-8",
  "keyboard": { "layout": "de", "variant": "", "options": "" },
  "users": {
    "ada": {
      "uid": 1000,
      "full-name": "Ada",
      "home-directory": "/home/ada",
      "hashed-password": "$6$salt$hash",
      "groups": ["wheel", "video", "audio", "networkmanager"]
    }
  }
}
```

`hashed-password` holds a hash of the password, in the form that the password
file uses, and never the password itself. This is the file as the installer
receives it. The installer takes the hash out (§17.9).

### C.5 A log record (§3.8)

One record is one line. It is broken here to fit the page:

```text
@400000006b2b9f6717088d0a 3f0c9a5e-7d41-4c1b-9b52-60d1a8e4f7c3
  2026-12-23T10:15:30Z Selected source 162.159.200.1
```

- **the time**: a TAI64N label. `s6-tai64nlocal` prints it as 2026-12-23
  10:15:30.386436362 on a machine set to UTC
- **the boot**: the content of `/proc/sys/kernel/random/boot_id`
- **the message**: what the service printed, unchanged. This one starts its
  lines with a time of its own, which [3.8-7] tells a reader to ignore

## Appendix D - Retired rules

A number in this table is never used again.

| number | last version | what replaced it |
|---|---|---|
| 0.2-1 | none | only a draft of 0.9 had it. See §0.6 |
| 0.9-1 to 0.9-3 | none | only a draft of 0.9 had them. See §0.6 |
| 3.1-3 | 0.13 | [3.1-15]. It named programs that the edition must not have, where only the ones it needs matter |
| 3.8-9 | 0.10 | [3.8-24]. The answer of one server was enough for a jump |
| 6.2.3-7 | none | only a draft of 0.9 had it. See [6.2.3-3] |
| 6.3-6 | 0.13 | [6.3-7]. It asked for a tree for each of the first account numbers, and the number of a new person can lie above any such count |
| 6.5-10 | 0.10 | [6.5-14]. It gave a wrong reason, and did not ask for a larger font on request |
| 17.7-14 | 0.13 | [17.7-19] to [17.7-25]. It did not support another system on the same disk |
| 17.9-2 | 0.9 | [17.9-5] and [17.9-6]. It wrote a changed password to a file that a rebuild copies into the store |
| 18.2-16 | 0.10 | [18.2-22]. It kept a known dock off while the screen was locked, and said nothing about a machine with an IOMMU |
| 18.4-1 | 0.10 | [18.4-3]. It let what a terminal shows change the clipboard |
| 18.10-4 | 0.10 | [18.10-22]. It allowed a desktop to give every program of a person the rights of root |
| 18.10-5 | 0.13 | [18.10-42]. It allowed only the way that needs the owner's key on the machine |
| 18.12-7 | 0.13 | [18.12-8] to [18.12-10]. It let a deployment add the question where a law demands it |
| 18.8-6 | 0.13 | [18.8-7]. It named only network protocols, and the kernel loads other modules on request too |
| 19.7-9 | 0.13 | [19.7-36] and [19.7-37]. It left the return on a BIOS machine to a person |
| 22.4-4 | none | only a draft of 0.9 had it. See [18.3-1] |
| 25.3-3 | 0.13 | [25.3-18]. It named a machine that several people use at once, and a second account is enough |
| 25.3-17 | 0.13 | [25.3-19]. It did not name a program that has the device open already |
| 25.4-17 | none | only a draft of 0.9 had it |
| 25.9-6 | 0.10 | [25.9-10]. It named only an update, and other actions change what the chip measures too |

## Appendix E - Terms

Each term is defined in the section beside it and nowhere else. A script makes
this list from the marks in the text.

| term | defined in |
|---|---|
| ACTIVATION_HISTORY | §0.3 |
| ACTIVE | §0.7 |
| backend | §27.1 |
| BOOTED_SYSTEM | §0.3 |
| bridge | §6.2.3 |
| CAPABILITY | §0.7 |
| checkpoint | §27.8 |
| checkpoint set | §27.8 |
| closure | §0.2 |
| collection | §22.7 |
| commit record | §27.4 |
| CONFIRMED | §0.3 |
| CONFLICT | §0.7 |
| CURRENT_SYSTEM | §0.3 |
| developer releases | §18.5 |
| disturbed set | §0.8 |
| edition | §2.1 |
| ESSENTIAL | §0.7 |
| EXECUTED | §0.9 |
| FALLBACKBOOT | §0.3 |
| fault object | §26.1 |
| generation | §0.2 |
| installed disk | §5 |
| instanced service | §6.3 |
| LATENT | §0.7 |
| live medium | §5 |
| machine declaration | §17.9 |
| manifest | §9.1 |
| MASKED | §0.7 |
| N/A | §25 |
| NEXTBOOT | §0.3 |
| official warning | §7.5 |
| OMITTED | §25 |
| operator | §0.2 |
| OPTIONAL | §0.7 |
| per-user tree | §6.3 |
| prepared record | §27.4 |
| preset | §8.1 |
| READY | §0.7 |
| REFERENCED-ONLY | §0.9 |
| REPLACED | §25 |
| REQUIRED | §0.7 |
| REQUIRED, NOT BUILT | §25 |
| ROLE | §0.7 |
| rollback | §19.7 |
| sealed | §9.3 |
| security posture | §18.10 |
| service | §0.2 |
| STARTED | §0.7 |
| store path | §0.2 |
| supervisor | §0.2 |
| system definition | §0.2 |
| system owner | §0.2 |
| trusted user | §18.2 |
| UNRESOLVED | §25 |
| watchdog | §19.7 |
