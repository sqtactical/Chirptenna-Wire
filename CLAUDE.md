# Chirptenna Wire · notas para Claude

Planos de antenas de alambre, varilla y coaxial con simulación NEC2. Alcance: `docs/PROPUESTA.md`.
**Qué hacer y en qué orden: `ROADMAP.md`** (tareas W1.1…W5.4, cada una desarrollada en `docs/roadmap/`). Antes de
cualquier tarea, leer `docs/roadmap/00_como_trabajar.md`, y para tocar el modelo, `docs/roadmap/nec2.md`. Si el usuario
no pide otra cosa, lo siguiente es la primera tarea sin marcar de la primera fase sin cerrar.

## Entorno

- Windows; Python 3.14 del sistema (`py -3.14`). venv propio **fuera de OneDrive** (rutas de más de 260 caracteres):
  `%LOCALAPPDATA%\chirptenna-wire\venv` con `PyNEC numpy pytest`. Dentro de la app de Claude esa ruta se redirige a
  `%LOCALAPPDATA%\Packages\Claude_*\LocalCache\Local\chirptenna-wire\venv`; fuera de ella hay que crearlo de nuevo.
- **No tocar** el venv de Chirptenna (`%LOCALAPPDATA%\antenas\venv`).
- Motor: **PyNEC 2.4.1** (rueda `cp311-abi3`, instala sin compilar en Windows y Linux). nec2c no está en este Windows
  (ni compilador ni WSL): el contraste con nec2c lo hace la CI en Ubuntu (`apt install nec2c`).
- git portable: `%LOCALAPPDATA%\Programs\MinGit\cmd\git.exe` (no está en el PATH). Commits con el correo noreply ya
  configurado. **No empujar ni hacer público el repositorio sin que lo diga el usuario.**
- Pruebas: `python -m pytest` desde la raíz (las de motor se saltan sin PyNEC; la de nec2c, sin nec2c; la de Pyodide,
  sin Node + `npm install pyodide@0.29.3` en `%LOCALAPPDATA%\chirptenna-wire\pyodide-0293` o `CHIRPTENNA_PYODIDE`).
- Planos: fpdf2 2.9 (PDF) carga en **Pyodide 0.29.3** (Python 3.13) con micropip, **pero hay que cargar antes el paquete
  `ssl`** (`loadPackage(["micropip", "ssl"])`): fpdf importa `urllib.request.HTTPSHandler`. Sin él: ImportError.
  Comprobado con `herramientas/prueba_pyodide.mjs` (la versión npm `pyodide@314.x` es otra línea, Python 3.14).
  Para ver un PDF o SVG: `msedge --headless=new --screenshot` (no hay pdftoppm).
- Los ejemplos de `docs/ejemplos/` se regeneran con `python -m wire plano ... --guardar`; las pruebas de planos los leen.
- En PowerShell 5.1 no pasar código con comillas a `python -c`: se pierden. Usar un script en un archivo.

## Interfaz, idiomas y medidas

- Escritorio: `python gui/app.py --puerto 8090` (NiceGUI instalado en el venv: `pip install nicegui`). Solo 127.0.0.1. El ajuste con PyNEC
  va en `run.cpu_bound(wire.escritorio.calcular, …)`: la función tiene que estar en un módulo, no en `gui/app.py`. Si se lanza desde un
  test, quitar del entorno las variables `PYTEST*` y `NICEGUI*` o NiceGUI entra en «modo de pruebas de pantalla».
- Idiomas: el castellano es el texto fuente y la clave. Todo texto nuevo con `tr("texto {0}", x)` (también en `gui/`); marcas con
  `N_()` si se traducen al mostrarlas. Nada de `tr` a nivel de módulo. Luego `python herramientas/i18n.py actualizar` y traducir los
  vacíos de `wire/idiomas/*.json`; `pruebas/test_idiomas.py` falla si falta alguno o si las marcas `{n}` o los saltos no coinciden.
  En la web, `T('texto')` y `data-t` (`web/app.js`, `web/index.html`). Las tablas reducen la letra si un texto no cabe.
- Medidas: `wire/medidas.py`; el estado «Medido» solo con una medida guardada a ≤ 2 % de la simulada.
- Web en un navegador real: `pruebas/test_web_navegador.py` (Playwright; en local `PRUEBA_WEB_CANAL=msedge`).
- Los archivos escritos con `Set-Content -Encoding utf8` de PowerShell 5.1 llevan BOM y rompen `ast.parse`: escribir con Python o la
  herramienta de edición.

- **La onda animada** (`wire/onda.py`, solo escritorio, sale sola en Simulación): campo cercano de NEC (`ne_card`) como fasor en el plano de la polarización y el haz,
  pintado en un iframe (arranca aunque la pestaña estuviera oculta). 1–3 s en casi todos; hasta ~30 s las antenas enormes o de malla. No va en la web (no hay NEC en el navegador).

## README

- `README.md` y `README.en.md` van en paralelo: arriba lo visual, lo largo en `<details>`. La tabla de tipos la escribe `herramientas/tabla_tipos.py` (no a
  mano; `pruebas/test_readme.py` falla si no está al día o si cambia el número de tipos). El detalle de cada plano va en `docs/TIPOS.md`.
- `herramientas/capturas.py --canal msedge` rehace `docs/capturas/<es|en>/` y `docs/miniaturas/` (~30 s, sin simular: abre `docs/ejemplos/`).

## Reglas

- Todo en español: nombres, comentarios, mensajes, claves de JSON. El `.nec` va en ASCII (comentarios sin tildes).
- Unidades internas en metros y MHz (como NEC2); los generadores reciben mm.
- `motor.simular` ejecuta el `.nec` exportado (exportar → leer → PyNEC): lo simulado es lo que se entrega.
- Núcleo en **Python puro que corra en Pyodide** (modelo, generadores, nec, diseno, planos). PyNEC solo en
  `wire/motor.py` y `wire/ajuste.py`; `import wire` y `wire.planos` no lo cargan. Los planos leen los resultados de
  `diseno.json`, nunca llaman al motor.
- Planos: primitivas en mm del papel (y hacia abajo); cotas y rayados se descomponen en código común para que SVG y PDF
  sean idénticos. Lo que va a 1:1 lleva etiqueta `plantilla:*` y la hoja, la regla (`regla:barra`).
- **No ampliar tipos antes de medir.** Cada tipo con estado honesto: «Simulado», «Medido» o «Sin validar».
- Se copian piezas de Chirptenna (`..\proyecto_generador_antenas`), no se depende de él como librería.
- **J-pole con cable de bajada** (`ajuste.con_bajada`, `ajustar_jpole*`): una J-pole no tiene masa, así que el coaxial es parte de la antena. Ajustar solo
  la antena en el aire da ROE 1,00 y engaña: con un hilo de bajada de 0,1 a 1 λ la ROE sube hasta 5,5 y la resonancia se mueve ~10 %. **El usuario normalmente no
  usa choke de ferrita**, así que el ajuste por defecto NO lo supone (`choke_ohm=None`): la geometría es la de la antena sola y `resultados['bajada']` informa de los
  largos de cable buenos (n × λ/2, ROE ≤ 1,3) y del peor caso con y sin un choke de referencia de 500 Ω. Afinar la geometría sin choke no ayuda (ventanas iguales, ROE 1,7–2,2); con
  `choke_ohm=5000` sí se afina para el peor cable. Un choke de 300–500 Ω ya basta (bobina de coaxial o ferrita pequeña); de 1 kΩ en adelante casi no mejora. Cada afinado
  tarda 1,5–3 min (18 simulaciones por evaluación); el informe por defecto, ~20 s.
- **Cantenna** (`generadores.cantenna`): la lata es dato, no resultado (diámetro y largo los da el usuario con un calibre; solo
  la sonda se ajusta). Es una malla de hilos de λ/8 con radio 0,1 × arista (equivalencia de superficie): la ganancia cambia ~0,5 dB y
  Z ~10 Ω al afinar la malla (λ/8 → λ/11), así que **no tratar sus cifras como medida**. La fuente va en el primer segmento de la sonda,
  unida a un nodo de la malla (el hueco entre vivo y pared del conector). Un nivel de malla pegado al de la sonda crea segmentos
  diminutos: `cantenna` los quita. Los avisos van con `N_()` (no f-strings) para que el extractor de idiomas los vea.
- Licencia AGPL-3.0 (código); CC BY-NC 4.0 para los diseños publicados.
