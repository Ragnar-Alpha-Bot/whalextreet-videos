"""Escenas «app_movil» y «ordenador» (maquetas de dispositivos) y elección de fondo: validación, HTML y fidelidad de datos."""
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "caja"))
import fidelidad  # noqa: E402
from escenas import ESCENAS, Ctx  # noqa: E402
from guion import validar  # noqa: E402
from motor import fondo_suave  # noqa: E402
from paletas import paleta  # noqa: E402


def ctx(i=1):
    return Ctx(i, 0.0, 8.0, 0.1, 7.5, [{"t": "x", "ini": 0.3, "fin": 0.5}], 984, 1010, paleta("educativo"))


def val(tipo, d):
    e = []
    ESCENAS[tipo][1](d, e.append)
    return e


A = {"titulo": "TU MES", "saldo": {"etiqueta": "Ahorrado", "valor": "2.400 €"}, "filas": [{"t": "Alquiler", "v": "700 €"}, {"t": "Comida", "v": "300 €"}],
     "boton": "Apartar", "chips": [{"t": "Sin nómina"}]}
O = {"cabecera": "¿Cuántos meses?", "filas": [{"t": "Ahorro", "v": "2.400 €"}, {"t": "Gasto", "v": "1.200 €"}], "movil": {"etiqueta": "Te cubre", "valor": "2 meses"}}

assert not val("app_movil", A), val("app_movil", A)
assert not val("ordenador", O), val("ordenador", O)
assert val("app_movil", {k: v for k, v in A.items() if k != "saldo"}), "el saldo es obligatorio"
assert val("app_movil", dict(A, filas=A["filas"][:1])), "mínimo 2 filas"
assert val("app_movil", dict(A, chips=[{"t": "una etiqueta demasiado larga"}])), "etiqueta larga"
assert val("ordenador", {k: v for k, v in O.items() if k != "cabecera"}), "la cabecera es obligatoria"
assert val("ordenador", dict(O, filas=[{"t": "A", "v": "1", "tono": "rosa"}] * 2)), "tono desconocido"

h, js = ESCENAS["app_movil"][0](ctx(), A)
assert "2.400 €" in h and "s1_dedo" in h and "Sin nómina" in h and js
h, _ = ESCENAS["app_movil"][0](ctx(), {k: v for k, v in A.items() if k not in ("boton", "chips", "titulo")})
assert "dedo" not in h and "chip" not in h and "s1_hd" not in h
h, js = ESCENAS["ordenador"][0](ctx(2), O)
assert "2 meses" in h and "s2_tel" in h
h, js = ESCENAS["ordenador"][0](ctx(2), {k: v for k, v in O.items() if k != "movil"})
assert "s2_tel" not in h and not any("s2_tel" in x for x in js)

for tipo, d in (("app_movil", A), ("ordenador", O)):
    sb = {"escenas": [dict(d, tipo=tipo, voz="x")]}
    assert fidelidad.comprobar(sb, "sin cifras"), tipo
    assert not fidelidad.comprobar(sb, "2.400 € ahorrados, 700 de alquiler, 300 de comida, 1.200 de gasto, 2 meses"), (tipo, fidelidad.comprobar(sb, "2.400 700 300 1.200 2"))

html, anim = fondo_suave(40.0)
assert 'class="pt"' in html and "luz1" in anim and (html, anim) == fondo_suave(40.0), "el fondo debe ser repetible"
base = {"tema": "bolsa", "escenas": [{"tipo": "gancho", "voz": "El oro cae hoy", "texto": "EL ORO CAE"}, dict(A, tipo="app_movil", voz="Una frase."),
                                    dict(O, tipo="ordenador", voz="Otra frase."), {"tipo": "cta"}]}
try:
    validar(dict(base, fondo="rosa"))
    raise AssertionError("«fondo» desconocido aceptado")
except ValueError as e:
    assert "fondo" in str(e)
print("OK dispositivos")
from motor import estilo_subs, posicion_subs  # noqa: E402

v = {"escenas": [{"tipo": "gancho", "texto": "EL ORO CAE"}]}
assert posicion_subs(v, {"tipo": "gancho"}) == "arriba" and posicion_subs(v, {"tipo": "app_movil"}) == "abajo"
assert posicion_subs(v, {"tipo": "frase"}) == "centro" and posicion_subs(v, {"tipo": "lista"}) == "arriba"
assert posicion_subs(dict(v, subs_pos="abajo"), {"tipo": "lista"}) == "abajo" and posicion_subs(dict(v, subs_pos="abajo"), {"tipo": "dialogo"}) == "arriba"
assert estilo_subs(v) == estilo_subs(v) and estilo_subs(dict(v, subs="recuadro")) == "recuadro"
assert len({estilo_subs({"escenas": [{"texto": f"T{i}"}]}) for i in range(30)}) == 3, "los tres estilos rotan"
assert not val("frase", {"kicker": "OJO"}) and val("frase", {"kicker": "x" * 30})
assert val("app_movil", A) == []
try:
    validar(dict(base, subs_pos="medio"))
    raise AssertionError("«subs_pos» desconocido aceptado")
except ValueError as e:
    assert "subs_pos" in str(e)
print("OK subtitulos")
