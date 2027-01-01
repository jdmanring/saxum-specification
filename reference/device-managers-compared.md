# Device managers that work without systemd

```
SOURCE: the source of gardendevd at c267f6a (2026-10-15, after 0.2), keventd in finit at 550d732 (2026-12-10),
  eudev 3.3.2, and libudev-garden at aa94543. The tests of Finix at a33035f, which is its pull request 320
MEASURED: 2026-12-26, in virtual machines under QEMU, one run each, with eudev 3.3.1 and keventd of 2026-11-23
SCOPE: disks, a USB keyboard and tablet, a sound card, and a network card, all simulated. No game controller,
  camera, telephone, or drawing tablet was tested, and nothing was started under s6
```

A device manager makes the files under `/dev`, says who may open them, and loads drivers. Saxum uses mdevd with
libudev-zero (§25.3). Neither reads the rules that drivers and programs bring for udev ([25.3-5]). This page asks
whether another one would do better. It binds nothing.

| | mdevd | gardendevd | keventd | eudev |
|---|---|---|---|---|
| reads udev rules | no | yes | most of them | yes |
| keeps a database of devices | no. In Saxum the device-label step writes one | yes | yes | yes |
| where the code comes from | its own | one file from udev, see below. The rest shares little with it | its own | systemd's udev |
| may Saxum use it ([0.9-6]) | yes | not as it is | its code, yes. Its rules come from eudev | no |
| state | in use | its makers call it alpha | part of finit 5, which is a release candidate | three releases since September 2026 |
| license | ISC | GPL-3.0-or-later | MIT | GPL-2.0-or-later |
| the disk test of Finix | passes | passes | passes | passes |

## The test with other devices

The disk test does not touch what a desktop asks for, so devices and rules were added. The rules have the forms
that makers of hardware use: `ATTRS`, `KERNELS`, `GOTO`, `MODE`, `GROUP`, `TAG`, and `SYMLINK`.

| | gardendevd | keventd | eudev |
|---|---|---|---|
| the added rules took effect | yes | yes | yes |
| the USB keyboard is known as a keyboard | yes | yes | yes |
| its connection | **`pci`, and built in** | `usb` | `usb`, and external |
| its serial number | **`noserial`** | found | found |
| its name under `/dev/input/by-id` | **the same for every USB keyboard** | the name of udev, and one more | the name of udev |
| network card | no name proposed | two names | three names |

keventd differs from udev in places: names by path are shorter for USB and longer for virtio disks, the simulated
tablet was given one property too many, and the disc drive got a name without its connection and serial number.

By its own manual, keventd ignores `OPTIONS`, and matches each parent key by itself where udev wants all of them on
one parent. It keeps the tag `uaccess` and gives nobody access by it. It waits while a driver loads.

## Where the code of gardendevd comes from

`src/builtin-input-id.c`, which decides what is a keyboard, a mouse, or a controller, has 299 lines of more than 12
characters. 140 of them stand in `udev-builtin-input_id.c` of eudev, apart from spaces, with the same comments. The
file names neither the origin nor the earlier authors. That is code of udev under [0.9-6].

Every file was compared by runs of twelve tokens. In that file 41% of the runs also stand in eudev. `gpt.c`, a table of
constants, has 30%. The files that read and apply rules have 2% to 5%. All C files of keventd have 1% to 4%.
A low number does not prove that a file is independent, and the files for `path_id` and `usb_id` were not read closely.

## The converter

gardendevd brings `udev-to-mdev`, which turns udev rules into those of mdevd. On eight packages with rules for
controllers, security keys, keyboards, and lamps, its strict mode translated none. mdevd cannot look at the parent
of a device, and nearly all of these rules do. Its looser modes write lines that apply to every USB device.

## Forks, and who works on them

- **gardendevd** began in March 2026 and has 119 commits by four people, counted with `git log` at the revision named in
  the source block. Its two forks hold nothing that it lacks. Both pull requests were merged. Of ten issues three are
  open: a manual page, tests that fail while Debian builds the package, and a desktop that starts without sound or with
  a black screen. A repair for the sound is in the source and not in a release. Since the end of July there were two
  commits, both in October
- **libudev-garden** is a fork of libudev-zero that reads the database. libudev-zero itself is maintained
- **keventd** is written by the author of finit, with repairs from two other people since October. One pull request is
  open, for names with spaces
- **eudev**, in the release records read for this page, had no release between October 2023 and September 2026, and now
  follows systemd closely

## What follows

**mdevd stays.** The device-label step of Saxum recognizes controllers and security keys by what a device says about
itself. A list of models, which is what most of those rules are, is not needed for them.

**gardendevd is not used.** The part from udev would have to be replaced, and USB devices would have to be
described correctly.

**keventd is tried after the first release**, for devices whose makers bring rules. This was decided on 2026-12-26. It
needs four things: to run
under s6 and say when it is ready, rules that do not come from udev, access for the person at the screen by the way of
Saxum, and a libudev-zero that reads its database. The trial is won if a real desktop with a controller, a camera, and
a telephone works at least as well as today, and the device-label step can go.

**eudev stays out**, because it is udev. That it has releases again does not change this.

## Sources

- mdevd: <https://skarnet.org/software/mdevd/>
- gardendevd: <https://codeberg.org/Gardenhouse/gardendevd>
- libudev-garden: <https://codeberg.org/Gardenhouse/libudev-garden>
- finit at 550d732: <https://github.com/finit-project/finit/tree/550d732b65bc>
- eudev 3.3.2: <https://github.com/eudev-project/eudev/tree/v3.3.2>
- libudev-zero: <https://github.com/illiliti/libudev-zero>
- Finix, pull request 320: <https://github.com/finix-community/finix/pull/320>
