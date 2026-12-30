"""La onda radiada, animada: campo cercano de NEC2 (tarjeta NE) en un plano y la página que lo mueve.

El campo se calcula una vez como fasor y el navegador dibuja Re{E·e^{jωt}}. Es una ayuda visual: la amplitud se realza
con la distancia (√r) para que la onda se vea lejos de la antena.

Plano: el que contiene la polarización del campo y la dirección de máxima radiación, llevado al más cercano de xy, xz o yz.
"""

from __future__ import annotations

import base64
import html
import json
import math

from . import motor, nec
from .i18n import tr
from .modelo import Modelo, longitud_onda_m

NX, NY = 192, 144                     # relación 4:3
EJES = "xyz"


def _campo(modelo: Modelo, origen, paso, cuantos):
    """E complejo (N × 3) y sus posiciones (N × 3, m) en la rejilla pedida."""
    import numpy as np
    contexto, _, _ = motor._contexto(nec.tarjetas(modelo, diagrama=False))
    contexto.ne_card(0, *cuantos, *origen, *paso)
    nf = contexto.get_near_field_pattern(0)
    pos = np.c_[nf.get_x(), nf.get_y(), nf.get_z()]
    e = np.c_[nf.get_field_x(), nf.get_field_y(), nf.get_field_z()]
    return e, pos


def plano_de_corte(modelo: Modelo, centro, lam: float) -> tuple[int, int]:
    """(eje de la polarización, eje hacia el que radia) como índices 0–2."""
    import numpy as np
    th, ph, g = motor.diagrama(modelo)
    t, p = np.meshgrid(np.radians(th), np.radians(ph), indexing="ij")
    d = np.stack([np.sin(t) * np.cos(p), np.sin(t) * np.sin(p), np.cos(t)], axis=-1)
    casi = g >= g.max() - 0.3                             # entre las direcciones iguales, la más horizontal
    i = np.argmin(np.where(casi, np.abs(d[..., 2]) - 1e-3 * d[..., 1] - 2e-3 * d[..., 0], np.inf))
    d = d.reshape(-1, 3)[i]
    lejos = np.array(centro) + 3 * lam * d
    if modelo.suelo is not None or modelo.plano_masa:
        lejos[2] = max(lejos[2], 0.05 * lam)
    e, _ = _campo(modelo, tuple(lejos), (0.0, 0.0, 0.0), (1, 1, 1))
    peso = np.abs(e[0]) ** 2
    a = int(np.argmax(peso))
    b = max((k for k in range(3) if k != a), key=lambda k: abs(d[k]))
    return a, int(b)


def calcular(modelo: Modelo, nx: int | None = None, ny: int | None = None) -> dict:
    """Datos de la animación: fasor cuantizado a 8 bits, hilos en píxeles y ejes del corte."""
    import numpy as np
    grande = sum(h.segmentos for h in modelo.hilos) > 500     # mallas y antenas enormes: menos puntos para no eternizarse
    nx, ny = nx or (128 if grande else NX), ny or (96 if grande else NY)
    lam = longitud_onda_m(modelo.f_MHz)
    puntos = np.array([p for h in modelo.hilos for p in (h.inicio, h.fin)], float)
    minimo, maximo = puntos.min(axis=0), puntos.max(axis=0)
    centro = (minimo + maximo) / 2
    a, b = plano_de_corte(modelo, centro, lam)
    # en pantalla: z siempre hacia arriba; visto desde arriba, el haz hacia la derecha
    v, u = (2, a + b - 2) if 2 in (a, b) else (a, b)
    w = 3 - u - v
    tam = maximo - minimo
    ancho = max(4 * lam, 1.6 * tam[u], 1.6 * tam[v] * nx / ny)
    alto = ancho * ny / nx
    con_suelo = modelo.suelo is not None or modelo.plano_masa
    u0, v0 = centro[u] - ancho / 2, centro[v] - alto / 2
    if con_suelo and v == 2:
        v0 = -0.08 * alto                                  # una franja de suelo abajo
    du, dv = ancho / (nx - 1), alto / (ny - 1)
    fila0 = 0
    if con_suelo and v == 2:
        fila0 = int(math.ceil((0.004 * lam - v0) / dv))    # NEC no calcula bajo tierra
    origen, paso, cuantos = [0.0] * 3, [0.0] * 3, [1] * 3
    origen[u], paso[u], cuantos[u] = u0, du, nx
    origen[v], paso[v], cuantos[v] = v0 + fila0 * dv, dv, ny - fila0
    origen[w] = max(centro[w], 0.05 * lam) if con_suelo and w == 2 else centro[w]
    e, pos = _campo(modelo, origen, paso, cuantos)
    col = np.rint((pos[:, u] - u0) / du).astype(int)
    fil = np.rint((pos[:, v] - v0) / dv).astype(int)
    campo = np.zeros((ny, nx), complex)
    campo[fil, col] = e[:, a]
    lleno = np.zeros((ny, nx), bool)
    lleno[fil, col] = True
    uu, vv = np.meshgrid(u0 + du * np.arange(nx) - centro[u], v0 + dv * np.arange(ny) - centro[v])
    r = np.hypot(uu, vv)
    campo *= np.sqrt(np.maximum(r, 0.35 * lam))
    lejos = lleno & (r > 0.3 * lam)
    campo /= np.percentile(np.abs(campo[lejos]), 96) or 1.0
    campo = np.nan_to_num(campo)[::-1]                     # la fila 0 es la de arriba
    datos = np.clip(np.r_[campo.real.ravel(), campo.imag.ravel()] * 90, -127, 127).astype(np.int8)

    def px(p):
        return [round(float((p[u] - u0) / du), 2), round(float(ny - 1 - (p[v] - v0) / dv), 2)]

    return {"nx": nx, "ny": ny, "b": base64.b64encode(datos.tobytes()).decode(),
            "h": [px(h.inicio) + px(h.fin) for h in modelo.hilos],
            "suelo": px([0.0, 0.0, 0.0])[1] if con_suelo and v == 2 else None,
            "campo": EJES[a], "plano": EJES[min(u, v)] + EJES[max(u, v)], "horizontal": EJES[u], "vertical": EJES[v],
            "ancho_m": float(ancho)}


_PAGINA = """<!doctype html><meta charset=utf-8>
<style>body{margin:0;background:#0d1117;color:#e6edf3;font:13px system-ui,sans-serif}
canvas{display:block;width:100%;height:auto}div{display:flex;gap:14px;align-items:center;padding:8px 10px}
button{font:inherit;padding:3px 14px}p{margin:0;padding:0 10px 10px;color:#9da7b3;line-height:1.4}</style>
<canvas id=c></canvas><div><button id=p></button><label><span id=lv></span> <input id=v type=range min=0.1 max=2 step=0.1 value=0.7></label></div>
<p id=n></p><script>
const D=__DATOS__, T=__TEXTOS__;
const n=D.nx*D.ny, raw=atob(D.b), a=new Int8Array(2*n); for(let i=0;i<2*n;i++)a[i]=raw.charCodeAt(i)<<24>>24;
const E=4, x=c.getContext('2d'), m=document.createElement('canvas'); c.width=D.nx*E; c.height=D.ny*E; m.width=D.nx; m.height=D.ny;
const y=m.getContext('2d'), im=y.createImageData(D.nx,D.ny), q=im.data;
function dibuja(w){const co=Math.cos(w), se=Math.sin(w);
 for(let i=0;i<n;i++){const s=Math.tanh(1.4*(a[i]*co-a[n+i]*se)/90), k=Math.abs(s), col=s>0?[255,92,120]:[56,196,255];
  q[4*i]=13+(col[0]-13)*k; q[4*i+1]=17+(col[1]-17)*k; q[4*i+2]=23+(col[2]-23)*k; q[4*i+3]=255;}
 y.putImageData(im,0,0); x.drawImage(m,0,0,c.width,c.height);
 if(D.suelo!==null){x.fillStyle='#4a3b28'; x.fillRect(0,D.suelo*E,c.width,c.height-D.suelo*E);}
 x.strokeStyle='#f0b13c'; x.lineWidth=3; x.lineCap='round'; x.beginPath();
 for(const h of D.h){x.moveTo(h[0]*E,h[1]*E); x.lineTo(h[2]*E,h[3]*E);} x.stroke();}
let w=0, on=true, ant=null; p.textContent=T.pausa; lv.textContent=T.velocidad; n_.textContent=T.nota;
p.onclick=()=>{on=!on; p.textContent=on?T.pausa:T.seguir;};
window.fase=f=>{on=false; w=f; dibuja(w);};
function paso(t){if(ant!==null&&on){w+=Math.min(t-ant,100)/1000*2*Math.PI*+v.value; dibuja(w);} ant=t; requestAnimationFrame(paso);}
dibuja(0); requestAnimationFrame(paso);
</script>""".replace("n_.textContent", "document.getElementById('n').textContent")


def pagina(datos: dict) -> str:
    """La animación como página HTML suelta (para un iframe o para guardarla)."""
    nota = tr("Campo eléctrico E{0} en el plano {1} ({2} hacia la derecha, {3} hacia arriba), ventana de {4} m de ancho. "
              "Rojo y azul son signos opuestos. La amplitud se realza con la distancia. Simulado, sin medir.",
              datos["campo"], datos["plano"], datos["horizontal"], datos["vertical"], f"{datos['ancho_m']:.3g}")
    textos = {"pausa": tr("Pausa"), "seguir": tr("Seguir"), "velocidad": tr("Velocidad"), "nota": html.unescape(nota)}

    def seguro(o):
        return json.dumps(o).replace("</", "<\\/")

    return _PAGINA.replace("__DATOS__", seguro(datos)).replace("__TEXTOS__", seguro(textos))
