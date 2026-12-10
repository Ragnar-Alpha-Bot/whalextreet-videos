"""Once «mundos visuales» para intercalar según el tema. Las ideas salen del catálogo de estilos de LumReels (github.com/lumtekvn/lumreels,
licencia MIT, © 2026 Lumtek); el código es propio y está adaptado al motor y a la marca de WhaleXtreet.

  escena       cuándo usarla                                              idea del catálogo
  expediente   contar qué pasó: una crisis, una estafa, un caso            004 expediente de misterio
  panel_led    varias cotizaciones o datos de mercado de golpe             128 panel de bolsa LED
  cartel       desmontar un mito: creencia contra realidad                 042 póster Bauhaus
  niveles      un plan por pasos que se van superando                      010 videojuego de 8 bits
  comic_dias   cómo se siente un inversor día a día (emociones)            143 cómic en viñetas
  cuaderno     una cuenta o una regla explicada a mano                     120 cuaderno escolar
  metro        la ruta completa de un plan, estación a estación            104 mapa de metro
  cartas       tres errores, secretos o señales que se destapan            098 cartas boca abajo
  recorte      una noticia o un aviso con tono de portada                  048 fanzine recortado
  escritorio90 automatizar un hábito o avisar de un timo                   056 ordenador de los 90
  isla         algo que crece con el tiempo (ahorro, cartera)              049 isla de bloques

Todo es HTML y SVG animado con GSAP: el fotograma depende solo del tiempo, así que sale igual en cualquier ordenador.
Las cifras y textos son los del guion; la escena no inventa ninguno.
"""
from escenas import ESCENAS, _items, _txt, esc, fromTo, r2, to
from escenas_ui import ICONOS_PASO, _icono, lista_iconos

ANCHO = 920


# ---------------------------------------------------------------------------------------------------------------------
# Utilidades comunes
# ---------------------------------------------------------------------------------------------------------------------
def _alto(c):
    return round(min(960, c.H / c.u - 20))


def _marco(c, fondo, dentro, borde="#35435B", extra=""):
    """La ventana de cada mundo: mismo tamaño y misma entrada, para que convivan con el resto del vídeo."""
    alto = _alto(c)
    html = (f'<div class="col" style="align-items:center;justify-content:center"><div id="{c.pf}mk" class="h" style="position:relative;box-sizing:content-box;width:{c.px(ANCHO)};height:{c.px(alto)};'
            f'overflow:hidden;border-radius:{c.px(40)};border:{c.px(4)} solid {borde};background:{fondo};box-shadow:0 {c.px(24)} {c.px(60)} rgba(0,0,0,.5);{extra}">{dentro}</div></div>')
    c.snd(c.t0 + .05, "whoosh:0", .35)
    return html, [fromTo(f"#{c.pf}mk", {"opacity": 0, "y": 80, "scale": .94}, {"opacity": 1, "y": 0, "scale": 1, "duration": .5, "ease": "power3.out"}, c.t0 + .05)]


def _tiempos(c, lista, primero=.45, separacion=.45):
    """Segundo de entrada de cada elemento: su palabra «cuando» o repartido por la frase, siempre en orden y sin amontonarse."""
    out, previo = [], c.t0 + primero - separacion
    n = len(lista)
    for k, x in enumerate(lista):
        t = max(c.T(x.get("cuando"), .1 + .65 * k / max(n - 1, 1)) - .1, previo + separacion)
        out.append(r2(t))
        previo = t
    return out


def _lista(d, k, err, lo, hi, campos, ayuda):
    """Comprueba una lista de elementos: «campos» = {nombre: longitud máxima}. «cuando» es siempre opcional."""
    for x in _items(d, k, err, lo, hi):
        if (not isinstance(x, dict) or any(not isinstance(x.get(n), str) or not 0 < len(x[n].strip()) <= m for n, m in campos.items())
                or (x.get("cuando") is not None and not isinstance(x["cuando"], str))):
            err(ayuda)
            break


def _abs(c, x, y, w=None, h=None, extra=""):
    s = f"position:absolute;left:{c.px(x)};top:{c.px(y)};"
    if w is not None:
        s += f"width:{c.px(w)};"
    if h is not None:
        s += f"height:{c.px(h)};"
    return s + extra


def _aparece(c, ident, t, dy=30, dur=.4, ease="back.out(1.7)"):
    return fromTo(f"#{ident}", {"opacity": 0, "y": c.n(dy), "scale": .92}, {"opacity": 1, "y": 0, "scale": 1, "duration": dur, "ease": ease}, t)


# ---------------------------------------------------------------------------------------------------------------------
# 1. EXPEDIENTE
# ---------------------------------------------------------------------------------------------------------------------
def v_expediente(d, err):
    _txt(d, "fecha", err, 9)
    _txt(d, "subtitulo", err, 34)
    _lista(d, "pistas", err, 2, 3, {"t": 36}, "cada pista necesita «t» (hasta 36) y «cuando» opcional")
    _txt(d, "sello", err, 22)


def e_expediente(c, d):
    alto = _alto(c)
    lluvia = "".join(f'<i style="{_abs(c, (k * 97) % 960 - 20, (k * 151) % 900 - 200, 3, 70 + k % 4 * 22)}background:rgba(190,210,240,{.10 + (k % 3) * .07});transform:rotate(14deg)"></i>'
                     for k in range(46))
    dentro = f'<div id="{c.pf}ll" data-layout-ignore style="position:absolute;inset:0">{lluvia}</div>'
    dentro += (f'<div style="{_abs(c, 40, 34)}display:flex;align-items:center;gap:{c.px(12)};font-family:PlexW,monospace;font-weight:700;font-size:{c.fs(30)};color:#C9D3E6">'
               f'<i style="width:{c.px(18)};height:{c.px(18)};border-radius:50%;background:#FF4D5E"></i>EXPEDIENTE ABIERTO</div>')
    letras = "".join(f'<span id="{c.pf}f{k}" class="h">{esc(ch)}</span>' for k, ch in enumerate(d["fecha"]))
    dentro += f'<div style="{_abs(c, 0, 96, ANCHO)}text-align:center;font-family:PlexW,monospace;font-weight:700;font-size:{c.fs(150)};color:#F4F7FC">{letras}</div>'
    dentro += (f'<div id="{c.pf}sub" class="h" style="{_abs(c, 40, 288, 840)}text-align:center;font-family:PlexW,monospace;font-weight:700;font-size:{c.fs(34)};color:var(--resalte);'
               f'text-transform:uppercase">{esc(d["subtitulo"])}</div>')
    for k, p in enumerate(d["pistas"]):
        dentro += (f'<div id="{c.pf}p{k}" class="h" style="{_abs(c, 60, 384 + k * 112, 800)}display:flex;align-items:center;gap:{c.px(20)};padding:{c.px(20)} {c.px(26)};'
                   f'background:#E9E1CC;color:#1B1710;border-radius:{c.px(8)};font-weight:700;font-size:{c.fs(36)};box-shadow:0 {c.px(10)} {c.px(24)} rgba(0,0,0,.5)">'
                   f'<span style="font-family:PlexW,monospace;color:#B3202E">{k + 1:02d}</span><span>{esc(p["t"])}</span></div>')
    dentro += (f'<div id="{c.pf}sello" class="h" style="{_abs(c, 130, min(alto - 188, 736), 660)}text-align:center;padding:{c.px(20)};border:{c.px(10)} solid #FF4D5E;border-radius:{c.px(18)};'
               f'color:#FF4D5E;font-family:PlexW,monospace;font-weight:700;font-size:{c.fs(52)};text-transform:uppercase;background:rgba(10,13,22,.82)">{esc(d["sello"])}</div>')
    html, js = _marco(c, "linear-gradient(180deg,#1B2334,#07090F)", dentro)
    for k, ch in enumerate(d["fecha"]):
        t = r2(c.t0 + .35 + .13 * k)
        js.append(f'tl.set("#{c.pf}f{k}",{{opacity:1}},{t});')
        c.snd(t, "tick", .45)
    js.append(fromTo(f"#{c.pf}ll", {"y": 0}, {"y": c.n(190), "duration": .7, "ease": "none", "repeat": int((c.t1 - c.t0) / .7)}, c.t0))
    js.append(_aparece(c, f"{c.pf}sub", r2(c.t0 + .45 + .13 * len(d["fecha"]))))
    ts = _tiempos(c, d["pistas"], 1.4)
    for k, t in enumerate(ts):
        js.append(fromTo(f"#{c.pf}p{k}", {"opacity": 0, "x": c.n(-90), "rotation": -5}, {"opacity": 1, "x": 0, "rotation": (-1) ** k * 1.2, "duration": .42, "ease": "power3.out"}, t))
        c.snd(t, "swipe", .4)
    t = r2(max(c.T(d.get("cuando_sello"), .86), ts[-1] + .5))
    js.append(fromTo(f"#{c.pf}sello", {"opacity": 0, "scale": 2.3, "rotation": -16}, {"opacity": 1, "scale": 1, "rotation": -5, "duration": .32, "ease": "back.out(1.6)"}, t))
    c.snd(t + .2, "impact", .6)
    return html, js


# ---------------------------------------------------------------------------------------------------------------------
# 2. PANEL LED
# ---------------------------------------------------------------------------------------------------------------------
def v_panel_led(d, err):
    _txt(d, "titulo", err, 22)
    _lista(d, "filas", err, 2, 5, {"n": 12, "v": 10, "c": 9}, "cada fila necesita «n» (hasta 12), «v» (hasta 10), «c» (cambio, hasta 9), «sube» (true/false) y «cuando» opcional")
    _txt(d, "cinta", err, 70)


def e_panel_led(c, d):
    alto = _alto(c)
    puntos = f"background-image:radial-gradient(rgba(255,190,60,.13) 1.5px,transparent 2px);background-size:{c.px(14)} {c.px(14)};"
    brillo = f"text-shadow:0 0 {c.px(14)} currentColor;"
    mono = "font-family:PlexW,monospace;font-weight:700;"
    dentro = f'<div data-layout-ignore style="position:absolute;inset:0;{puntos}"></div>'
    dentro += (f'<div style="{_abs(c, 30, 30, 860)}{mono}font-size:{c.fs(52)};color:#FFB83D;{brillo}text-align:center;text-transform:uppercase;padding:{c.px(16)} 0;'
               f'border-bottom:{c.px(4)} solid #5A4415">{esc(d["titulo"])}</div>')
    n = len(d["filas"])
    paso = min(132, (alto - 320) / n)
    for k, f in enumerate(d["filas"]):
        color = "#4DFF9A" if f.get("sube") else "#FF5A6A"
        flecha = "▲" if f.get("sube") else "▼"
        dentro += (f'<div id="{c.pf}r{k}" class="h" style="{_abs(c, 30, 160 + k * paso, 860, paso - 16)}display:flex;align-items:center;justify-content:space-between;padding:0 {c.px(24)};'
                   f'background:#15120B;border:{c.px(3)} solid #3A2E12;border-radius:{c.px(14)};{mono}">'
                   f'<span style="width:{c.px(310)};font-size:{c.fs(42)};color:#FFB83D;{brillo}">{esc(f["n"])}</span>'
                   f'<span style="width:{c.px(240)};text-align:right;font-size:{c.fs(42)};color:#F4F7FC">{esc(f["v"])}</span>'
                   f'<span style="width:{c.px(240)};text-align:right;font-size:{c.fs(40)};color:{color};{brillo}">{flecha} {esc(f["c"])}</span></div>')
    cinta = f'{esc(d["cinta"])} &nbsp;●&nbsp; ' * 3
    dentro += (f'<div style="{_abs(c, 0, alto - 132, ANCHO, 92)}overflow:hidden;background:#1C1608;border-top:{c.px(3)} solid #5A4415;border-bottom:{c.px(3)} solid #5A4415">'
               f'<div id="{c.pf}cin" data-layout-ignore style="position:absolute;left:0;top:{c.px(18)};white-space:nowrap;{mono}font-size:{c.fs(40)};color:#FFB83D;{brillo}">{cinta}</div></div>')
    html, js = _marco(c, "#0A0906", dentro, "#5A4415")
    js.append(fromTo(f"#{c.pf}cin", {"x": c.n(ANCHO * .7)}, {"x": c.n(-1100), "duration": r2(c.t1 - c.t0), "ease": "none"}, c.t0))
    for k, t in enumerate(_tiempos(c, d["filas"])):
        js.append(fromTo(f"#{c.pf}r{k}", {"opacity": 0, "scaleY": .05}, {"opacity": 1, "scaleY": 1, "duration": .3, "ease": "power4.out"}, t))
        js.append(fromTo(f"#{c.pf}r{k}", {"filter": "brightness(2.4)"}, {"filter": "brightness(1)", "duration": .5, "immediateRender": False}, t + .3))
        c.snd(t, "blip:" + str(k), .45)
    return html, js


# ---------------------------------------------------------------------------------------------------------------------
# 3. CARTEL (mito contra realidad)
# ---------------------------------------------------------------------------------------------------------------------
def v_cartel(d, err):
    _txt(d, "numero", err, 7)
    _txt(d, "mito", err, 48)
    _txt(d, "verdad", err, 70)
    if d.get("cuando") is not None and not isinstance(d["cuando"], str):
        err("«cuando» es una palabra de la voz")


def e_cartel(c, d):
    alto = _alto(c)
    t_corte = r2(max(c.T(d.get("cuando"), .48), c.t0 + 1.2))
    tam = 300 if len(d["numero"]) <= 3 else 230 if len(d["numero"]) <= 5 else 175
    forma = lambda x, y, w, h, col, extra="": f'<i data-layout-ignore style="{_abs(c, x, y, w, h)}background:{col};{extra}"></i>'
    dentro = (forma(-80, -80, 250, 250, "#E9B824", "border-radius:50%") + forma(640, 40, 240, 42, "#C8372D") + forma(780, alto - 190, 260, 260, "#2B4C8C", "border-radius:50%")
              + forma(0, 190, ANCHO, 6, "#17130E") + forma(0, alto - 96, ANCHO, 6, "#17130E"))
    dentro += (f'<div id="{c.pf}et1" class="h" style="{_abs(c, 60, 230)}background:#2B4C8C;color:#FFF;padding:{c.px(8)} {c.px(26)};font-weight:700;font-size:{c.fs(40)}">MITO</div>')
    dentro += f'<div id="{c.pf}mito" class="h" style="{_abs(c, 60, 320, 800)}color:#17130E;font-weight:700;font-size:{c.fs(48)};line-height:1.2">{esc(d["mito"])}</div>'
    estilo = f'{_abs(c, 0, 480, ANCHO)}text-align:center;font-weight:700;font-size:{c.fs(tam)};line-height:1;color:#17130E;letter-spacing:-.04em'
    dentro += (f'<div id="{c.pf}n1" class="h" style="{estilo};clip-path:polygon(0 0,100% 0,100% 38%,0 66%)">{esc(d["numero"])}</div>'
               f'<div id="{c.pf}n2" class="h" data-layout-ignore style="{estilo};clip-path:polygon(0 66%,100% 38%,100% 100%,0 100%)">{esc(d["numero"])}</div>')
    dentro += f'<i id="{c.pf}tajo" class="h" data-layout-ignore style="{_abs(c, -60, 480 + tam * .5, 1040, 14)}background:#C8372D;transform-origin:left center"></i>'
    dentro += (f'<div id="{c.pf}real" class="h" style="{_abs(c, 40, 450, 840)}background:#FFF8E7;border:{c.px(8)} solid #17130E;box-shadow:{c.px(18)} {c.px(18)} 0 #C8372D;padding:{c.px(34)}">'
               f'<div style="display:inline-block;background:#C8372D;color:#FFF;padding:{c.px(6)} {c.px(24)};font-weight:700;font-size:{c.fs(40)}">REALIDAD</div>'
               f'<div style="margin-top:{c.px(22)};color:#17130E;font-weight:700;font-size:{c.fs(52)};line-height:1.2">{esc(d["verdad"])}</div></div>')
    html, js = _marco(c, "#F1EADA", dentro, "#17130E")
    js += [_aparece(c, f"{c.pf}et1", c.t0 + .3), _aparece(c, f"{c.pf}mito", c.t0 + .45),
           fromTo(f"#{c.pf}n1", {"opacity": 0, "scale": 2}, {"opacity": 1, "scale": 1, "duration": .35, "ease": "power4.out"}, c.t0 + .75),
           f'tl.set("#{c.pf}n2",{{opacity:1}},{r2(c.t0 + 1.1)});',
           fromTo(f"#{c.pf}tajo", {"opacity": 1, "scaleX": 0, "rotation": -14}, {"opacity": 1, "scaleX": 1, "rotation": -14, "duration": .16, "ease": "power4.in", "immediateRender": False}, t_corte),
           to(f"#{c.pf}n1", {"x": c.n(-70), "y": c.n(-34), "rotation": -5, "opacity": .12, "duration": .5, "ease": "power3.out"}, t_corte + .16),
           to(f"#{c.pf}n2", {"x": c.n(70), "y": c.n(60), "rotation": 7, "opacity": .12, "duration": .5, "ease": "power3.out"}, t_corte + .16),
           to(f"#{c.pf}tajo", {"opacity": 0, "duration": .3}, t_corte + .4),
           _aparece(c, f"{c.pf}real", r2(t_corte + .45), 120)]
    c.snd(c.t0 + .75, "impact", .45)
    c.snd(t_corte, "swipe", .6)
    c.snd(t_corte + .45, "ding:1", .5)
    return html, js


# ---------------------------------------------------------------------------------------------------------------------
# 4. NIVELES (videojuego)
# ---------------------------------------------------------------------------------------------------------------------
def v_niveles(d, err):
    _txt(d, "titulo", err, 22)
    _lista(d, "niveles", err, 3, 4, {"t": 26}, "cada nivel necesita «t» (hasta 26) y «cuando» opcional")
    _txt(d, "meta", err, 16)


def _sprite(c, filas, colores, lado):
    return "".join(f'<rect x="{x * lado}" y="{y * lado}" width="{lado}" height="{lado}" fill="{colores[ch]}"/>'
                   for y, fila in enumerate(filas) for x, ch in enumerate(fila) if ch in colores)


def e_niveles(c, d):
    alto = _alto(c)
    ns = d["niveles"]
    n = len(ns)
    mono = "font-family:PlexW,monospace;font-weight:700;"
    estrellas = "".join(f'<i data-layout-ignore style="{_abs(c, (k * 137) % 900, 110 + (k * 71) % 300, 8, 8)}background:#FFF3B0;opacity:{.35 + (k % 3) * .2}"></i>' for k in range(26))
    sol = f'<i data-layout-ignore style="{_abs(c, 640, 150, 170, 170)}background:#FFB347;border-radius:50%;box-shadow:0 0 {c.px(70)} #FF8A3D"></i>'
    dentro = estrellas + sol
    dentro += (f'<div style="{_abs(c, 24, 20, 872)}display:flex;justify-content:space-between;{mono}font-size:{c.fs(32)};color:#FFE45C;background:#14102E;border:{c.px(4)} solid #FFE45C;'
               f'padding:{c.px(10)} {c.px(22)}"><span>WHALEXTREET</span><span id="{c.pf}mon">● ×00</span></div>')
    dentro += (f'<div id="{c.pf}tit" class="h" style="{_abs(c, 30, 110, 860)}text-align:center;{mono}font-size:{c.fs(62)};color:#FFE45C;text-transform:uppercase;'
               f'text-shadow:{c.px(6)} {c.px(6)} 0 #B8327D">{esc(d["titulo"])}</div>')
    suelo = alto - 40
    salto = (alto - 420) / n
    sitios = []
    for k, x in enumerate(ns):
        izq = 40 if k % 2 == 0 else 340
        y = suelo - 90 - k * salto
        sitios.append((izq, y))
        dentro += (f'<div id="{c.pf}pl{k}" class="h" style="{_abs(c, izq, y, 540, 82)}display:flex;align-items:center;gap:{c.px(16)};padding:0 {c.px(20)};background:#7A4A22;'
                   f'border-top:{c.px(18)} solid #5BD45B;{mono}font-size:{c.fs(30)};color:#FFF"><span style="color:#FFE45C">{k + 1}</span><span>{esc(x["t"])}</span></div>')
    heroe = _sprite(c, ["..RRRR..", ".RRRRRR.", ".SSKSKS.", ".SSSSSS.", "..BBBB..", ".BBBBBB.", "..B..B..", ".KK..KK."],
                    {"R": "#FF5A6A", "S": "#FFD2A6", "K": "#14102E", "B": "#4FB8FF"}, 10)
    pos = lambda k: (c.n(sitios[k][0] + 430), c.n(sitios[k][1] - 84))
    dentro += f'<svg id="{c.pf}hero" class="h" viewBox="0 0 80 80" width="{c.n(80)}" height="{c.n(80)}" style="position:absolute;left:0;top:0;z-index:5">{heroe}</svg>'
    dentro += (f'<div id="{c.pf}meta" class="h" style="{_abs(c, 190, 220, 540)}text-align:center;{mono}font-size:{c.fs(52)};color:#14102E;background:#FFE45C;border:{c.px(8)} solid #FFF;'
               f'padding:{c.px(18)};z-index:6;text-transform:uppercase">★ {esc(d["meta"])}</div>')
    html, js = _marco(c, "linear-gradient(180deg,#241A52 0%,#8A2F7E 60%,#F2766B 100%)", dentro, "#FFE45C")
    js.append(_aparece(c, f"{c.pf}tit", c.t0 + .3, -40))
    ts = _tiempos(c, ns, .8, .7)
    for k, t in enumerate(ts):
        js.append(_aparece(c, f"{c.pf}pl{k}", r2(t - .25), 20, .25))
        x, y = pos(k)
        if k == 0:
            js.append(fromTo(f"#{c.pf}hero", {"opacity": 0, "x": x, "y": y - c.n(180)}, {"opacity": 1, "x": x, "y": y, "duration": .4, "ease": "bounce.out"}, t))
        else:
            ya = pos(k - 1)[1]
            js += [to(f"#{c.pf}hero", {"x": x, "duration": .42, "ease": "none"}, t),
                   to(f"#{c.pf}hero", {"y": min(y, ya) - c.n(90), "duration": .21, "ease": "power2.out"}, t),
                   to(f"#{c.pf}hero", {"y": y, "duration": .21, "ease": "power2.in"}, t + .21)]
        js.append(f'tl.set("#{c.pf}mon",{{textContent:"● ×{(k + 1) * 10:02d}"}},{r2(t + .42)});')
        c.snd(t, "pop:" + str(k % 4), .5)
        c.snd(t + .42, "ding:" + str(k % 3), .4)
    t = r2(max(c.T(d.get("cuando_meta"), .9), ts[-1] + .8))
    js.append(fromTo(f"#{c.pf}meta", {"opacity": 0, "scale": .2}, {"opacity": 1, "scale": 1, "duration": .5, "ease": "back.out(2.4)"}, t))
    c.snd(t, "impact", .5)
    return html, js


# ---------------------------------------------------------------------------------------------------------------------
# 5. CÓMIC POR DÍAS
# ---------------------------------------------------------------------------------------------------------------------
CARAS = {   # color de la cara, ojos y boca (SVG en un cuadro de 100)
    "feliz":    ("#FFD9A0", '<path d="M30 40 Q36 32 42 40 M58 40 Q64 32 70 40"/><path d="M30 60 Q50 82 70 60"/>', 3),
    "normal":   ("#FFD9A0", '<path d="M34 40 h6 M60 40 h6"/><path d="M34 66 h32"/>', 5),
    "nervioso": ("#FFE0B0", '<path d="M34 40 h6 M60 40 h6"/><path d="M32 68 q9 -10 18 0 t18 0"/><path d="M80 26 q10 14 0 18 q-10 -4 0 -18" fill="#6EC6FF" stroke-width="3"/>', 14),
    "panico":   ("#FF9C8F", '<circle cx="36" cy="40" r="8"/><circle cx="64" cy="40" r="8"/><ellipse cx="50" cy="70" rx="12" ry="15" fill="#17130E"/>', 30),
    "calma":    ("#C9F0C4", '<path d="M30 42 q6 6 12 0 M58 42 q6 6 12 0"/><path d="M36 62 Q50 74 64 62"/>', 2),
}


def v_comic_dias(d, err):
    _txt(d, "titulo", err, 28)
    _lista(d, "vinetas", err, 3, 4, {"dia": 10, "t": 34, "cara": 8}, f"cada viñeta necesita «dia» (hasta 10), «t» (hasta 34), «cara» ({', '.join(CARAS)}) y «cuando» opcional")
    for x in d.get("vinetas") or []:
        if isinstance(x, dict) and x.get("cara") not in CARAS:
            err(f"«cara» debe ser una de: {', '.join(CARAS)}")
            break


def e_comic_dias(c, d):
    alto = _alto(c)
    vs = d["vinetas"]
    n = len(vs)
    ph = (alto - 130) / n
    dentro = (f'<div style="{_abs(c, 20, 26, 880)}text-align:center;font-weight:700;font-size:{c.fs(46)};color:#FFF">{esc(d["titulo"])}</div>')
    for k, v in enumerate(vs):
        col, rasgos, nervio = CARAS[v["cara"]]
        lado = ph - 56
        cara = (f'<svg viewBox="0 0 100 100" width="{c.n(min(lado, 130))}" height="{c.n(min(lado, 130))}" fill="none" stroke="#17130E" stroke-width="5" stroke-linecap="round" style="flex:none">'
                f'<circle cx="50" cy="50" r="46" fill="{col}"/>{rasgos}</svg>')
        pts = " ".join(f"{x * 20},{20 + (nervio * .55 if x % 2 else -nervio * .55) * (1 if x % 3 else .45):.1f}" for x in range(43))
        onda = (f'<svg data-layout-ignore viewBox="0 0 840 40" width="{c.n(820)}" height="{c.n(36)}" preserveAspectRatio="none" style="position:absolute;left:{c.px(20)};bottom:{c.px(4)}">'
                f'<polyline points="{pts}" fill="none" stroke="#D63A34" stroke-width="3"/></svg>')
        dentro += (f'<div id="{c.pf}v{k}" class="h" style="{_abs(c, 30, 106 + k * ph, 860, ph - 18)}background:#FBF4E3;border:{c.px(5)} solid #17130E;box-shadow:{c.px(8)} {c.px(8)} 0 rgba(0,0,0,.35)">'
                   f'<div style="display:flex;align-items:center;gap:{c.px(26)};padding:0 {c.px(24)};height:{c.px(ph - 54)};margin-top:{c.px(8)}">{cara}'
                   f'<div style="flex:1;background:#FFF;border:{c.px(4)} solid #17130E;border-radius:{c.px(50)};padding:{c.px(10)} {c.px(26)};color:#17130E;font-weight:700;font-size:{c.fs(34)};line-height:1.15;text-align:center">{esc(v["t"])}</div></div>'
                   f'<span style="position:absolute;left:{c.px(-6)};top:{c.px(-8)};background:#FFD23F;border:{c.px(4)} solid #17130E;color:#17130E;padding:0 {c.px(14)};font-weight:700;font-size:{c.fs(28)}">{esc(v["dia"])}</span>{onda}</div>')
    html, js = _marco(c, "#1F6F66", dentro, "#17130E")
    for k, t in enumerate(_tiempos(c, vs, .4, .7)):
        js.append(fromTo(f"#{c.pf}v{k}", {"opacity": 0, "scale": .6, "rotation": (-1) ** k * 7}, {"opacity": 1, "scale": 1, "rotation": (-1) ** k * .9, "duration": .42, "ease": "back.out(1.8)"}, t))
        if vs[k]["cara"] in ("panico", "nervioso"):
            js.append(fromTo(f"#{c.pf}v{k}", {"x": 0}, {"x": c.n(12), "duration": .06, "yoyo": True, "repeat": 7, "immediateRender": False}, t + .42))
            c.snd(t + .3, "error", .4)
        c.snd(t, "pop:" + str(k % 4), .5)
    return html, js


# ---------------------------------------------------------------------------------------------------------------------
# 6. CUADERNO
# ---------------------------------------------------------------------------------------------------------------------
def v_cuaderno(d, err):
    _txt(d, "titulo", err, 36)
    _lista(d, "lineas", err, 2, 4, {"t": 34}, "cada línea necesita «t» (hasta 34) y «cuando» opcional")
    _txt(d, "sello", err, 12)


def e_cuaderno(c, d):
    alto = _alto(c)
    rejilla = (f"background-color:#FBF9F0;background-image:linear-gradient(rgba(90,110,200,.22) 2px,transparent 2px),linear-gradient(90deg,rgba(90,110,200,.13) 2px,transparent 2px);"
               f"background-size:{c.px(46)} {c.px(46)}")
    mano = "font-family:SerifW,serif;font-style:italic;"
    dentro = f'<i data-layout-ignore style="{_abs(c, 92, 0, 5, alto)}background:#E0525E"></i>'
    dentro += f'<div id="{c.pf}tit" class="h" style="{_abs(c, 124, 50, 760)}{mano}font-size:{c.fs(80)};line-height:1.05;color:#232C8A">{esc(d["titulo"])}</div>'
    for k, x in enumerate(d["lineas"]):
        dentro += (f'<div id="{c.pf}l{k}" class="h" style="{_abs(c, 124, 276 + k * 114, 760)}{mano}font-size:{c.fs(58)};line-height:1.1;color:#232C8A;clip-path:inset(0 100% 0 0)">'
                   f'{k + 1}. {esc(x["t"])}</div>')
    dentro += (f'<div id="{c.pf}sello" class="h" style="{_abs(c, 590, alto - 290, 260, 260)}display:flex;align-items:center;justify-content:center;text-align:center;border-radius:50%;'
               f'border:{c.px(9)} double #D6303F;color:#D6303F;font-weight:700;font-size:{c.fs(40)};text-transform:uppercase;padding:{c.px(14)};box-sizing:border-box">{esc(d["sello"])}</div>')
    html, js = _marco(c, "#FBF9F0", dentro, "#C9C3AE", rejilla)
    js.append(_aparece(c, f"{c.pf}tit", c.t0 + .3))
    ts = _tiempos(c, d["lineas"], .9, .8)
    for k, t in enumerate(ts):
        js.append(fromTo(f"#{c.pf}l{k}", {"opacity": 1, "clipPath": "inset(0 100% 0 0)"}, {"opacity": 1, "clipPath": "inset(0 0% 0 0)", "duration": .7, "ease": "none", "immediateRender": False}, t))
        for j in range(4):
            c.snd(t + j * .17, "tick", .22)
    t = r2(max(c.T(d.get("cuando_sello"), .88), ts[-1] + .8))
    js.append(fromTo(f"#{c.pf}sello", {"opacity": 0, "scale": 2.5, "rotation": 20}, {"opacity": .95, "scale": 1, "rotation": -12, "duration": .3, "ease": "back.out(1.7)"}, t))
    c.snd(t + .2, "impact", .55)
    return html, js


# ---------------------------------------------------------------------------------------------------------------------
# 7. MAPA DE METRO
# ---------------------------------------------------------------------------------------------------------------------
def v_metro(d, err):
    _txt(d, "titulo", err, 30)
    _lista(d, "estaciones", err, 3, 5, {"t": 24}, "cada estación necesita «t» (hasta 24) y «cuando» opcional")


def e_metro(c, d):
    alto = _alto(c)
    es_ = d["estaciones"]
    n = len(es_)
    colores = ["#E0243A", "#F28C28", "#1FA65A", "#2563EB", "#8B3FD1"]
    y0, y1 = 210, alto - 90
    pts = [(150 if k % 2 == 0 else 270, y0 + (y1 - y0) * k / (n - 1)) for k in range(n)]
    calles = "".join(f'<path d="M0 {y} H920" />' for y in range(150, int(alto), 105)) + "".join(f'<path d="M{x} 130 V{alto}" />' for x in range(70, 920, 130))
    svg = f'<g stroke="#DCE3E8" stroke-width="12">{calles}</g>'
    for k in range(n - 1):
        (ax, ay), (bx, by) = pts[k], pts[k + 1]
        svg += f'<path id="{c.pf}t{k}" d="M{ax} {ay} C{ax} {(ay + by) / 2} {bx} {(ay + by) / 2} {bx} {by}" fill="none" stroke="{colores[k]}" stroke-width="22" stroke-linecap="round" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100"/>'
    dentro = f'<svg data-layout-ignore viewBox="0 0 {ANCHO} {alto}" width="{c.n(ANCHO)}" height="{c.n(alto)}" style="position:absolute;left:0;top:0">{svg}</svg>'
    dentro += (f'<div style="{_abs(c, 0, 0, ANCHO)}background:#17213A;color:#FFF;text-align:center;padding:{c.px(30)} 0;font-weight:700;font-size:{c.fs(46)}">{esc(d["titulo"])}</div>')
    for k, x in enumerate(es_):
        px, py = pts[k]
        dentro += f'<i id="{c.pf}e{k}" class="h" style="{_abs(c, px - 30, py - 30, 60, 60)}border-radius:50%;background:#FFF;border:{c.px(11)} solid {colores[k]};box-sizing:border-box"></i>'
        dentro += (f'<div id="{c.pf}n{k}" class="h" style="{_abs(c, 350, py - 44, 530)}background:#FFF;border-left:{c.px(14)} solid {colores[k]};border-radius:{c.px(14)};padding:{c.px(20)} {c.px(22)};'
                   f'color:#17213A;font-weight:700;font-size:{c.fs(36)};box-shadow:0 {c.px(8)} {c.px(20)} rgba(20,30,60,.18)">{esc(x["t"])}</div>')
    html, js = _marco(c, "#EEF2F4", dentro, "#17213A")
    ts = _tiempos(c, es_, .6, .75)
    for k, t in enumerate(ts):
        if k:
            dur = r2(min(.6, t - ts[k - 1]))
            js.append(to(f"#{c.pf}t{k - 1}", {"strokeDashoffset": 0, "duration": dur, "ease": "power1.inOut"}, r2(t - dur)))
        js.append(fromTo(f"#{c.pf}e{k}", {"opacity": 0, "scale": 0}, {"opacity": 1, "scale": 1, "duration": .35, "ease": "back.out(3)"}, t))
        js.append(fromTo(f"#{c.pf}n{k}", {"opacity": 0, "x": c.n(40)}, {"opacity": 1, "x": 0, "duration": .35, "ease": "power3.out"}, t + .08))
        c.snd(t, "ding:" + str(k % 3), .4)
    return html, js


# ---------------------------------------------------------------------------------------------------------------------
# 8. CARTAS BOCA ABAJO
# ---------------------------------------------------------------------------------------------------------------------
def v_cartas(d, err):
    _txt(d, "titulo", err, 30)
    _lista(d, "cartas", err, 3, 3, {"t": 40, "icono": 12}, f"son 3 cartas con «t» (hasta 40), «icono» ({lista_iconos()}) y «cuando» opcional")
    for x in d.get("cartas") or []:
        if isinstance(x, dict) and x.get("icono") not in ICONOS_PASO:
            err(f"«icono» debe ser uno de: {lista_iconos()}")
            break


def e_cartas(c, d):
    alto = _alto(c)
    ch = (alto - 150) / 3
    dentro = f'<div style="{_abs(c, 20, 34, 880)}text-align:center;font-weight:700;font-size:{c.fs(50)};color:#FFE7A8">{esc(d["titulo"])}</div>'
    for k, x in enumerate(d["cartas"]):
        y = 122 + k * ch
        caja = _abs(c, 60, y, 800, ch - 24) + f"border-radius:{c.px(26)};box-sizing:border-box;box-shadow:0 {c.px(14)} {c.px(30)} rgba(0,0,0,.45);"
        dentro += (f'<div id="{c.pf}d{k}" class="h" style="{caja}display:flex;align-items:center;justify-content:center;background:repeating-linear-gradient(45deg,#8E1F2F,#8E1F2F {c.px(18)},#A72A3B {c.px(18)},#A72A3B {c.px(36)});'
                   f'border:{c.px(8)} solid #E8C265"><span style="font-weight:700;font-size:{c.fs(110)};color:#FFE7A8">?</span></div>')
        dentro += (f'<div id="{c.pf}a{k}" class="h" style="{caja}display:flex;align-items:center;gap:{c.px(32)};padding:0 {c.px(36)};background:#FFF4D6;border:{c.px(8)} solid #E8C265;color:#2A1016">'
                   f'<div style="flex:none;color:#A72A3B">{_icono(x["icono"], c.n(120))}</div><div><div style="font-weight:700;font-size:{c.fs(30)};color:#A72A3B">Nº {k + 1}</div>'
                   f'<div style="font-weight:700;font-size:{c.fs(44)};line-height:1.15">{esc(x["t"])}</div></div></div>')
    html, js = _marco(c, "radial-gradient(circle at 50% 30%,#7A1424,#1D0508 75%)", dentro, "#E8C265")
    for k in range(3):
        t0 = r2(c.t0 + .35 + .16 * k)
        js.append(_aparece(c, f"{c.pf}d{k}", t0, 60, .35))
        c.snd(t0, "card", .35)
    for k, t in enumerate(_tiempos(c, d["cartas"], 1.2, .8)):
        js.append(to(f"#{c.pf}d{k}", {"scaleX": 0, "duration": .18, "ease": "power2.in"}, t))
        js.append(f'tl.set("#{c.pf}d{k}",{{opacity:0}},{r2(t + .18)});')
        js.append(fromTo(f"#{c.pf}a{k}", {"opacity": 1, "scaleX": 0}, {"opacity": 1, "scaleX": 1, "duration": .24, "ease": "back.out(1.8)", "immediateRender": False}, t + .18))
        c.snd(t, "whoosh:1", .35)
        c.snd(t + .3, "ding:" + str(k % 3), .45)
    return html, js


# ---------------------------------------------------------------------------------------------------------------------
# 9. RECORTE (portada de fanzine)
# ---------------------------------------------------------------------------------------------------------------------
def v_recorte(d, err):
    _txt(d, "cabecera", err, 20)
    _txt(d, "titular", err, 12)
    _txt(d, "cifra", err, 9)
    _txt(d, "detalle", err, 70)
    _txt(d, "sello", err, 10)


def e_recorte(c, d):
    alto = _alto(c)
    trama = f"background-color:#EDEAE2;background-image:radial-gradient(rgba(0,0,0,.14) 1.5px,transparent 2px);background-size:{c.px(11)} {c.px(11)}"
    dentro = (f'<div style="{_abs(c, 40, 40)}background:#141414;color:#EDEAE2;padding:{c.px(8)} {c.px(26)};font-family:PlexW,monospace;font-weight:700;font-size:{c.fs(36)};text-transform:uppercase;'
              f'transform:rotate(-1.5deg)">{esc(d["cabecera"])}</div>')
    letras = [ch for ch in d["titular"].upper()]
    ancho_l = min(104, 840 / max(len(letras), 1))
    estilos = [("#141414", "#EDEAE2", "InterW"), ("#FFFFFF", "#141414", "SerifW"), ("#E8432E", "#FFFFFF", "InterW"), ("#FFFFFF", "#141414", "PlexW")]
    fila = ""
    for k, ch in enumerate(letras):
        if ch == " ":
            fila += f'<span style="width:{c.px(ancho_l * .4)}"></span>'
            continue
        bg, fg, fam = estilos[(k * 3 + len(letras)) % 4]
        fila += (f'<span id="{c.pf}x{k}" class="h" style="display:flex;align-items:center;justify-content:center;width:{c.px(ancho_l - 6)};height:{c.px(ancho_l * 1.3)};background:{bg};color:{fg};'
                 f'font-family:{fam};font-weight:700;font-size:{c.fs(ancho_l * .95)};box-shadow:{c.px(4)} {c.px(5)} 0 rgba(0,0,0,.28);transform:rotate({((k * 37) % 11) - 5}deg)">{esc(ch)}</span>')
    dentro += f'<div style="{_abs(c, 20, 172, 880)}display:flex;justify-content:center;gap:{c.px(5)}">{fila}</div>'
    tam = 190 if len(d["cifra"]) <= 5 else 140
    dentro += (f'<div id="{c.pf}cif" class="h" style="{_abs(c, 60, 350, 800)}background:#141414;color:#FFFFFF;text-align:center;font-weight:700;font-size:{c.fs(tam)};line-height:1.35;'
               f'box-shadow:{c.px(18)} {c.px(18)} 0 #E8432E">{esc(d["cifra"])}</div>')
    dentro += (f'<div id="{c.pf}det" class="h" style="{_abs(c, 60, 660, 800)}background:#FFFFFF;color:#141414;border:{c.px(5)} solid #141414;padding:{c.px(22)} {c.px(28)};text-align:center;'
               f'font-weight:700;font-size:{c.fs(40)};line-height:1.2">{esc(d["detalle"])}</div>')
    dentro += (f'<div id="{c.pf}sello" class="h" style="{_abs(c, 730, 12, 144, 144)}display:flex;align-items:center;justify-content:center;text-align:center;border-radius:50%;background:#E8432E;'
               f'color:#FFF;font-weight:700;font-size:{c.fs(30)};text-transform:uppercase;z-index:4">{esc(d["sello"])}</div>')
    html, js = _marco(c, "#EDEAE2", dentro, "#141414", trama)
    for k, ch in enumerate(letras):
        if ch != " ":
            t = r2(c.t0 + .3 + .07 * k)
            js.append(fromTo(f"#{c.pf}x{k}", {"opacity": 0, "y": c.n(-70), "scale": 1.6}, {"opacity": 1, "y": 0, "scale": 1, "duration": .22, "ease": "power4.out"}, t))
            c.snd(t, "tick", .35)
    t_cif = r2(max(c.T(d.get("cuando_cifra"), .35), c.t0 + .4 + .07 * len(letras)))
    t_det = r2(max(c.T(d.get("cuando_detalle"), .65), t_cif + .7))
    js += [fromTo(f"#{c.pf}cif", {"opacity": 0, "scale": 1.8, "rotation": 6}, {"opacity": 1, "scale": 1, "rotation": -2, "duration": .3, "ease": "back.out(1.5)"}, t_cif),
           _aparece(c, f"{c.pf}det", t_det),
           fromTo(f"#{c.pf}sello", {"opacity": 0, "scale": 0, "rotation": -90}, {"opacity": 1, "scale": 1, "rotation": 12, "duration": .45, "ease": "back.out(2)"}, r2(t_cif + .35))]
    c.snd(t_cif, "impact", .6)
    c.snd(t_cif + .35, "pop:2", .45)
    c.snd(t_det, "card", .4)
    return html, js


# ---------------------------------------------------------------------------------------------------------------------
# 10. ORDENADOR DE LOS 90
# ---------------------------------------------------------------------------------------------------------------------
def v_escritorio90(d, err):
    _txt(d, "archivo", err, 24)
    _lista(d, "pasos", err, 2, 4, {"t": 30}, "cada paso necesita «t» (hasta 30) y «cuando» opcional")
    _txt(d, "aviso", err, 54)


def e_escritorio90(c, d):
    alto = _alto(c)
    mono = "font-family:PlexW,monospace;font-weight:700;"
    relieve = f"border:{c.px(5)} solid;border-color:#FFFFFF #5A5A5A #5A5A5A #FFFFFF;background:#C6C6C6;"
    barra = lambda texto: (f'<div style="display:flex;justify-content:space-between;background:#10207A;color:#FFF;padding:{c.px(10)} {c.px(18)};{mono}font-size:{c.fs(30)}">'
                           f'<span>{texto}</span><span>✕</span></div>')
    pasos = "".join(f'<div id="{c.pf}p{k}" class="h" style="display:flex;gap:{c.px(16)};align-items:center;padding:{c.px(10)} 0;{mono}font-size:{c.fs(32)};color:#111">'
                    f'<span style="color:#0A7A2F">[✓]</span><span>{esc(x["t"])}</span></div>' for k, x in enumerate(d["pasos"]))
    dentro = (f'<div style="{_abs(c, 40, 70, 840)}{relieve}">{barra(esc(d["archivo"]))}<div style="padding:{c.px(30)}">'
              f'<div style="height:{c.px(56)};border:{c.px(4)} solid;border-color:#5A5A5A #FFF #FFF #5A5A5A;background:#FFF;position:relative">'
              f'<div id="{c.pf}barra" style="position:absolute;left:0;top:0;bottom:0;width:100%;transform-origin:left center;transform:scaleX(0);'
              f'background:repeating-linear-gradient(90deg,#10207A,#10207A {c.px(30)},#FFF {c.px(30)},#FFF {c.px(38)})"></div></div>'
              f'<div style="margin-top:{c.px(24)};min-height:{c.px(300)}">{pasos}</div></div></div>')
    dentro += (f'<div id="{c.pf}av" class="h" style="{_abs(c, 100, alto - 330, 720)}{relieve}box-shadow:{c.px(16)} {c.px(16)} 0 rgba(0,0,0,.45);z-index:5">{barra("¡ATENCIÓN!")}'
               f'<div style="display:flex;gap:{c.px(26)};align-items:center;padding:{c.px(32)}"><span style="flex:none;display:flex;align-items:center;justify-content:center;width:{c.px(96)};height:{c.px(96)};'
               f'border-radius:50%;background:#FFD23F;color:#111;{mono}font-size:{c.fs(64)}">!</span><span style="{mono}font-size:{c.fs(34)};color:#111;line-height:1.25">{esc(d["aviso"])}</span></div></div>')
    html, js = _marco(c, "linear-gradient(180deg,#1E8C8C,#0F5F66)", dentro, "#C6C6C6")
    ts = _tiempos(c, d["pasos"], .8, .65)
    for k, t in enumerate(ts):
        js.append(fromTo(f"#{c.pf}barra", {"scaleX": k / len(ts)}, {"scaleX": (k + 1) / len(ts), "duration": .45, "ease": "steps(6)", "immediateRender": False}, t))
        js.append(f'tl.set("#{c.pf}p{k}",{{opacity:1}},{r2(t + .45)});')
        c.snd(t, "tick", .4)
        c.snd(t + .45, "blip:" + str(k), .45)
    t = r2(max(c.T(d.get("cuando_aviso"), .84), ts[-1] + .9))
    js.append(fromTo(f"#{c.pf}av", {"opacity": 0, "scale": .4}, {"opacity": 1, "scale": 1, "duration": .25, "ease": "steps(4)"}, t))
    c.snd(t, "error", .55)
    return html, js


# ---------------------------------------------------------------------------------------------------------------------
# 11. ISLA DE BLOQUES
# ---------------------------------------------------------------------------------------------------------------------
def v_isla(d, err):
    _txt(d, "titulo", err, 30)
    _lista(d, "etapas", err, 3, 3, {"t": 18}, "son 3 etapas con «t» (hasta 18) y «cuando» opcional")


def e_isla(c, d):
    alto = _alto(c)
    cx, base, a, h = 460, alto - 500, 74, 62            # a = medio ancho del cubo; h = altura del cubo
    def cubo(i, j, k, arriba, izq, der):
        x = cx + (i - j) * a
        y = base + (i + j) * a * .5 - k * h
        return (f'<polygon points="{x},{y} {x + a},{y + a * .5} {x},{y + a} {x - a},{y + a * .5}" fill="{arriba}"/>'
                f'<polygon points="{x - a},{y + a * .5} {x},{y + a} {x},{y + a + h} {x - a},{y + a * .5 + h}" fill="{izq}"/>'
                f'<polygon points="{x + a},{y + a * .5} {x},{y + a} {x},{y + a + h} {x + a},{y + a * .5 + h}" fill="{der}"/>')
    suelo = "".join(cubo(i, j, 0, "#67C23A" if (i + j) % 2 else "#74D047", "#8A5A2B", "#6E4520") for i in range(4) for j in range(4))
    oro = ("#FFE45C", "#E0A800", "#C28F00")
    verde = ("#7CF0B0", "#2FB574", "#23945D")
    madera = ("#2F9E44", "#237A34", "#1B6028")
    grupos = [   # lo que se construye en cada etapa: de abajo arriba y de atrás adelante
        [cubo(1, 2, 1, *oro), cubo(2, 1, 1, *oro)],
        [cubo(0, 0, 1, "#A0713F", "#8A5A2B", "#6E4520"), cubo(0, 0, 2, *madera), cubo(1, 1, 1, *oro), cubo(1, 1, 2, *oro), cubo(2, 2, 1, *verde)],
        [cubo(1, 1, 3, *oro), cubo(1, 1, 4, *verde), cubo(3, 1, 1, *verde), cubo(3, 1, 2, *verde), cubo(1, 3, 1, *oro), cubo(3, 3, 1, *oro)],
    ]
    # orden de pintado correcto: lo de atrás primero, sea de la etapa que sea
    todos = [(g, s) for g, lst in enumerate(grupos) for s in lst]
    def profundidad(s):
        pts = s.split('points="')[1].split('"')[0].split()
        x, y = (float(v) for v in pts[0].split(","))
        return y
    claves = [(1, 2, 1), (2, 1, 1), (0, 0, 1), (0, 0, 2), (1, 1, 1), (1, 1, 2), (2, 2, 1), (1, 1, 3), (1, 1, 4), (3, 1, 1), (3, 1, 2), (1, 3, 1), (3, 3, 1)]
    orden = sorted(range(len(todos)), key=lambda n: (claves[n][0] + claves[n][1], claves[n][2]))
    bloques = "".join(f'<g id="{c.pf}b{n}" class="h">{todos[n][1]}</g>' for n in orden)
    nubes = "".join(f'<i data-layout-ignore style="{_abs(c, x, y, w, 56)}background:#FFF;border-radius:{c.px(40)};opacity:.9"></i>' for x, y, w in ((60, 190, 190), (680, 150, 170), (720, 330, 130)))
    dentro = nubes
    dentro += f'<svg data-layout-ignore viewBox="0 0 {ANCHO} {alto}" width="{c.n(ANCHO)}" height="{c.n(alto)}" style="position:absolute;left:0;top:0">{suelo}{bloques}</svg>'
    for k, x in enumerate(d["etapas"]):
        dentro += (f'<div id="{c.pf}et{k}" class="h" style="{_abs(c, 24 + k * 298, alto - 112, 276, 84)}display:flex;align-items:center;justify-content:center;text-align:center;background:#FFF;color:#12324A;'
                   f'border-radius:{c.px(42)};border:{c.px(5)} solid #1F8A4C;font-weight:700;font-size:{c.fs(30)};box-sizing:border-box">{esc(x["t"])}</div>')
    dentro += (f'<div style="{_abs(c, 40, 34, 840)}text-align:center;font-weight:700;font-size:{c.fs(48)};color:#FFF;background:#1F8A4C;border-radius:{c.px(50)};padding:{c.px(16)} 0">{esc(d["titulo"])}</div>')
    html, js = _marco(c, "linear-gradient(180deg,#3E8FD9,#BFE6FF)", dentro, "#FFFFFF")
    ts = _tiempos(c, d["etapas"], .8, 1.0)
    n = 0
    for g, t in enumerate(ts):
        js.append(_aparece(c, f"{c.pf}et{g}", t))
        for j in range(len(grupos[g])):
            tj = r2(t + .12 * j)
            js.append(fromTo(f"#{c.pf}b{n}", {"opacity": 0, "y": c.n(-160)}, {"opacity": 1, "y": 0, "duration": .38, "ease": "bounce.out"}, tj))
            c.snd(tj + .2, "pop:" + str(n % 4), .35)
            n += 1
        c.snd(t, "ding:" + str(g), .4)
    return html, js


NOMBRES = ("expediente", "panel_led", "cartel", "niveles", "comic_dias", "cuaderno", "metro", "cartas", "recorte", "escritorio90", "isla")
ESCENAS.update({n: (globals()["e_" + n], globals()["v_" + n]) for n in NOMBRES})
