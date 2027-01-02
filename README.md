<picture>
<source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/profile/hero-narrow-dark.svg">
<source media="(max-width: 600px)" srcset="assets/profile/hero-narrow-light.svg">
<source media="(prefers-color-scheme: dark)" srcset="assets/profile/hero-wide-dark.svg">
<img src="assets/profile/hero-wide-light.svg" width="100%" alt="blacfangs (iann), Electronics and Instrumentation Engineering undergraduate. A waveform shown continuous, sampled and quantised.">
</picture>

I’m iann, an Electronics and Instrumentation Engineering undergraduate in Kenya. My interests run across the boundary between physical systems and software: how a signal is measured and interpreted, how a processor gets from reset to running code, how a protocol copes with a real byte stream.

I learn by building the thing. That has meant a storage engine from the page layer up, a wire protocol with its own specification, control and spectrum tools, and mechanical parts taken as far as a drawing. Each project says what has been checked and what has not.

[How I work](#how-i-work) · [Map](#the-work-by-layer) · [Selected work](#selected-work) · [More projects](#more-projects) · [Toolkit](#toolkit) · [Exploring](#currently-exploring)

## How I work

**Look under the abstraction.** NacreDB has its own pager and B+ tree; Midnight Ace has its own small 3D renderer.

**Keep the logic testable.** Where I can, rules and numerics are separated from the screen, so they can be checked without it.

**State the limits.** Simulated is not measured, and a model is not a tested part. The status lines below keep them apart.

## The work by layer

<picture>
<source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/profile/layers-narrow-dark.svg">
<source media="(max-width: 600px)" srcset="assets/profile/layers-narrow-light.svg">
<source media="(prefers-color-scheme: dark)" srcset="assets/profile/layers-wide-dark.svg">
<img src="assets/profile/layers-wide-light.svg" width="100%" alt="Projects grouped from physical parts up to interface and play">
</picture>

## Selected work

### [NacreDB](https://github.com/blacfangs/NacreDB)

A small embedded SQL database in C++20 with no third-party dependencies. Pages, B+ trees, write-ahead log, query planner and shell are all implemented in the repository.

<p align="center">
<picture>
<source media="(prefers-color-scheme: dark)" srcset="assets/profile/fig-nacre-dark.svg">
<img src="assets/profile/fig-nacre-light.svg" width="640" alt="NacreDB commit path, with fsync of the write-ahead log as the commit point">
</picture>
</p>

- Recovery tests kill the process at each commit step and damage logs on purpose.
- Its benchmarks include the unflattering part: SQLite is faster on every workload measured.

**Status:** version 0.1.0, a learning engine and not a SQLite replacement. No joins yet; power loss has only been simulated.  
[Repository](https://github.com/blacfangs/NacreDB) · [Architecture](https://github.com/blacfangs/NacreDB/blob/HEAD/docs/architecture.md) · [Transactions](https://github.com/blacfangs/NacreDB/blob/HEAD/docs/transactions.md)

### [SPECTRA](https://github.com/blacfangs/spectrum-analyser)

A real-time terminal spectrum analyser for microphone, system audio or files, with spectrum, waveform and spectrogram views. Python, NumPy and curses.

<p align="center">
<picture>
<source media="(prefers-color-scheme: dark)" srcset="assets/profile/fig-spectra-dark.svg">
<img src="assets/profile/fig-spectra-light.svg" width="640" alt="Leakage of rectangular, Hann and Blackman windows">
</picture>
</p>

- The dominant frequency is refined between FFT bins by parabolic interpolation.
- Four selectable windows and six FFT sizes make the resolution and leakage trade-offs visible.

**Status:** version 0.1.0, Linux. Levels are dBFS, not calibrated sound pressure.  
[Repository](https://github.com/blacfangs/spectrum-analyser)

### [LoopForge](https://github.com/blacfangs/loopforge)

A desktop application for modelling a plant, closing the loop and comparing controllers: transfer functions and state space, P, PI and PID, Ziegler-Nichols tuning, disturbance and noise.

<p align="center">
<picture>
<source media="(prefers-color-scheme: dark)" srcset="assets/profile/fig-loopforge-dark.svg">
<img src="assets/profile/fig-loopforge-light.svg" width="640" alt="Step response of auto-tuned PID with 41.6 percent overshoot">
</picture>
</p>

- The auto-tuned gains are treated as a starting point: fast, with large overshoot.
- Only the GUI imports Qt, so the numerics are tested on their own.

**Status:** version 0.2.0. Continuous-time, single-input single-output.  
[Repository](https://github.com/blacfangs/loopforge) · [Method](https://github.com/blacfangs/loopforge/blob/HEAD/docs/maths.md) · [Changelog](https://github.com/blacfangs/loopforge/blob/HEAD/CHANGELOG.md)

### [Sockets App](https://github.com/blacfangs/Communication-with-sockets)

Multi-client messaging and file transfer over TLS in C, built on a small binary protocol with its own written specification.

<p align="center">
<picture>
<source media="(prefers-color-scheme: dark)" srcset="assets/profile/fig-sockets-dark.svg">
<img src="assets/profile/fig-sockets-light.svg" width="640" alt="SKP/1 frame layout">
</picture>
</p>

- A single-threaded <code>poll()</code> server relays files without storing them and applies backpressure.
- A received file is renamed into place only after its size and SHA-256 match.

**Status:** working implementation for Linux. No end-to-end encryption: the server can read what it relays.  
[Repository](https://github.com/blacfangs/Communication-with-sockets) · [Protocol specification](https://github.com/blacfangs/Communication-with-sockets/blob/HEAD/docs/PROTOCOL.md)

### [BareSnake OS](https://github.com/blacfangs/baremetal-snake)

A two-stage BIOS bootloader and a freestanding C++17 kernel whose one job is to run Snake, with no GRUB and no host operating system.

<p align="center">
<picture>
<source media="(prefers-color-scheme: dark)" srcset="assets/profile/fig-baresnake-dark.svg">
<img src="assets/profile/fig-baresnake-light.svg" width="640" alt="BareSnake physical memory map">
</picture>
</p>

- VGA, keyboard and timer are driven directly, by polling.
- Game logic and drivers are tested on a Linux host against fake I/O ports.

**Status:** host tests pass. The image has <b>not yet been booted</b>, in an emulator or on hardware.  
[Repository](https://github.com/blacfangs/baremetal-snake) · [Boot process](https://github.com/blacfangs/baremetal-snake/blob/HEAD/docs/boot-process.md) · [Memory layout](https://github.com/blacfangs/baremetal-snake/blob/HEAD/docs/memory-layout.md)

### [TO-220 heatsink](https://github.com/blacfangs/TO220_Heatsink)

A compact extruded aluminium heatsink taken from requirement to parametric CAD model, drawing, thermal estimate and process choice.

<p align="center">
<picture>
<source media="(prefers-color-scheme: dark)" srcset="assets/profile/fig-heatsink-dark.svg">
<img src="assets/profile/fig-heatsink-light.svg" width="640" alt="Heatsink cross-section with dimensions">
</picture>
</p>

- Rough estimate of 22 to 33 °C/W at a 50 °C rise, possibly worse than the commercial reference part.
- The fin gap is a stated compromise against the estimated optimum.

**Status:** design exercise. Not manufactured or thermally tested.  
[Repository](https://github.com/blacfangs/TO220_Heatsink) · [A3 drawing](https://github.com/blacfangs/TO220_Heatsink/blob/HEAD/drawings/TO220_Heatsink_Drawing.pdf) · [Thermal note](https://github.com/blacfangs/TO220_Heatsink/blob/HEAD/calculations/Thermal_Design_Note.pdf)

## More projects

- **[Parallax Chess](https://github.com/blacfangs/paralax-chess).** Terminal chess with a perspective board; two players or against Stockfish. Move generation checked against published perft counts. *0.1.0, unreleased. LAN play planned.*
- **[Midnight Ace](https://github.com/blacfangs/Casino).** Eight casino games in C++20, virtual credits only. Rounds are settled before animating, where the game allows. *Playable on Linux.*
- **[Minefield](https://github.com/blacfangs/Minefield).** Minesweeper in C11 and POSIX, without ncurses. Seeded boards; engine does no I/O and never allocates. *Playable on Linux.*
- **[Handwriting synthesis](https://github.com/blacfangs/ReverseOCR).** Typed text to handwritten-style pages from your own sample. Classical image processing with per-letter variation. *Prototype, tested on synthetic samples only.*
- **[NEMA 17 bracket](https://github.com/blacfangs/NEMA17_Mounting_Bracket).** Gusseted, parametric motor bracket with drawing and calculations. Worked from a motor datasheet to a mounting interface. *Not manufactured or load tested.*
- **[Linear IC notes](https://github.com/blacfangs/obsidian-lic-notes).** Obsidian vault on op amps, active filters and regulators. Derivations, TikZ circuits and problem sets. *Study notes, coverage still growing.*

## Toolkit

What I have worked with, and where you can see it. This is a record of use, not a rating.

| Area | Tools and techniques | Seen in |
|:--|:--|:--|
| **Systems and networking** | C11, C++20, Linux, POSIX sockets, `poll`, OpenSSL TLS, binary formats | Sockets App, NacreDB, Minefield |
| **Low-level** | Freestanding C++17, x86 assembly, linker scripts, port and memory-mapped I/O | BareSnake OS |
| **Signals, control and computation** | Python, NumPy, SciPy, FFT and windowing, state space, PID | SPECTRA, LoopForge |
| **Mechanical and thermal** | FreeCAD, parametric modelling, drawings, CalculiX FEA, convection estimates | Heatsink, NEMA 17 bracket |
| **Imaging** | OpenCV, segmentation, geometric warping | Handwriting synthesis |
| **Build, test and documentation** | Git, CMake, Make, CTest, pytest, LaTeX-style maths and TikZ | Across the projects |

## Currently exploring

Instrumentation, calibration, signal analysis and control-system simulation.

**Planned:** NanoScope, an oscilloscope and function generator built on an Arduino Nano. There is no repository yet.

---

<sub>Questions or corrections are welcome as an issue on the relevant repository.</sub>
