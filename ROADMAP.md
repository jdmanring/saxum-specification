# The way to version 1.0

This is about the document. The system is built elsewhere and has versions of its own.

| stage | it is finished when | state |
|---|---|---|
| 1. One correct text | each requirement is stated once, in the present tense, with a permanent number | finished with 0.9 |
| 2. Nothing left out | every idea that reached the project, and everything that other specifications do better, is in the text, planned, or turned down with a reason | written, under review |
| 3. Everything can be found | a register has all rules, a list has all terms, and every document says what it is for | nearly finished |
| 4. The published form | the web page and the book have been used with a keyboard alone, with a screen reader, on a telephone, and on paper | both are made. A program settles what a program can, and now reads the book back: its page numbers, its contents, its tagging, and the width the page holds at. No person has run any of the four trials |
| 5. Checked against the system | every rule has a check that was seen to fail when the rule is broken, and its last result is recorded | begun. The rules the first release waits for come first |
| 6. Final | reviewers who did not work on the text have read all of it, and no open question is left by accident | not started |

What each stage rests on today, so that a reader can test the claim and
not take it:

- Stages 1 and 3, by [scripts/docform.py](scripts/docform.py). It reports a rule with no
  number, a number used twice, a term defined in two places, a register
  that no longer matches the text, and a gate that no longer covers every
  rule not met.
- Stage 2, by `scripts/docform.py --unmet` for what is required and not
  true yet, and by hand for what was turned down, which `reviews/` holds.
- Stage 4, by `python3 scripts/publish.py`, which writes the page and
  checks every reference that it makes, and by a reading of the page it
  writes. What a program can settle, it settles: the page declares its
  language and its title, and its text has one first-level heading, the
  cover's being for print alone. Its headings use five levels and never
  skip one. All 119 tables carry a header row, and all 283 header cells say
  whether they head a column. The four figures each carry a caption, and
  each drawing is labeled for a reader who cannot see it and says that the
  text of its section tells the same thing. A link skips to the text before
  anything else, and shows itself when it has the focus. The contents list
  is named for a screen reader. No image lacks its text, no link is empty,
  and no wide element, table, drawing or code block, is left to widen the
  page: each sits in a container of its own that scrolls. Both palettes,
  light and dark, carry every pair of colors at or above the ratio the
  standard asks for. The lowest is 5.59 to 1, at `--soft` on `--side`:
  the muted gray of the contents rail on the rail’s own background, and
  the same gray in a box that marks a rule not met. A pair that never
  meets on the page, such as `--soft` on `--code` at 5.39 to 1, is not
  counted.

  None of the four trials has been run. Nobody has yet used the page with a
  keyboard alone, listened to it with a screen reader, opened it on a
  telephone, or printed it. Each is a trial of its own: that every control
  can be reached and that the focus is visible; that the page is spoken in
  an order that makes sense and that a table's headers are read with the
  cells of its row; that the text is readable at the width of a hand; and
  that the printed pages carry their running heads, their page numbers and
  a contents list with a page number for each part. Whoever runs one writes
  what was used and what happened here.

  What a program can settle of these, it now settles: `python3 scripts/publish.py --pdf`
  reads the book back and reports a page without its number, a contents line
  leading to a page that does not carry that part, and a book that announces
  neither its title nor its language. It also refuses a stylesheet that fits a
  width to a desktop, which is the one thing a stylesheet can say about a
  telephone. What it cannot say is whether the reading order makes sense, or
  whether the type is comfortable on paper. Those are a person's, and none has
  been run.
- Stage 5, by [rule_register.tsv](rule_register.tsv). Of 1,260 rules, 315 are met, 707 are
  not, 156 have been checked in part, and 82 have not been checked.
- Stage 6, by nobody. A stage closes only on a reading of this file, and
  no stage after 4 has a program that would notice it going back.

## What the first release waits for

[rule_gate.tsv](rule_gate.tsv) stands every rule the text marks not met, all 707, in the
one act that clears it. `python3 scripts/docform.py --gate` prints them,
by act. Each row cites the line of the paragraph its act was read from, so
a reader can check it, and `--register` moves that line whenever an edit
above it moves the paragraph.

| the act that clears it | rules | the release |
|---|---|---|
| one machine built and started | 16 | waits for it |
| the first release, built twice and signed | 93 | waits for it |
| what only the maintainer's own machine shows | 24 | waits for it |
| a package or service this project writes and gets wrong | 265 | waits for it |
| a second machine, or a card the maintainer does not have | 5 | can wait past it |
| what another project decides or builds | 12 | can wait past it |
| nothing started yet | 292 | can wait past it |

So 398 rules stand between the text and a first release, and 309 can wait
past it without holding it back. The first two rows are one work: a machine
that starts is what a release is signed from. The fourth row is not a
missing feature but a fault in what exists, and it is the one row a reader
who is not building this can act on now.

The acts are a reading of the text. A program checks that every rule not
met stands in exactly one act and that the line it cites names it; it cannot
check that the reading is the right one.
Some rules wait on others inside the gate. `python3 scripts/docform.py --keys`
prints them. Of the 707, 53 are named by another rule that is also not met,
and the rest hold nothing but themselves. The one that holds most is
[18.10-7], because stopping a generation with a known flaw from booting is
what [18.10-26], [18.10-38], [18.10-44] and [5-10] each assume. A reader
who asks whether the order of the work matters can read the answer there
instead of taking it from an argument.

## What is left, in the order it is done

Each piece below names the work, what it needs, and whose act it is. The
order is not the order of importance but the order in which one piece
makes the next smaller.

### The words of the text: done

Two rules were wrong in the words rather than in the system, and both are
met. [9-19] asked every statement about services to say which population it
means, and the twelve that left it to the reader now say. [18.1-2] asked for
a counterpart to every row of the first threat table, and the network, the
one without, has it. Both left the gate with the edit.

### The desk work

Needs the tree and this document, and no machine. The act is the session that
keeps this document. The register holds 761 results dated 2026-12-30,
2026-12-31 and 2027-01-01: 38 met, 67 checked in part, and 656 not met. All but
twenty-three of the 656 are paragraphs read against the tree; the twenty-three
read the page itself and cite the line that records what is missing. Six
readings found that their paragraph no longer did: [18.10-14], [18.10-16],
[18.10.1-6], [8.2-1] and [18.7-1] are met, [18.7-2] is checked in part, and
what a paragraph said beside each is gone or now names what the tree declares.
One was wrong about the system rather than by omission: [7.3-1] said no
firewall command existed, and `saxum-network` does, though no service starts
it. One more was incomplete rather than wrong: the paragraph beside [26.1-7]
said a UEFI machine keeps the kernel's last messages in its firmware, and the
`pstore` oneshot moves them to the disk and removes them from the firmware only
once the copy is made. The rule stays unmet, because a machine that starts with
BIOS has no such store and loses them without a word. One rule was added,
[7.1-4], because section 7.1 listed four components and no rule required any of
them to work. What remains of the reading is none: every rule of the register
carries a check or a reading of its own, which the gate now refuses to let a
row lose. The sweep's own script read that as zero when 268 rules still rested
on their paragraph, because it counted only the paragraphs it could match; the
register is what counts, and it agrees at zero. Earlier in the pass five rules
were moved to not met because a reading found the system wrong, and all five
are met or back in part now that the implementation tree has fixed them. Of the
82 rules left not checked, 57 are reviews held at each change or release, and
25 are checks not yet run, each of which needs a built or running machine.

Each rule of the desk work ends in one of three ways: as passed, as
checked in part with what the run did not cover, or as not met with a
paragraph beside the rule. A reading that finds the system wrong does not
clear a row. It moves the row to not met and files the fault under the
next heading.

The paragraphs are then re-read against the tree, because the tree moves
and a paragraph does not. That pass is what found [6.2.1-3] stale: the
deploy warns on a real run, and not only on a trial one, that the login
screen is in its restart set, and refuses to activate when it cannot say
what the restart set is. The rule is met and left the gate. The paragraph
beside [6.2.1-17] and [6.2.1-18] was rewritten to what the tool compares
now, which is `/etc` and the `XDG_CONFIG_DIRS` cascade rather than the
cascade alone. Six others were checked and stand as written: the manifest
is collected from the targets and so still lacks the two services s6-rc
adds, `saxum-status` still emits none of the fields §9.2 names, no logger
keeps more than its rotations, `saxum-update` still reads Nix's English in
three places, and LATENT is a state nothing shows.

The per-user tree was re-read for the same reason, and three more rules
left the gate with it: [6.3-1], [6.3-4] and [6.3-7]. The tree is one
template made at build time whose only argument is the account number,
each person's directory is made and given to them before their tree
starts, the entries are reconciled against the list of accounts, and no
session script starts the audio daemons itself. The paragraphs that said
one tree was written by hand for the first person are gone.

The rollback path was re-read for [19.7-14] and [19.7-15] and stands.
`--rollback` picks the generation from `/nix/var/nix/profiles/last-good`
rather than by position, runs that generation's `activate` and then its
`nextboot`, and prints "rollback complete; both facts agree". The running
kernel is therefore the one it was, and a NEXTBOOT write is what the tool
calls the rollback, with no question asked first. The reading recorded for
[24.4-6] was corrected: `btrfs-headroom.sh` does rebalance once unassigned
space falls below a floor, and does exit with a message when it cannot read
the usage, but nothing installs or schedules it and the floor is the
script's own default rather than an amount the system declares.

Three hundred fifty-four further paragraphs were read against the tree. Each now carries a reading
in its result column naming what was checked:

the single wait on `consolekit2-ready` with nothing else ordered after it, the manifest collected
from the targets and so still missing the two services s6-rc adds, a report that emits none of the
fields §9.2 names and carries none of the five signs of tampering, no surface that shows its
generation or records why the page reads a log and the applet cannot, no command that describes the
desktop, no way for anyone to be let in with the reason the package is left out, no accessibility
list and no screen reader and no input method, no per-generation package list with a description, a
size, the files and what each package needs, a parts list that carries name, version, source, digest
and license and none of those, a live medium that can install and nothing else, a console font with
one size and no colors and no layout shown where a password is typed, nothing that restarts a part
of the desktop, no sandbox line in the Nix configuration and no second build anywhere, no custody of
a signing key beyond one copy on one disk, no image published so no checksum or signature over one,
and a release gate that moves its pointer without a note of what changed, no second factor and no
smart card at any way of logging in, no cryptographic module built from the unchanged source of a
certificate, an update that reads one network place and no disk, and a boot-write test whose
definition has produced no edition, generations that can be neither kept by name nor held in an
ephemeral session, no surround sound and no output held on in a pause, and no compiler setting
measured with a gain written down for what is enough to keep it, no store of applications, no list
of what under /etc is the machine's own, nothing that reports a file a person put where a link
belongs, no program that notices a network wanting a sign-in, and a network change that never goes
back by itself, the three overlay sets built without the systemd substitution, both rules about the
terminal programs, the root file system mounted with its access time being written, and the
NetworkManager build that leaves the ConsoleKit switch alone.

**Bootloader:** No service declares where its stored data lies or which versions read it, the BIOS
menu has its five seconds but nothing makes the fallback the default again after the disk
passphrase, and `delete-generations` removes generations by number without comparing them against
the three protected ones.

**Logging:** The four daemons that write to the system log socket come after none of the services
that make it, the boot time in the status report is the current time minus `/proc/uptime`, one
logger is an `s6-cat` that writes no boot identifier, and the early-boot log in `/run` is read by
nothing and kept by nothing.

**Activation:** `bin/activate` is SixOS's and this tree overrides none of it, so the disturbed set,
the refusal when the two databases disagree, the report of configuration that changed with no
service, and the list of parts that cannot be exchanged are all absent. The one thing kept across an
activation is the escalation program, and it reads its policy through a link into the new generation
rather than a copy.

**The first programs:** The bus forks the Exec= line of each service file itself and none of those
names is in the service database, none of the project's own programs is translated or tested with a
screen reader, six of the project's programs are written in C and one of them is compiled into the
power-button target that runs as root, and no wrapper keeps busybox's `init` off the default PATH.

**The service model:** One service is marked essential, and it is the device manager, whose own
definition by SixOS marks it while its after list names the two mounts and the oneshot that makes
the paths for foreign programs rather than being named by it; no capability is declared, so four
services name ConsoleKit rather than what they need from it; and no role field exists at all.

**Editions and the build:** The closure check does fail on a compiler or a linker in a built system
and names what holds it, but it is a release gate rather than part of a build, so [3.2-7] moved to
checked in part and [3.2-5] stands on the last server built. The build width is worked out at every
start from the processor count and the free memory, while `system-features` in the same file still
claims `kvm` and the Zen 4 architecture from the edition rather than from a machine declaration, so
the paragraph beside [3.2.2-3] and [3.2.2-4] was rewritten to that. `lock-fd` and `max-death-tally`
are still arguments that `mkFunnel` never writes, the status report still prints `runs_as` and
dependencies outside the declared key, and the live medium still compares no digest.

**The C library:** One script reads a built system's closure and no build runs it, it reads one
program at a time so two libraries in one process is invisible to it, and the boot and shutdown
scripts run with the dynamic `bash` and `s6-linux-init`. Its negative control now fails with the
reason written out where a closure carries none of the x86-64 names, instead of skipping, so [1-11]
moved to checked in part: the check obeys the rule. At the reading recorded on 2026-12-30, the 75
patches in scope had no field in which an architecture they hold for could be declared.

**The control center:** The permission step takes only the names from the declaration and grants two
fixed values, it reports nothing it changed, both views poll on a timer rather than subscribing,
their sign follows the process rather than readiness, a dead supervisor is read as a down service,
and neither lists everything that starts with a session.

**The installer:** It does determine the processor and the memory and refuse where either does not
fit, it does list the storage devices, and the system on the medium is verified by both installers
before the disk is touched; only the machine declaration is unverified there, and only the graphical
installer leaves it out. The chapter of the user guide about the password now says what a person
sees and what to do when it does not, as does the one about adding software, while the network,
printer, sound and browser chapters still say only the first half. Encryption is still not offered,
and a person still adds software with the commands of Nix.

**Nix:** Both lists are declared in nix.conf and `trusted-users` names `james` on every development
desktop, which section 18.10 allows only root to be, and nothing reports the grant; `kvm` and
`uid-range` sit in `system-features` with no rule selecting the packages that want them; and the
small-step build is reached through the two mounts `/nn-driver` and `/nn-task`, which only the
workstation provides.

**Patches:** 77 entries stand for 76 files under `patches/` and one beside its package; a drop
condition is named in three entries, and its own summary still says no patch has been sent to
anyone.

**Postures and confinement:** There is no posture in the tree for the table to have rows against, no
file selects the console shell or refuses it, the development desktops still give `wheel` `permit
nopass` with nothing reporting it, and the boot menu's editor is on by every edition, with the note
beside the menu saying so. `scripts/module-request.sh` refuses eight patterns and loads every other
name it is asked for, recording it. The account numbers are per-group constants rather than declared
ranges, nothing takes an account from a directory service, nothing strips a control character from a
log line before printing it, and konsole's clipboard is left at its own default.

**Assurance:** Wrong. Both rules about what a text claims are met: the compliance page and the
pillars page each say that a company is certified and never an operating system, and both sentences
a person reads after a return name what was measured rather than asserting that an update failed.
The storage rules stand: no backend that can hold a root has a written capability declaration, no
commit record and no checkpoint exists, no test interrupts a write, nothing works out or reserves
the space a change of generation needs, no filesystem has been through the test list that section
27.4 defines, OpenZFS's gaps are published nowhere, the script that frees btrfs space is run by
nobody, and no edition has a backup. The one table of capabilities in the tree is HAMMER2's, at the
six levels, taken from the port's own measurements, and the test that holds the two equal is in the
local runner twice and in the catalog of tests, where it passed against the port's table of 32
capabilities in under a second; nothing in a build runs it. The user guide still says only how to
switch Secure Boot off and nothing about a key that is lost or a security chip that fails, no key
case has been carried out in a virtual machine, the posture table has no value in any row, the one
AppArmor profile carries no list of the requests its program accepts, and no edition has a limit
that a person could be shown. The session and settings rules stand too: the script that starts a
session puts store paths into `PATH` and `LD_PRELOAD`, the work a generation change does for a
session is a script rather than a unit of the per-user tree, the bus forks `Exec=` outside the
service graph with no bridge built, the check for a name both the bus and s6 can start is a
hand-kept list read at runtime, neither desktop offers to show, erase or turn off a remembered
session, and four of the ten settings of §8.2 are not tags at all. The boot trial and the graphics
rules stand too: the trial counts only a login and never the root filesystem or an essential
service, it keeps no count of failures, nothing opens a hardware watchdog or restarts a machine
after a declared time, and neither the status report nor the user guide says whether the machine has
one. The early driver list in the initrd is five hand-written modules and the installer records no
disk or controller for a generation to follow. `scripts/test-store-paths.nix` realizes every path
the overlay declares, but no build runs it and it reads that list rather than the paths written
inside the driver's own file. No edition has `fwupd`, and the control center and its panel applet
ask on a timer without subscribing to anything. The snapshot and fault rules stand too. There are no
snapshots of any kind: `@home` and `@var` are declared subvolumes and nothing takes a snapshot of
either, so the three rules about Flatpak data, about keeping a person's files out of a rollback and
about keeping the logs of the state a restore replaces have no subject yet. The status report
decides health from log text - the size of each log, the lines that do not match its declared
pattern, and the lines since the boot - and reads a real object for only two things, the crash
records and the damage lines from the disk check. Of the three faults the text names, only a crash
leaves an object: a storage error is a line in a log, and a service that reached its restart limit
is read from the supervisor at report time and never recorded. The recorder itself is sound, since a
record is written once, moved into place and owned by the person whose program died, but the verdict
names only the last record and a count, so a reader cannot trace it to each record it came from. The
device, clock, encryption and filesystem rules stand as well: there is no group for a receiver, an
actuator or a radio transmitter, and the device table gives the video nodes to root until the label
step hands them on; nothing marks a run as real or simulated, the firmware's own strings being the
only thing that names a simulated machine; the status report has no field for the clock and nothing
says since when it has run on its own; no receiver for the satellites can be declared; no edition
encrypts a disk, so the passphrase question, the recovery key, encrypted swap and the signature on
the boot filesystem have no subject; no service declares a confinement or a recovery disposition,
and `/dev/mqueue` is not mounted; no disk is asked for its health; and the installer still fixes
Btrfs in the code while offering both filesystems, with no edition naming a workload class for it to
choose by. The audit rules stand: nothing records a login, the use of `doas`, a change of a
generation or a restore, nothing sends the trail to another machine, and no deployment can declare a
text that every way of logging in shows before it asks for a password. What the trail keeps is
declared instead, in one file that the oneshot writes and the gate reads, at 50 MiB with ten files
kept, an alert at 500 MiB free and a stop at 250 MiB rather than a full disk; its test was run here
and passed. That declaration refuses the two actions that would change the runlevel, because both
exec `/sbin/init` and the first process of this machine is s6.


One rule left the gate: [8.2-8] is met, because the
`is-virtual-guest` setting no longer exists
and the initrd adds `ssd` only to a `/dev/vd*` disk.

Two paragraphs were also wrong in the text rather than in the system. One
blamed [1-9], [1-11] and [1-12] for what the class table beside it does not
name, and those three have a paragraph of their own; it now says what the
table omits, which is measured boot, directory identity and several people
on one machine. A blank result beside a not-met rule used to mean that its
paragraph had not been read against the tree yet, and the sweep that began
with those paragraphs read every one of them: [docform.py](scripts/docform.py) now refuses a row
that names neither a check nor a reading, so the state that sentence
described cannot be written down again.

Six readings of the audit rules were wrong in a way that says something
about the method. Each answered the prose of the paragraph rather than the
words of its own rule, so the sending of the trail, its retention and the
consent banner had their answers in each other's places, and one rule was
recorded as unmet for a fact that its neighbor's rule asked about. All six
were read again one at a time, against the words of the rule each belongs
to. A paragraph that turns five rules into three sentences invites that
mistake, and reading a batch as a paragraph is how it went unnoticed.

### The faults in what exists

Ten faults were found by reading the tree against the rules and filed with the
implementation session: five on 2026-12-30 and five on 2026-12-31. All ten are
repaired there, and each was checked here before its rule was recorded:

- a clock jump is written to `/var/log/clock-jumps`, and `saxum-logs`
  merges the logs across it ([3.8-10]). Its wrapper hands the merge the
  names it was given, and a named service with no log is reported rather
  than read as one that logged nothing
- `-4` stays off the chronyd line with its reason written where the line
  is, because the time source also answers with an IPv6 address ([23.2-13],
  checked in part: the comparison with each author's unit file is not done)
- one library holds the form of the Limine menu, and the four writers pass
  only their own paths and title ([5.1-7])
- the directory of sleep hooks is read, in the order of the directory, with
  the phase and the kind of sleep, and a failing `pre` cancels the sleep
  ([25.2-4], [25.2-5])
- the runlevel no longer waits on the session tracker. The wait moved to the
  login screen, which starts anyway when the tracker never comes ([0.9-5])

The five found on 2026-12-31 were:

- nothing declared how long the audit trail is kept or what happens when its
  space is full. One file now does, and both the oneshot that writes
  `/etc/audit/auditd.conf` and the check that reads it open that file
  ([18.10.1-6], met)
- the KDE edition carried no backend for screen capture, so a program that
  records the screen went through a portal that could not do it. That
  backend's own key makes it the only candidate there, and no
  `kde-portals.conf` is needed ([7.1-2])
- the boot trial told a person that an update had failed when the person had
  chosen the fallback from the menu. It now names both causes, and neither
  of the two rules is met for what it asks of a built machine ([19.7-5],
  [19.7-32])
- the pillars page took a company's certification for the system's. Both
  pages now say what is certified and what was measured ([18.10-14], met)
- the test that holds HAMMER2's capability table equal to the port's own was
  named by neither the runner nor the catalog of tests. It is in both, twice
  in the runner, and it passed here against 32 capabilities in under a
  second; the rule stays unmet because two backends have no declaration at
  all ([27.1-3], [27.3-4])

Five of the repairs ship a test that needs no machine, and each was run here
with its selftest arm: the merge over a log tree with eleven readings, the
readiness check and the login screen against a bus that never answers, at once
or late, the sleep hooks over a directory of hooks that record what they were
called with, the audit trail's declared retention, and HAMMER2's table against
the port's own. No fault found by reading is open.

### One machine, built and started

Needs the maintainer's hardware and a Zen 4 target, which is decided. The
act is the implementation session. Everything that is a fault in a package
or service this project writes, 265 rules, is cleared with it, as are the
16 that only a started machine can show.

### The first release, built twice and signed: 93 rules

Needs the machine above, and a second build of the same paths for
[18.3-27]. It is the same work as the machine, seen from the other end.

### The reviews that a run cannot close: 63 rules

Their check is a review, at each change or at each release: 48 read the
document when it changes and 15 read what is published when a release is made.
These are not backlog and cannot be finished, because they hold for as long as
the project makes releases. Two of them are met, four are not met ([2.1-20],
[11.4-1], [14-9] and [18.3-28]), and the paragraph that names each says what
the review found. The other 57 are not checked. Both counts are of the two
wordings of the check in rule_register.tsv, counted by hand, because nothing
gates them.

The last review of each is kept where every other result is kept, in the
result column of [rule_register.tsv](rule_register.tsv), with the day it ran and what it
read. A review writes its row and leaves it there: `docform.py --register`
writes every row again from the document and carries `check` and `result`
across from the file it is replacing.
Nothing gates these rows, because a check that demanded a dated review
for a rule nobody has reviewed yet could only be red.

### Not in this plan

A second machine, a graphics card, and the generic processor set. All
three wait for the first machine to start, and that order is not open.

There are no dates. One person maintains the project.

The stages overlap, and none of them closes the door on a new idea. One that arrives late is numbered,
reviewed, and checked like every other.

After 1.0, a change of a rule names its number and its reason, and stands in the list of changes at the front of
the next version.

## The version numbers

A version number names one text. `draft-0.13` is commit 9113d88, and the tag
and the release of that name carry the page and the book that commit builds.
0.13 is closed: it is not edited again, and a reader who cites it cites that
commit.

The text here is 0.14, and what it changes was measured rather than promised.
It is a correction edition: five rules are new, one is retired, and seven now
say which population they mean. [saxum_system_reference_v0.14.md](saxum_system_reference_v0.14.md) lists them
under "Changes in 0.14", and [rule_register.tsv](rule_register.tsv) holds the state of each.

0.14 has no release yet. The pair it will carry is built from the text by
`python3 scripts/publish.py --pdf`, so it cannot be a copy of an older draft: the program
writes both files from the text at the commit it runs at, and this page states what the page it
writes contains, and that program checks each of those statements.

An edition that promised all 707 rules that are not met would be the unbounded
work that stalled before. `python3 scripts/docform.py --unmet` prints them;
`--gate` prints the subset that holds a first release.
