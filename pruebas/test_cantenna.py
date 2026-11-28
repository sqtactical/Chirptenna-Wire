"""Cantenna: física de la guía circular, avisos de la lata, modelo de hilos y (con PyNEC) adaptación y ganancia."""

import math

import pytest

from wire import generadores as g
from wire import nec
from wire.diseno import disenar
from wire.modelo import Barrido


def test_frecuencia_de_corte_de_la_lata():
    # TE11: fc = 1,8412·c/(π·D); para D = 100 mm son 1757 MHz
    assert g.cantenna_fc_MHz(100.0) == pytest.approx(1757.0, abs=1.0)
    assert g.cantenna_diametro_minimo_mm(1757.0) == pytest.approx(100.0, abs=0.1)


def test_lambda_guia_mayor_que_la_del_vacio():
    lg = g.cantenna_lambda_guia_mm(2441.75, 100.0)
    assert lg > 299792.458 / 2441.75
    assert lg == pytest.approx(176.8, abs=0.2)


def test_lata_que_no_deja_pasar_la_onda_lanza_error_con_el_minimo():
    with pytest.raises(ValueError, match="no deja pasar"):
        g.cantenna_por_defecto(868.0, 99.0)        # una conserva de 800 g no sirve a 868 MHz
    with pytest.raises(ValueError, match="no deja pasar"):
        disenar("cantenna", 868.0, 2.0, ajustar=False, lata_mm=99.0)


def test_diametro_por_defecto_en_el_rango_util():
    for f in (433.92, 868.0, 915.0, 1200.0, 2441.75):
        p = g.cantenna_por_defecto(f)
        lam = 299792.458 / f
        assert g.CANT_RANGO_D[0] < p["lata_mm"] / lam < g.CANT_RANGO_D[1]
        assert p["largo_mm"] == pytest.approx(0.75 * p["lambda_guia_mm"])
        assert g.cantenna_avisos(f, p["lata_mm"], p["largo_mm"]) == []


def test_avisos_de_lata_ancha_justa_y_corta():
    lam = 299792.458 / 2441.75
    assert any("ancha" in a for a in g.cantenna_avisos(2441.75, 0.8 * lam, 300.0))
    assert any("justa" in a for a in g.cantenna_avisos(2441.75, 0.60 * lam, 300.0))
    assert any("corta" in a for a in g.cantenna_avisos(2441.75, 0.68 * lam, 50.0))


def test_modelo_cerrado_y_con_sonda_alimentada():
    m = g.cantenna(2441.75, 2.0)
    assert len(m.hilos) > 300
    sonda = m.hilos[m.puerto.hilo - 1]
    assert m.puerto.segmento == 1 and sonda.segmentos == 5
    assert sonda.radio == pytest.approx(0.001)
    p = g.cantenna_por_defecto(2441.75)
    # la sonda nace en la pared (radio de la lata), a la altura pedida, y apunta al eje
    assert sonda.inicio[0] == pytest.approx(p["lata_mm"] / 2000)
    assert sonda.inicio[2] == pytest.approx(p["z_sonda_mm"] / 1000)
    assert sonda.fin[0] < sonda.inicio[0]
    # el fondo cerrado (z = 0) y la boca abierta (ningún hilo que cierre z = largo por el centro)
    fondo = [h for h in m.hilos[:-1] if h.inicio[2] == 0 and h.fin[2] == 0]
    boca = [h for h in m.hilos[:-1] if h.inicio[2] == pytest.approx(p["largo_mm"] / 1000) and h.fin[2] == pytest.approx(p["largo_mm"] / 1000)]
    assert len(fondo) > len(boca) > 0
    assert all(math.hypot(h.inicio[0], h.inicio[1]) == pytest.approx(p["lata_mm"] / 2000) for h in boca)


def test_sonda_fuera_de_la_lata_es_un_error():
    with pytest.raises(ValueError):
        g.cantenna(2441.75, 2.0, sonda_mm=60.0)           # más larga que el radio de la lata (41 mm)
    with pytest.raises(ValueError):
        g.cantenna(2441.75, 2.0, z_sonda_mm=900.0)


def test_el_nec_exportado_se_vuelve_a_leer():
    m = g.cantenna(2441.75, 2.0, barrido=Barrido(2400, 2480, 3))
    tarjetas = nec.leer(nec.exportar(m))
    assert sum(1 for t in tarjetas if t.nombre == "GW") == len(m.hilos)


def test_la_cantenna_solo_admite_sus_parametros():
    with pytest.raises(ValueError, match="solo valen para la cantenna"):
        disenar("dipolo", 145.0, 2.0, ajustar=False, lata_mm=100.0)
    with pytest.raises(ValueError, match="solo admite"):
        disenar("cantenna", 2441.75, 2.0, ajustar=False, elementos=3)
    with pytest.raises(ValueError, match="conector desconocido"):
        disenar("cantenna", 2441.75, 2.0, ajustar=False, conector="BNC")


def test_diseno_sin_motor_guarda_las_cotas_y_vuelve_a_generar():
    d = disenar("cantenna", 868.0, 2.0, ajustar=False, conector="SMA")
    assert d.geometria["conector"] == "SMA" and d.estado == "Sin validar"
    assert d.modelo().puerto.hilo == len(d.modelo().hilos)
    from wire.diseno import Diseno
    assert Diseno.desde_json(d.a_json()).geometria == d.geometria


def test_ajustada_adapta_y_da_ganancia_de_guia(tmp_path):
    """Con el motor: lata de 84 mm a 2441,75 MHz da ROE < 1,5 y unos 7 dBi (rango de la guía abierta con 0,75 λg)."""
    pytest.importorskip("PyNEC", reason="sin PyNEC")
    from wire import ajuste
    r = ajuste.ajustar_cantenna(2441.75, 2.0)
    assert r["resultados"]["roe"] < 1.5
    assert 5.5 < r["resultados"]["ganancia_dBi"] < 9.0
    assert r["geometria"]["sonda_mm"] == pytest.approx(0.225 * 299792.458 / 2441.75, rel=0.15)
    assert r["geometria"]["z_sonda_mm"] == pytest.approx(0.268 * r["geometria"]["lambda_guia_mm"], rel=0.2)
    assert r["resultados"]["avisos"] == []
