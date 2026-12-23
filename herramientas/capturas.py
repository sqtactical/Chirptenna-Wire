"""Capturas del README (docs/capturas/<idioma>/) y miniaturas de los tipos (docs/miniaturas/), con Playwright y Edge o Chromium.

    python herramientas/capturas.py [--canal msedge] [--idiomas es en]

Arranca la interfaz en un puerto libre y sirve la web construida; hace falta red (Pyodide se baja de jsdelivr). No simula:
abre los diseños ya ajustados de docs/ejemplos/.
"""

from __future__ import annotations

import argparse
import functools
import http.server
import importlib.util
import os
import socket
import subprocess
import sys
import tempfile
import threading
import time
import urllib.request

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)
EJEMPLOS = os.path.join(RAIZ, "docs", "ejemplos")
# Portada: (diseño de docs/ejemplos, número de hoja)
PORTADA = (("yagi5_145", 0), ("jpole_koch_434", 0), ("jpole_koch_434", 1))
TINTA = "#7d8590"                              # se ve en el tema claro y en el oscuro de GitHub


class Silencioso(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a) -> None:
        pass


def puerto_libre() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def miniaturas() -> None:
    from wire.miniaturas import MINIATURAS
    salida = os.path.join(RAIZ, "docs", "miniaturas")
    os.makedirs(salida, exist_ok=True)
    for clave, svg in MINIATURAS.items():
        svg = svg.replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ', 1).replace("currentColor", TINTA)
        with open(os.path.join(salida, clave + ".svg"), "w", encoding="utf-8", newline="\n") as f:
            f.write(svg + "\n")


def hojas_portada(idioma: str) -> list[str]:
    """SVG de las hojas de la portada, en el idioma pedido."""
    lista = []
    with tempfile.TemporaryDirectory() as tmp:
        for nombre, n in PORTADA:
            subprocess.run([sys.executable, "-m", "wire", "plano", "--desde", os.path.join(EJEMPLOS, nombre + ".json"),
                            "--idioma", idioma, "--salida", os.path.join(tmp, nombre + ".svg")], cwd=RAIZ, check=True, stdout=subprocess.DEVNULL)
            with open(os.path.join(tmp, f"{nombre}_{n + 1}.svg"), encoding="utf-8") as f:
                lista.append(f.read())
    return lista


def main() -> None:
    from playwright.sync_api import sync_playwright

    ap = argparse.ArgumentParser()
    ap.add_argument("--canal", default=None, help="msedge, chrome… (por defecto, el Chromium de Playwright)")
    ap.add_argument("--idiomas", nargs="+", default=["es", "en"])
    args = ap.parse_args()
    miniaturas()

    espec = importlib.util.spec_from_file_location("construir_web", os.path.join(RAIZ, "herramientas", "construir_web.py"))
    modulo = importlib.util.module_from_spec(espec)
    espec.loader.exec_module(modulo)
    temporal = tempfile.mkdtemp()
    carpeta = os.path.join(temporal, "web")
    modulo.construir(carpeta)
    manejador = functools.partial(Silencioso, directory=carpeta)
    web = http.server.ThreadingHTTPServer(("127.0.0.1", 0), manejador)
    threading.Thread(target=web.serve_forever, daemon=True).start()

    puerto = puerto_libre()
    entorno = {k: v for k, v in os.environ.items() if not k.startswith(("PYTEST", "NICEGUI"))}
    gui = subprocess.Popen([sys.executable, os.path.join(RAIZ, "gui", "app.py"), "--puerto", str(puerto)], cwd=temporal, env=entorno,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        with sync_playwright() as p:
            navegador = p.chromium.launch(channel=args.canal) if args.canal else p.chromium.launch()
            for idioma in args.idiomas:
                salida = os.path.join(RAIZ, "docs", "capturas", idioma)
                os.makedirs(salida, exist_ok=True)

                # Portada: tres hojas de plano reales, sobre fondo transparente
                pag = navegador.new_page(viewport={"width": 1500, "height": 696})
                pag.set_content("<style>body{margin:0;display:flex;gap:24px;padding:16px;justify-content:center;align-items:flex-start}"
                                "div{background:#fff;border-radius:4px;box-shadow:0 2px 14px #0006;overflow:hidden}svg{display:block;width:468px;height:auto}</style>"
                                + "".join(f"<div>{s[s.index('<svg'):]}</div>" for s in hojas_portada(idioma)))
                pag.wait_for_timeout(300)
                pag.screenshot(path=os.path.join(salida, "planos.png"), omit_background=True)
                pag.close()

                ctx = navegador.new_context(viewport={"width": 700, "height": 840}, color_scheme="light")
                pag = ctx.new_page()
                pag.goto(f"http://127.0.0.1:{web.server_address[1]}/?idioma={idioma}")
                pag.wait_for_selector(".carta", timeout=120000)
                pag.wait_for_timeout(500)
                pag.screenshot(path=os.path.join(salida, "web_galeria.png"))

                for _ in range(40):
                    try:
                        urllib.request.urlopen(f"http://127.0.0.1:{puerto}/", timeout=2)
                        break
                    except OSError:
                        time.sleep(0.5)
                pag = ctx.new_page()
                pag.set_viewport_size({"width": 700, "height": 1500})
                pag.goto(f"http://127.0.0.1:{puerto}/?idioma={idioma}")
                pag.wait_for_selector(".q-tab")
                pag.wait_for_timeout(1000)
                pag.locator(".q-tab").nth(1).click()
                # «Abrir diseno.json» solo sale cuando ya hay un diseño: primero, uno con las cotas de partida
                pag.locator(".q-tab-panel .q-btn--outline:visible").first.click()
                pag.wait_for_selector(".hoja-svg svg", timeout=30000)
                pag.wait_for_timeout(500)
                pag.locator(".q-tab").nth(1).click()
                pag.locator(".q-uploader:visible").last.wait_for()
                pag.locator(".q-uploader:visible").last.locator("input[type=file]").set_input_files(os.path.join(EJEMPLOS, "yagi5_145.json"))
                pag.wait_for_selector(".hoja-svg:visible svg", timeout=30000)
                pag.wait_for_timeout(1000)
                pag.locator(".q-tab").nth(2).click()
                pag.wait_for_timeout(4000)
                pag.screenshot(path=os.path.join(salida, "pc_simulacion.png"), clip={"x": 0, "y": 0, "width": 700, "height": 840})
                ctx.close()
                print("capturas en", salida)
            navegador.close()
    finally:
        gui.terminate()
        web.shutdown()


if __name__ == "__main__":
    main()
