from extra import *

# ------------------------------------------------------------ primitivas propias
def tropical_sky(c):
    g = cairo.LinearGradient(0, 0, 0, 900)
    g.add_color_stop_rgb(0, 0.2, 0.65, 0.95); g.add_color_stop_rgb(1, 0.75, 0.92, 1)
    c.set_source(g); c.rectangle(0, 0, W, H); c.fill()
    c.arc(900, 180, 80, 0, 2 * math.pi); fill_out(c, (1, 0.9, 0.3), 8)

def palm(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-14, 0); c.curve_to(-20, -150, 10, -300, 20, -420); c.line_to(40, -420); c.curve_to(30, -300, 10, -150, 14, 0); c.close_path()
    fill_out(c, (0.6, 0.42, 0.22), 6)
    w = math.sin(t * 2) * 0.06
    for a in (-2.6, -2.0, -1.3, -0.6, 0.0):
        c.save(); c.translate(30, -420); c.rotate(a + w)
        c.move_to(0, 0); c.curve_to(60, -50, 140, -40, 200, 20); c.curve_to(130, 0, 60, 10, 0, 0); c.close_path()
        fill_out(c, (0.2, 0.6, 0.3), 5); c.restore()
    c.restore()

def grass_roll(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -90, -40, 180, 80, 40); fill_out(c, (0.3, 0.72, 0.3), 6)
    c.arc(90 - 40, 0, 34, 0, 2 * math.pi); fill_out(c, (0.55, 0.38, 0.22), 5)
    c.arc(90 - 40, 0, 16, 0, 2 * math.pi); rgb(c, OUT); c.set_line_width(4); c.stroke()
    c.restore()

def shop(c, x=60, y=500, w=560, h=900):
    c.rectangle(x, y, w, h); fill_out(c, (1, 0.93, 0.75))
    rrect(c, x + 20, y + 40, w - 40, 150, 18); fill_out(c, (0.25, 0.6, 0.3))
    text(c, "GRAMA", x + w / 2, y + 85, 54, (1, 1, 1), "Anton", 6)
    text(c, "SINTÉTICA", x + w / 2, y + 150, 54, (1, 0.9, 0.3), "Anton", 6)
    # toldo
    for i in range(7):
        c.rectangle(x + i * w / 7, y + 210, w / 7, 70); fill_out(c, (0.3, 0.7, 0.35) if i % 2 else (1, 1, 1), 5)
    rrect(c, x + 40, y + 340, 220, 300, 10); fill_out(c, (0.6, 0.85, 1), 7)
    rrect(c, x + w - 200, y + 380, 150, h - 380, 10); fill_out(c, (0.45, 0.28, 0.17), 7)
    for i in range(2):
        grass_roll(c, x + 150, y + 520 + i * 90, 0.8)

def bank(c, x=640, y=440, w=420, h=960):
    c.rectangle(x, y, w, h); fill_out(c, (0.82, 0.86, 0.9))
    c.move_to(x - 20, y); c.line_to(x + w / 2, y - 120); c.line_to(x + w + 20, y); c.close_path(); fill_out(c, (0.7, 0.75, 0.82))
    rrect(c, x + 20, y + 30, w - 40, 140, 18); fill_out(c, (0.18, 0.32, 0.58))
    text(c, "BANCO", x + w / 2, y + 70, 54, (1, 0.85, 0.2), "Anton", 6)
    text(c, "CENTRAL", x + w / 2, y + 135, 54, (1, 0.85, 0.2), "Anton", 6)
    for cx in range(4):
        c.rectangle(x + 40 + cx * (w - 80) / 3 - 18, y + 220, 36, h - 260); fill_out(c, (0.92, 0.94, 0.96), 6)

def underground(c, top=1000):
    for i, col in enumerate(((0.62, 0.4, 0.22), (0.55, 0.35, 0.19), (0.48, 0.3, 0.16))):
        rgb(c, col); c.rectangle(0, top + i * 320, W, 340); c.fill()
    line(c, [(0, top), (W, top)], 8)
    random.seed(1)
    for i in range(30):
        ellipse(c, random.random() * W, top + 40 + random.random() * (H - top - 60), 14, 9); rgb(c, (0.38, 0.24, 0.12)); c.fill()

def shovel(c, x, y, s, t, ph=0):
    a = math.sin(t * 8 + ph) * 0.35
    c.save(); c.translate(x, y); c.rotate(0.6 + a); c.scale(s, s)
    line(c, [(0, -120), (0, 60)], 10, (0.55, 0.35, 0.18))
    c.move_to(-30, 60); c.line_to(30, 60); c.line_to(20, 120); c.line_to(0, 135); c.line_to(-20, 120); c.close_path()
    fill_out(c, (0.7, 0.72, 0.76), 5)
    c.restore()

def nota_real(c, x, y, s, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -80, -38, 160, 76, 8); fill_out(c, (0.95, 0.72, 0.45), 5)
    c.arc(-40, 0, 22, 0, 2 * math.pi); rgb(c, (0.85, 0.55, 0.3)); c.fill()
    text(c, "50", 35, 0, 40, (0.55, 0.3, 0.15), "Anton", 0)
    c.restore()

def vault_room(c, t, hole=0.0, open_door=0.0):
    rgb(c, (0.55, 0.58, 0.64)); c.rectangle(0, 0, W, H); c.fill()
    for r in range(8):
        for q in range(6):
            rrect(c, 30 + q * 175, 120 + r * 120, 160, 105, 8); rgb(c, (0.6, 0.63, 0.7)); c.fill()
    rgb(c, (0.4, 0.42, 0.48)); c.rectangle(0, 1450, W, H); c.fill(); line(c, [(0, 1450), (W, 1450)], 8)
    if hole > 0:
        ellipse(c, 780, 1600, 170 * hole, 60 * hole); fill_out(c, (0.1, 0.07, 0.05), 7)

def stacks(c, n, x0=120, y0=1440, cols=6):
    for i in range(n):
        x = x0 + (i % cols) * 150; y = y0 - (i // cols) * 60
        rrect(c, x, y - 50, 130, 50, 6); fill_out(c, (0.95, 0.72, 0.45), 5)
        line(c, [(x + 55, y - 50), (x + 55, y)], 6, (0.85, 0.85, 0.9))

# ------------------------------------------------------------ escenas
def hook(c, t, L):
    tropical_sky(c)
    shop(c, 40, 620, 520, 380)
    bank(c, 620, 640, 420, 360)
    underground(c, 1000)
    # túnel que avanza
    p = min(1, 0.35 + t / L * 0.65)
    rrect(c, 300, 1090, 60, 40, 10)
    c.rectangle(300, 1000, 70, 160); fill_out(c, (0.12, 0.08, 0.06), 6)
    rrect(c, 300, 1120, 120 + p * 560, 130, 60); fill_out(c, (0.12, 0.08, 0.06), 7)
    person(c, 300 + p * 560, 1880, 1.0, "r1", "smug", t, "hold", 1, prop=lambda c, x, y, s: shovel(c, x, y, s, t))
    person(c, 220, 1880, 0.95, "r3", "happy", t, "hold", 1, prop=lambda c, x, y, s: grass_roll(c, x + 40, y, 0.6))
    portada(c, t, "VENDÍAN CÉSPED...", "Y CAVABAN")

def casa(c, t, L):
    tropical_sky(c)
    palm(c, 120, 1420, 1.0, t)
    shop(c, 230, 560, 460, 860)
    bank(c, 760, 760, 300, 660)
    street(c)
    if t < L * 0.35:
        rgb(c, (1, 0.97, 0.88)); rrect(c, 250, 590, 420, 200, 18); c.fill_preserve(); rgb(c, OUT); c.set_line_width(8); c.stroke()
        text(c, "SE ALQUILA", 460, 690, 64, (0.85, 0.15, 0.2), "Anton", 0)
    label_box(c, W / 2, 260, "FORTALEZA · BRASIL", 80, (1, 0.97, 0.9), (0.2, 0.55, 0.3), pop(t), -0.03)
    person(c, 300, 1880, 1.0, "r3", "smug", t, "wave")
    person(c, 700, 1880, 0.95, "r1", "happy", t, "hold", -1, prop=lambda c, x, y, s: grass_roll(c, x - 40, y, 0.6))

def cavan(c, t, L):
    tropical_sky(c)
    c.save(); c.rectangle(0, 0, W, 940); c.clip()
    shop(c, 260, 160, 560, 780)
    person(c, 190, 930, 0.6, "r3", "happy", t, "hold", 1, prop=lambda c, x, y, s: grass_roll(c, x + 30, y, 0.5))
    person(c, 920, 930, 0.6, "r2", "happy", t, "wave", -1)
    c.restore()
    underground(c, 940)
    label_box(c, 200, 1010, "POR DENTRO...", 48, (1, 1, 1), s=1.0, rot=-0.04)
    for i, x in enumerate((260, 560, 860)):
        if t > L * 0.3 or i == 0:
            person(c, x, 1880, 0.95, ("r1", "r4", "r3")[i], "smug", t + i, "hold", 1, prop=lambda c, xx, yy, s, i=i: shovel(c, xx, yy, s, t, i))
    random.seed(3)
    for i in range(10):
        ph = (t * 1.5 + i / 10) % 1
        ellipse(c, 150 + random.random() * 800, 1450 - math.sin(ph * math.pi) * 200, 16, 12); rgb(c, (0.45, 0.3, 0.15)); c.fill()

def tunel(c, t, L):
    tropical_sky(c)
    shop(c, 20, 500, 340, 400)
    bank(c, 700, 420, 360, 480)
    underground(c, 900)
    p = min(1, t / (L * 0.8))
    c.rectangle(120, 900, 70, 280); fill_out(c, (0.12, 0.08, 0.06), 6)
    rrect(c, 120, 1120, 90 + p * 820, 140, 60); fill_out(c, (0.12, 0.08, 0.06), 7)
    # tubo de ventilación
    line(c, [(150, 860), (150, 1150), (150 + p * 800, 1150)], 12, (0.75, 0.78, 0.82))
    # bóveda arriba a la derecha bajo el banco
    rrect(c, 760, 930, 260, 150, 12); fill_out(c, (0.6, 0.63, 0.7), 7)
    text(c, "CÁMARA", 890, 1005, 46, OUT, "Anton", 0)
    person(c, 120 + p * 820, 1880, 0.95, "r1", "smug", t, "hold", 1, prop=lambda c, x, y, s: shovel(c, x, y, s, t))
    c.save(); c.translate(W / 2, 260); c.scale(pop(t), pop(t))
    rrect(c, -260, -90, 520, 180, 30); fill_out(c, (1, 0.85, 0.15), 9)
    text(c, f"{int(p * 80)} METROS", 0, 0, 96, OUT, "Anton", 0)
    c.restore()

def finde(c, t, L):
    vault_room(c, t, hole=min(1, max(0.01, (t - L * 0.35) / 0.4)))
    for i, d in enumerate(("SÁB", "DOM")):
        s = pop(t - i * 0.3) if t > i * 0.3 else 0
        if s:
            c.save(); c.translate(320 + i * 440, 420); c.rotate((-1) ** i * 0.05); c.scale(s, s)
            rrect(c, -170, -170, 340, 340, 20); fill_out(c, (1, 1, 1), 9)
            c.rectangle(-170, -170, 340, 90); fill_out(c, (0.85, 0.15, 0.2), 9)
            text(c, "AGO 2005", 0, -125, 44, (1, 1, 1), "Anton", 0)
            text(c, d, 0, 40, 110, OUT, "Anton", 0)
            c.restore()
    if t > L * 0.55:
        k = ease((t - L * 0.55) / 0.5)
        burst(c, 780, 1560, 150 * pop(t - L * 0.55), (1, 0.85, 0.15))
        person(c, 780, 1880 + (1 - k) * 300, 1.0, "r1", "happy", t, "up")
    person(c, 220, 1880, 0.9, "guardia", "normal", t, "down") if False else None

def billetes(c, t, L):
    vault_room(c, t, hole=1.0)
    n = min(21, int(t / (L * 0.8) * 21))
    stacks(c, n, 40, 1440, 7)
    random.seed(9)
    for i in range(10):
        ph = (t * 0.8 + i / 10) % 1
        nota_real(c, 100 + random.random() * 880, 300 + ph * 900, 0.9, ph * 5 + i)
    # báscula
    c.save(); c.translate(W / 2, 330); c.scale(pop(t), pop(t))
    rrect(c, -330, -110, 660, 220, 30); fill_out(c, (1, 1, 1), 9)
    text(c, "3,5 TONELADAS", 0, 0, 92, (0.85, 0.15, 0.2), "Anton", 0)
    c.restore()
    person(c, 260, 1880, 1.0, "r1", "happy", t, "hold", 1, prop=lambda c, x, y, s: moneybag(c, x + 30, y + 30, 0.5))
    person(c, 820, 1880, 1.0, "r3", "happy", t, "up", -1)

def total(c, t, L):
    rgb(c, (0.2, 0.55, 0.3)); c.rectangle(0, 0, W, H); c.fill()
    rgb(c, (1, 0.85, 0.15)); c.move_to(W / 2, 120); c.line_to(W - 60, 860); c.line_to(W / 2, 1600); c.line_to(60, 860); c.close_path(); c.fill()
    c.arc(W / 2, 860, 330, 0, 2 * math.pi); rgb(c, (0.15, 0.3, 0.6)); c.fill()
    n = int(min(1, t / (L * 0.7)) * 165)
    s = pop(t)
    c.save(); c.translate(W / 2, 860); c.scale(s, s)
    text(c, str(n), 0, -60, 230, (1, 1, 1), "Anton", 12)
    text(c, "MILLONES DE REALES", 0, 110, 52, (1, 0.9, 0.3), "Anton", 8)
    c.restore()
    if t > L * 0.5:
        label_box(c, W / 2, 300, "RÉCORD EN BRASIL", 80, (0.9, 0.2, 0.25), (1, 1, 1), pop(t - L * 0.5), -0.04)
    random.seed(4)
    for i in range(8):
        ph = (t * 0.6 + i / 8) % 1
        nota_real(c, 80 + random.random() * 920, 1450 + ph * 400, 1.0, ph * 4 + i)

def lunes(c, t, L):
    vault_room(c, t, hole=1.0)
    stacks(c, 2, 100, 1440)
    label_box(c, W / 2, 280, "LUNES", 96, (1, 0.97, 0.9), (0.85, 0.15, 0.2), pop(t), 0.03)
    p = ease(t / 0.8)
    for i, (x, k) in enumerate(((240, "traje"), (470, "r2"))):
        person(c, x - (1 - p) * 500, 1880, 1.0, k, "scared" if t > L * 0.4 else "normal", t, "up" if t > L * 0.4 else "down")
    if t > L * 0.4:
        label_box(c, 780, 1010, "¿Y EL DINERO?", 60, (1, 1, 1), s=pop(t - L * 0.4), rot=-0.04)
        qmark(c, 780, 760, 1.2, t)

def nunca(c, t, L):
    rgb(c, (0.22, 0.22, 0.3)); c.rectangle(0, 0, W, H); c.fill()
    for i in range(6):
        x = 150 + (i % 3) * 390; y = 560 + (i // 3) * 360
        a = 1.0 if i < 2 else max(0, 1 - (t - 0.3 - i * 0.25) * 1.5)
        if a > 0.02:
            c.save(); c.push_group(); moneybag(c, x, y, 0.9); c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()
        else:
            qmark(c, x, y, 1.0, t + i)
    label_box(c, W / 2, 230, "+ DE LA MITAD", 90, (0.9, 0.2, 0.25), (1, 1, 1), pop(t), -0.03)
    label_box(c, W / 2, 1060, "NUNCA APARECIÓ", 70, (1, 1, 1), s=pop(t - 0.5) if t > 0.5 else 0.01, rot=0.03)
    person(c, W / 2, 1880, 1.05, "poli", "confused", t, "hip")

def cta(c, t, L):
    tropical_sky(c)
    shop(c, 40, 620, 520, 380)
    bank(c, 620, 640, 420, 360)
    underground(c, 1000)
    c.rectangle(300, 1000, 70, 160); fill_out(c, (0.12, 0.08, 0.06), 6)
    rrect(c, 300, 1120, 680, 130, 60); fill_out(c, (0.12, 0.08, 0.06), 7)
    person(c, 280, 1880, 1.0, "r3", "smug", t, "hold", 1, prop=lambda c, x, y, s: grass_roll(c, x + 40, y, 0.6))
    person(c, 800, 1880, 1.0, "r1", "happy", t, "hold", -1, prop=lambda c, x, y, s: shovel(c, x, y, s, t))
    s = pop(t)
    c.save(); c.translate(W / 2, 250); c.scale(s, s)
    rrect(c, -430, -150, 860, 300, 40); fill_out(c, (1, 0.85, 0.15), 10)
    text(c, "¿GENIOS", 0, -55, 100, OUT, "Anton", 0)
    text(c, "O LOCOS?", 0, 60, 100, OUT, "Anton", 0)
    c.restore()

SCENES = dict(hook=hook, casa=casa, cavan=cavan, tunel=tunel, finde=finde, billetes=billetes,
              total=total, lunes=lunes, nunca=nunca, cta=cta)
