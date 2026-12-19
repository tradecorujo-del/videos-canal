import sys, os, json
sys.path.insert(0, os.getcwd())
import numpy as np, soundfile as sf
from guion import L as GL

v, sr = sf.read("voz.wav", dtype="float32")
tim = json.load(open("tiempos.json"))
T = tim["total"] + 1.0
n = int(T * sr)
keys = [x[0] for x in GL]
lines = tim["lines"]

# tramos de música: uno por caso (cambia de semilla en cada tarjeta de capítulo)
cuts = [0.0] + [lines[i]["start"] for i, k in enumerate(keys) if k.startswith("cap_")] + [T]
BPM = [96, 88, 104, 92, 100, 84, 108]
ROOTS = [[55.0, 55.0, 49.0, 51.91], [58.27, 51.91, 55.0, 49.0], [49.0, 55.0, 46.25, 51.91], [61.74, 55.0, 58.27, 51.91], [55.0, 46.25, 49.0, 51.91]]
PAT = [[4, 7, 3, 7, 4, 7, 10, 7], [0, 3, 7, 3, 10, 7, 3, 7], [7, 3, 0, 3, 7, 10, 12, 10], [3, 7, 12, 7, 3, 5, 7, 5], [0, 7, 3, 7, 5, 7, 3, 2]]
mus = np.zeros(n, np.float32)
rng = np.random.default_rng(7)
for si in range(len(cuts) - 1):
    a, b = int(cuts[si] * sr), int(cuts[si + 1] * sr)
    seed = si % 5
    bpm = BPM[si % len(BPM)]; beat = 60 / bpm
    roots, pat = ROOTS[seed], PAT[(si * 2) % 5]
    seg = np.zeros(b - a, np.float32)
    nb = int((b - a) / sr / beat) + 1
    for i in range(nb):
        st = int(i * beat * sr); ln = int(beat * sr)
        if st >= len(seg): break
        tt = np.arange(min(ln, len(seg) - st)) / sr
        f = roots[(i // 8) % 4]
        seg[st:st + len(tt)] += 0.35 * np.sin(2 * np.pi * f * tt) * np.exp(-tt * 6)
        fp = f * 4 * 2 ** (pat[i % 8] / 12)
        seg[st:st + len(tt)] += 0.07 * np.sign(np.sin(2 * np.pi * fp * tt)) * np.exp(-tt * 14)
        k = int(0.03 * sr)
        if st + k < len(seg):
            seg[st:st + k] += 0.06 * rng.standard_normal(k) * np.exp(-np.arange(k) / sr * 120)
    fade = int(0.4 * sr)
    seg[:fade] *= np.linspace(0, 1, fade); seg[-fade:] *= np.linspace(1, 0, fade)
    mus[a:b] += seg
mus = mus / (np.abs(mus).max() + 1e-9) * 0.13

# "whoosh" en cada tarjeta de capítulo
for i, k in enumerate(keys):
    if not k.startswith("cap_"): continue
    st = int((lines[i]["start"] - 0.15) * sr); kk = int(0.5 * sr)
    if st < 0 or st + kk > n: continue
    noise = np.convolve(rng.standard_normal(kk), np.ones(25) / 25, mode="same").astype(np.float32)
    mus[st:st + kk] += 0.35 * noise * np.sin(np.linspace(0, np.pi, kk)) ** 2

out = mus.copy(); out[:len(v)] += v[:n]
sf.write("mezcla.wav", out / np.abs(out).max() * 0.95, sr)
print("ok", round(T, 1))
