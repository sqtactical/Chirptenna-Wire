<p align="center"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="img/logo-wire-oscuro.png">
  <img src="img/logo-wire.png" alt="Chirptenna Wire" width="560">
</picture></p>

<h1 align="center">Planos para construir tu antena</h1>

<p align="center">Elige una antena de alambre, varilla o coaxial y pon tu frecuencia.<br>Te llevas el plano en PDF: cotas, lista de corte y plantillas a tamaño real.</p>

<p align="center">
<a href="https://sqtactical.github.io/Chirptenna-Wire/"><img src="https://img.shields.io/badge/%F0%9F%8C%90_Pru%C3%A9balo-en_el_navegador-1565c0?style=for-the-badge" alt="Pruébalo en el navegador"></a>
<a href="#instalación-en-el-pc"><img src="https://img.shields.io/badge/%F0%9F%92%BB_Descargar-para_Windows-c8892b?style=for-the-badge" alt="Descargar para Windows"></a>
<a href="docs/ejemplos/"><img src="https://img.shields.io/badge/%F0%9F%93%90_Ver-planos_de_ejemplo-2f6b3a?style=for-the-badge" alt="Ver planos de ejemplo"></a>
</p>

<p align="center">
<a href="https://github.com/sqtactical/Chirptenna-Wire/actions/workflows/pruebas.yml"><img src="https://github.com/sqtactical/Chirptenna-Wire/actions/workflows/pruebas.yml/badge.svg" alt="Pruebas"></a>
<a href="https://github.com/sqtactical/Chirptenna-Wire/releases"><img src="https://img.shields.io/github/v/release/sqtactical/Chirptenna-Wire?include_prereleases&label=versi%C3%B3n" alt="versión"></a>
<a href="LICENSE"><img src="https://img.shields.io/badge/licencia-AGPL--3.0-blue" alt="AGPL-3.0"></a>
</p>

<p align="center"><b>Castellano</b> · <a href="README.en.md">English</a></p>

<p align="center"><a href="docs/capturas/es/planos.png"><img src="docs/capturas/es/planos.png" alt="Tres hojas de plano: Yagi de 5 elementos, J-pole de Koch y su plantilla de doblado a tamaño real" width="900"></a><br><sub>Hojas reales: una <a href="docs/ejemplos/yagi5_145.pdf">Yagi de 5 elementos</a> y una <a href="docs/ejemplos/jpole_koch_434.pdf">J-pole de Koch</a> con su plantilla de doblado.</sub></p>

> [!WARNING]
> **Versión alpha: ninguna antena se ha construido ni medido todavía.** Las cotas salen de simulaciones (NEC2). Corta con sobrante, mide y ajusta.
> Si construyes una, [cuéntanos la medida](https://github.com/sqtactical/Chirptenna-Wire/issues).

## Qué trae cada plano

| 📐 Cotas | ✂️ Lista de corte | 📄 Plantillas 1:1 | 📈 ROE simulada |
|---|---|---|---|
| Todas las medidas, en mm o pulgadas | Cada pieza, con sobrante para ajustar | Pon el alambre encima del papel, en A4 o A3 | Lo que deberías ver al medirla |

**Imprime al 100 % («tamaño real»)** y comprueba la regla de 80 mm antes de usar los detalles 1:1.

## Web o PC: elige cómo usarlo

<table>
<tr>
<td width="50%" valign="top"><a href="docs/capturas/es/web_galeria.png"><img src="docs/capturas/es/web_galeria.png" alt="🌐 En el navegador" width="100%"></a><br><b>🌐 En el navegador</b><br>Sin instalar nada. Usa las cotas de partida, sin ajustar.</td>
<td width="50%" valign="top"><a href="docs/capturas/es/pc_simulacion.png"><img src="docs/capturas/es/pc_simulacion.png" alt="💻 En el PC" width="100%"></a><br><b>💻 En el PC</b><br>Además simula con NEC2 y ajusta las medidas a tu frecuencia.</td>
</tr>
</table>

| | 🌐 Web | 💻 PC (Windows) |
|---|:---:|:---:|
| Plano en PDF y SVG, modelo `.nec` | ✅ | ✅ |
| Recomendador: qué antena construir según ganancia y tamaño | ✅ | ✅ |
| Castellano, inglés, francés y alemán | ✅ | ✅ |
| Simular con NEC2 y ajustar las medidas | — | ✅ |
| Diagrama de radiación y S11 simulado (`.s1p`) | — | ✅ |
| Comparar tu medida con la simulación | — | ✅ |
| Instalación | Ninguna | `instalar.bat` |

Un diseño ajustado en el PC se guarda en `diseno.json` y se abre en la web con el mismo plano.

## Tipos de antena

Hay 48 tipos, de 2200 m a 2,4 GHz. Todos están simulados y ninguno medido. Estos son algunos:

<table>
<tr>
<td align="center" width="25%"><img src="docs/miniaturas/dipolo.svg" alt="" width="120" height="60"><br>Dipolo</td>
<td align="center" width="25%"><img src="docs/miniaturas/jpole.svg" alt="" width="120" height="60"><br>J-pole</td>
<td align="center" width="25%"><img src="docs/miniaturas/yagi.svg" alt="" width="120" height="60"><br>Yagi</td>
<td align="center" width="25%"><img src="docs/miniaturas/moxon.svg" alt="" width="120" height="60"><br>Moxon</td>
</tr>
<tr>
<td align="center" width="25%"><img src="docs/miniaturas/jpole_koch.svg" alt="" width="120" height="60"><br>J-pole de Koch</td>
<td align="center" width="25%"><img src="docs/miniaturas/cantenna.svg" alt="" width="120" height="60"><br>Cantenna</td>
<td align="center" width="25%"><img src="docs/miniaturas/discone.svg" alt="" width="120" height="60"><br>Discone</td>
<td align="center" width="25%"><img src="docs/miniaturas/coco.svg" alt="" width="120" height="60"><br>CoCo de coaxial</td>
</tr>
<tr>
<td align="center" width="25%"><img src="docs/miniaturas/efhw.svg" alt="" width="120" height="60"><br>EFHW</td>
<td align="center" width="25%"><img src="docs/miniaturas/abanico.svg" alt="" width="120" height="60"><br>Abanico multibanda</td>
<td align="center" width="25%"><img src="docs/miniaturas/qfh.svg" alt="" width="120" height="60"><br>QFH</td>
<td align="center" width="25%"><img src="docs/miniaturas/l_invertida.svg" alt="" width="120" height="60"><br>L invertida</td>
</tr>
</table>

<details>
<summary><b>Ver todos los tipos, su ganancia y su estado</b></summary>

La ganancia es la máxima simulada, de referencia: espacio libre en VHF y UHF, y suelo normal en HF. Lo que trae el plano de cada tipo está en
[`docs/TIPOS.md`](docs/TIPOS.md) y los ejemplos, en [`docs/ejemplos/`](docs/ejemplos/).

<!-- tipos:inicio (la escribe herramientas/tabla_tipos.py: no editar a mano) -->

**HF · hilos sobre suelo real**

| | Tipo | Ganancia | Estado |
|:---:|---|---|---|
| <img src="docs/miniaturas/dipolo_hf.svg" alt="" width="72"> | Dipolo de HF | 6,0 dBi | Simulado sobre suelo real, sin medir |
| <img src="docs/miniaturas/plegado_hf.svg" alt="" width="72"> | Dipolo plegado de HF | 6,0 dBi | Simulado sobre suelo real con transformador 6:1 ideal, sin medir; la línea de 300 Ω y el balun real cambian la ROE |
| <img src="docs/miniaturas/vinv_hf.svg" alt="" width="72"> | V invertida de HF | 5,2 dBi | Simulado sobre suelo real, sin medir |
| <img src="docs/miniaturas/abanico.svg" alt="" width="72"> | Dipolo en abanico multibanda | — | Simulado sobre suelo real, sin medir; los hilos se acoplan: hay que ajustar en la antena |
| <img src="docs/miniaturas/trampas.svg" alt="" width="72"> | Dipolo de dos bandas con trampas | 6,4 dBi | Simulado sobre suelo real con trampas ideales (Q = 100), sin medir; la trampa real hay que ajustarla |
| <img src="docs/miniaturas/g5rv.svg" alt="" width="72"> | G5RV con escalerilla | 5,9 dBi | Simulado sobre suelo real, sin medir; la línea es ideal y sin pérdidas |
| <img src="docs/miniaturas/efhw.svg" alt="" width="72"> | EFHW de HF con transformador | 6,0 dBi | Simulado sobre suelo real con transformador ideal, sin medir; el transformador real hay que ajustarlo |
| <img src="docs/miniaturas/windom.svg" alt="" width="72"> | Windom / OCFD de HF | 6,0 dBi | Simulado sobre suelo real con transformador 4:1 ideal, sin medir; el transformador real hay que ajustarlo |
| <img src="docs/miniaturas/dipolo_cargado.svg" alt="" width="72"> | Dipolo cargado con bobinas | 5,1 dBi | Simulado sobre suelo real con bobinas de Q 200, sin medir; la bobina real hay que ajustarla |
| <img src="docs/miniaturas/vinv_cargada.svg" alt="" width="72"> | V invertida cargada con bobinas | 1,3 dBi | Simulado sobre suelo real con bobinas de Q 200, sin medir; la bobina real hay que ajustarla |
| <img src="docs/miniaturas/efhw_trampa.svg" alt="" width="72"> | EFHW de dos bandas con trampa | 5,7 dBi | Simulado sobre suelo real con transformador y trampa ideales (Q = 100), sin medir; la trampa y el transformador reales hay que ajustarlos |
| <img src="docs/miniaturas/loop_hf.svg" alt="" width="72"> | Lazo de onda completa de HF | 6,7 dBi | Simulado sobre suelo real con balun 2:1 ideal, sin medir; el suelo y los soportes cambian la impedancia |
| <img src="docs/miniaturas/delta_hf.svg" alt="" width="72"> | Delta loop de HF | 1,1 dBi | Simulado sobre suelo real con balun 2:1 ideal, sin medir; el suelo y los soportes cambian la impedancia |
| <img src="docs/miniaturas/yagi_hf.svg" alt="" width="72"> | Yagi de HF de 2 o 3 elementos | 11,9 dBi | Simulado sobre suelo real con un dipolo simple como excitado (sin hairpin ni gamma), sin medir; el boom y el mástil no están en el modelo |
| <img src="docs/miniaturas/romboidal.svg" alt="" width="72"> | Rómbica terminada de HF | 14,0 dBi | Simulado sobre suelo real con transformador 16:1 ideal, sin medir; el suelo y los soportes cambian el diagrama |
| <img src="docs/miniaturas/vertical_hf.svg" alt="" width="72"> | Vertical de HF con radiales | 0,0 dBi | Simulado sobre suelo real, sin medir; los radiales reales y el suelo de tu terreno cambian la impedancia |

**VHF y UHF · alambre y varilla**

| | Tipo | Ganancia | Estado |
|:---:|---|---|---|
| <img src="docs/miniaturas/dipolo.svg" alt="" width="72"> | Dipolo de media onda | 2,1 dBi | Simulado (validado contra la teoría), sin medir |
| <img src="docs/miniaturas/jpole.svg" alt="" width="72"> | J-pole | 2,4 dBi | Simulado, sin medir |
| <img src="docs/miniaturas/jpole_koch.svg" alt="" width="72"> | J-pole de Koch | 2,1 dBi | Simulado, sin medir (la J-pole recta tampoco está medida) |
| <img src="docs/miniaturas/slim_jim.svg" alt="" width="72"> | Slim Jim | 2,7 dBi | Simulado (en espacio libre, sin mástil ni cable de bajada), sin medir ni validar frente a un caso publicado |
| <img src="docs/miniaturas/gp.svg" alt="" width="72"> | Ground plane | 2,2 dBi | Simulado (en espacio libre), sin medir |
| <img src="docs/miniaturas/colineal.svg" alt="" width="72"> | Colineal con bobinas de fase | 3,3–6,7 dBi | Simulado (en espacio libre, bobinas ideales), sin medir; la bobina real hay que ajustarla |
| <img src="docs/miniaturas/colineal_bibanda.svg" alt="" width="72"> | Colineal bibanda (2 m y 70 cm) | 2,2–4,7 dBi | Simulado (en espacio libre, componentes ideales), sin medir; los enlaces L-C reales hay que ajustarlos |
| <img src="docs/miniaturas/vinv.svg" alt="" width="72"> | Dipolo en V invertida | 1,9 dBi | Simulado (en espacio libre), sin medir |
| <img src="docs/miniaturas/yagi.svg" alt="" width="72"> | Yagi de N elementos | 8,7–13,6 dBi | Simulado, sin medir ni validar frente a un caso publicado |
| <img src="docs/miniaturas/yagi_bibanda.svg" alt="" width="72"> | Yagi bibanda (2 m y 70 cm) | 6,2–6,3 dBi | Simulado (en espacio libre), sin medir ni validar frente a un caso publicado; los dos dipolos se acoplan: hay que ajustar en la antena |
| <img src="docs/miniaturas/moxon.svg" alt="" width="72"> | Moxon rectangular | 6,6 dBi | Simulado (en espacio libre), sin medir ni validar frente a un caso publicado |
| <img src="docs/miniaturas/quad.svg" alt="" width="72"> | Quad cúbica de 2 elementos | 8,4 dBi | Simulado (en espacio libre), sin medir ni validar frente a un caso publicado |
| <img src="docs/miniaturas/apilados.svg" alt="" width="72"> | Cuatro dipolos apilados en fase | 9,6 dBi | Simulado (en espacio libre, líneas ideales y sin pérdidas), sin medir ni validar frente a un caso publicado |
| <img src="docs/miniaturas/delta.svg" alt="" width="72"> | Delta loop | 4,1 dBi | Simulado (en espacio libre), sin medir ni validar frente a un caso publicado |
| <img src="docs/miniaturas/halo.svg" alt="" width="72"> | Halo | 1,2 dBi | Simulado (en espacio libre, transformador ideal), sin medir ni validar frente a un caso publicado |
| <img src="docs/miniaturas/yagi_apilada.svg" alt="" width="72"> | Dos Yagis de 5 elementos apiladas | 12,2 dBi | Simulado (en espacio libre, líneas ideales y sin pérdidas), sin medir ni validar frente a un caso publicado |
| <img src="docs/miniaturas/torniquete.svg" alt="" width="72"> | Torniquete en X (dipolos cruzados) | 2,1 dBi | Simulado (en espacio libre, con razón axial calculada), sin medir |
| <img src="docs/miniaturas/batwing.svg" alt="" width="72"> | Batwing (dipolo de alas) | 4,4 dBi | Simulado, sin medir ni validar frente a un caso publicado |
| <img src="docs/miniaturas/helice.svg" alt="" width="72"> | Hélice axial | 9,0 dBi | Simulado (en espacio libre, plano de masa de malla, adaptador de λ/4 ideal), sin medir ni validar frente a un caso publicado |
| <img src="docs/miniaturas/qfh.svg" alt="" width="72"> | Hélice cuadrifilar (QFH) | 4,1 dBi | Simulado (en espacio libre, línea de fase ideal de λ/4), sin medir ni validar frente a un caso publicado; la hélice real se afina con la razón axial |

**MF, LF y 160 m · verticales y recepción**

| | Tipo | Ganancia | Estado |
|:---:|---|---|---|
| <img src="docs/miniaturas/l_invertida.svg" alt="" width="72"> | L invertida | 1,0 dBi | Simulado sobre suelo real con radiales tendidos, sin medir; las pérdidas del suelo de NEC2 son optimistas |
| <img src="docs/miniaturas/vertical_t.svg" alt="" width="72"> | Vertical en T | −2,4 dBi | Simulado sobre suelo real con radiales tendidos y bobina de Q 200, sin medir; las pérdidas del suelo en LF salen optimistas |
| <img src="docs/miniaturas/vertical_top_hat.svg" alt="" width="72"> | Vertical con sombrero (top hat) | −0,2 dBi | Simulado sobre suelo real con radiales tendidos y bobina de Q 200, sin medir; las pérdidas del suelo en LF salen optimistas |
| <img src="docs/miniaturas/vertical_acortada.svg" alt="" width="72"> | Vertical acortada con bobina | −1,0 dBi | Simulado sobre suelo real con radiales tendidos y bobina de Q 200, sin medir; las pérdidas del suelo en LF salen optimistas |
| <img src="docs/miniaturas/beverage.svg" alt="" width="72"> | Beverage (recepción) | −11,5 dBi | Simulado sobre suelo real, de recepción, sin medir; la terminación real y el suelo de tu terreno cambian el diagrama |
| <img src="docs/miniaturas/bucle_magnetico.svg" alt="" width="72"> | Bucle magnético pequeño | −14,3 dBi | Simulado sobre suelo real (el bucle de acoplamiento no está en el modelo), sin medir; el condensador y sus pérdidas mandan |
| <img src="docs/miniaturas/bucle_cuadro.svg" alt="" width="72"> | Bucle de cuadro de recepción | −30,9 dBi | Simulado sobre suelo real, de recepción, sin medir; el condensador, su Q y la capacidad entre vueltas cambian la sintonía |

**Antenas de coaxial**

| | Tipo | Ganancia | Estado |
|:---:|---|---|---|
| <img src="docs/miniaturas/manga.svg" alt="" width="72"> | Dipolo de manga de coaxial | 1,8 dBi | Simulado (modelo de banda estrecha), sin medir |
| <img src="docs/miniaturas/coco.svg" alt="" width="72"> | Colineal CoCo de coaxial | 6,2 dBi | Simulado, sin validar frente a un caso publicado ni medido |

**Banda ancha**

| | Tipo | Ganancia | Estado |
|:---:|---|---|---|
| <img src="docs/miniaturas/discone.svg" alt="" width="72"> | Discone | 1,4 dBi | Simulado, sin medir ni validar frente a un caso publicado |
| <img src="docs/miniaturas/biconica.svg" alt="" width="72"> | Bicónica | 2,9 dBi | Simulado, sin medir ni validar frente a un caso publicado |

**Antenas de lata · UHF alto**

| | Tipo | Ganancia | Estado |
|:---:|---|---|---|
| <img src="docs/miniaturas/cantenna.svg" alt="" width="72"> | Cantenna (antena de lata) | 6,9 dBi | Simulado con la lata como malla de hilos (la ganancia y la impedancia cambian ~0,5 dB y ~10 Ω con la malla), sin medir ni validar frente a un caso publicado; el diámetro real de tu lata manda |

<!-- tipos:fin -->

</details>

## Constrúyela y mídela

1. Diseña y simula la antena en Chirptenna Wire.
2. Descarga el S11 simulado (`.s1p`).
3. Constrúyela y mídela con [Chirptenna VNA](https://sqtactical.github.io/Chirptenna-VNA/), con ese archivo como referencia.
4. El propio VNA te dice cuánto alargar o cortar.

Un diseño solo pasa a **«Medido»** si la medida cae a un 2 % o menos de la simulación.

<details>
<summary><b>Qué archivo va de un programa a otro</b></summary>

Lo simulado y lo medido viajan en archivos normales; no hay que configurar nada.

| Qué | De → a | Cómo |
|---|---|---|
| **S11 simulado** (`.s1p`, 50 Ω) | Wire → VNA | En Wire: `python -m wire s1p <tipo> <MHz> --salida sim.s1p` o el botón **Descargar S11 simulado** de la pestaña Simulación. En Chirptenna VNA (modo Avanzado): **Comparar con un archivo Touchstone** → elige el `.s1p`, mide tu antena y sale la simulada en gris con la desviación de la resonancia |
| **Medida** (`.s1p`) | VNA → Wire | En Chirptenna VNA (modo Avanzado): **Touchstone (.s1p)**. En Wire, pestaña **Medir** → **Abrir .s1p medido**: compara con la simulación y el diseño pasa a «Medido» solo si la desviación es ≤ 2 % |
| **VF del cable** (`cable_*.json`) | VNA → Wire | En Chirptenna VNA: **Coaxial y stubs** → **Descargar el VF para Chirptenna Wire**. En Wire: **Abrir cable medido** (pestaña Diseño, antenas de coaxial) o `--cable-medido cable.json`; vuelve a simular para que cuadren los largos |
| **El diseño entero** (`diseno.json`) | Wire ↔ Wire (escritorio y web) | Se guarda con `--guardar` o en la pestaña Plano; se abre en escritorio o en la web lite y da el mismo plano |

Pasos recomendados: 1) diseña y simula en Wire, 2) baja el `.s1p` simulado, 3) construye la antena y mídela con Chirptenna VNA con ese
`.s1p` cargado como referencia, 4) vuelve a Wire con tu `.s1p` medido, 5) si resuena más baja o más alta de lo simulado, el propio VNA te
dice cuánto alargar o acortar. El `.s1p` simulado es espacio libre (o el suelo del diseño), **sin cable ni mástil ni entorno**: es una
referencia, no una medida. La antena construida y su entorno mandan siempre.

</details>

## Instalación en el PC

Descarga o clona el repositorio y ejecuta `instalar.bat`. Crea el entorno fuera de OneDrive, instala los paquetes y deja un `iniciar.bat`. Necesitas
Python 3.11 o posterior.

<details>
<summary><b>Instalarlo a mano</b></summary>

```powershell
py -3.14 -m venv $env:LOCALAPPDATA\chirptenna-wire\venv
& $env:LOCALAPPDATA\chirptenna-wire\venv\Scripts\python.exe -m pip install nicegui PyNEC numpy fpdf2 pytest
& $env:LOCALAPPDATA\chirptenna-wire\venv\Scripts\python.exe -m pytest
& $env:LOCALAPPDATA\chirptenna-wire\venv\Scripts\python.exe gui/app.py
```

La interfaz se abre en <http://127.0.0.1:8090>, solo en tu ordenador. Sin PyNEC, los planos salen con las cotas de partida y el estado «Sin validar».
`CHIRPTENNA_VNA_URL` cambia la dirección de Chirptenna VNA.

</details>

<details>
<summary><b>Línea de comandos</b></summary>

```powershell
python -m wire plano jpole 145 --diametro 2 --salida jpole_145.pdf --guardar jpole_145.json
python -m wire plano --desde jpole_145.json --salida jpole_145.svg
python -m wire nec jpole 145 --diametro 2 --salida jpole_145.nec
python -m wire s1p jpole 145 --diametro 2 --salida jpole_145_simulado.s1p
python -m wire recomendar 145 --ganancia 8 --tamano 2
```

`recomendar` ordena los tipos que cumplen una ganancia mínima (dBi) y un tamaño máximo (m) a esa frecuencia.

</details>

<details>
<summary><b>Para desarrolladores: módulos, validación y web</b></summary>

- `wire/modelo.py`, `wire/generadores.py`, `wire/nec.py`, `wire/diseno.py` y `wire/planos/`: **Python puro**, corren
  igual en escritorio y en la web lite (Pyodide). `diseno.json` guarda cotas, resultados y el bloque `plano`.
- `wire/motor.py` y `wire/ajuste.py`: solo escritorio, con [PyNEC](https://pypi.org/project/PyNEC/). El ajuste busca la
  resonancia del dipolo y, en la J-pole, el brazo largo, el brazo corto y la toma que dan la ROE mínima a 50 Ω.
- `wire/planos/`: descripción vectorial de las hojas en mm reales → SVG (vista previa) y PDF con
  [fpdf2](https://py-pdf.github.io/fpdf2/) (que carga en Pyodide con micropip). Fuente DejaVu Sans incluida.

Validación (NEC2, espacio libre, alambre de 2 mm):

| | Resonancia o mínimo de ROE | Z | S11 a f | Ganancia |
|---|---|---|---|---|
| Dipolo λ/2 hilo fino (radio 0,001 λ) | longitud 0,474 λ | 71,8 Ω | — | 2,14 dBi |
| J-pole 145 MHz | 145,00 MHz | 50,0 + j0,0 Ω | < −40 dB | 2,40 dBi |
| J-pole 435 MHz | 435,00 MHz | 50,0 + j0,0 Ω | < −40 dB | 2,72 dBi |

La J-pole se ajusta con ~250 segmentos a 145 MHz y ~170 a 435 MHz (3 × min(λ/50, separación)): con menos, el mínimo de
ROE se mueve de 0,3 a 0,8 % al subdividir; con el doble de segmentos se mueve menos de 0,1 %.

La CI pasa también el `.nec` por nec2c en Linux (misma impedancia que PyNEC a ≤ 0,5 %) y genera un plano dentro de Pyodide.

La web en local:

```powershell
python herramientas/construir_web.py
python -m http.server 8096 --directory salidas/web --bind 127.0.0.1
```

Se publica a mano con `gh workflow run web.yml --ref main`. La tabla de tipos sale de `python herramientas/tabla_tipos.py` y las capturas, de
`python herramientas/capturas.py`. El alcance está en [`docs/PROPUESTA.md`](docs/PROPUESTA.md) y el diseño de los planos, en [`docs/PLANOS.md`](docs/PLANOS.md).

Idiomas: el castellano es el texto fuente y `python herramientas/i18n.py faltan` dice qué falta por traducir. **Las traducciones las hizo Claude y
conviene que las revise un hablante nativo.**

</details>

## La familia Chirptenna

- **[Chirptenna](https://github.com/sqtactical/chirptenna)**: diseña antenas impresas para tu PCB.
- **Chirptenna Wire**: planos de antenas de alambre, varilla y coaxial. Estás aquí.
- **[Chirptenna VNA](https://github.com/sqtactical/Chirptenna-VNA)**: mide cualquiera de ellas con un NanoVNA.

## Licencia

Código bajo [AGPL-3.0](LICENSE). Los diseños y planos que publica el autor, bajo CC BY-NC 4.0 ([LICENSE-DISENOS.md](LICENSE-DISENOS.md)).
