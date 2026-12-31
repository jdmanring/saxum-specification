# What each section of the specification may hold

Read this before you write something new into the specification.

## One place for each concept

Each concept is defined in one section. Every other place points at that section, and does not define, repeat,
or interpret it. Two sections may both speak of a subject, and only one of them defines it.

Where a definition stands, it stays. A section is never renumbered, because others cite the numbers.

## The groups of sections

A group is defined by what its sections are for, and not by a range of numbers.

| group | sections | says | does not say |
|---|---|---|---|
| front matter | before 0 | how to read the document | any rule about the system |
| authority | 0 | what is always true | why, how it is built, or which components |
| structure | 1 to 4 | what exists: goals, components, how the system is composed | how anything runs, starts, or changes |
| running | 5 to 10 | how the system starts, runs, and meets a person | how it is built, and no new truth of section 0 |
| life | 11 to 18 | how the system changes over time: installing, updates, releases, security | the service graph, the boot system, the layout of the disk |
| operation | 19 to 23, 25, 26 | how it works under limits: the update engine, hardware, performance, checks, what replaces systemd, faults | a new model of services, of the build, or of authority |
| state | 24, 27 | how state is kept and recovered, and what a filesystem may claim | how services are defined or started |
| appendices | A to E | explanations, examples, retired rules, and the list of terms | any rule |

A subject that fits no group shows that this table is incomplete. The table is then corrected first.

No section changes what section 0 says. An appendix does not change how a section is read.

## Where each closed set is defined

A closed set is a fixed list of names. No other section adds to it, takes from it, or renames one. Where this
table differs from the section, the section is right.

| set | section | members |
|---|---|---|
| references to a generation | 0.3 | BOOTED_SYSTEM, CURRENT_SYSTEM, NEXTBOOT, FALLBACKBOOT, ACTIVATION_HISTORY |
| the authorities | 0.6 | build, activation, runtime |
| state of a service | 0.7 | MASKED, LATENT, ACTIVE, ESSENTIAL |
| class of a dependency | 0.7 | REQUIRED, OPTIONAL |
| how a service says it is ready | 0.7 | by itself, or by a check |
| what a service can declare about how it runs | 0.7 | STOP SIGNAL to RECOVERY DISPOSITION |
| what a package's content does | 0.9 | EXECUTED, REFERENCED-ONLY |
| kinds of use | 1 | gaming to enterprise deployment |
| editions | 2.1 | saxum-kde, saxum-xfce, saxum-server |
| presets of the installer | 8.2 | Gaming, Developer, Creative, Balanced |
| failures of a session | 6.5 | F1 to F5 |
| levels of permission for a program on the desktop | 9.3 | look, watch, act |
| processor levels | 18.3 | x86-64-v1 to x86-64-v4 |
| security postures | 18.10 | Workstation, Server |
| dispositions of a part of systemd | 25 | REPLACED, OMITTED, and the others there |
| levels of a capability | 27.3 | native, composed, emulated, limited, unavailable, unsafe |
| levels of integrity | 27.11 | L0 to L5 |
| profiles and tiers of storage | 27.12 | 0 to 4 |

## What every section takes as given

- There is one way from the definition to a running process: Nix evaluates it, the build writes the service
  definitions, s6-rc compiles their order, and s6 runs them. No section describes another way (§3.2).
- A service definition is data that the build writes. Only s6 starts the process that runs from it. "The service
  stops" speaks of that process.
- SixOS is a collection of build-time definitions. It does not run, and no section describes it as something that
  does (§3.2).
