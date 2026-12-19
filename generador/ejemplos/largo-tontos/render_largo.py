import json, math, random, subprocess, sys, os
sys.path.insert(0, os.getcwd())
from escenas import *
import escenas
from guion import L as GL, LINEAS, SUBS

tim = json.load(open("tiempos.json"))
LINES = tim["lines"]
TOTAL = tim["total"] + 1.0
KEYS = [x[0] for x in GL]

# rango (nº del ranking) activo en cada línea
RANK = []
cur = None
for k in KEYS:
    if k.startswith("cap_"):
        cur = escenas.CAPS[k][0]
    if k.startswith("fin_"):
        cur = None
    RANK.append(cur)

def bounds():
    b = []
    for i, l in enumerate(LINES):
        st = l["start"]
        en = LINES[i + 1]["start"] if i + 1 < len(LINES) else TOTAL
        b.append((i, st, en))
    return b

def chunks_for(i, l):
    txt = SUBS.get(l["key"], LINEAS[i][1])
    words = txt.split()
    groups, cur = [], []
    for w in words:
        cur.append(w)
        if len(" ".join(cur)) >= 20 or w[-1] in ".,:?!»" or len(cur) == 4:
            groups.append(" ".join(cur)); cur = []
    if cur: groups.append(" ".join(cur))
    weights = [len(g) + (5 if g[-1] in ".,:?!" else 0) + (8 if g.endswith("...") else 0) for g in groups]
    tot = sum(weights); out = []; acc = l["start"]
    for g, w in zip(groups, weights):
        d = l["dur"] * w / tot
        out.append((acc, acc + d, g)); acc += d
    return out

CHUNKS = [ch for i, l in enumerate(LINES) for ch in chunks_for(i, l)]

def caption(c, T):
    cur = None
    for a, b, g in CHUNKS:
        if a <= T < b + 0.12:
            cur = (a, g)
    if not cur: return
    a, g = cur
    s = min(1, 0.8 + (T - a) / 0.08 * 0.2)
    c.save(); c.translate(W / 2, 985); c.scale(s, s)
    hi = any(ch.isdigit() for ch in g) or g.isupper()
    size = 66 if len(g) < 22 else 58
    text(c, g, 0, 0, size, (1, 0.88, 0.2) if hi else (1, 1, 1), "Archivo Black", 16)
    c.restore()

def hud(c, rank):
    if rank is None: return
    # abajo a la derecha: tontómetro + insignia con el número
    bx, by = W - 95, H - 95
    x0, y0 = W - 380, H - 262
    rrect(c, x0, y0, 350, 78, 16); rgb(c, (0, 0, 0), 0.5); c.fill()
    text(c, "TONTÓMETRO", x0 + 175, y0 + 20, 24, (1, 1, 1), "Archivo Black", 0)
    lvl = 13 - rank
    for i in range(12):
        col = (0.3 + i * 0.06, 0.85 - i * 0.06, 0.3) if i < lvl else (0.35, 0.35, 0.38)
        rrect(c, x0 + 16 + i * 26.5, y0 + 40, 21, 26, 5); rgb(c, col); c.fill()
    c.save(); c.translate(bx, by)
    c.arc(0, 0, 70, 0, 2 * math.pi); fill_out(c, (0.85, 0.2, 0.25), 7)
    text(c, "Nº", 0, -34, 26, (1, 1, 1), "Anton", 0)
    text(c, str(rank), 0, 12, 64, (1, 1, 1), "Anton", 0)
    c.restore()

def draw_frame(c, i, T, st, en):
    t = T - st; Ld = en - st
    key = KEYS[i]
    c.set_source_rgb(0.1, 0.1, 0.12); c.paint()
    c.save()
    z = 1.0 + 0.05 * (t / Ld)
    if t < 0.15 and key.startswith("cap_"):
        z += 0.1 * (1 - t / 0.15)
    c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2)
    random.seed(i * 7 + 1)
    escenas.S[key](c, t, Ld)
    c.restore()
    g = cairo.RadialGradient(W / 2, H / 2, H * 0.45, W / 2, H / 2, H * 1.0)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.3)
    c.set_source(g); c.rectangle(0, 0, W, H); c.fill()
    if not key.startswith("cap_") and key not in ("cta_like",):
        hud(c, RANK[i])
    caption(c, T)

def render(idxs, stills=None):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(surf)
    os.makedirs("out", exist_ok=True)
    B = bounds()
    if stills is not None:
        for i in idxs:
            _, st, en = B[i]
            T = st + (en - st) * stills
            draw_frame(c, i, T, st, en)
            surf.write_to_png("out/still_%03d.png" % i)
        return
    for i in idxs:
        _, st, en = B[i]
        f0, f1 = round(st * FPS), round(en * FPS)
        dst = "out/seg_%03d.mp4" % i
        if os.path.exists(dst): continue
        tmp = dst + ".tmp.mp4"
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                              "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "23", "-preset", "veryfast",
                              "-tune", "animation", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
        for f in range(f0, f1):
            draw_frame(c, i, f / FPS, st, en)
            surf.flush()
            p.stdin.write(bytes(surf.get_data()))
        p.stdin.close()
        if p.wait() == 0:
            os.replace(tmp, dst)
        print(i, KEYS[i], f1 - f0, flush=True)

if __name__ == "__main__":
    n = len(LINES)
    if sys.argv[1] == "stills":
        frac = float(sys.argv[2]) if len(sys.argv) > 2 else 0.75
        render(range(n), stills=frac)
    elif sys.argv[1] == "part":
        k, m = int(sys.argv[2]), int(sys.argv[3])
        render([i for i in range(n) if i % m == k])
    else:
        render([int(x) for x in sys.argv[1:]])
