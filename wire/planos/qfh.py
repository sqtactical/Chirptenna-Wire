"""Hoja de la hélice cuadrifilar (QFH): vista, lista de corte, resultados simulados y montaje (sin escala, una hoja)."""

from __future__ import annotations

import math

from ..diseno import Diseno
from ..i18n import tr
from .comun import fmt, frecuencia, hoja_a4, regla, seccion, tabla, texto_banda
from .hoja import COBRE, GRIS, PVC, ROJO, TINTA, VERDE, Cota, Hoja, Linea, Rect, Texto


def hojas(diseno: Diseno, fecha: str) -> list[Hoja]:
    return [_hoja(diseno)]


def _hoja(diseno: Diseno) -> Hoja:
    g, r, d, sob = diseno.geometria, diseno.resultados, diseno.diametro_mm, diseno.sobrante_mm
    rr, hh, brazo = g["radio_mm"], g["alto_mm"], g["brazo_mm"]
    hoja = hoja_a4(diseno, tr("QFH · {0} MHz ({1})", frecuencia(diseno.f_MHz), texto_banda(diseno.f_MHz)),
                   tr("Dos lazos de media vuelta cruzados a 90°, de radio {0} y alto {1} · línea de fase de λ/4 en coaxial de 75 Ω", fmt(rr, 0) + " mm", fmt(hh, 0) + " mm"))
    seccion(hoja, 14, 33, tr("VISTA GENERAL"), tr("Sin escala · vista de frente: cada lazo es un anillo de dos brazos, una barra arriba y otra abajo"))
    xc, yt, yb, a = 105.0, 50.0, 100.0, 22.0
    for fase, color in ((0, COBRE), (1, ROJO)):
        k = 1 if fase == 0 else 0.55
        hoja.anadir(Linea(xc - a * k, yt, xc + a * k, yt, color, 1.0), Linea(xc - a * k, yb, xc + a * k, yb, color, 1.0))
        puntos = [(xc - a * k * math.cos(math.pi * t / 12), yt + (yb - yt) * t / 12) for t in range(13)]
        for p0, p1 in zip(puntos[:-1], puntos[1:]):
            hoja.anadir(Linea(p0[0], p0[1], p1[0], p1[1], color, 1.0), Linea(2 * xc - p0[0], p0[1], 2 * xc - p1[0], p1[1], color, 1.0))
    hoja.anadir(Linea(xc, yb, xc, yb + 14, GRIS, 0.6, (1.2, 0.8)), Rect(xc - 4, yb + 1, 8, 5, TINTA, 0.3, PVC),
                Texto(xc + 8, yb + 12, tr("coaxial de 50 Ω con choke"), 5.4, GRIS),
                Cota(xc + a + 12, yt, xc + a + 12, yb, fmt(hh, 0) + " mm", tam=5.4, ref1=(xc + a, yt), ref2=(xc + a, yb)),
                Cota(xc - a, yt - 8, xc + a, yt - 8, tr("Ø {0}", fmt(2 * rr, 0) + " mm"), tam=5.4, ref1=(xc - a, yt), ref2=(xc + a, yt)),
                Texto(xc - a - 6, yt + 25, tr("lazo grande y pequeño\nson iguales: se cruzan a 90°"), 5.2, GRIS, ancla="derecha"))
    seccion(hoja, 14, 124, tr("LISTA DE CORTE"), tr("Corta con el sobrante y ajusta después"), VERDE)
    filas = [[tr("Brazo helicoidal, Ø {0} mm", fmt(d, 1)), "4", fmt(brazo, 0) + " mm", fmt(brazo + sob, 0) + " mm"],
             [tr("Barra de arriba o de abajo, Ø {0} mm", fmt(d, 1)), "4", fmt(2 * rr, 0) + " mm", fmt(2 * rr + sob, 0) + " mm"],
             [tr("Línea de fase de λ/4 (coaxial de 75 Ω, VF {0})", fmt(g["vf_linea"], 2)), "1", fmt(g["linea_mm"], 0) + " mm", "—"],
             [tr("Tubo de PVC de soporte, Ø {0} mm", fmt(2 * rr - 2 * d, 0)), "1", fmt(hh + 100, 0) + " mm", "—"]]
    y = tabla(hoja, 14, 136, [0, 82, 100, 128], [tr("Pieza"), tr("Cant."), tr("Final"), tr("Cortar a")], filas, 168)
    if r:
        seccion(hoja, 14, y + 4, tr("SIMULADO (NEC2) · SIN MEDIR"), tr("Espacio libre, línea de fase ideal"), VERDE)
        signo = "+" if r["x_ohm"] >= 0 else "−"
        hoja.anadir(Texto(14, y + 16, tr("Z = {0} {1} j{2} Ω · ROE {3} · ganancia {4} dBi\nRazón axial hacia el cénit: {5} dB (0 = circular perfecta)",
                                         fmt(r["r_ohm"], 0), signo, fmt(abs(r["x_ohm"]), 0), fmt(r["roe"], 2), fmt(r["ganancia_dBi"], 1),
                                         fmt(r["razon_axial_cenit_dB"], 1)), 6.3))
        y += 28
    else:
        seccion(hoja, 14, y + 4, tr("SIN SIMULAR"), tr("Cotas de partida, sin ajustar"))
        hoja.anadir(Texto(14, y + 16, tr("Simula el diseño en el escritorio (PyNEC) o\nabre el .nec en 4nec2/xnec2c."), 6.3))
        y += 22
    pasos = [tr("• Enrolla los brazos en media vuelta (180°) sobre el tubo: el desarrollo de cada brazo es una diagonal de {0} de ancho y {1} de alto.",
                fmt(math.pi * rr, 0) + " mm", fmt(hh, 0) + " mm"),
             tr("• Los dos lazos van girados 90° uno respecto al otro y las barras de cada uno no se tocan: sepáralas unos milímetros."),
             tr("• El primer lazo se alimenta en el centro de su barra de abajo; el segundo, por la línea de λ/4 desde el mismo punto."),
             tr("• Solo se mide la razón axial en el cénit y la ROE; el patrón completo (casi un hemisferio) y las pérdidas de la línea no están afinados.")]
    hoja.anadir(Texto(14, y + 6, "\n".join(pasos), 6.0))
    hoja.anadir(Texto(14, 232, tr("Simulado, sin medir: el tubo de soporte, el mástil y el cable de bajada no están en el modelo."), 6.0, ROJO))
    regla(hoja, 14, 244)
    return hoja
