# What a modular service of nixpkgs can say

```
SOURCE: nixpkgs at 23bf3288d87fd6d46b0f2ef6e7050b770839f5d6 (2026-12-16), the revision that Saxum is
  built from on 2026-12-26: lib/services/service.nix, config-data.nix, and config-data-item.nix,
  nixos/modules/system/service/README.md, and nixos/doc/manual/development/modular-services.md
MEASURED: 2026-09-04 at 83199d0d373d (2026-08-28), by reading. Compared on 2026-12-26 with the revision
  above. Nothing was evaluated or run
SCOPE: the part that does not depend on a service manager. The options for systemd beside it were not read
```

nixpkgs has a new way to describe a service, which its manual calls *modular services*. A package brings a
description of its service. The description is meant to work under any service manager, and NixOS adds the part for
systemd. The manual calls this "in development" and says that "significant changes should be expected". This page
compares the general part with the service model of Saxum (§0.7). It binds nothing.

## Can it be used without systemd?

By its structure, yes. The file `lib/services/service.nix` lies outside `nixos/`. In September it still loaded one
file from there, which declares the options for assertions and warnings. At the present revision it loads none. The manual says that a service
"can be loaded into a configuration manager that does not use systemd, and the `systemd` definitions will be
ignored". Nobody has tried it with s6 here.

One default still assumes systemd. If a service sets only `reloadSignal`, the command for a reload becomes
`kill -SIGNAL $MAINPID`, and `MAINPID` is a variable that systemd provides. A manager on s6 has to use the signal
and leave the command alone.

## The fields

| field | what it says | in Saxum |
|---|---|---|
| `process.argv` | the program and its arguments, without a shell | the start command |
| `process.flags`, `process.flagFormat` | a more convenient way to write arguments. They become part of `argv` | not needed. A function in Nix does it |
| `process.reloadSignal` | the signal for reading the configuration again | §0.7, reload. s6 has a file for it, `reload-signal` |
| `process.reloadCommand` | a command instead of the signal. Setting both is an error | §0.7, reload |
| `notificationProtocol.s6` | the service can say in the way of s6 that it is ready | §0.7, readiness, first route |
| `notificationProtocol.systemd` | the same with `sd_notify` | the first route too. `s6-notify-fd-from-socket` translates it |
| `configData.NAME` | a configuration file, with `enable`, `name`, `text`, `source`, and a `path` that the service manager chooses | [0.7-8] asks for a path that stays the same in every generation. No field of the service model names such a file yet |
| `services.NAME` | services inside a service. The manual calls it ownership, and no order follows from it | not needed so far |

Readiness in the way of s6 is a field of its own, so a package can declare what Saxum orders its services by. And
`configData` solves a real problem. A program that reads its configuration again needs a path that stays and contents
that change, and a store path does neither.

## What it does not say

The general part has no field for these:

- what the service needs, and what it must start after
- the account it runs as
- the environment and the working directory
- the stop signal, the time limits, and when to give up
- limits of the process and restrictions of its privileges

§0.7 requires most of them. So a description from nixpkgs could give Saxum the command, the readiness, and the
reload. Saxum would still have to supply the order and the restrictions itself. The two do not compete for the same
fields.

## How much there is to use

A search in the main branch of nixpkgs on 2026-12-26 found ten files under `pkgs/` that declare such a service. They
belong to nine packages: autopush-rs (two files), easytier, ghostunnel, git-pages, holo-daemon, ktls-utils, php,
snid, and trailbase. None of them is a part of a desktop. The search index can lag behind and can miss a file, so
this is a lower bound.

## What was not looked at

The options for systemd, in which a field may stand that would be useful in general. The discussions of the people
who work on it. Whether one of the nine packages would start under s6.

Look again when a package that Saxum ships brings such a service.

## Sources

- nixpkgs at 23bf3288: <https://github.com/NixOS/nixpkgs/tree/23bf3288d87fd6d46b0f2ef6e7050b770839f5d6>
- the revision read first: <https://github.com/NixOS/nixpkgs/tree/83199d0d373d>
