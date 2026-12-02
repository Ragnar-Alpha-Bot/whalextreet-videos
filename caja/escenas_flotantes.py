"""Escenas de recuadros flotantes en 3D: tarjetas pequeñas que flotan, se conectan, se montan o giran alrededor de una idea.

  · «enjambre»    nube de tarjetitas en profundidad (las de fondo, borrosas) y 3 a 6 con nombre que vuelan al frente al decirlas.
  · «conexiones»  fila de pasos conectados arriba y opciones abajo; cada opción se une a un paso con ✓ (encaja) o ✕ (no encaja).
  · «ventanas»    2 o 3 ventanitas flotantes, cada una con su etiqueta y sus iconos, que reciben un sello ✓ o ✕.
  · «montaje»     una tarjeta con huecos que se rellenan uno a uno: el panel de abajo explica la pieza y su icono vuela al hueco.
  · «orbita»      un centro con 3 a 6 satélites unidos por líneas que giran despacio dentro de un anillo.

Los textos y cifras pasan la comprobación de datos reales como en el resto de escenas (ver fidelidad.py). La numeración «01», «02» es solo orden.
"""
import math

from escenas import ESCENAS, _items, _txt, esc, fromTo, r2, to
from escenas_ui import ICONOS_PASO, _icono, lista_iconos

TONOS = ("acc", "acc2", "up", "down", "warn")
CARTA = "rgba(18,26,43,.94)"
FONDO_X = [40, 300, 690, 860, 150, 520, 820, 10, 400, 640, 230, 760, 90, 560, 880, 350]       # fondo del enjambre: posiciones fijas (render repetible)
FONDO_Y = [60, 20, 90, 260, 330, 190, 480, 540, 640, 560, 800, 780, 920, 890, 700, 470]


def _t(x, k, max_):
    v = x.get(k)
    return isinstance(v, str) and bool(v.strip()) and len(v) <= max_


def _opt(x, k, max_):
    return x.get(k) is None or _t(x, k, max_)


def _base(x):
    """Comprobaciones comunes de una pieza: icono y tono conocidos y «cuando» opcional como palabra de la voz."""
    return (isinstance(x, dict) and (x.get("icono") is None or x["icono"] in ICONOS_PASO) and x.get("tono", "acc") in TONOS
            and (x.get("cuando") is None or isinstance(x.get("cuando"), str)))


def _titulo(c, d):
    if not d.get("titulo"):
        return "", []
    fs = 66 if len(d["titulo"]) <= 22 else 52
    html = f'<div id="{c.pf}hd" class="big h" style="position:absolute;left:0;right:0;top:0;text-align:center;z-index:6;font-size:{c.fs(fs)}">{esc(d["titulo"])}</div>'
    c.snd(c.t0 + .08, "swipe", .3)
    return html, [fromTo(f"#{c.pf}hd", {"opacity": 0, "y": -30, "scale": 1.12}, {"opacity": 1, "y": 0, "scale": 1, "duration": .45, "ease": "power3.out"}, c.t0 + .08)]


def _momento(c, x, k, n, minimo):
    """Segundo en que entra la pieza k de n: la palabra «cuando» o repartida por la frase, nunca antes de «minimo»."""
    return max(c.T(x.get("cuando"), .08 + .68 * k / max(n - 1, 1)) - .1, minimo)


def _flota(c, sel, t, amplitud, periodo=1.5):
    """Balanceo suave desde «t» hasta el final de la escena."""
    return fromTo(sel, {"y": 0}, {"y": c.n(amplitud), "duration": periodo, "ease": "sine.inOut", "yoyo": True,
                                  "repeat": max(1, int((c.t1 - t) / periodo)), "immediateRender": False}, t)


def _caja_icono(c, nombre, tono, lado, ident="", extra=""):
    ident = f' id="{ident}" class="h"' if ident else ""
    return (f'<div{ident} style="display:flex;align-items:center;justify-content:center;width:{c.px(lado)};height:{c.px(lado)};border-radius:{c.px(lado * .22)};'
            f'color:var(--{tono});background:{CARTA};border:{c.px(4)} solid var(--{tono});box-shadow:0 0 {c.px(26)} color-mix(in srgb,var(--{tono}) 45%,transparent);{extra}">'
            f'{_icono(nombre, c.n(lado * .56))}</div>')


def _sello(c, ident, mal, lado, estilo):
    trazo = "M30 30 L70 70 M70 30 L30 70" if mal else "M26 52 L43 69 L75 34"
    return (f'<div id="{ident}" class="h" style="position:absolute;{estilo};width:{c.px(lado)};height:{c.px(lado)};z-index:7;border-radius:50%;'
            f'background:var(--{"down" if mal else "up"});box-shadow:0 0 {c.px(24)} var(--{"down" if mal else "up"})">'
            f'<svg viewBox="0 0 100 100" width="100%" height="100%" fill="none" stroke="#FFFFFF" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"><path d="{trazo}"/></svg></div>')


# ---------------------------------------------------------------------------------------------------------------------
# ENJAMBRE
# ---------------------------------------------------------------------------------------------------------------------
SITIOS_ENJAMBRE = {3: [(60, 220), (560, 400), (170, 640)],
                   4: [(40, 200), (570, 330), (80, 570), (540, 720)],
                   5: [(30, 190), (560, 250), (290, 470), (30, 700), (560, 760)],
                   6: [(30, 190), (560, 240), (40, 430), (550, 520), (60, 690), (540, 780)]}


def v_enjambre(d, err):
    _txt(d, "titulo", err, 36, req=False)
    for x in _items(d, "tarjetas", err, 3, 6):
        if not _base(x) or not _t(x, "t", 18) or not _opt(x, "v", 10):
            err(f"cada tarjeta necesita «t» (hasta 18); opcionales «v» (hasta 10), «icono» ({lista_iconos()}), «tono» y «cuando»")
            break


def e_enjambre(c, d):
    cartas = d["tarjetas"]
    n = len(cartas)
    tit, js = _titulo(c, d)
    html = ""
    t0 = c.t0 + .1
    for k, (x, y) in enumerate(zip(FONDO_X, FONDO_Y)):          # tarjetitas lejanas, borrosas: dan profundidad
        w = 90 + (k * 23) % 80
        col = "acc" if k % 3 else "acc2"
        html += (f'<div id="{c.pf}bg{k}" class="h" data-layout-ignore style="position:absolute;left:{c.px(x)};top:{c.px(y + 110)};width:{c.px(w)};height:{c.px(w * .62)};'
                 f'border-radius:{c.px(16)};background:{CARTA};border:{c.px(2)} solid var(--{col});filter:blur({c.px(1 + k % 4)});padding:{c.px(14)}">'
                 f'<i style="display:block;width:70%;height:{c.px(9)};border-radius:9px;background:var(--{col});opacity:.8"></i>'
                 f'<i style="display:block;width:48%;height:{c.px(9)};margin-top:{c.px(12)};border-radius:9px;background:var(--muted);opacity:.6"></i></div>')
        t = t0 + .035 * k
        js += [fromTo(f"#{c.pf}bg{k}", {"opacity": 0, "scale": .1, "x": c.n((492 - x) * .7), "rotationY": 60},
                      {"opacity": .2 + (k % 5) * .09, "scale": 1, "x": 0, "rotationY": 0, "duration": .8, "ease": "power3.out"}, t),
               _flota(c, f"#{c.pf}bg{k}", t + .8, (-1) ** k * (14 + k % 5 * 6), 1.6 + (k % 3) * .3)]
    c.snd(t0, "whoosh:1", .4)
    for k, x in enumerate(cartas):
        tono = x.get("tono", "acc")
        px, py = SITIOS_ENJAMBRE[n][k]
        valor = f'<div style="font-weight:700;font-size:{c.fs(46)};line-height:1.05;color:var(--{tono})">{esc(x["v"])}</div>' if x.get("v") else ""
        html += (f'<div id="{c.pf}c{k}" class="h" style="position:absolute;left:{c.px(px)};top:{c.px(py)};width:{c.px(390)};min-height:{c.px(150)};z-index:{3 + k % 2};display:flex;align-items:center;gap:{c.px(18)};'
                 f'padding:{c.px(20)} {c.px(22)};border-radius:{c.px(28)};background:{CARTA};border:{c.px(3)} solid var(--{tono});'
                 f'box-shadow:0 {c.px(20)} {c.px(44)} rgba(0,0,0,.55),0 0 {c.px(34)} color-mix(in srgb,var(--{tono}) 35%,transparent)">'
                 f'<div style="flex:none;color:var(--{tono})">{_icono(x.get("icono", "moneda"), c.n(70))}</div>'
                 f'<div style="min-width:0"><div style="font-weight:700;font-size:{c.fs(36)};line-height:1.15">{esc(x["t"])}</div>{valor}</div></div>')
        t = _momento(c, x, k, n, c.t0 + .45 + .22 * k)
        lado = -1 if px < 300 else 1
        js += [fromTo(f"#{c.pf}c{k}", {"opacity": 0, "scale": .15, "rotationY": 70 * lado, "x": c.n(-160 * lado), "transformPerspective": 1200},
                      {"opacity": 1, "scale": 1, "rotationY": 7 * lado, "x": 0, "duration": .6, "ease": "back.out(1.5)"}, t),
               fromTo(f"#{c.pf}c{k}", {"rotationY": 7 * lado}, {"rotationY": -6 * lado, "duration": max(.8, r2(c.t1 - t - .6)), "ease": "sine.inOut", "immediateRender": False}, t + .6),
               _flota(c, f"#{c.pf}c{k}", t + .6, (-1) ** k * 16)]
        c.snd(t, "pop:" + str(k % 4), .5)
    return f'<div style="position:relative;height:100%">{tit}{html}</div>', js


# ---------------------------------------------------------------------------------------------------------------------
# CONEXIONES
# ---------------------------------------------------------------------------------------------------------------------
def v_conexiones(d, err):
    _txt(d, "titulo", err, 36, req=False)
    filas = {}
    for k in ("arriba", "abajo"):
        f = d.get(k)
        if not isinstance(f, dict) or not _opt(f, "etiqueta", 16):
            err(f"«{k}» necesita «nodos» y, si quieres, «etiqueta» (hasta 16)")
            return
        nodos = _items(f, "nodos", err, 2, 4)
        if any(not _base(x) or not _t(x, "t", 11) or x.get("icono") is None for x in nodos):
            err(f"cada nodo de «{k}» necesita «t» (hasta 11) e «icono» ({lista_iconos()})")
            return
        filas[k] = nodos
    for x in _items(d, "enlaces", err, 1, 4):
        if (not _base(x) or type(x.get("de")) is not int or type(x.get("a")) is not int or not isinstance(x.get("ok"), bool)
                or not 0 <= x["de"] < len(filas["abajo"]) or not 0 <= x["a"] < len(filas["arriba"])):
            err("cada enlace necesita «de» (posición del nodo de abajo), «a» (posición del de arriba), empezando en 0, y «ok» (true o false)")
            break


def e_conexiones(c, d):
    tit, js = _titulo(c, d)
    html = tit
    y_arr, y_aba, lado = 250, 700, 150
    t0 = c.t0 + .15
    centros = {}
    for nombre, y, tono_def, base in (("arriba", y_arr, "acc", t0), ("abajo", y_aba, "acc2", t0 + .5)):
        f = d[nombre]
        n = len(f["nodos"])
        paso = 920 / n
        centros[nombre] = [32 + paso * (k + .5) for k in range(n)]
        if f.get("etiqueta"):
            ey = y - 92 if nombre == "arriba" else y + lado + 82
            html += (f'<div id="{c.pf}e{nombre}" class="h" style="position:absolute;left:0;right:0;top:{c.px(ey)};text-align:center">'
                     f'<span style="display:inline-block;padding:{c.px(10)} {c.px(30)};border-radius:999px;border:{c.px(3)} solid var(--{tono_def});background:{CARTA};'
                     f'font-weight:700;font-size:{c.fs(30)};letter-spacing:.06em;text-transform:uppercase">{esc(f["etiqueta"])}</span></div>')
            js.append(fromTo(f"#{c.pf}e{nombre}", {"opacity": 0, "scale": .6}, {"opacity": 1, "scale": 1, "duration": .35, "ease": "back.out(2)"}, base))
        for k, x in enumerate(f["nodos"]):
            tono = x.get("tono", tono_def)
            cx = centros[nombre][k]
            ident = f"{c.pf}{nombre[:2]}{k}"
            html += (f'<div id="{ident}" class="h" style="position:absolute;left:{c.px(cx - paso / 2)};top:{c.px(y)};width:{c.px(paso)};z-index:3;display:flex;flex-direction:column;align-items:center;gap:{c.px(12)}">'
                     f'{_caja_icono(c, x["icono"], tono, lado)}<div style="font-weight:700;font-size:{c.fs(30)};text-align:center;line-height:1.1">{esc(x["t"])}</div></div>')
            t = base + .13 * k
            js += [fromTo(f"#{ident}", {"opacity": 0, "scale": .2, "y": c.n(-60 if nombre == "arriba" else 60)}, {"opacity": 1, "scale": 1, "y": 0, "duration": .45, "ease": "back.out(1.9)"}, t),
                   _flota(c, f"#{ident}", t + .45, (-1) ** k * 9)]
            c.snd(t, "pop:" + str(k % 4), .35)
    lineas = ""
    n_arr = len(d["arriba"]["nodos"])
    paso_arr = centros["arriba"]
    for k in range(n_arr - 1):                                    # los pasos de arriba van unidos entre sí
        x1, x2 = paso_arr[k] + lado / 2 + 6, paso_arr[k + 1] - lado / 2 - 6
        lineas += (f'<path id="{c.pf}u{k}" d="M{x1:.0f} {y_arr + lado / 2} H{x2:.0f}" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" stroke="var(--acc)" stroke-width="7"/>')
        js.append(fromTo(f"#{c.pf}u{k}", {"attr": {"stroke-dashoffset": 1}}, {"attr": {"stroke-dashoffset": 0}, "duration": .3, "immediateRender": False}, t0 + .45 + .13 * k))
    enlaces = d["enlaces"]
    sellos = ""
    for k, x in enumerate(enlaces):
        x1, x2 = centros["abajo"][x["de"]], centros["arriba"][x["a"]]
        y1, y2 = y_aba - 6, y_arr + lado + 66
        col = "up" if x["ok"] else "down"
        lineas += (f'<path id="{c.pf}l{k}" d="M{x1:.0f} {y1} C{x1:.0f} {y1 - 170} {x2:.0f} {y2 + 170} {x2:.0f} {y2}" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" '
                   f'stroke="var(--{col})" stroke-width="8" style="filter:drop-shadow(0 0 8px var(--{col}))"/>')
        s = .27                                                     # punto de la curva donde va el sello (cerca de su opción)
        mx = x1 + (x2 - x1) * s * s * (3 - 2 * s)
        my = (1 - s) ** 3 * y1 + 3 * (1 - s) ** 2 * s * (y1 - 170) + 3 * (1 - s) * s * s * (y2 + 170) + s ** 3 * y2
        sellos += _sello(c, f"{c.pf}s{k}", not x["ok"], 70, f"left:{c.px(mx - 35)};top:{c.px(my - 35)}")
        t = _momento(c, x, k, len(enlaces), t0 + 1.1 + .35 * k)
        js += [fromTo(f"#{c.pf}l{k}", {"attr": {"stroke-dashoffset": 1}}, {"attr": {"stroke-dashoffset": 0}, "duration": .45, "ease": "power2.inOut", "immediateRender": False}, t),
               fromTo(f"#{c.pf}s{k}", {"opacity": 0, "scale": 2.4}, {"opacity": 1, "scale": 1, "duration": .3, "ease": "back.out(2)"}, t + .4)]
        c.snd(t, "swipe", .3)
        c.snd(t + .45, "ding:1" if x["ok"] else "tick", .5)
    svg = (f'<svg viewBox="0 0 984 1010" width="{c.n(984)}" height="{c.n(1010)}" fill="none" stroke-linecap="round" data-layout-ignore '
           f'style="position:absolute;left:0;top:0;z-index:1">{lineas}</svg>')
    return f'<div style="position:relative;height:100%">{svg}{html}{sellos}</div>', js


# ---------------------------------------------------------------------------------------------------------------------
# VENTANAS
# ---------------------------------------------------------------------------------------------------------------------
def v_ventanas(d, err):
    _txt(d, "titulo", err, 36, req=False)
    for v in _items(d, "ventanas", err, 2, 3):
        if not _base(v) or not _t(v, "nombre", 20) or not _opt(v, "etiqueta", 24) or not isinstance(v.get("mal"), bool):
            err("cada ventana necesita «nombre» (hasta 20), «mal» (true o false), «etiqueta» opcional (hasta 24) e «items»")
            break
        if any(not _base(x) or x.get("icono") is None or not _t(x, "t", 10) for x in _items(v, "items", err, 2, 4)):
            err(f"cada pieza de una ventana necesita «icono» ({lista_iconos()}) y «t» (hasta 10)")
            break


def e_ventanas(c, d):
    vs = d["ventanas"]
    n = len(vs)
    tit, js = _titulo(c, d)
    arriba = 110 if tit else 10
    alto = min(330, (1000 - arriba - 28 * (n - 1)) / n)
    arriba += (1000 - arriba - alto * n - 28 * (n - 1)) / 2
    html = tit
    for k, v in enumerate(vs):
        tono = "down" if v["mal"] else "up"
        y = arriba + k * (alto + 28)
        x0 = 40 + (k % 2) * 40                                      # escalonadas: parecen flotar a distintas alturas
        piezas = ""
        for j, x in enumerate(v["items"]):
            union = f'<i style="flex:1;max-width:{c.px(60)};height:{c.px(6)};margin-bottom:{c.px(40)};border-radius:6px;background:var(--acc);opacity:.7"></i>' if j else ""
            piezas += (f'{union}<div id="{c.pf}v{k}p{j}" class="h" style="display:flex;flex-direction:column;align-items:center;gap:{c.px(8)};width:{c.px(160)}">'
                       f'{_caja_icono(c, x["icono"], x.get("tono", "acc"), min(112, alto - 204))}<div style="font-weight:600;font-size:{c.fs(28)};white-space:nowrap">{esc(x["t"])}</div></div>')
        placa = (f'<div style="align-self:center;padding:{c.px(6)} {c.px(24)};border-radius:999px;border:{c.px(3)} solid var(--{tono});font-weight:700;font-size:{c.fs(30)};'
                 f'text-transform:uppercase;letter-spacing:.04em">{esc(v["etiqueta"])}</div>' if v.get("etiqueta") else "")
        puntos = "".join(f'<i style="width:{c.px(14)};height:{c.px(14)};border-radius:50%;background:{col}"></i>' for col in ("#FF5F57", "#FEBC2E", "#28C840"))
        html += (f'<div id="{c.pf}v{k}" class="h" style="position:absolute;left:{c.px(x0)};top:{c.px(y)};width:{c.px(864)};height:{c.px(alto)};display:flex;flex-direction:column;'
                 f'border-radius:{c.px(26)};overflow:hidden;background:{CARTA};border:{c.px(3)} solid color-mix(in srgb,var(--{tono}) 55%,var(--border));'
                 f'box-shadow:0 {c.px(24)} {c.px(50)} rgba(0,0,0,.55),0 0 {c.px(40)} color-mix(in srgb,var(--{tono}) 22%,transparent)">'
                 f'<div style="display:flex;align-items:center;gap:{c.px(10)};padding:{c.px(12)} {c.px(20)};background:rgba(255,255,255,.06)">{puntos}'
                 f'<span style="margin-left:{c.px(12)};font-weight:700;font-size:{c.fs(30)};color:var(--muted)">{esc(v["nombre"])}</span></div>'
                 f'<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:{c.px(16)};padding:{c.px(10)} {c.px(16)}">{placa}'
                 f'<div style="display:flex;justify-content:center;align-items:center">{piezas}</div></div></div>')
        html += _sello(c, f"{c.pf}s{k}", v["mal"], 92, f"left:{c.px(x0 + 864 - 56)};top:{c.px(y - 30)}")
        t = _momento(c, v, k, n, c.t0 + .2 + .5 * k)
        lado = -1 if k % 2 else 1
        js += [fromTo(f"#{c.pf}v{k}", {"opacity": 0, "y": c.n(160), "rotationX": 34, "rotationY": 18 * lado, "scale": .8, "transformPerspective": 1500},
                      {"opacity": 1, "y": 0, "rotationX": 4, "rotationY": 5 * lado, "scale": 1, "duration": .65, "ease": "power3.out"}, t),
               fromTo(f"#{c.pf}v{k}", {"rotationY": 5 * lado}, {"rotationY": -5 * lado, "duration": max(.8, r2(c.t1 - t - .65)), "ease": "sine.inOut", "immediateRender": False}, t + .65)]
        c.snd(t, "whoosh:" + str(k % 2), .35)
        for j in range(len(v["items"])):
            tp = t + .3 + .16 * j
            js.append(fromTo(f"#{c.pf}v{k}p{j}", {"opacity": 0, "scale": .3}, {"opacity": 1, "scale": 1, "duration": .35, "ease": "back.out(2.2)"}, tp))
            c.snd(tp, "pop:" + str(j % 4), .3)
        ts = min(t + .5 + .16 * len(v["items"]), c.t1 - .5)
        js.append(fromTo(f"#{c.pf}s{k}", {"opacity": 0, "scale": 3, "rotation": -50}, {"opacity": 1, "scale": 1, "rotation": 0, "duration": .35, "ease": "back.out(1.8)"}, ts))
        c.snd(ts, "tick" if v["mal"] else "ding:1", .5)
    return f'<div style="position:relative;height:100%">{html}</div>', js


# ---------------------------------------------------------------------------------------------------------------------
# MONTAJE
# ---------------------------------------------------------------------------------------------------------------------
def v_montaje(d, err):
    _txt(d, "nombre", err, 20)
    _txt(d, "final", err, 14, req=False)
    for p in _items(d, "pasos", err, 2, 4):
        if not _base(p) or p.get("icono") is None or not _t(p, "t", 16):
            err(f"cada pieza necesita «t» (hasta 16), «icono» ({lista_iconos()}) e «items» (2 a 3 líneas)")
            break
        if any(not isinstance(x, str) or not x.strip() or len(x) > 22 for x in _items(p, "items", err, 2, 3)):
            err("cada línea de «items» es un texto de hasta 22 letras")
            break


def e_montaje(c, d):
    pasos = d["pasos"]
    n = len(pasos)
    js, html = [], ""
    hueco, sep = 150, 34
    ancho_fila = n * hueco + (n - 1) * sep
    x0 = (984 - ancho_fila) / 2
    cab = (f'<div id="{c.pf}cab" class="h" style="position:absolute;left:{c.px(62)};top:{c.px(70)};width:{c.px(860)};height:{c.px(300)};border-radius:{c.px(34)};background:{CARTA};'
           f'border:{c.px(3)} solid color-mix(in srgb,var(--acc) 50%,var(--border));box-shadow:0 {c.px(24)} {c.px(50)} rgba(0,0,0,.5),0 0 {c.px(44)} color-mix(in srgb,var(--acc) 25%,transparent)">'
           f'<div style="position:absolute;left:{c.px(34)};top:{c.px(28)};width:{c.px(560)};font-weight:700;font-size:{c.fs(38)};text-transform:uppercase;letter-spacing:.04em;white-space:nowrap">{esc(d["nombre"])}</div>')
    for k in range(n):
        cab += (f'<div style="position:absolute;left:{c.px(x0 - 62 + k * (hueco + sep))};top:{c.px(110)};width:{c.px(hueco)};height:{c.px(hueco)};border-radius:{c.px(34)};'
                f'border:{c.px(4)} dashed var(--muted);opacity:.45"></div>')
    cab += '</div>'
    html += cab
    final = d.get("final") or "Listo"
    html += (f'<div id="{c.pf}ok" class="h" style="position:absolute;right:{c.px(92)};top:{c.px(92)};z-index:5;padding:{c.px(8)} {c.px(24)};border-radius:999px;'
             f'background:var(--up);color:#06120B;font-weight:700;font-size:{c.fs(28)};text-transform:uppercase">✓ {esc(final)}</div>')
    t0 = c.t0 + .15
    js.append(fromTo(f"#{c.pf}cab", {"opacity": 0, "y": c.n(-90), "rotationX": -28, "transformPerspective": 1500},
                     {"opacity": 1, "y": 0, "rotationX": 0, "duration": .55, "ease": "power3.out"}, t0))
    c.snd(t0, "swipe", .35)
    tiempos = []
    for k, p in enumerate(pasos):
        tiempos.append(max(c.T(p.get("cuando"), .04 + .8 * k / n) - .1, (tiempos[-1] + .9) if tiempos else t0 + .35))
    for k, p in enumerate(pasos):
        tono = p.get("tono", ["acc", "acc2", "warn", "up"][k])
        t = tiempos[k]
        fin = tiempos[k + 1] - .15 if k + 1 < n else None
        lineas = ""
        for j, x in enumerate(p["items"]):
            lineas += (f'<div id="{c.pf}p{k}i{j}" class="h" style="display:flex;align-items:center;gap:{c.px(20)};margin-top:{c.px(36)}">'
                       f'<div style="flex:none;width:{c.px(48)};height:{c.px(48)};border-radius:{c.px(12)};background:var(--{tono})">'
                       f'<svg viewBox="0 0 100 100" width="100%" height="100%" fill="none" stroke="#08101E" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"><path d="M26 52 L43 69 L75 34"/></svg></div>'
                       f'<div style="font-weight:600;font-size:{c.fs(40)}">{esc(x)}</div></div>')
        html += (f'<div id="{c.pf}p{k}" class="h" style="position:absolute;left:{c.px(112)};top:{c.px(500)};width:{c.px(760)};padding:{c.px(34)} {c.px(40)} {c.px(44)};border-radius:{c.px(34)};'
                 f'background:{CARTA};border:{c.px(3)} solid var(--{tono});box-shadow:0 {c.px(24)} {c.px(50)} rgba(0,0,0,.5),0 0 {c.px(40)} color-mix(in srgb,var(--{tono}) 28%,transparent)">'
                 f'<div style="display:flex;align-items:center;gap:{c.px(22)}"><div style="color:var(--{tono})">{_icono(p["icono"], c.n(80))}</div><div>'
                 f'<div style="font-weight:700;font-size:{c.fs(30)};color:var(--{tono})">0{k + 1}</div>'
                 f'<div style="font-weight:700;font-size:{c.fs(52)};text-transform:uppercase;line-height:1.05">{esc(p["t"])}</div></div></div>{lineas}</div>')
        js.append(fromTo(f"#{c.pf}p{k}", {"opacity": 0, "x": c.n(420), "rotationY": -40, "transformPerspective": 1500},
                         {"opacity": 1, "x": 0, "rotationY": 0, "duration": .45, "ease": "power3.out"}, t))
        c.snd(t, "whoosh:" + str(k % 2), .35)
        hueco_t = (fin if fin else c.t1 - .5) - t
        for j in range(len(p["items"])):
            ti = t + .3 + min(.28, hueco_t * .14) * j
            js.append(fromTo(f"#{c.pf}p{k}i{j}", {"opacity": 0, "x": 40}, {"opacity": 1, "x": 0, "duration": .3, "ease": "power2.out"}, ti))
            c.snd(ti, "pop:" + str(j % 4), .3)
        # el icono vuela desde el panel hasta su hueco
        destino = x0 + k * (hueco + sep)
        tv = t + max(.55, hueco_t * .55)
        html += _caja_icono(c, p["icono"], tono, hueco, f"{c.pf}f{k}", f"position:absolute;left:{c.px(destino)};top:{c.px(180)};z-index:6")
        js.append(fromTo(f"#{c.pf}f{k}", {"opacity": 0, "x": c.n(155 - destino), "y": c.n(330), "scale": .6, "rotation": -28},
                         {"opacity": 1, "x": 0, "y": 0, "scale": 1, "rotation": 0, "duration": .55, "ease": "power3.inOut"}, tv))
        c.snd(tv + .5, "card", .45)
        if fin:
            js.append(to(f"#{c.pf}p{k}", {"opacity": 0, "x": c.n(-420), "rotationY": 40, "duration": .3, "ease": "power2.in"}, fin - .15))
    tf = min(tiempos[-1] + max(.55, (c.t1 - .5 - tiempos[-1]) * .55) + .6, c.t1 - .35)
    js.append(fromTo(f"#{c.pf}ok", {"opacity": 0, "scale": 2.2}, {"opacity": 1, "scale": 1, "duration": .3, "ease": "back.out(2)"}, tf))
    c.snd(tf, "ding:1", .5)
    return f'<div style="position:relative;height:100%">{html}</div>', js


# ---------------------------------------------------------------------------------------------------------------------
# ÓRBITA
# ---------------------------------------------------------------------------------------------------------------------
def v_orbita(d, err):
    _txt(d, "titulo", err, 36, req=False)
    centro = d.get("centro")
    if not _base(centro) or centro.get("icono") is None or not _opt(centro, "t", 12):
        err(f"«centro» necesita «icono» ({lista_iconos()}) y, si quieres, «t» (hasta 12)")
    for x in _items(d, "satelites", err, 3, 6):
        if not _base(x) or x.get("icono") is None or not _t(x, "t", 12) or not _opt(x, "v", 8):
            err(f"cada satélite necesita «icono» ({lista_iconos()}) y «t» (hasta 12); «v» opcional (hasta 8)")
            break


def e_orbita(c, d):
    sats = d["satelites"]
    n = len(sats)
    tit, js = _titulo(c, d)
    cx, cy, radio, lado = 492, 525 if tit else 490, 300, 140
    t0 = c.t0 + .15
    giro = 26                                                     # grados que rota la corona durante la escena (las piezas se mantienen derechas)
    dur = max(1.0, r2(c.t1 - t0))
    lineas, html = "", ""
    for k, x in enumerate(sats):
        ang = -math.pi / 2 + 2 * math.pi * k / n - math.radians(giro) / 2 + (math.pi / n if n % 2 == 0 else 0)
        sx, sy = cx + radio * math.cos(ang), cy + radio * math.sin(ang)
        tono = x.get("tono", "acc")
        t = _momento(c, x, k, n, t0 + .4 + .2 * k)
        lineas += (f'<path id="{c.pf}l{k}" d="M{cx} {cy} L{sx:.1f} {sy:.1f}" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" stroke="var(--{tono})" stroke-width="5" opacity=".75"/>')
        valor = f'<div style="font-weight:700;font-size:{c.fs(34)};color:var(--{tono});line-height:1.05">{esc(x["v"])}</div>' if x.get("v") else ""
        html += (f'<div id="{c.pf}o{k}" style="position:absolute;left:{c.px(sx - 125)};top:{c.px(sy - lado / 2)};width:{c.px(250)};z-index:3">'
                 f'<div id="{c.pf}s{k}" class="h" style="display:flex;flex-direction:column;align-items:center;gap:{c.px(8)}">{_caja_icono(c, x["icono"], tono, lado)}'
                 f'<div style="padding:{c.px(4)} {c.px(16)};border-radius:{c.px(16)};background:{CARTA};text-align:center">'
                 f'<div style="font-weight:700;font-size:{c.fs(30)};white-space:nowrap">{esc(x["t"])}</div>{valor}</div></div></div>')
        # la pieza sigue el arco: x/y del contenedor se calculan en varios tramos para que la línea y la pieza no se separen
        pasos = 8
        for p in range(pasos):
            a1 = ang + math.radians(giro) * (p + 1) / pasos
            dx, dy = cx + radio * math.cos(a1) - sx, cy + radio * math.sin(a1) - sy
            js.append(to(f"#{c.pf}o{k}", {"x": c.n(dx), "y": c.n(dy), "duration": r2(dur / pasos), "ease": "none"}, t0 + dur * p / pasos))
        js += [fromTo(f"#{c.pf}s{k}", {"opacity": 0, "scale": .1}, {"opacity": 1, "scale": 1, "duration": .5, "ease": "back.out(2)"}, t),
               fromTo(f"#{c.pf}l{k}", {"attr": {"stroke-dashoffset": 1}}, {"attr": {"stroke-dashoffset": 0}, "duration": .35, "immediateRender": False}, max(t - .25, t0))]
        c.snd(t, "pop:" + str(k % 4), .45)
    anillos = (f'<circle cx="{cx}" cy="{cy}" r="{radio}" stroke="var(--acc)" stroke-width="3" stroke-dasharray="4 18" opacity=".55"/>'
               f'<circle cx="{cx}" cy="{cy}" r="190" stroke="var(--acc2)" stroke-width="10" stroke-dasharray="46 34" opacity=".4"/>')
    svg = (f'<svg viewBox="0 0 984 1010" width="{c.n(984)}" height="{c.n(1010)}" fill="none" stroke-linecap="round" data-layout-ignore style="position:absolute;left:0;top:0;z-index:1">'
           f'<g id="{c.pf}an">{anillos}</g><g id="{c.pf}lg">{lineas}</g></svg>')
    centro = d["centro"]
    nombre = f'<div style="font-weight:700;font-size:{c.fs(34)};margin-top:{c.px(6)};white-space:nowrap">{esc(centro["t"])}</div>' if centro.get("t") else ""
    html += (f'<div id="{c.pf}ce" class="h" style="position:absolute;left:{c.px(cx - 125)};top:{c.px(cy - 125)};width:{c.px(250)};height:{c.px(250)};z-index:4;display:flex;flex-direction:column;'
             f'align-items:center;justify-content:center;border-radius:50%;background:{CARTA};border:{c.px(5)} solid var(--acc);color:var(--text);'
             f'box-shadow:0 0 {c.px(70)} color-mix(in srgb,var(--acc) 55%,transparent)"><div style="color:var(--acc)">{_icono(centro["icono"], c.n(110))}</div>{nombre}</div>')
    js += [fromTo(f"#{c.pf}ce", {"opacity": 0, "scale": .2}, {"opacity": 1, "scale": 1, "duration": .55, "ease": "back.out(1.8)"}, t0),
           fromTo(f"#{c.pf}lg", {"rotation": 0, "svgOrigin": f"{cx} {cy}"}, {"rotation": giro, "duration": dur, "ease": "none", "svgOrigin": f"{cx} {cy}"}, t0),
           fromTo(f"#{c.pf}an", {"rotation": 0, "svgOrigin": f"{cx} {cy}", "opacity": 0}, {"rotation": -70, "opacity": 1, "duration": dur, "ease": "none", "svgOrigin": f"{cx} {cy}"}, t0)]
    c.snd(t0, "whoosh:1", .4)
    return f'<div style="position:relative;height:100%">{tit}{svg}{html}</div>', js


ESCENAS.update({"enjambre": (e_enjambre, v_enjambre), "conexiones": (e_conexiones, v_conexiones), "ventanas": (e_ventanas, v_ventanas),
                "montaje": (e_montaje, v_montaje), "orbita": (e_orbita, v_orbita)})
