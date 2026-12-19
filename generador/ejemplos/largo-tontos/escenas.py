import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extra2_h import *
import extra_h as _eh
_lb = _eh.label_box
def label_box(c, x, y, txt, size=70, col=(1, 0.85, 0.15), tcol=OUT, s=1.0, rot=0):
    if not s or s <= 0: return
    _lb(c, x, y, txt, size, col, tcol, s, rot)

# ------------------------------------------------------------------ personajes extra
KINDS["ladron"] = dict(body=(0.2, 0.2, 0.24), hair="cap_black", stripes=False)
KINDS["cliente"] = dict(body=(0.3, 0.55, 0.85), hair="short", hcol=(0.35, 0.22, 0.12))
KINDS["cajera"] = dict(body=(0.9, 0.35, 0.35), hair="bun", hcol=(0.95, 0.75, 0.3))
KINDS["alice"] = dict(body=(0.6, 0.35, 0.75), hair="long", hcol=(0.6, 0.35, 0.15))
KINDS["chaval"] = dict(body=(0.95, 0.6, 0.15), hair="spiky", hcol=(0.12, 0.1, 0.1))
KINDS["santa"] = dict(body=(0.25, 0.45, 0.3), hair="short", hcol=(0.95, 0.95, 0.97), mustache=True, mcol=(0.97, 0.97, 0.98))
KINDS["limpia"] = dict(body=(0.3, 0.6, 0.45), hair="cap")
KINDS["wheeler"] = dict(body=(0.35, 0.38, 0.5), hair="short", hcol=(0.15, 0.1, 0.08))
KINDS["profe"] = dict(body=(0.55, 0.42, 0.3), hair="short", hcol=(0.55, 0.55, 0.58), glasses=True, tie=True)
KINDS["dueno"] = dict(body=(0.25, 0.5, 0.4), hair="slick", hcol=(0.3, 0.2, 0.12))
KINDS["guardia_civil"] = dict(body=(0.25, 0.4, 0.25), hair="cap")
KINDS["fugitivo"] = dict(body=(0.75, 0.2, 0.2), hair="short", hcol=(0.2, 0.15, 0.1))

_old_person = person
def P(c, x, y, s, kind, expr="normal", t=0.0, arms="down", d=1, bob=True, prop=None):
    k = KINDS[kind]
    hair = k.get("hair")
    if hair == "cap_black":
        k = dict(k); KINDS["_tmp"] = dict(k, hair="bald"); kind2 = "_tmp"
    else:
        kind2 = kind
    _old_person(c, x, y, s, kind2, expr, t, arms, d, bob, prop=prop)
    by = y - 150 * s + (math.sin(t * 7 + x) * 5 * s if bob else 0)
    hx, hy, hr = x, by - 140 * s - 70 * s, 95 * s
    if hair == "cap_black":   # gorro negro de ladrón
        c.arc(hx, hy - 12 * s, hr * 1.04, math.pi, 2 * math.pi); c.close_path(); fill_out(c, (0.12, 0.12, 0.14), 8 * s)
        rrect(c, hx - hr * 1.08, hy - 30 * s, hr * 2.16, 30 * s, 12 * s); fill_out(c, (0.22, 0.22, 0.26), 6 * s)
    if kind == "santa":       # barba blanca
        c.move_to(hx - 80 * s, hy + 10 * s)
        c.curve_to(hx - 90 * s, hy + 120 * s, hx + 90 * s, hy + 120 * s, hx + 80 * s, hy + 10 * s)
        c.curve_to(hx + 50 * s, hy + 60 * s, hx - 50 * s, hy + 60 * s, hx - 80 * s, hy + 10 * s)
        fill_out(c, (0.97, 0.97, 0.98), 6 * s)
        line(c, [(hx - 22 * s, hy + 52 * s), (hx + 22 * s, hy + 52 * s)], 6 * s)
    return hx, hy, hr

def sleep_face(c, hx, hy, s, t):
    rgb(c, (1.0, 0.96, 0.9)); c.arc(hx, hy + 5 * s, 80 * s, 0, 2 * math.pi); c.fill()
    for sx in (-1, 1):
        c.arc(hx + sx * 32 * s, hy, 14 * s, 0.1, math.pi - 0.1); rgb(c, OUT); c.set_line_width(6 * s); c.stroke()
    ellipse(c, hx, hy + 45 * s, 12 * s, 9 * s); rgb(c, (0.45, 0.1, 0.15)); c.fill()
    for i in range(3):
        ph = (t * 0.6 + i / 3) % 1
        text(c, "Z", hx + 90 * s + ph * 120 * s, hy - 80 * s - ph * 160 * s, (40 + 30 * ph) * s, (1, 1, 1), "Archivo Black", 6)

def lemon_face(c, hx, hy, s, t):
    # brillo amarillo de zumo en la cara
    c.save(); c.arc(hx, hy, 95 * s, 0, 2 * math.pi); c.clip()
    rgb(c, (1, 0.92, 0.2), 0.35); c.paint()
    for i in range(4):
        ph = (t * 0.8 + i * 0.27) % 1
        ellipse(c, hx - 60 * s + i * 40 * s, hy - 40 * s + ph * 110 * s, 6 * s, 10 * s); rgb(c, (1, 0.95, 0.3)); c.fill()
    c.restore()

def lemon(c, x, y, s, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    ellipse(c, 0, 0, 90, 62); fill_out(c, (1, 0.88, 0.15), 8)
    ellipse(c, 92, 0, 14, 10); fill_out(c, (1, 0.88, 0.15), 6)
    rgb(c, (1, 1, 1), 0.5); ellipse(c, -25, -25, 25, 12); c.fill()
    c.move_to(-20, -60); c.curve_to(10, -110, 60, -100, 70, -80); c.curve_to(40, -70, 10, -65, -20, -60); fill_out(c, (0.3, 0.7, 0.25), 5)
    c.restore()

# ------------------------------------------------------------------ utilidades
def ease(x):
    x = max(0, min(1, x)); return x * x * (3 - 2 * x)

def pop(t, d=0.3):
    t = max(t, 0)
    x = max(0.02, min(1, t / d))
    return 1.0 + 0.18 * math.sin(x * math.pi) if x < 1 else 1.0

def appear(t, at, d=0.3):
    return 0 if t < at else pop(t - at, d)

def floor_room(c, wall=(0.93, 0.86, 0.72), floor=(0.62, 0.42, 0.28), fy=820):
    rgb(c, wall); c.rectangle(0, 0, W, fy); c.fill()
    for i in range(0, W, 160):
        rgb(c, (wall[0] - 0.04, wall[1] - 0.04, wall[2] - 0.04)); c.rectangle(i, 0, 80, fy); c.fill()
    rgb(c, floor); c.rectangle(0, fy, W, H); c.fill()
    line(c, [(0, fy), (W, fy)], 8)

def sky_day(c, t=0):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, 0.45, 0.72, 0.98); g.add_color_stop_rgb(1, 0.82, 0.93, 1)
    c.set_source(g); c.rectangle(0, 0, W, H); c.fill()
    for i, (x, y, s) in enumerate(((200, 150, 1.1), (900, 110, 0.9), (1500, 180, 1.2))):
        cloud(c, (x + t * 12 * (i + 1)) % (W + 300) - 150, y, s)

def sky_night(c, t=0):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, 0.05, 0.06, 0.2); g.add_color_stop_rgb(1, 0.25, 0.2, 0.42)
    c.set_source(g); c.rectangle(0, 0, W, H); c.fill()
    random.seed(3)
    for i in range(70):
        x, y = random.random() * W, random.random() * 600
        a = 0.5 + 0.5 * math.sin(t * 2 + i)
        rgb(c, (1, 1, 0.9), a); c.arc(x, y, 2 + random.random() * 2.5, 0, 2 * math.pi); c.fill()
    c.arc(1650, 150, 70, 0, 2 * math.pi); rgb(c, (1, 0.97, 0.8)); c.fill()

def shop(c, x, y, w, h, label, col=(0.97, 0.92, 0.82), sign=(0.85, 0.2, 0.25), night=False, awning=True):
    c.rectangle(x, y - h, w, h); fill_out(c, col)
    if awning:
        n = int(w / 70)
        for i in range(n):
            c.move_to(x + i * w / n, y - h + 40); c.line_to(x + (i + 1) * w / n, y - h + 40)
            c.line_to(x + (i + 1) * w / n, y - h + 110); c.curve_to(x + (i + .5) * w / n, y - h + 140, x + (i + .5) * w / n, y - h + 140, x + i * w / n, y - h + 110)
            c.close_path(); fill_out(c, sign if i % 2 == 0 else (1, 1, 1), 5)
    rrect(c, x + w / 2 - min(w * 0.4, 300), y - h - 80, min(w * 0.8, 600), 90, 18); fill_out(c, sign, 7)
    text(c, label, x + w / 2, y - h - 35, 60, (1, 1, 1), "Anton", 0)
    for i in range(2):
        rrect(c, x + 40 + i * (w - 300), y - h + 170, 220, 170, 10)
        fill_out(c, (1, 0.9, 0.5) if night else (0.65, 0.85, 1), 6)
    rrect(c, x + w / 2 - 70, y - 230, 140, 230, 8); fill_out(c, (0.5, 0.3, 0.2), 7)

def ground(c, y=860, col=(0.55, 0.56, 0.6)):
    rgb(c, col); c.rectangle(0, y, W, H); c.fill(); line(c, [(0, y), (W, y)], 8)
    rgb(c, (0.75, 0.76, 0.78)); c.rectangle(0, y, W, 40); c.fill(); line(c, [(0, y + 40), (W, y + 40)], 5)

def counter(c, x0, x1, y=640, col=(0.85, 0.45, 0.3)):
    c.rectangle(x0, y, x1 - x0, 260); fill_out(c, col)
    c.rectangle(x0 - 15, y - 25, x1 - x0 + 30, 40); fill_out(c, (0.97, 0.95, 0.9))

def register(c, x, y, s=1.0, t=0, open_=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -110, -150, 220, 150, 14); fill_out(c, (0.35, 0.38, 0.45), 7)
    rrect(c, -80, -230, 160, 80, 10); fill_out(c, (0.2, 0.22, 0.26), 7)
    rgb(c, (0.4, 1, 0.5)); text(c, "$$$", 0, -190, 40, (0.4, 1, 0.5), "Archivo Black", 0)
    if open_ > 0:
        c.rectangle(-100, -10, 200, 60 * open_); fill_out(c, (0.45, 0.48, 0.55), 6)
    c.restore()

def phone(c, x, y, s, t, ring=False):
    c.save(); c.translate(x, y); c.scale(s, s)
    if ring and int(t * 6) % 2 == 0: c.rotate(0.12)
    rrect(c, -60, -110, 120, 220, 20); fill_out(c, (0.15, 0.15, 0.2), 7)
    rrect(c, -48, -90, 96, 160, 8); rgb(c, (0.5, 0.8, 1)); c.fill()
    c.restore()

def tag(c, txt, sub=None, t=1, x=90, y=80):
    s = pop(t, 0.35)
    c.save(); c.translate(x, y); c.scale(s, s)
    c.select_font_face("Anton", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(52); w = c.text_extents(txt)[4] + 80
    rrect(c, 0, 0, w, 80, 16); fill_out(c, (1, 1, 1), 7)
    rgb(c, (0.85, 0.2, 0.25)); c.arc(32, 40, 14, 0, 2 * math.pi); c.fill()
    text(c, txt, 56, 40, 52, OUT, "Anton", 0, "l")
    if sub:
        rrect(c, 0, 92, 190, 60, 14); fill_out(c, (1, 0.85, 0.15), 6)
        text(c, sub, 95, 122, 44, OUT, "Anton", 0)
    c.restore()

def bubble(c, x, y, lines_, size=54, t=1, w=None, tail="l", col=(1, 1, 1)):
    if not t or t <= 0: return
    s = t
    c.save(); c.translate(x, y); c.scale(s, s)
    c.select_font_face("Archivo Black"); c.set_font_size(size)
    ww = w or max(c.text_extents(l)[4] for l in lines_) + 80
    hh = len(lines_) * size * 1.25 + 50
    rrect(c, -ww / 2, -hh / 2, ww, hh, 36); fill_out(c, col, 8)
    tx = -ww * 0.25 if tail == "l" else ww * 0.25
    c.move_to(tx - 30, hh / 2 - 4); c.line_to(tx + (-60 if tail == "l" else 60), hh / 2 + 70); c.line_to(tx + 40, hh / 2 - 4); c.close_path()
    fill_out(c, col, 8)
    rgb(c, col); c.rectangle(tx - 26, hh / 2 - 14, 62, 16); c.fill()
    for i, l in enumerate(lines_):
        text(c, l, 0, -hh / 2 + 25 + size * 0.62 + i * size * 1.25, size, OUT, "Archivo Black", 0)
    c.restore()

def big_title(c, l1, l2=None, t=1, y=300, col=(1, 0.85, 0.15), size=110):
    s = pop(t, 0.3)
    c.save(); c.translate(W / 2, y); c.scale(s, s)
    text(c, l1, 0, 0, size, (1, 1, 1), "Anton", 16)
    if l2: text(c, l2, 0, size * 1.05, size, col, "Anton", 16)
    c.restore()

def rays(c, t, col=(1, 0.8, 0.2), col2=(1, 0.7, 0.1), cx=None, cy=None):
    cx = W / 2 if cx is None else cx; cy = H / 2 if cy is None else cy
    rgb(c, col2); c.rectangle(0, 0, W, H); c.fill()
    n = 18
    for i in range(n):
        a0 = t * 0.15 + i * 2 * math.pi / n
        c.move_to(cx, cy); c.arc(cx, cy, 2000, a0, a0 + math.pi / n); c.close_path(); rgb(c, col); c.fill()

def stamp(c, x, y, txt, t, col=(0.85, 0.12, 0.15), size=90, rot=-0.15):
    if t < 0: return
    s = 1 + max(0, 0.6 - t * 3)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.select_font_face("Anton"); c.set_font_size(size); w = c.text_extents(txt)[4] + 60
    rrect(c, -w / 2, -size * 0.75, w, size * 1.5, 14); rgb(c, col); c.set_line_width(12); c.stroke()
    text(c, txt, 0, 0, size, col, "Anton", 0)
    c.restore()

def bill(c, x, y, s, rot=0, val="200", face_=True, col=(0.72, 0.88, 0.62), fake=False, t=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -260, -120, 520, 240, 14); fill_out(c, col, 8)
    rrect(c, -235, -97, 470, 194, 8); rgb(c, (0.3, 0.5, 0.3)); c.set_line_width(4); c.stroke()
    for sx in (-1, 1):
        text(c, val, sx * 175, -60, 54 if len(val) < 4 else 30, (0.2, 0.4, 0.2), "Anton", 0)
        text(c, val, sx * 175, 62, 54 if len(val) < 4 else 30, (0.2, 0.4, 0.2), "Anton", 0)
    c.arc(0, 0, 80, 0, 2 * math.pi); fill_out(c, (0.85, 0.95, 0.8), 5)
    if face_:
        c.arc(0, 8, 46, 0, 2 * math.pi); fill_out(c, (1, 0.94, 0.86), 4)
        c.arc(0, -8, 48, math.pi * 1.1, math.pi * 1.9); c.close_path(); fill_out(c, (0.55, 0.55, 0.58), 4)
        for sx in (-1, 1):
            ellipse(c, sx * 16, 4, 4, 6); rgb(c, OUT); c.fill()
        c.move_to(-14, 26); c.curve_to(-5, 34, 5, 34, 14, 26); rgb(c, OUT); c.set_line_width(4); c.stroke()
    if fake:
        text(c, "¡DE BROMA!", 0, 90, 26, (0.85, 0.2, 0.2), "Archivo Black", 0)
    c.restore()

def screen_frame(c, x, y, w, h, col=(0.15, 0.16, 0.2)):
    rrect(c, x - 20, y - 20, w + 40, h + 40, 26); fill_out(c, col, 9)
    rrect(c, x, y, w, h, 10); fill_out(c, (0.97, 0.98, 1), 5)

def social_post(c, x, y, w, kind="ladron", name="Perfil", body=None, shares=None, t=0, likes=True):
    h = 520
    rrect(c, x, y, w, h, 20); fill_out(c, (1, 1, 1), 6)
    rgb(c, (0.25, 0.4, 0.75)); c.rectangle(x + 4, y + 4, w - 8, 70); c.fill()
    text(c, "redsocial", x + 30, y + 40, 40, (1, 1, 1), "Archivo Black", 0, "l")
    c.arc(x + 70, y + 140, 45, 0, 2 * math.pi); fill_out(c, (0.85, 0.9, 1), 5)
    text(c, name, x + 135, y + 140, 42, OUT, "Archivo Black", 0, "l")
    if body:
        for i, l in enumerate(body):
            text(c, l, x + 40, y + 230 + i * 60, 40, (0.2, 0.2, 0.25), "Archivo Black", 0, "l")
    if shares is not None:
        rrect(c, x + 30, y + h - 100, w - 60, 70, 14); fill_out(c, (0.93, 0.95, 1), 4)
        text(c, "Compartido %s veces" % shares, x + w / 2, y + h - 65, 42, (0.25, 0.4, 0.75), "Archivo Black", 0)

def tv(c, x, y, w, h, t, inner, label="NOTICIAS"):
    rrect(c, x - 30, y - 30, w + 60, h + 60, 30); fill_out(c, (0.22, 0.22, 0.26), 9)
    c.save(); rrect(c, x, y, w, h, 12); c.clip()
    inner(c)
    rgb(c, (0.85, 0.15, 0.2)); c.rectangle(x, y + h - 80, w, 80); c.fill()
    text(c, label, x + 30, y + h - 40, 44, (1, 1, 1), "Anton", 0, "l")
    c.restore()
    line(c, [(x + w / 2 - 80, y + h + 30), (x + w / 2 - 120, y + h + 110)], 10)
    line(c, [(x + w / 2 + 80, y + h + 30), (x + w / 2 + 120, y + h + 110)], 10)

def police_line(c, t, xs=(300, 900, 1500), y=860, s=0.75):
    for i, x in enumerate(xs):
        police_car(c, x, y, s, t + i, 1 if i % 2 == 0 else -1)

def lights(c, t, x, y):
    on = int(t * 6) % 2
    c.arc(x, y, 160, 0, 2 * math.pi)
    rgb(c, (1, 0.2, 0.2) if on else (0.2, 0.4, 1), 0.18); c.fill()

def donut(c, x, y, s, col=(0.95, 0.45, 0.65)):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.arc(0, 0, 60, 0, 2 * math.pi); fill_out(c, (0.85, 0.6, 0.3), 6)
    c.arc(0, -4, 50, 0, 2 * math.pi); rgb(c, col); c.fill()
    c.arc(0, 0, 20, 0, 2 * math.pi); fill_out(c, (1, 1, 1), 5)
    random.seed(int(x))
    for i in range(8):
        a = random.random() * 6.28; r = 30 + random.random() * 12
        line(c, [(math.cos(a) * r, math.sin(a) * r), (math.cos(a) * r + 6, math.sin(a) * r + 6)], 5, random.choice([(1, 1, 1), (0.3, 0.7, 1), (1, 0.9, 0.2)]))
    c.restore()

def donut_box(c, x, y, s, t=0, n=12):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -330, -120, 660, 240, 18); fill_out(c, (1, 0.95, 0.85), 8)
    for i in range(n):
        cx = -250 + (i % 6) * 100; cy = -50 + (i // 6) * 100
        donut(c, cx, cy, 0.75, [(0.95, 0.45, 0.65), (0.45, 0.25, 0.15), (1, 0.95, 0.95)][i % 3])
    c.restore()

def bird(c, x, y, s, t, col=(0.95, 0.8, 0.2)):
    c.save(); c.translate(x, y); c.scale(s, s)
    ellipse(c, 0, 0, 55, 40); fill_out(c, col, 6)
    c.arc(45, -30, 28, 0, 2 * math.pi); fill_out(c, (0.85, 0.15, 0.15), 6)
    c.move_to(70, -32); c.line_to(95, -24); c.line_to(70, -18); c.close_path(); fill_out(c, (0.95, 0.75, 0.55), 4)
    c.arc(50, -36, 5, 0, 2 * math.pi); rgb(c, OUT); c.fill()
    wv = math.sin(t * 14) * 20
    c.move_to(-10, -10); c.line_to(-60, -40 - wv); c.line_to(10, 10); c.close_path(); fill_out(c, (0.2, 0.2, 0.22), 5)
    c.restore()

def cage(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.arc(0, -120, 130, math.pi, 2 * math.pi); rgb(c, OUT); c.set_line_width(8); c.stroke()
    for i in range(-4, 5):
        line(c, [(i * 30, -120 - math.sqrt(max(0, 130 ** 2 - (i * 30) ** 2))), (i * 30, 100)], 5)
    c.rectangle(-140, 100, 280, 30); fill_out(c, (0.5, 0.3, 0.2), 6)
    bird(c, 0, 0, 1.0, t)
    c.restore()

def dni(c, x, y, s, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -300, -190, 600, 380, 26); fill_out(c, (0.75, 0.85, 0.95), 9)
    rgb(c, (0.85, 0.2, 0.25)); c.rectangle(-296, -186, 592, 70); c.fill()
    text(c, "DNI", -240, -150, 56, (1, 0.85, 0.15), "Anton", 0, "l")
    rrect(c, -260, -90, 200, 250, 12); fill_out(c, (0.92, 0.92, 0.95), 6)
    c.arc(-160, 0, 55, 0, 2 * math.pi); fill_out(c, (1, 0.94, 0.86), 5)
    for sx in (-1, 1):
        ellipse(c, -160 + sx * 20, -5, 5, 7); rgb(c, OUT); c.fill()
    c.move_to(-180, 25); c.curve_to(-170, 33, -150, 33, -140, 25); rgb(c, OUT); c.set_line_width(4); c.stroke()
    ellipse(c, -160, 130, 85, 40); fill_out(c, (0.45, 0.45, 0.6), 5)
    for i in range(5):
        rrect(c, -20, -70 + i * 50, 260 - i * 30, 22, 8); rgb(c, (0.35, 0.4, 0.55)); c.fill()
    c.restore()

def polaroid(c, x, y, s, rot=0, inner=None):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -170, -200, 340, 400, 8); fill_out(c, (0.99, 0.99, 0.97), 7)
    c.rectangle(-140, -170, 280, 280); fill_out(c, (0.75, 0.78, 0.85), 5)
    if inner: inner(c)
    c.restore()

def bank_front(c, x, y, w, h, label="BANCO", night=False):
    c.rectangle(x, y - h, w, h); fill_out(c, (0.95, 0.92, 0.85))
    c.move_to(x - 30, y - h); c.line_to(x + w / 2, y - h - 150); c.line_to(x + w + 30, y - h); c.close_path(); fill_out(c, (0.9, 0.86, 0.78))
    text(c, label, x + w / 2, y - h - 55, 64, (0.18, 0.32, 0.58), "Anton", 0)
    for i in range(4):
        cx = x + 60 + i * (w - 120) / 3
        c.rectangle(cx - 22, y - h + 30, 44, h - 60); fill_out(c, (0.98, 0.96, 0.9), 6)
    rrect(c, x + w / 2 - 80, y - 260, 160, 260, 10); fill_out(c, (0.3, 0.25, 0.22), 7)

def cam(c, x, y, s, t, d=1):
    c.save(); c.translate(x, y); c.scale(s * d, s); c.rotate(0.15 * math.sin(t * 0.8))
    line(c, [(0, 0), (0, 60)], 10)
    rrect(c, -40, 50, 170, 80, 14); fill_out(c, (0.9, 0.9, 0.92), 7)
    c.arc(135, 90, 28, 0, 2 * math.pi); fill_out(c, (0.2, 0.2, 0.25), 6)
    if int(t * 2) % 2 == 0:
        c.arc(-15, 70, 9, 0, 2 * math.pi); rgb(c, (1, 0.1, 0.1)); c.fill()
    c.restore()

def excavator(c, x, y, s, t, d=1):
    c.save(); c.translate(x, y); c.scale(s * d, s)
    rrect(c, -260, -90, 420, 90, 40); fill_out(c, (0.25, 0.25, 0.28), 8)
    for i in range(5):
        c.arc(-210 + i * 90, -45, 30, 0, 2 * math.pi); fill_out(c, (0.45, 0.45, 0.5), 5)
    rrect(c, -230, -260, 330, 170, 16); fill_out(c, (1, 0.78, 0.1), 8)
    rrect(c, -80, -360, 170, 120, 14); fill_out(c, (1, 0.78, 0.1), 8)
    rrect(c, -60, -340, 130, 80, 8); rgb(c, (0.6, 0.85, 1)); c.fill()
    a = -0.4 + 0.25 * math.sin(t * 3)
    c.save(); c.translate(100, -220); c.rotate(a)
    rrect(c, 0, -30, 300, 60, 25); fill_out(c, (1, 0.78, 0.1), 8)
    c.translate(300, 0); c.rotate(0.9 - a)
    rrect(c, 0, -25, 200, 50, 22); fill_out(c, (1, 0.78, 0.1), 8)
    c.move_to(200, -60); c.line_to(290, -20); c.line_to(260, 70); c.line_to(170, 40); c.close_path(); fill_out(c, (0.4, 0.4, 0.45), 8)
    c.restore(); c.restore()

def speedboat(c, x, y, s, t):
    c.save(); c.translate(x, y + math.sin(t * 4) * 6); c.scale(s, s)
    c.move_to(-220, -40); c.line_to(220, -40); c.line_to(170, 40); c.line_to(-200, 40); c.close_path(); fill_out(c, (0.95, 0.95, 1), 8)
    rgb(c, (0.85, 0.15, 0.2)); c.rectangle(-200, -10, 390, 18); c.fill()
    c.move_to(-60, -40); c.line_to(0, -110); c.line_to(80, -110); c.line_to(100, -40); c.close_path(); fill_out(c, (0.6, 0.85, 1), 7)
    c.restore()

def dome(c, x, y, r, t, hole=0.0):
    c.save()
    c.arc(x, y, r, math.pi, 2 * math.pi); c.close_path(); fill_out(c, (0.97, 0.97, 0.99), 9)
    for i in range(1, 6):
        c.arc(x, y, r, math.pi, 2 * math.pi); c.save(); c.scale(1, 1)
        c.restore()
        line(c, [(x - r + i * r / 3, y), (x - r + i * r / 3 + (i - 3) * 20, y - math.sqrt(max(0, r ** 2 - (-r + i * r / 3) ** 2)) + 5)], 4, (0.75, 0.75, 0.8))
    for i in range(12):
        a = math.pi + (i + 0.5) * math.pi / 12
        px, py = x + math.cos(a) * r, y + math.sin(a) * r
        line(c, [(px, py), (px + math.cos(a) * 90, py + math.sin(a) * 90)], 10, (1, 0.8, 0.15))
    if hole > 0:
        c.arc(x - r * 0.55, y - 80, 90 * hole, 0, 2 * math.pi); fill_out(c, (0.2, 0.18, 0.2), 7)
    c.restore()

def vitrine(c, x, y, s, t, real=True, shatter=0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.rectangle(-140, 0, 280, 220); fill_out(c, (0.2, 0.2, 0.28), 8)
    rrect(c, -160, -260, 320, 260, 10); rgb(c, (0.75, 0.9, 1), 0.35); c.fill_preserve(); rgb(c, OUT); c.set_line_width(8); c.stroke()
    diamond(c, 0, -110, 1.6, t, (0.6, 0.9, 1) if real else (0.8, 0.85, 0.9))
    if shatter > 0:
        for i in range(10):
            a = i * 0.63
            line(c, [(0, -130), (math.cos(a) * 160 * shatter, -130 + math.sin(a) * 120 * shatter)], 4, (1, 1, 1))
    c.restore()

def bin_(c, x, y, s, open_=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -70, -200, 140, 200, 12); fill_out(c, (0.2, 0.45, 0.3), 7)
    c.save(); c.translate(-80, -200); c.rotate(-open_ * 1.2)
    rrect(c, 0, -20, 160, 30, 10); fill_out(c, (0.15, 0.35, 0.22), 7)
    c.restore()
    c.arc(-45, 0, 22, 0, 2 * math.pi); fill_out(c, (0.2, 0.2, 0.2), 5)
    c.restore()

def mop(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(0.3 * math.sin(t * 5))
    line(c, [(0, -260), (0, 0)], 12, (0.6, 0.4, 0.2))
    for i in range(-3, 4):
        line(c, [(0, 0), (i * 15, 50)], 10, (0.9, 0.9, 0.85))
    c.restore()

def handcuffs(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    for sx in (-1, 1):
        c.arc(sx * 70, 0, 50, 0, 2 * math.pi); rgb(c, (0.7, 0.72, 0.78)); c.set_line_width(18); c.stroke_preserve()
        rgb(c, OUT); c.set_line_width(4); c.stroke()
    line(c, [(-20, 0), (20, 0)], 10, (0.6, 0.62, 0.68))
    c.restore()

def ac_unit(c, x, y, s, t, on=True):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -220, -60, 440, 120, 24); fill_out(c, (0.97, 0.97, 0.99), 8)
    for i in range(4):
        line(c, [(-180, 20 + i * 8), (180, 20 + i * 8)], 3, (0.7, 0.7, 0.75))
    if on:
        c.arc(170, -25, 10, 0, 2 * math.pi); rgb(c, (0.2, 0.9, 0.4)); c.fill()
        for i in range(4):
            ph = (t * 0.8 + i / 4) % 1
            c.move_to(-150 + i * 100, 70 + ph * 160)
            c.curve_to(-170 + i * 100, 90 + ph * 160, -130 + i * 100, 110 + ph * 160, -150 + i * 100, 130 + ph * 160)
            rgb(c, (0.6, 0.85, 1), 1 - ph); c.set_line_width(6); c.stroke()
    c.restore()

def bed(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -360, -120, 720, 120, 20); fill_out(c, (0.95, 0.6, 0.75), 8)
    rrect(c, -380, -260, 60, 260, 14); fill_out(c, (0.6, 0.4, 0.25), 8)
    rrect(c, 320, -180, 60, 180, 14); fill_out(c, (0.6, 0.4, 0.25), 8)
    rrect(c, -310, -170, 170, 70, 30); fill_out(c, (1, 1, 1), 7)
    c.restore()

def jail(c, t):
    for i in range(14):
        x = 60 + i * 140
        rrect(c, x, -20, 30, H + 40, 14); fill_out(c, (0.55, 0.58, 0.64), 6)
    rrect(c, -20, 120, W + 40, 34, 14); fill_out(c, (0.5, 0.53, 0.6), 6)

def chart_dk(c, x, y, w, h, t, prog=1.0):
    rrect(c, x - 40, y - 60, w + 80, h + 130, 24); fill_out(c, (1, 1, 1), 8)
    line(c, [(x, y), (x, y + h), (x + w, y + h)], 7)
    text(c, "CONFIANZA", x - 10, y - 25, 38, OUT, "Archivo Black", 0, "l")
    text(c, "LO QUE SABES DE VERDAD", x + w, y + h + 40, 34, OUT, "Archivo Black", 0, "r")
    pts = []
    n = 60
    for i in range(int(n * prog) + 1):
        u = i / n
        v = 0.95 * math.exp(-((u - 0.12) ** 2) / 0.006) + 0.6 * (1 / (1 + math.exp(-(u - 0.7) * 10))) * (u > 0.25) + 0.15 * u
        v = min(v, 1.0)
        pts.append((x + u * w, y + h - v * h * 0.9))
    if len(pts) > 1:
        line(c, pts, 10, (0.85, 0.2, 0.25))
    if prog > 0.2:
        lemon(c, x + 0.12 * w, y + h - 0.98 * h * 0.9 - 70, 0.55, 0.2)

# ------------------------------------------------------------------ ESCENAS
S = {}
def sc(name):
    def deco(f):
        S[name] = f; return f
    return deco

# ---------- GANCHO
@sc("hook_limon")
def _(c, t, L):
    sky_day(c, t)
    bank_front(c, 260, 860, 1400, 560)
    ground(c)
    cam(c, 1500, 330, 1.2, t, -1)
    hx, hy, hr = P(c, 760, 900, 1.05, "wheeler", "smug", t, "hold", 1, prop=lambda c, x, y, s: lemon(c, x, y, 0.6 * s / 1.05, -0.4))
    lemon_face(c, hx, hy, 1.05, t)
    if t > 1.2:
        label_box(c, 1250, 260, "SIN MÁSCARA", 70, (1, 0.85, 0.15), OUT, pop(t - 1.2), -0.06)

@sc("hook_camara")
def _(c, t, L):
    def inner(c):
        rgb(c, (0.12, 0.14, 0.16)); c.paint()
        P(c, 960, 980, 1.25, "wheeler", "smug", t)
        rgb(c, (0.6, 1, 0.6), 0.08); c.paint()
        text(c, "CAM 01   REC", 220, 170, 50, (1, 0.25, 0.25), "Archivo Black", 0, "l")
    tv(c, 260, 110, 1400, 680, t, inner, "SE BUSCA")
    if t > L * 0.55:
        stamp(c, 1450, 260, "¡VISTO!", t - L * 0.55, size=110)

@sc("hook_ranking")
def _(c, t, L):
    rays(c, t, (0.95, 0.35, 0.3), (0.85, 0.25, 0.25))
    for i in range(9):
        x = 180 + i * 195
        k = ["cliente", "alice", "chaval", "chaval", "banda1", "ladron", "fugitivo", "santa", "ladron"][i]
        a = appear(t, 0.8 + i * 0.25)
        if a:
            c.save(); c.translate(x, 860); c.scale(a, a); c.translate(-x, -860)
            P(c, x, 860, 0.62, k, "confused", t + i)
            text(c, str(10 - i), x, 920, 60, (1, 0.85, 0.15), "Anton", 10)
            c.restore()
    big_title(c, "Nº 1:", "EL DEL LIMÓN", min(t, 1), 200, size=100)

@sc("hook_tontometro")
def _(c, t, L):
    rays(c, t, (0.35, 0.55, 0.95), (0.28, 0.45, 0.85))
    cx, cy = W / 2, 760
    c.arc(cx, cy, 420, math.pi, 2 * math.pi); fill_out(c, (1, 1, 1), 10)
    for i in range(10):
        a0 = math.pi + i * math.pi / 10
        c.move_to(cx, cy); c.arc(cx, cy, 380, a0, a0 + math.pi / 10 - 0.02); c.close_path()
        rgb(c, (0.3 + i * 0.07, 0.85 - i * 0.07, 0.3)); c.fill()
    c.arc(cx, cy, 200, 0, 2 * math.pi); rgb(c, (1, 1, 1)); c.fill()
    p = min(1, t / (L * 0.8))
    a = math.pi + p * math.pi * (1.02 + 0.03 * math.sin(t * 40))
    line(c, [(cx, cy), (cx + math.cos(a) * 360, cy + math.sin(a) * 360)], 16, OUT)
    c.arc(cx, cy, 30, 0, 2 * math.pi); fill_out(c, (0.85, 0.2, 0.25), 6)
    text(c, "TONTÓMETRO", cx, cy - 110, 80, OUT, "Anton", 0)
    if p > 0.95:
        burst(c, cx + 330, cy - 280, 120, (1, 0.85, 0.15))
        text(c, "¡BOOM!", cx + 330, cy - 280, 60, (0.85, 0.2, 0.2), "Anton", 0)

# ---------- tarjeta de capítulo
def chapter(c, t, L, n, l1, l2, art):
    bgs = {12: ((0.3, 0.65, 0.45), (0.25, 0.55, 0.38)), 11: ((0.55, 0.4, 0.8), (0.45, 0.32, 0.7)), 10: ((0.3, 0.65, 0.45), (0.25, 0.55, 0.38)), 9: ((0.55, 0.4, 0.8), (0.45, 0.32, 0.7)), 8: ((0.25, 0.3, 0.6), (0.2, 0.24, 0.5)),
           7: ((0.3, 0.6, 0.3), (0.24, 0.5, 0.25)), 6: ((0.3, 0.45, 0.75), (0.24, 0.37, 0.65)), 5: ((0.85, 0.3, 0.25), (0.75, 0.22, 0.2)),
           4: ((0.95, 0.55, 0.65), (0.85, 0.45, 0.55)), 3: ((0.2, 0.55, 0.35), (0.75, 0.2, 0.2)), 2: ((0.3, 0.45, 0.85), (0.24, 0.37, 0.75)),
           1: ((1, 0.85, 0.2), (0.95, 0.72, 0.1))}
    a, b = bgs[n]
    rays(c, t, a, b)
    s = pop(t, 0.35)
    c.save(); c.translate(520, 520); c.scale(s, s); c.rotate(-0.05)
    c.arc(0, 0, 300, 0, 2 * math.pi); fill_out(c, (1, 1, 1), 12)
    text(c, "Nº", 0, -150, 80, OUT, "Anton", 0)
    text(c, str(n), 0, 40, 300 if n < 10 else 250, (0.85, 0.2, 0.25), "Anton", 14)
    c.restore()
    s2 = appear(t, 0.35)
    if s2:
        c.save(); c.translate(1300, 300); c.scale(s2, s2)
        text(c, l1, 0, 0, 92, (1, 1, 1), "Anton", 14)
        text(c, l2, 0, 105, 92, (1, 0.9, 0.2), "Anton", 14)
        c.restore()
    a3 = appear(t, 0.7)
    if a3:
        c.save(); c.translate(1300, 760); c.scale(a3, a3); c.translate(-1300, -760)
        art(c, 1300, 760, t)
        c.restore()

CAPS = {
 "cap_bush": (12, "EL BILLETE", "DE 200 DÓLARES", lambda c, x, y, t: bill(c, x, y, 0.75, 0.05 * math.sin(t * 3))),
 "cap_millon": (11, "EL BILLETE", "DE UN MILLÓN", lambda c, x, y, t: bill(c, x, y, 0.75, -0.05, "1.000.000", True, (0.75, 0.82, 0.95), True)),
 "cap_sueno": (10, "EL LADRÓN", "MÁS CANSADO", lambda c, x, y, t: (bed(c, x, y + 120, 0.8), sleep_face(c, x - 180, y - 20, 0.8, t))),
 "cap_maria": (9, "EL QUE LLAMÓ", "A LA POLICÍA", lambda c, x, y, t: phone(c, x, y, 1.2, t, True)),
 "cap_clev": (8, "LA NOTA", "MÁS SINCERA", lambda c, x, y, t: paper_note(c, x, y, 1.0, t)),
 "cap_domo": (7, "EL ROBO DEL SIGLO", "QUE SALIÓ FATAL", lambda c, x, y, t: diamond(c, x, y, 3.2, t)),
 "cap_insta": (6, "EL ATRACADOR", "INFLUENCER", lambda c, x, y, t: insta_phone(c, x, y, 1.0, t)),
 "cap_dni": (5, "EL LADRÓN", "QUE DEJÓ EL DNI", lambda c, x, y, t: dni(c, x, y, 0.55, 0.08)),
 "cap_donut": (4, "EL FUGITIVO", "DE LOS DÓNUTS", lambda c, x, y, t: donut_box(c, x, y, 0.65, t)),
 "cap_navi": (3, "EL ATRACADOR", "NAVIDEÑO", lambda c, x, y, t: [money(c, x - 150 + i * 150, y + math.sin(t * 3 + i) * 30, 1.4, 0.3 * i) for i in range(3)]),
 "cap_face": (2, "EL LADRÓN", "ENGANCHADO A LAS REDES", lambda c, x, y, t: phone(c, x, y, 1.2, t)),
 "cap_limon": (1, "EL HOMBRE", "DEL LIMÓN", lambda c, x, y, t: lemon(c, x, y, 1.4, 0.2 * math.sin(t * 2))),
}
for _k, (_n, _a, _b, _f) in CAPS.items():
    S[_k] = (lambda n, a, b, f: (lambda c, t, L: chapter(c, t, L, n, a, b, f)))(_n, _a, _b, _f)

# ---------- 10 BUSH
def fastfood_inside(c, t):
    floor_room(c, (0.98, 0.88, 0.75), (0.85, 0.3, 0.3))
    rrect(c, 360, 80, 1200, 200, 20); fill_out(c, (0.25, 0.25, 0.3), 8)
    for i, (n, p) in enumerate((("HELADO", "2$"), ("BURGER", "3$"), ("PATATAS", "1$"))):
        text(c, n, 520 + i * 440, 150, 52, (1, 0.9, 0.3), "Anton", 0)
        text(c, p, 520 + i * 440, 225, 52, (1, 1, 1), "Anton", 0)

@sc("bush_entra")
def _(c, t, L):
    sky_day(c, t); ground(c)
    shop(c, 520, 860, 900, 520, "HELADOS & BURGERS", sign=(0.85, 0.2, 0.25))
    x = -150 + ease(t / (L * 0.8)) * 900
    P(c, x, 900, 0.85, "cliente", "smug", t)
    tag(c, "KENTUCKY, EE. UU.", "2001", t)

@sc("bush_paga")
def _(c, t, L):
    fastfood_inside(c, t)
    counter(c, 1000, 1800)
    register(c, 1500, 615, 1.0, t)
    P(c, 1300, 640, 0.75, "cajera", "happy", t)
    P(c, 560, 940, 1.0, "cliente", "smug", t, "hold", 1, prop=lambda c, x, y, s: bill(c, x + 120, y - 20, 0.45, -0.2) if t > L * 0.45 else None)
    if t > 0.5: label_box(c, 960, 420, "PEDIDO: 2 $", 64, (1, 1, 1), OUT, appear(t, 0.5), 0.04)

@sc("bush_noexiste")
def _(c, t, L):
    rays(c, t, (0.95, 0.95, 0.98), (0.88, 0.9, 0.95))
    bills = [("1", 0), ("5", 1), ("10", 2), ("20", 3), ("50", 4), ("100", 5)]
    for v, i in bills:
        bill(c, 260 + (i % 3) * 420, 260 + (i // 3) * 300, 0.6, 0.0, v)
    a = appear(t, L * 0.35)
    if a:
        c.save(); c.translate(1600, 640); c.scale(a, a)
        bill(c, 0, 0, 0.7, 0.08, "200", False, (0.88, 0.88, 0.88))
        line(c, [(-200, -150), (200, 150)], 22, (0.85, 0.15, 0.2)); line(c, [(200, -150), (-200, 150)], 22, (0.85, 0.15, 0.2))
        c.restore()
        text(c, "NO EXISTE", 1600, 870, 80, (0.85, 0.15, 0.2), "Anton", 12)

@sc("bush_billete")
def _(c, t, L):
    rays(c, t, (0.75, 0.9, 0.65), (0.65, 0.82, 0.55))
    s = 1.5 + 0.1 * t / L
    bill(c, W / 2, H / 2 - 30, s, 0.03 * math.sin(t * 2))
    if t > L * 0.4:
        label_box(c, W / 2, 110, "LA CARA DEL PRESIDENTE", 60, (1, 1, 1), OUT, appear(t, L * 0.4), 0)

@sc("bush_brocoli")
def _(c, t, L):
    rays(c, t, (0.75, 0.9, 0.65), (0.65, 0.82, 0.55))
    c.save(); c.translate(W / 2, 470); c.scale(1.6, 1.6)
    rrect(c, -260, -120, 520, 240, 14); fill_out(c, (0.72, 0.88, 0.62), 8)
    c.rectangle(-120, -50, 240, 100); fill_out(c, (1, 1, 1), 5)
    c.move_to(-130, -50); c.line_to(0, -95); c.line_to(130, -50); c.close_path(); fill_out(c, (1, 1, 1), 5)
    for i in range(5):
        c.rectangle(-95 + i * 45, -40, 14, 80); rgb(c, (0.85, 0.85, 0.85)); c.fill()
    # pozo de petróleo
    line(c, [(170, 90), (200, -40), (230, 90)], 5); line(c, [(150, -30), (250, -50)], 6)
    c.restore()
    a = appear(t, L * 0.25)
    if a:
        c.save(); c.translate(560, 760); c.scale(a, a)
        line(c, [(0, 0), (0, 150)], 12, (0.5, 0.3, 0.2))
        rrect(c, -230, -90, 460, 110, 14); fill_out(c, (1, 1, 1), 8)
        text(c, "NOS GUSTA EL BRÓCOLI", 0, -35, 40, (0.2, 0.5, 0.2), "Archivo Black", 0)
        c.restore()
    a2 = appear(t, L * 0.6)
    if a2:
        label_box(c, 1450, 820, "POZO DE PETRÓLEO", 56, (0.2, 0.2, 0.22), (1, 1, 1), a2, 0.05)

@sc("bush_cajera")
def _(c, t, L):
    fastfood_inside(c, t)
    counter(c, 200, 1700)
    hold = t > L * 0.55
    P(c, 960, 640, 1.0, "cajera", "happy" if hold else "normal", t, "hold" if hold else "down", 1, prop=lambda c, x, y, s: bill(c, x + 60, y - 40, 0.45, 0.1))
    if not hold:
        bill(c, 960, 600, 0.45, 0.05)
    if hold:
        stamp(c, 1500, 300, "ACEPTADO", t - L * 0.55, (0.15, 0.6, 0.25))

@sc("bush_cambio")
def _(c, t, L):
    fastfood_inside(c, t)
    counter(c, 1000, 1800)
    register(c, 1500, 615, 1.0, t, 1)
    P(c, 1300, 640, 0.75, "cajera", "happy", t, "hold", -1)
    P(c, 520, 940, 1.0, "cliente", "happy", t, "up")
    for i in range(int(min(12, t * 4))):
        ph = (t * 0.7 + i * 0.13) % 1
        money(c, 1150 - ph * 600, 450 + math.sin(ph * 3) * 80 - ph * 50, 0.8, ph * 4 + i)
    label_box(c, 820, 200, "CAMBIO: 198 $", 70, (0.55, 0.85, 0.5), OUT, appear(t, 0.4), -0.04)

@sc("bush_poli")
def _(c, t, L):
    floor_room(c, (0.75, 0.8, 0.9), (0.45, 0.45, 0.5))
    desk(c, 960, 900, 1.2)
    P(c, 700, 860, 1.0, "poli", "confused", t, "hold", 1, prop=lambda c, x, y, s: bill(c, x + 70, y - 30, 0.35, -0.1))
    qmark(c, 1280, 330, 1.4, t)
    label_box(c, 1350, 560, "¿FALSIFICACIÓN?", 60, (1, 1, 1), OUT, appear(t, 0.3), 0.05)
    if t > L * 0.5:
        stamp(c, 1350, 720, "NO EXISTE", t - L * 0.5)

@sc("bush_nota")
def _(c, t, L):
    fastfood_inside(c, t)
    register(c, 960, 760, 2.2, t, 0.6)
    c.save(); c.translate(960, 280); c.rotate(-0.05)
    a = appear(t, 0.6)
    c.scale(a or 0.001, a or 0.001)
    rrect(c, -320, -80, 640, 160, 30); fill_out(c, (1, 0.85, 0.15), 9)
    text(c, "PREMIO TONTO:", 0, -25, 54, OUT, "Anton", 0)
    text(c, "LA CAJA REGISTRADORA", 0, 40, 54, OUT, "Anton", 0)
    c.restore()

# ---------- 9 MILLÓN
def store_inside(c, t):
    floor_room(c, (0.92, 0.95, 0.98), (0.7, 0.72, 0.76))
    for i in range(5):
        x = 80 + i * 380
        c.rectangle(x, 120, 300, 520); fill_out(c, (0.85, 0.85, 0.88), 7)
        for j in range(4):
            line(c, [(x, 230 + j * 120), (x + 300, 230 + j * 120)], 6)
            random.seed(i * 10 + j)
            for k in range(5):
                rrect(c, x + 15 + k * 56, 160 + j * 120, 44, 66, 6)
                fill_out(c, random.choice([(0.9, 0.3, 0.3), (0.3, 0.6, 0.9), (1, 0.8, 0.2), (0.4, 0.75, 0.4)]), 4)

def cart(c, x, y, s, full=True):
    c.save(); c.translate(x, y); c.scale(s, s)
    if full:
        random.seed(5)
        for i in range(9):
            rrect(c, -180 + (i % 4) * 85, -330 + (i // 4) * -50 + 40, 80, 100, 10)
            fill_out(c, random.choice([(0.9, 0.3, 0.3), (0.3, 0.6, 0.9), (1, 0.8, 0.2), (0.4, 0.75, 0.4)]), 5)
    c.move_to(-220, -260); c.line_to(200, -260); c.line_to(160, -60); c.line_to(-180, -60); c.close_path()
    rgb(c, (0.8, 0.82, 0.86), 0.7); c.fill_preserve(); rgb(c, OUT); c.set_line_width(8); c.stroke()
    line(c, [(200, -260), (260, -330)], 8)
    for x in (-150, 130):
        c.arc(x, -20, 26, 0, 2 * math.pi); fill_out(c, (0.3, 0.3, 0.35), 6)
    c.restore()

@sc("millon_intro")
def _(c, t, L):
    rays(c, t, (0.75, 0.82, 0.95), (0.65, 0.72, 0.88))
    bill(c, 600, 520, 0.9, -0.1)
    a = appear(t, L * 0.4)
    if a:
        c.save(); c.translate(1350, 520); c.scale(a * 1.2, a * 1.2)
        bill(c, 0, 0, 1.0, 0.08, "1.000.000", True, (0.75, 0.82, 0.95))
        c.restore()
    text(c, "→", 960, 520, 160, (1, 1, 1), "Archivo Black", 14)

@sc("millon_carro")
def _(c, t, L):
    store_inside(c, t)
    x = 300 + ease(t / L) * 900
    cart(c, x + 260, 930, 1.0)
    P(c, x, 930, 1.0, "alice", "happy", t, "hold", 1)
    tag(c, "GEORGIA, EE. UU.", "2004", t)
    label_box(c, 1550, 300, "1.675 $", 80, (1, 1, 1), OUT, appear(t, L * 0.6), 0.05)

@sc("millon_saca")
def _(c, t, L):
    store_inside(c, t)
    counter(c, 1000, 1850, 660, (0.3, 0.5, 0.8))
    register(c, 1650, 635, 0.9, t)
    P(c, 1350, 660, 0.75, "cajera", "normal", t)
    show = t > L * 0.45
    P(c, 600, 940, 1.05, "alice", "smug", t, "hold" if show else "down", 1,
      prop=lambda c, x, y, s: bill(c, x + 120, y - 60, 0.5, -0.15, "1.000.000", True, (0.75, 0.82, 0.95)))
    if show:
        burst(c, 820, 360, 90, (1, 0.85, 0.15)); text(c, "¡TA-CHÁN!", 820, 360, 40, OUT, "Anton", 0)

@sc("millon_tesoro")
def _(c, t, L):
    rays(c, t, (0.95, 0.95, 0.98), (0.88, 0.9, 0.95))
    bill(c, 700, 520, 1.2, -0.05, "1.000.000", True, (0.75, 0.82, 0.95), True)
    a = appear(t, L * 0.4)
    if a:
        c.save(); c.translate(1450, 480); c.scale(a, a)
        shop(c, -250, 280, 500, 360, "RECUERDOS", sign=(0.2, 0.6, 0.85), awning=False)
        c.restore()

@sc("millon_cajera")
def _(c, t, L):
    store_inside(c, t)
    counter(c, 300, 1650, 660, (0.3, 0.5, 0.8))
    P(c, 960, 660, 1.0, "cajera", "confused" if t < L * 0.5 else "smug", t, "hold", 1,
      prop=lambda c, x, y, s: magnifier(c, x + 40, y - 40, 0.6))
    bill(c, 960, 600, 0.5, 0.05, "1.000.000", True, (0.75, 0.82, 0.95))
    if t > L * 0.35: stamp(c, 1450, 280, "FALSO", t - L * 0.35)

@sc("millon_tarjetas")
def _(c, t, L):
    rays(c, t, (0.6, 0.4, 0.8), (0.5, 0.32, 0.7))
    for i in range(2):
        a = appear(t, 0.2 + i * 0.4)
        if a:
            c.save(); c.translate(650 + i * 560, 460); c.scale(a, a); c.rotate(-0.08 + i * 0.16)
            rrect(c, -230, -140, 460, 280, 26); fill_out(c, [(1, 0.5, 0.3), (0.3, 0.8, 0.6)][i], 9)
            text(c, "REGALO", 0, -60, 70, (1, 1, 1), "Anton", 8)
            text(c, ["1,16 $", "1,16 $"][i], 0, 55, 70, OUT, "Anton", 0)
            c.restore()
    if t > L * 0.6:
        label_box(c, 960, 850, "TOTAL: 2,32 $", 90, (1, 0.85, 0.15), OUT, appear(t, L * 0.6), -0.03)

@sc("millon_otravez")
def _(c, t, L):
    store_inside(c, t)
    counter(c, 1000, 1850, 660, (0.3, 0.5, 0.8))
    P(c, 1400, 660, 0.8, "cajera", "confused", t)
    P(c, 600, 940, 1.05, "alice", "happy", t, "hold", 1,
      prop=lambda c, x, y, s: bill(c, x + 120, y - 60, 0.5, -0.15, "1.000.000", True, (0.75, 0.82, 0.95)))
    bubble(c, 650, 220, ["¿Y SI ME LO", "CAMBIAS?"], 60, appear(t, 0.3))

@sc("millon_bolso")
def _(c, t, L):
    store_inside(c, t)
    police_car(c, 1600, 950, 0.8, t, -1)
    lights(c, t, 1600, 720)
    P(c, 1150, 940, 1.0, "poli", "smug", t, "hold", -1)
    P(c, 600, 940, 1.0, "alice", "scared", t)
    for i in range(2):
        a = appear(t, L * 0.4 + i * 0.4)
        if a:
            c.save(); c.translate(860 + i * 120, 380 - i * 60); c.scale(a, a)
            bill(c, 0, 0, 0.4, 0.2 - i * 0.3, "1.000.000", True, (0.75, 0.82, 0.95)); c.restore()
    label_box(c, 960, 140, "+2 BILLETES DE UN MILLÓN", 60, (1, 1, 1), OUT, appear(t, L * 0.4), 0)

@sc("millon_marido")
def _(c, t, L):
    floor_room(c, (0.75, 0.8, 0.9), (0.45, 0.45, 0.5))
    P(c, 520, 900, 1.0, "alice", "happy", t, "wave")
    bubble(c, 650, 200, ["ME LOS DIO", "MI MARIDO"], 56, appear(t, 0.2))
    a = appear(t, L * 0.45)
    if a:
        c.save(); c.translate(1400, 470); c.scale(a, a)
        rrect(c, -260, -300, 520, 600, 20); fill_out(c, (1, 0.97, 0.85), 8)
        text(c, "SE BUSCA", 0, -230, 70, (0.85, 0.2, 0.2), "Anton", 0)
        c.arc(0, -20, 140, 0, 2 * math.pi); fill_out(c, (0.85, 0.85, 0.88), 6)
        text(c, "?", 0, -20, 200, OUT, "Anton", 0)
        text(c, "PARADERO:", 0, 190, 50, OUT, "Anton", 0)
        text(c, "DESCONOCIDO", 0, 250, 50, OUT, "Anton", 0)
        c.restore()

@sc("millon_cambio")
def _(c, t, L):
    rays(c, t, (0.55, 0.85, 0.5), (0.45, 0.75, 0.4))
    random.seed(2)
    for i in range(30):
        ph = (t * 0.35 + random.random()) % 1
        money(c, random.random() * W, -80 + ph * 1200, 1.0, ph * 6 + i)
    c.save(); c.translate(W / 2, 470); s = pop(t, 0.4); c.scale(s, s)
    rrect(c, -560, -130, 1120, 260, 40); fill_out(c, (1, 1, 1), 10)
    text(c, "CAMBIO ESPERADO:", 0, -50, 64, OUT, "Anton", 0)
    text(c, "998.325 $", 0, 60, 110, (0.15, 0.55, 0.25), "Anton", 0)
    c.restore()

# ---------- 8 SUEÑO
def house_night(c, t, lit=False):
    sky_night(c, t)
    rgb(c, (0.18, 0.2, 0.3)); c.rectangle(0, 860, W, H); c.fill()
    c.rectangle(560, 420, 800, 440); fill_out(c, (0.85, 0.75, 0.6))
    c.move_to(520, 430); c.line_to(960, 170); c.line_to(1400, 430); c.close_path(); fill_out(c, (0.6, 0.25, 0.2))
    for i, x in enumerate((640, 1120)):
        rrect(c, x, 520, 160, 140, 8); fill_out(c, (1, 0.9, 0.5) if (lit and i == 1) else (0.25, 0.3, 0.5), 6)
    rrect(c, 900, 640, 120, 220, 8); fill_out(c, (0.45, 0.28, 0.18), 7)

def bedroom(c, t):
    floor_room(c, (0.65, 0.75, 0.95), (0.55, 0.4, 0.3))
    rrect(c, 1400, 200, 300, 260, 10); fill_out(c, (0.15, 0.18, 0.35), 8)
    c.arc(1550, 300, 40, 0, 2 * math.pi); rgb(c, (1, 0.97, 0.8)); c.fill()

@sc("sueno_entra")
def _(c, t, L):
    house_night(c, t)
    x = 200 + ease(t / (L * 0.8)) * 620
    P(c, x, 900, 0.85, "ladron", "smug", t, "hold", 1, prop=lambda c, x, y, s: toolbox(c, x + 20, y + 40, 0.6))
    tag(c, "TAILANDIA", "2021", t)
    label_box(c, 1600, 140, "2:00 AM", 70, (1, 1, 1), OUT, appear(t, 0.5), 0.04)

@sc("sueno_cansado")
def _(c, t, L):
    sky_night(c, t)
    rgb(c, (0.2, 0.22, 0.32)); c.rectangle(0, 860, W, H); c.fill()
    for i in range(5):
        x = (i * 420 - t * 120) % (W + 400) - 200
        c.rectangle(x, 520, 300, 340); fill_out(c, (0.75, 0.68, 0.58))
        c.move_to(x - 20, 530); c.line_to(x + 150, 400); c.line_to(x + 320, 530); c.close_path(); fill_out(c, (0.55, 0.25, 0.2))
    P(c, 960, 920, 0.95, "ladron", "sad", t)
    label_box(c, 960, 160, "BATERÍA: 1%", 70, (0.95, 0.3, 0.3), (1, 1, 1), appear(t, L * 0.5), 0)

@sc("sueno_aire")
def _(c, t, L):
    bedroom(c, t)
    bed(c, 640, 880, 1.2)
    ac_unit(c, 960, 140, 1.0, t, t > L * 0.35)
    if t < L * 0.65:
        P(c, 1250, 900, 0.95, "ladron", "happy", t, "up" if t > L * 0.35 else "down")
    else:
        c.save(); c.translate(560, 680); c.rotate(-1.57)
        P(c, 0, 0, 0.8, "ladron", "normal", t, "down", 1, False); c.restore()
        sleep_face(c, 410, 660, 0.8, t)

@sc("sueno_siesta")
def _(c, t, L):
    bedroom(c, t)
    bed(c, 960, 880, 1.6)
    c.save(); c.translate(860, 610); c.rotate(-1.57)
    P(c, 0, 0, 1.05, "ladron", "normal", t, "down", 1, False); c.restore()
    sleep_face(c, 660, 590, 1.05, t)
    ac_unit(c, 960, 140, 1.0, t)
    toolbox(c, 1600, 860, 1.0)
    label_box(c, 1500, 360, "EN MITAD DEL ROBO", 64, (1, 0.85, 0.15), OUT, appear(t, L * 0.3), 0.05)

@sc("sueno_dueno")
def _(c, t, L):
    bedroom(c, t)
    rgb(c, (1, 0.95, 0.7), 0.3); c.paint()
    bed(c, 700, 880, 1.2)
    c.save(); c.translate(630, 660); c.rotate(-1.57)
    P(c, 0, 0, 0.8, "ladron", "normal", t, "down", 1, False); c.restore()
    sleep_face(c, 480, 640, 0.8, t)
    ac_unit(c, 700, 140, 0.9, t)
    rrect(c, 1350, 260, 300, 560, 8); fill_out(c, (0.45, 0.28, 0.18), 8)
    if t > L * 0.35:
        P(c, 1500, 880, 1.0, "dueno", "scared" if t > L * 0.6 else "confused", t, "down", -1)
    if t > L * 0.6: qmark(c, 1650, 280, 1.2, t)

@sc("sueno_poli")
def _(c, t, L):
    rays(c, t, (0.25, 0.3, 0.6), (0.2, 0.24, 0.5))
    P(c, 960, 960, 1.25, "poli", "smug", t, "hip")
    stamp(c, 960, 180, "¡ERA POLICÍA!", t - L * 0.3, (1, 0.85, 0.15), 110, 0)

@sc("sueno_despiertan")
def _(c, t, L):
    bedroom(c, t)
    bed(c, 960, 900, 1.3)
    awake = t > L * 0.45
    if awake:
        P(c, 900, 760, 0.85, "ladron", "scared", t, "up")
    else:
        c.save(); c.translate(860, 680); c.rotate(-1.57)
        P(c, 0, 0, 0.85, "ladron", "normal", t, "down", 1, False); c.restore()
        sleep_face(c, 700, 660, 0.85, t)
    for i, x in enumerate((300, 1600, 1350)):
        P(c, x, 920, 0.85, "poli", "smug", t + i, "hip" if i else "mega", 1 if x < 960 else -1)
    if awake: qmark(c, 1060, 260, 1.1, t)

@sc("sueno_nota")
def _(c, t, L):
    house_night(c, t, True)
    stamp(c, 960, 140, "CASA DEL POLICÍA", t - 0.3, (1, 0.85, 0.15), 80, 0)
    a = appear(t, L * 0.5)
    if a:
        c.save(); c.translate(1500, 600); c.scale(a, a)
        bubble(c, 0, 0, ["ZZZ..."], 70, 1); c.restore()

@sc("cta_like")
def _(c, t, L):
    rays(c, t, (0.95, 0.3, 0.3), (0.85, 0.22, 0.22))
    s = pop(t, 0.35)
    c.save(); c.translate(700, 500); c.scale(s * 1.4, s * 1.4)
    rrect(c, -150, -150, 300, 300, 50); fill_out(c, (1, 1, 1), 10)
    c.move_to(-80, 0); c.line_to(-30, 0); c.line_to(-30, 110); c.line_to(-80, 110); c.close_path(); fill_out(c, (0.2, 0.45, 0.9), 7)
    c.move_to(-30, 0); c.line_to(10, -90); c.curve_to(40, -100, 50, -60, 40, -20); c.line_to(100, -20)
    c.curve_to(130, -15, 130, 20, 110, 30); c.line_to(95, 110); c.line_to(-30, 110); c.close_path(); fill_out(c, (0.2, 0.45, 0.9), 7)
    c.restore()
    a = appear(t, 0.6)
    if a:
        c.save(); c.translate(1300, 500); c.scale(a, a)
        rrect(c, -330, -90, 660, 180, 40); fill_out(c, (0.95, 0.15, 0.15), 10)
        text(c, "SUSCRÍBETE", 0, 0, 90, (1, 1, 1), "Anton", 0)
        c.restore()
    P(c, 1700, 1000, 0.6, "chaval", "happy", t, "wave", -1)

# ---------- 7 MARIHUANA
def gas_station(c, t):
    sky_day(c, t); ground(c)
    shop(c, 700, 860, 1000, 480, "MARKET 24H", sign=(0.2, 0.55, 0.35), awning=False)
    for x in (260, 470):
        rrect(c, x - 50, 560, 100, 300, 14); fill_out(c, (0.85, 0.2, 0.25), 7)
        rrect(c, x - 35, 600, 70, 60, 8); fill_out(c, (0.6, 0.85, 1), 5)

@sc("maria_logica")
def _(c, t, L):
    floor_room(c, (0.9, 0.88, 0.95), (0.6, 0.45, 0.35))
    P(c, 600, 900, 1.0, "cliente", "sad", t, "hold", 1, prop=lambda c, x, y, s: phone(c, x + 20, y - 40, 0.6, t))
    bubble(c, 700, 220, ["¡ME HAN ROBADO!"], 56, appear(t, 0.3))
    if t > L * 0.5:
        a = appear(t, L * 0.5)
        c.save(); c.translate(1400, 500); c.scale(a, a)
        c.arc(0, 0, 220, 0, 2 * math.pi); fill_out(c, (1, 1, 1), 10)
        text(c, "ILEGAL", 0, 0, 90, (0.85, 0.15, 0.2), "Anton", 0)
        line(c, [(-155, 155), (155, -155)], 18, (0.85, 0.15, 0.2))
        c.restore()

@sc("maria_llama")
def _(c, t, L):
    gas_station(c, t)
    P(c, 1300, 920, 0.9, "chaval", "sad", t, "hold", -1, prop=lambda c, x, y, s: phone(c, x - 10, y - 40, 0.55, t))
    tag(c, "ALABAMA, EE. UU.", "2019", t)
    label_box(c, 1450, 260, "LLAMANDO A EMERGENCIAS...", 50, (1, 1, 1), OUT, appear(t, L * 0.4), 0.03)

@sc("maria_denuncia")
def _(c, t, L):
    rays(c, t, (0.3, 0.6, 0.3), (0.24, 0.5, 0.25))
    P(c, 520, 980, 1.1, "chaval", "sad", t, "hold", 1, prop=lambda c, x, y, s: phone(c, x + 20, y - 40, 0.6, t))
    bubble(c, 1250, 360, ["ME HAN ROBADO", "LA MARÍA.", "¿ME AYUDÁIS?"], 66, appear(t, 0.3), tail="l")

@sc("maria_llegan")
def _(c, t, L):
    gas_station(c, t)
    p = ease(t / (L * 0.6))
    police_car(c, -300 + p * 700, 950, 0.85, t)
    police_car(c, W + 300 - p * 600, 950, 0.85, t, -1)
    lights(c, t, -300 + p * 700, 720)
    if t > L * 0.6:
        P(c, 700, 940, 0.9, "poli", "smug", t, "hip")
        P(c, 1250, 940, 0.9, "poli", "smug", t, "hip", -1)
    label_box(c, 960, 140, "+ AGENTES DE NARCÓTICOS", 60, (1, 0.85, 0.15), OUT, appear(t, L * 0.5), 0)

@sc("maria_coca")
def _(c, t, L):
    gas_station(c, t)
    P(c, 700, 940, 1.0, "poli", "smug", t, "hold", 1, prop=lambda c, x, y, s: magnifier(c, x + 60, y - 40, 0.7))
    P(c, 1250, 940, 1.0, "chaval", "scared", t, "up", -1)
    if t > L * 0.45:
        a = appear(t, L * 0.45)
        c.save(); c.translate(960, 300); c.scale(a, a)
        rrect(c, -90, -70, 180, 140, 14); rgb(c, (1, 1, 1), 0.9); c.fill_preserve(); rgb(c, OUT); c.set_line_width(7); c.stroke()
        text(c, "?!", 0, 0, 80, (0.85, 0.2, 0.2), "Anton", 0)
        c.restore()

@sc("maria_detenido")
def _(c, t, L):
    gas_station(c, t)
    police_car(c, 1450, 950, 0.9, t, -1); lights(c, t, 1450, 700)
    P(c, 800, 940, 1.0, "chaval", "sad", t)
    handcuffs(c, 800, 690, 0.7)
    stamp(c, 960, 200, "DETENIDO: ÉL", t - 0.4)

@sc("maria_sheriff")
def _(c, t, L):
    floor_room(c, (0.82, 0.75, 0.6), (0.5, 0.35, 0.25))
    P(c, 560, 920, 1.1, "falsopoli", "smug", t, "mega")
    bubble(c, 1250, 360, ["ENCANTADOS DE", "INVESTIGARLO", "POR ÉL"], 62, appear(t, L * 0.3))

@sc("maria_nota")
def _(c, t, L):
    jail(c, t)
    rgb(c, (0.4, 0.42, 0.5)); c.rectangle(0, 0, W, H); c.fill()
    P(c, 960, 960, 1.15, "chaval", "sad", t)
    jail(c, t)
    label_box(c, 960, 160, "SIN HIERBA Y SIN LIBERTAD", 64, (1, 0.85, 0.15), OUT, appear(t, 0.4), 0)

# ---------- 6 CÚPULA
def london(c, t, morning=True):
    sky_day(c, t)
    rgb(c, (0.3, 0.55, 0.35)); c.rectangle(0, 700, W, 120); c.fill()
    g = cairo.LinearGradient(0, 800, 0, H); g.add_color_stop_rgb(0, 0.3, 0.5, 0.75); g.add_color_stop_rgb(1, 0.2, 0.35, 0.6)
    c.set_source(g); c.rectangle(0, 800, W, H); c.fill(); line(c, [(0, 800), (W, 800)], 7)
    for i in range(8):
        x = (i * 260 + t * 40) % (W + 200) - 100
        line(c, [(x, 860 + (i % 3) * 60), (x + 90, 860 + (i % 3) * 60)], 5, (0.6, 0.8, 1))

@sc("domo_excavadora")
def _(c, t, L):
    london(c, t)
    dome(c, 1150, 720, 560, t, hole=ease((t - L * 0.5) * 3))
    p = ease(t / (L * 0.55))
    excavator(c, -200 + p * 700, 720, 0.75, t)
    if t > L * 0.5:
        burst(c, 610, 600, 140, (1, 0.85, 0.2)); text(c, "¡CRASH!", 610, 600, 60, (0.85, 0.2, 0.2), "Anton", 0)
    tag(c, "LONDRES", "2000", t)

@sc("domo_objetivo")
def _(c, t, L):
    rgb(c, (0.12, 0.12, 0.2)); c.paint()
    for i in range(6):
        c.move_to(960, -50); c.line_to(700 + i * 100, 900); c.line_to(760 + i * 100, 900); c.close_path()
        rgb(c, (1, 1, 0.9), 0.05); c.fill()
    vitrine(c, 960, 620, 1.3, t)
    for i, x in enumerate((360, 560, 1360, 1560)):
        P(c, x, 980, 0.8, ["banda1", "banda2", "banda1", "banda2"][i], "smug", t + i, "hip", 1 if x < 960 else -1)
        c.save(); hx = x; hy = 980 - 0.8 * 360
        rrect(c, hx - 80, hy - 40, 160, 60, 20); fill_out(c, (0.1, 0.1, 0.12), 5); c.restore()
    label_box(c, 960, 110, "200 MILLONES DE LIBRAS", 70, (0.6, 0.9, 1), OUT, appear(t, L * 0.3), 0)

@sc("domo_plan")
def _(c, t, L):
    rgb(c, (0.15, 0.3, 0.55)); c.paint()
    for i in range(0, W, 80):
        line(c, [(i, 0), (i, H)], 2, (0.3, 0.5, 0.8))
    for j in range(0, H, 80):
        line(c, [(0, j), (W, j)], 2, (0.3, 0.5, 0.8))
    steps = [("1. EXCAVADORA", lambda x, y: excavator(c, x, y + 120, 0.35, t)),
             ("2. VITRINA", lambda x, y: vitrine(c, x, y + 60, 0.55, t)),
             ("3. LANCHA", lambda x, y: speedboat(c, x, y + 40, 0.7, t))]
    for i, (lab, f) in enumerate(steps):
        a = appear(t, 0.2 + i * L * 0.25)
        if a:
            x = 360 + i * 600
            c.save(); c.translate(x, 520); c.scale(a, a); c.translate(-x, -520)
            rrect(c, x - 250, 260, 500, 460, 24); fill_out(c, (1, 1, 1), 8)
            f(x, 440)
            text(c, lab, x, 660, 52, OUT, "Anton", 0)
            c.restore()
            if i < 2: text(c, "→", x + 300, 520, 110, (1, 1, 1), "Archivo Black", 12)
    big_title(c, "EL PLAN", None, 1, 140, size=100)

@sc("domo_vigilados")
def _(c, t, L):
    london(c, t)
    dome(c, 1200, 720, 480, t)
    c.save(); c.translate(380, 560)
    rrect(c, -200, -160, 400, 320, 20); fill_out(c, (0.95, 0.95, 0.95), 8)
    P(c, 0, 160, 0.55, "poli", "smug", t, "hold", 1, prop=lambda c, x, y, s: magnifier(c, x + 40, y - 30, 0.4))
    c.restore()
    if t > L * 0.45:
        a = appear(t, L * 0.45)
        c.save(); c.translate(1250, 330); c.scale(a, a)
        rrect(c, -330, -150, 660, 300, 30); fill_out(c, (1, 1, 1), 8)
        diamond(c, -150, 0, 2.2, t, (0.8, 0.85, 0.9))
        text(c, "COPIA", 110, -30, 80, (0.85, 0.2, 0.2), "Anton", 0)
        text(c, "DE CRISTAL", 110, 50, 50, OUT, "Anton", 0)
        c.restore()

@sc("domo_limpiadores")
def _(c, t, L):
    floor_room(c, (0.9, 0.9, 0.95), (0.7, 0.72, 0.78))
    vitrine(c, 1650, 700, 0.8, t)
    for i, x in enumerate((350, 800, 1250)):
        P(c, x, 900, 0.95, "limpia", "smug", t + i, "hold", 1, prop=lambda c, xx, yy, s: mop(c, xx + 10, yy + 80, 0.7, t + i))
        bin_(c, x + 170, 900, 0.8, ease((t - L * 0.55) * 2) if i == 1 else 0)
    if t > L * 0.6:
        gun(c, 990, 560 - ease((t - L * 0.6) * 2) * 120, 1.1)
        label_box(c, 960, 160, "¡SON POLICÍAS!", 80, (0.85, 0.2, 0.25), (1, 1, 1), appear(t, L * 0.6), 0)

@sc("domo_caen")
def _(c, t, L):
    floor_room(c, (0.9, 0.9, 0.95), (0.7, 0.72, 0.78))
    excavator(c, 1500, 820, 0.6, 0)
    for i, x in enumerate((420, 820, 1220)):
        c.save(); c.translate(x, 800); c.rotate(-1.57 if t > L * 0.4 else 0)
        P(c, 0, 0, 0.6, ["banda1", "banda2", "banda1"][i], "scared", t, "down", 1, False); c.restore()
        if t > L * 0.4: handcuffs(c, x - 40, 770, 0.35)
    for i, x in enumerate((300, 700, 1100)):
        if t < L * 0.4:
            P(c, x + 80, 880, 0.85, "poli", "angry", t + i, "gun")
        else:
            P(c, x + 150, 880, 0.85, "poli", "smug", t + i, "hip")
    if t < L * 0.4:
        burst(c, 960, 360, 160, (1, 1, 1)); text(c, "¡POLICÍA!", 960, 360, 70, (0.85, 0.2, 0.2), "Anton", 0)

@sc("domo_condena")
def _(c, t, L):
    rgb(c, (0.4, 0.42, 0.5)); c.paint()
    for i, x in enumerate((360, 760, 1160, 1560)):
        P(c, x, 980, 0.85, ["banda1", "banda2", "banda1", "banda2"][i], "sad", t + i)
    jail(c, t)
    label_box(c, 960, 170, "HASTA 18 AÑOS", 90, (1, 0.85, 0.15), OUT, appear(t, L * 0.3), 0)
    speedboat(c, 1550, 830, 0.6, t)

@sc("domo_nota")
def _(c, t, L):
    rays(c, t, (0.3, 0.45, 0.75), (0.24, 0.37, 0.65))
    excavator(c, 520, 920, 0.9, t)
    diamond(c, 1350, 520, 4.0, t, (0.8, 0.85, 0.9))
    stamp(c, 1350, 820, "DE MENTIRA", t - L * 0.4, (0.85, 0.15, 0.2), 100, -0.1)

# ---------- 5 DNI
def village_night(c, t):
    sky_night(c, t)
    rgb(c, (0.55, 0.5, 0.45)); c.rectangle(0, 860, W, H); c.fill(); line(c, [(0, 860), (W, 860)], 8)
    for i, x in enumerate((80, 640, 1200)):
        c.rectangle(x, 480, 520, 380); fill_out(c, (0.97, 0.96, 0.92))
        c.move_to(x - 20, 490); c.line_to(x + 260, 360); c.line_to(x + 540, 490); c.close_path(); fill_out(c, (0.75, 0.35, 0.22))
        rrect(c, x + 60, 560, 110, 110, 6); fill_out(c, (0.2, 0.25, 0.45), 6)
        for k in range(5): line(c, [(x + 60 + k * 27, 560), (x + 60 + k * 27, 670)], 4)
        rrect(c, x + 330, 640, 110, 220, 6); fill_out(c, (0.35, 0.45, 0.25), 7)

@sc("dni_detienen")
def _(c, t, L):
    sky_day(c, t); ground(c, 860, (0.75, 0.7, 0.6))
    for i, x in enumerate((60, 560, 1060, 1560)):
        c.rectangle(x, 520, 420, 340); fill_out(c, (0.98, 0.97, 0.93))
        c.move_to(x - 15, 530); c.line_to(x + 210, 420); c.line_to(x + 435, 530); c.close_path(); fill_out(c, (0.8, 0.4, 0.25))
    P(c, 760, 920, 0.95, "guardia_civil", "smug", t, "hip")
    P(c, 1160, 920, 0.95, "ladron", "sad", t)
    handcuffs(c, 1160, 690, 0.6)
    tag(c, "MONTELLANO, SEVILLA", "2019", t)

@sc("dni_robos")
def _(c, t, L):
    village_night(c, t)
    x = -100 + ease(t / L) * 1000
    P(c, x, 920, 0.8, "ladron", "smug", t, "hold", 1, prop=lambda c, xx, yy, s: moneybag(c, xx + 30, yy + 40, 0.5))
    for i, hx in enumerate((340, 900, 1460)):
        text(c, "Z", hx + 120 + math.sin(t * 2 + i) * 10, 430 - ((t * 0.4 + i * 0.3) % 1) * 80, 50, (1, 1, 1), "Archivo Black", 6)

@sc("dni_sigilo")
def _(c, t, L):
    village_night(c, t)
    P(c, 960, 920, 1.0, "ladron", "smug", t * 0.3, "hip")
    for i, (lab, at) in enumerate((("SIGILOSO", 0.2), ("SILENCIOSO", 0.4), ("PROFESIONAL", 0.6))):
        a = appear(t, L * at)
        if a: label_box(c, 400 + i * 560, 200 + (i % 2) * 70, lab, 60, (1, 1, 1), OUT, a, -0.05 + i * 0.05)
    if t > L * 0.8:
        stamp(c, 960, 520, "CASI", t - L * 0.8, (1, 0.85, 0.15), 120, -0.1)

@sc("dni_pista")
def _(c, t, L):
    sky_day(c, t); ground(c, 860, (0.75, 0.7, 0.6))
    c.rectangle(1100, 420, 820, 440); fill_out(c, (0.98, 0.97, 0.93))
    P(c, 650, 920, 1.0, "guardia_civil", "confused", t, "hold", 1, prop=lambda c, x, y, s: magnifier(c, x + 70, y - 30, 0.6))
    dni(c, 980, 880, 0.22, 0.3)
    a = appear(t, L * 0.5)
    if a:
        c.save(); c.translate(1350, 300); c.scale(a, a)
        dni(c, 0, 0, 0.7, -0.06); c.restore()

@sc("dni_tarjeta")
def _(c, t, L):
    rays(c, t, (0.85, 0.3, 0.25), (0.75, 0.22, 0.2))
    s = 1.3 + 0.08 * t / L
    dni(c, W / 2, 500, s, 0.03 * math.sin(t))
    for i, (lab, at) in enumerate((("FOTO: SÍ", 0.15), ("NOMBRE: SÍ", 0.35))):
        a = appear(t, L * at)
        if a: label_box(c, 330, 230 + i * 170, lab, 60, (1, 1, 1), OUT, a, -0.06)
    if t > L * 0.6:
        stamp(c, 1550, 860, "TARJETA DE VISITA", t - L * 0.6, (1, 0.85, 0.15), 70, -0.08)

@sc("dni_jilgueros")
def _(c, t, L):
    sky_day(c, t); ground(c, 860, (0.75, 0.7, 0.6))
    P(c, 600, 920, 1.0, "cliente", "happy", t, "hold", 1)
    cage(c, 900, 600, 1.1, t)
    if t > L * 0.65:
        bird(c, 1400, 380, 1.5, t)
        label_box(c, 1400, 650, "JILGUEROS", 80, (1, 0.85, 0.15), OUT, appear(t, L * 0.65), 0.04)

@sc("dni_nota")
def _(c, t, L):
    rays(c, t, (1, 0.8, 0.15), (0.85, 0.2, 0.2))
    for i, (f, lab) in enumerate(((lambda x, y: bird(c, x, y, 1.6, t), "ROBAN PÁJAROS"),
                                   (lambda x, y: dni(c, x, y, 0.45, 0.06), "DEJAN EL DNI"),
                                   (lambda x, y: cage(c, x, y + 40, 0.9, t), "OTRO LOS COMPRA"))):
        a = appear(t, 0.2 + i * L * 0.2)
        if a:
            x = 360 + i * 600
            c.save(); c.translate(x, 450); c.scale(a, a); c.translate(-x, -450)
            f(x, 450)
            label_box(c, x, 760, lab, 52, (1, 1, 1), OUT, 1, 0)
            c.restore()
    if t > L * 0.75:
        stamp(c, 960, 140, "ESTO ES ESPAÑA", t - L * 0.75, (1, 1, 1), 90, 0)

# ---------- 4 DÓNUTS
def police_station(c, t):
    sky_day(c, t); ground(c)
    c.rectangle(360, 360, 1200, 500); fill_out(c, (0.85, 0.88, 0.95))
    rrect(c, 660, 270, 600, 110, 18); fill_out(c, (0.17, 0.3, 0.6), 8)
    text(c, "POLICÍA", 960, 325, 72, (1, 1, 1), "Anton", 0)
    for i in range(4):
        rrect(c, 430 + i * 290, 450, 180, 150, 8); fill_out(c, (0.65, 0.85, 1), 6)
    rrect(c, 880, 640, 160, 220, 8); fill_out(c, (0.3, 0.35, 0.5), 7)

@sc("donut_busca")
def _(c, t, L):
    police_station(c, t)
    a = appear(t, 0.4)
    if a:
        c.save(); c.translate(1700, 560); c.scale(a, a)
        rrect(c, -170, -230, 340, 460, 14); fill_out(c, (1, 0.97, 0.85), 7)
        text(c, "SE BUSCA", 0, -170, 54, (0.85, 0.2, 0.2), "Anton", 0)
        c.restore()
        P(c, 1700, 680, 0.45, "fugitivo", "smug", t, "down", 1, False)
    tag(c, "MICHIGAN, EE. UU.", "2017", t)

@sc("donut_reto")
def _(c, t, L):
    floor_room(c, (0.7, 0.65, 0.85), (0.4, 0.3, 0.35))
    P(c, 480, 940, 1.05, "fugitivo", "smug", t, "hold", 1, prop=lambda c, x, y, s: phone(c, x + 20, y - 40, 0.6, t))
    screen_frame(c, 900, 160, 900, 600)
    social_post(c, 940, 200, 820, name="Policía de Redford", body=["SE BUSCA a este", "hombre. ¿Lo has visto?"])

@sc("donut_mensaje")
def _(c, t, L):
    rays(c, t, (0.95, 0.55, 0.65), (0.85, 0.45, 0.55))
    a = pop(t, 0.35)
    c.save(); c.translate(W / 2, 430); c.scale(a, a)
    rrect(c, -700, -230, 1400, 460, 40); fill_out(c, (1, 1, 1), 10)
    c.arc(-600, -140, 50, 0, 2 * math.pi); fill_out(c, (0.75, 0.2, 0.2), 6)
    text(c, "Comentario:", -520, -140, 44, (0.4, 0.4, 0.45), "Archivo Black", 0, "l")
    text(c, "«Si llegáis a 1.000 compartidos", -640, -30, 54, OUT, "Archivo Black", 0, "l")
    text(c, "me entrego... y os llevo", -640, 50, 54, OUT, "Archivo Black", 0, "l")
    text(c, "una docena de dónuts»", -640, 130, 54, (0.85, 0.3, 0.45), "Archivo Black", 0, "l")
    c.restore()
    if t > L * 0.6: donut_box(c, W / 2, 900, 0.5, t)

@sc("donut_acepta")
def _(c, t, L):
    floor_room(c, (0.85, 0.88, 0.95), (0.45, 0.45, 0.5))
    screen_frame(c, 560, 120, 800, 600)
    n = int(min(1000, (t / (L * 0.75)) ** 1.6 * 1000))
    social_post(c, 600, 160, 720, name="Policía de Redford", body=["Reto aceptado.", "¡A compartir!"], shares="{:,}".format(n).replace(",", "."))
    P(c, 1650, 920, 0.95, "poli", "happy", t, "hip", -1)
    if n >= 1000:
        burst(c, 1400, 220, 120, (1, 0.85, 0.15)); text(c, "< 1 HORA", 1400, 220, 46, OUT, "Anton", 0)

@sc("donut_viral")
def _(c, t, L):
    rays(c, t, (0.3, 0.45, 0.85), (0.24, 0.37, 0.75))
    for i in range(10):
        a = appear(t, i * 0.25)
        if a:
            x = 200 + (i % 5) * 380; y = 420 + (i // 5) * 330
            c.save(); c.translate(x, y); c.scale(a * 0.8, a * 0.8)
            phone(c, 0, 0, 1.2, t)
            text(c, "¿CUMPLIRÁ?", 0, -10, 26, OUT, "Archivo Black", 0)
            c.restore()
    big_title(c, "¿CUMPLIRÁ?", None, appear(t, L * 0.5) or 0.001, 130, size=110)

@sc("donut_cumple")
def _(c, t, L):
    police_station(c, t)
    x = 1900 - ease(t / (L * 0.7)) * 700
    P(c, x, 920, 0.95, "fugitivo", "happy", t, "hold", -1, prop=lambda c, xx, yy, s: donut_box(c, xx - 60, yy + 10, 0.28, t))
    if t > L * 0.7:
        P(c, 760, 920, 0.95, "poli", "happy", t, "wave")
        label_box(c, 960, 150, "10 DÍAS DESPUÉS", 70, (1, 1, 1), OUT, appear(t, 0.2), 0)

@sc("donut_nota")
def _(c, t, L):
    rays(c, t, (0.95, 0.55, 0.65), (0.85, 0.45, 0.55))
    P(c, 960, 1000, 1.2, "fugitivo", "smug", t, "hold", 1, prop=lambda c, x, y, s: donut(c, x + 30, y - 20, 1.0))
    label_box(c, 500, 300, "TONTO", 90, (1, 1, 1), OUT, appear(t, L * 0.4), -0.08)
    label_box(c, 1420, 300, "PERO FORMAL", 90, (1, 0.85, 0.15), OUT, appear(t, L * 0.6), 0.08)

# ---------- 3 NAVIDAD
def xmas_street(c, t, snow=True):
    sky_day(c, t)
    rgb(c, (0.85, 0.9, 1), 0.4); c.paint()
    ground(c, 860, (0.6, 0.62, 0.68))
    bank_front(c, 160, 860, 760, 480)
    shop(c, 1080, 860, 700, 420, "CAFETERÍA", sign=(0.4, 0.28, 0.2))
    for i in range(10):
        x = 120 + i * 180
        line(c, [(x, 300), (x + 180, 300)], 4, (0.2, 0.4, 0.2))
        c.arc(x + 90, 310, 14, 0, 2 * math.pi); rgb(c, [(1, 0.2, 0.2), (1, 0.85, 0.2), (0.2, 0.6, 1)][i % 3]); c.fill()
    if snow:
        random.seed(9)
        for i in range(60):
            ph = (t * 0.15 + random.random()) % 1
            c.arc((random.random() * W + math.sin(t + i) * 20), ph * H, 5, 0, 2 * math.pi); rgb(c, (1, 1, 1), 0.9); c.fill()

@sc("navi_banco")
def _(c, t, L):
    xmas_street(c, t)
    x = 540 + ease((t - L * 0.3) / (L * 0.6)) * 300
    if t > L * 0.3:
        P(c, x, 920, 0.95, "santa", "smug", t, "hold", 1, prop=lambda c, xx, yy, s: moneybag(c, xx + 30, yy + 40, 0.6, "$"))
    tag(c, "COLORADO, EE. UU.", "23/12/2019", t)

@sc("navi_normal")
def _(c, t, L):
    xmas_street(c, t)
    P(c, 960, 920, 1.0, "santa", "smug", t, "hold", 1, prop=lambda c, xx, yy, s: moneybag(c, xx + 30, yy + 40, 0.6, "$"))
    label_box(c, 960, 160, "UN ATRACO MÁS...", 70, (1, 1, 1), OUT, appear(t, 0.3), 0)
    if t > L * 0.6: qmark(c, 1250, 380, 1.1, t)

@sc("navi_lanza")
def _(c, t, L):
    xmas_street(c, t)
    P(c, 960, 920, 1.05, "santa", "happy", t, "up")
    random.seed(4)
    for i in range(24):
        ph = ((t - 0.3) * 0.5 + random.random()) % 1 if t > 0.3 else 0
        if t > 0.3:
            money(c, 960 + (random.random() - 0.5) * 1500 * ph, 380 - math.sin(ph * math.pi) * 300 + ph * 300, 0.8, ph * 8 + i)
    bubble(c, 1350, 200, ["¡FELIZ NAVIDAD!"], 64, appear(t, L * 0.35), tail="l", col=(1, 0.95, 0.95))

@sc("navi_santa")
def _(c, t, L):
    xmas_street(c, t)
    P(c, 960, 920, 1.0, "santa", "happy", t, "up")
    for i, x in enumerate((300, 520, 1450, 1680)):
        P(c, x, 940, 0.75, ["cliente", "alice", "chaval", "cajera"][i], "happy", t + i, "up" if i % 2 else "down", 1 if x < 960 else -1)
    bubble(c, 420, 200, ["¿ES PAPÁ NOEL?"], 58, appear(t, L * 0.3))

@sc("navi_devuelven")
def _(c, t, L):
    xmas_street(c, t, False)
    p = ease(t / L)
    for i in range(3):
        x = 1300 - p * 650 + i * 160
        P(c, x, 940, 0.8, ["cliente", "alice", "cajera"][i], "happy", t + i, "hold", -1, prop=lambda c, xx, yy, s: money(c, xx - 30, yy - 20, 0.7))
    label_box(c, 1400, 180, "¡SE LO DEVOLVIERON AL BANCO!", 56, (1, 1, 1), OUT, appear(t, L * 0.35), 0.03)

def cafe(c, t):
    floor_room(c, (0.85, 0.7, 0.55), (0.45, 0.3, 0.2))
    rrect(c, 120, 100, 620, 360, 20); fill_out(c, (0.65, 0.85, 1), 8)
    for i in range(3):
        rrect(c, 900 + i * 300, 120, 200, 120, 14); fill_out(c, (0.3, 0.2, 0.15), 6)
        text(c, ["CAFÉ", "TÉ", "BOLLOS"][i], 1000 + i * 300, 180, 40, (1, 1, 1), "Anton", 0)

@sc("navi_cafe")
def _(c, t, L):
    cafe(c, t)
    c.rectangle(1060, 640, 420, 40); fill_out(c, (0.6, 0.4, 0.25), 7)
    line(c, [(1270, 680), (1270, 860)], 14, (0.5, 0.35, 0.2))
    P(c, 860, 880, 1.0, "santa", "happy", t, "hold", 1, prop=lambda c, x, y, s: (rrect(c, x - 30, y - 60, 60, 70, 10), fill_out(c, (1, 1, 1), 5)))
    label_box(c, 1450, 300, "ESPERANDO A LA POLICÍA", 54, (1, 1, 1), OUT, appear(t, L * 0.5), 0.04)
    if t > L * 0.8:
        police_car(c, 300, 960, 0.6, t)

@sc("navi_nota")
def _(c, t, L):
    rays(c, t, (0.2, 0.55, 0.35), (0.75, 0.2, 0.2))
    for i, (lab, at) in enumerate((("ROBA EL BANCO", 0.05), ("REGALA EL DINERO", 0.3), ("SE LO DEVUELVEN", 0.5), ("SE TOMA UN CAFÉ", 0.7))):
        a = appear(t, L * at)
        if a: label_box(c, 520 + (i % 2) * 880, 260 + (i // 2) * 260, lab, 60, (1, 1, 1), OUT, a, -0.04 + 0.08 * (i % 2))
    if t > L * 0.85:
        stamp(c, 960, 880, "BENEFICIO: 0 $", t - L * 0.85, (1, 0.85, 0.15), 90, 0)

# ---------- 2 FACEBOOK
def living(c, t):
    floor_room(c, (0.95, 0.85, 0.75), (0.55, 0.4, 0.3))
    rrect(c, 1450, 180, 300, 300, 10); fill_out(c, (0.65, 0.85, 1), 8)

def computer(c, x, y, s, inner=None):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -330, -420, 660, 420, 20); fill_out(c, (0.2, 0.2, 0.25), 9)
    rrect(c, -300, -390, 600, 360, 8); fill_out(c, (0.97, 0.98, 1), 5)
    if inner: inner(c)
    rrect(c, -40, 0, 80, 90, 6); fill_out(c, (0.35, 0.35, 0.4), 6)
    rrect(c, -160, 80, 320, 30, 10); fill_out(c, (0.35, 0.35, 0.4), 6)
    c.restore()

def fb_mini(c, name="El ladrón", photo=True, warn=None):
    rgb(c, (0.25, 0.4, 0.75)); c.rectangle(-296, -386, 592, 60); c.fill()
    text(c, "redsocial", -270, -356, 34, (1, 1, 1), "Archivo Black", 0, "l")
    if photo:
        c.arc(-180, -220, 75, 0, 2 * math.pi); fill_out(c, (0.85, 0.9, 1), 5)
        c.save(); c.translate(-180, -150); c.scale(0.28, 0.28)
        P(c, 0, 0, 1.0, "ladron", "smug", 0, "down", 1, False); c.restore()
    text(c, name, -80, -230, 40, OUT, "Archivo Black", 0, "l")
    if warn:
        rrect(c, -270, -120, 540, 70, 10); fill_out(c, (1, 0.9, 0.9), 4)
        text(c, warn, 0, -85, 32, (0.8, 0.15, 0.2), "Archivo Black", 0)

@sc("face_entra")
def _(c, t, L):
    sky_day(c, t); ground(c, 860, (0.4, 0.65, 0.35))
    c.rectangle(560, 400, 800, 460); fill_out(c, (0.85, 0.78, 0.92))
    c.move_to(520, 410); c.line_to(960, 180); c.line_to(1400, 410); c.close_path(); fill_out(c, (0.35, 0.35, 0.5))
    rrect(c, 640, 500, 180, 160, 8); fill_out(c, (0.65, 0.85, 1), 6)
    rrect(c, 900, 640, 120, 220, 8); fill_out(c, (0.45, 0.28, 0.18), 7)
    x = 300 + ease(t / L) * 700
    P(c, x, 920, 0.9, "ladron", "smug", t, "hold", 1, prop=lambda c, xx, yy, s: moneybag(c, xx + 30, yy + 40, 0.5))
    tag(c, "MINNESOTA, EE. UU.", "2014", t)

@sc("face_ordenador")
def _(c, t, L):
    living(c, t)
    desk(c, 1150, 900, 1.3)
    computer(c, 1150, 640, 0.7, lambda c: fb_mini(c, "Inicia sesión", False))
    P(c, 560, 920, 1.0, "ladron", "happy", t, "hold", 1, prop=lambda c, x, y, s: moneybag(c, x + 30, y + 40, 0.5))
    bubble(c, 520, 200, ["UN MOMENTITO..."], 56, appear(t, L * 0.4))

@sc("face_sesion")
def _(c, t, L):
    living(c, t)
    desk(c, 960, 960, 1.4)
    computer(c, 960, 700, 1.0, lambda c: fb_mini(c, "El ladrón"))
    if t > L * 0.5:
        stamp(c, 1500, 220, "SESIÓN ABIERTA", t - L * 0.5, (0.85, 0.15, 0.2), 70, 0.08)

@sc("face_vaqueros")
def _(c, t, L):
    living(c, t)
    desk(c, 960, 900, 1.3)
    computer(c, 960, 640, 0.75, lambda c: fb_mini(c, "El ladrón"))
    items = [(lambda x, y: (rrect(c, x - 80, y - 140, 160, 140, 20), fill_out(c, (0.25, 0.4, 0.75), 7)), "VAQUEROS MOJADOS"),
             (lambda x, y: (rrect(c, x - 90, y - 50, 180, 50, 20), fill_out(c, (0.35, 0.25, 0.2), 7)), "ZAPATOS"),
             (lambda x, y: (rrect(c, x - 110, y - 20, 220, 22, 10), fill_out(c, (0.2, 0.15, 0.12), 6)), "CINTURÓN")]
    for i, (f, lab) in enumerate(items):
        a = appear(t, 0.3 + i * L * 0.2)
        if a:
            x = 300 + i * 660 if i != 1 else 1650
            c.save(); c.translate(x, 950); c.scale(a, a); c.translate(-x, -950)
            f(x, 950)
            if i == 0:
                for k in range(3):
                    ph = (t + k * 0.3) % 1
                    ellipse(c, x - 40 + k * 40, 960 + ph * 40, 6, 10); rgb(c, (0.4, 0.75, 1)); c.fill()
            label_box(c, x, 760 - (i % 2) * 80, lab, 46, (1, 1, 1), OUT, 1, 0)
            c.restore()

@sc("face_dueno")
def _(c, t, L):
    living(c, t)
    desk(c, 1200, 900, 1.3)
    computer(c, 1200, 640, 0.75, lambda c: fb_mini(c, "El ladrón"))
    P(c, 560, 920, 1.05, "dueno", "scared" if t > L * 0.45 else "confused", t, "down")
    if t > L * 0.45:
        text(c, "!", 760, 330, 120, (0.85, 0.2, 0.2), "Anton", 10)

@sc("face_publica")
def _(c, t, L):
    rays(c, t, (0.3, 0.45, 0.85), (0.24, 0.37, 0.75))
    screen_frame(c, 460, 120, 1000, 660)
    rgb(c, (0.25, 0.4, 0.75)); c.rectangle(462, 122, 996, 80); c.fill()
    text(c, "redsocial", 500, 162, 44, (1, 1, 1), "Archivo Black", 0, "l")
    text(c, "CUIDADO: ESTE TÍO ES UN LADRÓN", 960, 260, 44, (0.8, 0.15, 0.2), "Archivo Black", 0)
    c.save(); c.translate(960, 680); c.scale(0.55, 0.55)
    P(c, 0, 0, 1.0, "ladron", "smug", t, "down", 1, False); c.restore()
    if t > L * 0.6:
        label_box(c, 960, 720, "TEL: 555-0123", 50, (1, 1, 1), OUT, appear(t, L * 0.6), 0)

@sc("face_escribe")
def _(c, t, L):
    floor_room(c, (0.75, 0.7, 0.85), (0.4, 0.35, 0.4))
    P(c, 480, 940, 1.05, "ladron", "happy", t, "hold", 1, prop=lambda c, x, y, s: phone(c, x + 20, y - 40, 0.6, t))
    a = appear(t, L * 0.3)
    if a:
        c.save(); c.translate(1250, 450); c.scale(a, a)
        phone(c, 0, 0, 3.2, t)
        rrect(c, -150, -120, 300, 110, 20); fill_out(c, (0.4, 0.85, 0.5), 5)
        text(c, "Hola :)", 0, -65, 46, OUT, "Archivo Black", 0)
        c.restore()
    if t > L * 0.65:
        label_box(c, 1250, 120, "AL DUEÑO DE LA CASA", 60, (1, 0.85, 0.15), OUT, appear(t, L * 0.65), 0)

@sc("face_cita")
def _(c, t, L):
    sky_day(c, t); ground(c)
    shop(c, 1100, 860, 760, 420, "BAR", sign=(0.3, 0.3, 0.6))
    P(c, 600, 920, 0.95, "ladron", "happy" if t < L * 0.4 else "scared", t, "wave" if t < L * 0.4 else "up")
    if t > L * 0.4:
        police_car(c, 1300, 960, 0.8, t, -1); lights(c, t, 1300, 730)
        P(c, 950, 920, 0.95, "poli", "smug", t, "hip", -1)
        label_box(c, 960, 150, "HASTA 10 AÑOS", 80, (1, 0.85, 0.15), OUT, appear(t, L * 0.6), 0)

@sc("face_nota")
def _(c, t, L):
    def inner(c):
        floor_room(c, (0.9, 0.85, 0.75), (0.5, 0.4, 0.3))
        P(c, 960, 960, 1.2, "dueno", "smug", t, "mega")
    tv(c, 260, 110, 1400, 680, t, inner, "«EL CRIMINAL MÁS TONTO DEL MUNDO»")
    if t > L * 0.6:
        stamp(c, 1500, 220, "¿SEGURO?", t - L * 0.6, (1, 0.85, 0.15), 80, 0.1)

# ---------- 1 LIMÓN
@sc("limon_bancos")
def _(c, t, L):
    sky_day(c, t); ground(c)
    bank_front(c, 100, 860, 720, 460, "BANCO 1")
    bank_front(c, 1100, 860, 720, 460, "BANCO 2")
    x = 300 + ease(t / L) * 1300
    hx, hy, hr = P(c, x, 920, 0.9, "wheeler", "smug", t, "hold", 1, prop=lambda c, xx, yy, s: moneybag(c, xx + 30, yy + 40, 0.55))
    lemon_face(c, hx, hy, 0.9, t)
    tag(c, "PITTSBURGH, EE. UU.", "1995", t)

@sc("limon_sinmascara")
def _(c, t, L):
    floor_room(c, (0.9, 0.9, 0.85), (0.5, 0.48, 0.45))
    cam(c, 1550, 80, 1.3, t, -1)
    hx, hy, hr = P(c, 820, 960, 1.35, "wheeler", "smug", t, "hip")
    lemon_face(c, hx, hy, 1.35, t)
    for i, (lab, at) in enumerate((("SIN MÁSCARA", 0.1), ("SIN GORRA", 0.35), ("SIN NADA", 0.6))):
        a = appear(t, L * at)
        if a:
            label_box(c, 1450, 400 + i * 150, lab, 56, (1, 1, 1), OUT, a, 0.04)
            line(c, [(1250, 400 + i * 150), (1650, 400 + i * 150)], 9, (0.85, 0.2, 0.2))

@sc("limon_tele")
def _(c, t, L):
    floor_room(c, (0.8, 0.75, 0.9), (0.45, 0.35, 0.4))
    def inner(c):
        rgb(c, (0.12, 0.14, 0.16)); c.paint()
        hx, hy, hr = P(c, 960, 1000, 1.2, "wheeler", "smug", t)
        rgb(c, (0.6, 1, 0.6), 0.08); c.paint()
    tv(c, 360, 80, 1200, 600, t, inner, "¿CONOCES A ESTE HOMBRE?")
    if t > L * 0.55:
        P(c, 1700, 1000, 0.7, "cliente", "scared", t, "hold", -1, prop=lambda c, x, y, s: phone(c, x - 10, y - 40, 0.5, t, True))

@sc("limon_zumo")
def _(c, t, L):
    rgb(c, (0.4, 0.42, 0.5)); c.paint()
    hx, hy, hr = P(c, 760, 1000, 1.3, "wheeler", "confused", t)
    lemon_face(c, hx, hy, 1.3, t)
    jail(c, t)
    bubble(c, 1350, 300, ["¡PERO SI YO", "LLEVABA EL ZUMO!"], 64, appear(t, L * 0.35))

@sc("limon_explica")
def _(c, t, L):
    rays(c, t, (1, 0.9, 0.3), (0.95, 0.78, 0.15))
    lemon(c, 650, 520, 2.4, 0.2 * math.sin(t * 2))
    a = appear(t, L * 0.4)
    if a:
        c.save(); c.translate(1350, 600); c.scale(a, a)
        hx, hy, hr = P(c, 0, 400, 1.1, "wheeler", "happy", t, "hold", 1, False)
        lemon_face(c, hx, hy, 1.1, t)
        c.restore()
    for i in range(6):
        ph = (t * 1.2 + i / 6) % 1
        ellipse(c, 820 + ph * 300, 560 + math.sin(ph * 3) * 60, 12, 18); rgb(c, (1, 0.95, 0.3)); c.fill()

@sc("limon_logica")
def _(c, t, L):
    rgb(c, (0.97, 0.95, 0.85)); c.paint()
    for j in range(0, H, 60):
        line(c, [(0, j), (W, j)], 2, (0.75, 0.82, 0.95))
    steps = [(lambda x, y: lemon(c, x, y, 0.9), "ZUMO DE LIMÓN"),
             (lambda x, y: (c.rectangle(x - 110, y - 140, 220, 280), fill_out(c, (1, 1, 1), 6), text(c, "( invisible )", x, y, 30, (0.75, 0.75, 0.7), "Archivo Black", 0)), "= TINTA INVISIBLE"),
             (lambda x, y: (lambda r: lemon_face(c, r[0], r[1], 0.75, t))(P(c, x, y + 300, 0.75, "wheeler", "smug", t, "down", 1, False)), "= CARA INVISIBLE")]
    for i, (f, lab) in enumerate(steps):
        a = appear(t, 0.2 + i * L * 0.28)
        if a:
            x = 340 + i * 620
            c.save(); c.translate(x, 450); c.scale(a, a); c.translate(-x, -450)
            f(x, 420)
            text(c, lab, x, 760, 54, OUT, "Anton", 0)
            c.restore()
    if t > L * 0.85:
        stamp(c, 1600, 180, "LÓGICA 100%", t - L * 0.85, (0.85, 0.15, 0.2), 70, 0.1)

@sc("limon_prueba")
def _(c, t, L):
    floor_room(c, (0.95, 0.9, 0.8), (0.55, 0.42, 0.3))
    hx, hy, hr = P(c, 600, 940, 1.1, "wheeler", "happy", t, "hold", 1,
                   prop=lambda c, x, y, s: (rrect(c, x - 10, y - 70, 120, 100, 14), fill_out(c, (0.95, 0.95, 0.95), 6)))
    lemon_face(c, hx, hy, 1.1, t)
    if 0.35 * L < t < 0.45 * L:
        rgb(c, (1, 1, 1), 0.8); c.paint()
    if t > L * 0.45:
        a = appear(t, L * 0.45)
        c.save(); c.translate(1350, 480); c.scale(a, a)
        polaroid(c, 0, 0, 1.3, 0.08)
        c.restore()
        if t > L * 0.7:
            label_box(c, 1350, 880, "NO SALE SU CARA", 60, (1, 0.85, 0.15), OUT, appear(t, L * 0.7), 0)

@sc("limon_foto")
def _(c, t, L):
    rays(c, t, (0.85, 0.85, 0.9), (0.75, 0.75, 0.82))
    def inner(c):
        rgb(c, (0.98, 0.98, 0.95)); c.rectangle(-140, -170, 280, 280); c.fill()
        c.arc(0, -60, 50, 0, 2 * math.pi); rgb(c, (1, 1, 0.9)); c.fill()
        line(c, [(0, -170), (0, -110)], 5)
    polaroid(c, 650, 520, 1.5, -0.06, inner)
    label_box(c, 650, 900, "EL TECHO", 60, (1, 1, 1), OUT, appear(t, L * 0.3), 0)
    a = appear(t, L * 0.55)
    if a:
        c.save(); c.translate(1400, 500); c.scale(a, a)
        rrect(c, -300, -180, 600, 360, 24); fill_out(c, (1, 1, 1), 9)
        text(c, "PRUEBA", 0, -60, 90, (0.2, 0.5, 0.25), "Anton", 0)
        text(c, "CIENTÍFICA", 0, 60, 80, (0.2, 0.5, 0.25), "Anton", 0)
        c.restore()

@sc("limon_ojos")
def _(c, t, L):
    sky_day(c, t); ground(c)
    bank_front(c, 600, 860, 900, 480)
    hx, hy, hr = P(c, 760, 920, 1.05, "wheeler", "scared", t, "up")
    lemon_face(c, hx, hy, 1.05, t)
    rgb(c, (0.95, 0.2, 0.2), 0.35); ellipse(c, hx - 33, hy - 8, 30, 22); c.fill(); ellipse(c, hx + 33, hy - 8, 30, 22); c.fill()
    bubble(c, 1350, 260, ["¡ME PICAN", "LOS OJOS!"], 64, appear(t, 0.3))
    if t > L * 0.6:
        stamp(c, 1400, 720, "MEDIO CIEGO", t - L * 0.6, (0.85, 0.15, 0.2), 80)

def university(c, t):
    floor_room(c, (0.82, 0.72, 0.6), (0.45, 0.3, 0.22))
    rrect(c, 260, 120, 1400, 520, 14); fill_out(c, (0.15, 0.3, 0.22), 10)

@sc("limon_dunning")
def _(c, t, L):
    university(c, t)
    text(c, "PSICOLOGÍA", 960, 200, 60, (1, 1, 1), "Comic Relief", 0)
    P(c, 1450, 960, 1.1, "profe", "confused" if t < L * 0.5 else "happy", t, "hold", -1,
      prop=lambda c, x, y, s: (rrect(c, x - 90, y - 80, 140, 110, 8), fill_out(c, (1, 1, 0.95), 5)))
    if t > L * 0.5:
        burst(c, 1550, 330, 100, (1, 0.85, 0.15)); text(c, "!", 1550, 330, 90, OUT, "Anton", 0)
    lemon(c, 700, 420, 1.0, 0.2)
    text(c, "+ BANCO =", 700, 560, 60, (1, 1, 1), "Comic Relief", 0)

@sc("limon_estudio")
def _(c, t, L):
    university(c, t)
    chart_dk(c, 460, 220, 1000, 360, t, min(1, t / (L * 0.8)))
    P(c, 200, 1000, 0.8, "profe", "smug", t, "hold", 1)
    P(c, 1720, 1000, 0.8, "r3", "happy", t, "wave", -1)

@sc("limon_efecto")
def _(c, t, L):
    rays(c, t, (1, 0.9, 0.3), (0.95, 0.78, 0.15))
    s = pop(t, 0.4)
    c.save(); c.translate(W / 2, 430); c.scale(s, s)
    rrect(c, -620, -220, 1240, 440, 40); fill_out(c, (1, 1, 1), 10)
    text(c, "EFECTO", 0, -110, 90, OUT, "Anton", 0)
    text(c, "DUNNING-KRUGER", 0, 20, 130, (0.85, 0.2, 0.25), "Anton", 0)
    text(c, "1999", 0, 150, 70, OUT, "Anton", 0)
    c.restore()
    lemon(c, 260, 860, 1.0, -0.3); lemon(c, 1660, 860, 1.0, 0.3)

@sc("limon_nota")
def _(c, t, L):
    rays(c, t, (1, 0.9, 0.3), (0.95, 0.78, 0.15))
    hx, hy, hr = P(c, 960, 1020, 1.3, "wheeler", "happy", t, "up")
    lemon_face(c, hx, hy, 1.3, t)
    a = appear(t, L * 0.5)
    if a:
        c.save(); c.translate(960, 150); c.scale(a, a)
        rrect(c, -500, -80, 1000, 160, 40); fill_out(c, (1, 0.85, 0.15), 10)
        text(c, "Nº 1 MÁS TONTO", 0, 0, 80, OUT, "Anton", 0)
        c.restore()

# ---------- CIERRE
@sc("fin_pregunta")
def _(c, t, L):
    rays(c, t, (0.95, 0.35, 0.3), (0.3, 0.45, 0.85), 960, 540)
    c.save(); c.translate(480, 760)
    hx, hy, hr = P(c, 0, 200, 1.0, "wheeler", "smug", t, "hold", 1, False, prop=lambda c, x, y, s: lemon(c, x + 30, y - 20, 0.5))
    lemon_face(c, hx, hy, 1.0, t)
    c.restore()
    c.save(); c.translate(1440, 760)
    P(c, 0, 200, 1.0, "ladron", "smug", t, "hold", -1, False, prop=lambda c, x, y, s: phone(c, x - 20, y - 40, 0.5, t))
    c.restore()
    text(c, "VS", 960, 520, 200, (1, 1, 1), "Anton", 16)
    label_box(c, 480, 160, "LIMÓN", 90, (1, 0.85, 0.15), OUT, appear(t, 0.3), -0.05)
    label_box(c, 1440, 160, "FACEBOOK", 90, (0.4, 0.6, 1), (1, 1, 1), appear(t, 0.6), 0.05)

@sc("fin_comenta")
def _(c, t, L):
    rgb(c, (0.12, 0.12, 0.16)); c.paint()
    rrect(c, 120, 200, 760, 560, 30); fill_out(c, (1, 1, 1), 8)
    text(c, "COMENTA:", 500, 300, 80, OUT, "Anton", 0)
    label_box(c, 500, 470, "LIMÓN", 90, (1, 0.85, 0.15), OUT, appear(t, 0.3), -0.04)
    text(c, "o", 500, 580, 60, OUT, "Anton", 0)
    label_box(c, 500, 680, "FACEBOOK", 80, (0.4, 0.6, 1), (1, 1, 1), appear(t, 0.6), 0.04)
    a = appear(t, L * 0.5)
    if a:
        c.save(); c.translate(1420, 480); c.scale(a, a)
        rrect(c, -380, -230, 760, 460, 30); fill_out(c, (0.25, 0.25, 0.3), 8)
        text(c, "SIGUIENTE VÍDEO", 0, 0, 64, (1, 1, 1), "Anton", 0)
        c.restore()
    P(c, 1700, 1080, 0.5, "chaval", "happy", t, "wave", -1)

SCENES = S

# ------------------------------------------------------------------ escenas añadidas (12 casos)
def paper_note(c, x, y, s, t, lines_=("ESTO ES", "UN ATRACO"), official=True, rot=-0.05):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.rectangle(-220, -280, 440, 560); fill_out(c, (1, 1, 0.96), 8)
    if official:
        rgb(c, (0.2, 0.35, 0.65)); c.rectangle(-216, -276, 432, 80); c.fill()
        text(c, "OFICINA DE TRÁFICO", 0, -236, 34, (1, 1, 1), "Anton", 0)
        text(c, "NOMBRE: MICHAEL ...", -190, -150, 30, (0.2, 0.2, 0.3), "Archivo Black", 0, "l")
        text(c, "DIRECCIÓN: ...", -190, -100, 30, (0.2, 0.2, 0.3), "Archivo Black", 0, "l")
    for i, l in enumerate(lines_):
        text(c, l, 0, 40 + i * 80, 64, (0.15, 0.2, 0.5), "Comic Relief", 0)
    c.restore()

def insta_phone(c, x, y, s, t, inner=None):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -170, -320, 340, 640, 40); fill_out(c, (0.12, 0.12, 0.16), 9)
    rrect(c, -150, -290, 300, 580, 20); fill_out(c, (1, 1, 1), 4)
    g = cairo.LinearGradient(-150, -290, 150, -220)
    g.add_color_stop_rgb(0, 0.95, 0.35, 0.3); g.add_color_stop_rgb(1, 0.6, 0.25, 0.85)
    c.set_source(g); c.rectangle(-148, -288, 296, 60); c.fill()
    text(c, "fotogram", 0, -258, 34, (1, 1, 1), "Archivo Black", 0)
    if inner: inner(c)
    else:
        rrect(c, -130, -200, 260, 260, 10); fill_out(c, (0.85, 0.88, 0.95), 4)
        c.move_to(-30, -120); c.line_to(50, -70); c.line_to(-30, -20); c.close_path(); fill_out(c, (0.85, 0.2, 0.25), 4)
    c.arc(-100, 120, 20, 0, 2 * math.pi); fill_out(c, (0.95, 0.3, 0.4), 4)
    text(c, "%d" % (int(t * 37) % 900 + 100), -50, 120, 30, OUT, "Archivo Black", 0, "l")
    c.restore()

def bank_inside(c, t):
    floor_room(c, (0.88, 0.9, 0.85), (0.55, 0.5, 0.45))
    for i in range(3):
        c.rectangle(250 + i * 560, 80, 30, 740); fill_out(c, (0.95, 0.94, 0.9), 6)
    counter(c, 1000, 1850, 620, (0.45, 0.35, 0.28))
    rrect(c, 1020, 260, 810, 340, 10); rgb(c, (0.75, 0.9, 1), 0.35); c.fill_preserve(); rgb(c, OUT); c.set_line_width(6); c.stroke()
    text(c, "BANCO", 1425, 180, 60, (0.18, 0.32, 0.58), "Anton", 0)

@sc("hook_real")
def _(c, t, L):
    rays(c, t, (0.2, 0.2, 0.28), (0.14, 0.14, 0.2))
    for i, (lab, at) in enumerate((("FECHAS ✔", 0.1), ("LUGARES ✔", 0.3), ("POLICÍAS ALUCINANDO ✔", 0.5))):
        a = appear(t, L * at)
        if a: label_box(c, 960, 260 + i * 200, lab.replace(" ✔", ""), 76, (1, 1, 1) if i < 2 else (1, 0.85, 0.15), OUT, a, -0.04 + 0.04 * i)
    stamp(c, 1550, 900, "100% REAL", t - L * 0.7, (0.3, 0.85, 0.4), 80, -0.1)

@sc("bush_cuenta")
def _(c, t, L):
    rays(c, t, (0.55, 0.85, 0.5), (0.45, 0.75, 0.4))
    bill(c, 520, 480, 0.8, -0.1, "200", True, (0.88, 0.88, 0.88))
    text(c, "PAGÓ: 2 $ (FALSOS)", 520, 760, 60, (1, 1, 1), "Anton", 10)
    a = appear(t, L * 0.4)
    if a:
        c.save(); c.translate(1400, 480); c.scale(a, a)
        for i in range(5): money(c, -80 + i * 40, -20 - i * 25, 1.6, 0.2 - i * 0.1)
        c.restore()
        text(c, "SE LLEVÓ: 198 $ (REALES)", 1400, 760, 60, (1, 0.9, 0.2), "Anton", 10)
    if t > L * 0.75: stamp(c, 960, 160, "x100", t - L * 0.75, (0.85, 0.15, 0.2), 100, 0)

@sc("millon_camion")
def _(c, t, L):
    sky_day(c, t); ground(c)
    shop(c, 100, 860, 900, 480, "SUPERMERCADO", sign=(0.2, 0.45, 0.85))
    x = 2100 - ease(t / (L * 0.7)) * 900
    c.save(); c.translate(x, 900)
    rrect(c, -330, -330, 520, 300, 20); fill_out(c, (0.35, 0.4, 0.45), 8)
    rrect(c, 190, -260, 200, 230, 20); fill_out(c, (0.35, 0.4, 0.45), 8)
    rrect(c, 220, -230, 120, 90, 10); fill_out(c, (0.6, 0.85, 1), 5)
    text(c, "CAMBIO", -70, -180, 70, (1, 0.85, 0.15), "Anton", 8)
    for xx in (-220, 40, 280):
        c.arc(xx, -20, 50, 0, 2 * math.pi); fill_out(c, (0.2, 0.2, 0.22), 7)
    c.restore()
    label_box(c, 1500, 150, "998.325 $", 80, (0.55, 0.85, 0.5), OUT, appear(t, 0.3), 0.04)

@sc("sueno_imagina")
def _(c, t, L):
    bedroom(c, t)
    rgb(c, (1, 0.95, 0.7), 0.25); c.paint()
    bed(c, 600, 880, 1.2)
    c.save(); c.translate(530, 660); c.rotate(-1.57)
    P(c, 0, 0, 0.8, "ladron", "normal", t, "down", 1, False); c.restore()
    sleep_face(c, 380, 640, 0.8, t)
    ac_unit(c, 600, 140, 0.9, t)
    P(c, 1450, 920, 1.05, "poli", "scared" if t > L * 0.45 else "happy", t, "hold", -1,
      prop=lambda c, x, y, s: (rrect(c, x - 40, y - 60, 70, 80, 10), fill_out(c, (1, 1, 1), 5)))
    if t > L * 0.45: qmark(c, 1600, 300, 1.2, t)

@sc("maria_piensa")
def _(c, t, L):
    rays(c, t, (0.3, 0.6, 0.3), (0.24, 0.5, 0.25))
    opts = ["AMIGOS", "FAMILIA", "VECINOS", "POLICÍA"]
    for i, o in enumerate(opts):
        a = appear(t, 0.2 + i * 0.35)
        if a:
            col = (1, 0.85, 0.15) if o == "POLICÍA" else (1, 1, 1)
            label_box(c, 360 + i * 400, 300, o, 64, col, OUT, a, -0.04 + 0.03 * i)
    if t > L * 0.5:
        stamp(c, 1560, 520, "ELEGIDO", t - L * 0.5, (0.85, 0.15, 0.2), 70, 0.1)
    P(c, 700, 1000, 0.9, "chaval", "happy", t, "hold", 1, prop=lambda c, x, y, s: phone(c, x + 20, y - 40, 0.55, t))

@sc("clev_banco")
def _(c, t, L):
    bank_inside(c, t)
    P(c, 1420, 620, 0.75, "cajero" if "cajero" in KINDS else "r3", "normal", t)
    x = 200 + ease(t / (L * 0.6)) * 600
    P(c, x, 940, 1.0, "traje", "smug", t, "hold" if t > L * 0.6 else "down", 1,
      prop=lambda c, xx, yy, s: paper_note(c, xx + 80, yy - 40, 0.25, t, official=False))
    tag(c, "CLEVELAND, EE. UU.", "2019", t)

@sc("clev_clasico")
def _(c, t, L):
    bank_inside(c, t)
    P(c, 1420, 620, 0.75, "r3", "scared", t, "up")
    P(c, 800, 940, 1.0, "traje", "smug", t, "hip")
    for i, (lab, at) in enumerate((("CLÁSICO", 0.1), ("SILENCIOSO", 0.35), ("SIN GRITOS", 0.6))):
        a = appear(t, L * at)
        if a: label_box(c, 300 + i * 0, 220 + i * 140, lab, 56, (1, 1, 1), OUT, a, -0.04)

@sc("clev_papel")
def _(c, t, L):
    rays(c, t, (0.75, 0.82, 0.95), (0.65, 0.72, 0.88))
    s = 1.2 + 0.08 * t / L
    paper_note(c, 960, 540, s, t)
    if t > L * 0.5:
        c.save(); c.translate(960, 540); c.rotate(-0.05); c.scale(s, s)
        rrect(c, -205, -175, 400, 100, 16); rgb(c, (1, 0.9, 0.1), 0.35); c.fill()
        c.restore()
        stamp(c, 1550, 250, "SU NOMBRE", t - L * 0.5, (0.85, 0.15, 0.2), 70, 0.1)

@sc("clev_datos")
def _(c, t, L):
    bank_inside(c, t)
    P(c, 1420, 620, 0.75, "r3", "confused", t, "hold", -1, prop=lambda c, x, y, s: paper_note(c, x - 40, y - 40, 0.2, t))
    P(c, 700, 940, 1.0, "traje", "smug", t, "hip")
    bubble(c, 1450, 120, ["¿Y SU TELÉFONO?"], 50, appear(t, L * 0.55), tail="r")

@sc("clev_michael")
def _(c, t, L):
    bank_inside(c, t)
    P(c, 1420, 620, 0.75, "r3", "confused", t, "hold", -1, prop=lambda c, x, y, s: paper_note(c, x - 40, y - 40, 0.2, t))
    P(c, 700, 940, 1.0, "traje", "scared" if t > L * 0.5 else "smug", t, "down")
    bubble(c, 1350, 160, ["¿MICHAEL?"], 70, appear(t, L * 0.4), tail="r")

@sc("clev_imagina")
def _(c, t, L):
    bank_inside(c, t)
    register(c, 1650, 600, 0.9, t, 1)
    P(c, 1420, 620, 0.75, "r3", "happy", t, "wave", -1)
    P(c, 700, 940, 1.0, "traje", "confused", t)
    bubble(c, 1300, 150, ["VALE, MICHAEL,", "AHORA TE LO DOY"], 52, appear(t, L * 0.3), tail="r")

@sc("clev_fbi")
def _(c, t, L):
    floor_room(c, (0.25, 0.28, 0.35), (0.18, 0.2, 0.25))
    screen_frame(c, 260, 120, 900, 560)
    c.save(); c.translate(710, 640); c.scale(0.55, 0.55)
    P(c, 0, 0, 1.0, "traje", "smug", t, "down", 1, False); c.restore()
    text(c, "CAM 03", 320, 170, 44, (1, 0.25, 0.25), "Archivo Black", 0, "l")
    P(c, 1500, 960, 1.05, "falsopoli", "smug", t, "hold", -1, prop=lambda c, x, y, s: paper_note(c, x - 40, y - 40, 0.22, t))
    rrect(c, 1380, 520, 240, 70, 12); fill_out(c, (0.15, 0.15, 0.2), 5)
    text(c, "FBI", 1500, 555, 54, (1, 0.85, 0.15), "Anton", 0)
    if t > L * 0.6: stamp(c, 710, 400, "IDENTIFICADO", t - L * 0.6, (0.3, 0.85, 0.4), 70)

@sc("clev_nota")
def _(c, t, L):
    rays(c, t, (0.95, 0.85, 0.3), (0.85, 0.72, 0.2))
    paper_note(c, 600, 540, 0.95, t)
    line(c, [(420, 330), (780, 750)], 22, (0.85, 0.15, 0.2)); line(c, [(780, 330), (420, 750)], 22, (0.85, 0.15, 0.2))
    a = appear(t, L * 0.4)
    if a:
        c.save(); c.translate(1350, 540); c.scale(a, a)
        paper_note(c, 0, 0, 0.95, t, official=False, rot=0.05)
        c.restore()
        text(c, "✔", 1350, 900, 1, (1, 1, 1), "Anton", 0)
        label_box(c, 1350, 920, "PAPEL EN BLANCO", 56, (0.55, 0.85, 0.5), OUT, a, 0)

@sc("domo_fregona")
def _(c, t, L):
    floor_room(c, (0.9, 0.9, 0.95), (0.7, 0.72, 0.78))
    for i, (lab, at) in enumerate((("MESES DE PLAN", 0.05), ("EXCAVADORA", 0.2), ("LANCHA", 0.35), ("MÁSCARAS", 0.5))):
        a = appear(t, L * at)
        if a: label_box(c, 330 + i * 420, 150, lab, 50, (1, 1, 1), OUT, a, -0.04 + 0.03 * i)
    P(c, 1300, 940, 1.1, "limpia", "smug", t, "hold", -1, prop=lambda c, x, y, s: mop(c, x - 10, y + 80, 0.8, t))
    c.save(); c.translate(560, 840); c.rotate(-1.57)
    P(c, 0, 0, 0.7, "banda1", "sad", t, "down", 1, False); c.restore()
    if t > L * 0.7: stamp(c, 960, 330, "DETENIDO POR EL DE LA FREGONA", t - L * 0.7, (0.85, 0.15, 0.2), 52, 0.05)

@sc("insta_banco")
def _(c, t, L):
    bank_inside(c, t)
    P(c, 1420, 620, 0.75, "cajera", "normal", t)
    x = 200 + ease(t / (L * 0.6)) * 650
    P(c, x, 940, 1.0, "chaval", "smug", t, "hold", 1, prop=lambda c, xx, yy, s: paper_note(c, xx + 80, yy - 40, 0.25, t, ("150.000 $",), official=False))
    tag(c, "VIRGINIA, EE. UU.", "2015", t)
    label_box(c, 1420, 160, "150.000 $", 80, (0.55, 0.85, 0.5), OUT, appear(t, L * 0.7), 0.05)

@sc("insta_nota")
def _(c, t, L):
    rays(c, t, (0.95, 0.4, 0.55), (0.75, 0.3, 0.75))
    c.save(); c.translate(960, 520); c.rotate(-0.03); s = pop(t, 0.35); c.scale(s, s)
    c.rectangle(-560, -360, 1120, 720); fill_out(c, (1, 1, 0.96), 8)
    for i, l in enumerate(["NECESITO 150.000 $ YA!!", "POR FAVOR POLICÍA,", "TARDAD 3 O 4 MINUTOS"]):
        if t > 0.3 + i * L * 0.2:
            text(c, l, -500, -230 + i * 130, 62, (0.15, 0.2, 0.5), "Comic Relief", 0, "l")
    c.restore()

@sc("insta_alarma")
def _(c, t, L):
    rays(c, t, (0.95, 0.4, 0.55), (0.75, 0.3, 0.75))
    c.save(); c.translate(960, 520); c.rotate(-0.03)
    c.rectangle(-560, -360, 1120, 720); fill_out(c, (1, 1, 0.96), 8)
    for i, l in enumerate(["...ESPERA 1 MINUTO PARA", "LA ALARMA. QUE EL DINERO", "NO EXPLOTE AL SALIR"]):
        if t > 0.2 + i * L * 0.2:
            text(c, l, -500, -230 + i * 130, 60, (0.15, 0.2, 0.5), "Comic Relief", 0, "l")
    if t > L * 0.75:
        c.arc(300, 230, 90, 0, 2 * math.pi); fill_out(c, (1, 0.85, 0.15), 8)
        for sx in (-1, 1): ellipse(c, 300 + sx * 30, 205, 9, 14); rgb(c, OUT); c.fill()
        c.move_to(250, 250); c.curve_to(270, 300, 330, 300, 350, 250); rgb(c, OUT); c.set_line_width(9); c.stroke()
    c.restore()

@sc("insta_sube")
def _(c, t, L):
    sky_day(c, t); ground(c)
    bank_front(c, 100, 860, 760, 460)
    P(c, 1200, 920, 1.0, "chaval", "happy", t, "hold", -1, prop=lambda c, x, y, s: phone(c, x - 10, y - 40, 0.55, t))
    a = appear(t, L * 0.35)
    if a:
        c.save(); c.translate(1650, 470); c.scale(a * 0.8, a * 0.8)
        insta_phone(c, 0, 0, 1.0, t); c.restore()
    if t > L * 0.6:
        for i in range(5):
            ph = (t * 0.8 + i / 5) % 1
            text(c, "+1", 1650 + math.sin(i * 2) * 80, 700 - ph * 400, 60, (0.95, 0.3, 0.4), "Archivo Black", 4)

@sc("insta_detenido")
def _(c, t, L):
    sky_day(c, t); ground(c)
    police_car(c, 1400, 960, 0.9, t, -1); lights(c, t, 1400, 700)
    P(c, 800, 940, 1.0, "chaval", "sad", t)
    handcuffs(c, 800, 690, 0.7)
    P(c, 1050, 940, 0.95, "poli", "smug", t, "hip", -1)
    label_box(c, 960, 150, "MENOS DE 30 MINUTOS", 76, (1, 0.85, 0.15), OUT, appear(t, 0.3), 0)

@sc("insta_tele")
def _(c, t, L):
    def inner(c):
        floor_room(c, (0.3, 0.35, 0.55), (0.2, 0.22, 0.3))
        P(c, 960, 1000, 1.2, "chaval", "smug", t, "hip")
    tv(c, 260, 80, 1400, 680, t, inner, "ENTREVISTA EXCLUSIVA")
    bubble(c, 1500, 220, ["¡LO PEDÍ", "EDUCADAMENTE!"], 54, appear(t, L * 0.35), tail="l")

@sc("insta_saludos")
def _(c, t, L):
    def inner(c):
        floor_room(c, (0.3, 0.35, 0.55), (0.2, 0.22, 0.3))
        P(c, 960, 1000, 1.2, "chaval", "happy", t, "wave")
    tv(c, 260, 80, 1400, 680, t, inner, "EN DIRECTO")
    for i, n in enumerate(["SALUDOS A MICHELLE", "A JUSTIN", "Y A LADY GAGA"]):
        a = appear(t, 0.3 + i * L * 0.2)
        if a: label_box(c, 400 + i * 560, 860, n, 46, (1, 1, 1), OUT, a, -0.03 + 0.03 * i)

@sc("insta_cierre")
def _(c, t, L):
    floor_room(c, (0.75, 0.8, 0.9), (0.45, 0.45, 0.5))
    P(c, 600, 940, 1.05, "poli", "smug", t, "hold", 1, prop=lambda c, x, y, s: insta_phone(c, x + 60, y - 40, 0.35, t))
    bubble(c, 1250, 300, ["VISTO."], 90, appear(t, L * 0.5), tail="l")

@sc("dni_csi")
def _(c, t, L):
    sky_day(c, t); ground(c, 860, (0.75, 0.7, 0.6))
    for i, (lab, at) in enumerate((("HUELLAS", 0.05), ("CÁMARAS", 0.2), ("ADN", 0.35))):
        a = appear(t, L * at)
        if a:
            label_box(c, 400 + i * 560, 180, lab, 64, (1, 1, 1), OUT, a, 0)
            line(c, [(250 + i * 560, 180), (550 + i * 560, 180)], 10, (0.85, 0.2, 0.2))
    P(c, 760, 940, 1.05, "guardia_civil", "happy", t, "hold", 1, prop=lambda c, x, y, s: dni(c, x + 60, y - 40, 0.18, 0.1))
    if t > L * 0.55: label_box(c, 1350, 560, "SOLO LEER", 80, (1, 0.85, 0.15), OUT, appear(t, L * 0.55), 0.05)

@sc("donut_poli_humor")
def _(c, t, L):
    floor_room(c, (0.85, 0.88, 0.95), (0.45, 0.45, 0.5))
    screen_frame(c, 260, 120, 900, 600)
    social_post(c, 300, 160, 820, name="Policía de Redford", body=["Reto aceptado.", "¡Compartid!"], shares="4.000")
    P(c, 1500, 940, 1.0, "poli", "happy", t, "hold", -1, prop=lambda c, x, y, s: donut(c, x - 40, y - 30, 0.8))
    stamp(c, 1450, 200, "MÁS COMPARTIDO DEL AÑO", t - L * 0.6, (0.85, 0.15, 0.2), 48, 0.06)

@sc("navi_botin")
def _(c, t, L):
    xmas_street(c, t)
    p = ease(t / (L * 0.6))
    for i in range(6):
        money(c, 1500 - p * 900 + i * 40, 500 - math.sin(p * 3 + i) * 80, 0.9, i)
    P(c, 1500, 940, 0.9, "santa", "happy", t, "wave", -1)
    label_box(c, 520, 160, "BOTÍN → AL BANCO", 66, (1, 1, 1), OUT, appear(t, 0.3), -0.04)

@sc("face_orden")
def _(c, t, L):
    rays(c, t, (0.3, 0.45, 0.85), (0.24, 0.37, 0.75))
    steps = [("1. ROBA", lambda x, y: moneybag(c, x, y + 60, 0.8)),
             ("2. MIRA FACEBOOK", lambda x, y: computer(c, x, y + 160, 0.45, lambda c: fb_mini(c, "El ladrón"))),
             ("3. SE CAMBIA DE PANTALONES", lambda x, y: (rrect(c, x - 80, y - 60, 160, 160, 20), fill_out(c, (0.25, 0.4, 0.75), 7)))]
    for i, (lab, f) in enumerate(steps):
        a = appear(t, 0.2 + i * L * 0.25)
        if a:
            x = 360 + i * 600
            c.save(); c.translate(x, 480); c.scale(a, a); c.translate(-x, -480)
            rrect(c, x - 270, 220, 540, 500, 24); fill_out(c, (1, 1, 1), 8)
            f(x, 420)
            text(c, lab, x, 660, 40 if i == 2 else 50, OUT, "Anton", 0)
            c.restore()
