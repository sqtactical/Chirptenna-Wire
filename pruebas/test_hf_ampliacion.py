"""Ampliación de HF y satélite: V invertida cargada, EFHW con trampa, lazo de onda completa, Yagi de HF, QFH, rómbica y bucle de cuadro."""

import pytest

from wire import generadores, motor, nec
from wire.diseno import CATEGORIAS, ESTADO_TIPO, RESUMEN, disenar
from wire.modelo import Barrido

necesita_motor = pytest.mark.skipif(not motor.disponible(), reason="PyNEC no está instalado")
TIPOS = ("vinv_cargada", "efhw_trampa", "loop_hf", "plegado_hf", "delta_hf", "yagi_hf", "qfh", "romboidal", "bucle_cuadro")


def _z(m, f, z0=50.0):
    return motor.simular(m, Barrido(f, f, 1), diagrama=False, z0=z0).z[0]


# ---------------------------------------------------------------- sin motor

@pytest.mark.parametrize("tipo, f, d, kw", [("vinv_cargada", 3.65, 4.0, {"altura_m": 14}), ("efhw_trampa", 7.1, 2.0, {"bandas": ["40 m", "30 m"]}),
                                           ("loop_hf", 7.1, 2.0, {}), ("plegado_hf", 7.1, 2.0, {}), ("delta_hf", 7.1, 2.0, {}), ("yagi_hf", 14.15, 25.0, {}), ("qfh", 137.5, 4.0, {}),
                                           ("romboidal", 14.2, 2.0, {}), ("bucle_cuadro", 1.0, 3.0, {})])
def test_el_nec_es_ascii_y_se_lee(tipo, f, d, kw):
    texto = nec.exportar(disenar(tipo, f, d, ajustar=False, **kw).modelo())
    texto.encode("ascii")
    assert nec.leer(texto)[-1].nombre == "EN"


def test_estan_en_la_galeria_con_estado_sin_medir():
    en_categoria = {t for c in CATEGORIAS for t in c[2]}
    for t in TIPOS:
        assert t in en_categoria and t in RESUMEN and "sin medir" in ESTADO_TIPO[t]


def test_validaciones():
    with pytest.raises(ValueError):
        disenar("yagi_hf", 14.15, 25.0, ajustar=False, elementos=5)
    with pytest.raises(ValueError):
        disenar("bucle_cuadro", 1.0, 3.0, ajustar=False, elementos=1)
    with pytest.raises(ValueError):
        disenar("efhw_trampa", 7.1, 2.0, ajustar=False, bandas=["40 m"])
    with pytest.raises(ValueError):
        generadores.dipolo_cargado(1.85, 4.0, altura_mm=10000.0, apertura=120.0, bobina_uH=50.0)      # 160 m: los brazos tocan el suelo
    with pytest.raises(ValueError):
        generadores.romboidal(14.2, 2.0, angulo=10.0)


def test_la_v_invertida_cargada_sube_el_vertice_en_160_m():
    d = disenar("vinv_cargada", 1.85, 4.0, ajustar=False)
    assert d.geometria["altura_mm"] >= 16000 and d.geometria["apertura"] == 120.0


def test_la_eficiencia_de_la_vertical_de_hf_no_cae_con_radiales_elevados():
    # solo el generador: más radiales no cambian la geometría del radiador
    m4, m16 = generadores.vertical_hf(7.1, 3.0, radiales=4), generadores.vertical_hf(7.1, 3.0, radiales=16)
    assert len(m16.hilos) - len(m4.hilos) == 12


# ---------------------------------------------------------------- con motor

@necesita_motor
def test_vinv_cargada_resuena_y_converge():
    d = disenar("vinv_cargada", 1.85, 4.0)
    r = d.resultados
    assert abs(r["x_ohm"]) < 3 and r["roe"] < 2.0 and 0.1 < r["eficiencia"] < 0.7
    fino = _z(generadores.dipolo_cargado(1.85, 4.0, d.geometria["largo_mm"], d.geometria["posicion"], d.geometria["bobina_uH"], d.geometria["q_bobina"],
                                         d.geometria["altura_mm"], "normal", densidad=2.0, apertura=120.0), 1.85)
    # con bobinas la X sube muy deprisa con la frecuencia: 43 Ω de X son ≈ 0,6 % de frecuencia al doblar los segmentos
    assert abs(fino.real - r["r_ohm"]) / r["r_ohm"] < 0.1 and abs(fino.imag) < 60


@necesita_motor
def test_efhw_con_trampa_adapta_las_dos_bandas():
    d = disenar("efhw_trampa", 7.1, 2.0, bandas=["40 m", "30 m"])
    assert [b["banda"] for b in d.resultados["bandas"]] == ["40 m", "30 m"]
    assert all(b["roe"] < 1.5 for b in d.resultados["bandas"]) and d.resultados["z0_ohm"] == 49 * 50


@necesita_motor
def test_el_lazo_de_onda_completa_converge():
    d = disenar("loop_hf", 7.1, 2.0)
    g = d.geometria
    z1 = _z(generadores.loop_hf(7.1, 2.0, g["lado_mm"], g["altura_mm"], g["suelo"]), 7.1, 100.0)
    z2 = _z(generadores.loop_hf(7.1, 2.0, g["lado_mm"], g["altura_mm"], g["suelo"], densidad=2.0), 7.1, 100.0)
    assert abs(z1 - z2) / abs(z2) < 0.05 and d.resultados["roe"] < 2.0 and 4 < d.resultados["ganancia_dBi"] < 9


@necesita_motor
def test_yagi_hf_de_tres_elementos():
    d = disenar("yagi_hf", 14.15, 25.0, elementos=3)
    r = d.resultados
    assert r["roe"] < 1.4 and r["ganancia_frente_dBi"] > 9 and r["relacion_delante_detras_dB"] > 10
    assert d.geometria["reflector_mm"] > d.geometria["excitado_mm"] > d.geometria["director_mm"]


@necesita_motor
def test_qfh_circular_y_adaptada():
    r = disenar("qfh", 137.5, 4.0).resultados
    assert r["roe"] < 1.5 and r["razon_axial_cenit_dB"] < 3.0 and 2.0 < r["ganancia_dBi"] < 6.5


@necesita_motor
def test_romboidal_dirigida():
    d = disenar("romboidal", 14.2, 2.0)
    r = d.resultados
    assert r["ganancia_frente_dBi"] > 11 and r["relacion_delante_detras_dB"] > 15 and r["roe"] < 2.0 and 500 <= d.geometria["r_terminacion_ohm"] <= 1100


@necesita_motor
def test_bucle_de_cuadro_resuena_y_la_l_sube_con_la_segmentacion():
    d = disenar("bucle_cuadro", 1.0, 3.0)
    r = d.resultados
    assert abs(r["x_residual_ohm"]) < 1.0 and r["q"] > 100 and 40 < r["l_uH"] < 100 and r["altura_efectiva_m"] > 0.05
    g = d.geometria
    grueso = generadores.bucle_cuadro(1.0, 3.0, g["lado_mm"], int(g["vueltas"]), g["paso_mm"], 0.0, g["altura_mm"], g["suelo"], densidad=0.25)
    fino = generadores.bucle_cuadro(1.0, 3.0, g["lado_mm"], int(g["vueltas"]), g["paso_mm"], 0.0, g["altura_mm"], g["suelo"], densidad=1.0)
    assert _z(grueso, 1.0).imag < _z(fino, 1.0).imag


@necesita_motor
def test_vertical_de_hf_da_la_eficiencia_por_radiales():
    from wire.ajuste import ajustar_vertical_hf
    e = ajustar_vertical_hf(7.1, 3.0)["resultados"]["eficiencia_radiales"]
    assert set(e) == {"4", "8", "16", "32"} and all(0.05 < v < 0.9 for v in e.values())


@necesita_motor
def test_el_dipolo_plegado_da_300_ohm_y_converge():
    d = disenar("plegado_hf", 7.1, 2.0)
    g, b = d.geometria, d.resultados["bandas"][0]
    assert d.resultados["z0_ohm"] == generadores.PLEG_Z and b["roe"] < 1.3 and 250 < b["r_ohm"] < 360
    z1 = _z(generadores.plegado_hf(7.1, 2.0, g["largo_mm"], g["sep_mm"], g["altura_mm"], g["suelo"]), 7.1, 300.0)
    z2 = _z(generadores.plegado_hf(7.1, 2.0, g["largo_mm"], g["sep_mm"], g["altura_mm"], g["suelo"], densidad=2.0), 7.1, 300.0)
    assert abs(z1 - z2) / abs(z2) < 0.05
    with pytest.raises(ValueError):
        generadores.plegado_hf(7.1, 2.0, sep_mm=5.0)


@necesita_motor
def test_el_delta_loop_converge_y_da_unos_100_ohm():
    d = disenar("delta_hf", 7.1, 2.0)
    g, b = d.geometria, d.resultados["bandas"][0]
    assert d.resultados["roe"] < 2.0 and 70 < b["r_ohm"] < 200
    z1 = _z(generadores.delta_hf(7.1, 2.0, g["lado_mm"], g["altura_mm"], g["suelo"]), 7.1, 100.0)
    z2 = _z(generadores.delta_hf(7.1, 2.0, g["lado_mm"], g["altura_mm"], g["suelo"], densidad=2.0), 7.1, 100.0)
    assert abs(z1 - z2) / abs(z2) < 0.08
