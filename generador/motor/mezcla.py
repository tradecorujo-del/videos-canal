import sys, os
sys.path.insert(0, os.getcwd())
import json, numpy as np, soundfile as sf
v, sr = sf.read("voz.wav", dtype="float32")
tim = json.load(open("tiempos.json")); T = tim["total"] + 0.6
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
rng = np.random.default_rng(seed)
n = int(T * sr); mus = np.zeros(n, np.float32)
bpm = [96, 88, 104, 92, 100][seed % 5]; beat = 60 / bpm
roots = [[55.0, 55.0, 49.0, 51.91], [58.27, 51.91, 55.0, 49.0], [49.0, 55.0, 46.25, 51.91], [61.74, 55.0, 58.27, 51.91], [55.0, 46.25, 49.0, 51.91]][seed % 5]
pat = [[4, 7, 3, 7, 4, 7, 10, 7], [0, 3, 7, 3, 10, 7, 3, 7], [7, 3, 0, 3, 7, 10, 12, 10], [3, 7, 12, 7, 3, 5, 7, 5], [0, 7, 3, 7, 5, 7, 3, 2]][seed % 5]
for i in range(int(T / beat) + 1):
    st = int(i * beat * sr); ln = int(beat * sr)
    if st >= n: break
    seg = np.arange(min(ln, n - st)) / sr
    f = roots[(i // 8) % 4]
    mus[st:st+len(seg)] += 0.35 * np.sin(2*np.pi*f*seg) * np.exp(-seg * 6)
    fp = f * 4 * 2 ** (pat[i % 8] / 12)
    mus[st:st+len(seg)] += 0.072 * np.sign(np.sin(2*np.pi*fp*seg)) * np.exp(-seg * 14)
    k = int(0.03 * sr)
    if st + k < n:
        mus[st:st+k] += 0.06 * rng.standard_normal(k) * np.exp(-np.arange(k)/sr*120)
mus = mus / np.abs(mus).max() * 0.16
for l in tim["lines"][1:]:
    st = int((l["start"] - 0.12) * sr); k = int(0.35 * sr)
    if st + k > n: continue
    noise = np.convolve(rng.standard_normal(k), np.ones(30)/30, mode="same").astype(np.float32)
    mus[st:st+k] += 0.25 * noise * np.sin(np.linspace(0, np.pi, k)) ** 2
out = mus.copy(); out[:len(v)] += v
sf.write("mezcla.wav", out / np.abs(out).max() * 0.95, sr)
