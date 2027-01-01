# Service managers, and two ways to build a system with Nix around one

```
SOURCE: the source and documentation of dinit at da8eb0b (2026-12-26, after 0.23.0), finit at 550d732
  (2026-12-10, after 5.0-rc1), nitro at 9c9d2c4 (2026-11-28, after 0.9), s6 2.15.1.0, and s6-rc 0.7.0.0.
  Finix at d5349d0 (2026-12-24). SixOS at 26c564b4 (2026-10-28)
MEASURED: 2026-12-26, by reading and counting. Three services of Finix were started, as said below
SCOPE: what decides for Saxum. Speed was not measured. Lines were counted with `wc`, comments included
```

This page asks whether something fits Saxum better than s6 and s6-rc, and whether something fits better than
SixOS. It binds nothing. 66 has [a page of its own](66-service-manager.md).

## Service managers

What §0.7 and §0.8 ask first: the set of services is fixed when the system is built, a service says when it is
ready, output is not lost when a logger ends, and process 1 stays small, because the kernel stops when it dies.

| | s6 with s6-rc | dinit | finit | nitro |
|---|---|---|---|---|
| where the set of services comes from | a database, compiled beforehand | files, read while the system runs | files, read while the system runs | folders, read while the system runs |
| process 1 | `s6-svscan`, 816 lines without its library. Each service has a supervisor of its own | the whole manager. `src/` has 24,373 lines with its headers and tools, without its tests | the whole manager. `src/` has 30,207 lines with its tools, without its headers | the whole manager, 2,221 lines |
| order and dependencies | yes | yes | yes, as conditions | none. A script starts services in an order |
| readiness | a line on a descriptor | a line on a descriptor | the way of s6, and that of systemd | the way of s6 |
| limits, capabilities, control groups | through small programs in the start script | settings of the service | settings of the service | through other programs |
| from one set to another | one command compares two databases and restarts what changed | one service at a time | one command reads all files again | one command reads the folders again |
| license | ISC | Apache-2.0 | MIT | 0BSD |
| commits since 2025-12-26, and those of the main author | 60; the author share was not recorded | 176, of which 159 | 367, of which 321 | 47, of which 45 |

**Each of the four depends on one person.** Changing the service manager does not remove that risk.

**What follows for Saxum:**

- s6 with s6-rc fits best. A generation of Nix and a compiled database are the same idea: what will run is known and
  can be checked before the switch. The others read their files at runtime.
- What the others do better is **how a service is described**. finit has one setting each for limits, capabilities,
  control groups, conflicts, and the number of restarts. In Saxum, §0.7 requires these and no service declares them
  yet. The gap is in Saxum's own layer above s6, and another service manager would not close the rest of it.
- nitro is the one to look at for a very small system, such as the early system or a container.

## Building the system: SixOS and Finix

Both make a system without systemd from nixpkgs.

| | SixOS | Finix |
|---|---|---|
| service manager | s6 and s6-rc | finit |
| devices, seats | mdevd | mdevd, seatd |
| first commit | 2024-12-31 | 2025-03-31 |
| license | GPL-3.0-only | MIT |
| commits, and those of the main author | 671, of which 669 | 1,092, of which 683 |
| commits since 2025-12-26 | 254 | 745 |
| how modules are written | its own way, without the module system of NixOS | the module system of NixOS |
| folders under `modules/services` | does not apply | 84, among them SDDM, NVIDIA, ZFS, Flatpak, and polkit. This page did not test the modules |
| exchangeable parts | tags | *providers*: a service names an ability, such as "devices", and not the program behind it |
| services of each person | not looked at | planned for the next large version of finit |
| a system that failed to start | nothing | nothing found in the source and documents read |

The implementation tree carries 15 patches to SixOS, counted at patches/sixos/ on 2027-01-01. An earlier count of 10,
from September 2026, is not kept here because the record behind it was not named.

**What follows for Saxum:**

- The service manager is not the weak place. The layer that builds the system is: one author, and a list of patches
  that grows.
- Finix has what SixOS lacks, which is people, a permissive license, and modules in the form that every user of NixOS
  knows. It has finit where Saxum wants s6, and neither has the one trial start of §5.1.
- The two can be separated. Four modules of Finix already ask for readiness in the way of s6. A program that turns
  the service descriptions of Finix into the input of `s6-rc-compile` would join its modules with s6.

## The services of Finix on s6-rc

Tried on 2026-12-26. Finix's own modules were evaluated, a script of 66 lines translated the result, and
`s6-rc-compile` read it.

| question | answer |
|---|---|
| service modules that evaluate with nothing set but `enable` | 75 of 84 |
| descriptions that they and the base system give | 94 |
| accepted by `s6-rc-compile` | 94, which checks the structure and not the start scripts |
| with nothing lost in the translation | 75 |
| lost most often | waiting for the network (9), readiness through a file with a process number (5) |
| needs code of our own | reloading (39 settings), run levels (26), control groups (24) |

Three of them, `syslogd`, `seatd`, and `dbus`, were started under s6 in a namespace of their own. All three came up in
order, `seatd` came back after it was killed, `dbus` answered a call, and all stopped. This was not a whole system, and
`dbus` had a small configuration of its own.

`dbus` reported that it was ready only with a repaired s6. `s6-notify-fd-from-socket` of 2.15.1.0 overlooks the message
of systemd when no line ending follows it. The two newest commits of s6, up to 4ea3aea, correct that.

## What was not examined

How fast each one starts, and how each behaves when it fails. Whether Finix starts, on any hardware. systemd, OpenRC,
runit, and Shepherd, which do not come into question here: the first by decision. The others were not examined here, so
this page makes no claim about whether their supervision, readiness, or fixed service sets meet §0.7.

## Sources

- dinit at da8eb0b: <https://github.com/davmac314/dinit/tree/da8eb0b23f4d>
- finit at 550d732: <https://github.com/finit-project/finit/tree/550d732b65bc>
- nitro at 9c9d2c4: <https://github.com/leahneukirchen/nitro/tree/9c9d2c4f5e3d>
- s6: <https://skarnet.org/software/s6/>
- s6-rc: <https://skarnet.org/software/s6-rc/>
- Finix at d5349d0: <https://github.com/finix-community/finix/tree/d5349d0881f1>
- SixOS at 26c564b4: <https://codeberg.org/amjoseph/sixos>
