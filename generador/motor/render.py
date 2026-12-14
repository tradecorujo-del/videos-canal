import json, math, random, subprocess, sys, os
import sys as _s, os as _o; _s.path.insert(0, _o.getcwd())
import cairocffi as cairo
from guion import LINEAS, SUBS

W, H, FPS = 1080, 1920, 30
OUT = (0.15, 0.11, 0.22)
LW = 9
tim = json.load(open("tiempos.json"))
LINES = tim["lines"]
TOTAL = tim["total"] + 0.6

def rgb(c, col, a=1):
    c.set_source_rgba(col[0], col[1], col[2], a)

def rrect(c, x, y, w, h, r):
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    c.close_path()

def fill_out(c, col, lw=LW):
    rgb(c, col); c.fill_preserve(); rgb(c, OUT); c.set_line_width(lw); c.stroke()

def ellipse(c, x, y, rx, ry):
    c.save(); c.translate(x, y); c.scale(rx, ry); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()

def line(c, pts, lw=LW, col=OUT):
    c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    rgb(c, col); c.set_line_width(lw); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()

def text(c, s, x, y, size, col=(1, 1, 1), font="Archivo Black", stroke=10, align="c", scol=OUT, slant=False):
    c.select_font_face(font, cairo.FONT_SLANT_ITALIC if slant else cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(size)
    ext = c.text_extents(s)
    if align == "c":
        tx = x - ext[4] / 2
    elif align == "l":
        tx = x
    else:
        tx = x - ext[4]
    ty = y + size * 0.35
    c.move_to(tx, ty); c.text_path(s)
    if stroke:
        rgb(c, scol); c.set_line_width(stroke); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
    rgb(c, col); c.fill()
    return ext[4]

# ---------------------------------------------------------------- personajes
SKIN = (1.0, 0.96, 0.9)
KINDS = {
    "medico": dict(body=(0.97, 0.97, 0.98), hair="spiky", hcol=(0.42, 0.25, 0.14)),
    "traje": dict(body=(0.24, 0.26, 0.33), hair="slick", hcol=(0.12, 0.1, 0.1), glasses=True),
    "poli": dict(body=(0.17, 0.3, 0.6), hair="cap"),
    "r1": dict(body=(0.95, 0.55, 0.2), hair="bald"),
    "r2": dict(body=(0.55, 0.38, 0.75), hair="bun", hcol=(0.85, 0.6, 0.2)),
    "r3": dict(body=(0.2, 0.65, 0.62), hair="short", hcol=(0.2, 0.15, 0.1)),
    "r4": dict(body=(0.92, 0.42, 0.55), hair="long", hcol=(0.35, 0.2, 0.1)),
    "italiano": dict(body=(0.97, 0.97, 0.98), hair="short", hcol=(0.15, 0.1, 0.08), mustache=True, smock=True),
    "joyero": dict(body=(0.3, 0.3, 0.38), hair="slick", hcol=(0.55, 0.55, 0.58), mustache=True, mcol=(0.5, 0.5, 0.52), tie=True),
    "falsopoli": dict(body=(0.17, 0.3, 0.6), hair="cap", mustache=True, mcol=(0.12, 0.1, 0.1)),
    "guardia": dict(body=(0.55, 0.55, 0.6), hair="short", hcol=(0.6, 0.35, 0.15)),
    "nino": dict(body=(0.95, 0.75, 0.2), hair="spiky", hcol=(0.75, 0.5, 0.2)),
    "pintor": dict(body=(0.95, 0.95, 0.98), hair="bald", stripes=True),
}

def gun(c, x, y, s, d=1, toy=False):
    c.save(); c.translate(x, y); c.scale(s * d, s)
    rrect(c, -10, -22, 90, 30, 8); fill_out(c, (0.45, 0.47, 0.52), 6)
    rrect(c, -10, -2, 28, 46, 8); fill_out(c, (0.35, 0.37, 0.42), 6)
    if toy:
        rrect(c, 70, -22, 22, 30, 6); fill_out(c, (1, 0.45, 0.1), 6)
    c.restore()

def person(c, x, y, s, kind, expr="normal", t=0.0, arms="down", d=1, bob=True, toy=False, prop=None):
    k = KINDS[kind]
    by = y - 150 * s + (math.sin(t * 7 + x) * 5 * s if bob else 0)
    bw, bh = 105 * s, 140 * s
    # piernas
    line(c, [(x - 40 * s, by + 90 * s), (x - 45 * s, y)], 10 * s)
    line(c, [(x + 40 * s, by + 90 * s), (x + 45 * s, y)], 10 * s)
    line(c, [(x - 45 * s, y), (x - 70 * s, y)], 10 * s)
    line(c, [(x + 45 * s, y), (x + 70 * s, y)], 10 * s)
    # brazos
    sh_l, sh_r = (x - bw * 0.85, by - 20 * s), (x + bw * 0.85, by - 20 * s)
    if arms == "down":
        line(c, [sh_l, (x - bw * 1.25, by + 90 * s)], 9 * s); line(c, [sh_r, (x + bw * 1.25, by + 90 * s)], 9 * s)
    elif arms == "up":
        w = math.sin(t * 18) * 8 * s
        line(c, [sh_l, (x - bw * 1.4, by - 180 * s + w)], 9 * s); line(c, [sh_r, (x + bw * 1.4, by - 180 * s - w)], 9 * s)
    elif arms == "hip":
        line(c, [sh_l, (x - bw * 1.45, by + 20 * s), (x - bw * 0.9, by + 60 * s)], 9 * s)
        line(c, [sh_r, (x + bw * 1.45, by + 20 * s), (x + bw * 0.9, by + 60 * s)], 9 * s)
    elif arms in ("gun", "hold", "mega", "wave"):
        back = sh_l if d > 0 else sh_r
        line(c, [back, (x - d * bw * 1.25, by + 90 * s)], 9 * s)
    # cuerpo
    ellipse(c, x, by, bw, bh); fill_out(c, k["body"], 9 * s)
    if kind == "medico":
        line(c, [(x, by - bh + 10 * s), (x, by + bh - 10 * s)], 6 * s)
        rgb(c, (0.85, 0.15, 0.2)); c.rectangle(x + 30 * s, by - 40 * s, 36 * s, 12 * s); c.fill()
        c.rectangle(x + 42 * s, by - 52 * s, 12 * s, 36 * s); c.fill()
        c.arc(x, by - bh * 0.55, 45 * s, 0.2, math.pi - 0.2); rgb(c, (0.3, 0.3, 0.35)); c.set_line_width(6 * s); c.stroke()
    if k.get("stripes"):
        c.save(); ellipse(c, x, by, bw - 4 * s, bh - 4 * s); c.clip()
        for i in range(-3, 4):
            rgb(c, (0.15, 0.25, 0.55)); c.rectangle(x - bw, by + i * 40 * s, 2 * bw, 16 * s); c.fill()
        c.restore(); ellipse(c, x, by, bw, bh); rgb(c, OUT); c.set_line_width(9 * s); c.stroke()
    if k.get("smock"):
        line(c, [(x, by - bh + 10 * s), (x, by + bh - 10 * s)], 6 * s)
        for i in range(3):
            c.arc(x - 18 * s, by - 60 * s + i * 50 * s, 6 * s, 0, 2 * math.pi); rgb(c, OUT); c.fill()
    if k.get("tie"):
        c.move_to(x - 45 * s, by - bh + 15 * s); c.line_to(x + 45 * s, by - bh + 15 * s); c.line_to(x, by - 10 * s); c.close_path()
        fill_out(c, (1, 1, 1), 5 * s)
        c.move_to(x, by - bh + 25 * s); c.line_to(x - 12 * s, by - 60 * s); c.line_to(x, by - 30 * s); c.line_to(x + 12 * s, by - 60 * s); c.close_path()
        fill_out(c, (0.2, 0.45, 0.85), 4 * s)
    if kind == "traje":
        c.move_to(x - 45 * s, by - bh + 15 * s); c.line_to(x + 45 * s, by - bh + 15 * s); c.line_to(x, by - 10 * s); c.close_path()
        fill_out(c, (1, 1, 1), 5 * s)
        c.move_to(x, by - bh + 25 * s); c.line_to(x - 12 * s, by - 60 * s); c.line_to(x, by - 30 * s); c.line_to(x + 12 * s, by - 60 * s); c.close_path()
        fill_out(c, (0.85, 0.15, 0.2), 4 * s)
    if kind in ("poli", "falsopoli"):
        rgb(c, OUT); c.rectangle(x - bw * 0.98, by + 35 * s, bw * 1.96, 18 * s); c.fill()
        star(c, x + 45 * s, by - 50 * s, 18 * s, (1, 0.8, 0.15))
    # brazo delantero
    if arms in ("gun", "hold", "mega", "wave"):
        front = sh_r if d > 0 else sh_l
        if arms == "wave":
            w = math.sin(t * 10) * 25 * s
            hand = (front[0] + d * 70 * s + w, by - 200 * s)
        else:
            hand = (front[0] + d * 120 * s, by - 10 * s)
        line(c, [front, hand], 9 * s)
        if arms == "gun":
            gun(c, hand[0], hand[1], 0.9 * s, d, toy)
        elif arms == "mega":
            c.save(); c.translate(*hand); c.scale(d, 1)
            c.move_to(0, -18 * s); c.line_to(90 * s, -50 * s); c.line_to(90 * s, 50 * s); c.line_to(0, 18 * s); c.close_path()
            fill_out(c, (0.95, 0.85, 0.2), 6 * s); c.restore()
        elif arms == "hold" and prop:
            prop(c, hand[0] + d * 20 * s, hand[1] - 20 * s, s)
    # cabeza
    hx, hy, hr = x, by - bh - 70 * s, 95 * s
    hair = k.get("hair")
    if hair == "long":
        rrect(c, hx - hr * 1.1, hy - hr * 0.9, hr * 2.2, hr * 2.0, hr * 0.8); fill_out(c, k["hcol"], 8 * s)
    c.arc(hx, hy, hr, 0, 2 * math.pi); fill_out(c, SKIN, 9 * s)
    if hair == "spiky":
        c.move_to(hx - hr, hy - 20 * s)
        for i in range(9):
            a = math.pi + i / 8 * math.pi
            r = hr * (1.45 if i % 2 else 0.95)
            c.line_to(hx + math.cos(a) * r, hy - 10 * s + math.sin(a) * r)
        c.close_path(); fill_out(c, k["hcol"], 8 * s)
    elif hair == "slick":
        c.arc(hx, hy - 10 * s, hr * 1.02, math.pi * 1.05, math.pi * 1.95); c.close_path(); fill_out(c, k["hcol"], 8 * s)
    elif hair == "short":
        c.arc(hx, hy - 5 * s, hr * 1.02, math.pi * 1.1, math.pi * 1.9); c.close_path(); fill_out(c, k["hcol"], 8 * s)
    elif hair in ("bun", "long"):
        if hair == "bun":
            c.arc(hx, hy - hr * 1.15, hr * 0.38, 0, 2 * math.pi); fill_out(c, k["hcol"], 8 * s)
        c.arc(hx, hy - 5 * s, hr * 1.02, math.pi * 1.1, math.pi * 1.9); c.close_path(); fill_out(c, k["hcol"], 8 * s)
    elif hair == "cap":
        c.arc(hx, hy - 15 * s, hr * 1.02, math.pi, 2 * math.pi); c.close_path(); fill_out(c, (0.14, 0.22, 0.45), 8 * s)
        rrect(c, hx - hr * 1.15, hy - 30 * s, hr * 2.3, 26 * s, 12 * s); fill_out(c, (0.1, 0.15, 0.32), 7 * s)
        star(c, hx, hy - hr * 0.6, 17 * s, (1, 0.8, 0.15))
    elif hair == "bald":
        ellipse(c, hx - hr * 0.98, hy + 5 * s, 22 * s, 40 * s); fill_out(c, (0.4, 0.28, 0.2), 6 * s)
        ellipse(c, hx + hr * 0.98, hy + 5 * s, 22 * s, 40 * s); fill_out(c, (0.4, 0.28, 0.2), 6 * s)
    face(c, hx + d * 8 * s, hy + 15 * s, s, expr, t, k.get("glasses"))
    if k.get("mustache"):
        mx, my2 = hx + d * 8 * s, hy + 38 * s
        c.move_to(mx, my2 - 4 * s)
        c.curve_to(mx - 30 * s, my2 - 18 * s, mx - 55 * s, my2 + 4 * s, mx - 50 * s, my2 + 14 * s)
        c.curve_to(mx - 30 * s, my2 + 4 * s, mx - 10 * s, my2 + 8 * s, mx, my2 + 2 * s)
        c.curve_to(mx + 10 * s, my2 + 8 * s, mx + 30 * s, my2 + 4 * s, mx + 50 * s, my2 + 14 * s)
        c.curve_to(mx + 55 * s, my2 + 4 * s, mx + 30 * s, my2 - 18 * s, mx, my2 - 4 * s)
        fill_out(c, k.get("mcol", (0.25, 0.15, 0.1)), 4 * s)

def star(c, x, y, r, col):
    c.move_to(x, y - r)
    for i in range(1, 10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        c.line_to(x + math.cos(a) * rr, y + math.sin(a) * rr)
    c.close_path(); rgb(c, col); c.fill_preserve(); rgb(c, OUT); c.set_line_width(3); c.stroke()

def face(c, x, y, s, expr, t, glasses=False):
    blink = (t % 3.1) < 0.12
    ex = 32 * s
    if glasses:
        rrect(c, x - 75 * s, y - 32 * s, 68 * s, 38 * s, 12 * s); rgb(c, (0.08, 0.08, 0.1)); c.fill()
        rrect(c, x + 7 * s, y - 32 * s, 68 * s, 38 * s, 12 * s); c.fill()
        line(c, [(x - 10 * s, y - 20 * s), (x + 10 * s, y - 20 * s)], 6 * s)
        rgb(c, (1, 1, 1), 0.6); c.rectangle(x - 62 * s, y - 26 * s, 12 * s, 8 * s); c.fill()
    elif expr == "scared":
        for sx in (-1, 1):
            c.arc(x + sx * ex, y - 12 * s, 22 * s, 0, 2 * math.pi); fill_out(c, (1, 1, 1), 5 * s)
            c.arc(x + sx * ex, y - 12 * s, 7 * s, 0, 2 * math.pi); rgb(c, OUT); c.fill()
    elif blink:
        for sx in (-1, 1):
            line(c, [(x + sx * ex - 12 * s, y - 12 * s), (x + sx * ex + 12 * s, y - 12 * s)], 6 * s)
    else:
        for sx in (-1, 1):
            ellipse(c, x + sx * ex, y - 12 * s, 9 * s, 13 * s); rgb(c, OUT); c.fill()
    # cejas
    if not glasses:
        if expr in ("smug", "angry"):
            line(c, [(x - ex - 20 * s, y - 50 * s), (x - ex + 18 * s, y - 40 * s)], 7 * s)
            line(c, [(x + ex - 18 * s, y - 40 * s), (x + ex + 20 * s, y - 50 * s)], 7 * s)
        elif expr in ("scared", "sad", "confused"):
            line(c, [(x - ex - 18 * s, y - 42 * s), (x - ex + 18 * s, y - 52 * s)], 7 * s)
            line(c, [(x + ex - 18 * s, y - 52 * s), (x + ex + 18 * s, y - 42 * s)], 7 * s)
    # boca
    my = y + 35 * s
    if expr == "smug":
        c.move_to(x - 25 * s, my); c.curve_to(x - 5 * s, my + 15 * s, x + 20 * s, my + 10 * s, x + 35 * s, my - 12 * s)
        rgb(c, OUT); c.set_line_width(7 * s); c.stroke()
    elif expr == "happy":
        c.move_to(x - 30 * s, my - 5 * s); c.curve_to(x - 15 * s, my + 30 * s, x + 15 * s, my + 30 * s, x + 30 * s, my - 5 * s); c.close_path()
        fill_out(c, (0.75, 0.2, 0.25), 6 * s)
    elif expr == "scared":
        ellipse(c, x, my + 5 * s, 16 * s, 20 * s); fill_out(c, (0.45, 0.1, 0.15), 6 * s)
        d = (t * 1.4) % 1
        c.move_to(x + 95 * s, y - 60 * s + d * 50 * s)
        c.curve_to(x + 80 * s, y - 25 * s + d * 50 * s, x + 110 * s, y - 25 * s + d * 50 * s, x + 95 * s, y - 60 * s + d * 50 * s)
        rgb(c, (0.4, 0.75, 1), 1 - d * 0.5); c.fill()
    elif expr == "sad":
        c.move_to(x - 25 * s, my + 10 * s); c.curve_to(x - 10 * s, my - 8 * s, x + 10 * s, my - 8 * s, x + 25 * s, my + 10 * s)
        rgb(c, OUT); c.set_line_width(7 * s); c.stroke()
        d = (t * 0.9) % 1
        ellipse(c, x - ex, y + 10 * s + d * 70 * s, 8 * s, 12 * s); rgb(c, (0.4, 0.75, 1)); c.fill()
    elif expr == "confused":
        line(c, [(x - 20 * s, my + 2 * s), (x + 22 * s, my - 6 * s)], 7 * s)
    else:
        c.move_to(x - 20 * s, my); c.curve_to(x - 8 * s, my + 12 * s, x + 8 * s, my + 12 * s, x + 20 * s, my)
        rgb(c, OUT); c.set_line_width(7 * s); c.stroke()

# ---------------------------------------------------------------- fondos
def sky(c, night=False):
    g = cairo.LinearGradient(0, 0, 0, 1100)
    if night:
        g.add_color_stop_rgb(0, 0.1, 0.12, 0.3); g.add_color_stop_rgb(1, 0.3, 0.25, 0.5)
    else:
        g.add_color_stop_rgb(0, 0.45, 0.72, 0.98); g.add_color_stop_rgb(1, 0.85, 0.93, 1)
    c.set_source(g); c.rectangle(0, 0, W, H); c.fill()

def cloud(c, x, y, s):
    for dx, dy, r in ((0, 0, 50), (55, -20, 60), (115, 0, 48), (60, 18, 50)):
        c.arc(x + dx * s, y + dy * s, r * s, 0, 2 * math.pi)
        rgb(c, (1, 1, 1), 0.95); c.fill()

def exterior(c, t, hostil=False):
    sky(c)
    cloud(c, 120 + (t * 8) % 200, 230, 1.0); cloud(c, 700 - (t * 5) % 150, 380, 0.8)
    # edificio
    rgb(c, (0.62, 0.58, 0.52)); c.rectangle(-20, 520, W + 40, 900); c.fill()
    c.rectangle(80, 470, W - 160, 70); fill_out(c, (0.95, 0.9, 0.8))
    c.rectangle(60, 540, W - 120, 860); fill_out(c, (0.97, 0.92, 0.82))
    rrect(c, 250, 590, 580, 110, 20); fill_out(c, (0.18, 0.32, 0.58))
    text(c, "BANCO", W / 2, 645, 78, (1, 0.85, 0.2), "Anton", 8)
    for cx in (130, 330, 750, 950):
        c.rectangle(cx - 25, 740, 50, 600); fill_out(c, (0.9, 0.84, 0.72), 7)
    for wx in (230, 850):
        rrect(c, wx - 60, 790, 120, 170, 10); fill_out(c, (0.55, 0.78, 0.95), 7)
        line(c, [(wx, 790), (wx, 960)], 5); line(c, [(wx - 60, 875), (wx + 60, 875)], 5)
    rrect(c, 440, 1000, 200, 340, 14); fill_out(c, (0.45, 0.28, 0.17))
    line(c, [(540, 1000), (540, 1340)], 6)
    # acera y calle
    c.rectangle(-20, 1400, W + 40, 90); fill_out(c, (0.78, 0.76, 0.74))
    rgb(c, (0.3, 0.31, 0.35)); c.rectangle(0, 1490, W, 500); c.fill()
    for i in range(6):
        rgb(c, (1, 0.9, 0.3)); c.rectangle(i * 220 - 40, 1700, 120, 14); c.fill()

def police_car(c, x, y, s, t, d=1):
    c.save(); c.translate(x, y); c.scale(s * d, s)
    rrect(c, -170, -120, 340, 110, 40); fill_out(c, (0.97, 0.97, 1), 8)
    rrect(c, -90, -190, 180, 85, 30); fill_out(c, (0.97, 0.97, 1), 8)
    rgb(c, (0.55, 0.78, 0.95)); rrect(c, -75, -175, 65, 60, 12); c.fill(); rrect(c, 10, -175, 65, 60, 12); c.fill()
    rgb(c, (0.17, 0.3, 0.6)); c.rectangle(-165, -85, 330, 30); c.fill()
    on = int(t * 6) % 2
    rrect(c, -55, -225, 55, 32, 10); fill_out(c, (1, 0.15, 0.2) if on else (0.5, 0.1, 0.1), 6)
    rrect(c, 0, -225, 55, 32, 10); fill_out(c, (0.2, 0.45, 1) if not on else (0.1, 0.15, 0.4), 6)
    for wx in (-100, 100):
        c.arc(wx, -10, 38, 0, 2 * math.pi); fill_out(c, (0.15, 0.15, 0.18), 7)
        c.arc(wx, -10, 15, 0, 2 * math.pi); rgb(c, (0.7, 0.7, 0.72)); c.fill()
    c.restore()
    # destello
    col = (1, 0.15, 0.2) if on else (0.2, 0.45, 1)
    g = cairo.RadialGradient(x, y - 210 * s, 0, x, y - 210 * s, 260 * s)
    g.add_color_stop_rgba(0, col[0], col[1], col[2], 0.35); g.add_color_stop_rgba(1, col[0], col[1], col[2], 0)
    c.set_source(g); c.arc(x, y - 210 * s, 260 * s, 0, 2 * math.pi); c.fill()

def interior(c, t):
    g = cairo.LinearGradient(0, 0, 0, 1300)
    g.add_color_stop_rgb(0, 0.99, 0.88, 0.68); g.add_color_stop_rgb(1, 0.96, 0.78, 0.55)
    c.set_source(g); c.rectangle(0, 0, W, H); c.fill()
    # lámpara
    line(c, [(W / 2, 0), (W / 2, 140)], 5)
    c.move_to(W / 2 - 90, 200); c.line_to(W / 2 - 40, 140); c.line_to(W / 2 + 40, 140); c.line_to(W / 2 + 90, 200); c.close_path()
    fill_out(c, (0.98, 0.7, 0.45), 6)
    g = cairo.RadialGradient(W / 2, 220, 0, W / 2, 220, 520)
    g.add_color_stop_rgba(0, 1, 0.97, 0.8, 0.45); g.add_color_stop_rgba(1, 1, 0.97, 0.8, 0)
    c.set_source(g); c.rectangle(0, 0, W, 900); c.fill()
    # reloj
    c.arc(170, 420, 80, 0, 2 * math.pi); fill_out(c, (1, 1, 1))
    a = t * 0.6
    line(c, [(170, 420), (170 + math.cos(a) * 55, 420 + math.sin(a) * 55)], 6)
    line(c, [(170, 420), (170, 375)], 7)
    # cartel
    rrect(c, 640, 330, 340, 120, 16); fill_out(c, (0.18, 0.32, 0.58))
    text(c, "BANCO", 810, 385, 66, (1, 0.85, 0.2), "Anton", 7)
    # cuadro
    c.rectangle(330, 330, 240, 170); fill_out(c, (0.55, 0.78, 0.95))
    c.move_to(330, 500); c.line_to(420, 400); c.line_to(480, 450); c.line_to(570, 380); c.line_to(570, 500); c.close_path()
    rgb(c, (0.35, 0.6, 0.35)); c.fill()
    c.rectangle(330, 330, 240, 170); rgb(c, OUT); c.set_line_width(12); c.stroke()
    # mostrador
    c.rectangle(-20, 640, W + 40, 330); fill_out(c, (0.62, 0.36, 0.22))
    for i in range(4):
        rrect(c, 40 + i * 260, 540, 220, 110, 8); fill_out(c, (0.75, 0.9, 1.0), 6)
    line(c, [(-20, 700), (W + 20, 700)], 6)
    # suelo
    rgb(c, (0.72, 0.18, 0.15)); c.rectangle(0, 970, W, H); c.fill()
    c.move_to(W / 2, 1150); c.line_to(W / 2 + 330, 1300); c.line_to(W / 2, 1450); c.line_to(W / 2 - 330, 1300); c.close_path()
    rgb(c, (0.95, 0.65, 0.2)); c.fill()
    line(c, [(-20, 970), (W + 20, 970)], 8)

def vault(c, t, opened=0.0, hole=True):
    rgb(c, (0.5, 0.54, 0.6)); c.rectangle(0, 0, W, H); c.fill()
    cols, rows = 6, 7
    n = 0
    for r in range(rows):
        for q in range(cols):
            x, y = 50 + q * 165, 140 + r * 125
            rrect(c, x, y, 150, 110, 8)
            open_ = ((q * 7 + r * 3) % 10) / 10 < opened
            fill_out(c, (0.16, 0.16, 0.2) if open_ else (0.78, 0.8, 0.84), 6)
            if not open_:
                c.arc(x + 75, y + 55, 12, 0, 2 * math.pi); rgb(c, OUT); c.fill()
            n += 1
    rgb(c, (0.36, 0.38, 0.44)); c.rectangle(0, 1040, W, H); c.fill()
    line(c, [(0, 1040), (W, 1040)], 8)
    if hole:
        ellipse(c, 930, 1250, 120, 150); fill_out(c, (0.06, 0.05, 0.08))
        for a in range(10):
            ang = a / 10 * 2 * math.pi
            line(c, [(930 + math.cos(ang) * 120, 1250 + math.sin(ang) * 150),
                     (930 + math.cos(ang) * 150, 1250 + math.sin(ang) * 180)], 6, (0.3, 0.3, 0.33))

def money(c, x, y, s, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -60, -30, 120, 60, 6); fill_out(c, (0.55, 0.85, 0.5), 5)
    c.arc(0, 0, 18, 0, 2 * math.pi); rgb(c, (0.3, 0.6, 0.3)); c.fill()
    text(c, "$", 0, 0, 26, (0.9, 1, 0.85), "Anton", 0)
    c.restore()

def moneybag(c, x, y, s, label=None):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-60, -150); c.curve_to(-30, -120, 30, -120, 60, -150); c.line_to(40, -100)
    c.curve_to(170, -40, 170, 140, 0, 140); c.curve_to(-170, 140, -170, -40, -40, -100); c.close_path()
    fill_out(c, (0.82, 0.68, 0.42), 9)
    line(c, [(-45, -105), (45, -105)], 10, (0.55, 0.35, 0.2))
    text(c, "$", 0, 30, 120, (0.35, 0.6, 0.3), "Anton", 8)
    c.restore()

def pizza(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -80, -20, 160, 40, 6); fill_out(c, (0.85, 0.65, 0.4), 6)
    c.move_to(-75, -20); c.line_to(0, -100); c.line_to(75, -20); c.close_path(); fill_out(c, (1, 0.8, 0.35), 6)
    for px, py in ((-25, -40), (15, -55), (20, -32)):
        c.arc(px, py, 10, 0, 2 * math.pi); rgb(c, (0.85, 0.2, 0.2)); c.fill()
    c.restore()

def cake(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -110, -60, 220, 110, 14); fill_out(c, (0.98, 0.7, 0.8), 8)
    c.move_to(-110, -40)
    for i in range(12):
        c.curve_to(-110 + i * 20 + 5, -10, -110 + i * 20 + 15, -10, -110 + (i + 1) * 20, -40)
    rgb(c, (1, 1, 1)); c.set_line_width(14); c.stroke()
    for i in range(3):
        cx = -50 + i * 50
        c.rectangle(cx - 8, -120, 16, 60); fill_out(c, (0.5, 0.7, 1), 5)
        f = 1 + 0.15 * math.sin(t * 20 + i)
        ellipse(c, cx, -140, 10 * f, 18 * f); rgb(c, (1, 0.7, 0.1)); c.fill()
    c.restore()

def note_icon(c, x, y, s, t):
    c.save(); c.translate(x, y + math.sin(t * 4) * 15); c.scale(s, s)
    ellipse(c, 0, 0, 22, 16); rgb(c, OUT); c.fill()
    line(c, [(20, 0), (20, -80), (50, -60)], 8)
    c.restore()

def qmark(c, x, y, s, t):
    text(c, "?", x, y + math.sin(t * 5) * 10, 120 * s, (1, 0.85, 0.15), "Archivo Black", 10)

def flag(c, x, y, s, txt, size=64):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.select_font_face("Anton"); c.set_font_size(size); w = c.text_extents(txt)[4] + 60
    rrect(c, 0, -size * 0.85, w, size * 1.7, 14); fill_out(c, (1, 0.97, 0.88), 7)
    text(c, txt, w / 2, 0, size, (0.88, 0.18, 0.2), "Anton", 0)
    c.restore()

def bars(c):
    for i in range(9):
        x = 40 + i * 125
        rrect(c, x, -20, 34, H + 40, 14); fill_out(c, (0.55, 0.58, 0.64), 7)
    for y in (300, 1500):
        rrect(c, -20, y, W + 40, 40, 14); fill_out(c, (0.5, 0.53, 0.6), 7)

def burst(c, x, y, r, col, n=14):
    c.move_to(x + r, y)
    for i in range(1, n * 2 + 1):
        a = i * math.pi / n
        rr = r if i % 2 == 0 else r * 0.7
        c.line_to(x + math.cos(a) * rr, y + math.sin(a) * rr)
    c.close_path(); fill_out(c, col, 8)

# ---------------------------------------------------------------- escenas
def ease(x):
    x = max(0, min(1, x)); return x * x * (3 - 2 * x)

def pop(t, d=0.25):
    if t >= d: return 1.0
    x = t / d
    return 1 + 0.25 * math.sin(x * math.pi) * (1 - x) + (x - 1) * 0.0 if x > 0.3 else 0.3 + x * 2.6

def sc_hook(c, t, L):
    exterior(c, t)
    for i, (x, d) in enumerate(((180, 1), (900, -1))):
        police_car(c, x, 1640, 0.95, t + i * 0.3, d)
    for x in (380, 700):
        person(c, x, 1560, 0.85, "poli", "angry", t, "down")
    s = pop(t - 0.3) if t > 0.3 else 0
    if s:
        moneybag(c, W / 2, 1020, 1.2 * s)
        c.save(); c.translate(W / 2, 640); c.rotate(-0.06); c.scale(s, s)
        burst(c, 0, 0, 230, (0.95, 0.25, 0.25), 18)
        text(c, "19", 0, -40, 150, (1, 1, 1), "Anton", 12)
        text(c, "MILLONES $", 0, 80, 52, (1, 0.9, 0.2), "Anton", 8)
        c.restore()
    text(c, "EL ROBO DEL SIGLO", W / 2, 170, 92, (1, 0.85, 0.15), "Anton", 14)

def sc_fecha(c, t, L):
    exterior(c, t)
    person(c, 260, 1560, 0.85, "r3", "normal", t, "down")
    person(c, 830, 1560, 0.85, "r2", "normal", t, "down", d=-1)
    s = pop(t)
    c.save(); c.translate(W / 2, 1080); c.rotate(-0.08); c.scale(s, s)
    rrect(c, -330, -120, 660, 240, 26); fill_out(c, (1, 0.97, 0.9), 10)
    text(c, "13 · 01 · 2006", 0, -40, 92, (0.85, 0.15, 0.2), "Anton", 0)
    text(c, "ACASSUSO · ARGENTINA", 0, 60, 46, OUT, "Archivo Black", 0)
    c.restore()

def sc_entran(c, t, L):
    interior(c, t)
    p = ease(t / 1.6)
    person(c, -150 + p * 450, 1500, 1.1, "medico", "smug", t, "down")
    person(c, -350 + p * 1000, 1530, 1.15, "traje", "smug", t, "hip")
    if t > L * 0.45:
        flag(c, 90, 860, pop(t - L * 0.45), "¿UN MÉDICO?")

def sc_rehenes(c, t, L):
    interior(c, t)
    for x, k, d in ((560, "r1", 1), (750, "r2", -1), (940, "r4", -1)):
        person(c, x, 1420, 0.8, k, "scared", t, "up", d)
    toy = t > L * 0.5
    person(c, 230, 1560, 1.05, "traje", "smug", t, "gun", 1, toy=toy)
    if toy:
        s = pop(t - L * 0.5)
        burst(c, 480, 860, 250 * s, (1, 0.85, 0.15))
        text(c, "¡DE JUGUETE!", 480, 860, 56 * s, (0.85, 0.15, 0.2), "Anton", 0)
    text(c, "23 REHENES", W / 2, 180, 90, (1, 1, 1), "Anton", 14)

def sc_policia(c, t, L):
    exterior(c, t)
    xs = [120, 330, 540, 750, 960]
    for i, x in enumerate(xs):
        if t > i * 0.25:
            person(c, x, 1600 - (i % 2) * 60, 0.75, "poli", "angry", t, "down" if i != 2 else "mega", 1 if x < W / 2 else -1)
    police_car(c, 200, 1880, 0.9, t, 1); police_car(c, 880, 1880, 0.9, t + 0.2, -1)
    n = int(min(1, t / (L * 0.8)) * 300)
    s = pop(t)
    c.save(); c.translate(W / 2, 900); c.scale(s, s)
    burst(c, 0, 0, 200, (0.95, 0.25, 0.25), 16)
    text(c, str(n), 0, -15, 110, (1, 1, 1), "Anton", 10)
    text(c, "POLICÍAS", 0, 75, 40, (1, 1, 1), "Archivo Black", 6)
    c.restore()

def sc_pizza(c, t, L):
    interior(c, t)
    person(c, 260, 1520, 1.0, "medico", "happy", t, "hold", 1, prop=pizza)
    person(c, 560, 1440, 0.8, "r1", "confused", t, "down")
    happy = t > L * 0.45
    person(c, 820, 1480, 0.9, "r4", "happy" if happy else "confused", t, "down", -1)
    if happy:
        cake(c, 640, 1700, 1.0 * pop(t - L * 0.45), t)
        for i in range(3):
            note_icon(c, 700 + i * 120, 900 - i * 50, 0.9, t + i)
        flag(c, 90, 860, 1.0, "¡FELIZ CUMPLE!")
    else:
        for i in range(2):
            qmark(c, 560 + i * 260, 920, 0.9, t + i)

def sc_teatro(c, t, L):
    # arriba: negociación
    c.save(); c.rectangle(0, 0, W, H / 2 - 8); c.clip()
    c.translate(0, -560); exterior(c, t)
    person(c, 300, 1560, 0.95, "poli", "angry", t, "mega", 1)
    police_car(c, 820, 1640, 0.85, t, -1)
    c.restore()
    c.save(); c.translate(0, 0)
    text(c, "ARRIBA", 150, 90, 60, (1, 1, 1), "Anton", 10)
    rrect(c, 520, 120, 460, 120, 30); fill_out(c, (1, 1, 1), 7)
    text(c, "¡RÍNDANSE!", 750, 180, 58, OUT, "Archivo Black", 0)
    c.restore()
    # abajo: cajas
    c.save(); c.rectangle(0, H / 2 + 8, W, H / 2); c.clip()
    c.translate(0, H / 2 + 8); c.scale(1, 0.55)
    vault(c, t, opened=min(1, t / (L * 0.9)), hole=False)
    c.restore()
    c.save(); c.rectangle(0, H / 2 + 8, W, H / 2); c.clip()
    person(c, 300, 1830, 0.85, "medico", "happy", t, "up")
    person(c, 760, 1830, 0.85, "traje", "smug", t, "hip", -1)
    random.seed(3)
    for i in range(10):
        ph = (t * 0.7 + i / 10) % 1
        money(c, 100 + random.random() * 880, 1850 - ph * 700, 0.9, ph * 6 + i)
    n = int(min(1, t / (L * 0.85)) * 145)
    rrect(c, 300, 1010, 480, 110, 22); fill_out(c, (1, 0.85, 0.15), 8)
    text(c, f"{n} CAJAS", W / 2, 1065, 66, OUT, "Anton", 0)
    c.restore()
    rgb(c, OUT); c.rectangle(0, H / 2 - 8, W, 16); c.fill()
    text(c, "ABAJO", 150, H / 2 + 90, 60, (1, 1, 1), "Anton", 10)

def sc_vacio(c, t, L):
    vault(c, t, opened=1.0)
    p = ease(t / 0.8)
    for i, x in enumerate((200, 450, 680)):
        person(c, x - (1 - p) * 500, 1600, 0.95, "poli", "confused", t, "down")
    for i, x in enumerate((200, 450, 680)):
        if t > 0.7:
            qmark(c, x, 980, 0.9, t + i)
    # grillo
    if t > 1.2:
        text(c, "cri cri...", 870, 1650, 44, (1, 1, 1), "Comic Relief", 6, slant=True)

NOTA = ["En barrio de", "ricachones,", "sin armas ni", "rencores, es", "solo plata y", "no amores."]

def sc_nota(c, t, L):
    vault(c, t, opened=1.0)
    rgb(c, (0, 0, 0), 0.45); c.rectangle(0, 0, W, H); c.fill()
    gun(c, 180, 1620, 1.6, 1, True); gun(c, 870, 1700, 1.4, -1, True)
    s = pop(t)
    c.save(); c.translate(W / 2, 950); c.rotate(0.04); c.scale(s, s)
    c.rectangle(-360, -470, 720, 860); fill_out(c, (1, 0.98, 0.9), 10)
    for i in range(9):
        line(c, [(-320, -370 + i * 90), (320, -370 + i * 90)], 3, (0.6, 0.75, 0.95))
    shown = (t - 0.4) / (L * 0.8) * len(NOTA)
    for i, ln in enumerate(NOTA):
        if shown > i:
            text(c, ln, -300, -405 + i * 90 + 90, 62, (0.12, 0.15, 0.45), "Comic Relief", 0, "l")
    c.restore()

def sc_tunel(c, t, L):
    sky(c)
    rgb(c, (0.3, 0.31, 0.35)); c.rectangle(0, 330, W, 70); c.fill()
    c.rectangle(80, 120, 340, 230); fill_out(c, (0.97, 0.92, 0.82))
    text(c, "BANCO", 250, 175, 50, (0.18, 0.32, 0.58), "Anton", 0)
    for x in (560, 720, 880):
        person(c, x, 340, 0.35, "poli", "confused", t, "down")
    # tierra
    for i, col in enumerate(((0.55, 0.36, 0.2), (0.48, 0.3, 0.17), (0.42, 0.26, 0.15))):
        rgb(c, col); c.rectangle(0, 400 + i * 500, W, 520); c.fill()
    line(c, [(0, 400), (W, 400)], 8)
    random.seed(1)
    for i in range(40):
        ellipse(c, random.random() * W, 450 + random.random() * 1400, 14, 9); rgb(c, (0.35, 0.22, 0.12)); c.fill()
    # túnel desde la bóveda
    c.rectangle(180, 350, 80, 520); fill_out(c, (0.12, 0.08, 0.06))
    rrect(c, 180, 800, W, 260, 60); fill_out(c, (0.14, 0.14, 0.18))
    rgb(c, (0.25, 0.45, 0.6)); c.rectangle(186, 960, W, 94); c.fill()
    # río
    rgb(c, (0.2, 0.5, 0.85)); c.rectangle(0, 1450, W, H); c.fill()
    text(c, "AL RÍO", W / 2, 1650, 90, (1, 1, 1), "Anton", 12)
    # balsa con ladrones
    p = min(1, t / (L * 0.9))
    bx = 300 + p * 620
    c.save(); c.translate(bx, 980)
    rrect(c, -130, -10, 260, 50, 25); fill_out(c, (1, 0.5, 0.1), 7)
    c.restore()
    person(c, bx - 55, 990, 0.45, "medico", "happy", t, "up")
    person(c, bx + 60, 990, 0.45, "traje", "smug", t, "hip")
    for i in range(5):
        ph = (t * 1.2 + i / 5) % 1
        money(c, bx - 150 - ph * 200, 900 - ph * 120, 0.5, ph * 8)
    line(c, [(bx + 140, 1040), (W, 1040)], 0.1)

def sc_final(c, t, L):
    rgb(c, (0.42, 0.46, 0.55)); c.rectangle(0, 0, W, H); c.fill()
    for r in range(16):
        for q in range(6):
            x = q * 200 + (100 if r % 2 else 0) - 60
            rrect(c, x, r * 120, 190, 110, 6); rgb(c, (0.47, 0.51, 0.6)); c.fill()
    rgb(c, (0.3, 0.32, 0.38)); c.rectangle(0, 1450, W, H); c.fill()
    person(c, 380, 1500, 1.15, "medico", "sad", t, "down")
    person(c, 720, 1520, 1.05, "traje", "sad", t, "down", -1)
    bars(c)
    if t > L * 0.45:
        s = pop(t - L * 0.45)
        c.save(); c.translate(W / 2, 520); c.scale(s, s)
        rrect(c, -420, -90, 840, 180, 40); fill_out(c, (1, 1, 1), 9)
        text(c, "¿QUIÉN NOS DELATÓ?", 0, 0, 56, OUT, "Archivo Black", 0)
        c.restore()

def sc_cta(c, t, L):
    interior(c, t)
    person(c, W / 2, 1600, 1.35, "traje", "smug", t, "wave")
    s = pop(t)
    c.save(); c.translate(W / 2, 400); c.scale(s, s)
    rrect(c, -420, -150, 840, 300, 40); fill_out(c, (1, 0.85, 0.15), 10)
    text(c, "¿TE HABRÍAS", 0, -55, 88, OUT, "Anton", 0)
    text(c, "DADO CUENTA?", 0, 60, 88, OUT, "Anton", 0)
    c.restore()

SCENES = {"hook": sc_hook, "fecha": sc_fecha, "entran": sc_entran, "rehenes": sc_rehenes,
          "policia": sc_policia, "pizza": sc_pizza, "teatro": sc_teatro, "vacio": sc_vacio,
          "nota": sc_nota, "tunel": sc_tunel, "final": sc_final, "cta": sc_cta}

# ---------------------------------------------------------------- subtítulos
def chunks_for(line):
    txt = SUBS.get(line["key"], dict(LINEAS)[line["key"]])
    words = txt.split()
    groups, cur = [], []
    for w in words:
        cur.append(w)
        if len(" ".join(cur)) >= 12 or w[-1] in ".,:?" or len(cur) == 3:
            groups.append(" ".join(cur)); cur = []
    if cur: groups.append(" ".join(cur))
    weights = [len(g) + (6 if g[-1] in ".,:?" else 0) + (8 if g.endswith("...") else 0) for g in groups]
    tot = sum(weights); out = []; acc = line["start"]
    for g, w in zip(groups, weights):
        d = line["dur"] * w / tot
        out.append((acc, acc + d, g)); acc += d
    return out

CHUNKS = [ch for l in LINES for ch in chunks_for(l)]

def caption(c, T):
    cur = None
    for a, b, g in CHUNKS:
        if a <= T < b + 0.15:
            cur = (a, g)
    if not cur: return
    a, g = cur
    s = min(1, 0.75 + (T - a) / 0.08 * 0.25)
    c.save(); c.translate(W / 2, 1290); c.scale(s, s)
    hi = any(ch.isdigit() for ch in g)
    size = 84 if len(g) < 14 else 72
    text(c, g, 0, 0, size, (1, 0.88, 0.2) if hi else (1, 1, 1), "Archivo Black", 18)
    c.restore()

# ---------------------------------------------------------------- render
def scene_bounds():
    b = []
    for i, l in enumerate(LINES):
        st = l["start"]
        en = LINES[i + 1]["start"] if i + 1 < len(LINES) else TOTAL
        b.append((l["key"], st, en))
    return b

def draw_frame(c, key, T, st, en):
    t = T - st; L = en - st
    c.save()
    z = 1.0 + 0.06 * (t / L)
    if t < 0.18:
        z += 0.12 * (1 - t / 0.18)
    sh = 0
    if key in ("rehenes", "vacio") and 0 < t - L * 0.5 < 0.3 and key == "rehenes":
        sh = 10
    c.translate(W / 2 + random.uniform(-sh, sh), H / 2 + random.uniform(-sh, sh)); c.scale(z, z); c.translate(-W / 2, -H / 2)
    SCENES[key](c, t, L)
    c.restore()
    # viñeta
    g = cairo.RadialGradient(W / 2, H / 2, H * 0.35, W / 2, H / 2, H * 0.75)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.35)
    c.set_source(g); c.rectangle(0, 0, W, H); c.fill()
    caption(c, T)

def render(keys=None, stills=None):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(surf)
    os.makedirs("out", exist_ok=True)
    if stills:
        for key, frac in stills:
            st, en = [(s, e) for k, s, e in scene_bounds() if k == key][0]
            T = st + (en - st) * frac
            draw_frame(c, key, T, st, en)
            surf.write_to_png(f"out/still_{key}_{frac}.png")
        return
    for key, st, en in scene_bounds():
        if keys and key not in keys: continue
        f0, f1 = round(st * FPS), round(en * FPS)
        tmp = f"out/{key}.tmp.mp4"
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                              "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "20", "-preset", "veryfast",
                              "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
        for f in range(f0, f1):
            draw_frame(c, key, f / FPS, st, en)
            surf.flush()
            p.stdin.write(bytes(surf.get_data()))
        p.stdin.close()
        if p.wait() == 0:
            os.replace(tmp, f"out/{key}.mp4")
        print(key, f1 - f0, flush=True)

if __name__ == "__main__":
    if os.path.exists("escenas.py"):
        sys.path.insert(0, os.getcwd())
        import escenas
        SCENES = escenas.SCENES
    if sys.argv[1:] and sys.argv[1] == "stills":
        render(stills=[(k, 0.75) for k in SCENES])
    else:
        render(sys.argv[1:] or None)
