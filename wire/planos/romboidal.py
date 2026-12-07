"""Hoja de la rómbica terminada de HF: vista desde arriba, lista de corte, resultados simulados y montaje (una hoja, sin escala)."""

from __future__ import annotations

import math

from ..diseno import Diseno
from ..i18n import tr
from .comun import fmt, frecuencia, hoja_a4, regla, seccion, tabla, texto_banda
from .hf import SUELO_NOMBRE, _m
from .hoja import COBRE, GRIS, PVC, ROJO, TINTA, VERDE, Cota, Hoja, Linea, Rect, Texto


def hojas(diseno: Diseno, fecha: str) -> list[Hoja]:
    return [_hoja(diseno)]


def _hoja(diseno: Diseno) -> Hoja:
    g, r, d, sob = diseno.geometria, diseno.resultados, diseno.diametro_mm, diseno.sobrante_mm
    pata, ang, rt = g["pata_mm"], g["angulo"], g["r_terminacion_ohm"]
    hoja = hoja_a4(diseno, tr("Rómbica terminada · {0} MHz ({1})", frecuencia(diseno.f_MHz), texto_banda(diseno.f_MHz)),
                   tr("Cuatro patas de {0} a {1} del eje, a {2} sobre suelo {3} · terminada con {4} Ω", _m(pata, diseno), fmt(ang, 0) + "°",
                      _m(g["altura_mm"], diseno), tr(SUELO_NOMBRE[g["suelo"]]), fmt(rt, 0)))
    seccion(hoja, 14, 33, tr("VISTA DESDE ARRIBA"), tr("Sin escala · delante hacia la derecha, donde está la resistencia"))
    a = math.radians(ang)
    cx, cy = 105.0, 68.0
    mx, my = 70.0, 24.0
    v = [(cx - mx, cy), (cx, cy - my), (cx + mx, cy), (cx, cy + my)]
    for p, q in zip(v, v[1:] + v[:1]):
        hoja.anadir(Linea(p[0], p[1], q[0], q[1], COBRE, 1.1))
    hoja.anadir(Rect(v[0][0] - 3, v[0][1] - 3, 6, 6, TINTA, 0.3, PVC), Texto(v[0][0] - 4, v[0][1] + 10, tr("alimentación y\ntransformador 16:1"), 5.2, GRIS),
                Rect(v[2][0] - 3, v[2][1] - 4, 6, 8, TINTA, 0.3, PVC), Texto(v[2][0] + 5, v[2][1] + 10, tr("{0} Ω", fmt(rt, 0)), 5.4, GRIS),
                Cota(v[0][0], cy + my + 6, v[2][0], cy + my + 6, tr("largo {0}", _m(2 * pata * math.cos(a), diseno)), tam=5.2,
                     ref1=(v[0][0], cy + 3), ref2=(v[2][0], cy + 3)),
                Texto(cx, cy - my - 4, tr("pata {0}", _m(pata, diseno)), 5.4, ancla="centro"))
    seccion(hoja, 14, 108, tr("LISTA DE CORTE"), tr("Corta con el sobrante; el hilo va tenso entre postes"), VERDE)
    filas = [[tr("Hilo de cobre o de acero cobreado, Ø {0} mm", fmt(d, 1)), "4", _m(pata, diseno), _m(pata + sob, diseno)],
             [tr("Poste o torre de {0} (un vértice cada uno)", _m(g["altura_mm"], diseno)), "4", "—", "—"],
             [tr("Resistencia no inductiva de {0} Ω, ≥ {1} W", fmt(rt, 0), fmt(50, 0)), "1", "—", "—"],
             [tr("Transformador 16:1 (800 Ω a 50 Ω) con ferrita"), "1", "—", "—"],
             [tr("Aisladores de poste y cuerdas"), "4", "—", "—"]]
    y = tabla(hoja, 14, 120, [0, 92, 106, 134], [tr("Pieza"), tr("Cant."), tr("Final"), tr("Cortar a")], filas, 170)
    if r and r.get("bandas"):
        seccion(hoja, 14, y + 4, tr("SIMULADO (NEC2) · SIN MEDIR"), tr("Suelo {0}, contra 800 Ω: transformador ideal", tr(SUELO_NOMBRE[g["suelo"]])), VERDE)
        signo = "+" if r["x_ohm"] >= 0 else "−"
        hoja.anadir(Texto(14, y + 16, tr("Z = {0} {1} j{2} Ω · ROE {3} contra 800 Ω\nA {4}° de elevación: {5} dBi hacia delante, delante/detrás {6} dB (máxima {7} dBi)",
                                         fmt(r["r_ohm"], 0), signo, fmt(abs(r["x_ohm"]), 0), fmt(r["roe"], 2), fmt(r["elevacion_grados"], 0),
                                         fmt(r["ganancia_frente_dBi"], 1), fmt(r["relacion_delante_detras_dB"], 0), fmt(r["ganancia_dBi"], 1)), 6.3))
        y += 28
    else:
        seccion(hoja, 14, y + 4, tr("SIN SIMULAR"), tr("Cotas de partida, sin ajustar"))
        hoja.anadir(Texto(14, y + 16, tr("Simula el diseño en el escritorio (PyNEC) o\nabre el .nec en 4nec2/xnec2c."), 6.3))
        y += 22
    pasos = [tr("• La resistencia de terminación se lleva más o menos la mitad de la potencia: usa una de ≥ 50 W por cada 100 W de emisión."),
             tr("• Una rómbica ocupa mucho terreno: {0} de largo por {1} de ancho.", _m(2 * pata * math.cos(a), diseno), _m(2 * pata * math.sin(a), diseno)),
             tr("• La ganancia crece con la longitud de las patas; con patas más cortas de 1 λ la rómbica ya no compensa."),
             tr("• Con suelo seco o pobre el diagrama cambia: el ángulo de salida es el que da el suelo y la altura.")]
    hoja.anadir(Texto(14, y + 6, "\n".join(pasos), 6.0))
    hoja.anadir(Texto(14, 232, tr("Simulado, sin medir: sin postes ni cuerdas; la terminación real tiene capacidad y la bobina de ferrita pérdidas."), 6.0, ROJO))
    regla(hoja, 14, 244)
    return hoja
