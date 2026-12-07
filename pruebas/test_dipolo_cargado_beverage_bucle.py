"""Dipolo cargado, Beverage y bucle magnético pequeño: modelo, ajuste con PyNEC y diseño."""

import math

import pytest

from wire import generadores, motor, nec
from wire.diseno import disenar
from wire.modelo import Barrido

necesita_motor = pytest.mark.skipif(not motor.disponible(), reason="PyNEC no está instalado")
NUEVOS = (("dipolo_cargado", 1.85, 3.0), ("beverage", 1.85, 2.0), ("bucle_magnetico", 3.65, 15.0))


@pytest.mark.parametrize("tipo, f, d", NUEVOS)
def test_el_nec_es_ascii_y_se_lee(tipo, f, d):
    texto = nec.exportar(disenar(tipo, f, d, ajustar=False).modelo())
    texto.encode("ascii")
    assert nec.leer(texto)[-1].nombre == "EN"


def test_el_dipolo_cargado_pone_una_bobina_por_brazo():
    m = generadores.dipolo_cargado(1.85, 3.0, bobina_uH=60.0)
    assert len(m.hilos) == 3 and len(m.cargas) == 2 and {c.hilo for c in m.cargas} == {2, 3}
    assert m.hilos[0].segmentos % 2 == 1 and m.puerto.segmento == m.hilos[0].segmentos // 2 + 1
    with pytest.raises(ValueError):
        generadores.dipolo_cargado(1.85, 3.0, posicion=0.95)


def test_el_beverage_ata_las_bajadas_a_tierra_y_termina_con_la_resistencia():
    m = generadores.beverage(1.85, 2.0)
    assert m.hilos[0].inicio[2] == 0.0 and m.hilos[2].fin[2] == 0.0
    (c,) = m.cargas
    assert c.hilo == 3 and c.r == generadores.BEV_R_TERM
    with pytest.raises(ValueError):
        generadores.beverage(1.85, 2.0, altura_mm=20.0)
    with pytest.raises(ValueError):
        disenar("beverage", 0.4755, 2.0, ajustar=False)               # el Beverage va de 1,8 a 30 MHz


def test_el_bucle_valida_su_tamano():
    with pytest.raises(ValueError):
        generadores.bucle_magnetico(3.65, 15.0, lado_mm=30000.0)    # más de 0,2 λ: ya no es pequeño
    m = generadores.bucle_magnetico(3.65, 15.0, c_pF=500.0)
    assert any(getattr(c, "c", 0) > 0 for c in m.cargas) and len(m.hilos) == 6


def test_estan_en_la_galeria():
    from wire import miniaturas
    from wire.diseno import CATEGORIAS, ESTADO_TIPO, RESUMEN
    cat = {c[0]: c[2] for c in CATEGORIAS}
    assert "dipolo_cargado" in cat["hf"] and {"beverage", "bucle_magnetico"} <= set(cat["mf"])
    for t, _, _ in NUEVOS:
        assert t in RESUMEN and "sin medir" in ESTADO_TIPO[t] and t in miniaturas.MINIATURAS


@necesita_motor
def test_la_inductancia_de_un_bucle_cuadrado_coincide_con_la_formula():
    # L = (2 µ0 a / π) · (ln(a / r) − 0,774) para un bucle cuadrado de lado a y tubo de radio r
    f, a, r = 3.65, 1.0, 0.0075
    z = motor.simular(generadores.bucle_magnetico(f, 15.0, lado_mm=1000.0), Barrido(f, f, 1), diagrama=False).z[0]
    l_nec = z.imag / (2 * math.pi * f * 1e6)
    l_formula = 2 * 4e-7 * math.pi * a / math.pi * (math.log(a / r) - 0.774)
    assert abs(l_nec - l_formula) / l_formula < 0.05


@necesita_motor
def test_el_bucle_ajustado_resuena_y_es_poco_eficiente():
    from wire.ajuste import ajustar_bucle_magnetico
    r = ajustar_bucle_magnetico(3.65, 15.0)["resultados"]
    assert abs(r["x_residual_ohm"]) < 0.05 * r["r_ohm"] * 10 + 0.05
    assert 300 < r["c_pF"] < 900 and 200 < r["q"] < 3000 and 0.002 < r["eficiencia"] < 0.1
    assert r["r_radiacion_ohm"] < 0.01 and r["tension_condensador_5W_V"] > 100


@necesita_motor
def test_un_bucle_mayor_es_mas_eficiente():
    from wire.ajuste import ajustar_bucle_magnetico
    e1 = ajustar_bucle_magnetico(3.65, 15.0, lado_mm=1000.0)["resultados"]["eficiencia"]
    e2 = ajustar_bucle_magnetico(3.65, 15.0, lado_mm=2000.0)["resultados"]["eficiencia"]
    assert e2 > 3 * e1


@necesita_motor
def test_el_dipolo_cargado_resuena_y_pierde_en_las_bobinas():
    from wire.ajuste import ajustar_dipolo_cargado
    r = ajustar_dipolo_cargado(3.65, 3.0)
    res = r["resultados"]
    assert abs(res["x_ohm"]) < 3 and res["roe"] < 2.0 and 20 < r["geometria"]["bobina_uH"] < 60
    assert 0.2 < res["eficiencia"] < 0.9 and res["r_bobina_ohm"] > 2
    # el dipolo largo de verdad, sin bobinas, es más eficiente que el cargado
    assert motor.eficiencia(generadores.dipolo_hf(3.65, 3.0), 3.65) > res["eficiencia"]


@necesita_motor
def test_el_beverage_es_directivo_y_de_ganancia_negativa():
    from wire.ajuste import ajustar_beverage
    r = ajustar_beverage(1.85, 2.0)
    res = r["resultados"]
    assert res["relacion_delante_detras_dB"] > 15 and res["ganancia_dBi"] < 0 and res["roe"] < 2.5
    assert 250 <= r["geometria"]["r_terminacion_ohm"] <= 700


@necesita_motor
def test_el_beverage_sin_tierra_no_funciona():
    # con las bajadas flotando a 1 cm del suelo la corriente no vuelve y la impedancia sale absurda
    from dataclasses import replace
    m = generadores.beverage(1.85, 2.0)
    flotando = replace(m, hilos=(replace(m.hilos[0], inicio=(0, 0, 0.01)), m.hilos[1], replace(m.hilos[2], fin=(m.hilos[2].fin[0], 0, 0.01))))
    z = motor.simular(flotando, Barrido(1.85, 1.85, 1), diagrama=False, z0=450.0).roe[0]
    assert z > 50
