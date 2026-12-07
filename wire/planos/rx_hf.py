"""Hojas del Beverage y del bucle magnético pequeño: antenas de recepción (y el bucle, de transmisión de poca potencia).

Una hoja sin escala cada una, con la vista, la lista de corte y de piezas, los resultados simulados y el montaje. Sin medir.
"""

from __future__ import annotations

from ..diseno import Diseno
from ..i18n import tr
from .comun import fmt, frecuencia, grafica_roe, hoja_a4, longitud, regla, seccion, tabla, texto_banda, unidad
from .hf import SUELO_NOMBRE, _m
from .hoja import COBRE, GRIS, PVC, ROJO, TINTA, VERDE, Cota, Hoja, Linea, Rect, Texto


# ---------------------------------------------------------------- Beverage

def hojas_beverage(diseno: Diseno, fecha: str) -> list[Hoja]:
    g, r, d, sob = diseno.geometria, diseno.resultados, diseno.diametro_mm, diseno.sobrante_mm
    f = diseno.f_MHz
    largo, h, rt = g["largo_mm"], g["altura_mm"], g["r_terminacion_ohm"]
    hoja = hoja_a4(diseno, tr("Beverage · {0} MHz ({1})", frecuencia(f), texto_banda(f)),
                   tr("Antena de recepción: hilo de {0} a {1} sobre suelo {2}, terminado a tierra con {3} Ω", _m(largo, diseno), _m(h, diseno),
                      tr(SUELO_NOMBRE[g["suelo"]]), fmt(rt, 0)))
    seccion(hoja, 14, 33, tr("VISTA GENERAL"), tr("Vista lateral, sin escala · se recibe de la dirección de la terminación"))
    x0, x1, yb, yh = 30.0, 176.0, 86.0, 58.0
    hoja.anadir(Linea(20, yb, 196, yb, GRIS, 0.6), Texto(196, yb + 4, tr("suelo"), 5.4, GRIS, ancla="derecha"),
                Linea(x0, yb, x0, yh, COBRE, 0.9), Linea(x0, yh, x1, yh, COBRE, 0.9), Linea(x1, yh, x1, yb, COBRE, 0.9),
                Rect(x1 - 3, yb - 14, 6, 8, TINTA, 0.3, PVC), Texto(x1 - 6, yb - 8, tr("{0} Ω", fmt(rt, 0)), 5.4, ancla="derecha"),
                Rect(x0 - 5, yb - 14, 10, 7, TINTA, 0.3, PVC), Texto(x0 + 7, yb - 10, tr("transformador 9:1 y coaxial al receptor"), 5.4),
                Cota(x0, yh - 8, x1, yh - 8, tr("largo {0}", _m(largo, diseno)), tam=5.4, ref1=(x0, yh), ref2=(x1, yh)),
                Cota(x1 + 8, yh, x1 + 8, yb, _m(h, diseno), tam=5.0), Texto(x0 + 40, yb + 8, tr("pica de tierra"), 5.2, GRIS))
    for xp in range(int(x0), int(x1) + 1, 24):
        hoja.anadir(Linea(xp, yh, xp, yh + 5, GRIS, 0.4))
    seccion(hoja, 14, 99, tr("LISTA DE CORTE Y DE PIEZAS"), tr("Corta con el sobrante"), VERDE)
    filas = [[tr("Hilo de cobre aislado, Ø {0} mm", fmt(d, 1)), "1", _m(largo + 2 * (h + 500), diseno), _m(largo + 2 * (h + 500) + sob, diseno)],
             [tr("Pica de tierra, ≥ 1 m"), "2", "—", "—"],
             [tr("Resistencia no inductiva de {0} Ω, ≥ 2 W", fmt(rt, 0)), "1", "—", "—"],
             [tr("Transformador 9:1 (450 Ω a 50 Ω) con ferrita"), "1", "—", "—"],
             [tr("Poste o aislador cada ~{0} m", fmt(10, 0)), fmt(largo / 10000 + 1, 0), "—", "—"],
             [tr("Coaxial RG-6 o RG-58 al receptor"), "1", tr("a medida"), "—"]]
    y = tabla(hoja, 14, 111, [0, 76, 90, 120], [tr("Pieza"), tr("Cant."), tr("Final"), tr("Cortar a")], filas, 160)
    if r:
        seccion(hoja, 14, y + 4, tr("SIMULADO (NEC2) · SIN MEDIR"), tr("Suelo {0}, Sommerfeld · de recepción: lo que importa es el delante/detrás", tr(SUELO_NOMBRE[g["suelo"]])), VERDE)
        signo = "+" if r["x_ohm"] >= 0 else "−"
        hoja.anadir(Texto(14, y + 16, tr("Z = {0} {1} j{2} Ω · ROE {3} contra 450 Ω\nGanancia {4} dBi hacia la terminación a 80° de elevación (máxima {5} dBi)\nDelante/detrás {6} dB a 80°",
                                         fmt(r["r_ohm"], 0), signo, fmt(abs(r["x_ohm"]), 0), fmt(r["roe"], 2), fmt(r["ganancia_frente_dBi"], 1),
                                         fmt(r["ganancia_dBi"], 1), fmt(r["relacion_delante_detras_dB"], 0)), 6.3))
        grafica_roe(hoja, 124, y + 6, 72, 28, r["barrido"]["f_MHz"], r["barrido"]["roe"], None)
    else:
        seccion(hoja, 14, y + 4, tr("SIN SIMULAR"), tr("Cotas de partida, sin ajustar"))
        hoja.anadir(Texto(14, y + 16, tr("Simula el diseño en el escritorio (PyNEC) o\nabre el .nec en 4nec2/xnec2c."), 6.3))
    pasos = [tr("• Una Beverage tiene ganancia negativa (−10 a −20 dBi): no se usa para transmitir, sino por la relación señal/ruido y el delante/detrás."),
             tr("• La resistencia de terminación se ajusta en la antena para el mejor delante/detrás, entre 300 y 600 Ω."),
             tr("• Con suelo seco o pobre la ganancia baja y la directividad cambia: prueba con la tierra de tu terreno."),
             tr("• Los dos extremos van atados a tierra (z = 0 en el modelo): sin tierra la corriente no vuelve y no funciona.")]
    hoja.anadir(Texto(14, 196, "\n".join(pasos), 6.0))
    hoja.anadir(Texto(14, 222, tr("Simulado, sin medir: el modelo no incluye árboles, postes ni la impedancia real de la tierra."), 6.0, ROJO))
    regla(hoja, 14, 244)
    return [hoja]


# ---------------------------------------------------------------- bucle magnético

def hojas_bucle(diseno: Diseno, fecha: str) -> list[Hoja]:
    g, r, d, sob = diseno.geometria, diseno.resultados, diseno.diametro_mm, diseno.sobrante_mm
    f = diseno.f_MHz
    lado, c = g["lado_mm"], g["c_pF"]
    hoja = hoja_a4(diseno, tr("Bucle magnético · {0} MHz ({1})", frecuencia(f), texto_banda(f)),
                   tr("Una espira cuadrada de {0} de lado, tubo de Ø {1} mm, con un condensador de sintonía · acoplada con un bucle de 1/5 del lado", _m(lado, diseno), fmt(d, 0)))
    seccion(hoja, 14, 33, tr("VISTA GENERAL"), tr("Sin escala · espira en un plano vertical, a {0} sobre suelo {1}", _m(g["altura_mm"], diseno), tr(SUELO_NOMBRE[g["suelo"]])))
    x0, y0, a = 70.0, 51.0, 36.0
    hoja.anadir(Rect(x0, y0, a, a, COBRE, 1.0, None), Rect(x0 + a / 2 - 6, y0 - 3, 12, 6, TINTA, 0.3, PVC),
                Texto(x0 + a / 2, y0 - 5, tr("condensador {0} pF", fmt(c, 0)), 5.4, ancla="centro"),
                Rect(x0 + a / 2 - 4, y0 + a - 9, 8, 8, TINTA, 0.3, None), Texto(x0 + a / 2, y0 + a + 5, tr("bucle de acoplamiento al coaxial"), 5.2, GRIS, ancla="centro"),
                Cota(x0, y0 + a + 10, x0 + a, y0 + a + 10, _m(lado, diseno), tam=5.4, ref1=(x0, y0 + a), ref2=(x0 + a, y0 + a)))
    seccion(hoja, 14, 99, tr("LISTA DE CORTE Y DE PIEZAS"), tr("El cobre grueso y las soldaduras buenas son lo que decide la eficiencia"), VERDE)
    per = 4 * lado
    filas = [[tr("Tubo de cobre, Ø {0} mm (o cable coaxial rígido)", fmt(d, 0)), "1", _m(per, diseno), _m(per + sob, diseno)],
             [tr("Condensador variable de vacío o de aire, de {0} a {1} pF", fmt(c * 0.7, 0), fmt(c * 1.4, 0)), "1", "—", "—"],
             [tr("Bucle de acoplamiento, cable de Ø 4 mm, 1/5 del lado"), "1", _m(4 * lado / 5, diseno), "—"],
             [tr("Soporte aislante de PVC y caja del condensador"), "1", "—", "—"]]
    y = tabla(hoja, 14, 111, [0, 90, 106, 134], [tr("Pieza"), tr("Cant."), tr("Final"), tr("Cortar a")], filas, 170)
    if r:
        seccion(hoja, 14, y + 4, tr("SIMULADO (NEC2) · SIN MEDIR"), tr("Cobre (5,8·10⁷ S/m) y condensador de Q {0}", fmt(3000, 0)), VERDE)
        hoja.anadir(Texto(14, y + 16, tr("L = {0} µH · C = {1} pF para resonar a {2} MHz\nR de radiación {3} mΩ · R de pérdidas {4} mΩ\nQ = {5} · ancho de banda {6} kHz\nEficiencia {7} % · ganancia {8} dBi\nTensión en el condensador a 5 W: {9} V",
                                         fmt(r["l_uH"], 2), fmt(r["c_pF"], 0), frecuencia(f), fmt(r["r_radiacion_ohm"] * 1000, 1), fmt(r["r_perdidas_ohm"] * 1000, 0),
                                         fmt(r["q"], 0), fmt(r["ancho_banda_kHz"], 1), fmt(100 * r["eficiencia"], 1), fmt(r["ganancia_dBi"], 1),
                                         fmt(r["tension_condensador_5W_V"], 0)), 6.3))
    else:
        seccion(hoja, 14, y + 4, tr("SIN SIMULAR"), tr("Cotas de partida, sin ajustar"))
        hoja.anadir(Texto(14, y + 16, tr("Simula el diseño en el escritorio (PyNEC) o\nabre el .nec en 4nec2/xnec2c."), 6.3))
    pasos = [tr("• La espira se sintoniza con el condensador: con un ancho de banda de unos kHz hay que retocarlo al cambiar de frecuencia."),
             tr("• La tensión en el condensador es de cientos de voltios a pocos vatios: usa un condensador de aire o de vacío y aislamiento."),
             tr("• La eficiencia sube con el lado y con el tubo grueso; un bucle de 1 m en 80 m radia del orden del 1 al 2 % de la potencia."),
             tr("• El bucle de acoplamiento del coaxial (1/5 del lado) no está en el modelo: ajusta su tamaño para ROE 1,0 con el VNA."),
             tr("• Recibe bien porque rechaza el ruido eléctrico local (campo magnético); la directividad es una figura de 8 en el plano del bucle.")]
    hoja.anadir(Texto(14, 196, "\n".join(pasos), 6.0))
    hoja.anadir(Texto(14, 226, tr("Simulado, sin medir: la R de pérdidas real depende de las soldaduras y del condensador."), 6.0, ROJO))
    regla(hoja, 14, 244)
    return [hoja]


# ---------------------------------------------------------------- bucle de cuadro de recepción

def hojas_cuadro(diseno: Diseno, fecha: str) -> list[Hoja]:
    g, r, d, sob = diseno.geometria, diseno.resultados, diseno.diametro_mm, diseno.sobrante_mm
    f = diseno.f_MHz
    lado, n, c = g["lado_mm"], int(g["vueltas"]), g["c_pF"]
    hoja = hoja_a4(diseno, tr("Cuadro · {0} MHz ({1})", frecuencia(f), texto_banda(f)),
                   tr("{0} vueltas cuadradas de {1} de lado, juntas cada {2} mm, con un condensador de sintonía · recepción", n, _m(lado, diseno), fmt(g["paso_mm"], 0)))
    seccion(hoja, 14, 33, tr("VISTA GENERAL"), tr("Sin escala · cuadro en un plano vertical, a {0} sobre suelo {1}", _m(g["altura_mm"], diseno), tr(SUELO_NOMBRE[g["suelo"]])))
    x0, y0, a = 70.0, 51.0, 36.0
    for k in range(min(n, 5)):
        hoja.anadir(Rect(x0 + 3 * k, y0 + 3 * k, a - 6 * k, a - 6 * k, COBRE, 0.9, None))
    hoja.anadir(Rect(x0 + a / 2 - 6, y0 - 3, 12, 6, TINTA, 0.3, PVC), Texto(x0 + a / 2, y0 - 5, tr("condensador {0} pF", fmt(c, 0)), 5.4, ancla="centro"),
                Texto(x0 + a / 2, y0 + a + 5, tr("a un amplificador de recepción o al receptor"), 5.2, GRIS, ancla="centro"),
                Cota(x0, y0 + a + 10, x0 + a, y0 + a + 10, _m(lado, diseno), tam=5.4, ref1=(x0, y0 + a), ref2=(x0 + a, y0 + a)))
    seccion(hoja, 14, 99, tr("LISTA DE CORTE Y DE PIEZAS"), tr("Corta con el sobrante"), VERDE)
    por_vuelta = 4 * lado
    filas = [[tr("Cable de cobre aislado, Ø {0} mm", fmt(d, 1)), "1", _m(n * por_vuelta, diseno), _m(n * por_vuelta + sob, diseno)],
             [tr("Marco de madera o PVC, {0} de lado", _m(lado, diseno)), "1", "—", "—"],
             [tr("Condensador variable de aire, de {0} a {1} pF", fmt(c * 0.7, 0), fmt(c * 1.4, 0)), "1", "—", "—"],
             [tr("Aislante entre vueltas (separadores cada {0} mm)", fmt(g["paso_mm"], 0)), fmt(n, 0), "—", "—"]]
    y = tabla(hoja, 14, 111, [0, 90, 106, 134], [tr("Pieza"), tr("Cant."), tr("Final"), tr("Cortar a")], filas, 170)
    if r:
        seccion(hoja, 14, y + 4, tr("SIMULADO (NEC2) · SIN MEDIR"), tr("Cobre (5,8·10⁷ S/m) y condensador de Q {0}", fmt(3000, 0)), VERDE)
        hoja.anadir(Texto(14, y + 16, tr("L = {0} µH · C = {1} pF para resonar a {2} MHz\nR de radiación {3} mΩ · R de pérdidas {4} mΩ\nQ = {5} · ancho de banda {6} kHz\nAltura efectiva {7} m",
                                         fmt(r["l_uH"], 1), fmt(r["c_pF"], 0), frecuencia(f), fmt(r["r_radiacion_ohm"] * 1000, 2), fmt(r["r_perdidas_ohm"] * 1000, 0),
                                         fmt(r["q"], 0), fmt(r["ancho_banda_kHz"], 1), fmt(r["altura_efectiva_m"], 3)), 6.3))
    else:
        seccion(hoja, 14, y + 4, tr("SIN SIMULAR"), tr("Cotas de partida, sin ajustar"))
        hoja.anadir(Texto(14, y + 16, tr("Simula el diseño en el escritorio (PyNEC) o\nabre el .nec en 4nec2/xnec2c."), 6.3))
    pasos = [tr("• Recibe con el diagrama en 8, en el plano del cuadro: gira el cuadro para anular una emisora o un ruido."),
             tr("• Más vueltas suben la altura efectiva (y la L); con muchas vueltas la capacidad entre ellas baja la frecuencia: mide la L real."),
             tr("• El cuadro se sintoniza con el condensador y se acopla con un bucle de una vuelta o con un amplificador de entrada de alta impedancia."),
             tr("• La L de NEC2 con vueltas tan juntas cambia con la segmentación: mide la L del cuadro real con un medidor y ajusta el condensador.")]
    hoja.anadir(Texto(14, 196, "\n".join(pasos), 6.0))
    hoja.anadir(Texto(14, 226, tr("Simulado, sin medir: sin capacidad entre vueltas ni amplificador; la altura efectiva es la de la fórmula."), 6.0, ROJO))
    regla(hoja, 14, 244)
    return [hoja]
