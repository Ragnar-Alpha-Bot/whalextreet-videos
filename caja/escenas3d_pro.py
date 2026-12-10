"""Escenas 3D con acabado «de estudio» (Three.js, igual que escenas3d.py; se mueven solo con el tiempo del vídeo).

  · «montones3d»  de 2 a 5 montones de monedas, uno por cifra REAL: las monedas caen una a una, la cifra sube contando y la
                  cámara gira. Las monedas tienen canto estriado, borde y cara grabada. La altura de cada montón es proporcional
                  a su valor (el más alto tiene 22 monedas).
"""
from escenas import ESCENAS, _txt, _num, es
from escenas3d import BASE, MONEDA, _modulo
from escenas3d_mas import ESFERA, VELAS
from escenas3d_nicho import ANIMAL, CIUDAD, ESCUDO, LINGOTES, _escena

MONTONES = """
const D = %(datos)s;
const n = D.cols.length, MAXM = 22, sep = 2.25, radio = .82, grosor = .17;
const oro = new THREE.Color(css("--warn")), plata = new THREE.Color(css("--acc2"));   // colores de la paleta de marca

function lienzo(w, h, dibuja) {
  const c = document.createElement("canvas"); c.width = w; c.height = h; dibuja(c.getContext("2d"));
  const t = new THREE.CanvasTexture(c); t.anisotropy = 8; return t;
}
// canto estriado y cara grabada (relieve: claro = alto)
const estrias = lienzo(512, 8, x => { for (let i = 0; i < 512; i++) { x.fillStyle = (i %% 6 < 3) ? "#fff" : "#444"; x.fillRect(i, 0, 1, 8); } });
const relieve = lienzo(256, 256, x => {
  x.fillStyle = "#555"; x.fillRect(0, 0, 256, 256);
  x.strokeStyle = "#fff"; x.lineWidth = 12; x.beginPath(); x.arc(128, 128, 112, 0, 7); x.stroke();
  x.lineWidth = 4; x.beginPath(); x.arc(128, 128, 90, 0, 7); x.stroke();
  for (let i = 0; i < 28; i++) { const a = i / 28 * 6.2832; x.fillStyle = "#ddd"; x.beginPath(); x.arc(128 + Math.cos(a) * 101, 128 + Math.sin(a) * 101, 3.5, 0, 7); x.fill(); }
  x.fillStyle = "#fff"; x.font = "700 130px InterW"; x.textAlign = "center"; x.textBaseline = "middle"; x.fillText(D.simbolo, 128, 136);
});
function material(col, bump, escala) {
  return new THREE.MeshStandardMaterial({color: col, metalness: .86, roughness: .27, bumpMap: bump, bumpScale: escala, emissive: col, emissiveIntensity: .05});
}
const geo = new THREE.CylinderGeometry(radio, radio, grosor, 64);
const aroGeo = new THREE.TorusGeometry(radio * .955, grosor * .2, 10, 64); aroGeo.rotateX(Math.PI / 2);
function moneda(col) {
  const g = new THREE.Group(), cara = material(col, relieve, 3.2), canto = material(col, estrias, 1.4);
  g.add(new THREE.Mesh(geo, [canto, cara, cara]));
  const aro = new THREE.Mesh(aroGeo, material(col, null, 0)); aro.position.y = grosor * .42; g.add(aro);
  return g;
}
// suelo: peana brillante y sombra suave bajo cada montón
const ancho = n * sep + 1.0;
const peana = new THREE.Mesh(new THREE.BoxGeometry(ancho, .22, 3.0), new THREE.MeshStandardMaterial({color: css("--raised"), metalness: .35, roughness: .32}));
peana.position.y = -.12; scene.add(peana);
const filo = new THREE.Mesh(new THREE.BoxGeometry(ancho, .035, .035), new THREE.MeshBasicMaterial({color: css("--acc")})); filo.position.set(0, -.02, 1.51); scene.add(filo);
const sombraTex = lienzo(256, 256, x => { const r = x.createRadialGradient(128, 128, 20, 128, 128, 126); r.addColorStop(0, "rgba(0,0,0,.65)"); r.addColorStop(1, "rgba(0,0,0,0)"); x.fillStyle = r; x.fillRect(0, 0, 256, 256); });

let semilla = 7; const azar = () => { semilla = (semilla * 16807) %% 2147483647; return semilla / 2147483647; };
const cols = D.cols.map((c, i) => {
  const x = (i - (n - 1) / 2) * sep, dest = i === D.dest, col = dest ? oro : plata;
  const total = Math.max(1, Math.round(c.v / D.mx * MAXM));
  const sombra = new THREE.Mesh(new THREE.PlaneGeometry(radio * 3.1, radio * 3.1), new THREE.MeshBasicMaterial({map: sombraTex, transparent: true, depthWrite: false}));
  sombra.rotation.x = -Math.PI / 2; sombra.position.set(x, .002, 0); scene.add(sombra);
  const paso = Math.min(.085, c.dur / total);
  const ms = Array.from({length: total}, (_, k) => {
    const m = moneda(col), dx = (azar() - .5) * .09, dz = (azar() - .5) * .09, giro = azar() * 6.28;
    scene.add(m); return {m, y: grosor * (k + .5) * 1.03, dx, dz, giro, t0: c.t + k * paso};
  });
  const cifras = Array.from({length: 13}, (_, k) => { const s = texto(c.pasos[k], dest ? 80 : 68, dest ? css("--warn") : css("--text")); s.visible = false; scene.add(s); return s; });
  const nom = texto(c.n, 44, css("--muted"), 700); nom.position.set(x, -.62, 1.7); scene.add(nom);
  return {x, ms, cifras, t: c.t, fin: c.t + (total - 1) * paso + .34, sombra, total};
});
const alto = MAXM * grosor * 1.03;
function frame(t) {
  const u = t - D.t0, tt = clamp(u / D.dur);
  const a = -.42 + .74 * ease.out(tt), r = 6.2 + n * 2.05 - 1.1 * ease.out(tt);
  cam.position.set(Math.sin(a) * r, 5.3 - 1.0 * tt, Math.cos(a) * r); cam.lookAt(0, alto * .43, 0);
  cols.forEach(c => {
    let altura = 0;
    c.ms.forEach(o => {
      const k = clamp((t - o.t0) / .34);
      o.m.visible = t >= o.t0;
      const cae = 1 - k * k, rebote = k >= 1 ? Math.max(0, Math.sin(clamp((t - o.t0 - .34) / .16) * Math.PI)) * .035 : 0;
      o.m.position.set(c.x + o.dx, o.y + cae * 2.4 + rebote, o.dz);
      o.m.rotation.set(cae * .9, o.giro + cae * 3.2, cae * .35);
      if (k >= 1) altura = o.y + grosor * .5;
    });
    const av = clamp((t - c.t) / Math.max(c.fin - c.t, .01)), idx = Math.round(av * 12);
    c.cifras.forEach((s, i) => { s.visible = t >= c.t && i === idx; s.position.set(c.x, altura + .72, .5);
      s.scale.setScalar(1 + .18 * Math.max(0, Math.sin(clamp((t - c.fin) / .32) * Math.PI))); });
    c.sombra.material.opacity = .35 + .65 * av;
  });
}
"""


def v_montones3d(d, err):
    _txt(d, "titulo", err, 44)
    _txt(d, "subtitulo", err, 60, req=False)
    _txt(d, "unidad", err, 4, req=False)
    _txt(d, "simbolo", err, 2, req=False)
    cols = d.get("columnas")
    if not isinstance(cols, list) or not 2 <= len(cols) <= 5:
        err("«columnas» debe ser una lista de 2 a 5 montones")
        return
    for x in cols:
        if not (isinstance(x, dict) and _num(x.get("v")) and x["v"] > 0 and isinstance(x.get("n"), str) and 0 < len(x["n"]) <= 12):
            err("cada montón necesita «n» (nombre, máx. 12) y «v» (número mayor que 0)")
            return
    dest = d.get("destacar")
    if dest is not None and not (isinstance(dest, int) and 0 <= dest < len(cols)):
        err("«destacar» debe ser el número de un montón (empezando en 0)")


def _cifra(v, final, unidad):
    dec = 1 if final != int(final) else 0
    return es(v if dec else round(v), dec) + unidad


def e_montones3d(c, d):
    cols = d["columnas"]
    n = len(cols)
    mx = max(x["v"] for x in cols)
    unidad = d.get("unidad", "")
    dest = d.get("destacar", max(range(n), key=lambda k: cols[k]["v"]))
    caida = max(.7, min(1.8, c.dur * .55 / n))
    salida = []
    for k, x in enumerate(cols):
        t = c.T(x.get("cuando"), 0.04 + 0.7 * k / n)
        # la cifra solo muestra valores intermedios mientras cuenta; el último paso es exactamente el dato
        pasos = [_cifra(x["v"] * i / 12, x["v"], unidad) for i in range(12)] + [_cifra(x["v"], x["v"], unidad)]
        salida.append({"n": x["n"], "v": x["v"], "t": t, "dur": caida, "pasos": pasos})
        c.snd(t + .05, "swipe", .25)
        for j in range(5):
            c.snd(t + .34 + j * caida / 5, "tick", .22)
        c.snd(t + .34 + caida, f"blip:{k}", .45)
    datos = {"cols": salida, "mx": mx, "dest": dest, "simbolo": d.get("simbolo", "€"), "t0": c.t0, "dur": c.dur}
    return _escena(c, d, MONTONES, datos, alto_px=880)


ESCENAS.update({"montones3d": (e_montones3d, v_montones3d)})

# ---------------------------------------------------------------------------------------------------------------------
# FIGURA 3D DEL GANCHO: se elige según el tema del vídeo («figura3d» en la escena «gancho»). Colores: la paleta de marca.
# ---------------------------------------------------------------------------------------------------------------------
FIGURAS_GANCHO = {
    # nombre: (código, datos, cuándo usarla)
    "velas_suben": (VELAS, {"tendencia": "alcista", "paso": .07, "dur": 3.0}, "trading o bolsa que sube (ilustrativo)"),
    "velas_caen": (VELAS, {"tendencia": "bajista", "paso": .07, "dur": 3.0}, "trading o bolsa que cae (ilustrativo)"),
    "toro": (ANIMAL, {"animal": "toro", "dur": 3.5}, "mercado alcista, optimismo"),
    "oso": (ANIMAL, {"animal": "oso", "dur": 3.5}, "mercado bajista, miedo, caídas"),
    "monedas": (MONEDA, {"simbolo": "€"}, "dinero, ahorro, sueldo"),
    "cripto": (MONEDA, {"simbolo": "BTC"}, "bitcoin y cripto"),
    "lingotes": (LINGOTES, {"paso": .05, "dur": 3.0}, "oro, patrimonio, valor refugio"),
    "escudo": (ESCUDO, {}, "estafas, seguridad, gestión del riesgo"),
    "ciudad": (CIUDAD, {"paso": .07, "dur": 4.0}, "economía, vivienda, empresas"),
    "mundo": (ESFERA, {"etiquetas": []}, "mercados mundiales, macroeconomía"),
}


def figura_gancho(c, nombre, alto_px):
    """HTML del lienzo 3D de un gancho. Empieza «ya en marcha» para que el primer fotograma (miniatura) no salga vacío."""
    cuerpo, extra, _ = FIGURAS_GANCHO[nombre]
    ident = f"{c.pf}fg"
    w, h = int(c.W), c.n(alto_px)
    canvas = f'<canvas id="{ident}" width="{w}" height="{h}" style="display:block;flex:none;width:{w}px;height:{h}px"></canvas>'
    if nombre.startswith("velas"):
        canvas += f'<div class="lab" style="font-size:{c.fs(28)};margin-top:-{c.px(26)}">ILUSTRATIVO</div>'
    c.snd(c.t0 + .05, "whoosh", .35)
    return canvas + _modulo(BASE, cuerpo, w, h, ident, dict(extra, t0=c.t0 - .55))
