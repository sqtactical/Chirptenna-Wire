"""Optimiza la J-pole de Koch de alambre con el cable de bajada en el modelo (CPU, PyNEC).

Uso (desde la raíz de Chirptenna-Wire, con el Python del venv):
    python herramientas/optimizar_jpole_koch_cable.py [--f 433.92] [--iteracion 2] [--diametro 2] [--choke 5000]

El ajuste de `ajustar_jpole_koch` busca ROE mínima a la frecuencia con la antena sola en espacio libre. Aquí se añade un hilo
de bajada (la malla del coaxial, Ø 5 mm) desde la esquina del brazo corto, de 0,1 a 1 λ, y opcionalmente un choke (carga paralela
de R ohmios en un segmento a 0,04 λ de la antena). El coste es el peor |Γ| en f·(0,99; 1; 1,01) entre todos los largos de cable.
Salida: tabla en pantalla y `salidas/optimizacion_jpole_koch_cable.json`. Todo simulado, sin medir.
"""
import argparse
import json
import os
import sys
from dataclasses import replace

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)
from wire import ajuste, generadores as g, motor   # noqa: E402
from wire.modelo import Barrido, Carga, Hilo, longitud_onda_m   # noqa: E402

LARGOS = (0.1, 0.25, 0.4, 0.5, 0.75, 1.0)     # del cable, en λ
FRECUENCIAS = (0.99, 1.0, 1.01)


def con_cable(m, f0, largo_lambda, radio_mm=2.5, choke=None, pos_lambda=0.04):
    """Añade la malla del coaxial como hilo hacia abajo desde la esquina inferior del brazo corto, con un choke opcional."""
    lam = longitud_onda_m(f0)
    L = largo_lambda * lam
    sx = [h for h in m.hilos if h.inicio[0] > 0 and h.inicio[2] == 0][0].inicio[0]
    n = max(3, round(L / (lam / 50)))
    m = replace(m, hilos=m.hilos + (Hilo((sx, 0.0, 0.0), (sx, 0.0, -L), radio_mm / 1000, n),))
    if choke:
        k = max(1, min(n, round(pos_lambda * 50) + 1))
        m = replace(m, cargas=m.cargas + (Carga(hilo=len(m.hilos), segmento_inicial=k, segmento_final=k, r=choke, paralela=True),))
    return m


def gamma(m, f):
    z = motor.simular(m, Barrido(f, f, 1), diagrama=False).z[0]
    return abs((z - 50) / (z + 50))


def roe(gm):
    return float('inf') if gm >= 1 else (1 + gm) / (1 - gm)


def peor(x, f0, diametro, iteracion, choke):
    if not 0 < x[2] < x[1] or x[0] <= 0 or x[3] <= 2 * diametro / 1000 * 1000 * 1.5:
        return 10.0
    try:
        base = g.jpole_koch(f0, diametro, altura_koch_mm=x[0], corto_mm=x[1], toma_mm=x[2], separacion_mm=x[3], iteracion=iteracion)
    except ValueError:
        return 10.0
    return max(gamma(con_cable(base, f0, L, choke=choke), f0 * k) for L in LARGOS for k in FRECUENCIAS)


def resumen(x, f0, diametro, iteracion, choke):
    base = g.jpole_koch(f0, diametro, altura_koch_mm=x[0], corto_mm=x[1], toma_mm=x[2], separacion_mm=x[3], iteracion=iteracion)
    filas = {}
    for L in LARGOS:
        m = con_cable(base, f0, L, choke=choke)
        r = motor.simular(m, Barrido(0.93 * f0, 1.07 * f0, 71), diagrama=False)
        ok = [f for f, ro in zip(r.frecuencias, r.roe) if ro < 2]
        k = min(range(len(r.roe)), key=r.roe.__getitem__)
        filas[L] = {'roe_f0': round(roe(gamma(m, f0)), 2), 'roe_min': round(min(r.roe), 2), 'f_min_pct': round(100 * (r.frecuencias[k] - f0) / f0, 1),
                    'banda_roe2_MHz': round(ok[-1] - ok[0], 1) if ok else 0.0}
    return filas


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--f', type=float, default=433.92)
    ap.add_argument('--iteracion', type=int, default=2)
    ap.add_argument('--diametro', type=float, default=2.0)
    ap.add_argument('--choke', type=float, default=5000.0, help='R del choke en ohmios (0: sin choke)')
    ap.add_argument('--cable-mm', type=float, help='ajusta para este largo de cable (±10 %%), sin choke; sin esto, para cables de 0,1 a 1 λ')
    ap.add_argument('--solo-sin-choke', action='store_true')
    a = ap.parse_args()
    f0 = a.f
    global LARGOS
    if a.cable_mm:
        lam_mm = 299792.458 / f0
        LARGOS = tuple(round(a.cable_mm / lam_mm * k, 4) for k in (0.9, 1.0, 1.1))
        a.solo_sin_choke = True
    salida = {}
    for nombre, choke in (('sin_choke', None), ('con_choke', a.choke or None)):
        if nombre == 'con_choke' and (not choke or a.solo_sin_choke):
            continue
        r0 = ajuste.ajustar_jpole_koch(f0, a.diametro, iteracion=a.iteracion)
        G = r0['geometria']
        x0 = [G['altura_koch_mm'], G['corto_mm'], G['toma_mm'], G['separacion_mm']]
        lam = 299792.458 / f0
        antes = max(gamma(con_cable(g.jpole_koch(f0, a.diametro, altura_koch_mm=x0[0], corto_mm=x0[1], toma_mm=x0[2], separacion_mm=x0[3], iteracion=a.iteracion), f0, L, choke=choke), f0 * k)
                    for L in LARGOS for k in FRECUENCIAS)
        coste = lambda x: peor(x, f0, a.diametro, a.iteracion, choke)       # noqa: E731
        x, v = ajuste.nelder_mead(coste, x0, [0.01 * lam, 0.01 * lam, 0.004 * lam, 0.004 * lam], tolerancia=1e-6, iteraciones=250)
        x, v = ajuste.nelder_mead(coste, x, [0.002 * lam, 0.002 * lam, 0.001 * lam, 0.001 * lam], tolerancia=1e-8, iteraciones=250)
        print(f"{nombre}: peor ROE entre cables y f·(0,99–1,01): ajustado solo {roe(antes):.2f} → optimizado {roe(v):.2f}", flush=True)
        print(f"   x0 (altura, corto, toma, sep) = {[round(t, 1) for t in x0]} → {[round(t, 1) for t in x]}", flush=True)
        filas = resumen(x, f0, a.diametro, a.iteracion, choke)
        for L, d in filas.items():
            print(f"   cable {L} λ: {d}", flush=True)
        salida[nombre] = {'x0': x0, 'x': list(x), 'peor_roe_antes': roe(antes), 'peor_roe_despues': roe(v), 'por_cable': filas}
    os.makedirs(os.path.join(RAIZ, 'salidas'), exist_ok=True)
    with open(os.path.join(RAIZ, 'salidas', f'optimizacion_jpole_koch_cable_{f0:g}_it{a.iteracion}.json'), 'w', encoding='utf-8') as fh:
        json.dump(salida, fh, indent=1, ensure_ascii=False)


if __name__ == '__main__':
    main()
