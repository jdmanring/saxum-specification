# Sources

What the specification says about programs, laws, and projects of others, and where that was read. Each source was
read on 2026-12-27, and every quotation in the tables compared with it. Where a site refuses programs, a copy of the
source or the interface of the site was read instead. Standards are listed in the specification itself, under
"Outside standards". The other pages here name their own sources.

This list is not complete. It has the statements on which a decision rests, and those that somebody could call unfair.
Most of what the specification says about its own parts was read in their source or measured on the system, and
`rule_register.tsv` says how. If a statement is wrong, or if you miss a source, open an issue.

## Laws

| where | what is said | source |
|---|---|---|
| §18.12 | California asks an operating system for the age from 2027, and leaves out what everybody may copy, change, and pass on | AB 1856, chapter 184, approved 2026-09-10: <https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202520260AB1856> |
| §18.12 | the words of the exception: "license terms that permit a recipient to copy, redistribute, and modify the software" | quoted from the bill by Phoronix. The state's page did not show this paragraph to the program that read it: <https://www.phoronix.com/news/California-AB-1856-Passes> |
| §18.12 | Colorado asks for it from July 2028 | SB26-051. The state's summary. The exception was read in the tracker of Ageless Linux, <https://agelesslinux.org/map.html>: <https://leg.colorado.gov/bills/sb26-051> |
| §18.12 | Illinois asks for it from 2028 and has no exception for open systems | Public Act 104-0664, sections 5, 10, and 25, read whole: <https://www.ilga.gov/Legislation/PublicActs/View/104-0664> |

## Checks of age in other software

| where | what is said | source |
|---|---|---|
| §18.12 | systemd has a field for the day of birth, and names laws about age as its reason | change 40954, merged 2026-03-18: <https://github.com/systemd/systemd/pull/40954> |
| §18.12 | a draft to give the age to programs through the desktop portal was closed without being taken | xdg-desktop-portal, change 1922: <https://github.com/flatpak/xdg-desktop-portal/pull/1922> |

## Security

| where | what is said | source |
|---|---|---|
| §18.10 | requirements for protected information, and the questions of an assessor | NIST SP 800-171, revisions 2 and 3, and SP 800-171A: <https://doi.org/10.6028/NIST.SP.800-171r2> |
| §18.10 | CMMC assesses companies | 32 CFR part 170: <https://www.ecfr.gov/current/title-32/subtitle-A/chapter-I/subchapter-G/part-170> |
| §18.10.1 | OpenSSL 3.5.9 has certificate 5586. Other releases "MAY use the validated FIPS provider" | OpenSSL, "Downloads": <https://openssl-library.org/source/> |
| §18.10.1 | the certificate itself | NIST: <https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5586> |
| §18.10.1 | `lsm=` replaces the list of security modules | kernel documentation: <https://docs.kernel.org/admin-guide/LSM/index.html> |
| §18.10 | PCR 7 holds the state of Secure Boot | UAPI Group, Linux TPM PCR Registry: <https://uapi-group.org/specifications/specs/linux_tpm_pcr_registry/> |
| §18.2 | a trusted user of the Nix daemon: "essentially equivalent to giving that user root access to the system" | Nix manual, `trusted-users`: <https://nix.dev/manual/nix/latest/command-ref/conf-file.html> |
| §18.8 | the flaw in `algif_aead`, CVE-2026-31431 | GitHub advisory database: <https://github.com/advisories/GHSA-2274-3hgr-wxv6> |
| §18.8 | the flaws in `esp`, CVE-2026-43284, and in `rxrpc`, CVE-2026-43500 | the same, with <https://github.com/advisories/GHSA-8p2w-g92w-f4x3>: <https://github.com/advisories/GHSA-mmw8-mxmc-8w2r> |
| §18.8 | the flaw in `tls`, CVE-2026-145930 | the same: <https://github.com/advisories/GHSA-g947-ph78-5q5x> |
| §25.15 | firejail is "an SUID sandbox program" | its README: <https://github.com/netblue30/firejail> |

## The bootloader

| where | what is said | source |
|---|---|---|
| §5.1, §25.9 | Limine reads FAT and ISO 9660 only, and its makers do not want encrypted disks in it: "this is unnecessary" | its FAQ: <https://github.com/limine-bootloader/limine/blob/008fcfb7/FAQ.md> |
| §5.1 | it compares files with a stored hash | its documentation of the configuration: <https://github.com/limine-bootloader/limine/blob/008fcfb7/CONFIG.md> |
| §5.1 | of 962 changes from 2025-08-01 to 2026-08-02, one person made 860 and a second 67 | counted through the interface of GitHub on 2026-12-27: <https://github.com/limine-bootloader/limine> |
| §19.7 | both halves of the BIOS loader must be of one build, and the first looks through the partitions for the second | its source: <https://github.com/limine-bootloader/limine/blob/008fcfb7/common/entry.s2.c> |
| §5.1 | GRUB: 73 patches for security flaws in one series on 2025-02-18 | Daniel Kiper, grub-devel: <https://lists.gnu.org/archive/html/grub-devel/2025-02/msg00024.html> |
| §5.1 | the reviewers of shim "really only have experience with using GRUB2 or systemd-boot" | shim-review, README: <https://github.com/rhboot/shim-review> |

## Programs and services

| where | what is said | source |
|---|---|---|
| §2.1 | Ladybird: "Alpha available now". It "isn't ready to replace your everyday browser yet" | its makers: <https://ladybird.org/> |
| §18.3 | Brave gives "a personal, non-exclusive license to install and use" its finished program | terms of use: <https://brave.com/terms-of-use/> |
| §18.3 | CachyOS names 5 to 20 percent for `x86-64-v3` | its wiki: <https://wiki.cachyos.org/features/optimized_repos/> |
| §11.4 | the makers of nonguix ask that it is not promoted on Guix's official channels | its README: <https://gitlab.com/nonguix/nonguix> |
| §20.5 | the makers of `xfwl4` closed the report about machines without 3D graphics as "Won't Fix" | issue 123, 2026-12-06: <https://gitlab.xfce.org/xfce/xfwl4/-/work_items/123> |
| §22.7 | nixpkgs turns off the Nix part of PackageKit: it "often fails to build with nix updates and remounts /nix/store as rw" | a comment in the package: <https://github.com/NixOS/nixpkgs/blob/23bf3288d87fd6d46b0f2ef6e7050b770839f5d6/pkgs/tools/package-management/packagekit/default.nix> |
| §25.2 | ConsoleKit2 ends the delay before sleep after eight seconds | its source, `ck-manager.c`: <https://github.com/ConsoleKit2/ConsoleKit2/blob/de8afbd/src/ck-manager.c> |
| §25.3 | libudev-zero 1.0.4 corrects the detection of touchpads, and 1.0.5 adds symbol versions | its history: <https://github.com/illiliti/libudev-zero> |
| §25.4 | elogind is "the systemd project's logind component, extracted out" | its README: <https://github.com/elogind/elogind> |
| Appendix B.6 | turnstile is not "a seat tracker", and has no library "to examine session information" | its README: <https://github.com/chimera-linux/turnstile> |
| Appendix A | 66 "no longer links against skalibs, s6 or execline" since 0.9.0.0 | Eric Vidal, Obarun news, 2026-10-28: <https://news.obarun.org/2026/10/28/why-66-left-s6.html> |

## Storage

| where | what is said | source |
|---|---|---|
| §24.3 | Btrfs: the default level of zstd is 3 | its documentation: <https://btrfs.readthedocs.io/en/latest/Compression.html> |
| §24.3, §24.4 | Btrfs: `nodatacow` and `compress` cannot be set for one subvolume at mounting | its manual: <https://btrfs.readthedocs.io/en/latest/btrfs-man5.html> |
| §27.8 | `zfs rollback -r` destroys the snapshots in between | the manual of OpenZFS: <https://openzfs.github.io/openzfs-docs/man/master/8/zfs-rollback.8.html> |

## Where the parts come from

The reasons for each are in Appendix B.6. The addresses are those that nixpkgs or a copy of the source names.

| part | address |
|---|---|
| s6, s6-rc, s6-linux-init, execline, skalibs, mdevd, utmps, s6-portable-utils | <https://skarnet.org/software/> |
| SixOS | <https://codeberg.org/amjoseph/sixos> |
| nixpkgs | <https://github.com/NixOS/nixpkgs> |
| Limine | <https://limine-bootloader.org/> |
| libudev-zero | <https://github.com/illiliti/libudev-zero> |
| dbus-broker | <https://github.com/bus1/dbus-broker> |
| ConsoleKit2 | <https://github.com/ConsoleKit2/ConsoleKit2> |
| seatd | <https://sr.ht/~kennylevinsen/seatd/> |
| polkit | <https://github.com/polkit-org/polkit> |
| doas | <https://github.com/Duncaen/OpenDoas> |
| SDDM | <https://github.com/sddm/sddm> |
| Weston | <https://gitlab.freedesktop.org/wayland/weston> |
| KDE Plasma | <https://invent.kde.org/plasma> |
| XFCE, xfwl4 | <https://gitlab.xfce.org/xfce> |
| XLibre | <https://github.com/X11Libre/xserver> |
| PipeWire, rtkit | <https://gitlab.freedesktop.org/pipewire> |
| NetworkManager | <https://networkmanager.dev> |
| wpa_supplicant | <https://w1.fi/wpa_supplicant/> |
| dnsmasq | <https://www.thekelleys.org.uk/dnsmasq/doc.html> |
| chrony | <https://chrony-project.org/> |
| AppArmor | <https://apparmor.net/> |
| OpenZFS | <https://github.com/openzfs/zfs> |
| Btrfs | <https://btrfs.readthedocs.io/en/latest/> |
| HAMMER2 for Linux and others | <https://github.com/kusumi/hammer2> |
| NVIDIA's open modules | <https://github.com/NVIDIA/open-gpu-kernel-modules> |
| Flatpak | <https://flatpak.org/> |
| bubblewrap | <https://github.com/containers/bubblewrap> |
| Calamares | <https://calamares.io/> |
