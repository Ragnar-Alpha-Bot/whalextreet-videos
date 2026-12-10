"""Dos formatos para contar una historia, con la paleta de la marca:

  · «chat_historia»       conversación de mensajería a pantalla grande con una persona (p. ej. «Mamá»): sus mensajes a la izquierda, con «escribiendo…»,
                          y las respuestas a la derecha. Para preguntas que haría cualquiera.
  · «contador_compuesto»  una cifra grande que sube año a año mientras se dibujan dos curvas: lo que pones tú y el total con intereses.
                          Las cifras las CALCULA el código (aportación mensual e interés anual supuesto) y la escena dice siempre que es un supuesto.

Estructura:
  {"tipo": "chat_historia", "contacto": "Mamá", "mensajes": [{"de": "ella"|"yo", "t": "máx. 60", "cuando": "palabra"}]}          (2 a 5 mensajes)
  {"tipo": "contador_compuesto", "titulo": "máx. 30", "mensual": 100, "interes": 7, "anios": 20,
   "hitos": [{"anio": 10, "cuando": "diez"}, {"anio": 20, "cuando": "veinte"}]}
"""
import json

from escenas import ESCENAS, _items, _num, _txt, es, esc, fromTo, r2


# ---------------------------------------------------------------------------------------------------------------------
# CHAT
# ---------------------------------------------------------------------------------------------------------------------
def v_chat_historia(d, err):
    _txt(d, "contacto", err, 14)
    for x in _items(d, "mensajes", err, 2, 5):
        if (not isinstance(x, dict) or x.get("de") not in ("ella", "yo") or not isinstance(x.get("t"), str) or not 0 < len(x["t"].strip()) <= 60
                or (x.get("cuando") is not None and not isinstance(x["cuando"], str))):
            err("cada mensaje necesita «de» (ella o yo), «t» (hasta 60 caracteres) y «cuando» opcional")
            break


def e_chat_historia(c, d):
    ms = d["mensajes"]
    n = len(ms)
    alto = min(960, c.H / c.u - 20)
    nombre = d["contacto"]
    filas = ""
    for k, m in enumerate(ms):
        yo = m["de"] == "yo"
        fondo, lado, cola = ("var(--acc)", "flex-end", "border-bottom-right-radius") if yo else ("#F4F7FC", "flex-start", "border-bottom-left-radius")
        puntos = ""
        if not yo:                # los puntos van ENCIMA del hueco del mensaje: si ocuparan sitio propio, el chat se saldría de la ventana
            puntos = (f'<div id="{c.pf}p{k}" class="h" style="position:absolute;left:0;top:0;display:flex;gap:{c.px(12)};padding:{c.px(24)} {c.px(30)};border-radius:{c.px(38)};background:#F4F7FC">'
                      + "".join(f'<i id="{c.pf}pd{k}_{j}" style="width:{c.px(18)};height:{c.px(18)};border-radius:50%;background:#6B7690"></i>' for j in range(3)) + '</div>')
        filas += (f'<div style="position:relative;display:flex;justify-content:{lado}">{puntos}'
                  f'<div id="{c.pf}b{k}" class="h" style="max-width:82%;background:{fondo};color:#0B1020;border-radius:{c.px(38)};{cola}:{c.px(8)};'
                  f'padding:{c.px(24)} {c.px(32)};font-weight:700;font-size:{c.fs(44)};line-height:1.22;box-shadow:0 {c.px(12)} {c.px(28)} rgba(0,0,0,.35)">{esc(m["t"])}</div></div>')
    cabecera = (f'<div style="display:flex;align-items:center;gap:{c.px(22)};padding:{c.px(22)} {c.px(30)};background:#1B263B;border-bottom:{c.px(3)} solid var(--acc)">'
                f'<div style="flex:none;display:flex;align-items:center;justify-content:center;width:{c.px(96)};height:{c.px(96)};border-radius:50%;background:var(--resalte);'
                f'color:#0B1020;font-weight:700;font-size:{c.fs(52)}">{esc(nombre[0].upper())}</div>'
                f'<div><div style="font-weight:700;font-size:{c.fs(44)};line-height:1.1">{esc(nombre)}</div>'
                f'<div style="font-weight:600;font-size:{c.fs(30)};color:var(--up)">en línea</div></div></div>')
    html = (f'<div class="col" style="align-items:center;justify-content:center"><div id="{c.pf}win" class="h" style="width:{c.px(920)};height:{c.px(alto)};display:flex;flex-direction:column;'
            f'background:#121A2B;border:{c.px(3)} solid #35435B;border-radius:{c.px(44)};overflow:hidden;box-shadow:0 0 {c.px(50)} color-mix(in srgb,var(--acc) 28%,transparent)">'
            f'{cabecera}<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:{c.px(24)};padding:{c.px(30)}">{filas}</div></div></div>')
    js = [fromTo(f"#{c.pf}win", {"opacity": 0, "y": 90, "scale": .94}, {"opacity": 1, "y": 0, "scale": 1, "duration": .5, "ease": "power3.out"}, c.t0 + .05)]
    c.snd(c.t0 + .05, "whoosh:0", .35)
    previo = c.t0 + .2
    for k, m in enumerate(ms):
        t = max(c.T(m.get("cuando"), .05 + .72 * k / max(n - 1, 1)), previo)
        if m["de"] == "yo":
            aparece = t
            c.snd(t, "pop:" + str(k % 4), .45)
        else:                                                   # primero los tres puntos de «escribiendo…» y después el mensaje
            aparece = r2(t + .55)
            js.append(f'tl.set("#{c.pf}p{k}",{{opacity:1}},{r2(t)});tl.set("#{c.pf}p{k}",{{opacity:0}},{aparece});')
            for j in range(3):
                js.append(fromTo(f"#{c.pf}pd{k}_{j}", {"y": 0}, {"y": -10, "duration": .18, "yoyo": True, "repeat": 1, "ease": "sine.inOut", "immediateRender": False}, t + .09 * j))
            c.snd(t, "tick", .25)
            c.snd(aparece, "card", .4)
        js.append(fromTo(f"#{c.pf}b{k}", {"opacity": 0, "y": 34, "scale": .88}, {"opacity": 1, "y": 0, "scale": 1, "duration": .36, "ease": "back.out(1.8)"}, aparece))
        previo = aparece + .45
    return html, js


# ---------------------------------------------------------------------------------------------------------------------
# CONTADOR DE INTERÉS COMPUESTO
# ---------------------------------------------------------------------------------------------------------------------
def serie_compuesta(mensual, interes, anios):
    """Valor al final de cada mes (aportación a fin de mes, interés anual repartido entre 12). El elemento 0 es el punto de partida."""
    r, v, out = interes / 100 / 12, 0.0, [0.0]
    for _ in range(anios * 12):
        v = v * (1 + r) + mensual
        out.append(v)
    return out


def v_contador_compuesto(d, err):
    _txt(d, "titulo", err, 30)
    if not (_num(d.get("mensual")) and 1 <= d["mensual"] <= 10000):
        err("«mensual» es la aportación en euros (1 a 10.000)")
    if not (_num(d.get("interes")) and 0 <= d["interes"] <= 12):
        err("«interes» es el porcentaje anual supuesto (0 a 12): más sería prometer demasiado")
    a = d.get("anios")
    if not (isinstance(a, int) and 1 <= a <= 50):
        err("«anios» es un entero de 1 a 50")
        return
    h = d.get("hitos")
    if not (isinstance(h, list) and 1 <= len(h) <= 3 and all(isinstance(x, dict) and isinstance(x.get("anio"), int) and 0 < x["anio"] <= a
                                                              and isinstance(x.get("cuando"), str) for x in h)
            and [x["anio"] for x in h] == sorted(x["anio"] for x in h) and h[-1]["anio"] == a):
        err("«hitos» son 1 a 3 {«anio», «cuando»} en orden, y el último es el año final")


MODULO = """
await document.fonts.load('700 40px InterW');
const cv = document.getElementById("__CV__"), g = cv.getContext("2d"), D = __DATOS__;
const css = n => getComputedStyle(document.documentElement).getPropertyValue(n).trim() || "#ffffff";
const K = {acc: css("--acc"), res: css("--resalte"), text: css("--text"), muted: css("--muted")};
const W = 920, H = __ALTO__, X0 = 20, X1 = W - 20, Y0 = 300, Y1 = H - 215, N = D.serie.length - 1, MAX = D.serie[N] * 1.06;
const miles = v => Math.round(v).toString().replace(/\\B(?=(\\d{3})+(?!\\d))/g, ".");
function mes(t) {                       // en qué mes va el contador: avanza de hito en hito, al ritmo de la voz
  let a = D.t0, m = 0;
  for (const h of D.hitos) {
    if (t < h.t) { const k = Math.max(0, (t - a) / Math.max(h.t - a, .01)); return m + (h.anio * 12 - m) * (1 - Math.pow(1 - k, 2)); }
    a = h.t + .55; m = h.anio * 12;
  }
  return N;
}
const px = i => X0 + (X1 - X0) * i / N, py = v => Y1 - (Y1 - Y0) * v / MAX;
function curva(f, hasta) { g.beginPath(); g.moveTo(px(0), py(0)); for (let i = 1; i <= hasta; i++) g.lineTo(px(i), py(f(i))); }
function texto(s, x, y, tam, color, al = "center") { g.font = `700 ${tam}px InterW`; g.fillStyle = color; g.textAlign = al; g.textBaseline = "alphabetic"; g.fillText(s, x, y); }
function caja(x, titulo, valor, color) {
  g.fillStyle = "#121A2B"; g.strokeStyle = color; g.lineWidth = 4; g.beginPath(); g.roundRect(x, H - 188, 430, 128, 24); g.fill(); g.stroke();
  texto(titulo, x + 215, H - 142, 30, K.muted); texto(valor, x + 215, H - 83, 52, color);
}
function pintar(t) {
  const m = Math.min(N, Math.max(0, Math.floor(mes(t)))), total = D.serie[m], puesto = D.mensual * m;
  g.setTransform(cv.width / W, 0, 0, cv.height / H, 0, 0); g.clearRect(0, 0, W, H);
  texto(miles(total) + " €", W / 2, 150, 158, K.acc);
  texto("Año " + Math.floor(m / 12), W / 2, 228, 52, K.text);
  g.strokeStyle = "rgba(160,180,210,.16)"; g.lineWidth = 2;
  for (let j = 0; j <= 3; j++) { const y = Y1 - (Y1 - Y0) * j / 3; g.beginPath(); g.moveTo(X0, y); g.lineTo(X1, y); g.stroke(); }
  if (m > 0) {
    curva(i => D.serie[i], m); g.lineTo(px(m), Y1); g.closePath(); const gr = g.createLinearGradient(0, Y0, 0, Y1);
    gr.addColorStop(0, K.acc + "88"); gr.addColorStop(1, K.acc + "08"); g.fillStyle = gr; g.fill();
    curva(i => D.mensual * i, m); g.lineTo(px(m), Y1); g.closePath(); g.fillStyle = K.res + "30"; g.fill();
    g.lineJoin = "round"; curva(i => D.mensual * i, m); g.strokeStyle = K.res; g.lineWidth = 7; g.stroke();
    curva(i => D.serie[i], m); g.strokeStyle = K.acc; g.lineWidth = 10; g.stroke();
    g.fillStyle = K.text; g.beginPath(); g.arc(px(m), py(total), 15, 0, 7); g.fill();
  }
  caja(10, "Lo que pones tú", miles(puesto) + " €", K.res);
  caja(480, "Intereses", miles(total - puesto) + " €", K.acc);
  texto(D.nota, W / 2, H - 14, 28, K.muted);
}
window.addEventListener("hf-seek", e => pintar(e.detail?.time ?? window.__hfThreeTime ?? 0));
pintar(window.__hfThreeTime ?? 0);
"""


def e_contador_compuesto(c, d):
    serie = serie_compuesta(d["mensual"], d["interes"], d["anios"])
    alto = round(min(900, c.H / c.u - 110))
    w, h = c.n(920), c.n(alto)
    hitos, previo = [], c.t0 + .8
    for k, x in enumerate(d["hitos"]):
        t = max(c.T(x["cuando"], (k + 1) / (len(d["hitos"]) + 1)) + .25, previo)
        hitos.append({"anio": x["anio"], "t": r2(t)})
        previo = t + 1.2
    interes = es(d["interes"], 0 if d["interes"] == int(d["interes"]) else 1)
    datos = {"serie": [round(v, 2) for v in serie], "mensual": d["mensual"], "hitos": hitos, "t0": r2(c.t0 + .4),
             "nota": f"Ejemplo: {es(d['mensual'])} € al mes al {interes} % anual supuesto. No está asegurado."}
    ident = f"{c.pf}cv"
    html = (f'<div class="col" style="align-items:center;justify-content:center;gap:{c.px(18)}">'
            f'<div id="{c.pf}tt" class="big h" style="font-size:{c.fs(60)};text-align:center">{esc(d["titulo"])}</div>'
            f'<div id="{c.pf}wr" class="h" style="width:{w}px;height:{h}px"><canvas id="{ident}" width="{w}" height="{h}" style="display:block;width:{w}px;height:{h}px"></canvas></div></div>'
            + '<script type="module">' + MODULO.replace("__CV__", ident).replace("__ALTO__", str(alto)).replace("__DATOS__", json.dumps(datos, ensure_ascii=False)) + "</script>")
    js = [fromTo(f"#{c.pf}tt", {"opacity": 0, "y": -30}, {"opacity": 1, "y": 0, "duration": .45, "ease": "power3.out"}, c.t0 + .08),
          fromTo(f"#{c.pf}wr", {"opacity": 0, "scale": .92}, {"opacity": 1, "scale": 1, "duration": .5, "ease": "power3.out"}, c.t0 + .2)]
    c.snd(c.t0 + .4, "riser:0", .35)
    for k, x in enumerate(hitos):
        c.snd(x["t"], "ding:" + str(k % 3), .5)
        js.append(fromTo(f"#{c.pf}wr", {"scale": 1}, {"scale": 1.025, "duration": .18, "yoyo": True, "repeat": 1, "immediateRender": False}, x["t"]))
    return html, js


ESCENAS.update({"chat_historia": (e_chat_historia, v_chat_historia), "contador_compuesto": (e_contador_compuesto, v_contador_compuesto)})
