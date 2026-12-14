import json, io, wave, numpy as np, soundfile as sf
import sys as _s, os as _o; _s.path.insert(0, _o.getcwd())
from piper import PiperVoice, SynthesisConfig
from guion import LINEAS
v = PiperVoice.load(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "..", "modelo", "vits-piper-es_ES-davefx-medium", "es_ES-davefx-medium.onnx"))
cfg = SynthesisConfig(length_scale=0.86)
out, info, t = [], [], 0.0
GAP = 0.18
for key, txt in LINEAS:
    buf = io.BytesIO()
    with wave.open(buf, "wb") as w:
        v.synthesize_wav(txt, w, syn_config=cfg)
    buf.seek(0)
    s, sr = sf.read(buf, dtype="float32")
    nz = np.where(np.abs(s) > 0.01)[0]
    s = s[max(0, nz[0]-200): nz[-1]+800]
    dur = len(s)/sr
    info.append({"key": key, "start": t, "dur": dur})
    out.append(s); out.append(np.zeros(int(GAP*sr), np.float32))
    t += dur + GAP
voz = np.concatenate(out)
voz = voz / np.abs(voz).max() * 0.9
sf.write("voz.wav", voz, sr)
json.dump({"lines": info, "total": t}, open("tiempos.json", "w"), indent=1)
print(round(t, 2))
