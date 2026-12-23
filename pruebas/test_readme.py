"""Los README no se quedan atrás: la tabla de tipos sale del catálogo y las imágenes locales existen."""

import importlib.util
import os
import re

import pytest

from wire.diseno import CATEGORIAS, TIPOS

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_espec = importlib.util.spec_from_file_location("tabla_tipos", os.path.join(RAIZ, "herramientas", "tabla_tipos.py"))
tabla_tipos = importlib.util.module_from_spec(_espec)
_espec.loader.exec_module(tabla_tipos)


def _leer(nombre):
    with open(os.path.join(RAIZ, nombre), encoding="utf-8") as f:
        return f.read()


@pytest.mark.parametrize("idioma", ["es", "en"])
def test_tabla_de_tipos_al_dia(idioma):
    texto = _leer(tabla_tipos.README[idioma])
    assert tabla_tipos.poner(idioma, texto) == texto, "ejecuta python herramientas/tabla_tipos.py"


@pytest.mark.parametrize("idioma", ["es", "en"])
def test_numero_de_tipos_e_imagenes(idioma):
    texto = _leer(tabla_tipos.README[idioma])
    assert sorted(t for _c, _n, ts in CATEGORIAS for t in ts) == sorted(TIPOS)
    assert re.search(rf"\b{len(TIPOS)} (tipos|types)\b", texto), "el número de tipos del README no es el del catálogo"
    for ruta in set(re.findall(r'(?:src|srcset)="([^"]+)"', texto)):
        assert ruta.startswith("http") or os.path.exists(os.path.join(RAIZ, ruta)), ruta
