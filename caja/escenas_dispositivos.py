"""Escenas con maquetas de dispositivos: un móvil pequeño flotando y una ventana de ordenador (con el móvil encima si se quiere).

  · «app_movil»   móvil en 3D suave con una pantalla de app genérica (cifra principal, filas que entran al decirlas y botón que se pulsa)
                  y etiquetas flotantes alrededor.
  · «ordenador»   ventana de navegador con titular y filas, un móvil pequeño superpuesto y etiquetas flotantes.

Las pantallas son maquetas propias: nunca imitan la app ni la web de una empresa real. Las cifras pasan la comprobación de datos reales como en
el resto de escenas (o la escena se marca «ilustrativo»: true y lo dice en pantalla).
"""
from escenas import ESCENAS, _items, _txt, esc, fromTo, r2, to

TONOS = ("", "up", "down", "acc")
TINTA, GRIS, PAPEL, RAYA = "#0B1020", "#55617A", "#F4F6FC", "#DDE2EE"
COLOR_TONO = {"": TINTA, "up": "#0B6B41", "down": "#A8231B", "acc": "#25407A"}      # tonos oscuros: se leen sobre la pantalla clara
PUNTO = {"": "var(--acc2)", "up": "var(--up)", "down": "var(--down)", "acc": "var(--acc)"}
SITIOS_MOVIL = [("left", 0, 210), ("right", 0, 400), ("left", 14, 610)]             # (lado, margen, altura) de cada etiqueta flotante


def _palabra(x):
    return x.get("cuando") is None or isinstance(x.get("cuando"), str)


def _v_filas(d, err, lo, hi):
    for x in _items(d, "filas", err, lo, hi):
        if (not isinstance(x, dict) or not isinstance(x.get("t"), str) or not x["t"].strip() or len(x["t"]) > 20
                or not isinstance(x.get("v"), str) or not x["v"].strip() or len(x["v"]) > 10 or x.get("tono", "") not in TONOS or not _palabra(x)):
            err("cada fila necesita «t» (hasta 20), «v» (texto de hasta 10), «tono» opcional (up, down, acc) y «cuando» opcional")
            break


def _v_chips(d, err):
    if d.get("chips") is None:
        return
    for x in _items(d, "chips", err, 1, 3):
        if not isinstance(x, dict) or not isinstance(x.get("t"), str) or not x["t"].strip() or len(x["t"]) > 12 or not _palabra(x):
            err("cada etiqueta flotante necesita «t» (hasta 12) y «cuando» opcional")
            break


def _v_cifra(d, k, err, req):
    x = d.get(k)
    if x is None and not req:
        return
    if (not isinstance(x, dict) or not isinstance(x.get("etiqueta"), str) or not x["etiqueta"] or len(x["etiqueta"]) > 20
            or not isinstance(x.get("valor"), str) or not x["valor"] or len(x["valor"]) > 10):
        err(f"«{k}» necesita «etiqueta» (hasta 20) y «valor» (texto de hasta 10)")


def v_app_movil(d, err):
    _txt(d, "titulo", err, 40, req=False)
    _txt(d, "app", err, 16, req=False)
    _txt(d, "boton", err, 18, req=False)
    _v_cifra(d, "saldo", err, True)
    _v_filas(d, err, 2, 4)
    _v_chips(d, err)


def v_ordenador(d, err):
    _txt(d, "titulo", err, 40, req=False)
    _txt(d, "url", err, 24, req=False)
    _txt(d, "cabecera", err, 30)
    _v_cifra(d, "movil", err, False)
    _v_filas(d, err, 2, 4)
    _v_chips(d, err)


def _titulo(c, d):
    if not d.get("titulo"):
        return ""
    fs = 60 if len(d["titulo"]) <= 24 else 50
    return f'<div id="{c.pf}hd" class="big h" style="position:absolute;left:0;right:0;top:0;text-align:center;font-size:{c.fs(fs)}">{esc(d["titulo"])}</div>'


def _js_titulo(c, d):
    if not d.get("titulo"):
        return []
    c.snd(c.t0 + .08, "swipe", .3)
    return [fromTo(f"#{c.pf}hd", {"opacity": 0, "y": -26}, {"opacity": 1, "y": 0, "duration": .4, "ease": "power3.out"}, c.t0 + .08)]


def _chips(c, d, sitios):
    """Etiquetas flotantes: entran con rebote al decir su palabra y se quedan balanceándose."""
    html, js = "", []
    ch = d.get("chips") or []
    for k, x in enumerate(ch):
        lado, margen, alto = sitios[k]
        html += (f'<div id="{c.pf}ch{k}" class="h" style="position:absolute;{lado}:{c.px(margen)};top:{c.px(alto)};z-index:4;display:flex;align-items:center;gap:{c.px(14)};'
                 f'padding:{c.px(16)} {c.px(26)};border-radius:999px;background:rgba(18,26,43,.94);border:{c.px(3)} solid color-mix(in srgb,var(--acc) 55%,var(--border));'
                 f'box-shadow:0 {c.px(14)} {c.px(34)} rgba(0,0,0,.45);font-weight:700;font-size:{c.fs(34)};white-space:nowrap">'
                 f'<i style="width:{c.px(18)};height:{c.px(18)};border-radius:50%;background:var(--acc);box-shadow:0 0 {c.px(12)} var(--acc)"></i>{esc(x["t"])}</div>')
        t = c.T(x.get("cuando"), .3 + .22 * k)
        js += [fromTo(f"#{c.pf}ch{k}", {"opacity": 0, "scale": .4, "x": -40 if lado == "left" else 40}, {"opacity": 1, "scale": 1, "x": 0, "duration": .45, "ease": "back.out(2.2)"}, t),
               fromTo(f"#{c.pf}ch{k}", {"y": 0}, {"y": -14 if k % 2 else 14, "duration": 1.3, "ease": "sine.inOut", "yoyo": True,
                                                    "repeat": max(1, int((c.t1 - t) / 1.3)), "immediateRender": False}, t + .45)]
        c.snd(t, "pop:" + str((k + 1) % 4), .45)
    return html, js


def _telefono(c, ident, ancho, alto, dentro, estilo):
    """Cuerpo del móvil (marco oscuro, isla superior, pantalla clara y un brillo que la cruza)."""
    b = ancho * .028
    return (f'<div id="{ident}" class="h" style="position:absolute;{estilo};width:{c.px(ancho)};height:{c.px(alto)};padding:{c.px(b)};border-radius:{c.px(ancho * .15)};'
            f'background:linear-gradient(150deg,#4A546C,#161B28 35%,#0A0D15);box-shadow:0 {c.px(30)} {c.px(70)} rgba(0,0,0,.6),0 0 {c.px(60)} color-mix(in srgb,var(--acc) 30%,transparent)">'
            f'<div style="position:relative;width:100%;height:100%;overflow:hidden;border-radius:{c.px(ancho * .125)};background:{PAPEL};color:{TINTA}">'
            f'<div style="position:absolute;left:50%;top:{c.px(ancho * .035)};width:{c.px(ancho * .3)};height:{c.px(ancho * .075)};margin-left:-{c.px(ancho * .15)};'
            f'border-radius:999px;background:#0A0D15;z-index:3"></div>{dentro}'
            f'<div id="{ident}gl" data-layout-ignore style="position:absolute;top:-20%;bottom:-20%;left:0;width:45%;transform:translateX(-160%) skewX(-18deg);'
            f'background:linear-gradient(90deg,transparent,rgba(255,255,255,.55),transparent);pointer-events:none"></div></div></div>')


def _js_telefono(c, ident, t, giro=(-30, -9, 9), subida=140):
    """Entrada girando en 3D, balanceo lento durante la escena y un destello en la pantalla."""
    ini, med, fin = giro
    return [fromTo(f"#{ident}", {"opacity": 0, "y": subida, "rotationY": ini, "rotationX": 10, "scale": .86, "transformPerspective": 1500},
                   {"opacity": 1, "y": 0, "rotationY": med, "rotationX": 3, "scale": 1, "duration": .7, "ease": "power3.out"}, t),
            fromTo(f"#{ident}", {"rotationY": med, "rotationX": 3}, {"rotationY": fin, "rotationX": -2, "duration": max(.8, r2(c.t1 - t - .7)),
                                                                         "ease": "sine.inOut", "immediateRender": False}, t + .7),
            fromTo(f"#{ident}gl", {"x": 0}, {"x": c.n(1500), "duration": 1.1, "ease": "power2.inOut", "immediateRender": False}, t + .55)]


def _cifra_anim(c, ident, valor, t):
    return [f'wxDescifra("#{ident}",{r2(t)},.7);'] if any(ch.isdigit() for ch in valor) else []


def e_app_movil(c, d):
    filas = d["filas"]
    tit = _titulo(c, d)
    arriba = 100 if tit else 20
    pw = 520                                                          # el móvil mide lo que ocupa su contenido: sin media pantalla en blanco
    ph = min(c.H / c.u - arriba - 10, max(660, 360 + len(filas) * 132 + (140 if d.get("boton") else 0)))
    arriba += (c.H / c.u - arriba - ph) / 2
    lista = ""
    for k, x in enumerate(filas):
        tono = x.get("tono", "")
        lista += (f'<div id="{c.pf}f{k}" class="h" style="display:flex;align-items:center;gap:{c.px(16)};height:{c.px(116)};padding:0 {c.px(20)};border-radius:{c.px(24)};background:#FFFFFF;border:2px solid {RAYA}">'
                  f'<i style="flex:none;width:{c.px(22)};height:{c.px(22)};border-radius:50%;background:{PUNTO[tono]}"></i>'
                  f'<div style="flex:1;min-width:0;font-weight:600;font-size:{c.fs(34)};line-height:1.15">{esc(x["t"])}</div>'
                  f'<div style="flex:none;font-weight:700;font-size:{c.fs(40)};color:{COLOR_TONO[tono]}">{esc(x["v"])}</div></div>')
    s = d["saldo"]
    boton = (f'<div id="{c.pf}bt" class="h" style="position:absolute;left:{c.px(30)};right:{c.px(30)};bottom:{c.px(30)};height:{c.px(92)};display:flex;align-items:center;justify-content:center;'
             f'border-radius:{c.px(28)};background:linear-gradient(90deg,var(--acc),var(--acc2));font-weight:700;font-size:{c.fs(34)};color:{TINTA}">{esc(d["boton"])}</div>'
             if d.get("boton") else "")
    dentro = (f'<div style="padding:{c.px(82)} {c.px(24)} 0">'
              f'<div style="font-weight:700;font-size:{c.fs(30)};color:{GRIS};text-align:center">{esc(d.get("app") or "Mi cuenta")}</div>'
              f'<div style="margin:{c.px(18)} 0 {c.px(20)};padding:{c.px(22)} {c.px(26)};border-radius:{c.px(30)};background:linear-gradient(135deg,#121A2B,#243556);color:#F4F7FC">'
              f'<div style="font-weight:600;font-size:{c.fs(28)};color:#C5CFE0">{esc(s["etiqueta"])}</div>'
              f'<div id="{c.pf}sv" style="font-weight:700;font-size:{c.fs(82 if len(s["valor"]) <= 8 else 68)};letter-spacing:-.03em;line-height:1.1">{esc(s["valor"])}</div></div>'
              f'<div style="display:flex;flex-direction:column;gap:{c.px(14)}">{lista}</div></div>{boton}')
    dedo = (f'<div id="{c.pf}dedo" class="h" style="position:absolute;left:{c.px(600)};top:{c.px(arriba + ph - 90)};z-index:5">'
            f'<svg viewBox="0 0 40 52" width="{c.n(70)}" height="{c.n(91)}"><path d="M4 3 L36 31 H21 L29 47 L21 50 L14 34 L4 43 Z" fill="#FFFFFF" stroke="{TINTA}" stroke-width="3" stroke-linejoin="round"/></svg></div>'
            if boton else "")
    chips, js_chips = _chips(c, d, SITIOS_MOVIL)
    html = (f'<div style="position:relative;height:100%">{tit}'
            + _telefono(c, c.pf + "tel", pw, ph, dentro, f'left:{c.px((984 - pw) / 2)};top:{c.px(arriba)}') + chips + dedo + '</div>')
    t = c.t0 + .1
    js = _js_titulo(c, d) + _js_telefono(c, c.pf + "tel", t) + _cifra_anim(c, c.pf + "sv", s["valor"], t + .35)
    c.snd(t, "whoosh:1", .4)
    c.snd(t + .5, "card", .35)
    for k, x in enumerate(filas):
        tf = max(c.T(x.get("cuando"), .12 + .55 * k / max(len(filas) - 1, 1)), t + .45 + .18 * k)
        js.append(fromTo(f"#{c.pf}f{k}", {"opacity": 0, "x": 60, "scale": .9}, {"opacity": 1, "x": 0, "scale": 1, "duration": .4, "ease": "back.out(1.7)"}, tf))
        c.snd(tf, "pop:" + str(k % 4), .45)
    if boton:
        tb = c.T(d.get("cuando_boton"), .82)
        js += [fromTo(f"#{c.pf}bt", {"opacity": 0, "y": 40}, {"opacity": 1, "y": 0, "duration": .35, "ease": "power3.out"}, tb - .35),
               fromTo(f"#{c.pf}dedo", {"opacity": 0, "x": 190, "y": 70}, {"opacity": 1, "x": 0, "y": 0, "duration": .45, "ease": "power3.out"}, tb - .15),
               to(f"#{c.pf}dedo", {"scale": .82, "duration": .1, "yoyo": True, "repeat": 1}, tb + .35),
               fromTo(f"#{c.pf}bt", {"scale": 1, "filter": "brightness(1)"}, {"scale": .94, "filter": "brightness(1.45)", "duration": .12, "yoyo": True, "repeat": 1,
                                                                           "immediateRender": False}, tb + .35)]
        c.snd(tb + .38, "tick", .6)
        c.snd(tb + .45, "ding:1", .4)
    return html, js + js_chips


def e_ordenador(c, d):
    filas = d["filas"]
    tit = _titulo(c, d)
    arriba = 190 if tit else 110
    m = d.get("movil")
    vw, vh = 940, 600                       # ventana
    mw, mh = 300, 560                       # móvil superpuesto
    ancho_filas = vw - 64 - (mw - 40 if m else 0)
    lista = ""
    for k, x in enumerate(filas):
        tono = x.get("tono", "")
        lista += (f'<div id="{c.pf}f{k}" class="h" style="display:flex;align-items:center;gap:{c.px(18)};width:{c.px(ancho_filas)};height:{c.px(82)};padding:0 {c.px(22)};border-radius:{c.px(20)};background:#FFFFFF;border:2px solid {RAYA}">'
                  f'<i style="flex:none;width:{c.px(22)};height:{c.px(22)};border-radius:50%;background:{PUNTO[tono]}"></i>'
                  f'<div style="flex:1;min-width:0;font-weight:600;font-size:{c.fs(32)}">{esc(x["t"])}</div>'
                  f'<div style="flex:none;font-weight:700;font-size:{c.fs(40)};color:{COLOR_TONO[tono]}">{esc(x["v"])}</div></div>')
    barra = "".join(f'<i style="width:{c.px(20)};height:{c.px(20)};border-radius:50%;background:{col}"></i>' for col in ("#FF5F57", "#FEBC2E", "#28C840"))
    ventana = (f'<div id="{c.pf}ven" class="h" style="position:absolute;left:{c.px(0 if m else 22)};top:{c.px(arriba)};width:{c.px(vw)};height:{c.px(vh)};overflow:hidden;border-radius:{c.px(30)};'
               f'background:{PAPEL};color:{TINTA};box-shadow:0 {c.px(30)} {c.px(70)} rgba(0,0,0,.6),0 0 {c.px(60)} color-mix(in srgb,var(--acc) 28%,transparent)">'
               f'<div style="display:flex;align-items:center;gap:{c.px(12)};height:{c.px(72)};padding:0 {c.px(24)};background:#1B263B">{barra}'
               f'<div style="margin-left:{c.px(18)};padding:{c.px(6)} {c.px(24)};border-radius:999px;background:#0B1020;color:#C5CFE0;font-weight:600;font-size:{c.fs(28)}">{esc(d.get("url") or "tu-cuenta.ejemplo")}</div></div>'
               f'<div style="padding:{c.px(26)} {c.px(32)}">'
               f'<div style="width:{c.px(ancho_filas)};font-weight:700;font-size:{c.fs(46 if len(d["cabecera"]) <= 20 else 38)};line-height:1.1;letter-spacing:-.02em">{esc(d["cabecera"])}</div>'
               f'<div id="{c.pf}ln" style="width:{c.px(220)};height:{c.px(10)};margin:{c.px(16)} 0 {c.px(22)};border-radius:{c.px(5)};background:linear-gradient(90deg,var(--acc),var(--acc2));transform-origin:left center"></div>'
               f'<div style="display:flex;flex-direction:column;gap:{c.px(14)}">{lista}</div></div></div>')
    tel = ""
    if m:
        dentro = (f'<div style="display:flex;flex-direction:column;align-items:center;justify-content:center;height:100%;padding:{c.px(60)} {c.px(18)} {c.px(24)};text-align:center;gap:{c.px(14)}">'
                  f'<div style="font-weight:600;font-size:{c.fs(30)};line-height:1.2;color:{GRIS}">{esc(m["etiqueta"])}</div>'
                  f'<div id="{c.pf}mv" style="font-weight:700;font-size:{c.fs(64 if len(m["valor"]) <= 7 else 48)};letter-spacing:-.03em;line-height:1.05">{esc(m["valor"])}</div>'
                  f'<svg viewBox="0 0 100 50" width="{c.n(220)}" height="{c.n(110)}" fill="none" stroke="{COLOR_TONO["down" if m.get("tendencia") == "down" else "acc"]}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">'
                  f'<path id="{c.pf}sp" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" d="{"M4 8 L22 16 L40 12 L58 28 L76 23 L96 42" if m.get("tendencia") == "down" else "M4 42 L22 34 L40 38 L58 22 L76 27 L96 8"}"/></svg></div>')
        tel = _telefono(c, c.pf + "tel", mw, mh, dentro, f'right:{c.px(6)};top:{c.px(arriba + 230)};z-index:3')
    sitios = [("left", 0, arriba - 74), ("left", 20, arriba + vh + 36), ("left", 330, arriba + vh + 108)]
    chips, js_chips = _chips(c, d, sitios)
    html = f'<div style="position:relative;height:100%">{tit}{ventana}{tel}{chips}</div>'
    t = c.t0 + .1
    js = _js_titulo(c, d) + [
        fromTo(f"#{c.pf}ven", {"opacity": 0, "y": 120, "rotationX": 24, "scale": .9, "transformPerspective": 1600},
               {"opacity": 1, "y": 0, "rotationX": 4, "scale": 1, "duration": .7, "ease": "power3.out"}, t),
        fromTo(f"#{c.pf}ven", {"rotationY": -5}, {"rotationY": 4, "duration": max(.8, r2(c.t1 - t - .7)), "ease": "sine.inOut", "immediateRender": False}, t + .7),
        fromTo(f"#{c.pf}ln", {"scaleX": 0}, {"scaleX": 1, "duration": .55, "ease": "power3.out"}, t + .4)]
    c.snd(t, "whoosh:0", .4)
    c.snd(t + .5, "card", .35)
    if m:
        js += _js_telefono(c, c.pf + "tel", t + .35, giro=(36, -14, 4), subida=180) + _cifra_anim(c, c.pf + "mv", m["valor"], t + .75)
        js.append(fromTo(f"#{c.pf}sp", {"attr": {"stroke-dashoffset": 1}}, {"attr": {"stroke-dashoffset": 0}, "duration": 1.0, "ease": "power2.out", "immediateRender": False}, t + .8))
        c.snd(t + .35, "swipe", .35)
    for k, x in enumerate(filas):
        tf = max(c.T(x.get("cuando"), .12 + .55 * k / max(len(filas) - 1, 1)), t + .5 + .18 * k)
        js.append(fromTo(f"#{c.pf}f{k}", {"opacity": 0, "x": -60}, {"opacity": 1, "x": 0, "duration": .4, "ease": "back.out(1.6)"}, tf))
        c.snd(tf, "pop:" + str(k % 4), .45)
    return html, js + js_chips


ESCENAS["app_movil"] = (e_app_movil, v_app_movil)
ESCENAS["ordenador"] = (e_ordenador, v_ordenador)
