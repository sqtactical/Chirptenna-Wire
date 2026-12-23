<p align="center"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="img/logo-wire-oscuro.png">
  <img src="img/logo-wire.png" alt="Chirptenna Wire" width="560">
</picture></p>

<h1 align="center">Build plans for your antenna</h1>

<p align="center">Pick a wire, rod or coax antenna and enter your frequency.<br>You get the plan as a PDF: dimensions, cut list and full-size templates.</p>

<p align="center">
<a href="https://sqtactical.github.io/Chirptenna-Wire/"><img src="https://img.shields.io/badge/%F0%9F%8C%90_Try_it-in_the_browser-1565c0?style=for-the-badge" alt="Try it in the browser"></a>
<a href="#installation-on-the-pc"><img src="https://img.shields.io/badge/%F0%9F%92%BB_Download-for_Windows-c8892b?style=for-the-badge" alt="Download for Windows"></a>
<a href="docs/ejemplos/"><img src="https://img.shields.io/badge/%F0%9F%93%90_See-example_plans-2f6b3a?style=for-the-badge" alt="See example plans"></a>
</p>

<p align="center">
<a href="https://github.com/sqtactical/Chirptenna-Wire/actions/workflows/pruebas.yml"><img src="https://github.com/sqtactical/Chirptenna-Wire/actions/workflows/pruebas.yml/badge.svg" alt="Tests"></a>
<a href="https://github.com/sqtactical/Chirptenna-Wire/releases"><img src="https://img.shields.io/github/v/release/sqtactical/Chirptenna-Wire?include_prereleases&label=version" alt="version"></a>
<a href="LICENSE"><img src="https://img.shields.io/badge/licence-AGPL--3.0-blue" alt="AGPL-3.0"></a>
</p>

<p align="center"><a href="README.md">Castellano</a> · <b>English</b></p>

<p align="center"><a href="docs/capturas/en/planos.png"><img src="docs/capturas/en/planos.png" alt="Three plan sheets: a 5-element Yagi, a Koch J-pole and its full-size bending template" width="900"></a><br><sub>Real sheets: a <a href="docs/ejemplos/yagi5_145.pdf">5-element Yagi</a> and a <a href="docs/ejemplos/jpole_koch_434.pdf">Koch J-pole</a> with its bending template (PDFs in Spanish).</sub></p>

> [!WARNING]
> **Alpha version: no antenna has been built or measured yet.** The dimensions come from simulations (NEC2). Cut with some excess, measure and trim.
> If you build one, [tell us what you measured](https://github.com/sqtactical/Chirptenna-Wire/issues).

## What each plan contains

| 📐 Dimensions | ✂️ Cut list | 📄 1:1 templates | 📈 Simulated SWR |
|---|---|---|---|
| Every measurement, in mm or inches | Every piece, with excess for trimming | Lay the wire on the paper, A4 or A3 | What you should see when you measure it |

**Print at 100 % ("actual size")** and check the 80 mm ruler before using the 1:1 details.

## Web or PC: choose how to use it

<table>
<tr>
<td width="50%" valign="top"><a href="docs/capturas/en/web_galeria.png"><img src="docs/capturas/en/web_galeria.png" alt="🌐 In the browser" width="100%"></a><br><b>🌐 In the browser</b><br>Nothing to install. Uses the starting dimensions, untuned.</td>
<td width="50%" valign="top"><a href="docs/capturas/en/pc_simulacion.png"><img src="docs/capturas/en/pc_simulacion.png" alt="💻 On the PC" width="100%"></a><br><b>💻 On the PC</b><br>It also simulates with NEC2 and tunes the dimensions to your frequency.</td>
</tr>
</table>

| | 🌐 Web | 💻 PC (Windows) |
|---|:---:|:---:|
| Plan as PDF and SVG, `.nec` model | ✅ | ✅ |
| Recommender: which antenna to build for a gain and a size | ✅ | ✅ |
| Spanish, English, French and German | ✅ | ✅ |
| Simulate with NEC2 and tune the dimensions | — | ✅ |
| Radiation pattern and simulated S11 (`.s1p`) | — | ✅ |
| Compare your measurement with the simulation | — | ✅ |
| Installation | None | `instalar.bat` |

A design tuned on the PC is saved as `diseno.json` and opens on the web with the same plan.

## Antenna types

There are 48 types, from 2200 m to 2.4 GHz. All are simulated and none has been measured. These are some of them:

<table>
<tr>
<td align="center" width="25%"><img src="docs/miniaturas/dipolo.svg" alt="" width="120" height="60"><br>Dipole</td>
<td align="center" width="25%"><img src="docs/miniaturas/jpole.svg" alt="" width="120" height="60"><br>J-pole</td>
<td align="center" width="25%"><img src="docs/miniaturas/yagi.svg" alt="" width="120" height="60"><br>Yagi</td>
<td align="center" width="25%"><img src="docs/miniaturas/moxon.svg" alt="" width="120" height="60"><br>Moxon</td>
</tr>
<tr>
<td align="center" width="25%"><img src="docs/miniaturas/jpole_koch.svg" alt="" width="120" height="60"><br>Koch J-pole</td>
<td align="center" width="25%"><img src="docs/miniaturas/cantenna.svg" alt="" width="120" height="60"><br>Cantenna</td>
<td align="center" width="25%"><img src="docs/miniaturas/discone.svg" alt="" width="120" height="60"><br>Discone</td>
<td align="center" width="25%"><img src="docs/miniaturas/coco.svg" alt="" width="120" height="60"><br>Coax CoCo</td>
</tr>
<tr>
<td align="center" width="25%"><img src="docs/miniaturas/efhw.svg" alt="" width="120" height="60"><br>EFHW</td>
<td align="center" width="25%"><img src="docs/miniaturas/abanico.svg" alt="" width="120" height="60"><br>Multiband fan</td>
<td align="center" width="25%"><img src="docs/miniaturas/qfh.svg" alt="" width="120" height="60"><br>QFH</td>
<td align="center" width="25%"><img src="docs/miniaturas/l_invertida.svg" alt="" width="120" height="60"><br>Inverted L</td>
</tr>
</table>

<details>
<summary><b>See all the types, their gain and their status</b></summary>

The gain is the simulated maximum, for reference: free space at VHF and UHF, and normal ground at HF. What the plan of each type contains is in
[`docs/TIPOS.md`](docs/TIPOS.md) (Spanish), and the examples are in [`docs/ejemplos/`](docs/ejemplos/).

<!-- tipos:inicio (la escribe herramientas/tabla_tipos.py: no editar a mano) -->

**HF · wires over real ground**

| | Type | Gain | Status |
|:---:|---|---|---|
| <img src="docs/miniaturas/dipolo_hf.svg" alt="" width="72"> | HF dipole | 6.0 dBi | Simulated over real ground, not measured |
| <img src="docs/miniaturas/plegado_hf.svg" alt="" width="72"> | HF folded dipole | 6.0 dBi | Simulated over real ground with an ideal 6:1 transformer, not measured; the 300 Ω line and the real balun change the SWR |
| <img src="docs/miniaturas/vinv_hf.svg" alt="" width="72"> | HF inverted V | 5.2 dBi | Simulated over real ground, not measured |
| <img src="docs/miniaturas/abanico.svg" alt="" width="72"> | Multiband fan dipole | — | Simulated over real ground, not measured; the wires couple: it has to be adjusted on the antenna |
| <img src="docs/miniaturas/trampas.svg" alt="" width="72"> | Two-band dipole with traps | 6.4 dBi | Simulated over real ground with ideal traps (Q = 100), not measured; the real trap has to be adjusted |
| <img src="docs/miniaturas/g5rv.svg" alt="" width="72"> | G5RV with ladder line | 5.9 dBi | Simulated over real ground, not measured; the line is ideal and lossless |
| <img src="docs/miniaturas/efhw.svg" alt="" width="72"> | HF EFHW with transformer | 6.0 dBi | Simulated over real ground with an ideal transformer, not measured; the real transformer has to be adjusted |
| <img src="docs/miniaturas/windom.svg" alt="" width="72"> | HF Windom / OCFD | 6.0 dBi | Simulated over real ground with an ideal 4:1 transformer, not measured; the real transformer needs tuning |
| <img src="docs/miniaturas/dipolo_cargado.svg" alt="" width="72"> | Dipole with loading coils | 5.1 dBi | Simulated over real ground with Q 200 coils, not measured; the real coil needs tuning |
| <img src="docs/miniaturas/vinv_cargada.svg" alt="" width="72"> | Inverted V with loading coils | 1.3 dBi | Simulated over real ground with Q 200 coils, not measured; the real coil needs tuning |
| <img src="docs/miniaturas/efhw_trampa.svg" alt="" width="72"> | Two-band EFHW with trap | 5.7 dBi | Simulated over real ground with an ideal transformer and trap (Q = 100), not measured; the real trap and transformer need tuning |
| <img src="docs/miniaturas/loop_hf.svg" alt="" width="72"> | HF full-wave loop | 6.7 dBi | Simulated over real ground with an ideal 2:1 balun, not measured; the ground and supports change the impedance |
| <img src="docs/miniaturas/delta_hf.svg" alt="" width="72"> | HF delta loop | 1.1 dBi | Simulated over real ground with an ideal 2:1 balun, not measured; the ground and supports change the impedance |
| <img src="docs/miniaturas/yagi_hf.svg" alt="" width="72"> | HF Yagi of 2 or 3 elements | 11.9 dBi | Simulated over real ground with a plain dipole as driven element (no hairpin or gamma), not measured; the boom and mast are not in the model |
| <img src="docs/miniaturas/romboidal.svg" alt="" width="72"> | Terminated HF rhombic | 14.0 dBi | Simulated over real ground with an ideal 16:1 transformer, not measured; the ground and supports change the pattern |
| <img src="docs/miniaturas/vertical_hf.svg" alt="" width="72"> | HF vertical with radials | 0.0 dBi | Simulated over real ground, not measured; your real radials and your soil change the impedance |

**VHF and UHF · wire and rod**

| | Type | Gain | Status |
|:---:|---|---|---|
| <img src="docs/miniaturas/dipolo.svg" alt="" width="72"> | Half-wave dipole | 2.1 dBi | Simulated (checked against theory), not measured |
| <img src="docs/miniaturas/jpole.svg" alt="" width="72"> | J-pole | 2.4 dBi | Simulated, not measured |
| <img src="docs/miniaturas/jpole_koch.svg" alt="" width="72"> | Koch J-pole | 2.1 dBi | Simulated, not measured (the straight J-pole is not measured either) |
| <img src="docs/miniaturas/slim_jim.svg" alt="" width="72"> | Slim Jim | 2.7 dBi | Simulated (in free space, without mast or feed cable), not measured or validated against a published case |
| <img src="docs/miniaturas/gp.svg" alt="" width="72"> | Ground plane | 2.2 dBi | Simulated (in free space), not measured |
| <img src="docs/miniaturas/colineal.svg" alt="" width="72"> | Collinear with phasing coils | 3.3–6.7 dBi | Simulated (free space, ideal coils), not measured; the real coil has to be tuned |
| <img src="docs/miniaturas/colineal_bibanda.svg" alt="" width="72"> | Dual-band collinear (2 m and 70 cm) | 2.2–4.7 dBi | Simulated (free space, ideal components), not measured; the real L-C links have to be tuned |
| <img src="docs/miniaturas/vinv.svg" alt="" width="72"> | Inverted-V dipole | 1.9 dBi | Simulated (in free space), not measured |
| <img src="docs/miniaturas/yagi.svg" alt="" width="72"> | N-element Yagi | 8.7–13.6 dBi | Simulated, neither measured nor validated against a published case |
| <img src="docs/miniaturas/yagi_bibanda.svg" alt="" width="72"> | Dual-band Yagi (2 m and 70 cm) | 6.2–6.3 dBi | Simulated (in free space), not measured or validated against a published case; the two dipoles couple: tune on the antenna |
| <img src="docs/miniaturas/moxon.svg" alt="" width="72"> | Rectangular Moxon | 6.6 dBi | Simulated (in free space), not measured or validated against a published case |
| <img src="docs/miniaturas/quad.svg" alt="" width="72"> | 2-element cubical quad | 8.4 dBi | Simulated (in free space), not measured or validated against a published case |
| <img src="docs/miniaturas/apilados.svg" alt="" width="72"> | Four stacked dipoles in phase | 9.6 dBi | Simulated (in free space, ideal lossless lines), not measured or validated against a published case |
| <img src="docs/miniaturas/delta.svg" alt="" width="72"> | Delta loop | 4.1 dBi | Simulated (in free space), not measured or validated against a published case |
| <img src="docs/miniaturas/halo.svg" alt="" width="72"> | Halo | 1.2 dBi | Simulated (in free space, ideal transformer), not measured or validated against a published case |
| <img src="docs/miniaturas/yagi_apilada.svg" alt="" width="72"> | Two stacked 5-element Yagis | 12.2 dBi | Simulated (in free space, ideal lossless lines), not measured or validated against a published case |
| <img src="docs/miniaturas/torniquete.svg" alt="" width="72"> | X turnstile (crossed dipoles) | 2.1 dBi | Simulated (free space, axial ratio calculated), not measured |
| <img src="docs/miniaturas/batwing.svg" alt="" width="72"> | Batwing (winged dipole) | 4.4 dBi | Simulated, neither measured nor validated against a published case |
| <img src="docs/miniaturas/helice.svg" alt="" width="72"> | Axial helix | 9.0 dBi | Simulated (in free space, mesh ground plane, ideal λ/4 matching section), not measured or validated against a published case |
| <img src="docs/miniaturas/qfh.svg" alt="" width="72"> | Quadrifilar helix (QFH) | 4.1 dBi | Simulated (free space, ideal λ/4 phasing line), not measured or checked against a published case; the real helix is tuned with the axial ratio |

**MF, LF and 160 m · verticals and reception**

| | Type | Gain | Status |
|:---:|---|---|---|
| <img src="docs/miniaturas/l_invertida.svg" alt="" width="72"> | Inverted L | 1.0 dBi | Simulated over real ground with laid radials, not measured; NEC2 ground losses are optimistic |
| <img src="docs/miniaturas/vertical_t.svg" alt="" width="72"> | T vertical | −2.4 dBi | Simulated over real ground with laid radials and a Q 200 coil, not measured; ground losses at LF come out optimistic |
| <img src="docs/miniaturas/vertical_top_hat.svg" alt="" width="72"> | Vertical with hat (top hat) | −0.2 dBi | Simulated over real ground with laid radials and a Q 200 coil, not measured; ground losses at LF come out optimistic |
| <img src="docs/miniaturas/vertical_acortada.svg" alt="" width="72"> | Shortened vertical with coil | −1.0 dBi | Simulated over real ground with laid radials and a Q 200 coil, not measured; ground losses at LF come out optimistic |
| <img src="docs/miniaturas/beverage.svg" alt="" width="72"> | Beverage (reception) | −11.5 dBi | Simulated over real ground, receive-only, not measured; the real termination and your ground change the pattern |
| <img src="docs/miniaturas/bucle_magnetico.svg" alt="" width="72"> | Small magnetic loop | −14.3 dBi | Simulated over real ground (the coupling loop is not in the model), not measured; the capacitor and its losses rule |
| <img src="docs/miniaturas/bucle_cuadro.svg" alt="" width="72"> | Receiving frame loop | −30.9 dBi | Simulated over real ground, receive-only, not measured; the capacitor, its Q and the capacitance between turns change the tuning |

**Coax antennas**

| | Type | Gain | Status |
|:---:|---|---|---|
| <img src="docs/miniaturas/manga.svg" alt="" width="72"> | Coaxial sleeve dipole | 1.8 dBi | Simulated (narrow-band model), not measured |
| <img src="docs/miniaturas/coco.svg" alt="" width="72"> | Coaxial CoCo collinear | 6.2 dBi | Simulated, not validated against a published case nor measured |

**Wideband**

| | Type | Gain | Status |
|:---:|---|---|---|
| <img src="docs/miniaturas/discone.svg" alt="" width="72"> | Discone | 1.4 dBi | Simulated, neither measured nor validated against a published case |
| <img src="docs/miniaturas/biconica.svg" alt="" width="72"> | Biconical | 2.9 dBi | Simulated, neither measured nor validated against a published case |

**Can antennas · high UHF**

| | Type | Gain | Status |
|:---:|---|---|---|
| <img src="docs/miniaturas/cantenna.svg" alt="" width="72"> | Cantenna (can antenna) | 6.9 dBi | Simulated with the can as a wire mesh (gain and impedance change ~0.5 dB and ~10 Ω with the mesh), not measured or validated against a published case; the real diameter of your can rules |

<!-- tipos:fin -->

</details>

## Build it and measure it

1. Design and simulate the antenna in Chirptenna Wire.
2. Download the simulated S11 (`.s1p`).
3. Build it and measure it with [Chirptenna VNA](https://sqtactical.github.io/Chirptenna-VNA/), using that file as the reference.
4. The VNA app itself tells you how much to lengthen or cut.

A design only becomes **"Measured"** if the measurement is within 2 % of the simulation.

<details>
<summary><b>Which file goes from one program to the other</b></summary>

Simulated and measured data travel as ordinary files; nothing to configure.

| What | From → to | How |
|---|---|---|
| **Simulated S11** (`.s1p`, 50 Ω) | Wire → VNA | In Wire: `python -m wire s1p <type> <MHz> --salida sim.s1p`, or the **Download simulated S11** button in the Simulation tab. In Chirptenna VNA (Advanced mode): **Compare with a Touchstone file** → pick the `.s1p`, measure your antenna, and the simulation shows in grey with the resonance offset |
| **Measurement** (`.s1p`) | VNA → Wire | In Chirptenna VNA (Advanced mode): **Touchstone (.s1p)**. In Wire, **Medir** tab → **Abrir .s1p medido**: it compares against the simulation and the design becomes "Measured" only if the deviation is ≤ 2 % |
| **Cable VF** (`cable_*.json`) | VNA → Wire | In Chirptenna VNA: **Coax and stubs** → **Download the VF for Chirptenna Wire**. In Wire: **Abrir cable medido** (Design tab, coax antennas) or `--cable-medido cable.json`; simulate again so the lengths follow |
| **The whole design** (`diseno.json`) | Wire ↔ Wire (desktop and web) | Saved with `--guardar` or in the Plan tab; opens in the desktop app or the web lite and gives the same drawing |

Suggested workflow: design and simulate in Wire, download the simulated `.s1p`, build the antenna and measure it in Chirptenna VNA with
that `.s1p` loaded as a reference, bring your measured `.s1p` back to Wire, and if it resonates lower or higher than simulated, the VNA
tells you how much to lengthen or shorten. The simulated `.s1p` is free space (or the design's ground), **with no cable, mast or
surroundings**: it is a reference, not a measurement.

</details>

## Installation on the PC

Download or clone the repository and run `instalar.bat`. It creates the environment outside OneDrive, installs the packages and leaves an `iniciar.bat`.
You need Python 3.11 or later.

<details>
<summary><b>Install it by hand</b></summary>

```powershell
py -3.14 -m venv $env:LOCALAPPDATA\chirptenna-wire\venv
& $env:LOCALAPPDATA\chirptenna-wire\venv\Scripts\python.exe -m pip install nicegui PyNEC numpy fpdf2 pytest
& $env:LOCALAPPDATA\chirptenna-wire\venv\Scripts\python.exe -m pytest
& $env:LOCALAPPDATA\chirptenna-wire\venv\Scripts\python.exe gui/app.py
```

The interface opens at <http://127.0.0.1:8090>, on your computer only. Without PyNEC, plans come out with the starting dimensions and the status
"Unvalidated". `CHIRPTENNA_VNA_URL` changes the address of Chirptenna VNA.

</details>

<details>
<summary><b>Command line</b></summary>

```powershell
python -m wire plano jpole 145 --diametro 2 --salida jpole_145.pdf --guardar jpole_145.json
python -m wire plano --desde jpole_145.json --salida jpole_145.svg
python -m wire nec jpole 145 --diametro 2 --salida jpole_145.nec
python -m wire s1p jpole 145 --diametro 2 --salida jpole_145_simulado.s1p
python -m wire recomendar 145 --ganancia 8 --tamano 2
```

`recomendar` ranks the types that meet a minimum gain (dBi) and a maximum size (m) at that frequency.

</details>

<details>
<summary><b>For developers: modules, validation and web</b></summary>

- `wire/modelo.py`, `generadores.py`, `nec.py`, `diseno.py` and `planos/`: **pure Python**, the same on the desktop and in the web lite (Pyodide).
- `wire/motor.py` and `ajuste.py`: desktop only, with [PyNEC](https://pypi.org/project/PyNEC/). They tune the dimensions to the SWR minimum.
- `wire/planos/`: vector description of the sheets in real mm → SVG (preview) and PDF with [fpdf2](https://py-pdf.github.io/fpdf2/).

Validation (NEC2, free space, 2 mm wire):

| | Resonance or SWR minimum | Z | S11 at f | Gain |
|---|---|---|---|---|
| Thin-wire λ/2 dipole (radius 0.001 λ) | length 0.474 λ | 71.8 Ω | — | 2.14 dBi |
| J-pole 145 MHz | 145.00 MHz | 50.0 + j0.0 Ω | < −40 dB | 2.40 dBi |
| J-pole 435 MHz | 435.00 MHz | 50.0 + j0.0 Ω | < −40 dB | 2.72 dBi |

The J-pole is tuned with ~250 segments at 145 MHz and ~170 at 435 MHz: with fewer, the SWR minimum moves by 0.3 to 0.8 % when subdividing;
with twice as many it moves by less than 0.1 %.

The CI also runs the `.nec` through nec2c on Linux (same impedance as PyNEC to ≤ 0.5 %) and generates a plan inside Pyodide.

The web version locally:

```powershell
python herramientas/construir_web.py
python -m http.server 8096 --directory salidas/web --bind 127.0.0.1
```

It is published by hand with `gh workflow run web.yml --ref main`. The table of types comes from `python herramientas/tabla_tipos.py` and the screenshots
from `python herramientas/capturas.py`. Scope: [`docs/PROPUESTA.md`](docs/PROPUESTA.md); drawing design: [`docs/PLANOS.md`](docs/PLANOS.md) (both in Spanish).

Languages: Spanish is the source text and `python herramientas/i18n.py faltan` lists what is missing. **The translations were made by Claude and should be
reviewed by a native speaker.**

</details>

## The Chirptenna family

- **[Chirptenna](https://github.com/sqtactical/chirptenna)**: design printed antennas for your PCB.
- **Chirptenna Wire**: build plans for wire, rod and coax antennas. You are here.
- **[Chirptenna VNA](https://github.com/sqtactical/Chirptenna-VNA)**: measure any of them with a NanoVNA.

## Licence

Code under [AGPL-3.0](LICENSE). The designs and plans published by the author, under CC BY-NC 4.0 ([LICENSE-DISENOS.md](LICENSE-DISENOS.md)).
