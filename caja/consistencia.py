"""Que la voz suene a la misma persona de principio a fin.

El modelo genera cada trozo por separado y a veces cambia de tono o de timbre (medido en un vídeo: de 91 a 198 Hz). Cada trozo se compara
con la grabación de referencia de la voz; si se desvía, se pide otra toma y se queda la que más se parezca.
"""
import math

import numpy as np

TOMAS_MAX = 8
# Límites por voz: (parecido mínimo de timbre, desvío de tono permitido). 1 = idéntico a la referencia.
# rubio: un cambio de voz que se oye midió 0,956 y los trozos buenos 0,972 o más.
# profesor: es más grave y varía más; sus trozos miden 0,962-0,975 y 62-93 Hz con la referencia en 75.
LIMITES = {"rubio": (0.975, 0.10), "profesor": (0.965, 0.15)}


def tono(x, sr):
    """Tono medio de la voz en hercios (0 si no se detecta)."""
    import librosa
    f0, sonoro, _ = librosa.pyin(np.asarray(x, dtype=np.float32), fmin=60, fmax=450, sr=sr)
    f = f0[sonoro & ~np.isnan(f0)]
    return float(np.median(f)) if len(f) else 0.0


class Medidor:
    def __init__(self, modelo, prompt, quien="profesor"):
        """modelo: Qwen3TTSModel ya cargado. prompt: el perfil de voz (lista con un elemento) de perfiles/."""
        self.modelo = modelo
        self.parecido_min, self.tono_tol = LIMITES.get(quien, LIMITES["profesor"])
        item = prompt[0]
        self.huella = item.ref_spk_embedding.float().flatten()
        wavs, sr = modelo.model.speech_tokenizer.decode([{"audio_codes": item.ref_code}])
        self.tono_ref = tono(wavs[0], sr)

    def medir(self, x, sr):
        """Devuelve (vale, distancia, parecido, tono). Cuanto menor la distancia, más se parece a la referencia."""
        import librosa
        import torch
        s = self.modelo.model.speaker_encoder_sample_rate
        y = librosa.resample(np.asarray(x, dtype=np.float32), orig_sr=sr, target_sr=s) if sr != s else x
        e = self.modelo.model.extract_speaker_embedding(audio=y, sr=s).float().flatten()
        parecido = float(torch.nn.functional.cosine_similarity(e, self.huella, dim=0))
        t = tono(x, sr)
        desvio = abs(math.log(t / self.tono_ref)) if t and self.tono_ref else 1.0
        vale = parecido >= self.parecido_min and desvio <= math.log(1 + self.tono_tol)
        distancia = desvio / math.log(1 + self.tono_tol) + max(0.0, 0.99 - parecido) / (0.99 - self.parecido_min)
        return vale, distancia, parecido, t


def elegir_toma(generar, medidor, frase, primera=None, tomas=TOMAS_MAX):
    """generar() -> (audio, sr). Pide tomas hasta que una suene a la voz de referencia; si ninguna llega, devuelve la más parecida."""
    mejor = None
    for n in range(1, tomas + 1):
        audio, sr = primera if (n == 1 and primera is not None) else generar()
        vale, dist, parecido, t = medidor.medir(audio, sr)
        print(f"    toma {n}: parecido {parecido:.3f}, tono {t:.0f} Hz (referencia {medidor.tono_ref:.0f}){' ✔' if vale else ''}", flush=True)
        if mejor is None or dist < mejor[0]:
            mejor = (dist, audio, sr)
        if vale:
            break
    else:
        print(f"  Aviso: ninguna toma de «{frase[:40]}» llegó al objetivo; se usa la más parecida", flush=True)
    return mejor[1], mejor[2]
