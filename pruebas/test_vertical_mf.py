"""Verticales de MF, LF y 160 m con radiales (L invertida, T, top hat, acortada): modelo, eficiencia, convergencia y ajuste."""

from dataclasses import replace

import pytest

from wire import generadores, motor, nec
from wire.diseno import disenar
from wire.modelo import Barrido

necesita_motor = pytest.mark.skipif(not motor.disponible(), reason="PyNEC no está instalado")
TIPOS = ("l_invertida", "vertical_t", "vertical_top_hat", "vertical_acortada")


def _z(m, f):
    return motor.simular(m, Barrido(f, f, 1), diagrama=False).z[0]


# ---------------------------------------------------------------- sin motor

@pytest.mark.parametrize("tipo, f", [("l_invertida", 1.85), ("vertical_t", 0.4755), ("vertical_top_hat", 0.137), ("vertical_acortada", 1.85)])
def test_el_nec_es_ascii_y_se_lee(tipo, f):
    m = disenar(tipo, f, 4.0, ajustar=False).modelo()
    texto = nec.exportar(m)
    texto.encode("ascii")
    assert nec.leer(texto)[-1].nombre == "EN"


def test_los_hilos_de_cada_sombrero():
    ninguno = generadores.vertical_mf(1.85, 4.0, "ninguno")
    en_l = generadores.vertical_mf(1.85, 4.0, "L")
    en_t = generadores.vertical_mf(1.85, 4.0, "T")
    paraguas = generadores.vertical_mf(1.85, 4.0, "paraguas", radios=8)
    radiales = generadores.MF_RADIALES
    assert [len(m.hilos) for m in (ninguno, en_l, en_t, paraguas)] == [1 + radiales, 2 + radiales, 3 + radiales, 9 + radiales]


def test_la_bobina_es_una_carga_en_el_segmento_de_la_fuente_con_su_perdida():
    m = generadores.vertical_mf(0.4755, 4.0, "paraguas", bobina_uH=100.0, q_bobina=200.0)
    (c,) = m.cargas
    assert (c.hilo, c.segmento_inicial) == (1, 1) == (m.puerto.hilo, m.puerto.segmento)
    assert abs(c.l - 100e-6) < 1e-12 and abs(c.r - 2 * 3.141592653589793 * 475500 * 100e-6 / 200) < 1e-6


def test_valida_las_cotas():
    with pytest.raises(ValueError):
        generadores.vertical_mf(1.85, 4.0, "cuadrado")
    with pytest.raises(ValueError):
        generadores.vertical_mf(1.85, 4.0, "L", largo_sombrero_mm=-1.0)
    with pytest.raises(ValueError):
        generadores.vertical_mf(1.85, 4.0, "ninguno", altura_mm=10.0)          # radiales casi dentro del suelo
    with pytest.raises(ValueError):
        generadores.vertical_mf(1.85, 4.0, "ninguno", bobina_uH=10.0, q_bobina=0.0)
    with pytest.raises(ValueError):
        disenar("vertical_t", 0.4755, 4.0, ajustar=False, altura_m=20.0)       # la altura de los radiales: de 0,02 a 5 m


def test_los_tipos_nuevos_estan_en_la_galeria_con_su_categoria():
    from wire import ganancias, miniaturas
    from wire.diseno import CATEGORIAS, ESTADO_TIPO, RESUMEN
    cat = {c[0]: c[2] for c in CATEGORIAS}
    assert set(TIPOS) <= set(cat["mf"])
    for t in TIPOS:
        assert t in RESUMEN and "sin medir" in ESTADO_TIPO[t] and t in miniaturas.MINIATURAS and t in ganancias.tabla()
        assert t in generadores.TIPOS_HF                                   # llevan altura (de los radiales) y suelo


def test_las_bandas_de_630_y_2200_m_estan():
    nombres = [b[0] for b in generadores.BANDAS_HF]
    assert nombres[:3] == ["2200 m", "630 m", "160 m"]
    assert generadores.banda_hf(0.4755)[0] == "630 m" and generadores.banda_hf(0.137)[0] == "2200 m"


def test_el_diseno_sin_motor_usa_radiales_a_30_cm():
    d = disenar("vertical_top_hat", 0.4755, 4.0, ajustar=False)
    assert d.geometria["altura_mm"] == 300.0 and d.geometria["alto_mm"] == 25000.0 and d.geometria["bobina_uH"] == 0.0
    assert len(d.modelo().hilos) == 1 + generadores.MF_RADIOS + generadores.MF_RADIALES


# ---------------------------------------------------------------- con motor

@necesita_motor
def test_la_eficiencia_de_un_monopolo_sobre_suelo_perfecto_es_uno():
    f = 14.0
    lam = 299.792458 / f
    from wire.modelo import Hilo, Modelo, Puerto
    m = Modelo("monopolo", f, (Hilo((0, 0, 0), (0, 0, 0.24 * lam), 0.001, 15),), Puerto(1, 1), plano_masa=True)
    assert abs(motor.eficiencia(m, f) - 1.0) < 0.02


@necesita_motor
def test_el_suelo_malo_baja_la_eficiencia_y_el_mar_la_sube():
    f = 1.85
    e = {s: motor.eficiencia(generadores.vertical_mf(f, 4.0, "ninguno", alto_mm=12000.0, suelo=s), f) for s in ("pobre", "normal", "mar")}
    assert e["pobre"] < e["normal"] < e["mar"] and e["mar"] > 0.7


@necesita_motor
def test_mas_radiales_suben_la_eficiencia_de_una_vertical_corta():
    f = 1.85
    e = {n: motor.eficiencia(generadores.vertical_mf(f, 4.0, "ninguno", alto_mm=12000.0, radiales=n), f) for n in (4, 16, 64)}
    assert e[4] < e[16] < e[64] and e[64] > 1.5 * e[4]


@necesita_motor
@pytest.mark.parametrize("sombrero, f", [("paraguas", 0.4755), ("L", 1.85)])
def test_converge_al_doblar_los_segmentos(sombrero, f):
    a = _z(generadores.vertical_mf(f, 4.0, sombrero), f)
    b = _z(generadores.vertical_mf(f, 4.0, sombrero, densidad=2.0), f)
    assert abs(a.imag - b.imag) / abs(b.imag) < 0.05 and abs(a.real - b.real) / b.real < 0.1


@necesita_motor
def test_la_bobina_resuena_y_la_red_en_l_adapta():
    from wire.ajuste import ajustar_vertical_top_hat
    r = ajustar_vertical_top_hat(0.4755, 4.0)
    res, g = r["resultados"], r["geometria"]
    assert 20 < g["bobina_uH"] < 500 and res["c_adaptador_pF"] > 1000
    assert res["roe"] < 1.1 and res["roe_sin_adaptador"] > 3          # sin la red, la R baja no adapta
    assert 0.02 < res["eficiencia"] < 0.8 and res["f_inferior_roe2_kHz"] < 475.5 < res["f_superior_roe2_kHz"]


@necesita_motor
def test_en_2200_m_casi_toda_la_potencia_se_pierde_en_la_bobina():
    from wire.ajuste import ajustar_vertical_top_hat
    res = ajustar_vertical_top_hat(0.137, 4.0)["resultados"]
    assert res["eficiencia"] < 0.1 and res["r_bobina_ohm"] > 2 * res["r_ohm"] / 4


@necesita_motor
def test_la_l_invertida_ajustada():
    from wire.ajuste import ajustar_l_invertida
    r = ajustar_l_invertida(1.85, 4.0)
    assert r["geometria"]["bobina_uH"] == 0 and abs(r["resultados"]["x_ohm"]) < 15 and r["resultados"]["roe"] < 3.0
    assert 0.2 < r["resultados"]["eficiencia"] < 0.8 and 0 < r["resultados"]["ganancia_dBi"] < 4


@necesita_motor
def test_disenar_con_motor_guarda_estado_y_resultados():
    d = disenar("vertical_acortada", 1.85, 4.0)
    assert d.estado == "Simulado" and d.resultados["eficiencia"] > 0 and d.modelo().cargas
