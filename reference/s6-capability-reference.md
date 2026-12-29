# What s6 and s6-rc can do

```
SOURCE: the documentation and the C source of s6 2.15.1.1 and s6-rc 0.8.0.2 (skarnet.org)
MEASURED: read 2026-08-05 to 2026-08-23 at s6 2.15.1.0 and s6-rc 0.7.0.0. Read again 2026-12-26 at
  the two versions above. Differences between them are named where they matter
SCOPE: what bears on a system whose services are fixed when it is built. Nothing here was measured on
  a running system. The end of the page says what was not read
```

s6 starts processes, keeps them running, and says when their state changes. s6-rc stands on top of it. It
compiles a set of services with their dependencies into a database, and brings the machine from one set to
another. This page lists what the two offer, by task, and what the Saxum specification makes of it. It
binds nothing.

The last column of each table says one of these:

- **used**: the implementation of Saxum calls it, at its commit `567e2fbb` of 2026-12-26. The programs of s6-rc are
  called by SixOS, at the revision that this commit names in `flake.lock`
- **asked for**: a rule or a section of the specification needs it, and the implementation does not call it yet
- **not used**: nothing here needs it, or the specification decided against it

## Two directories for each service

| term | what it is |
|---|---|
| service directory | everything about one supervised process: the script `run`, an optional script `finish`, small files that set its properties, and the supervisor's own state |
| scan directory | the list of service directories that are supervised now, as directories or symbolic links |
| service definition directory | the input of `s6-rc-compile`, from which it makes a service directory |

The supervisor writes into each service directory: its subdirectories `supervise` and `event` have to be
writable. A directory in the Nix store is read-only, so the directory that was built cannot be the one that is
supervised. That is the reason for the two locations in §3.2.8.

## Files that set the properties of a service

s6 2.15.1.1 knows these names in a service directory. The list is in `src/libs6/s6_servicedir_file_list.c`.

| file | what it does | without it |
|---|---|---|
| `run` | starts the process | the file is mandatory |
| `finish` | runs each time the process has died. It gets the exit code or the signal, and the process group of the dead process. Exit code 125 means that the service is not started again | nothing runs |
| `notification-fd` | the number of the file descriptor on which the process says that it is ready | the service never counts as ready |
| `lock-fd` | holds a lock, so that a second copy cannot start while the first one lives | no lock |
| `down-signal` | the signal that stops the process | SIGTERM |
| `reload-signal` | the signal that `s6-svc -l` sends | SIGHUP |
| `timeout-kill` | the time in milliseconds between the stop signal and SIGKILL | SIGKILL is never sent |
| `flag-timeout-killpg` | that SIGKILL goes to the whole process group | to the one process |
| `timeout-finish` | how long `finish` may run | 5 seconds |
| `max-death-tally` | how many deaths are remembered, at most 4096 | 100 |
| `flag-newpidns` | starts the process as the first one of a new PID namespace | no namespace |
| `template` | used by services that are made from a template | |
| `data`, `env` | directories for the service's own use. s6 never touches them | |

s6-rc has a list of its own, in `src/libs6rc/s6rc_servicedir_internal.c`. It needs one, because it has to know
which files to replace when it switches a running system to a new database. That list has 16 names and the one of
s6 has 14. The two more are `run.user` and `finish.user`, which `s6-rc-compile` makes itself. Nothing forces the
two lists to agree, so compare them after each new version. A file that only s6 knows would work by hand and be
lost at the next switch.

### The compiler carries more than its documentation says

`s6-rc-compile` does not copy a definition directory. It makes a new service directory and takes over the files it
knows. Its documentation names `run`, `finish`, `notification-fd`, `lock-fd`, `timeout-kill`, `timeout-finish`,
`max-death-tally`, and `down-signal`, and the directories `data` and `env`. The source also takes over these
(`src/s6-rc/s6-rc-compile.c`):

| file | why it matters |
|---|---|
| `flag-timeout-killpg` | stops a service together with the children in its process group |
| `flag-newpidns` | the only one of the three ways to stop a service that reaches every descendant |
| `reload-signal` | a service can declare how it is reloaded. The page of the command `s6-rc` mentions the file, and the page of the compiler does not |
| `template` | |

Who reads only the documentation concludes that the first three get lost. They do not.

`timeout-up` and `timeout-down` are different. They are properties in the database, and never appear in the
service directory that runs. That is right, and no gap.

## Readiness

A process that was started is not yet a process that can serve. s6 keeps the two apart.

| tool | what it does | Saxum |
|---|---|---|
| `notification-fd` | the program writes a newline to a declared descriptor when it can serve | used (§0.7) |
| `s6-notifyoncheck` | runs a check beside a program that cannot notify, and reports ready when the check succeeds. By default it asks every second and gives up after 7 attempts | asked for (§0.7, second route) |
| `s6-notify-fd-from-socket` | translates `READY=1` of systemd's `sd_notify` protocol into the notification of s6 | asked for (§0.7, §25.2) |
| `s6-notify-socket-from-fd` | the opposite: a program that notifies the s6 way runs under systemd | not used |
| `s6-svwait` | waits until services are up, ready, or down. It waits for events and never asks repeatedly | not used |

**Use 2.15.1.1 or later for the translation.** The tool came with s6 2.15.0.0. Up to 2.15.1.0 it recognized
`READY=1` only with a newline after it. systemd's own library sends none, as the commit that corrects this says
(`82e0628`, 2026-07-23, with `4ea3aea` two days later). With an older version such a service starts and never
becomes ready. That follows from the source and was not tried.

**Set a limit for the wait.** `s6-notify-fd-from-socket`, `s6-svwait`, and `s6-svlisten1` wait without end unless
they get `-t`. s6-rc waits without end for a service that has no `timeout-up`. [0.7-5] asks for a limit in each
definition for that reason.

## Reload

| tool | what it does | Saxum |
|---|---|---|
| `s6-svc -l` | sends the reload signal to one process | asked for (§0.7) |
| `s6-rc reload` | does the same for services of the database, and runs the script `reload` of a oneshot. It looks at no dependencies | asked for (§0.7) |

`s6-svc -l` sends SIGHUP to a service that declared nothing. Some programs end when they get SIGHUP. An interface
must therefore not offer a reload only because the command exists. It has to look whether the service declares one,
as [0.7-7] says.

## Learning that a state changed

For each service, the supervisor publishes events in the directory `event` of the service. Other programs wait
for them there. The directory stores no data, and belongs on a filesystem in memory.

| tool | what it does | Saxum |
|---|---|---|
| `s6-svlisten1`, `s6-svlisten` | run a program and wait for a state of one or several services | asked for (§9.2) |
| `s6-ftrig-wait`, `s6-ftrig-listen`, `s6-ftrig-listen1`, `s6-ftrig-notify` | the general form of the same, for any such directory | `s6-ftrig-wait` is used |
| `s6-svstat` | prints the present state | used |
| `s6-svok` | says whether anything supervises a service directory | asked for (`supervised` in §9.2) |

What a client of these events has to know:

- Subscribe first and read the state afterwards. A change between reading and subscribing is lost otherwise.
  `s6-svlisten1` does it in the safe order, and starts the program only when it already listens.
- "Up" means that the process was started. Upstream calls waiting for it "not reliable". Wait for "ready" (`-U`)
  where the service can say it.
- `s6-svlisten1` and `s6-svwait` have an exit code of their own, 102, for a supervisor that died. That is not the
  same as a service that is down.
- A service that nobody supervises and a service that is stopped both look as if they did not run. `s6-svok` tells
  them apart.

## Who may do what

`s6-svperms` sets three permissions for each service:

| permission | who can get it | at the first start |
|---|---|---|
| read the state | the owner, one group, or everybody | the owner |
| subscribe to events | one group, or everybody | the group of the supervisor, usually root |
| send commands | the owner, or one group. It cannot be given to everybody | the owner |

Saxum uses it (§9). A program without privilege can therefore show everything, and it needs a group to act.
Upstream warns that events which everybody may subscribe to allow a small local denial of service.

The permissions are part of the running service directory and not of the definition. A restart of
the service keeps them. They are lost when the running state is made again, by an update, a rollback, or an
activation by hand, and have to be set again then ([9-13]).

### Passing on a privileged action

| tool | what it does | Saxum |
|---|---|---|
| `s6-sudod`, `s6-sudoc` | the client sends its arguments, its environment, and its open files over a socket. A program with other rights runs on the other side | asked for ([2.1-8]) |
| `s6-ipcserver-access` | admits or refuses a client by the user and the group that the kernel names | asked for ([2.1-8]) |
| `s6-accessrules-cdb-from-fs` | makes one file of the rules for the tool above | not used |

- `s6-sudod` appends the arguments of the client to its own command. The server chooses the action, and the client
  only adds to it. Upstream calls an empty server command "very dangerous", because the client then chooses
  everything.
- A variable of the client reaches the program only if the server has the same variable and it is empty there. The
  server lists what a client may set.
- When the client goes away, the program gets SIGTERM. It may go on running.

## Death and giving up

| tool | what it does | Saxum |
|---|---|---|
| `s6-svdt` | prints the recorded deaths of a service: the time, and the exit code or the signal | asked for (§9.2) |
| `s6-permafailon` | in `finish`: if the service died so many times in so many seconds from one of these causes, it is not started again | asked for (§0.7) |

## Stopping everything that belongs to a service

| what is ended | how | what escapes |
|---|---|---|
| the process | the normal stop | its children |
| its process group | `flag-timeout-killpg` with `timeout-kill`, or `finish` with the process group it is given | a child that started a group of its own. Upstream says that this way "should catch most offenders" |
| everything in its PID namespace | `flag-newpidns` | nothing. The kernel ends the namespace with its first process |

On a system without PID namespaces, a service with `flag-newpidns` does not start. Upstream gives the reason:
"Having the flag be silently ignored on some systems would be very bad."

§0.7 has the same three steps as *stop scope*. No service of Saxum declares one yet.

## Limits, accounts, and process groups

| tool | what it does | Saxum |
|---|---|---|
| `s6-softlimit` | sets limits before the program starts: memory, open files, processes, processor time, and real-time priority (since 2025-11) | not used. Saxum uses `prlimit`, which also knows the limits that this tool lacks, such as the one for real-time computing time |
| `s6-setuidgid`, `s6-applyuidgid` | give up root before the program starts, by name or by number | used |
| `s6-envuidgid` | looks up an account and puts its numbers into the variables `UID`, `GID`, and `GIDLIST`. It **does not** give up root. `s6-applyuidgid -U` after it does | used, by SixOS |
| `s6-setsid` | makes the program the leader of a session or a process group | not used |
| `s6-setlock` | takes a lock on a file first | not used. `lock-fd` does this for a service |

Two cautions about limits. Upstream describes the hard limit as a setting of the whole system that is made once at
start, so a service should declare its soft limit only. And a limit that the operating system does not know is
accepted without an error and does nothing.

## More than one tree, and services from a template

| tool | what it does | Saxum |
|---|---|---|
| `s6-usertree-maker` | writes a service that runs a supervision tree as a given user, with a logger. It can write the input of s6-rc | not used. It makes the tree of one named account, and the accounts are not known at build time (§6.3) |
| `s6-instance-maker`, `s6-instance-create`, `-delete`, `-list`, `-control`, `-status` | `s6-instance-maker` makes the template beforehand. The others make, remove, and control copies of it while the system runs. The service is then a supervision tree of its own | asked for ([6.3-7]). The trees of the people are its copies |
| `s6-svlink`, `s6-svunlink` | add a service directory to a running tree, and wait for its supervisor | not used. s6-rc does this itself |
| `s6-svscanboot` | runs a tree with its own log where it is not process 1. New in 2.15.1.0 | not used |

`s6-usertree-maker` does not make the scan directory or the log directory. Both have to exist before.

## Sockets

| tool | what it does | Saxum |
|---|---|---|
| `s6-ipcserver` | listens on a Unix socket and starts a program for each client | used |
| `s6-ipcserver-socketbinder` | binds a socket and starts a program with it. Clients wait in the queue until the program accepts them | used |
| `s6-fdholder-daemon`, and the commands `s6-fdholder-*` | keep open sockets, so that a restart of the program does not close them | used |
| `s6-connlimit` | limits the connections of one address or one user | not used |
| `s6-ioconnect` | passes data between two pairs of descriptors | not used |

`s6-tcpserver`, which does the same for the network, is in the package s6-networking. Upstream refuses to put
sockets into process 1, and so does §25.2.1.

## The system log socket

| tool | what it does | Saxum |
|---|---|---|
| `s6-socklog` | opens `/dev/log`, gives up root, and prints each message to its standard output with the names of facility and priority | used (§3.8) |
| `ucspilogd` | does the same for connections that another server accepted | not used |

Because it only prints, `s6-socklog` is a normal service with a normal logger. There is no second system of log
files beside the first. It cuts messages at 1024 characters unless `-l` says otherwise.

## The database of services

| tool | what it does | Saxum |
|---|---|---|
| `s6-rc-compile` | makes the database | used (§3.2.6) |
| `s6-rc-init` | sets up the live state at start | used |
| `s6-rc` | starts and stops services with what they need. `-n` prints what it would do | used, without `-n` |
| `s6-rc-update` | puts a new database in the place of the live one | used |
| `s6-rc-repo-*`, `s6-rc-set-*` | an administrator chooses which of the installed services start | not used. Nix decides this when the system is built (§3.2.6) |

- `flag-essential` protects a service from the normal stop command. `s6-rc-compile` records the flag and
  does not check that an essential service depends only on essential ones. The build has to check it ([0.7-12]).
- `flag-recommended` concerns only the commands for sets.
- `s6-rc-dryrun` is a helper of `-n`, and no tool to check a database.
- s6-rc has only hard dependencies. An optional one has to be decided when the database is made.
- Since 0.8.0.0 a database carries the main version of the s6-rc that made it.

## What was not read

`s6-svscanctl`, `s6-envdir`, `s6-fghack`, `s6-background-watch`, the access rules for the network, the C
libraries, and most pages of the commands for repositories and sets. `s6-log` was read for its time stamps and
its rotation only. How s6-rc carries a restart to dependent services was not examined.

Check again with a clone of <https://git.skarnet.org/cgi-bin/cgit.cgi/s6/> and one of `s6-rc`:

```
git show v2.15.1.1:src/libs6/s6_servicedir_file_list.c
git -C ../s6-rc show v0.8.0.2:src/libs6rc/s6rc_servicedir_internal.c
git -C ../s6-rc grep -n -E 'flag-newpidns|flag-timeout-killpg|reload-signal' v0.8.0.2 -- src doc
```

## Sources

- s6: <https://skarnet.org/software/s6/>
- s6-rc: <https://skarnet.org/software/s6-rc/>
