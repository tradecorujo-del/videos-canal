from extra2 import *

def david(c, x, y, s, t, expr="happy", arms="down", d=1, prop=None):
    person(c, x, y, s, "scout", expr, t, arms, d, bob=False, prop=prop)
    scarf(c, x, y, s)

def garden(c, t, glow=0.0):
    sky(c)
    cloud(c, 120 + (t * 8) % 200, 230, 1.0)
    rgb(c, (0.45, 0.7, 0.35)); c.rectangle(0, 1100, W, H); c.fill(); line(c, [(0, 1100), (W, 1100)], 7)
    # valla
    for i in range(12):
        rrect(c, i * 95, 960, 60, 160, 10); fill_out(c, (0.97, 0.95, 0.9), 5)
    shed(c, 700, 1500, 1.15, t, glow)

def hook(c, t, L):
    garden(c, t, glow=0.7 + 0.3 * math.sin(t * 5))
    radiation(c, 700, 720, 0.7, t)
    david(c, 280, 1880, 1.1, t, "happy", "wave")
    portada(c, t, "17 AÑOS Y UN", "REACTOR NUCLEAR")

def scout(c, t, L):
    sky(c)
    forest(c, t)
    david(c, 360, 1880, 1.12, t, "smug", "hip")
    s = pop(t - L * 0.25) if t > L * 0.25 else 0
    if s:
        c.save(); c.translate(800, 760); c.scale(s, s)
        c.arc(0, 0, 150, 0, 2 * math.pi); fill_out(c, (0.95, 0.85, 0.3), 9)
        c.arc(0, 0, 120, 0, 2 * math.pi); fill_out(c, (0.2, 0.45, 0.3), 6)
        radiation(c, 0, 0, 0.8, 0)
        c.restore()
        label_box(c, 800, 1000, "ENERGÍA ATÓMICA", 52, (1, 1, 1), s=s, rot=-0.03)
    label_box(c, W / 2, 230, "BOY SCOUT", 96, (1, 1, 1), (0.2, 0.45, 0.3), pop(t), 0.03)

def detectores(c, t, L):
    wall(c, (0.88, 0.9, 0.95), (0.6, 0.45, 0.3))
    david(c, 300, 1880, 1.05, t, "smug", "hold", prop=lambda c, x, y, s: smoke_detector(c, x + 40, y - 20, 0.8))
    smoke_detector(c, 760, 560, 1.1 * pop(t))
    if t > L * 0.45:
        lantern(c, 780, 1000, 1.4 * pop(t - L * 0.45))
    label_box(c, W / 2, 230, "DETECTORES DE HUMO", 64, (1, 0.97, 0.9), (0.85, 0.15, 0.2), pop(t), -0.03)

def cobertizo(c, t, L):
    rgb(c, (0.35, 0.25, 0.2)); c.rectangle(0, 0, W, H); c.fill()
    for i in range(1, 7):
        line(c, [(i * 155, 0), (i * 155, 1250)], 6, (0.28, 0.2, 0.15))
    rgb(c, (0.25, 0.18, 0.12)); c.rectangle(0, 1250, W, H); c.fill(); line(c, [(0, 1250), (W, 1250)], 8)
    rrect(c, 520, 980, 520, 50, 10); fill_out(c, (0.5, 0.32, 0.2), 7)
    for i, col in enumerate(((0.5, 1, 0.4), (0.4, 0.8, 1), (1, 0.8, 0.3))):
        bx = 600 + i * 150
        c.move_to(bx - 40, 980); c.line_to(bx - 25, 860); c.line_to(bx + 25, 860); c.line_to(bx + 40, 980); c.close_path()
        fill_out(c, col, 6)
    g = cairo.RadialGradient(750, 900, 0, 750, 900, 450)
    g.add_color_stop_rgba(0, 0.6, 1, 0.3, 0.35 + 0.15 * math.sin(t * 6)); g.add_color_stop_rgba(1, 0.6, 1, 0.3, 0)
    c.set_source(g); c.rectangle(0, 0, W, H); c.fill()
    david(c, 300, 1880, 1.08, t, "happy", "hold", prop=lambda c, x, y, s: None)
    # poncho de plomo
    by = 1880 - 150 * 1.08
    c.move_to(300 - 120, by - 40); c.line_to(300 + 120, by - 40); c.line_to(300 + 160, by + 110); c.line_to(300 - 160, by + 110); c.close_path()
    fill_out(c, (0.5, 0.52, 0.58), 8)
    if t > L * 0.4:
        label_box(c, 330, 1000, "PONCHO DE PLOMO", 54, (1, 1, 1), s=pop(t - L * 0.4), rot=0.04)

def geiger_sc(c, t, L):
    suburb(c, t)
    geiger(c, 380, 1680, 1.3, t)
    if t > L * 0.3:
        for i in range(4):
            k = (t * 2 + i / 4) % 1
            text(c, "BIP", 640 + k * 300, 1650 - k * 180, 60 * (1 - k * 0.4), (1, 0.85, 0.15), "Anton", 8)
    label_box(c, W / 2, 230, "A 5 CASAS", 96, (0.9, 0.2, 0.25), (1, 1, 1), pop(t), -0.03)

def maletero(c, t, L):
    suburb(c, t)
    car(c, 640, 1700, 1.15, 1, (0.3, 0.45, 0.7), trunk=True)
    p = ease(t / (L * 0.7))
    david(c, 150 + p * 60, 1880, 1.0, t, "scared", "hold", prop=lambda c, x, y, s: toolbox(c, x + 40, y, 0.8) if p < 0.95 else None)
    if p >= 0.95:
        toolbox(c, 420, 1520, 0.8)

def policia(c, t, L):
    sky(c)
    street(c)
    rgb(c, (0.62, 0.58, 0.52)); c.rectangle(0, 600, W, 800); c.fill()
    car(c, 760, 1720, 1.0, -1, (0.3, 0.45, 0.7))
    police_car(c, 260, 1760, 0.9, t, 1)
    label_box(c, W / 2, 230, "AGOSTO · 1994", 76, (1, 1, 1), s=pop(t), rot=0.03)
    if t > L * 0.55:
        s = pop(t - L * 0.55)
        c.save(); c.translate(W / 2, 900); c.scale(s, s)
        burst(c, 0, 0, 260, (1, 0.85, 0.15), 16)
        text(c, "¡RADIACTIVO!", 0, 0, 74, (0.85, 0.15, 0.2), "Anton", 8)
        c.restore()

def bomba(c, t, L):
    sky(c)
    street(c)
    rgb(c, (0.62, 0.58, 0.52)); c.rectangle(0, 600, W, 800); c.fill()
    person(c, 300, 1880, 1.05, "poli", "scared", t, "up")
    person(c, 780, 1880, 1.05, "poli", "scared", t, "mega", -1)
    toolbox(c, 540, 1300, 1.1)
    if t > L * 0.35:
        label_box(c, W / 2, 230, "¿BOMBA ATÓMICA?", 80, (0.9, 0.2, 0.25), (1, 1, 1), pop(t - L * 0.35), -0.03)
    if t > L * 0.65:
        label_box(c, W / 2, 470, "¡FBI!", 90, (0.15, 0.3, 0.6), (1, 1, 1), pop(t - L * 0.65), 0.03)

def trajes(c, t, L):
    garden(c, t)
    for i, x in enumerate((240, 860)):
        hazmat_person(c, x, 1880, 1.0, t, 1 if i == 0 else -1)
    if t > L * 0.4:
        for i in range(3):
            bx = 380 + i * 160
            rrect(c, bx - 60, 1560, 120, 170, 12); fill_out(c, (1, 0.85, 0.15), 7)
            radiation(c, bx, 1640, 0.3 * pop(t - L * 0.4 - i * 0.1), 0)
    label_box(c, W / 2, 230, "RESIDUO RADIACTIVO", 64, (1, 0.85, 0.15), s=pop(t), rot=-0.03)

def cta(c, t, L):
    garden(c, t, glow=0.5)
    david(c, 300, 1880, 1.1, t, "smug", "hip")
    radiation(c, 700, 720, 0.5, t)
    question_box(c, t, "¿GENIO O", "PELIGRO PÚBLICO?")

SCENES = dict(hook=hook, scout=scout, detectores=detectores, cobertizo=cobertizo, geiger=geiger_sc,
              maletero=maletero, policia=policia, bomba=bomba, trajes=trajes, cta=cta)
