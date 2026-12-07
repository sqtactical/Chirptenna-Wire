"""Hojas de las verticales de MF, LF y 160 m con radiales: L invertida, T, top hat (paraguas) y acortada con bobina.

Dos hojas sin escala: la antena (vista, lista de corte y resultados con la **eficiencia**) y la bobina de carga, la red de adaptación y
los radiales. Las cifras de pérdidas del suelo en LF salen del suelo de NEC2 y son optimistas: son un orden de magnitud, no una medida.
"""

from __future__ import annotations

import math

from ..diseno import Diseno
from ..i18n import tr
from .comun import fmt, frecuencia, grafica_roe, hoja_a4, regla, seccion, tabla, texto_banda
from .hf import SUELO_NOMBRE, _m
from .hoja import COBRE, GRIS, PVC, ROJO, TINTA, VERDE, Cota, Hoja, Linea, Rect, Texto

SOMBREROS = {"l_invertida": "L", "vertical_t": "T", "vertical_top_hat": "paraguas", "vertical_acortada": "ninguno"}


def _nombre(diseno: Diseno) -> str:
    return {"l_invertida": tr("L invertida"), "vertical_t": tr("Vertical en T"), "vertical_top_hat": tr("Vertical con sombrero (top hat)"),
            "vertical_acortada": tr("Vertical acortada con bobina")}[diseno.tipo]


def hojas(diseno: Diseno, fecha: str) -> list[Hoja]:
    return [_hoja_antena(diseno), _hoja_bobina(diseno)]


def _kHz(f_MHz: float) -> str:
    return tr("{0} kHz", fmt(f_MHz * 1000, 1)) if f_MHz < 1.0 else tr("{0} MHz", frecuencia(f_MHz))


def _vista(hoja: Hoja, diseno: Diseno) -> None:
    g, t = diseno.geometria, diseno.tipo
    alto, lh, rl = g["alto_mm"] / 1000, g["largo_sombrero_mm"] / 1000, g["radial_mm"] / 1000
    yb, xc = 84.0, 105.0
    esc = min(40.0 / alto, 80.0 / max(lh if t != "vertical_acortada" else 0.0, rl, 1.0))
    top = yb - alto * esc
    hoja.anadir(Linea(20, yb, 196, yb, GRIS, 0.6), Texto(196, yb + 4, tr("suelo"), 5.4, GRIS, ancla="derecha"),
                Linea(xc - rl * esc, yb - 0.6, xc + rl * esc, yb - 0.6, COBRE, 0.5),
                Texto(xc + rl * esc, yb + 4, tr("{0} radiales de {1}", fmt(g["radiales"], 0), _m(g["radial_mm"], diseno)), 5.2, ancla="derecha"),
                Linea(xc, yb, xc, top, COBRE, 1.0), Cota(xc - 8, yb, xc - 8, top, tr("vertical {0}", _m(g["alto_mm"], diseno)), tam=5.2))
    if t == "l_invertida":
        hoja.anadir(Linea(xc, top, xc + lh * esc, top, COBRE, 1.0),
                    Cota(xc, top - 6, xc + lh * esc, top - 6, tr("horizontal {0}", _m(g["largo_sombrero_mm"], diseno)), tam=5.2, ref1=(xc, top), ref2=(xc + lh * esc, top)))
    elif t in ("vertical_t", "vertical_top_hat"):
        hoja.anadir(Linea(xc - lh * esc, top, xc + lh * esc, top, COBRE, 1.0))
        if t == "vertical_top_hat":
            for k in (-1, 1):
                hoja.anadir(Linea(xc, top, xc + k * lh * esc * 0.7, top - 3.0, COBRE, 0.5))
        etiqueta = tr("2 brazos de {0}", _m(g["largo_sombrero_mm"], diseno)) if t == "vertical_t" else tr("{0} radios de {1}", fmt(g["radios"], 0), _m(g["largo_sombrero_mm"], diseno))
        hoja.anadir(Cota(xc, top - 6, xc + lh * esc, top - 6, etiqueta, tam=5.2, ref1=(xc, top), ref2=(xc + lh * esc, top)))
    if g["bobina_uH"] > 0:
        hoja.anadir(Rect(xc + 2, yb - 7, 10, 5, TINTA, 0.3, PVC), Texto(xc + 14, yb - 3.5, tr("bobina {0} µH", fmt(g["bobina_uH"], 1)), 5.2))
    hoja.anadir(Linea(xc + 4, yb, xc + 4, yb + 8, TINTA, 0.4), Texto(xc + 6, yb + 8, tr("coaxial"), 5.2, GRIS))


def _hoja_antena(diseno: Diseno) -> Hoja:
    g, r, d, u_s = diseno.geometria, diseno.resultados, diseno.diametro_mm, diseno.sobrante_mm
    f = diseno.f_MHz
    hoja = hoja_a4(diseno, tr("{0} · {1} ({2})", _nombre(diseno), _kHz(f), texto_banda(f)),
                   tr("Radiales a {0} sobre suelo {1} · alimentada con coaxial de 50 Ω en la base", _m(g["altura_mm"], diseno), tr(SUELO_NOMBRE[g["suelo"]])))
    seccion(hoja, 14, 33, tr("VISTA GENERAL"), tr("Vista lateral, sin escala"))
    _vista(hoja, diseno)
    seccion(hoja, 14, 99, tr("LISTA DE CORTE"), tr("Corta con el sobrante y ajusta después"), VERDE)
    hilo = tr("Hilo, Ø {0} mm", fmt(d, 1))
    filas = [[hilo + " · " + tr("vertical"), "1", _m(g["alto_mm"], diseno), _m(g["alto_mm"] + u_s, diseno)]]
    if diseno.tipo == "l_invertida":
        filas.append([hilo + " · " + tr("horizontal"), "1", _m(g["largo_sombrero_mm"], diseno), _m(g["largo_sombrero_mm"] + u_s, diseno)])
    elif diseno.tipo == "vertical_t":
        filas.append([hilo + " · " + tr("brazo"), "2", _m(g["largo_sombrero_mm"], diseno), _m(g["largo_sombrero_mm"] + u_s, diseno)])
    elif diseno.tipo == "vertical_top_hat":
        filas.append([hilo + " · " + tr("radio del sombrero"), fmt(g["radios"], 0), _m(g["largo_sombrero_mm"], diseno), _m(g["largo_sombrero_mm"] + u_s, diseno)])
    filas.append([tr("Radial, hilo de 2 mm"), fmt(g["radiales"], 0), _m(g["radial_mm"], diseno), _m(g["radial_mm"] + u_s, diseno)])
    if g["bobina_uH"] > 0:
        filas.append([tr("Bobina de carga (hoja 2)"), "1", tr("{0} µH", fmt(g["bobina_uH"], 1)), "—"])
    filas += [[tr("Aisladores de extremos, cuerda"), "—", "—", "—"], [tr("Coaxial RG-213 y choke 1:1 en la base"), "1", tr("a medida"), "—"]]
    y = tabla(hoja, 14, 111, [0, 76, 90, 120], [tr("Pieza"), tr("Cant."), tr("Final"), tr("Cortar a")], filas, 160)
    if r:
        seccion(hoja, 14, y + 4, tr("SIMULADO (NEC2) · SIN MEDIR"), tr("Suelo {0} (Sommerfeld) · el suelo de NEC2 da pérdidas optimistas en LF", tr(SUELO_NOMBRE[g["suelo"]])), VERDE)
        signo = "+" if r["x_ohm"] >= 0 else "−"
        lineas = [tr("Z = {0} {1} j{2} Ω · ROE {3}{4}", fmt(r["r_ohm"], 1), signo, fmt(abs(r["x_ohm"]), 1), fmt(min(r["roe"], 99.9), 2),
                     tr(" (con la red en L)") if g["bobina_uH"] > 0 else ""),
                  tr("Eficiencia: {0} % de la potencia sale al espacio (sin onda de superficie)", fmt(100 * r["eficiencia"], 1)),
                  tr("Ganancia máxima {0} dBi", fmt(r["ganancia_dBi"], 1))]
        if r.get("f_inferior_roe2_kHz"):
            lineas.append(tr("ROE < 2 de {0} a {1} kHz", fmt(r["f_inferior_roe2_kHz"], 1), fmt(r["f_superior_roe2_kHz"], 1)))
        hoja.anadir(Texto(14, y + 16, "\n".join(lineas), 6.3))
        banda = None
        grafica_roe(hoja, 120, y + 6, 76, 28, r["barrido"]["f_MHz"], r["barrido"]["roe"], banda)
    else:
        seccion(hoja, 14, y + 4, tr("SIN SIMULAR"), tr("Cotas de partida, sin ajustar"))
        hoja.anadir(Texto(14, y + 16, tr("Simula el diseño en el escritorio (PyNEC) o\nabre el .nec en 4nec2/xnec2c."), 6.3))
    regla(hoja, 14, 244)
    return hoja


def _vueltas(l_uh: float, forma_mm: float, hilo_mm: float) -> tuple[int, float]:
    """Vueltas y largo (mm) de una bobina de una capa con las espiras juntas (Wheeler, en pulgadas); sin tope razonable devuelve (0, 0)."""
    d_in = forma_mm / 25.4
    paso = (hilo_mm + 0.3) / 25.4
    for n in range(1, 1500):
        largo = n * paso
        if n * n * d_in * d_in / (18 * d_in + 40 * largo) >= l_uh:
            return n, largo * 25.4
    return 0, 0.0


def _hoja_bobina(diseno: Diseno) -> Hoja:
    g, r, f = diseno.geometria, diseno.resultados, diseno.f_MHz
    hoja = hoja_a4(diseno, tr("Bobina, red de adaptación y radiales"), tr("Lo que hace falta además de los hilos · valores de partida de la simulación"))
    y = 33.0
    if g["bobina_uH"] > 0 and r:
        seccion(hoja, 14, y, tr("BOBINA DE CARGA Y RED EN L"), tr("Resistencia de entrada baja: se resuena con la bobina y se sube a 50 Ω con un condensador"), VERDE)
        forma, hilo = 150.0, 2.0
        n, largo = _vueltas(g["bobina_uH"], forma, hilo)
        cuerpo = [[tr("Bobina en serie"), tr("{0} µH, Q {1}", fmt(g["bobina_uH"], 1), fmt(g["q_bobina"], 0)),
                   (tr("≈ {0} vueltas de hilo Ø {1} mm juntas en un tubo de PVC de Ø {2} mm ({3} mm de largo)", str(n), fmt(hilo, 1), fmt(forma, 0), fmt(largo, 0))
                    if n else tr("más de 1500 vueltas en una capa: hazla en varias capas o en cesta y mídela"))],
                  [tr("Condensador en paralelo"), tr("{0} pF", fmt(r["c_adaptador_pF"], 0)), tr("en el lado del coaxial; variable o en pasos, para afinar; tensión alta si hay potencia")],
                  [tr("R de la bobina"), tr("{0} Ω", fmt(r["r_bobina_ohm"], 1)), tr("la pérdida de una bobina de Q {0} (parte de la eficiencia)", fmt(g["q_bobina"], 0))]]
        y = tabla(hoja, 14, y + 12, [0, 42, 74], [tr("Pieza"), tr("Valor"), tr("Montaje")], cuerpo, 184)
        hoja.anadir(Texto(14, y + 3, tr("Con la antena, la R de entrada (suma de radiación, suelo y bobina) es de {0} Ω: sin la red de arriba la ROE es {1}.",
                                         fmt(r["r_ohm"], 1), fmt(min(r["roe_sin_adaptador"], 99.9), 1)), 6.0, VERDE))
        y += 14
    else:
        seccion(hoja, 14, y, tr("ADAPTACIÓN"), tr("Sin bobina de carga"), VERDE)
        hoja.anadir(Texto(14, y + 12, tr("La L invertida mide ≈ 0,235 λ de hilo en total: es resonante y no lleva bobina. Su ROE es la de la tabla de la hoja 1; con un\n"
                                         "acoplador o una red en L se lleva a 1."), 6.3))
        y += 28
    seccion(hoja, 14, y, tr("RADIALES Y SUELO"), tr("Lo que más cambia el resultado"), VERDE)
    if r and r.get("eficiencia_radiales"):
        filas = [[k, fmt(100 * v, 1) + " %"] for k, v in sorted(r["eficiencia_radiales"].items(), key=lambda kv: int(kv[0]))]
        y = tabla(hoja, 14, y + 12, [0, 40], [tr("Radiales"), tr("Eficiencia simulada")], filas, 90)
    else:
        y += 12
    pasos = [tr("• Los radiales van tendidos sobre el suelo o enterrados a pocos cm; todos unidos en la base de la vertical."),
             tr("• Mejor muchos radiales cortos que pocos largos: dobla su número antes de alargarlos."),
             tr("• En LF y MF la pérdida del suelo domina: la simulación (NEC2) la subestima. Mide la R de entrada en tu terreno."),
             tr("• Una vertical de LF o MF mide λ/50 o menos: la eficiencia típica real es del 1 al 20 % (la de la tabla es un techo)."),
             tr("• Con alta tensión en la bobina y el sombrero (kV con 100 W) usa aisladores y distancia al suelo y a los árboles.")]
    hoja.anadir(Texto(14, y + 5, "\n".join(pasos), 6.2))
    hoja.anadir(Texto(14, 215, tr("Todo «Simulado, sin medir»: la bobina real, el suelo de tu terreno y los objetos cerca cambian R y la sintonía; afina con el VNA."), 6.0, ROJO))
    regla(hoja, 14, 244)
    return hoja
