import json, os, sys, subprocess
import numpy as np, soundfile as sf

V = sys.argv[1]
ROOT = '/home/claude/atlas'
FPS = 30; SR = 44100; LEAD = 0.25
sc = json.load(open(f'{ROOT}/{V}/scenes.json'))
wd = f'{ROOT}/{V}'

def run(*a): subprocess.run(a, check=True)

# 1) narration: each scene padded to the exact length of its video part
voice = []
for s in sc:
    part = f'{wd}/parts/{s["id"]}.mp4'
    nfr = int(subprocess.check_output(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v:0', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', part]))
    L = int(round(nfr / FPS * SR))
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', f'{ROOT}/tts/{s["id"]}.mp3', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'])
    a = np.frombuffer(raw, np.float32)
    seg = np.zeros(L, np.float32); o = int(LEAD * SR)
    seg[o:o + len(a)] = a[:max(0, L - o)]
    voice.append(seg)
voice = np.concatenate(voice)
N = len(voice)

# 2) ambient score: slow minor chord pad with gentle swells (generated, no samples)
t = np.arange(N) / SR
chords = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]   # Am F C G
CH = 8.0
pad = np.zeros(N, np.float32)
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
for ci in range(int(N / SR / CH) + 2):
    st = int(ci * CH * SR); en = min(N, int((ci + 1) * CH * SR + 3 * SR))
    if st >= N: break
    tt = np.arange(en - st) / SR
    env = np.minimum(1, tt / 2.5) * np.minimum(1, np.maximum(0, (en - st) / SR - tt) / 2.5)
    for m in chords[ci % 4] + [chords[ci % 4][0] - 12]:
        f = hz(m)
        w = np.sin(2 * np.pi * f * tt) + 0.35 * np.sin(2 * np.pi * 2 * f * tt + 0.3) + 0.15 * np.sin(2 * np.pi * 3.01 * f * tt)
        pad[st:en] += (w * env * 0.06).astype(np.float32)
lfo = 0.75 + 0.25 * np.sin(2 * np.pi * t / 23.0)
pad *= lfo.astype(np.float32)
# soften: simple one-pole low-pass
a = 0.08; y = np.empty_like(pad); acc = 0.0
from scipy.signal import lfilter
pad = lfilter([a], [1, -(1 - a)], pad).astype(np.float32)
pad /= (np.abs(pad).max() + 1e-9)
# duck under voice
env = np.abs(voice); k = int(0.3 * SR)
env = np.convolve(env, np.ones(k) / k, mode='same')
duck = 1 - 0.55 * np.clip(env / (env.max() * 0.25 + 1e-9), 0, 1)
music = pad * 0.10 * duck
fade = int(3 * SR); music[:fade] *= np.linspace(0, 1, fade); music[-fade:] *= np.linspace(1, 0, fade)
mix = voice * 0.95 + music
mix /= max(1.0, np.abs(mix).max() / 0.97)
sf.write(f'{wd}/mix.wav', mix, SR)

# 3) join video parts and add sound
with open(f'{wd}/list.txt', 'w') as fh:
    for s in sc: fh.write(f"file 'parts/{s['id']}.mp4'\n")
run('ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{wd}/list.txt', '-c', 'copy', f'{wd}/video_only.mp4')
run('ffmpeg', '-y', '-v', 'error', '-i', f'{wd}/video_only.mp4', '-i', f'{wd}/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-shortest', f'{wd}/master.tmp.mp4')
os.replace(f'{wd}/master.tmp.mp4', f'{wd}/master.mp4')
print('master', N / SR / 60, 'min')
