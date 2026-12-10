"""El guion debe durar de media un minuto: mínimo ~50 s (125 palabras de voz sin el cierre), máximo ~70 s."""
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "caja"))
import storyboard_ia as S  # noqa: E402


def sb(n_palabras):
    voz = " ".join(["palabra"] * n_palabras)
    return {"escenas": [{"tipo": "gancho", "voz": voz}, {"tipo": "cta", "voz": "Sígueme para más."}]}


assert S.problemas_duracion(sb(40)), "30 s (unas 40 palabras) es demasiado corto"
assert S.problemas_duracion(sb(S.MIN_PALABRAS_VOZ - 1)), "justo por debajo del mínimo se rechaza"
assert not S.problemas_duracion(sb(S.MIN_PALABRAS_VOZ)), "el mínimo (50 s) se acepta"
assert not S.problemas_duracion(sb(150)), "un minuto se acepta"
assert not S.problemas_duracion(sb(S.MAX_PALABRAS_VOZ)), "el máximo se acepta"
assert S.problemas_duracion(sb(S.MAX_PALABRAS_VOZ + 1)), "más de ~70 s se rechaza"
assert "50 s" in S.problemas_duracion(sb(10))[0], "el aviso dice cuánto hace falta"
assert S.MIN_PALABRAS_VOZ >= 120 and S.MAX_PALABRAS_OFERTA >= S.MIN_PALABRAS_VOZ, "con oferta también cabe el mínimo"
assert "MÍNIMO 50" in S.SISTEMA, "el prompt de la IA pide un minuto"
print("OK: duración de ~1 minuto (mínimo 50 s)")
