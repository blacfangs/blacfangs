<picture>
<source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/blacfangs/blacfangs/HEAD/assets/hero/hero-narrow.svg">
<img src="https://raw.githubusercontent.com/blacfangs/blacfangs/HEAD/assets/hero/hero-wide.svg" width="100%" alt="iann: electrical and electronics engineering undergraduate in Kenya">
</picture>

I work where hardware meets software: what happens between the BIOS and a kernel, how a protocol survives a fragmented TCP stream, why a real op amp departs from the ideal one. This is my engineering lab notebook in public, and each project states what has been verified and what hasn’t.

<p align="center"><a href="#project-ecosystem">Ecosystem</a> &nbsp;|&nbsp; <a href="#software-and-play">Software and play</a> &nbsp;|&nbsp; <a href="#signals-systems-and-silicon">Signals and systems</a> &nbsp;|&nbsp; <a href="#mechanical-and-thermal-design">Mechanical</a> &nbsp;|&nbsp; <a href="#engineering-toolkit">Toolkit</a></p>

<a name="project-ecosystem"></a>
<h2><picture>
<source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/blacfangs/blacfangs/HEAD/assets/sections/sec-map-narrow.svg">
<img src="https://raw.githubusercontent.com/blacfangs/blacfangs/HEAD/assets/sections/sec-map-wide.svg" width="100%" alt="Project ecosystem">
</picture></h2>

<picture>
<source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/blacfangs/blacfangs/HEAD/assets/sections/system-narrow.svg">
<img src="https://raw.githubusercontent.com/blacfangs/blacfangs/HEAD/assets/sections/system-wide.svg" width="100%" alt="Map of eight projects">
</picture>

<a name="software-and-play"></a>
<h2><picture>
<source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/blacfangs/blacfangs/HEAD/assets/sections/sec-arcade-narrow.svg">
<img src="https://raw.githubusercontent.com/blacfangs/blacfangs/HEAD/assets/sections/sec-arcade-wide.svg" width="100%" alt="Software and play">
</picture></h2>

<a href="https://github.com/blacfangs/Casino">
<picture>
<source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/blacfangs/blacfangs/HEAD/assets/projects/casino-narrow.svg">
<img src="https://raw.githubusercontent.com/blacfangs/blacfangs/HEAD/assets/projects/casino-wide.svg" width="100%" alt="Midnight Ace: a single-player terminal casino with eight games in C++20. Virtual credits only.">
</picture>
</a>

<p><a href="https://github.com/blacfangs/Casino"><b>Midnight Ace repository</b></a> &nbsp;|&nbsp; <a href="https://github.com/blacfangs/Casino#game-catalogue"><b>Game catalogue</b></a> &nbsp;|&nbsp; <a href="https://github.com/blacfangs/Casino#rendering-engine"><b>Rendering engine</b></a></p>

<details>
<summary>Engineering notes</summary>

- Where the game allows, a round is settled before its animation starts.
- Money is held as integer hundredths of a credit; no floating point touches the balance.
- A renderer of about 210 lines projects, clips and depth-tests geometry into ASCII.

</details>
<br>

<a href="https://github.com/blacfangs/paralax-chess">
<picture>
<source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/blacfangs/blacfangs/HEAD/assets/projects/chess-narrow.svg">
<img src="https://raw.githubusercontent.com/blacfangs/blacfangs/HEAD/assets/projects/chess-wide.svg" width="100%" alt="Parallax Chess: Chess with a perspective ASCII board in an ordinary 80x24 terminal: two players, or one against Stockfish. v0.1.0, unreleased. LAN play is planned.">
</picture>
</a>

<p><a href="https://github.com/blacfangs/paralax-chess"><b>Parallax Chess repository</b></a> &nbsp;|&nbsp; <a href="https://github.com/blacfangs/paralax-chess/blob/HEAD/docs/screen-80x24.txt"><b>80x24 screen</b></a> &nbsp;|&nbsp; <a href="https://github.com/blacfangs/paralax-chess/blob/HEAD/CHANGELOG.md"><b>Changelog</b></a></p>

<details>
<summary>Engineering notes</summary>

- Tile width grows toward the viewer, and each text row maps back to ranks and files.
- The application layer has no terminal dependency, so whole games can be tested by feeding it keys.

</details>
<br>

<a href="https://github.com/blacfangs/ReverseOCR">
<picture>
<source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/blacfangs/blacfangs/HEAD/assets/projects/handwriting-narrow.svg">
<img src="https://raw.githubusercontent.com/blacfangs/blacfangs/HEAD/assets/projects/handwriting-wide.svg" width="100%" alt="Handwriting Synthesis: OCR in reverse: type text and get a handwritten-style page, reusing letter shapes from your own scanned sample. Prototype. Tested on synthetic samples only.">
</picture>
</a>

<p><a href="https://github.com/blacfangs/ReverseOCR"><b>Handwriting Synthesis repository</b></a></p>

<details>
<summary>Engineering notes</summary>

- This is classical image processing. The optional neural mode has never been run with its weights.
- Tested on font-rendered samples, not real handwriting.

</details>
<br>

<a name="signals-systems-and-silicon"></a>
<h2><picture>
<source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/blacfangs/blacfangs/HEAD/assets/sections/sec-signals-narrow.svg">
<img src="https://raw.githubusercontent.com/blacfangs/blacfangs/HEAD/assets/sections/sec-signals-wide.svg" width="100%" alt="Signals, systems and silicon">
</picture></h2>

<a href="https://github.com/blacfangs/loopforge">
<picture>
<source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/blacfangs/blacfangs/HEAD/assets/projects/loopforge-narrow.svg">
<img src="https://raw.githubusercontent.com/blacfangs/blacfangs/HEAD/assets/projects/loopforge-wide.svg" width="100%" alt="LoopForge: Model a plant, close the loop and compare what each controller does to it. A desktop application for analysis, simulation and PID tuning. v0.2.0. SISO, continuous time only.">
</picture>
</a>

<p><a href="https://github.com/blacfangs/loopforge"><b>LoopForge repository</b></a> &nbsp;|&nbsp; <a href="https://github.com/blacfangs/loopforge/blob/HEAD/docs/maths.md"><b>Method and conventions</b></a> &nbsp;|&nbsp; <a href="https://github.com/blacfangs/loopforge/blob/HEAD/CHANGELOG.md"><b>Changelog</b></a></p>

<details>
<summary>Engineering notes</summary>

- For the third-order lag 1/(s+1)³ the ultimate gain is 8. Auto-tuned PID gives a 0.85 s rise, 41.6 % overshoot and 9.28 s settling: a starting point, not a finished tune.
- Only the GUI imports Qt, so the numerics are tested on their own.

</details>
<br>

<a href="https://github.com/blacfangs/baremetal-snake">
<picture>
<source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/blacfangs/blacfangs/HEAD/assets/projects/baresnake-narrow.svg">
<img src="https://raw.githubusercontent.com/blacfangs/blacfangs/HEAD/assets/projects/baresnake-wide.svg" width="100%" alt="BareSnake OS: A two-stage BIOS bootloader and a freestanding C++17 kernel whose one job is to run Snake. No GRUB, no host OS. Host tests pass. Not yet booted.">
</picture>
</a>

<p><a href="https://github.com/blacfangs/baremetal-snake"><b>BareSnake OS repository</b></a> &nbsp;|&nbsp; <a href="https://github.com/blacfangs/baremetal-snake/blob/HEAD/docs/boot-process.md"><b>Boot process</b></a> &nbsp;|&nbsp; <a href="https://github.com/blacfangs/baremetal-snake/blob/HEAD/docs/memory-layout.md"><b>Memory layout</b></a> &nbsp;|&nbsp; <a href="https://github.com/blacfangs/baremetal-snake/blob/HEAD/docs/architecture.md"><b>Architecture</b></a></p>

<details>
<summary>Engineering notes</summary>

- Stage 1 sits at <code>0x7C00</code> and loads stage 2, which enters 32-bit protected mode.
- The linker rejects a kernel whose <code>.bss</code> would crowd the stack. The image has not yet been assembled with NASM, built with i686-elf GCC or booted.

</details>
<br>

<a href="https://github.com/blacfangs/Communication-with-sockets">
<picture>
<source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/blacfangs/blacfangs/HEAD/assets/projects/sockets-narrow.svg">
<img src="https://raw.githubusercontent.com/blacfangs/blacfangs/HEAD/assets/projects/sockets-wide.svg" width="100%" alt="Sockets App: Multi-client messaging and file transfer over TLS, built on a small binary protocol with its own written specification. Linux only. No end-to-end encryption.">
</picture>
</a>

<p><a href="https://github.com/blacfangs/Communication-with-sockets"><b>Sockets App repository</b></a> &nbsp;|&nbsp; <a href="https://github.com/blacfangs/Communication-with-sockets/blob/HEAD/docs/PROTOCOL.md"><b>Protocol specification</b></a></p>

<details>
<summary>Engineering notes</summary>

- TCP has no message boundaries, so receivers buffer until a whole <code>24 + n</code> byte frame arrives.
- Received files are renamed into place only after size and SHA-256 match.

</details>
<br>

<a name="mechanical-and-thermal-design"></a>
<h2><picture>
<source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/blacfangs/blacfangs/HEAD/assets/sections/sec-mech-narrow.svg">
<img src="https://raw.githubusercontent.com/blacfangs/blacfangs/HEAD/assets/sections/sec-mech-wide.svg" width="100%" alt="Mechanical and thermal design">
</picture></h2>

<a href="https://github.com/blacfangs/TO220_Heatsink">
<picture>
<source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/blacfangs/blacfangs/HEAD/assets/projects/heatsink-narrow.svg">
<img src="https://raw.githubusercontent.com/blacfangs/blacfangs/HEAD/assets/projects/heatsink-wide.svg" width="100%" alt="TO-220 Heatsink: A compact extruded aluminium heatsink, taken from requirement to CAD model, drawing, estimate and process choice. Design exercise. Not manufactured or tested.">
</picture>
</a>

<p><a href="https://github.com/blacfangs/TO220_Heatsink"><b>TO-220 Heatsink repository</b></a> &nbsp;|&nbsp; <a href="https://github.com/blacfangs/TO220_Heatsink/blob/HEAD/drawings/TO220_Heatsink_Drawing.pdf"><b>A3 drawing</b></a> &nbsp;|&nbsp; <a href="https://github.com/blacfangs/TO220_Heatsink/blob/HEAD/calculations/Thermal_Design_Note.pdf"><b>Thermal note</b></a> &nbsp;|&nbsp; <a href="https://github.com/blacfangs/TO220_Heatsink/blob/HEAD/docs/Manufacturing_Notes.md"><b>Manufacturing notes</b></a></p>

<details>
<summary>Engineering notes</summary>

- 19.05 × 19.05 × 9.65 mm envelope, 2.5 mm base, four fins, about 4.2 g calculated.
- About 3.6 mm of the TO-220 body overhangs with the central hole.

</details>
<br>

<a href="https://github.com/blacfangs/NEMA17_Mounting_Bracket">
<picture>
<source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/blacfangs/blacfangs/HEAD/assets/projects/nema17-narrow.svg">
<img src="https://raw.githubusercontent.com/blacfangs/blacfangs/HEAD/assets/projects/nema17-wide.svg" width="100%" alt="NEMA 17 Bracket: A gusseted, parametric motor mounting bracket, worked from a datasheet to a documented mechanical interface. Preliminary. Not manufactured or load tested.">
</picture>
</a>

<p><a href="https://github.com/blacfangs/NEMA17_Mounting_Bracket"><b>NEMA 17 Bracket repository</b></a> &nbsp;|&nbsp; <a href="https://github.com/blacfangs/NEMA17_Mounting_Bracket/blob/HEAD/drawings/NEMA17_Mounting_Bracket_Drawing.pdf"><b>Drawing</b></a> &nbsp;|&nbsp; <a href="https://github.com/blacfangs/NEMA17_Mounting_Bracket/blob/HEAD/calculations/Design_Calculations.pdf"><b>Calculations</b></a> &nbsp;|&nbsp; <a href="https://github.com/blacfangs/NEMA17_Mounting_Bracket/blob/HEAD/docs/Manufacturing_Notes.md"><b>Manufacturing notes</b></a></p>

<details>
<summary>Engineering notes</summary>

- At a load factor of 2, the 2 mm mesh gives about 0.022 mm displacement and 30 MPa away from the supports.
- Peak stress at the idealised clamps depends on the mesh. These results are not physical validation.

</details>
<br>

<a name="on-the-bench"></a>
<h2><picture>
<source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/blacfangs/blacfangs/HEAD/assets/sections/sec-bench-narrow.svg">
<img src="https://raw.githubusercontent.com/blacfangs/blacfangs/HEAD/assets/sections/sec-bench-wide.svg" width="100%" alt="On the bench">
</picture></h2>

<picture>
<source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/blacfangs/blacfangs/HEAD/assets/projects/nanoscope-narrow.svg">
<img src="https://raw.githubusercontent.com/blacfangs/blacfangs/HEAD/assets/projects/nanoscope-wide.svg" width="100%" alt="NanoScope, planned: Arduino Nano oscilloscope and function generator">
</picture>

<a name="engineering-toolkit"></a>
<h2><picture>
<source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/blacfangs/blacfangs/HEAD/assets/sections/sec-toolkit-narrow.svg">
<img src="https://raw.githubusercontent.com/blacfangs/blacfangs/HEAD/assets/sections/sec-toolkit-wide.svg" width="100%" alt="Engineering toolkit">
</picture></h2>

<picture>
<source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/blacfangs/blacfangs/HEAD/assets/sections/toolkit-narrow.svg">
<img src="https://raw.githubusercontent.com/blacfangs/blacfangs/HEAD/assets/sections/toolkit-wide.svg" width="100%" alt="Engineering toolkit modules">
</picture>

<details>
<summary>Toolkit by project</summary>

| Domain | Working with | Seen in |
|:--|:--|:--|
| **Embedded and low-level** | Freestanding C++17, x86 assembly, linker scripts, port and memory-mapped I/O | BareSnake OS |
| **Systems and networking** | C11, C++20, POSIX sockets, `poll`, TLS with OpenSSL, binary protocols | Sockets App, Parallax Chess |
| **Signals and control** | State space, PID tuning, numerical simulation with NumPy and SciPy | LoopForge |
| **Mechanical and thermal** | FreeCAD, parametric modelling, drawings, CalculiX FEA, convection estimates | Heatsink, NEMA 17 bracket |
| **Computation and imaging** | Python, OpenCV, segmentation, geometric warping | Handwriting Synthesis |
| **Terminal graphics** | C++20, software 3D rasteriser, POSIX raw mode, ANSI output | Midnight Ace |
| **Build and verification** | CMake, Make, pytest, CTest, host simulation, perft | Across the projects |

</details>

**Currently exploring:** instrumentation, calibration, signal analysis and control-system simulation.

---

<sub>Questions or corrections are welcome as an issue on the relevant repository.</sub>
