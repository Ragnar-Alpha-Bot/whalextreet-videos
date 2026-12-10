"""Escena «ambiente»: 100 aspectos distintos para contar 2-4 ideas, y que dos vídeos seguidos no se parezcan.

Cada aspecto combina un fondo animado, un tipo de tarjeta, unos colores, una letra y una forma de entrar. Los nombres y las ambientaciones salen
del catálogo de estilos de LumReels (github.com/lumtekvn/lumreels, MIT, © 2026 Lumtek), que solo trae descripciones escritas: el dibujo es propio
y más sencillo que el de sus ejemplos.

Estructura:
  {"tipo": "ambiente", "estilo": "auto" | "004", "grupo": "noticia|alerta|ahorro|plan|educativo" (solo con «auto»),
   "titulo": "máx. 34", "cifra": "máx. 9, opcional", "puntos": [{"t": "máx. 32", "cuando": "palabra"}]}     (2 a 4 puntos; 3 si hay cifra)

Con «auto» el aspecto sale del título y la voz: el mismo guion da siempre el mismo vídeo, y guiones distintos dan aspectos distintos.
"""
import zlib

from escenas import ESCENAS, _txt, esc, fromTo, r2
from escenas_estilos import ANCHO, _abs, _alto, _aparece, _lista, _marco, _tiempos
from mundos_catalogo import CATALOGO, GRUPOS


def _azar(semilla, n, tope):
    """Número «al azar» pero siempre el mismo para la misma semilla: el render tiene que repetirse igual."""
    return zlib.crc32(f"{semilla}-{n}".encode()) % max(int(tope), 1)


# ---------------------------------------------------------------------------------------------------------------------
# FONDOS: cada uno devuelve (dibujo SVG, tipo de movimiento). Todo en un lienzo de 920 × alto.
# ---------------------------------------------------------------------------------------------------------------------
def _estrellas(a, h, s):
    return "".join(f'<circle cx="{_azar(s, i, 920)}" cy="{_azar(s, i + 100, h)}" r="{2 + i % 4}" fill="{a if i % 5 == 0 else "#FFFFFF"}" opacity="{.35 + (i % 4) * .16}"/>' for i in range(90)), "late"


def _lluvia(a, h, s):
    return "".join(f'<path d="M{_azar(s, i, 1000)} {_azar(s, i + 99, h + 200) - 200} l-18 {60 + i % 4 * 20}" stroke="{a}" stroke-width="3" opacity="{.18 + (i % 4) * .1}"/>' for i in range(70)), "cae"


def _nieve(a, h, s):
    return "".join(f'<circle cx="{_azar(s, i, 920)}" cy="{_azar(s, i + 99, h + 200) - 200}" r="{4 + i % 6}" fill="{a}" opacity="{.3 + (i % 3) * .2}"/>' for i in range(70)), "cae"


def _burbujas(a, h, s):
    return "".join(f'<circle cx="{_azar(s, i, 920)}" cy="{_azar(s, i + 99, h)}" r="{14 + _azar(s, i + 7, 60)}" fill="{a}" fill-opacity=".10" stroke="{a}" stroke-width="3" opacity="{.4 + (i % 3) * .15}"/>' for i in range(26)), "sube"


def _rayos(a, h, s):
    cy = h * .72
    import math
    out = ""
    for i in range(0, 24, 2):
        x1, y1 = 460 + 1500 * math.cos(i * math.pi / 12), cy + 1500 * math.sin(i * math.pi / 12)
        x2, y2 = 460 + 1500 * math.cos((i + 1) * math.pi / 12), cy + 1500 * math.sin((i + 1) * math.pi / 12)
        out += f'<path d="M460 {cy} L{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f} Z" fill="{a}" opacity=".16"/>'
    return out + f'<circle cx="460" cy="{cy}" r="120" fill="{a}" opacity=".55"/>', "gira"


def _olas(a, h, s):
    out = ""
    for i in range(6):
        y = h * .52 + i * h * .09
        d = f"M-200 {y} " + " ".join(f"q70 {-46 + i * 3} 140 0 t140 0" for _ in range(5))
        out += f'<path d="{d} V{h + 50} H-200 Z" fill="{a}" opacity="{.12 + i * .05:.2f}"/>'
    return out, "pasa"


def _colinas(a, h, s):
    return (f'<circle cx="720" cy="{h * .56}" r="80" fill="{a}" opacity=".75"/>'
            f'<path d="M-40 {h * .78} Q200 {h * .55} 470 {h * .76} T960 {h * .70} V{h} H-40 Z" fill="{a}" opacity=".35"/>'
            f'<path d="M-40 {h * .88} Q260 {h * .72} 560 {h * .90} T960 {h * .84} V{h} H-40 Z" fill="{a}" opacity=".6"/>'), "late"


def _montanas(a, h, s):
    out = ""
    for capa, op in enumerate((.22, .38, .6)):
        base = h * (.78 + capa * .08)
        pts = " ".join(f"{x},{base - _azar(s, capa * 20 + x // 115, 260 - capa * 60)}" for x in range(-20, 1000, 115))
        out += f'<polygon points="-20,{h} {pts} 960,{h}" fill="{a}" opacity="{op}"/>'
    return out, "late"


def _ciudad(a, h, s):
    out, x = "", -10
    i = 0
    while x < 930:
        w, alt = 60 + _azar(s, i, 70), 150 + _azar(s, i + 50, 300)
        out += f'<rect x="{x}" y="{h - alt}" width="{w}" height="{alt}" fill="#000000" opacity=".45"/>'
        for j in range(int(alt // 44)):
            for k in range(int(w // 26)):
                if _azar(s, i * 97 + j * 13 + k, 3) == 0:
                    out += f'<rect x="{x + 9 + k * 26}" y="{h - alt + 14 + j * 44}" width="10" height="18" fill="{a}" opacity=".85"/>'
        x += w + 8
        i += 1
    return out, "late"


def _papel(a, h, s):
    return ("".join(f'<path d="M0 {y} H920" stroke="{a}" stroke-width="2" opacity=".28"/>' for y in range(46, int(h), 46))
            + "".join(f'<path d="M{x} 0 V{h}" stroke="{a}" stroke-width="2" opacity=".16"/>' for x in range(46, 920, 46))), None


def _renglones(a, h, s):
    return ("".join(f'<path d="M0 {y} H920" stroke="{a}" stroke-width="3" opacity=".3"/>' for y in range(60, int(h), 54))
            + f'<path d="M74 0 V{h}" stroke="#E0525E" stroke-width="5" opacity=".75"/>' + "".join(f'<circle cx="34" cy="{y}" r="13" fill="#00000033"/>' for y in range(70, int(h), 150))), None


def _trama(a, h, s):
    return "".join(f'<circle cx="{x + (y // 34 % 2) * 17}" cy="{y}" r="{2 + 7 * y / h:.1f}" fill="{a}" opacity=".32"/>' for y in range(0, int(h), 34) for x in range(0, 940, 34)), None


def _diagonales(a, h, s):
    return "".join(f'<path d="M{x} -60 L{x - h - 120} {h + 60}" stroke="{a}" stroke-width="34" opacity=".14"/>' for x in range(0, 920 + int(h) + 200, 100)), "pasa"


def _damero(a, h, s):
    return "".join(f'<rect x="{x * 92}" y="{y * 92}" width="92" height="92" fill="{a}" opacity=".17"/>' for y in range(int(h // 92) + 1) for x in range(10) if (x + y) % 2 == 0), None


def _mosaico(a, h, s):
    return "".join(f'<rect x="{x * 46 + 3}" y="{y * 46 + 3}" width="40" height="40" rx="5" fill="{a}" opacity="{(_azar(s, y * 31 + x, 40) + 4) / 100:.2f}"/>' for y in range(int(h // 46) + 1) for x in range(20)), "late"


def _anillos(a, h, s):
    return "".join(f'<circle cx="460" cy="{h * .55}" r="{60 + i * 62}" fill="none" stroke="{a}" stroke-width="{4 + i % 3 * 5}" stroke-dasharray="{"" if i % 2 else "34 22"}" opacity="{.5 - i * .038:.2f}"/>' for i in range(11)), "gira"


def _confeti(a, h, s):
    cols = (a, "#FFD23F", "#FF6B6B", "#6EE7A8", "#8FB8FF")
    return "".join(f'<rect x="{_azar(s, i, 920)}" y="{_azar(s, i + 99, h + 200) - 200}" width="{10 + i % 3 * 6}" height="22" rx="4" fill="{cols[i % 5]}" opacity=".75" transform="rotate({_azar(s, i + 5, 180)} {_azar(s, i, 920)} {_azar(s, i + 99, h + 200) - 200})"/>' for i in range(60)), "cae"


def _neon(a, h, s):
    y0 = h * .58
    return ("".join(f'<path d="M460 {y0} L{x} {h}" stroke="{a}" stroke-width="3" opacity=".6"/>' for x in range(-700, 1700, 150))
            + "".join(f'<path d="M0 {y0 + (i * i) * 7.5} H920" stroke="{a}" stroke-width="3" opacity=".6"/>' for i in range(8))
            + f'<circle cx="460" cy="{y0 - 60}" r="115" fill="{a}" opacity=".3"/>'), "late"


def _circuito(a, h, s):
    out = ""
    for i in range(22):
        x, y = _azar(s, i, 880) // 40 * 40 + 20, _azar(s, i + 60, h - 40) // 40 * 40 + 20
        dx, dy = (80 + i % 3 * 60) * (-1) ** i, (60 + i % 4 * 40) * (-1) ** (i // 2)
        out += f'<path d="M{x} {y} h{dx} v{dy}" fill="none" stroke="{a}" stroke-width="4" opacity=".4"/><circle cx="{x}" cy="{y}" r="8" fill="{a}" opacity=".7"/><circle cx="{x + dx}" cy="{y + dy}" r="6" fill="{a}" opacity=".7"/>'
    return out, "late"


def _manchas(a, h, s):
    cols = (a, "#FFFFFF", a)
    return "".join(f'<ellipse cx="{_azar(s, i, 920)}" cy="{_azar(s, i + 40, h)}" rx="{90 + _azar(s, i + 3, 150)}" ry="{70 + _azar(s, i + 9, 130)}" fill="{cols[i % 3]}" opacity=".14"/>' for i in range(11)), "late"


def _cortinas(a, h, s):
    pliegues = "".join(f'<path d="M{x} 0 q26 {h / 2} 0 {h} h34 q-26 {-h / 2} 0 {-h} Z" fill="{a}" opacity="{.55 if x % 68 == 0 else .3}"/>' for x in list(range(0, 150, 34)) + list(range(750, 920, 34)))
    return pliegues + f'<ellipse cx="460" cy="{h * .6}" rx="330" ry="420" fill="#FFFFFF" opacity=".08"/>', "late"


def _tablas(a, h, s):
    return ("".join(f'<path d="M0 {y} H920" stroke="#000000" stroke-width="5" opacity=".28"/>' for y in range(0, int(h), 130))
            + "".join(f'<path d="M{_azar(s, i, 700)} {20 + i * 31} q90 {(-1) ** i * 16} 230 0" fill="none" stroke="{a}" stroke-width="3" opacity=".35"/>' for i in range(int(h // 31)))), None


def _ladrillos(a, h, s):
    return "".join(f'<rect x="{x * 124 - (y % 2) * 62}" y="{y * 58}" width="116" height="50" rx="4" fill="{a}" opacity="{(_azar(s, y * 17 + x, 14) + 10) / 100:.2f}"/>' for y in range(int(h // 58) + 1) for x in range(9)), None


def _velas(a, h, s):
    out, y = "", h * .82
    for i in range(18):
        sube = _azar(s, i, 5) < 3
        alto = 24 + _azar(s, i + 31, 80)
        top = y - alto if sube else y
        col = a if sube else "#FF5A6A"
        x = 20 + i * 50
        out += f'<path d="M{x + 14} {top - 24} V{top + alto + 24}" stroke="{col}" stroke-width="4" opacity=".55"/><rect x="{x}" y="{top}" width="28" height="{alto}" fill="{col}" opacity=".55"/>'
        y = max(h * .45, min(h * .93, y - alto * .55 if sube else y + alto * .55))
    return out, "late"


def _hilos(a, h, s):
    import math
    cx, cy, r = 460, h * .55, 390
    p = lambda i: (cx + r * math.cos(i * math.pi / 36), cy + r * math.sin(i * math.pi / 36))
    return "".join(f'<path d="M{p(i)[0]:.0f} {p(i)[1]:.0f} L{p(i * 3 % 72)[0]:.0f} {p(i * 3 % 72)[1]:.0f}" stroke="{a}" stroke-width="2" opacity=".45"/>' for i in range(72)), "gira"


def _calles(a, h, s):
    out = "".join(f'<path d="M0 {y} H920" stroke="{a}" stroke-width="14" opacity=".18"/>' for y in range(90, int(h), 150))
    out += "".join(f'<path d="M{x} 0 V{h}" stroke="{a}" stroke-width="14" opacity=".18"/>' for x in range(70, 920, 170))
    return out + f'<path d="M40 {h - 80} H410 V{h * .55} H760 V{h * .3} H960" fill="none" stroke="{a}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round" opacity=".75"/>', None


def _marmol(a, h, s):
    out = ""
    for i in range(14):
        y = _azar(s, i, h)
        out += f'<path d="M-40 {y} C{200 + _azar(s, i + 1, 150)} {y - 160} {500 + _azar(s, i + 2, 150)} {y + 190} 960 {y - 30}" fill="none" stroke="{a if i % 3 else "#FFFFFF"}" stroke-width="{3 + _azar(s, i + 4, 26)}" opacity=".3"/>'
    return out, "pasa"


def _hojas(a, h, s):
    return "".join(f'<path transform="translate({_azar(s, i, 920)} {_azar(s, i + 70, h)}) rotate({_azar(s, i + 3, 360)}) scale({.7 + _azar(s, i + 8, 10) / 10})" d="M0 0 C26 -34 66 -22 80 0 C66 22 26 34 0 0 Z" fill="{a}" opacity=".3"/>' for i in range(34)), "late"


def _escaner(a, h, s):
    pts = "".join(f'<circle cx="{x + _azar(s, x * 7 + y, 14)}" cy="{y + _azar(s, y * 5 + x, 14)}" r="3" fill="{a}" opacity="{(_azar(s, x + y * 3, 60) + 15) / 100:.2f}"/>' for y in range(0, int(h), 30) for x in range(0, 920, 30))
    return pts, "late"


FONDOS = {"estrellas": _estrellas, "lluvia": _lluvia, "nieve": _nieve, "burbujas": _burbujas, "rayos": _rayos, "olas": _olas, "colinas": _colinas,
          "montanas": _montanas, "ciudad": _ciudad, "papel": _papel, "renglones": _renglones, "trama": _trama, "diagonales": _diagonales,
          "damero": _damero, "mosaico": _mosaico, "anillos": _anillos, "confeti": _confeti, "neon": _neon, "circuito": _circuito, "manchas": _manchas,
          "cortinas": _cortinas, "tablas": _tablas, "ladrillos": _ladrillos, "velas": _velas, "hilos": _hilos, "calles": _calles, "marmol": _marmol,
          "hojas": _hojas, "escaner": _escaner}


# ---------------------------------------------------------------------------------------------------------------------
# TARJETAS: estilo CSS según (color de tarjeta, color de acento)
# ---------------------------------------------------------------------------------------------------------------------
def _tarjeta(c, tipo, fondo, acento):
    p = c.px
    return {
        "papel": f"background:{fondo};border-radius:{p(6)};box-shadow:0 {p(12)} {p(24)} rgba(0,0,0,.32);border-top:{p(14)} solid {acento}",
        "neon": f"background:{fondo};border:{p(5)} solid {acento};border-radius:{p(22)};box-shadow:0 0 {p(30)} {acento},inset 0 0 {p(18)} rgba(255,255,255,.08)",
        "cristal": f"background:{fondo};border:{p(3)} solid rgba(255,255,255,.75);border-radius:{p(34)};box-shadow:0 {p(18)} {p(36)} rgba(0,0,0,.3),inset 0 {p(3)} 0 rgba(255,255,255,.6)",
        "comic": f"background:{fondo};border:{p(6)} solid #14110C;border-radius:{p(8)};box-shadow:{p(12)} {p(12)} 0 {acento}",
        "pixel": f"background:{fondo};border:{p(8)} solid {acento};border-radius:0;box-shadow:{p(10)} {p(10)} 0 rgba(0,0,0,.5)",
        "sello": f"background:{fondo};border:{p(6)} dashed {acento};border-radius:{p(14)};box-shadow:0 {p(10)} {p(20)} rgba(0,0,0,.25)",
        "marco": f"background:{fondo};border:{p(12)} double {acento};border-radius:{p(4)};box-shadow:0 {p(14)} {p(30)} rgba(0,0,0,.35)",
        "pastilla": f"background:{fondo};border-radius:{p(90)};border:{p(5)} solid {acento};box-shadow:0 {p(12)} {p(24)} rgba(0,0,0,.25)",
        "banda": f"background:{fondo};border-left:{p(22)} solid {acento};border-radius:{p(6)};box-shadow:0 {p(10)} {p(24)} rgba(0,0,0,.28)",
        "relieve": f"background:{fondo};border:{p(7)} solid;border-color:rgba(255,255,255,.85) rgba(0,0,0,.5) rgba(0,0,0,.5) rgba(255,255,255,.85)",
        "arco": f"background:{fondo};border-radius:{p(70)} {p(14)} {p(70)} {p(14)};border:{p(5)} solid {acento};box-shadow:0 {p(12)} {p(26)} rgba(0,0,0,.3)",
        "recorte": f"background:{fondo};clip-path:polygon(1% 8%,18% 0,41% 6%,63% 1%,84% 7%,100% 2%,98% 93%,79% 100%,55% 94%,34% 99%,12% 93%,0 98%)",
    }[tipo]


ENTRADAS = {   # (estado de partida, segundos, curva)
    "desliza": (lambda c, k: {"x": c.n(-130 if k % 2 == 0 else 130)}, .42, "power3.out"),
    "cae": (lambda c, k: {"y": c.n(-150)}, .55, "bounce.out"),
    "gira": (lambda c, k: {"rotation": -14 if k % 2 == 0 else 14, "scale": .4}, .5, "back.out(1.7)"),
    "golpe": (lambda c, k: {"scale": 1.9}, .28, "power4.out"),
    "voltea": (lambda c, k: {"scaleX": 0}, .38, "back.out(1.9)"),
    "brota": (lambda c, k: {"y": c.n(90), "scale": .6}, .5, "back.out(2.2)"),
}
LETRAS = {"palo": "font-family:InterW,sans-serif;font-weight:700", "serif": "font-family:SerifW,serif;font-style:italic;font-weight:400",
          "mono": "font-family:PlexW,monospace;font-weight:700"}


def elegir(d):
    """Qué aspecto usa la escena: el pedido, o uno del grupo elegido según el texto."""
    pedido = str(d.get("estilo") or "auto")
    if pedido != "auto":
        return pedido
    lista = GRUPOS.get(d.get("grupo")) or sorted(CATALOGO)
    return lista[zlib.crc32((str(d.get("titulo")) + str(d.get("voz"))).encode("utf-8")) % len(lista)]


def v_ambiente(d, err):
    _txt(d, "titulo", err, 34)
    _txt(d, "cifra", err, 9, req=False)
    _lista(d, "puntos", err, 2, 3 if d.get("cifra") else 4, {"t": 32}, "cada punto necesita «t» (hasta 32) y «cuando» opcional")
    est = str(d.get("estilo") or "auto")
    if est != "auto" and est not in CATALOGO:
        err(f"«estilo» debe ser «auto» o un número del catálogo (caja/mundos_catalogo.py); «{est}» no existe")
    if d.get("grupo") is not None and d["grupo"] not in GRUPOS:
        err(f"«grupo» debe ser uno de: {', '.join(GRUPOS)}")


def e_ambiente(c, d):
    ide = elegir(d)
    _nombre, fondo, tarjeta, letra, entrada, (f1, f2, caja, tinta, acento) = CATALOGO[ide]
    alto = _alto(c)
    dibujo, movimiento = FONDOS[fondo](acento, alto, ide)
    dentro = (f'<div data-layout-ignore style="position:absolute;inset:0;overflow:hidden"><svg id="{c.pf}bg" viewBox="0 0 {ANCHO} {alto}" width="{c.n(ANCHO)}" height="{c.n(alto)}" '
              f'style="position:absolute;left:0;top:0;overflow:visible;transform-origin:50% 55%">{dibujo}</svg></div>')
    base = _tarjeta(c, tarjeta, caja, acento)
    fuente = LETRAS[letra]
    serif = 1.22 if letra == "serif" else 1.0
    mono = .88 if letra == "mono" else 1.0
    escala = serif * mono
    largo = len(d["titulo"])
    tam_t = (60 if largo <= 18 else 50) * escala
    dentro += (f'<div id="{c.pf}tit" class="h" style="{_abs(c, 50, 42, 820, 168)}{base};box-sizing:border-box;display:flex;align-items:center;justify-content:center;text-align:center;'
               f'padding:0 {c.px(34)};color:{tinta};{fuente};font-size:{c.fs(tam_t)};line-height:1.08">{esc(d["titulo"])}</div>')
    n = len(d["puntos"])
    y = 262
    if d.get("cifra"):
        tam_c = (140 if len(d["cifra"]) <= 5 else 108) * (1.1 if letra == "serif" else 1)
        dentro += (f'<div id="{c.pf}cif" class="h" style="{_abs(c, 150, 246, 620, 192)}{base};box-sizing:border-box;display:flex;align-items:center;justify-content:center;'
                   f'color:{tinta};{fuente};font-size:{c.fs(tam_c)};line-height:1">{esc(d["cifra"])}</div>')
        y = 482
    paso = min(176, (alto - y - 24) / n)
    for k, x in enumerate(d["puntos"]):
        dentro += (f'<div id="{c.pf}p{k}" class="h" style="{_abs(c, 60 + (k % 2) * 24, y + k * paso, 776, paso - 28)}{base};box-sizing:border-box;display:flex;align-items:center;gap:{c.px(24)};'
                   f'padding:0 {c.px(38)};color:{tinta};{fuente};font-size:{c.fs(40 * escala)};line-height:1.12">'
                   f'<span style="flex:none;display:flex;align-items:center;justify-content:center;width:{c.px(64)};height:{c.px(64)};border-radius:50%;border:{c.px(5)} solid {tinta};'
                   f'box-sizing:border-box;font-family:PlexW,monospace;font-weight:700;font-style:normal;font-size:{c.fs(30)}">{k + 1}</span><span>{esc(x["t"])}</span></div>')
    html, js = _marco(c, f"linear-gradient(175deg,{f1},{f2})", dentro, acento)
    dur = c.t1 - c.t0
    bg = f"#{c.pf}bg"
    if movimiento == "cae":
        js.append(fromTo(bg, {"y": c.n(-90)}, {"y": c.n(110), "duration": 1.4, "ease": "none", "repeat": int(dur / 1.4)}, c.t0))
    elif movimiento == "sube":
        js.append(fromTo(bg, {"y": c.n(70)}, {"y": c.n(-90), "duration": r2(dur), "ease": "none"}, c.t0))
    elif movimiento == "gira":
        js.append(fromTo(bg, {"rotation": 0}, {"rotation": 24, "duration": r2(dur), "ease": "none"}, c.t0))
    elif movimiento == "pasa":
        js.append(fromTo(bg, {"x": 0}, {"x": c.n(120), "duration": r2(dur), "ease": "sine.inOut"}, c.t0))
    elif movimiento == "late":
        js.append(fromTo(bg, {"scale": 1}, {"scale": 1.08, "duration": r2(dur), "ease": "sine.inOut"}, c.t0))
    desde, seg, curva = ENTRADAS[entrada]
    llegada = {"opacity": 1, "x": 0, "y": 0, "scale": 1, "scaleX": 1, "rotation": 0}
    js.append(_aparece(c, f"{c.pf}tit", r2(c.t0 + .3), -40))
    primero = .9
    if d.get("cifra"):
        t = r2(max(c.T(d.get("cuando_cifra"), .12), c.t0 + .75))
        js.append(fromTo(f"#{c.pf}cif", {"opacity": 0, "scale": 2}, {"opacity": 1, "scale": 1, "duration": .32, "ease": "back.out(1.6)"}, t))
        c.snd(t, "impact", .5)
    for k, t in enumerate(_tiempos(c, d["puntos"], primero, .55)):
        ini = dict(llegada, opacity=0, **desde(c, k))
        fin = {key: llegada[key] for key in ini}
        fin.update(duration=seg, ease=curva)
        js.append(fromTo(f"#{c.pf}p{k}", ini, fin, t))
        c.snd(t, "pop:" + str(k % 4), .45)
    return html, js


ESCENAS.update({"ambiente": (e_ambiente, v_ambiente)})
