"""Slim Jim, hélice axial y Windom / OCFD: modelo, convergencia (el doble de segmentos), ajuste con PyNEC y el diseño."""

import pytest

from wire import generadores, motor, nec
from wire.diseno import disenar
from wire.modelo import Barrido

necesita_motor = pytest.mark.skipif(not motor.disponible(), reason="PyNEC no está instalado")


def _z(modelo, f, z0=50.0):
    return motor.simular(modelo, Barrido(f, f, 1), diagrama=True, z0=z0)


# ---------------------------------------------------------------- sin motor

@pytest.mark.parametrize("tipo, f, d, kw", [("slim_jim", 145.0, 3.0, {}), ("helice", 435.0, 3.0, {}), ("windom", 7.1, 2.0, {})])
def test_el_nec_exportado_es_ascii_y_se_lee(tipo, f, d, kw):
    m = disenar(tipo, f, d, ajustar=False, **kw).modelo()
    texto = nec.exportar(m)
    texto.encode("ascii")
    assert len(nec.leer(texto)) > 3


def test_el_slim_jim_tiene_el_hueco_y_la_alimentacion_en_el_puente():
    m = generadores.slim_jim(145.0, 3.0)
    p = generadores.slim_jim_por_defecto(145.0, 3.0)
    assert len(m.hilos) == 9
    puente = m.hilos[m.puerto.hilo - 1]
    assert puente.segmentos % 2 == 1 and m.puerto.segmento == puente.segmentos // 2 + 1
    # el hilo derecho tiene el hueco entre su tramo inferior y el superior
    arriba_inferior = m.hilos[4].fin[2]
    abajo_superior = m.hilos[5].inicio[2]
    assert abs((abajo_superior - arriba_inferior) * 1000 - p["hueco_mm"]) < 1e-6


def test_el_slim_jim_valida_las_cotas():
    with pytest.raises(ValueError):
        generadores.slim_jim(145.0, 3.0, largo_mm=500.0)         # el radiador no cabe sobre el hueco
    with pytest.raises(ValueError):
        generadores.slim_jim(145.0, 3.0, hueco_mm=2.0)


def test_la_helice_y_el_windom_validan_las_cotas():
    with pytest.raises(ValueError):
        generadores.helice(435.0, 3.0, vueltas=1)
    with pytest.raises(ValueError):
        generadores.helice(435.0, 3.0, plano_mm=100.0)           # plano menor que la hélice
    with pytest.raises(ValueError):
        generadores.windom(7.1, 2.0, posicion=0.7)
    with pytest.raises(ValueError):
        disenar("helice", 435.0, 3.0, ajustar=False, elementos=1)


def test_la_helice_tiene_el_paso_y_las_vueltas_pedidos():
    m = generadores.helice(435.0, 3.0, vueltas=5)
    p = generadores.helice_por_defecto(435.0, 5)
    zs = [h.fin[2] for h in m.hilos[1:1 + 5 * generadores.HEL_CORDAS]]
    assert abs((zs[-1] - zs[0]) * 1000 / (5 - 1.0 / generadores.HEL_CORDAS) - p["paso_mm"]) < 0.5
    assert m.puerto.hilo == 1 and m.puerto.segmento == 1


def test_el_windom_tiene_la_fuente_a_un_tercio():
    m = generadores.windom(7.1, 2.0)
    corto, largo = m.hilos[0].longitud, m.hilos[1].longitud
    assert abs(corto / (corto + largo) - generadores.WINDOM_POS) < 1e-9
    assert m.suelo is not None


def test_los_tipos_nuevos_estan_en_las_categorias_y_la_galeria():
    from wire import ganancias, miniaturas
    from wire.diseno import CATEGORIAS, ESTADO_TIPO, RESUMEN, TIPOS
    todos = {t for _, _, ts in CATEGORIAS for t in ts}
    for t in ("slim_jim", "helice", "windom"):
        assert t in TIPOS and t in todos and t in RESUMEN
        assert "sin medir" in ESTADO_TIPO[t]
        assert t in miniaturas.MINIATURAS
        assert ganancias.tabla()[t] > 0


def test_el_windom_es_de_hf_y_acepta_altura_y_suelo():
    d = disenar("windom", 7.1, 2.0, ajustar=False, altura_m=12, suelo="bueno")
    assert d.geometria["altura_mm"] == 12000 and d.geometria["suelo"] == "bueno" and d.geometria["relacion"] == 4.0
    assert d.modelo().suelo is not None


# ---------------------------------------------------------------- con motor

@necesita_motor
def test_el_slim_jim_converge_al_doblar_los_segmentos():
    f = 145.0
    z1 = _z(generadores.slim_jim(f, 3.0), f).z[0]
    z2 = _z(generadores.slim_jim(f, 3.0, densidad=2 * generadores.DENSIDAD_JPOLE), f).z[0]
    assert abs(z1 - z2) / abs(z2) < 0.03


@necesita_motor
def test_el_slim_jim_ajustado_adapta_a_50_ohm():
    from wire.ajuste import ajustar_slim_jim
    r = ajustar_slim_jim(145.0, 3.0)["resultados"]
    assert r["roe"] < 1.15 and 2.0 < r["ganancia_dBi"] < 3.5
    assert abs(r["f_minimo_roe_MHz"] - 145.0) < 0.5


@necesita_motor
def test_la_helice_converge_y_es_circular():
    f = 435.0
    a = _z(generadores.helice(f, 3.0), f)
    b = _z(generadores.helice(f, 3.0, densidad=2.0), f)
    assert abs(a.z[0] - b.z[0]) / abs(b.z[0]) < 0.06
    assert abs(a.ganancia_max[0] - b.ganancia_max[0]) < 0.4
    assert 7.5 < a.ganancia_max[0] < 11.0
    assert motor.razon_axial_dB(generadores.helice(f, 3.0), f) < 3.0       # circular en el eje


@necesita_motor
def test_la_helice_gana_con_las_vueltas():
    f = 435.0
    g4 = _z(generadores.helice(f, 3.0, vueltas=4), f).ganancia_max[0]
    g8 = _z(generadores.helice(f, 3.0, vueltas=8), f).ganancia_max[0]
    assert g8 > g4 + 1.5


@necesita_motor
def test_la_helice_ajustada():
    from wire.ajuste import ajustar_helice
    r = ajustar_helice(435.0, 3.0)["resultados"]
    assert r["ganancia_eje_dBi"] > 8.0 and r["razon_axial_dB"] < 3.0 and 80 < r["z_adaptador_ohm"] < 160 and r["roe"] < 2.0


@necesita_motor
def test_el_windom_converge_y_trabaja_en_los_armonicos_pares():
    f = 7.1
    a = _z(generadores.windom(f, 2.0), f, 200.0)
    b = _z(generadores.windom(f, 2.0, densidad=2.0), f, 200.0)
    assert abs(a.z[0] - b.z[0]) / abs(b.z[0]) < 0.03
    m = generadores.windom(f, 2.0)
    assert _z(m, 14.2, 200.0).roe[0] < 3.0 and _z(m, 28.5, 200.0).roe[0] < 3.5
    assert _z(m, 21.2, 200.0).roe[0] > 8.0          # el 3.er armónico cae en un máximo de impedancia


@necesita_motor
def test_el_windom_ajustado():
    from wire.ajuste import ajustar_windom
    r = ajustar_windom(7.1, 2.0)
    assert 0.28 <= r["geometria"]["posicion"] <= 0.38
    bandas = {b["banda"]: b for b in r["resultados"]["bandas"]}
    assert set(bandas) == {"40 m", "20 m", "10 m"}
    assert bandas["40 m"]["roe"] < 2.0 and bandas["20 m"]["roe"] < 2.5
    assert all(4 < b["ganancia_dBi"] + 3 < 14 for b in bandas.values())


@necesita_motor
@pytest.mark.parametrize("tipo, f, d", [("slim_jim", 145.0, 3.0), ("windom", 7.1, 2.0)])
def test_disenar_con_motor_deja_estado_simulado(tipo, f, d):
    di = disenar(tipo, f, d)
    assert di.estado == "Simulado" and di.resultados["roe"] < 2.6
    assert di.modelo().hilos
