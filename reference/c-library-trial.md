# Can LLVM's C library replace musl in the programs that start the system?

```
SOURCE: LLVM's C library 23.1.6 as nixpkgs builds it (libc-full), musl 1.2.6, clang 23.1.6, skalibs 2.15.1.0,
  execline 2.9.9.2, s6 2.15.1.0, and s6-rc 0.7.0.0, all from nixpkgs at 23bf3288 (2026-12-16)
MEASURED: 2026-12-26, on one computer, x86-64
SCOPE: whether the functions exist, and the size and memory of two small programs. busybox was not tried.
  No program of s6 was started with LLVM's library
```

**Not yet.** 58 of the 136 programs of execline, s6, and s6-rc find every function that they need. The ones that
matter most do not: `s6-svscan`, `s6-supervise`, `s6-rc`, `s6-rc-init`, and `s6-rc-compile`. This page binds nothing.

## How it was asked

The four packages were built with musl. For each program, a script followed which C functions it needs, also through the
libraries of s6, and compared the list with what LLVM's library has.

The script reads object files as a linker does: a function counts as needed when any file that is linked in names it. A
linker that drops unused code first could accept a few programs more. Only the names were compared, and not what
the functions do.

| package | programs | have every function |
|---|---|---|
| execline | 51 | 30 |
| s6 | 67 | 24 |
| s6-rc | 18 | 4 |

What is missing most often, with the number of programs that need it: `signalfd` (44), `posix_spawnp` with its settings
(40), `ppoll` (33), `stat` (22), `umask` (20), `getegid`, `mkfifo` (10 each). Regular expressions, which the project
itself names as missing, stop only 4. The functions that look up accounts and groups are missing too.

The library also has no `malloc`. It expects a separate allocator. The comparison counted LLVM's own, Scudo, as present.

## Size and memory

The same source, compiled for size, linked statically, without its symbols. A small stand-in took the place of
`malloc` in the first row.

| program | musl | LLVM |
|---|---|---|
| reads a file and prints a line with `printf` | 24,248 bytes, 52 KiB in memory | 208,232 bytes, 180 KiB in memory |
| writes one line with `write` | 4,640 bytes | 16,136 bytes |

nixpkgs builds LLVM's library for speed and not for size, so another build of it can be smaller.

## What follows for Saxum

- musl stays for the programs that start and repair the system.
- LLVM's library gives nothing there today that musl lacks, and costs more memory.
- Ask again with a new main version of LLVM. The question is short: does it have `signalfd`, `posix_spawnp`, `ppoll`,
  and `stat`?
- For the desktops, glibc is needed for the driver of NVIDIA. The documentation of Chimera Linux, which is built
  on musl, says that drivers "with userland parts will not work at all (most notably the NVIDIA graphics driver)", and
  that most proprietary programs need Flatpak or a container (chimera-linux.org, read 2026-12-26).

## Sources

- LLVM's C library: <https://libc.llvm.org/>
- musl: <https://musl.libc.org/>
- execline, s6, and s6-rc: <https://skarnet.org/software/>
- nixpkgs at 23bf3288: <https://github.com/NixOS/nixpkgs/tree/23bf3288d87fd6d46b0f2ef6e7050b770839f5d6>
