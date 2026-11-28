"""Hoja de la cantenna: lata con cotas, lista de piezas, resultados y plantilla a 1:1 del taladro del conector."""

from __future__ import annotations

from .. import generadores
from ..diseno import Diseno
from ..i18n import tr
from .comun import envolver, fmt, frecuencia, grafica_roe, hoja_a4, longitud, regla, seccion, tabla, unidad
from .hoja import BLANCO, COBRE, GRIS, TINTA, VERDE, Circulo, Cota, Hoja, Linea, Rect, Texto


def hojas(diseno: Diseno, fecha: str) -> list[Hoja]:
    g = diseno.geometria
    D, L, sonda, z = g["lata_mm"], g["largo_mm"], g["sonda_mm"], g["z_sonda_mm"]
    conector = g.get("conector", "N")
    agujero = generadores.CONECTORES_LATA.get(conector, 16.0)
    u = unidad(diseno)
    hoja = hoja_a4(diseno, tr("Cantenna · {0} MHz (lata de Ø {1} mm)", frecuencia(diseno.f_MHz), fmt(D, 0)),
                   tr("Guía de onda circular de lata con sonda de alambre · conector {0} en la pared", conector))

    # 1. Vista general, sin escala: la lata de canto (fondo cerrado a la izquierda, boca abierta a la derecha)
    seccion(hoja, 14, 33, tr("VISTA GENERAL"), tr("Sin escala · medidas interiores de la lata en {0}", u))
    esc = min(120.0 / L, 34.0 / D)
    x0, yc = 40.0, 61.0
    w, a = L * esc, D * esc
    hoja.anadir(
        Rect(x0, yc - a / 2, w, a, COBRE, 0.9),
        Linea(x0, yc - a / 2, x0, yc + a / 2, COBRE, 2.4),
        Linea(x0 + z * esc, yc + a / 2, x0 + z * esc, yc + a / 2 - sonda * esc, TINTA, 0.9),
        Circulo(x0 + z * esc, yc + a / 2, 1.3, TINTA, 0.3, BLANCO),
        Texto(x0 + w, yc - a / 2 - 3, tr("boca abierta"), 5.6, GRIS, ancla="derecha"),
        Texto(x0, yc - a / 2 - 3, tr("fondo cerrado"), 5.6, GRIS),
        Cota(x0, yc + a / 2 + 7, x0 + z * esc, yc + a / 2 + 7, tr("sonda a {0} del fondo", longitud(z, diseno)), tam=5.6),
        Cota(x0, yc + a / 2 + 14, x0 + w, yc + a / 2 + 14, tr("largo {0}", longitud(L, diseno)), tam=5.6),
        Cota(x0 + w + 12, yc - a / 2, x0 + w + 12, yc + a / 2, tr("Ø interior {0}", longitud(D, diseno)), tam=5.6),
        Texto(x0 + z * esc + 4, yc + a / 2 - sonda * esc / 2, tr("sonda {0}", longitud(sonda, diseno)), 5.6),
    )

    # 2. Lista de piezas
    seccion(hoja, 14, 98, tr("PIEZAS Y CORTES"), tr("La lata manda: mide su diámetro interior y su largo con un calibre"), VERDE)
    d = diseno.diametro_mm
    filas = [
        [tr("Lata metálica, fondo cerrado y boca abierta"), "1", f"Ø {longitud(D, diseno)} × {longitud(L, diseno)} {u}", "—"],
        [tr("Conector {0} de chasis", conector), "1", tr("agujero Ø {0}", longitud(agujero, diseno)), "—"],
        [tr("Sonda de alambre Ø {0} mm", fmt(d, 1)), "1", f"{longitud(sonda, diseno)} {u}",
         f"{longitud(sonda + diseno.sobrante_mm, diseno, 0)} {u}"],
    ]
    tabla(hoja, 14, 110, [0, 94, 106, 148], [tr("Pieza"), tr("Cant."), tr("Medida"), tr("Cortar a")], filas, 182)
    hoja.anadir(Texto(14, 134, tr("La sonda va soldada al pin central del conector, perpendicular a la pared y apuntando al eje de la lata;\n"
                                  "la caja del conector toca la lata (pinta o lija el contacto). Largo de la sonda: ± 1 mm cambia la adaptación."), 5.8, VERDE))
    hoja.anadir(Texto(14, 148, tr("Frecuencia de corte de la lata (TE11): {0} MHz · λ en la guía: {1} mm · lata ≥ {2} mm de largo",
                                  fmt(g["fc_MHz"], 0), fmt(g["lambda_guia_mm"], 0), fmt(g["largo_minimo_mm"], 0)), 5.8, GRIS))
    a, b = generadores.cantenna_banda_util_MHz(D)
    hoja.anadir(Texto(14, 153, tr("Esta lata (Ø {0} mm) trabaja bien de {1} a {2} MHz (0,6 a 0,75 λ de diámetro)",
                                  fmt(D, 0), fmt(a, 0), fmt(b, 0)), 5.8, GRIS))
    _simulacion(hoja, diseno)
    avisos = "\n".join(envolver("⚠ " + tr(a), 118, 5.8) for a in generadores.cantenna_avisos(diseno.f_MHz, D, L))
    if avisos:
        hoja.anadir(Texto(14, 186, avisos, 5.8, GRIS))

    # 3. Plantilla del taladro, a 1:1: esquina del fondo y círculo del agujero
    hoja.anadir(Linea(10, 205, 200, 205, GRIS, 0.1))
    seccion(hoja, 14, 209, tr("TALADRO DEL CONECTOR"), tr("Escala 1:1 · apoya el papel en el fondo de la lata y marca el centro del agujero"), VERDE)
    bx, by = 24.0, 236.0                                  # esquina: pared de la lata hacia arriba, fondo a la izquierda
    cx = bx + 45
    if z + agujero / 2 + 3 <= by - 218:                    # cabe la distancia al fondo en la plantilla (a 1:1)
        cy = by - z
        hoja.anadir(Linea(bx, by, bx + 90, by, TINTA, 0.35, etiqueta="plantilla:fondo"),           # arista del fondo
                    Linea(bx - 4, cy, bx + 90, cy, GRIS, 0.15, (1.5, 1.0), "plantilla:eje"),
                    Cota(bx - 6, by, bx - 6, cy, longitud(z, diseno), tam=5.6))
    else:                                                  # no cabe: solo el círculo; el centro se mide con una regla
        cy = by - agujero / 2 - 2
        hoja.anadir(Texto(bx + 70, cy - 2, tr("el centro va a {0} del fondo:\nmídelo con una regla (no cabe aquí)", longitud(z, diseno)), 5.8, VERDE))
    hoja.anadir(Circulo(cx, cy, agujero / 2, TINTA, 0.25, None, etiqueta="plantilla:taladro"),
                Linea(cx - 5, cy, cx + 5, cy, VERDE, 0.2, etiqueta="plantilla:taladro"),
                Linea(cx, cy - 5, cx, cy + 5, VERDE, 0.2, etiqueta="plantilla:taladro"),
                Texto(cx + agujero / 2 + 4, cy + 8, tr("Ø {0} · conector {1}", longitud(agujero, diseno), conector), 5.8, GRIS),
                Texto(14, 244, tr("Lija el interior del agujero, pasa el conector y suelda la sonda por dentro."), 5.8))
    regla(hoja, 14, 252)
    return [hoja]


def _simulacion(hoja: Hoja, diseno: Diseno) -> None:
    r = diseno.resultados
    if not r:
        seccion(hoja, 14, 158, tr("SIN SIMULAR"), tr("Cotas de partida, sin ajustar"))
        hoja.anadir(Texto(14, 170, tr("Simula el diseño en el escritorio (PyNEC) o\nabre el .nec en 4nec2/xnec2c."), 6.3))
        return
    seccion(hoja, 14, 158, tr("SIMULADO (NEC2) · SIN MEDIR"), tr("Lata como malla de hilos, espacio libre: la malla cambia ~0,5 dB y ~10 Ω"))
    hoja.anadir(Texto(14, 170, tr("ROE {0} a {1} MHz (Z = {2} Ω)\n{3} dBi dirigidos hacia la boca",
                                  fmt(r["roe"], 2), frecuencia(r["f_MHz"]),
                                  f"{fmt(r['r_ohm'], 0)} {'+' if r['x_ohm'] >= 0 else '−'} j{fmt(abs(r['x_ohm']), 0)}",
                                  fmt(r["ganancia_dBi"], 1)), 6.3))
    grafica_roe(hoja, 138, 162, 58, 31, r["barrido"]["f_MHz"], r["barrido"]["roe"], None)
