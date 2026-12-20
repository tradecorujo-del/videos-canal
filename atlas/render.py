import json, os, sys, subprocess, glob, math, random
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

V = sys.argv[1]                      # v1_huajiang | v2_theline
ONLY = sys.argv[2:]                  # optional scene ids to render
ROOT = '/home/claude/atlas'
W, H, FPS = 1920, 1080, 30
XF = 0.6                             # crossfade between shots (s)
LEAD, TAIL = 0.25, 0.45              # silence before/after each scene's narration
sc = json.load(open(f'{ROOT}/{V}/scenes.json'))
os.makedirs(f'{ROOT}/{V}/parts', exist_ok=True)
FONT_B = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
for c in ['/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf']:
    if os.path.exists(c): FONT_B = c

def dur_of(p):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]))

OVER = json.load(open(f'{ROOT}/{V}/overlays.json')) if os.path.exists(f'{ROOT}/{V}/overlays.json') else {}

def overlay_img(big, small):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    fb = ImageFont.truetype(FONT_B, 120); fs = ImageFont.truetype(FONT_B, 44)
    x, y = 110, H - 330
    bb = d.textbbox((0, 0), big, font=fb); sb = d.textbbox((0, 0), small, font=fs) if small else (0, 0, 0, 0)
    bw = max(bb[2], sb[2]) + 70
    shade = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(shade)
    sd.rounded_rectangle((x - 35, y - 25, x - 35 + bw, y + 215), 18, fill=(0, 0, 0, 150))
    shade = shade.filter(ImageFilter.GaussianBlur(6))
    im = Image.alpha_composite(im, shade); d = ImageDraw.Draw(im)
    d.rectangle((x - 35, y - 25, x - 27, y + 190), fill=(255, 170, 40, 255))
    d.text((x, y - 10), big, font=fb, fill=(255, 255, 255, 255))
    if small: d.text((x + 4, y + 135), small, font=fs, fill=(255, 196, 90, 255))
    return np.array(im)

def load(p):
    im = cv2.imread(p)
    # cover-fit to 16:9 at a size larger than output for panning headroom
    s = max(W * 1.18 / im.shape[1], H * 1.18 / im.shape[0])
    return cv2.resize(im, (int(im.shape[1] * s), int(im.shape[0] * s)), interpolation=cv2.INTER_LANCZOS4)

def kb_frame(img, t, mode):
    ih, iw = img.shape[:2]
    if mode == 0:   z = 1.0 + 0.10 * t;  cx, cy = 0.5, 0.5          # slow push in
    elif mode == 1: z = 1.10 - 0.10 * t; cx, cy = 0.5, 0.5          # pull out
    elif mode == 2: z = 1.04; cx, cy = 0.40 + 0.20 * t, 0.5         # pan right
    else:           z = 1.04; cx, cy = 0.60 - 0.20 * t, 0.5         # pan left
    cw, ch = W / z * (iw / (W * 1.18)), H / z * (ih / (H * 1.18))
    cw, ch = min(cw, iw), min(ch, ih)
    x0 = np.clip(cx * iw - cw / 2, 0, iw - cw); y0 = np.clip(cy * ih - ch / 2, 0, ih - ch)
    M = np.float32([[W / cw, 0, -x0 * W / cw], [0, H / ch, -y0 * H / ch]])
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

def grade(f):
    # light vignette for documentary feel
    return f

VIG = None
def vignette(f):
    global VIG
    if VIG is None:
        y, x = np.ogrid[:H, :W]
        r = np.sqrt(((x - W / 2) / (W / 2)) ** 2 + ((y - H / 2) / (H / 2)) ** 2)
        VIG = np.clip(1.0 - 0.28 * np.maximum(r - 0.55, 0) ** 1.4, 0.6, 1).astype(np.float32)[..., None]
    return (f.astype(np.float32) * VIG).astype(np.uint8)

rng = random.Random(7)
for si, s in enumerate(sc):
    sid = s['id']
    if ONLY and sid not in ONLY: continue
    out = f'{ROOT}/{V}/parts/{sid}.mp4'
    if os.path.exists(out) and not ONLY: continue
    adur = dur_of(f'{ROOT}/tts/{sid}.mp3')
    D = LEAD + adur + TAIL
    imgs = sorted(glob.glob(f'{ROOT}/imgs/{sid}_*.jpg'))
    # interleave prompts: _0_0, _1_0, _0_1, _1_1 ...
    groups = {}
    for p in imgs: groups.setdefault(p.split('_')[-2], []).append(p)
    order = []
    while any(groups.values()):
        for k in sorted(groups):
            if groups[k]: order.append(groups[k].pop(0))
    if not order: print('NO IMAGES', sid); continue
    n = len(order); seg = (D + XF * (n - 1)) / n
    pics = [load(p) for p in order]; modes = [rng.randrange(4) for _ in order]
    ov = None
    if sid in OVER:
        o = OVER[sid]; ov = (overlay_img(o['big'], o.get('small', '')), o.get('at', 0.6), o.get('len', 5.0))
    tmp = out[:-4] + '.tmp.mp4'
    ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    N = int(round(D * FPS))
    for fi in range(N):
        t = fi / FPS
        k = min(int(t // (seg - XF)), n - 1)
        st = k * (seg - XF); u = (t - st) / seg
        f = kb_frame(pics[k], min(u, 1), modes[k])
        if k + 1 < n and t > st + seg - XF:
            st2 = (k + 1) * (seg - XF); u2 = (t - st2) / seg
            g = kb_frame(pics[k + 1], max(u2, 0), modes[k + 1])
            a = (t - (st + seg - XF)) / XF
            f = cv2.addWeighted(f, 1 - a, g, a, 0)
        f = vignette(f)
        if ov is not None:
            img, at, ln = ov
            if at <= t <= at + ln:
                a = min(1, (t - at) / 0.4, (at + ln - t) / 0.4)
                al = img[..., 3:4].astype(np.float32) / 255 * a
                f = (f * (1 - al) + img[..., :3][..., ::-1] * al).astype(np.uint8)
        ff.stdin.write(f.tobytes())
    ff.stdin.close(); ff.wait()
    if ff.returncode == 0: os.replace(tmp, out); print('ok', sid, round(D, 2), n)
