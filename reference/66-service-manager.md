# The service manager 66, in its source and in two distributions

```
SOURCE: the source of 66 at commit f2ee469 (2026-08-04), 216 commits after the release 0.8.2.2, from
  https://git.obarun.org/Obarun/66. Obarun with 66 0.8.2.2-1. antiX 26 (Debian 13) with 66 0.8.2.1.
  The antiX package archive for Debian 13. Void Linux with 66 as Void packages it
MEASURED: 2026-08-04 on running virtual machines and on downloaded packages. The fields were read again
  on 2026-12-26, at f2ee469 and at the release 0.8.2.2. The names of the antiX packages and Void's
  package recipe were read again on 2026-12-26
SCOPE: how a service is described, how services are grouped, what the two distributions made of it, and
  how far one distribution's services work on another. The program that carries it out was not examined
```

By the project's own pages, 66 is a service manager by Eric Vidal, who also makes the distribution Obarun. A person
writes one file for each service, in sections with keys, and 66 makes the directories for the supervisor from it. Up to
the release 0.8.2.2, that supervisor is s6. 66 resolves dependencies itself: no file under `src/` at f2ee469 names
s6-rc, and `doc/66-upgrade.md` records that support for it was removed. 66 and s6-rc are two answers to the same
question.

**66 has left s6.** Since the release 0.9.0.0 it "no longer links against skalibs, s6 or execline", says its author in
"Why 66 left s6", of 2026-10-28. The commit is `1be9daa` of 2026-06-29. No release after 0.8.2.2 was read or run for
this page. Everything on this page that was seen on a running system is about
0.8.2.1 and 0.8.2.2, with s6 below.

Saxum does not use 66. 66 is not in nixpkgs, and 66 enables and disables its services while the system runs, which §0.8
forbids. It is worth reading for its list of fields: they show what a real system has to be able to say about a service.
This page binds nothing.

## How a service is described

The service `sddm` in the antiX archive, complete:

```ini
[Main]
Type = classic
Description = "sddm daemon"
User = ( root )
Depends = ( dbus )
OptsDepends = ( consolekit seatd )
TimeoutStart = 3000

[Start]
Execute = (  sddm )

[Stop]
Execute = (  s6-rmrf /run/sddm )
```

`OptsDepends` says: start after one of these if it is there, and start without them if not. That is where the
OPTIONAL class of §0.7 comes from.

The message bus declares its readiness and two values that an administrator may change (antiX, shortened):

```ini
[Main]
Type = classic
Notify = 4
MaxDeath = 3
TimeoutStart = 3000

[Environment]
Args=!--system --print-pid=4 --nofork --nopidfile --address=unix:path=${Socket}
Socket=!/run/dbus/system_bus_socket
```

`Notify = 4` names the descriptor on which the program says that it is ready. Here the program does it by printing
its process number there. Artix, which uses s6-rc, does the same for the same program with descriptor 3.

## Every field

The key tables are in `src/include/66/enum_parser.h`. After the release 0.8.2.2, several keys of `[Main]` moved to
the section that they belong to. The old places still work and print a warning.

| section | keys in 0.8.2.2 | keys at f2ee469 |
|---|---|---|
| `[Main]` | 22 | 29 |
| `[Start]`, `[Stop]` | 3 | 10 |
| `[Logger]` | 9 | 8 |
| `[Execute]` | 21 | 24 |
| `[Environment]` | 2 | 2 |
| `[Regex]` | 4 | 4 |
| `[Event]` | none | 6 |

What each field means for Saxum:

| what it says | keys in 66 | in the specification |
|---|---|---|
| kind of service | `Type` (`classic`, `oneshot`, `module`, and later `event`) | §9.1, `type` |
| purpose, for a reader | `Description` | §9.1, `description` |
| needs, and may use | `Depends`, `OptsDepends` | §0.7, REQUIRED and OPTIONAL |
| is needed by | `RequiredBy` | not declared. §9.1 computes it |
| members of a group | `Contents` | bundles (§3.2.4) |
| offers an ability, excludes another service | `Provide`, `Conflict` | §0.7, CAPABILITY and CONFLICT. In Saxum a conflict stops the build |
| readiness | `Notify` | §0.7 |
| who may control the service | `User` | §9 |
| account that the script runs as | `RunAs` | [0.7-36] |
| time limits | `TimeoutStart`, `TimeoutStop`, later `Timeout` | §0.7 |
| deaths before giving up | `MaxDeath`, later also `MaxDeathInterval` | §0.7, *restart policy*. It also names the causes that count |
| stop signal | `DownSignal` | §0.7 |
| limits of the process | 15 keys from `LimitAS` to `LimitSTACK` | §0.7, *resource limits* |
| Linux capabilities, and no new privileges | `CapsBound`, `CapsAmbient`, `BlockPrivileges` | §0.7, *privilege restriction* |
| priority, file mask, working directory | `Nice`, `UMask`, `ChangeDirectory` | no field. The start script can set them |
| input and output | `StdIn`, `StdOut`, `StdErr` | no field. The output goes to the logger (§3.8) |
| logger: number and size of files, form of the time | `Backup`, `MaxSize`, `Timestamp` | §3.8, one rule for all loggers |
| environment | `Enval`, `ImportFile` | values in Nix |
| start at a time, or when a file changes | later: `EventType`, `Watch`, `On`, `Expression`, `Timezone`, `Every`, and the section `[Event]` | §25.13 does without. A supervised service waits instead |
| version of one service | `Version` | not taken. The generation is the version of everything (§0.3) |
| grouping for control | `InTree` | not taken. See the next section |
| a service made from another by replacing text | `Configure`, `Directories`, `Files`, `InFiles`, `CopyFrom` | not taken. Functions in Nix do this |
| whether the service has a logger | `Options` | §9.1, `logger` |
| settings of 66 itself | `Build`, `Flags` | not taken |

In practice the loggers are not set for each service. Among the Obarun service files read on 2026-08-07, none had a
section `[Logger]`. Every logger ran with the values that are built into 66: 3 old files of 1 MB.

## Trees and modules

A *tree* is a named group of services with an order, an owner, and a list of people who may use it. A tree can
depend on another one. antiX 26 has three:

| tree | enabled | depends on | contents |
|---|---|---|---|
| `boot` | no | nothing | one module with 35 services: mounts, devices, time, host name, consoles |
| `global` | yes | nothing | the daemons, such as `dbus`, `sshd`, `cupsd`, `seatd`, `bluetoothd`, and their loggers |
| `session` | yes | `boot` | the supervision tree of each person |

A *module* is a group of services made from a template. For one person, `boot-user@NAME` mounts `/run/user/UID`, and
`scandir@NAME` starts an `s6-svscan` that belongs to them. A person's services are then supervised like those of the
system. They are not background processes of a login script. §6.3 requires the same.

In Saxum, a bundle does the work of a tree, and `s6-svperms` says who may control a service.

## What a status query shows

`66 status dbus`, shortened:

```text
Status                 : enabled, up (pid 447 pgid 447) 53 seconds, ready 53 seconds
Source                 : /usr/share/66/service/dbus
Live                   : /run/66/scandir/0/dbus
Dependencies           : dbus-log
Required by            : connmand boot-user@NAME sshd sddm consolekit
Optional dependencies  : None
```

It keeps apart what other tools mix: running and ready, and the definition and the running copy. Whether a service
is enabled stands on the same line as whether it runs.
It shows dependencies in both directions, so a person sees what stops with a service. §9.1 and §9.2 took this over.
The output is meant for people. Saxum has a file for programs beside it (§9.1).

## What antiX packages

antiX 26 lets a person choose the init system in the boot menu. Its default is runit, and the entries beside it
start sysvinit, s6-rc, 66, or dinit. Each of these four has a directory of its own under `/lib`, with its own
`halt`, `poweroff`, `reboot`, and `shutdown`. So five of them live side by side without a conflict.

The archive has 60 packages with the name `66-service-*`. A desktop as installed had 16 of them. Among the 60 are the
parts of a desktop: `sddm`, `greetd`, `lightdm`, `elogind`, `consolekit`, `seatd`, `turnstiled`, `rtkit`,
`network-manager`, `colord`, and `gvfs`. The archive read for this page names the Obarun `boot` module at version 3.8.1.

They hold 170 service files, counted once on 2026-08-04:

| property | files | share |
|---|---|---|
| contain a path or a word of one distribution | 27 | 16% |
| contain none | 143 | 84% |
| declare readiness (`Notify`) | 7 | 4% |
| declare an optional dependency | 10 | 6% |
| try one path and then another | 8 | 5% |

The search looked for `/lib/`, `/usr/libexec`, `/etc/default`, `dpkg`, `debian`, and `apt`. That is coarse. It also
finds paths that are the same everywhere, and it misses a program that has another name elsewhere.

Few services can say that they are ready. On one Artix computer with s6-base 3.3.3, 29 of 105 service
directories declared it on 2026-12-26, and 28 of those were loggers. The limit is what the daemons can do, and not the
service manager. For this reason [0.7-6] forbids
requiring readiness of every service.

## Do the services of one distribution work on another?

All 170 files were copied from antiX to a Void Linux system with 66.

| step | result |
|---|---|
| read the files | worked, without a change, for `sddm`, `seatd`, `dbus`, and the module `boot` with its 35 services |
| resolve the dependencies and set up the services | worked |
| start the machine with them | did not finish. It stopped after the logger of the boot had started. The cause was not found |

So the files can be moved as text, and 66 accepts them. Whether they do the right thing there is not known.

Three things on the way are useful to others:

- **Enabling a tree does not enable its services.** `66 tree enable boot` was not enough. The command
  `66 -t boot enable boot@system` printed a success for each of the 35 services, and afterwards 1 of 35 was
  enabled. Each had to be enabled by name. Look at the state, and not at the message. (66 as packaged by Void, seen
  once on 2026-08-04.)
- **66 did not run on Void as installed.** It was built to log as the user `_s6log`, which did not exist, and every
  command failed with "unable to get uid and gid of: _s6log". Its start program is a script for `execlineb`, which
  was not installed either. Void's recipe of 2026-07-17 still names the user without creating it, and names only
  `s6` as a dependency (read 2026-12-26).
- **To see an early failure**, start the kernel with `loglevel=7` and send the output of process 1 to
  `/dev/console`.

66 itself comes without service files, and says so. Void packages the program as it is. antiX adds the services.
That is the difference between shipping a service manager and shipping a system that uses it.

## A login that waits for the supervisor

On the antiX machine, new sessions stopped working: over the network, with `su`, and with `sudo`. The key of the
network login was accepted, and then nothing happened. `su` was ended after 10 seconds of waiting, and had used 8
milliseconds of processor time.

- `/etc/pam.d/common-session` contained `session optional pam_turnstile.so`. This module asks the daemon `turnstiled` to
  start the person's services, and waits for its answer. The source of `pam_turnstile` sets no time limit for that (read
  2026-12-26 in the main branch of turnstile).
- `optional` did not help. The word decides what the answer of a module counts for. A module that never answers holds up
  the login all the same.
- The repair needed `sudo`, and `sudo` waits for the same module. Only a restart helped.

The state arose after a large copy over the network was broken off. How that stopped the daemon was not found, so
this is one observation and no statement about the program in general. The lesson does not depend on it: what
supervises a person's services must not stand in the way of a login. [6.3-3] requires that.

## Where else 66 is available

Checked on 2026-08-04, on running systems and in package indexes:

| distribution | 66 |
|---|---|
| Obarun | its init system |
| antiX 26 | one of five, with services |
| Void | the program, no services |
| Exherbo | an old version, 0.2.5.2, and a recipe that builds the newest source |
| Artix, Alpine, Devuan, MX, Arch (AUR) | not found |
| Gentoo | not in the main tree. Overlays were not searched completely |

## What was not examined

The part of 66 that stores and starts services. The section `[Event]`, beyond its keys. Whether antiX's services
behave correctly under any system but antiX. A third service manager on s6, `anopa`.

Check the fields again in a clone of 66: `git show f2ee469:src/include/66/enum_parser.h`.

## Sources

- "Why 66 left s6", Obarun news: <https://news.obarun.org/2026/10/28/why-66-left-s6.html>
- 66 at f2ee469: <https://git.obarun.org/Obarun/66>
- Obarun: <https://web.obarun.org/>
- antiX: <https://antixlinux.com/>
- Void Linux: <https://voidlinux.org/>
