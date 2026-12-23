"""Escribe la tabla de tipos de los dos README (entre `<!-- tipos:inicio` y `tipos:fin`) a partir del catálogo.

    python herramientas/tabla_tipos.py              la escribe
    python herramientas/tabla_tipos.py --comprobar  solo mira si está al día (código 1 si no)

No editar esa tabla a mano: al añadir un tipo o cambiar su estado, volver a ejecutarlo (`pruebas/test_readme.py` lo comprueba).
"""

from __future__ import annotations

import os
import re
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from wire import ganancias, i18n  # noqa: E402
from wire.diseno import CATEGORIAS, ESTADO_TIPO, TIPOS  # noqa: E402

README = {"es": "README.md", "en": "README.en.md"}
CABECERA = {"es": ("Tipo", "Ganancia", "Estado"), "en": ("Type", "Gain", "Status")}
MARCAS = re.compile(r"(<!-- tipos:inicio[^\n]*-->\n).*?(<!-- tipos:fin -->)", re.S)


def tabla(idioma: str) -> str:
    with i18n.usar(idioma):
        def numero(v: float, decimales: int = 1) -> str:
            return f"{v:.{decimales}f}".replace("-", "−").replace(".", i18n.separador_decimal())

        lineas = []
        for _clave, nombre, tipos in CATEGORIAS:
            lineas += [f"**{i18n.tr(nombre)}**", "", "| | " + " | ".join(CABECERA[idioma]) + " |", "|:---:|---|---|---|"]
            for t in tipos:
                lineas.append(f'| <img src="docs/miniaturas/{t}.svg" alt="" width="72"> | {i18n.tr(TIPOS[t])} | '
                              f"{ganancias.rango_tipo(t, numero) or '—'} | {i18n.tr(ESTADO_TIPO[t])} |")
            lineas.append("")
        return "\n".join(lineas)


def poner(idioma: str, texto: str) -> str:
    nuevo, n = MARCAS.subn(lambda m: m[1] + "\n" + tabla(idioma) + "\n" + m[2], texto)
    if n != 1:
        sys.exit(f"{README[idioma]}: no encuentro las marcas de la tabla de tipos")
    return nuevo


def main() -> int:
    viejos = []
    for idioma, nombre in README.items():
        ruta = os.path.join(RAIZ, nombre)
        with open(ruta, encoding="utf-8") as f:
            texto = f.read()
        nuevo = poner(idioma, texto)
        if nuevo != texto:
            viejos.append(nombre)
            if "--comprobar" not in sys.argv:
                with open(ruta, "w", encoding="utf-8", newline="\n") as f:
                    f.write(nuevo)
    print("tabla de tipos:", "al día" if not viejos else ", ".join(viejos))
    return 1 if viejos and "--comprobar" in sys.argv else 0


if __name__ == "__main__":
    sys.exit(main())
