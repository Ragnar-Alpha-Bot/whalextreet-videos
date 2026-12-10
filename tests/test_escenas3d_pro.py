"""Escena «montones3d» y figuras 3D del gancho: validación, HTML, sintaxis de Three.js y fidelidad de datos."""
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "caja"))
import escenas3d  # noqa: E402,F401
import escenas3d_pro  # noqa: E402
import fidelidad  # noqa: E402
from escenas import ESCENAS, Ctx  # noqa: E402
from guion import validar  # noqa: E402
from paletas import paleta  # noqa: E402


def ctx(i=1):
    return Ctx(i, 0.0, 6.0, 0.1, 5.5, [{"t": "x", "ini": 0.3, "fin": 0.5}], 984, 1010, paleta("bolsa"))


def val(tipo, d):
    e = []
    ESCENAS[tipo][1](d, e.append)
    return e


def sintaxis(html, nombre):
    node = shutil.which("node")
    if not node:
        return
    codigo = re.search(r'<script type="module">(.*)</script>', html, re.S).group(1)
    with tempfile.TemporaryDirectory() as tmp:
        f = Path(tmp) / f"{nombre}.mjs"
        f.write_text(codigo, encoding="utf-8")
        r = subprocess.run([node, "--check", str(f)], capture_output=True, text=True)
        assert r.returncode == 0, f"{nombre}: {r.stderr[:300]}"


M = {"titulo": "AHORRO", "unidad": " €", "columnas": [{"n": "1 AÑO", "v": 1200}, {"n": "10 AÑOS", "v": 12000}]}
assert not val("montones3d", M), val("montones3d", M)
assert val("montones3d", dict(M, columnas=M["columnas"][:1])), "mínimo 2 montones"
assert val("montones3d", dict(M, columnas=[{"n": "A", "v": 0}, {"n": "B", "v": 3}])), "valores mayores que 0"
assert val("montones3d", dict(M, destacar=5)), "destacar fuera de rango"
h, _ = ESCENAS["montones3d"][0](ctx(2), M)
assert "<canvas" in h and "12.000 €" in h and "%(" not in h
sintaxis(h, "montones")

base = {"tipo": "gancho", "voz": "El oro cae hoy", "texto": "EL ORO CAE", "icono": "ninguno"}
for nombre in escenas3d_pro.FIGURAS_GANCHO:
    d = dict(base, figura3d=nombre)
    assert not val("gancho", d), (nombre, val("gancho", d))
    h, js = ESCENAS["gancho"][0](ctx(), d)
    assert "<canvas" in h and 'type="module"' in h and "%(" not in h, nombre
    assert ("ILUSTRATIVO" in h) == nombre.startswith("velas"), nombre
    sintaxis(h, nombre)
assert val("gancho", dict(base, figura3d="dragon")), "figura desconocida"
assert val("gancho", dict(base, figura3d="oso", motivo="grafico_cae")), "figura y motivo a la vez no"

sb = {"tema": "bolsa", "escenas": [dict(M, tipo="montones3d", voz="x")]}
assert fidelidad.comprobar(sb, "sin cifras")
assert not fidelidad.comprobar(sb, "1.200 € en un año, 12.000 € en diez")
print("OK escenas3d_pro")
