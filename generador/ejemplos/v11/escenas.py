from extra import *

KINDS["ladron"] = dict(body=(0.82, 0.7, 0.45), hair="slick", hcol=(0.2, 0.14, 0.1))
KINDS["novia"] = dict(body=(0.3, 0.3, 0.38), hair="long", hcol=(0.75, 0.5, 0.2))
KINDS["madre"] = dict(body=(0.55, 0.3, 0.45), hair="bun", hcol=(0.7, 0.7, 0.72))

# ------------------------------------------------------------ primitivas propias
def thief(c, x, y, s, expr, t, arms="down", d=1, prop=None):
    person(c, x, y, s, "ladron", expr, t, arms, d, bob=False, prop=prop)
    by = y - 150 * s
    # solapas y cinturón de gabardina
    for sx in (-1, 1):
        c.move_to(x + sx * 10 * s, by - 135 * s); c.line_to(x + sx * 70 * s, by - 90 * s); c.line_to(x + sx * 20 * s, by - 20 * s); c.close_path()
        fill_out(c, (0.72, 0.6, 0.38), 5 * s)
    rgb(c, (0.55, 0.42, 0.25)); c.rectangle(x - 100 * s, by + 20 * s, 200 * s, 20 * s); c.fill()

def gallery(c, t, col=(0.95, 0.88, 0.8), frames=True, empty_idx=None):
    wall(c, col, (0.55, 0.35, 0.22))
    # moldura del techo
    rgb(c, (0.85, 0.78, 0.7)); c.rectangle(0, 0, W, 90); c.fill(); line(c, [(0, 90), (W, 90)], 6)
    if frames:
        kinds = ("dama", "paisaje", "barco")
        pos = ((90, 360, 260, 330), (420, 300, 260, 380), (750, 380, 250, 300))
        for i, (x, y, w, h) in enumerate(pos):
            frame(c, x, y, w, h, kinds[i], empty=(empty_idx == i))
    # cuerda y postes de museo
    for x in (120, 540, 960):
        rrect(c, x - 14, 1080, 28, 170, 8); fill_out(c, (0.85, 0.7, 0.2), 6)
    c.move_to(120, 1100); c.curve_to(250, 1170, 410, 1170, 540, 1100); c.curve_to(670, 1170, 830, 1170, 960, 1100)
    rgb(c, (0.75, 0.15, 0.2)); c.set_line_width(12); c.stroke()

def guard(c, x, y, s, t, expr="normal", d=1):
    person(c, x, y, s, "guardia", expr, t, "down", d, bob=False)

def canvas_roll(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -20, -110, 40, 220, 18); fill_out(c, (0.95, 0.9, 0.75), 5)
    line(c, [(-20, -40), (20, -40)], 4, (0.6, 0.45, 0.2)); line(c, [(-20, 40), (20, 40)], 4, (0.6, 0.45, 0.2))
    c.restore()

def small_painting(c, x, y, s, k=0, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    frame(c, -60, -75, 120, 150, ("dama", "paisaje", "barco")[k % 3])
    c.restore()

def clock_icon(c, x, y, s, t):
    c.arc(x, y, 90 * s, 0, 2 * math.pi); fill_out(c, (1, 1, 1), 8)
    for i in range(12):
        a = i / 12 * 2 * math.pi
        line(c, [(x + math.cos(a) * 72 * s, y + math.sin(a) * 72 * s), (x + math.cos(a) * 82 * s, y + math.sin(a) * 82 * s)], 4)
    line(c, [(x, y), (x, y - 70 * s)], 8)
    line(c, [(x, y), (x + math.sin(t * 2) * 50 * s, y - math.cos(t * 2) * 50 * s)], 6)

def attic(c, t):
    # desván en penumbra con techo inclinado
    rgb(c, (0.35, 0.25, 0.3)); c.rectangle(0, 0, W, H); c.fill()
    c.move_to(0, 600); c.line_to(W / 2, 80); c.line_to(W, 600); c.line_to(W, 1300); c.line_to(0, 1300); c.close_path()
    rgb(c, (0.55, 0.42, 0.45)); c.fill()
    for i in range(6):
        line(c, [(W / 2, 80), (i * 216, 1300 if i in (0, 5) else 600)], 6, (0.4, 0.28, 0.3))
    rgb(c, (0.42, 0.28, 0.2)); c.rectangle(0, 1300, W, H); c.fill(); line(c, [(0, 1300), (W, 1300)], 8)
    # cuadros por todas partes
    random.seed(12)
    spots = ((180, 700), (380, 560), (700, 560), (900, 700), (250, 950), (540, 420), (830, 950), (540, 800), (110, 1120), (980, 1120))
    for i, (x, y) in enumerate(spots):
        small_painting(c, x, y, 0.9 + random.random() * 0.3, i, (random.random() - 0.5) * 0.15)
    # luz tenue
    g = cairo.RadialGradient(W / 2, 700, 0, W / 2, 700, 700)
    g.add_color_stop_rgba(0, 1, 0.85, 0.5, 0.25); g.add_color_stop_rgba(1, 0, 0, 0, 0.35)
    c.set_source(g); c.rectangle(0, 0, W, H); c.fill()

def canopy_bed(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    for px in (-260, 260):
        rrect(c, px - 14, -420, 28, 420, 8); fill_out(c, (0.45, 0.25, 0.15), 6)
    rrect(c, -290, -450, 580, 50, 12); fill_out(c, (0.7, 0.2, 0.3), 7)
    rrect(c, -260, -150, 520, 120, 20); fill_out(c, (0.95, 0.92, 0.95), 7)
    rrect(c, -270, -60, 540, 70, 14); fill_out(c, (0.5, 0.28, 0.18), 7)
    c.restore()

def horn(c, x, y, s, t=0, glint=True):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-120, -10); c.curve_to(-40, -60, 60, -70, 110, -60); c.line_to(150, -110); c.line_to(170, 0); c.line_to(120, -20)
    c.curve_to(60, -20, -40, 10, -110, 20); c.close_path(); fill_out(c, (0.95, 0.75, 0.25), 7)
    rrect(c, -140, -15, 30, 40, 8); fill_out(c, (0.85, 0.6, 0.2), 5)
    if glint:
        a = 0.5 + 0.5 * math.sin(t * 6)
        star(c, 120, -80, 16 * a + 4, (1, 1, 1))
    c.restore()

def lucerne(c, t):
    g = cairo.LinearGradient(0, 0, 0, 900)
    g.add_color_stop_rgb(0, 0.5, 0.75, 0.98); g.add_color_stop_rgb(1, 0.88, 0.95, 1)
    c.set_source(g); c.rectangle(0, 0, W, H); c.fill()
    # montañas nevadas
    for x0, h, col in ((-100, 520, (0.55, 0.6, 0.72)), (350, 620, (0.48, 0.55, 0.68)), (750, 500, (0.55, 0.6, 0.72))):
        c.move_to(x0, 900); c.line_to(x0 + 300, 900 - h); c.line_to(x0 + 600, 900); c.close_path(); fill_out(c, col, 7)
        c.move_to(x0 + 220, 900 - h * 0.75); c.line_to(x0 + 300, 900 - h); c.line_to(x0 + 380, 900 - h * 0.75)
        c.line_to(x0 + 340, 900 - h * 0.7); c.line_to(x0 + 300, 900 - h * 0.78); c.line_to(x0 + 260, 900 - h * 0.7); c.close_path()
        fill_out(c, (1, 1, 1), 5)
    rgb(c, (0.3, 0.55, 0.85)); c.rectangle(0, 900, W, 200); c.fill()
    for i in range(6):
        x = (i * 200 + t * 40) % (W + 100) - 50
        line(c, [(x, 960 + (i % 3) * 45), (x + 70, 960 + (i % 3) * 45)], 5, (0.7, 0.85, 1))
    rgb(c, (0.45, 0.7, 0.35)); c.rectangle(0, 1100, W, H); c.fill(); line(c, [(0, 1100), (W, 1100)], 7)

def villa(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.rectangle(-260, -380, 520, 380); fill_out(c, (0.98, 0.94, 0.85))
    c.move_to(-300, -380); c.line_to(0, -540); c.line_to(300, -380); c.close_path(); fill_out(c, (0.75, 0.3, 0.25))
    for i in range(3):
        rrect(c, -200 + i * 150, -320, 90, 130, 8); fill_out(c, (0.55, 0.78, 0.95), 6)
    rrect(c, -50, -160, 100, 160, 8); fill_out(c, (0.45, 0.28, 0.17), 6)
    rrect(c, -180, -470, 360, 70, 14); fill_out(c, (0.18, 0.32, 0.58), 6)
    text(c, "MUSEO", 0, -435, 50, (1, 0.85, 0.2), "Anton", 0)
    c.restore()

def trash_bin(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-110, -230); c.line_to(110, -230); c.line_to(90, 0); c.line_to(-90, 0); c.close_path(); fill_out(c, (0.45, 0.5, 0.55), 8)
    for i in range(3):
        line(c, [(-50 + i * 50, -200), (-45 + i * 45, -30)], 5, (0.35, 0.4, 0.45))
    c.restore()

def canal(c, t):
    g = cairo.LinearGradient(0, 0, 0, 900)
    g.add_color_stop_rgb(0, 0.62, 0.66, 0.75); g.add_color_stop_rgb(1, 0.85, 0.86, 0.9)
    c.set_source(g); c.rectangle(0, 0, W, H); c.fill()
    rgb(c, (0.45, 0.6, 0.35)); c.rectangle(0, 700, W, 250); c.fill()
    for x in (150, 520, 900):
        c.rectangle(x - 15, 580, 30, 140); fill_out(c, (0.45, 0.3, 0.18), 6)
        c.arc(x, 560, 90, 0, 2 * math.pi); fill_out(c, (0.3, 0.55, 0.3), 7)
    c.rectangle(-20, 930, W + 40, 50); fill_out(c, (0.7, 0.68, 0.64), 7)
    rgb(c, (0.25, 0.42, 0.45)); c.rectangle(0, 980, W, H); c.fill()
    for i in range(12):
        x = (i * 150 + t * 45) % (W + 150) - 75
        y = 1050 + (i % 4) * 230
        line(c, [(x, y), (x + 80, y)], 6, (0.45, 0.65, 0.68))

# ------------------------------------------------------------ escenas
def hook(c, t, L):
    attic(c, t)
    canopy_bed(c, 760, 1500, 0.8)
    thief(c, 300, 1880, 1.1, "happy", t, "hold", 1, prop=lambda c, x, y, s: small_painting(c, x + 40, y - 30, 0.95, 1, 0.1))
    portada(c, t, "+200 OBRAS", "CERO VENDIDAS")

def museos(c, t, L):
    gallery(c, t)
    p = ease(t / (L * 0.7))
    thief(c, -150 + p * 500, 1880, 1.05, "normal", t, "down")
    person(c, -350 + p * 900, 1880, 1.0, "novia", "normal", t, "down", bob=False)
    if t > L * 0.35:
        s = pop(t - L * 0.35)
        c.save(); c.translate(W / 2, 220); c.rotate(-0.03); c.scale(s, s)
        rrect(c, -380, -70, 760, 140, 26); fill_out(c, (1, 0.97, 0.9), 9)
        text(c, "FRANCIA · SUIZA · BÉLGICA...", 0, 0, 56, (0.15, 0.3, 0.6), "Anton", 0)
        c.restore()

def metodo(c, t, L):
    gallery(c, t, empty_idx=1 if t > L * 0.4 else None)
    person(c, 820, 1880, 1.0, "novia", "smug", t, "down", -1, bob=False)
    # ojo vigilante
    c.save(); c.translate(820, 980); s = pop(t); c.scale(s, s)
    ellipse(c, 0, 0, 80, 46); fill_out(c, (1, 1, 1), 7)
    c.arc(math.sin(t * 3) * 30, 0, 22, 0, 2 * math.pi); rgb(c, OUT); c.fill()
    c.restore()
    hide = t > L * 0.7
    thief(c, 330, 1880, 1.05, "smug" if hide else "normal", t, "down" if hide else "hold", 1,
          prop=None if hide else (lambda c, x, y, s: canvas_roll(c, x + 20, y - 40, 1.0) if t > L * 0.4 else None))
    if hide:
        canvas_roll(c, 330 - 100, 1600, 0.9)
        label_box(c, 330, 1000, "BAJO EL ABRIGO", 56, (1, 0.85, 0.15), s=pop(t - L * 0.7), rot=-0.04)

def mediodia(c, t, L):
    gallery(c, t)
    clock_icon(c, 420, 880, 1.0 * pop(t), 0)
    text(c, "12:00", 620, 880, 80, (1, 1, 1), "Anton", 10)
    p = ease(t / (L * 0.7))
    guard(c, 700 + p * 600, 1880, 1.0, t, "happy", 1)
    if t > L * 0.3:
        sandwich(c, 700 + p * 600 + 120, 1600, 0.6, t)
    thief(c, 280, 1880, 1.05, "smug", t, "hip", 1)
    if t > L * 0.5:
        label_box(c, 800, 1000, "¡A COMER!", 64, (1, 1, 1), s=pop(t - L * 0.5), rot=0.04)

def cuarto(c, t, L):
    attic(c, t)
    canopy_bed(c, 540, 1560, 0.9)
    thief(c, 260, 1880, 1.0, "happy", t, "wave", 1)
    person(c, 820, 1880, 0.95, "novia", "happy", t, "down", -1, bob=False)
    label_box(c, W / 2, 200, "MULHOUSE · FRANCIA", 64, (1, 0.97, 0.9), (0.85, 0.15, 0.2), pop(t), -0.03)
    if t > L * 0.55:
        label_box(c, W / 2, 1040, "MUSEO SECRETO", 76, (1, 0.85, 0.15), s=pop(t - L * 0.55), rot=0.03)

def lucerna(c, t, L):
    lucerne(c, t)
    villa(c, 600, 1500, 1.0)
    label_box(c, 300, 230, "LUCERNA · 2001", 72, (1, 0.97, 0.9), (0.85, 0.15, 0.2), pop(t), -0.04)
    thief(c, 220, 1880, 1.05, "smug", t, "hold", 1, prop=lambda c, x, y, s: horn(c, x + 60, y, 0.7, t))
    if t > L * 0.4:
        s = pop(t - L * 0.4)
        c.save(); c.translate(820, 560); c.scale(s, s)
        burst(c, 0, 0, 170, (1, 0.85, 0.15), 14)
        horn(c, -10, 20, 0.75, t)
        c.restore()

def vuelve(c, t, L):
    gallery(c, t, col=(0.88, 0.92, 0.96))
    p = ease(t / (L * 0.4))
    thief(c, -150 + p * 450, 1880, 1.05, "scared" if t > L * 0.5 else "normal", t, "up" if t > L * 0.7 else "down")
    guard(c, 820, 1880, 1.05, t, "angry", -1)
    label_box(c, W / 2, 220, "2 DÍAS DESPUÉS", 72, (1, 1, 1), s=pop(t), rot=0.03)
    if t > L * 0.45:
        s = pop(t - L * 0.45)
        burst(c, 820, 980, 150 * s, (0.95, 0.25, 0.25), 14)
        text(c, "¡ÉL!", 820, 980, 80 * s, (1, 1, 1), "Anton", 8)
    if t > L * 0.7:
        c.save(); c.rectangle(0, 0, W, H); c.clip()
        bars(c)
        c.restore()

def madre(c, t, L):
    attic(c, t)
    trash_bin(c, 760, 1880, 1.0)
    person(c, 400, 1880, 1.05, "madre", "angry", t, "hold", 1,
           prop=lambda c, x, y, s: small_painting(c, x + 60, y - 20, 0.9, int(t * 2), 0.1))
    random.seed(4)
    for i in range(4):
        ph = (t * 0.8 + i / 4) % 1
        small_painting(c, 600 + ph * 160, 1100 + ph * 400, 0.7 * (1 - ph * 0.5), i, ph * 4)
    label_box(c, W / 2, 230, "SU MADRE", 96, (0.9, 0.2, 0.25), (1, 1, 1), pop(t), -0.03)

def canal_sc(c, t, L):
    canal(c, t)
    label_box(c, W / 2, 230, "AL CANAL", 96, (1, 1, 1), (0.15, 0.3, 0.6), pop(t), 0.03)
    random.seed(9)
    for i in range(5):
        x = 140 + i * 200
        bob = math.sin(t * 2 + i) * 10
        if i < 3 and t > L * 0.35:
            k = ease((t - L * 0.35 - i * 0.2) / 0.8)
            y = 1500 - k * 520
        else:
            y = 1500 + i % 2 * 120
        small_painting(c, x, y + bob, 0.75, i, (random.random() - 0.5) * 0.4)
    if t > L * 0.35:
        for i in range(3):
            line(c, [(140 + i * 200, 700), (140 + i * 200, 1400 - ease((t - L * 0.35 - i * 0.2) / 0.8) * 520)], 5, (0.85, 0.75, 0.5))
        label_box(c, W / 2, 1040, "RESCATADAS", 70, (0.2, 0.7, 0.35), (1, 1, 1), pop(t - L * 0.35), -0.03)

def cta(c, t, L):
    attic(c, t)
    canopy_bed(c, 760, 1500, 0.8)
    thief(c, 300, 1880, 1.1, "smug", t, "hold", 1, prop=lambda c, x, y, s: small_painting(c, x + 40, y - 30, 0.95, 0, 0.1))
    s = pop(t)
    c.save(); c.translate(W / 2, 300); c.scale(s, s)
    rrect(c, -460, -160, 920, 320, 40); fill_out(c, (1, 0.85, 0.15), 10)
    text(c, "¿COLECCIONISTA", 0, -60, 96, OUT, "Anton", 0)
    text(c, "O LADRÓN?", 0, 62, 100, OUT, "Anton", 0)
    c.restore()

SCENES = dict(hook=hook, museos=museos, metodo=metodo, mediodia=mediodia, cuarto=cuarto, lucerna=lucerna,
              vuelve=vuelve, madre=madre, canal=canal_sc, cta=cta)
