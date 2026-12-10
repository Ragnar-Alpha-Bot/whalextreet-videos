"""Recoge datos REALES de YouTube (títulos, canal, visualizaciones, antigüedad) para el nicho financiero, en español e inglés.
Sin claves: lee las páginas públicas de búsqueda. Si algo falla lo dice; nunca rellena con datos inventados.
Uso:  python recolector_youtube.py <archivo_salida.json>"""
import json
import re
import sys
import time
from pathlib import Path

import requests

CONSULTAS = [
    ("es", "ahorrar dinero"), ("es", "invertir en bolsa"), ("es", "criptomonedas bitcoin"), ("es", "trading"), ("es", "fondos indexados"),
    ("es", "educación financiera"), ("es", "oro plata materias primas"), ("es", "errores al invertir"), ("es", "dividendos"),
    ("en", "investing for beginners"), ("en", "stock market"), ("en", "bitcoin crypto"), ("en", "trading strategy"), ("en", "saving money"),
    ("en", "index funds ETF"), ("en", "gold silver commodities"), ("en", "personal finance"),
]
FILTROS = {"semana": "EgQIAxgB", "mes": "EgQIBBgB"}   # subido esta semana / este mes, menos de 4 min
CAB = {"User-Agent": "Mozilla/5.0", "Cookie": "CONSENT=YES+1; SOCS=CAI"}


def numero(txt):
    """'1,2 M visualizaciones' / '539.110 views' / '12K views' -> entero (o None)."""
    t = (txt or "").lower().replace("\xa0", " ")
    m = re.search(r"([\d.,]+)\s*(mil millones|b|mil|k|m|mill)?", t)
    if not m:
        return None
    n, suf = m.group(1), m.group(2) or ""
    if suf in ("k", "mil", "m", "mill", "b", "mil millones"):
        n = float(n.replace(",", ".")) if ("," in n) != ("." in n) or n.count(".") + n.count(",") == 1 else float(re.sub(r"[.,]", "", n))
        return int(n * {"k": 1e3, "mil": 1e3, "m": 1e6, "mill": 1e6, "b": 1e9, "mil millones": 1e9}[suf])
    return int(re.sub(r"[.,]", "", n)) if re.sub(r"[.,]", "", n).isdigit() else None


def recorrer(o, salida):
    if isinstance(o, dict):
        if "videoRenderer" in o:
            v = o["videoRenderer"]
            salida.append({"id": v.get("videoId"), "titulo": "".join(r.get("text", "") for r in v.get("title", {}).get("runs", [])),
                           "canal": (v.get("ownerText", {}).get("runs") or [{}])[0].get("text"), "vistas_texto": v.get("viewCountText", {}).get("simpleText"),
                           "hace": v.get("publishedTimeText", {}).get("simpleText"), "duracion": v.get("lengthText", {}).get("simpleText"), "tipo": "video"})
        if "shortsLockupViewModel" in o:
            s = o["shortsLockupViewModel"]
            vid = (((s.get("onTap") or {}).get("innertubeCommand") or {}).get("reelWatchEndpoint") or {}).get("videoId")
            tit = (s.get("overlayMetadata", {}).get("primaryText") or {}).get("content")
            vis = (s.get("overlayMetadata", {}).get("secondaryText") or {}).get("content")
            if vid:
                salida.append({"id": vid, "titulo": tit, "canal": None, "vistas_texto": vis, "hace": None, "duracion": "short", "tipo": "short"})
        for v in o.values():
            recorrer(v, salida)
    elif isinstance(o, list):
        for v in o:
            recorrer(v, salida)


def main(destino):
    todos, fallos = {}, []
    for idioma, q in CONSULTAS:
        for nombre, sp in FILTROS.items():
            try:
                r = requests.get("https://www.youtube.com/results", params={"search_query": q + " shorts", "sp": sp},
                                 headers={**CAB, "Accept-Language": "es-ES,es;q=0.9" if idioma == "es" else "en-US,en;q=0.9"}, timeout=30)
                i = r.text.find("ytInitialData = ")
                if r.status_code != 200 or i < 0:
                    raise RuntimeError(f"HTTP {r.status_code} sin datos")
                d, _ = json.JSONDecoder().raw_decode(r.text[i + 16:])
                lista = []
                recorrer(d, lista)
                for v in lista:
                    if v["id"] and v["id"] not in todos:
                        v.update(idioma=idioma, consulta=q, ventana=nombre, vistas=numero(v["vistas_texto"]), url=f"https://www.youtube.com/watch?v={v['id']}")
                        todos[v["id"]] = v
            except Exception as e:  # noqa: BLE001 - se informa, no se tapa
                fallos.append(f"{q} / {nombre}: {e}")
            time.sleep(0.8)
    orden = sorted(todos.values(), key=lambda v: v["vistas"] or 0, reverse=True)
    Path(destino).write_text(json.dumps({"fuente": "YouTube (páginas públicas de búsqueda)", "fecha": time.strftime("%Y-%m-%d %H:%M"), "fallos": fallos,
                                          "aviso": "Las visualizaciones son las que muestra YouTube en la búsqueda; el filtro de fecha puede no ser exacto.",
                                          "videos": orden[:120]}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"YouTube: {len(todos)} vídeos únicos, {len(fallos)} búsquedas fallidas")
    return 0 if todos else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "youtube.json"))
