"""Hoja de la Yagi horizontal de HF de 2 o 3 elementos: vista desde arriba, lista de corte, resultados simulados y montaje.

Una sola hoja sin escala. Los valores del montaje (boom, mástil, rotor, balun) son los habituales de aficionado, sin verificar.
"""

from __future__ import annotations

from ..diseno import Diseno
from ..i18n import tr
from .comun import fmt, frecuencia, hoja_a4, regla, seccion, tabla, texto_banda
from .hf import SUELO_NOMBRE, _m
from .hoja import COBRE, GRIS, PVC, ROJO, TINTA, VERDE, Cota, Hoja, Linea, Rect, Texto


def hojas(diseno: Diseno, fecha: str) -> list[Hoja]:
    return [_hoja(diseno)]


def _hoja(diseno: Diseno) -> Hoja:
    g, r, d, sob = diseno.geometria, diseno.resultados, diseno.diametro_mm, diseno.sobrante_mm
    n = int(g["n_elementos"])
    hoja = hoja_a4(diseno, tr("Yagi de HF de {0} elementos · {1} MHz ({2})", n, frecuencia(diseno.f_MHz), texto_banda(diseno.f_MHz)),
                   tr("Horizontal a {0} sobre suelo {1} · coaxial de 50 Ω con balun 1:1", _m(g["altura_mm"], diseno), tr(SUELO_NOMBRE[g["suelo"]])))
    seccion(hoja, 14, 33, tr("VISTA DESDE ARRIBA"), tr("Sin escala · delante hacia la derecha"))
    elementos = [(tr("reflector"), g["reflector_mm"], 0.0), (tr("excitado"), g["excitado_mm"], g["sep_reflector_mm"])]
    if n == 3:
        elementos.append((tr("director"), g["director_mm"], g["sep_reflector_mm"] + g["sep_director_mm"]))
    y0, ancho_max = 82.0, 26.0
    largo_boom = elementos[-1][2]
    esc_x, mayor = 120.0 / largo_boom, max(e[1] for e in elementos)
    x0 = 40.0
    hoja.anadir(Linea(x0, y0, x0 + largo_boom * esc_x, y0, TINTA, 1.6))
    for nombre, largo, pos in elementos:
        x = x0 + pos * esc_x
        mitad = ancho_max * largo / mayor
        hoja.anadir(Linea(x, y0 - mitad, x, y0 + mitad, COBRE, 2.4), Texto(x, y0 + ancho_max + 5, f"{nombre}\n{_m(largo, diseno)}", 5.4, ancla="centro"))
        if nombre == tr("excitado"):
            hoja.anadir(Rect(x - 3, y0 - 3, 6, 6, TINTA, 0.3, PVC))
    hoja.anadir(Cota(x0, y0 - ancho_max - 6, x0 + g["sep_reflector_mm"] * esc_x, y0 - ancho_max - 6, _m(g["sep_reflector_mm"], diseno), tam=5.2,
                     ref1=(x0, y0 - ancho_max), ref2=(x0 + g["sep_reflector_mm"] * esc_x, y0 - ancho_max)))
    if n == 3:
        xe = x0 + g["sep_reflector_mm"] * esc_x
        hoja.anadir(Cota(xe, y0 - ancho_max - 6, x0 + largo_boom * esc_x, y0 - ancho_max - 6, _m(g["sep_director_mm"], diseno), tam=5.2,
                         ref1=(xe, y0 - ancho_max), ref2=(x0 + largo_boom * esc_x, y0 - ancho_max)))
    hoja.anadir(Linea(x0 + largo_boom * esc_x + 10, y0, x0 + largo_boom * esc_x + 26, y0, TINTA, 0.8),
                Linea(x0 + largo_boom * esc_x + 22, y0 - 3, x0 + largo_boom * esc_x + 26, y0, TINTA, 0.8),
                Linea(x0 + largo_boom * esc_x + 22, y0 + 3, x0 + largo_boom * esc_x + 26, y0, TINTA, 0.8))
    seccion(hoja, 14, 124, tr("LISTA DE CORTE"), tr("Corta con el sobrante y ajusta después; el largo es el total de cada elemento"), VERDE)
    filas = [[tr("Reflector, tubo Ø {0} mm", fmt(d, 0)), "1", _m(g["reflector_mm"], diseno), _m(g["reflector_mm"] + sob, diseno)],
             [tr("Excitado, tubo Ø {0} mm", fmt(d, 0)), "1", _m(g["excitado_mm"], diseno), _m(g["excitado_mm"] + sob, diseno)]]
    if n == 3:
        filas.append([tr("Director, tubo Ø {0} mm", fmt(d, 0)), "1", _m(g["director_mm"], diseno), _m(g["director_mm"] + sob, diseno)])
    boom = elementos[-1][2]
    filas += [[tr("Boom de aluminio (tubo cuadrado)"), "1", _m(boom + 600, diseno), "—"],
              [tr("Aisladores y abrazaderas (elemento a boom)"), str(n), "—", "—"],
              [tr("Balun 1:1 de corriente y coaxial de 50 Ω"), "1", tr("a medida"), "—"]]
    y = tabla(hoja, 14, 136, [0, 70, 84, 112], [tr("Pieza"), tr("Cant."), tr("Final"), tr("Cortar a")], filas, 150)
    if r and r.get("bandas"):
        seccion(hoja, 14, y + 4, tr("SIMULADO (NEC2) · SIN MEDIR"), tr("Suelo {0}, a 50 Ω: sin hairpin ni gamma", tr(SUELO_NOMBRE[g["suelo"]])), VERDE)
        signo = "+" if r["x_ohm"] >= 0 else "−"
        hoja.anadir(Texto(14, y + 16, tr("Z = {0} {1} j{2} Ω · ROE {3} · ganancia máxima {4} dBi\nA {5}° de elevación: {6} dBi hacia delante, delante/detrás {7} dB",
                                         fmt(r["r_ohm"], 0), signo, fmt(abs(r["x_ohm"]), 0), fmt(r["roe"], 2), fmt(r["ganancia_dBi"], 1),
                                         fmt(r["elevacion_grados"], 0), fmt(r["ganancia_frente_dBi"], 1), fmt(r["relacion_delante_detras_dB"], 0)), 6.3))
        b = r["bandas"][0]
        hoja.anadir(Texto(14, y + 30, tr("En la banda ({0}) la ROE llega a {1} en el peor borde; con tubo más grueso la banda sube y la Yagi se desafina menos.",
                                         b["banda"], fmt(b["roe_max"], 2)), 6.0, VERDE))
        y += 30
    else:
        seccion(hoja, 14, y + 4, tr("SIN SIMULAR"), tr("Cotas de partida, sin ajustar"))
        hoja.anadir(Texto(14, y + 16, tr("Simula el diseño en el escritorio (PyNEC) o\nabre el .nec en 4nec2/xnec2c."), 6.3))
        y += 22
    pasos = [tr("• El excitado va partido en el centro con un aislador; cada mitad a un hilo del balun 1:1 (choke) y el coaxial baja por el mástil."),
             tr("• La separación ancha entre elementos da ≈ 50 Ω sin hairpin ni gamma; si acortas el boom la impedancia baja y hay que adaptarla."),
             tr("• El boom, el mástil y el rotor no están en el modelo y bajan unos kHz por metro de boom metálico: ajusta con el VNA.")]
    hoja.anadir(Texto(14, y + 12, "\n".join(pasos), 6.0))
    hoja.anadir(Texto(14, 235, tr("Simulado, sin medir: elementos de tubo recto sin boom, mástil ni rotor, sobre suelo ideal de una capa."), 6.0, ROJO))
    regla(hoja, 14, 244)
    return hoja
