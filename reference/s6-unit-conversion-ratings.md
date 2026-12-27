# How hard it is to translate a systemd unit for s6

```
SOURCE: "How to convert systemd unit files to an s6 installation", by the author of s6.
  https://skarnet.org/software/s6/unit-conversion.html, and doc/unit-conversion.html in s6 2.15.1.1
MEASURED: read 2026-08-05 on the web page. Every rating below was compared with the file in s6 2.15.1.1
  on 2026-12-26. That file was last changed on 2026-04-04
SCOPE: the directives that matter for a desktop or a server without systemd. The document rates nearly
  all directives that can stand in a service unit, so go there for the others
```

The author of s6 rates each directive of a systemd service unit by the work that a program would need to translate
it automatically. This page shows the ratings that Saxum has a use for, and what follows from them. It binds
nothing.

| rating | meaning, in the words of the document |
|---|---|
| 0 | "irrelevant to s6 and can be ignored" |
| 1 | "a straightforward, one-for-one way of translating" |
| 2 | "straightforward implementation" |
| 3, 4, 5 | easy, medium, and complex "additional programming" |
| 6 | "a full independent implementation of a Linux subsystem and/or a part of the systemd architecture" |
| 7 | the same, of "a complex Linux subsystem and/or a significant part of the systemd architecture" |
| 8 | "a complete implementation of complex Linux-specific tooling" |
| 9 | possible in theory, with a tool that analyzes the whole system, "but in practice nobody's ever going to write such a tool" |
| 10 | "impossible to express it on an s6 system" |

## The ratings

### Starting, stopping, and order

| directive | rating | remark |
|---|---|---|
| `ExecStart=` | 2 | the prefixes of the command are rated 1 to 5 |
| `ExecStartPre=`, `ExecStartPost=` | 2 | they become oneshots |
| `ExecStop=` | 5 | s6 stops a service with a signal and not with a command |
| `ExecReload=` | 0 | |
| `KillSignal=` | 1 | |
| `TimeoutStartSec=`, `TimeoutStopSec=` | 1 | |
| `Restart=always` | 1 | this is what s6 does anyway |
| `RestartPreventExitStatus=` | 1 | "This is exactly what s6-permafailon is for" |
| `Requires=`, `Before=`, `After=` | 2 | they need s6-rc |
| `Wants=` | 3 | s6-rc has no weak dependencies, so a person has to look at each one |
| `Conflicts=` | 5 | s6 has no negative dependencies |
| `Condition...=`, `Assert...=` | 9 | they change what starts by the state of the running machine |

### Readiness

| directive | rating | remark |
|---|---|---|
| `Type=simple`, `Type=exec`, `Type=oneshot` | 1 | |
| `Type=forking` | 2 | "strongly discouraged" |
| `Type=dbus`, `BusName=` | 5 | needs programs that work with the message bus |
| `Type=notify` | 7 | see below |
| `WatchdogSec=` | 7 | needs a watchdog |

### Environment, accounts, and limits

| directive | rating | remark |
|---|---|---|
| `Environment=`, `UMask=`, `Nice=` | 1 | |
| `User=`, `Group=` | 3 | a name and a number are two different cases |
| `DynamicUser=` | 5 | |
| `LimitNOFILE=`, `LimitNPROC=`, `LimitMEMLOCK=` | 1 | |
| `LimitRTPRIO=`, `LimitRTTIME=` | 2 | audio needs them |
| `NoNewPrivileges=`, `CapabilityBoundingSet=`, `AmbientCapabilities=` | 4 | needs small programs that make these kernel calls |

### Confinement and control groups

| directive | rating | remark |
|---|---|---|
| `PrivateTmp=`, `PrivateDevices=` | 5 | the document calls the ratings of this group "only a rough guess" |
| `ProtectSystem=`, `ProtectHome=` | 6 | |
| `PrivateNetwork=` | 8 | |
| `SystemCallFilter=` | 8 | |
| `ExitType=cgroup` | 3 | needs commands for control groups |
| `MemoryMax=`, `TasksMax=`, `AllowedCPUs=` | 3 | |
| `CPUQuota=`, `Delegate=` | 4 | |
| `Slice=`, `OOMPolicy=` | 9 | |

### Logging

| directive | rating | remark |
|---|---|---|
| `StandardOutput=`, `StandardError=` | 1 | |
| the same with the value `journal` | 10 | "cannot be supported" |

## What follows for Saxum

- **Limits for one service are possible, and the tree of slices is not.** A limit for one service in a control
  group is rated 3 or 4. Slices are rated 9. §25.13 lists the tree of control groups among the things that Saxum
  does without.
- **Restricting the privileges of a service is work, and no obstacle.** The rating is 4, because small programs are
  needed that make the calls. `setpriv` of util-linux is one (§25.13).
- **A logger for each service is the normal case, and the journal is what cannot be moved.** §3.8 is built that way.
- **A condition is decided when the system is built.** What systemd asks with `Condition...=` at each start is
  answered in the definition of the generation (§0.6).

## One rating is older than the tool

`Type=notify` is rated 7, because something has to receive `sd_notify`. The page was last changed on 2026-04-04.
Five days later, on 2026-04-09, s6 got `s6-notify-fd-from-socket`, which receives the message `READY=1`. For a
service that only reports that it is ready, the work is now small. The rating still fits a service that uses the
rest of the protocol, such as the watchdog. See [the page about s6](s6-capability-reference.md) for the version to
use.

## What this does not say

- The document covers directives that can stand in a service unit. It says: "We do not address directives that can
  only appear in other kinds of unit files such as slices, timers, sockets, etc." So it does not answer how to start
  something at a time or when a file changes. `Slice=` is rated, because it stands in a service unit.
- A rating is about a program that translates automatically. It does not say how hard it is to write the same
  service by hand, and it does not show that something works on Saxum.
