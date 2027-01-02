# What distributions without systemd run

```
SOURCE: running virtual machines with Chimera Linux, Alpine 3.24, and Artix Linux with s6. For the other
  distributions, the notes that are kept with each virtual machine
MEASURED: 2026-08-04, by asking each system's own package manager and its running processes. The notes
  were last compared with the machines' definitions on 2026-07-20. The control programs were read on
  2026-08-10. The dates of releases were read again on 2026-12-26
SCOPE: which program does each job in a desktop without systemd. One installation of each distribution,
  so another edition of it can differ
```

Several distributions ship a desktop without systemd. This page says which programs they chose for the jobs that
systemd does elsewhere. It binds nothing.

## Three systems, measured

| job | Chimera | Alpine 3.24 | Artix with s6 |
|---|---|---|---|
| process 1 | dinit | init, with OpenRC | s6-svscan |
| device manager | udev 256.11 | eudev 3.2.14 | udev 260.2 |
| sessions and seats | elogind | elogind | elogind |
| services of each person | turnstile 0.1.11 | none seen | none seen |
| message bus | dbus-daemon | dbus-daemon | dbus-daemon |
| login screen | SDDM | SDDM | SDDM |
| sound | PipeWire, WirePlumber, rtkit | PipeWire, WirePlumber | not looked at |
| boot loader | not looked at | GRUB | not looked at |

- **All three use elogind**, Chimera too, where turnstile runs beside it. A program for the services of a person
  does not replace the one that tracks sessions.
- **All three use dbus-daemon.** None runs dbus-broker.
- **All three use SDDM.** Its newest release is 0.21.0 of 2024-02-26, still so on 2026-12-26.
- **For devices there is no common answer.** Two take udev from systemd, and one takes eudev, a fork of it. eudev is
  maintained: 3.3.2 came out on 2026-12-07.

## Eleven systems, from the notes

| distribution | init | login screen | desktop |
|---|---|---|---|
| Artix | s6 | SDDM | KDE Plasma 6 |
| Artix, another edition | s6 | LightDM | Xfce |
| Alpine 3.24 | OpenRC | SDDM | KDE Plasma 6.6 |
| Gentoo | OpenRC | SDDM | KDE Plasma |
| Chimera | dinit | SDDM | KDE Plasma 6.7 |
| KaOS 2026.06, edition with dinit | dinit | greetd with tuigreet | KDE Plasma 6.7 |
| Void | runit | LightDM | Xfce |
| MX, Peppermint | sysvinit | LightDM | Xfce |
| Obarun | 66 with s6 | none | JWM |
| antiX 26 | five to choose from | slimski | JWM |

Five of these run KDE Plasma without systemd: Artix, Alpine, Gentoo, Chimera, and KaOS. Artix, Alpine and
Chimera were run; Gentoo and KaOS come from the notes, as the source line above says. Four of the five use SDDM.
KaOS uses greetd, so greetd with Plasma and without systemd is a combination that exists.

KaOS also starts with the boot loader Limine (12.4.0), from a Btrfs subvolume. Its configuration is a list of
entries with keys and values, one entry for the normal start and one for the fallback:

```text
timeout 10
default_entry: 1
remember_last_entry: yes

/KaOS 2026.06
    protocol: linux
    kernel_path: boot():/vmlinuz-linux
    module_path: boot():/initramfs-linux.img
    kernel_cmdline: quiet root=UUID=... rootflags=subvol=@ rw
```

There are no conditions and no functions in the configuration shown above, whereas the GRUB configuration read for
comparison is a script. That matters to Saxum, whose boot menu must show entries and decide nothing (§5.1).

## Control programs of two distributions

antiX and MX share a package archive, and answer one question differently: what does a person get who has no
graphical session?

| | antiX 26 | MX, on Debian 13 |
|---|---|---|
| graphical | `antixcc.sh`, a shell script of 1735 lines with `yad` and `gtkdialog` | programs with Qt 6, such as `mx-tools` and `mx-service-manager` |
| in a terminal | `antiX-cli-cc`, a shell script of 503 lines with a menu of its own | none |

- The two programs of antiX are not two views of one thing. The graphical one changes settings. The one for the
  terminal launches applications: three of its four menus hold applications, and the fourth holds configuration
  files. Of the antiX tools that they call, one is the same.
- `mx-service-manager` was started without a display. It ended before it read its arguments. With Qt's `offscreen`
  platform it asked `pkexec` for more rights. That was refused, because no program was there to ask a person, and
  it then waited until it was ended after 8 seconds.

A tool that asks for each privilege through a dialog cannot work on a machine without a screen. In Saxum the kernel
checks a group instead (§9), and [9-8] asks that all surfaces use the names and the model of the command-line tools.

## What Saxum chose

| job | Saxum | who else here |
|---|---|---|
| supervision | s6 and s6-rc | Artix. antiX offers it |
| devices | mdevd with libudev-zero (§25.3) | none of the three measured |
| sessions and seats | ConsoleKit2 and seatd (§25.4) | none of the three measured. seatd runs on antiX |
| message bus | dbus-broker (§2.1) | none of the three measured |
| login screen | SDDM | Artix, Alpine, Gentoo, and Chimera |
| boot loader | Limine (§5.1) | KaOS |

Where nobody else is named, Saxum cannot lean on the experience of these systems. The named section gives the reason
for each choice. For devices and sessions, one reason is that no code of systemd may run (§0.9).

## What this does not cover

Void was not measured, because its virtual machine got no network address at the time. The sound programs and boot
loaders of most systems were not looked at. Distributions that are not named were not looked at, among them Devuan,
Slackware, and Guix System.

## Sources

- Chimera Linux: <https://chimera-linux.org/>
- Alpine: <https://alpinelinux.org/>
- Artix Linux: <https://artixlinux.org/>

The three above were run here. Every other row of the table comes from the notes kept with each virtual
machine, which the source line names, and Void was not looked at at all. The addresses are the projects'
own and are not the record of a row.
