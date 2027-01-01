# The drivers for NVIDIA cards

```
SOURCE: nvdriver at d41aeb47 and nvdriver-windows at cf67d603 (both 2026-12-27), their documents, and issues 533, 1423,
  2095, and 2380 of the first. Linux 7.4 at 87b69755cf (2026-12-20). The page of Mesa on NVK and the documentation of
  Chimera Linux, both read in December 2026
MEASURED: nothing. The numbers are those of the projects
SCOPE: which driver Saxum should use for a card of the RTX 40 series, and whether one of them changes the choice of
  the C library
```

A driver has two parts: one in the kernel, and one that the programs load (Vulkan, OpenGL, CUDA). This page binds
nothing.

| | part in the kernel | part that programs load | state for the RTX 40 series |
|---|---|---|---|
| NVIDIA, open modules | NVIDIA's, MIT and GPL | NVIDIA's, closed | supported by NVIDIA |
| **nvdriver** | new, in Rust, MIT | NVIDIA's, closed and unchanged | "Not a daily desktop driver yet" |
| Nova | in Linux, in Rust | that of Mesa, later | "work in progress and may not be functional" (its `Kconfig`) |
| nouveau with NVK | in Linux | Mesa, open | Vulkan 1.4. Chimera Linux names "significantly reduced performance" |

For these cards all four load closed firmware of NVIDIA into the card.

## nvdriver

The repository began on 2026-11-27. AI systems write much of it. It says that it lifts locks which NVIDIA sets in
software: more video streams at once, direct transfers between two cards, the whole memory of the card visible to the
processor.

- **On a chip of the kind AD103**, one owner of an RTX 4080 SUPER measured the same speed as with NVIDIA's driver (issue
  1423). Display and sleep were not tested. The card refused the switch that should make its tensor cores faster. A
  maintainer calls that a lock in the hardware. The same owner lifted it with another program, `gpu_unlock`, which runs
  before the driver of NVIDIA loads and is experimental on this chip, and so reported 225 instead of 113 TFLOPS in FP16
  in that issue. For the RTX 4070 Ti SUPER, the build and the tests that need no card pass, and nobody has reported in
  that issue that the driver ran on one (issue 533).
- **The desktop** has run on an RTX 3080 Ti and an RTX 4060. One owner of an RTX 4060 Ti, whose monitors are
  connected to another graphics chip, reports a distorted picture (issue 2095). Without any module of NVIDIA, the X
  driver of NVIDIA does not work, and an X server has to use its general `modesetting` driver.
- **It gains most on old and special cards**: Maxwell, Pascal, and Volta, which NVIDIA's open modules do not support,
  and cards that were sold for mining.
- **Its origin is a risk.** The project calls itself "clean-room". Its rules tell contributors to decompile NVIDIA's
  driver and to write the same logic again. In a clean room, those who read the original are not those who write the
  new code. Whether NVIDIA will object is not known. This is not legal advice.
- A maintainer closed a request to work toward Linux itself and toward Mesa as out of scope (issue 2380), so it stays
  a module outside the kernel.
- **Games were compared with NVIDIA's driver only on Windows**, on an RTX 5090. nvdriver-windows reports that the new
  driver reached Cyberpunk 2077 at 103 percent, Black Myth: Wukong at 89, 3DMark Steel Nomad at 89, and Solar Bay
  Extreme with ray tracing at 86. DLSS does not work, games with a guard against cheating in the kernel often refuse it,
  and its installer does not accept the RTX 4070 Ti SUPER.

## What follows for Saxum

- NVIDIA's open modules stay the driver, as [3.6-2] says.
- nvdriver does not make another C library possible. It keeps the closed part that programs load, and that part needs
  glibc. NVK is the one that could change this, because Mesa can be built for musl.
- nvdriver is worth a trial by itself, in a virtual machine that is given the card. Ask again when a desktop has run for
  weeks on an AD103, with sleep, and when it is clear whether its origin holds.
- It should never be on by default. Its build instructions carry a warning, under "Build nvdriver for your GPU", that "a
  failed bring-up can hang the machine or leave the GPU unusable until a power cycle" (nvdriver at d41aeb47).

## Sources

- nvdriver at d41aeb47: <https://github.com/nvdriver/nvdriver/tree/d41aeb47e911>
- nvdriver-windows at cf67d603: <https://github.com/nvdriver/nvdriver-windows/tree/cf67d6031cfe>
- Linux at 87b69755cf: <https://github.com/torvalds/linux/tree/87b69755cfd3>
- NVIDIA's open modules: <https://github.com/NVIDIA/open-gpu-kernel-modules>
- NVK: <https://docs.mesa3d.org/drivers/nvk.html>
- Chimera Linux: <https://chimera-linux.org/docs/>
