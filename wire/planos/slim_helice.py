"""Hojas del Slim Jim (resumen + el detalle 1:1 de la J-pole) y de la hélice axial (una hoja sin escala)."""

from __future__ import annotations

import math

from ..diseno import Diseno
from ..i18n import tr
from .comun import fmt, frecuencia, grafica_roe, hoja_a4, longitud, seccion, tabla, texto_banda, unidad
from .hoja import BLANCO, COBRE, CUBIERTA, GRIS, ROJO, TINTA, VERDE, Circulo, Cota, Hoja, Linea, Texto
from .hilos import _vista
from .jpole import _detalle, _simulacion


# ---------------------------------------------------------------- Slim Jim

def hojas_slim_jim(diseno: Diseno, fecha: str) -> list[Hoja]:
    return [_resumen_slim(diseno), _detalle(diseno)]


def _resumen_slim(diseno: Diseno) -> Hoja:
    g = diseno.geometria
    largo, corto, toma, s, hueco = g["largo_mm"], g["corto_mm"], g["toma_mm"], g["separacion_mm"], g["hueco_mm"]
    d, u, sob = diseno.diametro_mm, unidad(diseno), diseno.sobrante_mm
    hoja = hoja_a4(diseno, tr("Slim Jim · {0} MHz ({1})", frecuencia(diseno.f_MHz), texto_banda(diseno.f_MHz)),
                   tr("Dos hilos de alambre o varilla de Ø {0} mm, la J-pole con el radiador plegado · alimentado con coaxial de 50 Ω", fmt(d, 1)))
    seccion(hoja, 14, 33, tr("VISTA GENERAL"), tr("Sin escala, tumbada, con la separación exagerada · medidas en {0} al eje del alambre", u))
    x0, x1, yl, yc = 32.0, 188.0, 62.0, 72.0
    xc = x0 + (x1 - x0) * corto / largo
    xh = x0 + (x1 - x0) * (corto + hueco) / largo
    xh = max(xh, xc + 4.0)
    xt = x0 + 18.0
    hoja.anadir(
        Linea(x0, yl, x1, yl, COBRE, 0.85), Linea(x0, yc, xc, yc, COBRE, 0.85), Linea(xh, yc, x1, yc, COBRE, 0.85),
        Linea(x0, yl, x0, yc, COBRE, 0.85), Linea(x1, yl, x1, yc, COBRE, 0.85),
        Circulo(xt, yl, 0.9, TINTA, 0.15, BLANCO), Circulo(xt, yc, 0.9, TINTA, 0.15, BLANCO),
        Linea(xt, yc + 0.9, xt, 80, CUBIERTA, 0.56),
        Texto(xt + 2, 80.5, tr("coaxial al equipo (con choke)"), 5.6),
        Cota(x0, yl - 14, x1, yl - 14, tr("largo total {0}", longitud(largo, diseno)), ref1=(x0, yl), ref2=(x1, yl)),
        Cota(x0, 88, xc, 88, tr("adaptador (λ/4) {0}", longitud(corto, diseno)), ref1=(x0, yc), ref2=(xc, yc)),
        Cota(xh, 88, x1, 88, tr("radiador plegado {0}", longitud(largo - corto - hueco, diseno)), ref1=(xh, yc), ref2=(x1, yc)),
        Cota(x0, yc + 4, xt, yc + 4, tr("toma {0}", longitud(toma, diseno)), texto_en=0.5),
        Texto((xc + xh) / 2, yc - 2.5, tr("hueco {0}", longitud(hueco, diseno, 0)), 5.0, ROJO, ancla="centro"),
        Texto(x1 - 2, yl - 3, tr("barra"), 5.4, GRIS, ancla="derecha"),
    )

    seccion(hoja, 14, 101, tr("LISTA DE CORTE"), tr("Corta con el sobrante (queda en la punta del hilo largo)"), VERDE)
    brazo_derecho = largo - corto - hueco
    filas = [
        [tr("Hilo largo, alambre Ø {0} mm", fmt(d, 1)), "1", f"{longitud(largo, diseno)} {u}", f"{longitud(largo + sob, diseno, 0)} {u}"],
        [tr("Hilo corto inferior (con el fondo de la U)"), "1", f"{longitud(corto + s, diseno)} {u}", f"{longitud(corto + s + sob, diseno, 0)} {u}"],
        [tr("Hilo corto superior (con la barra)"), "1", f"{longitud(brazo_derecho + s, diseno)} {u}", f"{longitud(brazo_derecho + s + sob, diseno, 0)} {u}"],
        [tr("Espaciadores aislantes, {0} {1} entre ejes", longitud(s, diseno, 0), u), "4", "—", "—"],
        [tr("Coaxial RG-58, bajada + choke"), "1", tr("a medida"), "—"],
    ]
    y = tabla(hoja, 14, 113, [0, 52, 64, 84], [tr("Pieza"), tr("Cant."), tr("Final"), tr("Cortar a")], filas, 104)
    hoja.anadir(Texto(14, y + 1, tr("Las dos piezas cortas hacen la U y la barra: dobla cada una 90° a {0} {1} de su extremo.", longitud(s, diseno, 0), u), 6.0))
    r = diseno.resultados
    if r and "sensibilidad_MHz_por_mm" in r:
        sl, sc = r["sensibilidad_MHz_por_mm"], r.get("sensibilidad_corto_MHz_por_mm")
        texto = tr("Ajuste: recorta la punta del hilo largo; quitar 1 mm sube el mínimo\nde ROE ≈ {0} MHz", fmt(sl, 3))
        if sc:
            texto += tr(" (en el hueco, ≈ {0} MHz por mm)", fmt(sc, 2))
        texto += tr(".\nSi la ROE mínima no baja de 1,5, sube o baja la toma unos mm.")
    else:
        texto = tr("Ajuste: recorta la punta del hilo largo hasta que la ROE mínima\ncaiga en la frecuencia; luego mueve la toma para bajarla.")
    hoja.anadir(Texto(14, y + 8, texto, 6.0, VERDE))
    _simulacion(hoja, diseno)

    seccion(hoja, 14, 176, tr("MONTAJE"), tr("Paso a paso · la hoja 2 lleva el fondo de la U y la toma a escala 1:1"))
    pasos = [
        tr("1. Corta los tres hilos a «Cortar a»; las piezas cortas se doblan en L (la U y la barra de arriba)."),
        tr("2. Suelda la U al hilo largo y la barra de arriba al hilo largo; deja el hueco de {0} {1} entre los dos hilos cortos.", longitud(hueco, diseno, 0), u),
        tr("3. Pon los espaciadores para mantener la separación entre los hilos."),
        tr("4. Coaxial en la toma: vivo al hilo largo, malla al corto inferior (soldado o con abrazadera)."),
        tr("5. Choke: 6–8 vueltas del coaxial sobre Ø 10 cm justo debajo de la U (orientativo)."),
        tr("6. Sujeta el Slim Jim por la U a un mástil no metálico; el mástil no está en el modelo y puede mover la resonancia."),
        tr("7. Mide con el NanoVNA (Chirptenna VNA) y recorta la punta del hilo largo en pasos de 2–3 mm."),
    ]
    hoja.anadir(Texto(14, 188, "\n".join(pasos), 6.3))
    return hoja


# ---------------------------------------------------------------- hélice axial

def hojas_helice(diseno: Diseno, fecha: str) -> list[Hoja]:
    g = diseno.geometria
    R, S, D, hueco, n = g["radio_mm"], g["paso_mm"], g["plano_mm"], g["hueco_mm"], int(g["vueltas"])
    d, u, sob = diseno.diametro_mm, unidad(diseno), diseno.sobrante_mm
    lam = 299792.458 / diseno.f_MHz
    r = diseno.resultados
    hoja = hoja_a4(diseno, tr("Hélice axial · {0} MHz ({1})", frecuencia(diseno.f_MHz), texto_banda(diseno.f_MHz)),
                   tr("{0} vueltas de alambre Ø {1} mm sobre un plano de masa · polarización circular a derechas · adaptador de λ/4 al coaxial de 50 Ω", n, fmt(d, 1)))
    seccion(hoja, 14, 33, tr("VISTA GENERAL"), tr("Vista de lado, sin escala · medidas en {0} al eje del alambre", u))
    _vista(hoja, diseno, lambda p: (p[0], p[2]), margen_x=40)
    hoja.anadir(Texto(14, 52, tr("{0} vueltas", n), 5.6), Texto(14, 58, tr("paso {0}", longitud(S, diseno)), 5.6),
                Texto(14, 64, tr("Ø hélice {0}", longitud(2 * R, diseno)), 5.6), Texto(14, 70, tr("plano Ø {0}", longitud(D, diseno)), 5.6),
                Texto(14, 76, tr("largo {0}", longitud(S * n, diseno)), 5.6, GRIS))

    seccion(hoja, 14, 91, tr("LISTA DE CORTE"), tr("Corta con el sobrante, enrolla y ajusta después"), VERDE)
    hilo = n * math.hypot(2 * math.pi * R, S) + hueco
    filas = [
        [tr("Hélice, alambre Ø {0} mm", fmt(d, 1)), "1", f"{longitud(hilo, diseno)} {u}", f"{longitud(hilo + sob, diseno, 0)} {u}"],
        [tr("Radial del plano, Ø {0} mm", fmt(d, 1)), "16", f"{longitud(D / 2, diseno)} {u}", f"{longitud(D / 2 + sob, diseno, 0)} {u}"],
        [tr("Aro del borde del plano"), "1", f"{longitud(math.pi * D, diseno)} {u}", f"{longitud(math.pi * D + sob, diseno, 0)} {u}"],
        [tr("Tubo aislante para enrollar, Ø {0} mm", longitud(2 * R, diseno, 0)), "1", f"{longitud(S * n + 40, diseno, 0)} {u}", "—"],
        [tr("Conector panel N o SO-239 en el centro"), "1", "—", "—"],
    ]
    y = tabla(hoja, 14, 103, [0, 56, 66, 88], [tr("Pieza"), tr("Cant."), tr("Final"), tr("Cortar a")], filas, 108)
    hoja.anadir(Texto(14, y + 1, tr("El plano puede ser una chapa o una malla de Ø {0}, con la pared bien unida a la malla del conector.", longitud(D, diseno, 0)), 6.0))
    if r:
        seccion(hoja, 128, 91, tr("SIMULADO (NEC2) · SIN MEDIR"), tr("Espacio libre, plano de malla, adaptador de λ/4 ideal"))
        signo = "+" if r["x_ohm"] >= 0 else "−"
        hoja.anadir(Texto(128, 103, tr("Z directa = {0} {1} j{2} Ω (ROE {3} a 50 Ω)\nAdaptador de λ/4: {4} Ω → ROE {5}\n{6} dBi en el eje · razón axial {7} dB\nDelante/detrás {8} dB",
                                       fmt(r["r_ohm"], 0), signo, fmt(abs(r["x_ohm"]), 0), fmt(r["roe_directa"], 1), fmt(r["z_adaptador_ohm"], 0), fmt(r["roe"], 2),
                                       fmt(r["ganancia_eje_dBi"], 1), fmt(r["razon_axial_dB"], 1), fmt(r["relacion_delante_detras_dB"], 0)), 6.0))
        banda = (r["f_inferior_roe2_MHz"], r["f_superior_roe2_MHz"]) if r["f_inferior_roe2_MHz"] else None
        grafica_roe(hoja, 138, 134, 58, 22, r["barrido"]["f_MHz"], r["barrido"]["roe"], banda)
    else:
        seccion(hoja, 128, 91, tr("SIN SIMULAR"), tr("Cotas de partida, sin ajustar"))
        hoja.anadir(Texto(128, 103, tr("Simula el diseño en el escritorio (PyNEC) o\nabre el .nec en 4nec2/xnec2c."), 6.3))

    seccion(hoja, 14, 160, tr("MONTAJE"), tr("Paso a paso"), VERDE)
    perim = 2 * math.pi * R
    pasos = [
        tr("1. Marca en el tubo una línea recta de punta a punta y señala sobre ella un punto cada {0} {1} (el paso).", longitud(S, diseno, 0), u),
        tr("2. Enrolla el alambre a derechas, una vuelta ({0} {1} de perímetro) por cada marca, empezando a {2} {3} del plano.", longitud(perim, diseno, 0), u, longitud(hueco, diseno, 0), u),
        tr("3. Suelda el arranque de la hélice a un hilo corto que baja al vivo del conector; el plano se une a la malla."),
        tr("4. Adaptador: la impedancia de la hélice es alta ({0} Ω). Un tramo de λ/4 × VF de un coaxial de unos {1} Ω la baja a 50 Ω;", fmt(r["r_ohm"], 0) if r else "≈ 200", fmt(r["z_adaptador_ohm"], 0) if r else "≈ 105"),
        tr("   con coaxial de 75 Ω (λ/4 × 0,66 = {0} {1}) la ROE queda por debajo de 2, pero no es el valor óptimo.", longitud(lam / 4 * 0.66, diseno, 0), u),
        tr("5. Polarización circular a derechas (RHCP): para satélites enrolla a derechas; con la hélice contraria se pierden unos 20 dB."),
        tr("6. Mide con el NanoVNA: la ROE se ve en el extremo del adaptador; la razón axial no se mide con un VNA."),
    ]
    hoja.anadir(Texto(14, 172, "\n".join(pasos), 6.0))
    hoja.anadir(Texto(14, 222, tr("La simulación usa un plano de malla de 16 radiales y dos anillos, y la hélice como 20 tramos rectos por vuelta: la ganancia\n"
                                  "y la impedancia cambian ~0,3 dB y ~5 % al subdividir más. Sin medir, sin soporte ni cable de bajada en el modelo."), 5.8, ROJO))
    return [hoja]
