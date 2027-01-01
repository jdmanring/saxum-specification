# XFCE and KDE Plasma on this system, measured

SOURCE: the KDE edition and the XFCE edition of Saxum in virtual machines, xfwl4 4.21.1 on Artix Linux
in another one, xfce4-settings 4.20.5, xdg-desktop-portal 1.22.1, and nixpkgs, whose
revision was not recorded
MEASURED: 2026-08-12, 2026-08-13, and 2026-08-23, by the instruments named in the parts that measure;
the part on the icon theme records what the theme packages and GTK itself do
SCOPE: what the two desktops cost, how the screen is captured, and two traps in the settings of XFCE.
Which programs each edition has is in the implementation's `site/base/parts/`

Nothing here binds Saxum. The rules are in the specification: §2.1 for the editions, §3.7 for the
portals, §24.5 for settings.

## What each desktop costs

Two virtual machines with 4 GiB and 12 processors each, started one after the other on an idle host,
logged in and left alone.

Memory is each guest's own `/proc/meminfo` read from inside it, and every process row is that
process's RSS from `ps`. Processor time is the compositor's own `utime` and `stime` from
`/proc/<pid>/stat`, read over 60 seconds after 180 idle, with USER_HZ 100. Startup is from the
login keystroke at the real greeter to a frame carrying the panel and its clock, read by
`spicy-screenshot` at half-second steps.

| reading | KDE Plasma | XFCE |
|---|---|---|
| memory in use by the whole system | 850 MiB | 570 MiB |
| compositor | 192 MiB (`kwin_wayland`) | 140 MiB (`xfwl4`) |
| panel and desktop | 311 MiB (`plasmashell`) | 115 MiB (two programs) |
| programs in the session | 44 | 37 |
| processor time of the compositor in 60 idle seconds | none measurable | 0.64 s, 1.07 percent of one core |
| from the login to a visible clock | 7.34 s, first start of that day | 4.00 s, a repeated start |

- Only the first row compares the systems as a whole. The rows below it count shared memory more than
  once.
- The last row flatters XFCE, because its image was already in the host's memory.
- `kwin_wayland` spent under one jiffy in the 60 seconds. Its pid was alive and the read
  returned the same count twice, which is not what a dead pid gives, so the zero is a measurement of
  no work rather than a reading that failed.
- `xfwl4` does something while nothing changes on the screen. What it draws was not traced.
- `ps` cuts names at 15 characters, and Nix wraps programs under names such as `.xfce4-panel-wr`. A
  search for the plain name finds nothing and looks like an answer.

## Capturing the screen

| portal | interfaces that it offers |
|---|---|
| `xdg-desktop-portal-gtk` | choosing files, printing, notices, and others. Neither screenshots nor recording |
| `xdg-desktop-portal-wlr` | screenshots and recording, and nothing else |

KDE programs ask KWin directly and need no portal. On XFCE there is no such way, so every program that
captures the screen depends on the portal. Both backends are needed there.

`wayland-info` on a running `xfwl4` lists 56 interfaces. Among them are both ways of capturing
(`zwlr_screencopy_manager_v1` and `ext_image_copy_capture_manager_v1`), and one for a single window.

The portal takes the name of the desktop from its own environment (`XDG_CURRENT_DESKTOP`,
`src/xdp-portal-config.c`). A program that the message bus starts has the environment of the bus and
not of the session, so that name can be missing. Then no file for the desktop is read, and nothing
reports it. `xfce4-session` ships a file of its own (`xfce-portals.conf`) which sends screenshots to a
backend that is not installed here.

## Private interfaces between the XFCE panel and xfwl4

Measured with `WAYLAND_DEBUG=1`. On xfwl4 the panel uses interfaces that only xfwl4 has, for example
`xfce_output_manager_private_v1`. On labwc the same panel uses the common ones and looks the same.
Upstream has open issues to add the common ones to xfwl4. Until then a desktop that depends on the
private ones can run on no other compositor.

## Themes have two stores

`xfsettingsd` copies three settings in both directions between GSettings and xfconf: `gtk-theme`,
`icon-theme`, and `cursor-theme`. In GSettings all three are `Adwaita` unless somebody sets them. A
configuration that writes only one of the two stores has not decided the value.
`XFSETTINGSD_DEBUG=gtk-settings` prints every copy that is made. Which program writes last at a login
was not found.

## The fallback icon theme

Every icon theme inherits from `hicolor`. Packages put icons into its directory, and GTK ignores the
directory unless it holds `index.theme`, which only `hicolor-icon-theme` and `gnome-themes-extra`
ship. Without it, icons are missing and no setting names the reason.

## When to measure again

- a new minor version of `xfwl4`, for the private interfaces and the idle processor time
- a release of Saxum Linux, for the first table (§14 of the specification requires it then)

## Sources

- xfwl4 and xfce4-settings: <https://gitlab.xfce.org/xfce>
- KDE Plasma: <https://invent.kde.org/plasma>
- xdg-desktop-portal: <https://github.com/flatpak/xdg-desktop-portal>
