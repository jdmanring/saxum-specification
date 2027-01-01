SOURCE: put together in this repository from the forty briefs and the pack about games, and from lists of Debian,
nixpkgs, and other distributions. MEASURED: licenses were read at the sources on 24 and 25 December 2026. No game was
started. The example course was run on James's workstation. SCOPE: data for the store of §22.7. It is for the
implementation, which decides where the files live.

# Lists for the store

| file | what is in it | rules |
|---|---|---|
| `games.tsv` | games, engines for games that a person owns, and what was turned down, each with its evidence | [22.7-9] to [22.7-24] |
| `learning.tsv` | courses, books, libraries, and programs for learning | [22.7-25] |
| `known-games-and-their-replacements.tsv` | a well-known commercial game, the free program that comes nearest, and what is missing in it | [22.7-29] |
| `course-example/` | a course as a folder, with a checker | [3.4.3-1] to [3.4.3-7] |

The public repository has only `games.tsv` and this page. The other lists follow when each line has its evidence.

## The games

The column `group` says what a person gets. The specification has five kinds, and the list has a few more words because
it also keeps what is not offered:

| group | kind in §22.7 |
|---|---|
| COMPLETE | complete |
| FREEWARE | free of charge. Never on a medium |
| FETCH | from its makers. In no cache of ours |
| ENGINE | bring your own |
| LINK | elsewhere |
| ASK | not offered. One letter could change that, and the line says to whom |
| SKIP | not offered, with the reason |

`pick` says what a person sees: FLAGSHIP is shown first, CATALOG is in the list, and an empty field means not now.
`nixpkgs` is the name of the package, "no", or "?" when nobody has looked. `?` in a field means that nobody knows it, so
a game with `?` in a license field needs another look before it is packaged.

Before a game is packaged, the sentence of its license is copied from the version that is packaged. What was found on
the way and is easy to miss:

- **C-Dogs SDL** has the data of Wolfenstein 3D in `missions/WOLF3D`. Debian takes them out, and the nixpkgs recipe does
  not: it patches one line of the build and deletes nothing (`cdogs-sdl` 2.5.0, `pkgs/by-name/cd/cdogs-sdl/package.nix`,
  read on 2026-12-31). Without that step it must not be on a medium.
- **Shareware of the nineties** (Apogee, id Software, Epic) may be passed on without charge when the archive stays
  whole. A disc and a bundle need a written permission. So these are offered one by one, and never as part of a
  collection that installs itself.
- **Zork I, II, and III** are under the MIT license since November 2025, with the story files. The name is a trademark
  of its owner, so nothing may look as if the owner stood behind Saxum.
- **SuperTux, Veloren, and Marvellous Inc.** each have a few files that may not be sold or have no proven origin.
  Without these files they would be complete.
- **`knossosnet`** in nixpkgs fetches the big space conversions for FreeSpace 2 from their makers. Saxum ships none of
  them.
- **EmuTOS** is the free replacement for the TOS images that Hatari needs, by Hatari's own note: it is "a replacement
  for the TOS images needed for using the emulators", under the GPL (`doc/emutos.txt`, read on 2026-12-31). It has no
  package in nixpkgs, checked on the same day, and it is a small one to write.

A line needs work when one of these is true:

- a license field has a `?`, "not proven", "not checked", or "from memory"
- `license_data` only names Debian. That is a hint and no sentence of a license
- `players` or `input` has a `?`, "verify", "unverified", or "not verified"
- `age_notes` is only `?`

Only entries with FLAGSHIP or CATALOG in `pick` are urgent. Names such as `historicalsource.tsv`, `base.tsv`, and
"package list cache" in `evidence` are working files of the project that you do not have. Replace such a source with an
address when you work on the line.

**The form of a correction**: a table with tabs, one row for each changed field, with the columns `title` (as it is in
the list), `column`, `old`, `new`, `source` (an address), and `read` (the day). **A new game**: one whole line with the
18 columns of the list, in the same order, and `?` where you do not know. No line numbers, because they change.

What the list lacks for the rules:

- `players` and `input` are free text. [22.7-31] and [22.7-34] need fixed words, such as "one screen", "local network",
  "own server", "online only".
- Fields for a plain terminal and for a screen reader ([22.7-24]), for the work that a game comes from ([22.7-33]), for
  the release of the old game that it needs, and for advertising, purchases, and talk with strangers ([22.7-23]).
- No collection is a file of its own yet ([22.7-20]). The list is the stock from which they are chosen.

Look at the 24 games with FLAGSHIP before the others. The list itself is in the order of the alphabet. Whoever plays the
round of [22.7-13] fills in the rest.

## The sources for learning

`may` and `may_not` say in plain words what a person can do with a source. `evidence` says where that was read. Where it
says "from memory" or "not opened", the line is not ready, and the store must not show it.
