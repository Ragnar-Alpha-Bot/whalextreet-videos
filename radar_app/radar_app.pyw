"""WhaleXtreet · Radar de virales. Ventana con dos botones:
  1) Generar el informe de los 10 vídeos más virales del nicho (YouTube con datos reales + búsqueda web con Claude).
  2) Crear los vídeos de los temas que marques (Claude escribe los guiones y el pipeline los renderiza, uno a uno).
Modo prueba: enseña la orden que se enviaría a Claude sin gastar nada.  No guarda ni imprime ninguna clave."""
import json
import os
import re
import subprocess
import sys
import threading
import time
import tkinter as tk
from datetime import date
from pathlib import Path
from tkinter import messagebox, scrolledtext

AQUI = Path(__file__).resolve().parent
REPO = AQUI.parent
INFORMES = AQUI / "informes"
PY_VIDEO = REPO.parent / "qwen3tts" / ".venv" / "Scripts" / "python.exe"
CLAUDE = Path(os.environ.get("USERPROFILE", "")) / ".local" / "bin" / "claude.exe"
SIN_VENTANA = getattr(subprocess, "CREATE_NO_WINDOW", 0)
HERR_INFORME = "WebSearch,WebFetch,Read,Write,Edit,Glob,Grep,Agent"
HERR_VIDEOS = "Read,Write,Edit,Glob,Grep"
TANDA = INFORMES / "ultima_tanda.json"
TELEGRAM_TXT = AQUI / "telegram.txt"      # línea 1: token del bot · línea 2: chat id (opcional). Nunca va a git.
GYAN = Path(os.environ.get("LOCALAPPDATA", "")) / "Microsoft" / "WinGet" / "Packages"


def entorno_render():
    """El ffmpeg completo (Gyan, con H.264) delante del PATH."""
    env = dict(os.environ)
    hallados = sorted(GYAN.glob("Gyan.FFmpeg*/*/bin/ffmpeg.exe"))
    if hallados:
        env["PATH"] = str(hallados[-1].parent) + os.pathsep + env.get("PATH", "")
        env["HYPERFRAMES_FFMPEG_PATH"] = str(hallados[-1])
    return env


def validar_proyecto(nombre):
    """'' si el guion es válido; si no, el motivo."""
    codigo = ("import sys,json;sys.path.insert(0,'caja');import storyboard_ia;from guion import validar;"
              "validar(json.load(open(sys.argv[1],encoding='utf-8')))")
    p = subprocess.run([str(PY_VIDEO), "-X", "utf8", "-c", codigo, f"proyectos/{nombre}/storyboard.json"], cwd=str(REPO),
                       capture_output=True, text=True, encoding="utf-8", errors="replace", creationflags=SIN_VENTANA)
    return "" if p.returncode == 0 else (p.stderr or p.stdout).strip()[-900:]


def mp4_nuevo(nombre, desde):
    nuevos = [f for f in (REPO / "proyectos" / nombre / "renders").glob("*.mp4") if f.stat().st_mtime >= desde]
    return max(nuevos, key=lambda f: f.stat().st_mtime) if nuevos else None


def hoy():
    return date.today().isoformat()


def rellenar(plantilla, **kw):
    t = (AQUI / "prompts" / plantilla).read_text(encoding="utf-8")
    for k, v in kw.items():
        t = t.replace("{" + k + "}", str(v))
    return t


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("WhaleXtreet · Radar de virales")
        self.geometry("860x780")
        self.proc = None
        self.t0 = None
        self.temas = []
        self.marcas = []
        self.ocupado = False
        self.cancelado = False
        self.prueba = tk.BooleanVar(value=False)
        tk.Label(self, text="🐋 Radar de virales", font=("Segoe UI", 18, "bold")).pack(pady=(10, 0))
        tk.Label(self, text="Finanzas, bolsa, cripto, trading, fondos, materias primas, ahorro · YouTube Shorts, TikTok, Reels y X", fg="#555").pack()
        fila = tk.Frame(self)
        fila.pack(pady=8)
        self.b1 = tk.Button(fila, text="1 · Generar informe de hoy", font=("Segoe UI", 13, "bold"), bg="#2b6cff", fg="white", padx=16, pady=8, command=self.informe)
        self.b1.grid(row=0, column=0, padx=6)
        tk.Button(fila, text="Abrir último informe", command=self.abrir_informe, padx=8, pady=8).grid(row=0, column=1, padx=6)
        self.bc = tk.Button(fila, text="Cancelar", command=self.cancelar, state="disabled", padx=8, pady=8)
        self.bc.grid(row=0, column=2, padx=6)
        tk.Checkbutton(self, text="Modo prueba (solo enseña la orden, no gasta nada)", variable=self.prueba).pack()
        self.estado = tk.Label(self, text="Listo. Pulsa el botón azul.", font=("Segoe UI", 11, "bold"))
        self.estado.pack(pady=4)
        self.log = scrolledtext.ScrolledText(self, height=12, state="disabled", font=("Consolas", 9))
        self.log.pack(fill="both", padx=10, expand=False)
        tk.Label(self, text="Temas del informe (marca los que quieras convertir en vídeo):", font=("Segoe UI", 11, "bold")).pack(anchor="w", padx=10, pady=(10, 0))
        self.caja = tk.Frame(self, relief="groove", bd=1)
        self.caja.pack(fill="both", expand=True, padx=10, pady=4)
        tk.Label(self.caja, text="(aún no hay informe)", fg="#777").pack(pady=10)
        fila2 = tk.Frame(self)
        fila2.pack(pady=8)
        self.b2 = tk.Button(fila2, text="2 · Crear vídeos de los marcados", font=("Segoe UI", 13, "bold"), bg="#18a058", fg="white", padx=16, pady=8, command=self.videos, state="disabled")
        self.b2.grid(row=0, column=0, padx=6)
        tk.Button(fila2, text="Abrir carpeta de vídeos", command=lambda: os.startfile(REPO / "proyectos"), padx=8, pady=8).grid(row=0, column=1, padx=6)
        self.b3 = tk.Button(fila2, text="3 · Enviar al móvil (Telegram)", font=("Segoe UI", 11, "bold"), bg="#7b4dd6", fg="white", padx=12, pady=8, command=self.enviar)
        self.b3.grid(row=1, column=0, columnspan=2, pady=(8, 0))
        self.cargar_ultimo_informe()
        self.tic()

    # ---------- utilidades de interfaz ----------
    def escribe(self, txt):
        self.log.configure(state="normal")
        self.log.insert("end", txt.rstrip() + "\n")
        self.log.see("end")
        self.log.configure(state="disabled")

    def tic(self):
        if self.ocupado and self.t0:
            m, s = divmod(int(time.time() - self.t0), 60)
            self.estado.configure(text=f"{self.fase} · trabajando… {m} min {s:02d} s")
        self.after(1000, self.tic)

    def bloquear(self, si, fase=""):
        self.ocupado = si
        self.fase = fase
        self.t0 = time.time() if si else None
        for b in (self.b1, self.b2, self.b3):
            b.configure(state="disabled" if si else "normal")
        if not si and not self.temas:
            self.b2.configure(state="disabled")
        self.bc.configure(state="normal" if si else "disabled")

    def pon_estado(self, t):
        self.after(0, lambda: self.estado.configure(text=t))

    def abrir_informe(self):
        ultimo = sorted(INFORMES.glob("Informe virales *.md"))
        if not ultimo:
            messagebox.showinfo("Informe", "Todavía no hay ningún informe.")
            return
        os.startfile(ultimo[-1])

    def cargar_ultimo_informe(self):
        f = sorted(INFORMES.glob("temas_*.json"))
        if f:
            try:
                self.mostrar_temas(json.loads(f[-1].read_text(encoding="utf-8")))
                self.escribe(f"Cargado el último informe: {f[-1].name}")
            except Exception as e:  # noqa: BLE001
                self.escribe(f"No pude leer {f[-1].name}: {e}")

    def mostrar_temas(self, temas):
        for w in self.caja.winfo_children():
            w.destroy()
        self.temas, self.marcas = temas, []
        for t in temas:
            v = tk.BooleanVar(value=False)
            self.marcas.append(v)
            txt = f"{t.get('n', '')}. {t.get('titulo', '')}  [{t.get('plataforma', '?')} · {t.get('verificacion', '?')}]"
            tk.Checkbutton(self.caja, text=txt, variable=v, anchor="w", justify="left", wraplength=780).pack(fill="x", padx=6)
        self.b2.configure(state="normal" if temas else "disabled")

    # ---------- ejecución de Claude ----------
    def lanza_claude(self, prompt, herramientas, cwd, extra_dirs, max_turnos):
        if not CLAUDE.exists():
            raise RuntimeError(f"No encuentro Claude Code en {CLAUDE}")
        cmd = [str(CLAUDE), "-p", "--output-format", "stream-json", "--verbose", "--allowedTools", herramientas, "--max-turns", str(max_turnos)]
        for d in extra_dirs:
            cmd += ["--add-dir", str(d)]
        self.proc = subprocess.Popen(cmd, cwd=str(cwd), stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                     text=True, encoding="utf-8", errors="replace", creationflags=SIN_VENTANA)
        self.proc.stdin.write(prompt)
        self.proc.stdin.close()
        final, error = "", False
        for linea in self.proc.stdout:
            try:
                ev = json.loads(linea)
            except ValueError:
                self.after(0, self.escribe, linea)
                continue
            if ev.get("type") == "assistant":
                for c in ev.get("message", {}).get("content", []):
                    if c.get("type") == "tool_use":
                        entrada = json.dumps(c.get("input", {}), ensure_ascii=False)
                        self.after(0, self.escribe, f"· {c.get('name')}: {entrada[:110]}")
                    elif c.get("type") == "text" and c.get("text", "").strip():
                        self.after(0, self.escribe, c["text"].strip().split("\n")[0][:160])
            elif ev.get("type") == "result":
                final, error = ev.get("result", ""), bool(ev.get("is_error"))
        self.proc.wait()
        return final, error or self.proc.returncode not in (0, None)

    def cancelar(self):
        self.cancelado = True
        if self.proc and self.proc.poll() is None:
            subprocess.run(["taskkill", "/F", "/T", "/PID", str(self.proc.pid)], capture_output=True, creationflags=SIN_VENTANA)
            self.escribe("Cancelado por el usuario.")

    # ---------- botón 1: informe ----------
    def informe(self):
        INFORMES.mkdir(exist_ok=True)
        f = hoy()
        rutas = dict(YOUTUBE_JSON=INFORMES / f"youtube_{f}.json", INFORME=INFORMES / f"Informe virales {f}.md", TEMAS=INFORMES / f"temas_{f}.json",
                     NOTAS=INFORMES / f"notas_{f}", FECHA=f, GEMINI="No se usa en esta ejecución (no hay clave de Gemini en este PC). No la menciones como fuente.")
        prompt = rellenar("informe.md", **rutas)
        if self.prueba.get():
            self.escribe("=== MODO PRUEBA: esto se enviaría a Claude ===\n" + prompt + f"\n\nHerramientas permitidas: {HERR_INFORME}")
            return
        self.bloquear(True, "Informe")
        threading.Thread(target=self._informe, args=(prompt, rutas), daemon=True).start()

    def _informe(self, prompt, r):
        try:
            self.pon_estado("Informe · leyendo YouTube (datos reales)…")
            self.after(0, self.escribe, "Paso 1/2: recogiendo datos reales de YouTube…")
            p = subprocess.run([str(PY_VIDEO), "-X", "utf8", str(AQUI / "recolector_youtube.py"), str(r["YOUTUBE_JSON"])], capture_output=True, text=True,
                               encoding="utf-8", errors="replace", creationflags=SIN_VENTANA, timeout=600)
            self.after(0, self.escribe, (p.stdout or p.stderr).strip()[-300:])
            if p.returncode != 0:
                r["YOUTUBE_JSON"].write_text(json.dumps({"fallo": "YouTube no respondió; no hay cifras verificadas de YouTube hoy."}), encoding="utf-8")
                self.after(0, self.escribe, "⚠ YouTube falló: el informe lo dirá y no tendrá cifras de YouTube.")
            self.after(0, self.escribe, "Paso 2/2: Claude investiga y escribe el informe (suele tardar 15-40 min)…")
            final, error = self.lanza_claude(prompt, HERR_INFORME, AQUI, [INFORMES], 250)
            if error or not r["INFORME"].exists():
                raise RuntimeError("Claude no terminó el informe. " + (final or "")[:300])
            try:
                temas = json.loads(r["TEMAS"].read_text(encoding="utf-8"))
            except Exception as e:  # noqa: BLE001
                temas = []
                self.after(0, self.escribe, f"⚠ No pude leer la lista de temas ({e}); el informe sí está.")
            self.after(0, self.mostrar_temas, temas)
            self.after(0, self.escribe, "\nRESUMEN:\n" + (final or "")[-900:])
            self.pon_estado("Informe listo ✔")
            self.after(0, lambda: os.startfile(r["INFORME"]))
        except Exception as e:  # noqa: BLE001
            self.after(0, self.escribe, f"✖ FALLO: {e}")
            self.pon_estado("Falló (mira el registro)")
        finally:
            self.after(0, self.bloquear, False)

    # ---------- botón 2: vídeos ----------
    def videos(self):
        elegidos = [t for t, v in zip(self.temas, self.marcas) if v.get()]
        if not elegidos:
            messagebox.showinfo("Vídeos", "Marca al menos un tema.")
            return
        if len(elegidos) > 4 and not messagebox.askyesno("Vídeos", f"Has marcado {len(elegidos)} temas. Cada vídeo tarda unos 10-20 min en renderizarse. ¿Seguimos?"):
            return
        f = hoy()
        marca = int(time.time())
        archivo = INFORMES / f"elegidos_{f}_{marca}.json"
        archivo.write_text(json.dumps(elegidos, ensure_ascii=False, indent=1), encoding="utf-8")
        lista = INFORMES / f"proyectos_{marca}.json"
        prompt = rellenar("videos.md", FECHA=f, TEMAS_ELEGIDOS=archivo, LISTA=lista, PREFIJO=f"r{marca % 1000000:06d}")
        if self.prueba.get():
            self.escribe("=== MODO PRUEBA: esto se enviaría a Claude ===\n" + prompt + f"\n\nHerramientas permitidas: {HERR_VIDEOS}")
            return
        self.cancelado = False
        self.bloquear(True, "Vídeos")
        threading.Thread(target=self._videos, args=(prompt, lista, len(elegidos)), daemon=True).start()

    def _claude_guiones(self, prompt):
        final, error = self.lanza_claude(prompt, HERR_VIDEOS, REPO, [INFORMES, Path(os.environ["USERPROFILE"]) / ".claude" / "projects"], 300)
        self.after(0, self.escribe, "\n" + (final or "")[-700:])
        if error:
            raise RuntimeError("Claude no terminó de escribir los guiones.")

    def _videos(self, prompt, lista, pedidos):
        hechos, fallos = [], []
        try:
            self.after(0, self.escribe, "Paso 1/2: Claude escribe los guiones…")
            self._claude_guiones(prompt)
            nombres = [n for n in json.loads(lista.read_text(encoding="utf-8")) if re.fullmatch(r"[a-z0-9-]+", str(n))]
            malos = {n: m for n in nombres if (m := validar_proyecto(n))}
            if malos and not self.cancelado:
                self.after(0, self.escribe, f"Corrigiendo {len(malos)} guiones…")
                self._claude_guiones("Corrige estos guiones de vídeo (proyectos/<nombre>/storyboard.json) según el error del validador, sin cambiar el tema. "
                                     "Las reglas están en caja/guion.py. Errores:\n" + json.dumps(malos, ensure_ascii=False))
            self.after(0, self.escribe, "Paso 2/2: renderizando, uno a uno (5-10 min cada uno)…")
            for k, n in enumerate(nombres, 1):
                if self.cancelado:
                    break
                motivo = validar_proyecto(n)
                if motivo:
                    fallos.append(f"{n}: guion no válido")
                    self.after(0, self.escribe, f"✖ {n}: {motivo[-200:]}")
                    continue
                self.fase = f"Vídeo {k} de {len(nombres)}"
                inicio, mp4 = time.time(), None
                for intento in (1, 2):
                    with (INFORMES / f"render_{n}.log").open("w", encoding="utf-8") as salida:
                        self.proc = subprocess.Popen([str(PY_VIDEO), "-X", "utf8", "caja/pipeline.py", f"proyectos/{n}"], cwd=str(REPO),
                                                     env=entorno_render(), stdout=salida, stderr=subprocess.STDOUT, creationflags=SIN_VENTANA)
                        codigo = self.proc.wait()
                    mp4 = mp4_nuevo(n, inicio) if codigo == 0 else None
                    if mp4 or self.cancelado:
                        break
                if not mp4:
                    fallos.append(f"{n}: falló el render")
                    self.after(0, self.escribe, f"✖ {n}: no se creó el vídeo (ver informes/render_{n}.log)")
                    continue
                qa = REPO / "proyectos" / n / "qa.txt"
                cruces = qa.read_text(encoding="utf-8", errors="replace").count("✖") if qa.exists() else 0
                hechos.append({"nombre": n, "mp4": str(mp4), "avisos": cruces})
                TANDA.write_text(json.dumps(hechos, ensure_ascii=False, indent=1), encoding="utf-8")
                self.after(0, self.escribe, f"✔ {n} listo" + (f" (⚠ {cruces} avisos de calidad: revísalo)" if cruces else ""))
        except Exception as e:  # noqa: BLE001
            self.after(0, self.escribe, f"✖ FALLO: {e}")
        finally:
            resumen = f"{len(hechos)} de {pedidos} vídeos creados" + (f" · {len(fallos)} con fallo" if fallos else "")
            self.after(0, self.escribe, "\n" + resumen)
            self.after(0, self.bloquear, False)
            self.pon_estado(resumen + (" ✔" if len(hechos) == pedidos else " ✖ (mira el registro)"))

    # ---------- botón 3: enviar a Telegram ----------
    def enviar(self):
        try:
            tanda = [v for v in json.loads(TANDA.read_text(encoding="utf-8")) if Path(v["mp4"]).exists()]
        except (OSError, ValueError):
            tanda = []
        if not tanda:
            messagebox.showinfo("Enviar", "No hay vídeos creados que enviar.")
            return
        lineas = TELEGRAM_TXT.read_text(encoding="utf-8-sig").split() if TELEGRAM_TXT.exists() else []
        if not lineas:
            messagebox.showinfo("Falta configurar Telegram", f"Se abrirá el archivo {TELEGRAM_TXT.name}.\n\nPega en la primera línea el token de tu bot, "
                                "guarda y vuelve a pulsar el botón. Antes, escribe /start a tu bot desde el móvil.")
            TELEGRAM_TXT.touch()
            subprocess.Popen(["notepad.exe", str(TELEGRAM_TXT)])
            return
        avisos = sum(1 for v in tanda if v.get("avisos"))
        if not messagebox.askyesno("Enviar", f"¿Enviar {len(tanda)} vídeos a Telegram?" + (f"\n({avisos} tienen avisos de calidad)" if avisos else "")):
            return
        self.cancelado = False
        self.bloquear(True, "Enviando")
        threading.Thread(target=self._enviar, args=(tanda, lineas), daemon=True).start()

    def _enviar(self, tanda, lineas):
        token, enviados = lineas[0], 0
        try:
            sys.path.insert(0, str(REPO / "caja"))
            import requests
            import telegram_envio
            chat = lineas[1] if len(lineas) > 1 else ""
            if not chat:
                r = requests.get(f"https://api.telegram.org/bot{token}/getUpdates", timeout=30).json()
                chats = [u["message"]["chat"]["id"] for u in r.get("result", []) if u.get("message", {}).get("chat", {}).get("type") == "private"]
                if not chats:
                    raise RuntimeError("No encuentro tu chat. Escribe /start a tu bot y vuelve a pulsar (o pon el chat id en la segunda línea de telegram.txt).")
                chat = str(chats[-1])
                TELEGRAM_TXT.write_text(f"{token}\n{chat}\n", encoding="utf-8")
            os.environ["TELEGRAM_BOT_TOKEN"], os.environ["TELEGRAM_CHAT_ID"] = token, chat
            for v in tanda:
                if self.cancelado:
                    break
                telegram_envio.enviar_video(v["mp4"], v["nombre"] + (" · ⚠ revisar antes de publicar" if v.get("avisos") else ""))
                enviados += 1
                self.after(0, self.escribe, f"📤 enviado {enviados}/{len(tanda)}: {v['nombre']}")
        except Exception as e:  # noqa: BLE001 - el mensaje de requests lleva la URL con el token: se oculta
            self.after(0, self.escribe, "✖ Telegram: " + str(e).replace(token, "***"))
        finally:
            os.environ.pop("TELEGRAM_BOT_TOKEN", None)
            self.after(0, self.bloquear, False)
            self.pon_estado(f"Enviados {enviados} de {len(tanda)}" + (" ✔" if enviados == len(tanda) else " ✖ (mira el registro)"))


if __name__ == "__main__":
    App().mainloop()
