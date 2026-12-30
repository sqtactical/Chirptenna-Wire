"""La animación de la onda: plano de corte, datos y página."""

import base64

import pytest

np = pytest.importorskip("numpy")

from wire import motor, onda
from wire.diseno import disenar

pytestmark = pytest.mark.skipif(not motor.disponible(), reason="sin PyNEC")


def datos_de(tipo, f):
    return onda.calcular(disenar(tipo, f, 2.0, ajustar=False).modelo(), 96, 72)


def fasor(d):
    v = np.frombuffer(base64.b64decode(d["b"]), np.int8).astype(float).reshape(2, d["ny"], d["nx"])
    return v[0] + 1j * v[1]


def test_yagi_vista_desde_arriba_y_radia_hacia_delante():
    d = datos_de("yagi", 145.0)
    assert (d["campo"], d["plano"], d["suelo"]) == ("x", "xy", None)
    a = np.abs(fasor(d))
    assert a.max() > 60 and len(d["h"]) == len(disenar("yagi", 145.0, 2.0, ajustar=False).modelo().hilos)
    # más campo delante (hacia el director) que detrás
    assert a[:, -12:].mean() > 1.2 * a[:, :12].mean()


def test_vertical_en_corte_vertical():
    d = datos_de("gp", 145.0)
    assert d["campo"] == "z" and d["vertical"] == "z"


def test_con_suelo_no_calcula_bajo_tierra():
    d = datos_de("dipolo_hf", 7.1)
    assert d["suelo"] is not None
    a = np.abs(fasor(d))
    assert not a[int(d["suelo"]) + 1:].any() and a.max() > 60


def test_pagina_suelta():
    p = onda.pagina(datos_de("dipolo", 145.0))
    assert p.startswith("<!doctype html>") and "__DATOS__" not in p and "__TEXTOS__" not in p and "</script>" in p
