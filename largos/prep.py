# Prepara una carpeta de proyecto para render.py/assemble.py a partir de guion.py
# Uso: python3 prep.py CARPETA PREFIJO ASSETS
#   CARPETA/guion.py  -> S = [(texto, [prompts], overlay|None), ...]
#   ASSETS/tts/{PREFIJO}{NN}.mp3 y ASSETS/img/{PREFIJO}{NN}_{prompt}_{variante}.jpg
import sys, os, json, glob, shutil, subprocess, importlib.util
D, P, A = os.path.abspath(sys.argv[1]), sys.argv[2], os.path.abspath(sys.argv[3])
spec = importlib.util.spec_from_file_location('g', f'{D}/guion.py'); g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
os.makedirs(f'{D}/tts', exist_ok=True); os.makedirs(f'{D}/imgs', exist_ok=True)
dur = lambda p: float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]))
sc, ov = [], {}
for i, s in enumerate(g.S):
    sid = f'{P}{i:02d}'
    shutil.copy(f'{A}/tts/{sid}.mp3', f'{D}/tts/{sid}.mp3')
    for f in glob.glob(f'{A}/img/{sid}_*.jpg'): shutil.copy(f, f'{D}/imgs/')
    d = dur(f'{D}/tts/{sid}.mp3')
    sc.append({'id': sid, 'text': s[0], 'imgs': s[1], 'dur': d})
    if len(s) > 2 and s[2]:
        o = s[2]; ov[sid] = {'big': o['big'], 'small': o.get('small', ''), 'at': round(0.25 + o.get('frac', 0.3) * d, 2), 'len': 5.0}
json.dump(sc, open(f'{D}/scenes.json', 'w'), indent=1, ensure_ascii=False)
json.dump(ov, open(f'{D}/overlays.json', 'w'), indent=1, ensure_ascii=False)
print(len(sc), 'escenas', round(sum(x['dur'] for x in sc) / 60, 2), 'min de voz')
