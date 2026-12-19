import json, subprocess, numpy as np, soundfile as sf, sys, os
sys.path.insert(0, os.getcwd())
from guion import LINEAS
sr = 44100
out, info, t = [], [], 0.0
def pausa(txt):
    s = txt.strip()
    if s.endswith("..."): return 0.45
    if s.endswith("?"): return 0.35
    return 0.25
for i, (key, txt) in enumerate(LINEAS):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", "eleven/l%03d.mp3" % i, "-f", "f32le", "-ac", "1", "-ar", str(sr), "-"], capture_output=True).stdout
    s = np.frombuffer(raw, np.float32).copy()
    nz = np.where(np.abs(s) > 0.008)[0]
    s = s[max(0, nz[0] - 600): nz[-1] + 1500]
    dur = len(s) / sr
    info.append({"key": key, "start": t, "dur": dur})
    gap = pausa(txt)
    out += [s, np.zeros(int(gap * sr), np.float32)]
    t += dur + gap
v = np.concatenate(out)
sf.write("voz_raw.wav", v / np.abs(v).max() * 0.9, sr)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "voz_raw.wav", "-af",
                "highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=5:release=80:makeup=2,loudnorm=I=-16:TP=-1.5",
                "-ar", str(sr), "voz.wav"], check=True)
json.dump({"lines": info, "total": t}, open("tiempos.json", "w"), indent=1)
print(round(t, 1))
