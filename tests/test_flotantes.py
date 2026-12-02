"""Escenas de recuadros flotantes (enjambre, conexiones, ventanas, montaje, orbita): validación, HTML, tiempos y fidelidad de datos."""
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "caja"))
import fidelidad  # noqa: E402
from escenas import ESCENAS, Ctx  # noqa: E402
from motor import ANCHO_COMPLETO, posicion_subs  # noqa: E402
from paletas import paleta  # noqa: E402
from storyboard_ia import SISTEMA  # noqa: E402

PROYECTO = RAIZ / "proyectos" / "muestra-recuadros-flotantes" / "storyboard.json"
EJEMPLOS = {e["tipo"]: e for e in json.loads(PROYECTO.read_text(encoding="utf-8"))["escenas"]}
TIPOS = ("enjambre", "conexiones", "ventanas", "montaje", "orbita")


def val(tipo, d):
    e = []
    ESCENAS[tipo][1](d, e.append)
    return e


def ctx():
    return Ctx(1, 0.0, 9.0, 0.1, 8.5, [{"t": "x", "ini": 0.3, "fin": 0.5}], 984, 1010, paleta("educativo"))


for tipo in TIPOS:
    d = EJEMPLOS[tipo]
    assert not val(tipo, d), (tipo, val(tipo, d))
    assert val(tipo, {}), tipo
    h, js = ESCENAS[tipo][0](ctx(), d)
    ids = set(re.findall(r'id="(s1_\w+)"', h))
    usados = set(re.findall(r'"#(s1_\w+)"', "".join(js)))
    assert usados <= ids, (tipo, usados - ids)                       # ninguna animación apunta a algo que no existe
    assert all(float(t) >= 0 for t in re.findall(r",(-?[\d.]+)\);", "".join(js))), tipo
    assert (h, js) == ESCENAS[tipo][0](ctx(), d), "el render debe ser repetible"
    assert tipo in ANCHO_COMPLETO and posicion_subs({}, d) == "abajo" and f"- {tipo}: " in SISTEMA

assert val("conexiones", dict(EJEMPLOS["conexiones"], enlaces=[{"de": 9, "a": 0, "ok": True}])), "enlace fuera de rango"
assert val("enjambre", dict(EJEMPLOS["enjambre"], tarjetas=[{"t": "A", "icono": "unicornio"}] * 3)), "icono desconocido"
assert val("ventanas", dict(EJEMPLOS["ventanas"], ventanas=EJEMPLOS["ventanas"]["ventanas"][:1])), "mínimo 2 ventanas"
assert val("montaje", dict(EJEMPLOS["montaje"], pasos=EJEMPLOS["montaje"]["pasos"][:1])), "mínimo 2 piezas"
assert val("orbita", dict(EJEMPLOS["orbita"], satelites=[])), "faltan satélites"

for tipo, clave in (("enjambre", "tarjetas"), ("orbita", "satelites")):
    d = json.loads(json.dumps(EJEMPLOS[tipo]))
    d[clave][0]["v"] = "7 €"
    assert fidelidad.comprobar({"escenas": [d]}, "sin cifras"), "una cifra pequeña de una tarjeta también es un dato"
    assert not fidelidad.comprobar({"escenas": [d]}, "cuesta 7 euros")
d = json.loads(json.dumps(EJEMPLOS["montaje"]))
d["pasos"][0]["items"][0] = "Aparta un 35 %"
assert fidelidad.comprobar({"escenas": [d]}, "sin cifras")
print("OK flotantes")
