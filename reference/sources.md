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
| §18.12 | Brazil: providers of operating systems of terminals have to find out the age of users, or their age group, and to offer a signal of it. The words for free software and open source do not occur in the text. Article 39 fits some duties to the size of the provider, and article 12 is not among those duties | Lei 15.211 of 2025, articles 12, 13, and 39. Article 41-A: in force since 2026-03-17. Read in Portuguese: <https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/Lei/L15211.htm> |
| §18.12 | the decree on that law: providers of operating systems have to ask for the age, and to check it "mediante emprego de método confiável", which means by a reliable method. It forbids any other use of the data | Decreto 12.880 of 2026-03-18, articles 24 and 25, read in Portuguese: <https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/decreto/d12880.htm> |
| §18.12 | the first law of California, without an exception for open systems | AB 1043, chapter 675, approved 2025-10-13: <https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202520260AB1043> |
| §18.12 | California asks an operating system for the age from 2027 | AB 1856, chapter 184, approved 2026-09-10, section 1798.501 (a) of the Civil Code: <https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202520260AB1856> |
| §18.12 | the exception of California: "'Operating system provider' does not mean a person or entity that distributes an operating system or application under license terms that permit a recipient to copy, redistribute, and modify the software." | the same law, section 1798.500 (g)(2). Some programs that turn a page into text leave this paragraph out, so look at the page itself: <https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202520260AB1856> |
| §18.12 | Colorado asks for it from July 2028 | SB26-051, the state's summary: <https://leg.colorado.gov/bills/sb26-051> |
| §18.12 | the exception of Colorado: terms "that permit a recipient to copy, redistribute, and modify the software without any platform-imposed technical or contractual restrictions imposed by the provider or developer on installing all modified versions" | section 6-30-105 (3) (e) of the act, <https://leg.colorado.gov/bill_files/115998/download>. That file is a scan. The words were compared in two copies made from it, one of them here: <https://sekin.in/colorados-age-attestation-law-what-the-open-source-exemption-covers/> |
| §18.12 | "You may not impose any further restrictions on the recipients' exercise of the rights granted herein." | GNU General Public License, version 2, section 6: <https://www.gnu.org/licenses/old-licenses/gpl-2.0.html> |
| §18.12 | Illinois asks for it from 2028 and has no exception for open systems | Public Act 104-0664, sections 5, 10, and 25, read whole: <https://www.ilga.gov/Legislation/PublicActs/View/104-0664> |

## Who supports laws on age, and what happened to such data before

| where | what is said | source |
|---|---|---|
| §18.12 | on AB 1043, before it was passed, Meta: it "would centralize age verification within app stores and operating systems, which Meta supports". Google calls it "one of the most thoughtful approaches" | the author of the bill, 2025-09-09: <https://wicks.asmdc.org/press-releases/20250909-google-meta-among-tech-leaders-and-child-advocates-voicing-support-wicks> |
| §18.12 | Meta, in 2026: "legislation should require app stores to verify age and provide apps and developers with this information", and for the check "at the App Store/OS level" | Meta, 2026-05-05: <https://about.fb.com/news/2026/05/ai-age-assurance-teens/> |
| §18.12 | "Age and location will be the only information about a teen that we'll use to show them ads." Meta announced this as a restriction, because gender and interests were no longer used | Meta, 2023-01: <https://about.fb.com/news/2023/01/age-appropriate-ads-for-teens/> |
| §18.12 | on AB 1043: "Google, Meta and OpenAI supported the bill" | Politico, 2025-10-13: <https://www.politico.com/news/2025/10/13/california-law-online-age-checks-00606115> |
| §18.12 | Meta "is also helping to fund the Digital Childhood Alliance", which works for checks of age in app stores, "according to three people familiar with the funding". Neither answered directly. Meta "said it has collaborated with" the group | Bloomberg, 2025-07-25, reprinted by the Tech Oversight Project: <https://techoversight.org/2025/07/29/bloomberg-meta-google-lobbyists-fight-to-pass-the-buck-on-kids-online-safety/> |
| §18.12 | the director of the Digital Childhood Alliance confirmed to a committee of the senate of Louisiana that technology companies pay for it, and would not name them. The group says that it worked on the law before Meta cared about it | The Center Square: <https://www.thecentersquare.com/louisiana/article_e97200f8-13d0-4b1f-90a9-e9a7093d329f.html> |
| §18.12 | the same group on how a store can check an age: with "data already collected under existing privacy policies, such as device usage patterns or purchase history" | its questions and answers: <https://www.digitalchildhoodalliance.org/faq/> |
| §18.12 | Meta reported lobbying Congress on S. 5090 and H.R. 8250 | its report for the third quarter of 2026: <https://lda.gov/filings/public/filing/de1c1bae-7ae1-4902-8168-8c6c78696409/print/> |
| §18.12 | Meta reported 26.29 million dollars for lobbying in Washington in 2025, for all subjects together | its four quarters added up, the second as amended: <https://lda.gov/api/v1/filings/?client_name=Meta+Platforms&filing_year=2025&registrant_name=Meta+Platforms> |
| §18.12 | Meta makes "substantially all of our revenue from selling advertising placements" | its annual report for 2025: <https://www.sec.gov/Archives/edgar/data/1326801/000162828026003942/meta-20251231.htm> |
| §18.12 | the charge against Facebook, which settled: it collected telephone numbers "to enable a security feature, but did not disclose that it also used those numbers for advertising purposes" | Federal Trade Commission, 2019: <https://www.ftc.gov/news-events/news/press-releases/2019/07/ftc-imposes-5-billion-penalty-sweeping-new-privacy-restrictions-facebook> |
| §18.12 | Twitter was charged with "deceptively using account security data for targeted advertising", and has to pay 150 million dollars under the settlement that was proposed to the court. It was about telephone numbers and e-mail addresses | the same, 2022: <https://www.ftc.gov/news-events/news/press-releases/2022/05/ftc-charges-twitter-deceptively-using-account-security-data-sell-targeted-ads> |
| §18.12 | a decision about LinkedIn, which belongs to Microsoft: consent to targeted advertising was not "sufficiently informed", and there was no valid legal basis for it. 310 million euros | Data Protection Commission of Ireland, 2024: <https://www.dataprotection.ie/en/news-media/press-releases/irish-data-protection-commission-fines-linkedin-ireland-eu310-million> |
| §18.12 | a decision about Google: people "could have been unaware" that their location was used to "influence them with ads". 403 million euros | the same, 2026: <https://www.dataprotection.ie/en/news-media/latest-news/data-protection-commission-fines-google-eu403-million-following-inquiry-googles-processing-location> |
| §18.12 | YouTube was charged with following children without the consent of their parents and earning millions with advertising aimed at them. It settled for 170 million dollars | Federal Trade Commission, 2019: <https://www.ftc.gov/news-events/news/press-releases/2019/09/google-youtube-will-pay-record-170-million-alleged-violations-childrens-privacy-law> |
| §18.12 | Windows 11 offers programs the age group of the person who is signed in, if that person allows it | Microsoft: <https://learn.microsoft.com/en-us/windows/apps/develop/security/age-signals/> |
| §18.12 | S. 5090 and H.R. 8250 make an operating system ask for the day of birth, with no exception for open systems. Both have been introduced, and neither is law | <https://www.govinfo.gov/content/pkg/BILLS-119s5090is/xhtml/BILLS-119s5090is.html> and <https://www.govinfo.gov/content/pkg/BILLS-119hr8250ih/xhtml/BILLS-119hr8250ih.html> |

Other projects that took a position:

| project | what it says | source |
|---|---|---|
| Artix Linux | "We'll NEVER require any verification or identification from the user." | a developer in the project's forum, 2026-03-07: <https://forum.artixlinux.org/index.php/topic,9304.msg55607.html> |
| GrapheneOS | it will "remain usable by anyone around the world without requiring personal information, identification or an account" | the project, quoted by Privacy Guides, 2026-03-23: <https://www.privacyguides.org/news/2026/03/23/grapheneos-wont-implement-age-verification/> |
| System76, Pop!_OS and COSMIC | they "will not include Age Verification or Age Attestation". Its head tells how the exceptions in Colorado and California came about | <https://system76.com/blog/post/co-and-ca-exempt-open-source-from-age-attestation/> |
| Solus | "We have no plans to implement age verification" | <https://getsol.us/2026/04/solus-and-age-verification/> |
| Garuda Linux | it "will not implement any age verification measures", because no law where it is based asks for them | <https://forum.garudalinux.org/t/a-statement-on-age-verification-the-state-of-the-community-discourse/47652> |
| MidnightBSD | it "is not offered in jurisdictions" that demand a check of age, such as by an identity document. It "may provide optional tools" for stating an age | <https://www.midnightbsd.org/download/> |

Scientists and organizations:

| who | what they say | source |
|---|---|---|
| 438 scientists from 32 countries | with a check in the browser or the operating system, "the manufacturers of this software would gain even more control". They ask for "a moratorium on deployment plans" | open letter, 2026-03-02: <https://csa-scientist-open-letter.org/ageverif-Feb2026> |
| Open Source Initiative, Apereo Foundation, FreeBSD Foundation, OSTIF | such laws "risk shutting down smaller Open Source projects" | joint statement, 2026: <https://www.apereo.org/news/2026/open-source-organizations-weigh-age-attestation> |
| Free Software Foundation | on building a check into software: "There is no situation in which it is appropriate." It has nothing against a check on a website that respects freedom and privacy | <https://www.fsf.org/blogs/community/stop-the-guard-act> |
| Electronic Frontier Foundation | "no one should have to provide or verify their age to access the internet" | <https://www.eff.org/deeplinks/2026/07/california-steps-back-dangerous-expansion-its-age-gating-law> |

What is not shown:

- That a company will use the age from an operating system for advertising. The laws of Brazil, Colorado, and
  Illinois, and S. 5090, forbid passing it on or using it for other purposes. California forbids passing it on for
  another purpose (section 1798.501, (b) and (d)(4)(B)), and does not name a company's own advertising. The cases
  above are the reason not to rely on that. Google forbids makers of apps to use its age signal for advertising:
  <https://developer.android.com/google/play/age-signals/overview>. That page does not say what Google does itself.
- How much of the 26.29 million dollars went to laws on age. The reports do not divide it.
- That about two billion dollars were spent on such laws, as some reports say. The investigation that they name looked
  through
  two billion dollars of grants, and found that none of it went to groups for the safety of children:
  <https://github.com/upper-up/meta-lobbying-and-other-findings>.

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
| SixOS | <https://codeberg.org/amjoseph/sixos>, and the copy that Saxum Linux is built from, <https://github.com/jdmanring/sixos>. Its `README.md` says what differs |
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
