import sys as _s, os as _o; _s.path.insert(0, _o.getcwd())
# Voz: Kokoro "em_alex" (elegida por el usuario), con ritmo variable, pausas y tratamiento de locutor.
import json, subprocess, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
from guion import LINEAS

M = _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "..", "modelo")
k = Kokoro(_o.path.join(M, "kokoro-v1.0.onnx"), _o.path.join(M, "voices-v1.0.bin"))
VOZ = "em_alex"

def velocidad(i, key, txt):
    if i == 0:
        return 1.12                      # gancho: con energía
    if key == "cta" or txt.strip().endswith("?"):
        return 1.08
    if "..." in txt:
        return 1.05                      # frases con giro: algo más lentas
    return 1.15

def pausa(txt):
    t = txt.strip()
    if t.endswith("..."):
        return 0.45
    if t.endswith("?"):
        return 0.35
    return 0.22

out, info, t = [], [], 0.0
sr = 24000
for i, item in enumerate(LINEAS):
    key, txt = item[0], item[1]
    sp = item[2] if len(item) > 2 else velocidad(i, key, txt)
    s, sr = k.create(txt, voice=VOZ, speed=sp, lang="es")
    s = np.asarray(s, dtype=np.float32)
    nz = np.where(np.abs(s) > 0.01)[0]
    s = s[max(0, nz[0] - 200): nz[-1] + 800]
    dur = len(s) / sr
    info.append({"key": key, "start": t, "dur": dur})
    gap = pausa(txt)
    out.append(s); out.append(np.zeros(int(gap * sr), np.float32))
    t += dur + gap
voz = np.concatenate(out)
sf.write("voz_raw.wav", voz / np.abs(voz).max() * 0.9, sr)
# cadena de locutor: EQ cálida, compresión y un toque de sala (no cambia la duración útil)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "voz_raw.wav", "-af",
                "highpass=f=70,equalizer=f=180:t=q:w=1:g=2.5,equalizer=f=3200:t=q:w=1.2:g=2,deesser=i=0.4,"
                "acompressor=threshold=-20dB:ratio=3:attack=5:release=80:makeup=3,aecho=0.8:0.5:22|37:0.12|0.08,"
                "loudnorm=I=-16:TP=-1.5", "-ar", str(sr), "voz.wav"], check=True)
json.dump({"lines": info, "total": t}, open("tiempos.json", "w"), indent=1)
print(round(t, 2))
