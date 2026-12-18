from extra import *

# ------------------------------------------------------------ primitivas propias
def tokyo_day(c, t, grey=False):
    g = cairo.LinearGradient(0, 0, 0, 1100)
    if grey:
        g.add_color_stop_rgb(0, 0.62, 0.66, 0.74); g.add_color_stop_rgb(1, 0.85, 0.86, 0.9)
    else:
        g.add_color_stop_rgb(0, 0.98, 0.72, 0.55); g.add_color_stop_rgb(1, 1, 0.9, 0.75)
    c.set_source(g); c.rectangle(0, 0, W, H); c.fill()
    cloud(c, 80 + (t * 10) % 300, 200, 0.9); cloud(c, 650 - (t * 6) % 200, 340, 0.7)

def prison_wall(c, y=900, h=420):
    # muro largo de hormigón (la calle junto a la prisión de Fuchu)
    c.rectangle(-20, y, W + 40, h); fill_out(c, (0.78, 0.76, 0.72))
    for i in range(9):
        line(c, [(i * 130, y + 10), (i * 130, y + h - 10)], 4, (0.6, 0.58, 0.55))
    c.rectangle(-20, y - 30, W + 40, 36); fill_out(c, (0.66, 0.64, 0.6), 7)
    # pinos detrás del muro
    for x in (120, 420, 760, 1000):
        c.move_to(x - 110, y - 30); c.curve_to(x - 90, y - 160, x + 90, y - 160, x + 110, y - 30); c.close_path()
        fill_out(c, (0.25, 0.5, 0.35), 7)
        c.move_to(x - 70, y - 120); c.curve_to(x - 50, y - 230, x + 50, y - 230, x + 70, y - 120); c.close_path()
        fill_out(c, (0.3, 0.58, 0.4), 7)

def road(c, y=1320):
    rgb(c, (0.36, 0.37, 0.4)); c.rectangle(0, y, W, H - y); c.fill()
    line(c, [(0, y), (W, y)], 8)
    for i in range(6):
        rgb(c, (1, 1, 1)); c.rectangle(i * 220 - 40, y + 330, 120, 14); c.fill()

def cash_box(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -70, -45, 140, 90, 8); fill_out(c, (0.72, 0.74, 0.78), 6)
    line(c, [(-70, -15), (70, -15)], 5)
    rrect(c, -14, -8, 28, 22, 4); fill_out(c, (1, 0.8, 0.2), 4)
    c.restore()

def sedan(c, x, y, s, t, d=1, faces=0, boxes=True, smoke=0.0, moving=False):
    """Berlina de los años 60, vista de lado. y = suelo."""
    c.save(); c.translate(x, y); c.scale(s * d, s)
    body = (0.2, 0.28, 0.45)
    # carrocería baja y larga con aletas
    c.move_to(-300, -40); c.line_to(-300, -120); c.line_to(-180, -130); c.line_to(-120, -215)
    c.line_to(120, -215); c.line_to(190, -130); c.line_to(300, -120); c.line_to(305, -40); c.close_path()
    fill_out(c, body, 9)
    rgb(c, (0.85, 0.87, 0.9)); c.rectangle(-298, -78, 600, 14); c.fill()
    # ventanas
    for wx0, wx1 in ((-105, -5), (15, 115)):
        c.move_to(wx0, -135); c.line_to(wx0 + 12 if wx0 < 0 else wx0, -200); c.line_to(wx1 - (0 if wx0 < 0 else 12), -200); c.line_to(wx1 + (0 if wx0 < 0 else 40), -135); c.close_path()
        fill_out(c, (0.7, 0.88, 1), 6)
    c.restore()
    # caras dentro
    for i in range(faces):
        fx = x + d * s * (-60 + i * 85) if i < 2 else x + d * s * (-60 + (i - 2) * 85)
        fy = y - 165 * s
        c.save(); c.rectangle(x - 200 * s, y - 200 * s, 400 * s, 65 * s); c.clip()
        fy2 = fy + (12 * s if i >= 2 else 0)
        c.arc(fx, fy2, 30 * s, 0, 2 * math.pi); fill_out(c, SKIN, 4)
        c.arc(fx, fy2 - 6 * s, 31 * s, math.pi, 2 * math.pi); c.close_path(); fill_out(c, (0.12, 0.1, 0.1), 4)
        ellipse(c, fx + d * 10 * s, fy2 + 4 * s, 3 * s, 5 * s); rgb(c, OUT); c.fill()
        c.restore()
    if boxes:
        for i in range(2):
            cash_box(c, x - d * s * (230 - i * 10), y - (150 + i * 40) * s, 0.5 * s)
    for wx in (-190, 190):
        a = t * 12 if moving else 0
        c.arc(x + wx * s, y - 30 * s, 48 * s, 0, 2 * math.pi); fill_out(c, (0.12, 0.12, 0.15), 8)
        c.arc(x + wx * s, y - 30 * s, 20 * s, 0, 2 * math.pi); rgb(c, (0.8, 0.8, 0.82)); c.fill()
        line(c, [(x + wx * s, y - 30 * s), (x + wx * s + math.cos(a) * 18 * s, y - 30 * s + math.sin(a) * 18 * s)], 4)
    if smoke > 0:
        random.seed(11)
        for i in range(12):
            ph = (t * 0.7 + i / 12) % 1
            r = (40 + ph * 120) * s * smoke
            c.arc(x + (random.random() - 0.5) * 300 * s, y - 40 * s - ph * 600 * s, r, 0, 2 * math.pi)
            rgb(c, (0.9, 0.9, 0.92), 0.75 * (1 - ph)); c.fill()

def motorbike(c, x, y, s, t, d=1):
    c.save(); c.translate(x, y); c.scale(s * d, s)
    for wx in (-130, 130):
        c.arc(wx, -55, 55, 0, 2 * math.pi); fill_out(c, (0.12, 0.12, 0.15), 8)
        c.arc(wx, -55, 22, 0, 2 * math.pi); rgb(c, (0.8, 0.8, 0.82)); c.fill()
    c.move_to(-150, -90); c.line_to(-40, -150); c.line_to(90, -150); c.line_to(150, -95); c.line_to(60, -70); c.line_to(-90, -70); c.close_path()
    fill_out(c, (0.97, 0.97, 0.98), 8)
    rrect(c, -80, -185, 120, 40, 14); fill_out(c, (0.15, 0.15, 0.2), 6)
    line(c, [(110, -150), (140, -240)], 8); line(c, [(120, -240), (175, -240)], 8)
    rrect(c, 140, -265, 40, 30, 10); fill_out(c, (1, 0.2, 0.2) if int(t * 5) % 2 else (0.5, 0.1, 0.1), 5)
    c.restore()

def helmet(c, x, y, s):
    """Casco blanco de motorista sobre una cabeza en (x, y)."""
    c.arc(x, y - 18 * s, 102 * s, math.pi, 2 * math.pi); c.close_path(); fill_out(c, (0.98, 0.98, 1), 8 * s)
    rrect(c, x - 112 * s, y - 30 * s, 224 * s, 26 * s, 10 * s); fill_out(c, (0.85, 0.85, 0.9), 6 * s)
    rgb(c, (0.85, 0.15, 0.2)); c.rectangle(x - 102 * s, y - 70 * s, 204 * s, 12 * s); c.fill()

def cop(c, x, y, s, expr, t, arms="down", d=1):
    """Falso policía motorista: uniforme azul, casco blanco."""
    person(c, x, y, s, "poli", expr, t, arms, d, bob=False)
    hx, hy = x, y - 150 * s - 140 * s - 70 * s
    helmet(c, hx, hy, s)

def flare(c, x, y, s, t):
    c.save(); c.translate(x, y); c.rotate(-0.4); c.scale(s, s)
    rrect(c, -20, -10, 40, 220, 10); fill_out(c, (0.9, 0.15, 0.2), 7)
    rgb(c, (1, 1, 1)); c.rectangle(-20, 60, 40, 22); c.fill()
    f = 1 + 0.2 * math.sin(t * 25)
    for r, col in ((70, (1, 0.45, 0.1)), (45, (1, 0.8, 0.2)), (22, (1, 1, 0.85))):
        ellipse(c, 0, -40, r * f * 0.7, r * f); rgb(c, col, 0.9); c.fill()
    c.restore()

def speech(c, x, y, w, h, txt, size=60, tail=(-1, 1), col=(1, 1, 1), tcol=OUT, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -w / 2, -h / 2, w, h, 40); fill_out(c, col, 8)
    c.move_to(tail[0] * w * 0.2, h / 2 - 4); c.line_to(tail[0] * w * 0.32, h / 2 + 70); c.line_to(tail[0] * w * 0.05, h / 2 - 4); c.close_path()
    fill_out(c, col, 8); rgb(c, col); c.rectangle(tail[0] * w * 0.22 - 30, h / 2 - 14, 80, 12); c.fill()
    text(c, txt, 0, 0, size, tcol, "Anton", 0)
    c.restore()

def poster(c, x, y, s, rot=0, n=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.rectangle(-110, -150, 220, 300); fill_out(c, (1, 0.98, 0.9), 6)
    rgb(c, (0.85, 0.15, 0.2)); c.rectangle(-110, -150, 220, 56); c.fill()
    text(c, "SE BUSCA", 0, -122, 34, (1, 1, 1), "Anton", 0)
    c.arc(0, 0, 55, 0, 2 * math.pi); fill_out(c, SKIN, 5)
    c.arc(0, -10, 58, math.pi, 2 * math.pi); c.close_path(); fill_out(c, (0.98, 0.98, 1), 5)
    for sx in (-1, 1):
        ellipse(c, sx * 18, 8, 5, 7); rgb(c, OUT); c.fill()
    line(c, [(-14, 30), (14, 30 + (n % 3 - 1) * 4)], 4)
    for i in range(3):
        line(c, [(-80, 85 + i * 20), (80, 85 + i * 20)], 3, (0.6, 0.6, 0.65))
    c.restore()

# ------------------------------------------------------------ escenas
def hook(c, t, L):
    tokyo_day(c, t)
    prison_wall(c, 760, 560)
    road(c, 1320)
    sedan(c, 760, 1700, 1.1, t, -1, boxes=True, smoke=0.6)
    motorbike(c, 170, 1880, 0.75, t, 1)
    cop(c, 380, 1880, 1.1, "smug", t, "hold", 1)
    cash_box(c, 545, 1590, 0.9)
    portada(c, t, "¿UN POLICÍA?", "NO. UN LADRÓN")

def coche(c, t, L):
    tokyo_day(c, t)
    prison_wall(c, 820, 500)
    road(c, 1320)
    x = 1180 - ease(t / (L * 0.8)) * 640
    sedan(c, x, 1760, 1.15, t, -1, faces=4, boxes=True, moving=True)
    label_box(c, 300, 230, "TOKIO · 1968", 72, (1, 0.97, 0.9), (0.85, 0.15, 0.2), pop(t), -0.04)
    if t > L * 0.35:
        s = pop(t - L * 0.35)
        c.save(); c.translate(760, 560); c.rotate(0.04); c.scale(s, s)
        rrect(c, -260, -120, 520, 240, 26); fill_out(c, (1, 0.85, 0.15), 9)
        cash_box(c, -150, 0, 1.0)
        text(c, "PAGAS", 70, -40, 72, OUT, "Anton", 0)
        text(c, "EXTRA", 70, 45, 72, OUT, "Anton", 0)
        c.restore()

def moto(c, t, L):
    tokyo_day(c, t)
    prison_wall(c, 820, 500)
    road(c, 1320)
    sedan(c, 330, 1760, 1.05, t, 1, faces=2)
    p = ease(t / (L * 0.6))
    mx = 1400 - p * 620
    motorbike(c, mx, 1880, 0.95, t, -1)
    cop(c, mx + 10, 1780, 0.85, "angry", t, "down", -1)
    if t > L * 0.55:
        s = pop(t - L * 0.55)
        burst(c, 560, 620, 210 * s, (0.95, 0.25, 0.25), 16)
        text(c, "¡ALTO!", 560, 620, 100 * s, (1, 1, 1), "Anton", 10)

def bomba(c, t, L):
    tokyo_day(c, t, grey=True)
    prison_wall(c, 820, 500)
    road(c, 1320)
    sedan(c, 760, 1620, 0.9, t, 1, faces=0)
    for i, (x, k) in enumerate(((560, "traje"), (740, "r3"))):
        person(c, x + i * 220, 1880, 0.85, k, "scared" if t > L * 0.4 else "normal", t, "down", -1)
    cop(c, 220, 1880, 1.05, "angry", t, "wave", 1)
    speech(c, 560, 470, 700, 200, "¡HAY UNA BOMBA!", 84, (-1, 1), s=pop(t))
    if t > L * 0.5:
        bx, by = 900, 900
        c.arc(bx, by, 60 * pop(t - L * 0.5), 0, 2 * math.pi); fill_out(c, (0.15, 0.15, 0.18), 7)
        line(c, [(bx + 40, by - 40), (bx + 75, by - 90)], 7)
        burst(c, bx + 80, by - 100, 22 + 6 * math.sin(t * 20), (1, 0.7, 0.1), 8)

def humo(c, t, L):
    tokyo_day(c, t, grey=True)
    prison_wall(c, 820, 500)
    road(c, 1320)
    sedan(c, 560, 1720, 1.15, t, 1, faces=0, boxes=True, smoke=min(1, t / 0.6))
    # piernas asomando bajo el coche
    for i in (0, 1):
        line(c, [(780 + i * 30, 1700), (900 + i * 50, 1690 + i * 20)], 14)
        line(c, [(900 + i * 50, 1690 + i * 20), (920 + i * 50, 1650 + i * 20)], 14)
    glow = 0.4 + 0.3 * math.sin(t * 20)
    g = cairo.RadialGradient(560, 1700, 0, 560, 1700, 300)
    g.add_color_stop_rgba(0, 1, 0.3, 0.1, glow); g.add_color_stop_rgba(1, 1, 0.3, 0.1, 0)
    c.set_source(g); c.arc(560, 1700, 300, 0, 2 * math.pi); c.fill()
    if t > L * 0.45:
        s = pop(t - L * 0.45)
        c.save(); c.translate(W / 2, 400); c.rotate(-0.05 + math.sin(t * 30) * 0.01); c.scale(s, s)
        burst(c, 0, 0, 300, (1, 0.85, 0.15), 18)
        text(c, "¡VA A", 0, -55, 96, (0.85, 0.15, 0.2), "Anton", 0)
        text(c, "EXPLOTAR!", 0, 55, 96, (0.85, 0.15, 0.2), "Anton", 0)
        c.restore()

def huyen(c, t, L):
    tokyo_day(c, t, grey=True)
    prison_wall(c, 820, 500)
    road(c, 1320)
    sedan(c, 900, 1650, 0.8, t, 1, faces=0, smoke=1.0)
    p = t / L
    for i, k in enumerate(("traje", "r3", "r1", "r2")):
        x = 640 - i * 150 - p * 500
        person(c, x, 1880 - (i % 2) * 40, 0.8, k, "scared", t + i, "up", -1)
    for i in range(3):
        line(c, [(720 - p * 500, 1500 + i * 60), (820 - p * 500, 1500 + i * 60)], 7, (1, 1, 1))

def seva(c, t, L):
    tokyo_day(c, t)
    prison_wall(c, 820, 500)
    road(c, 1320)
    motorbike(c, 180, 1880, 0.8, t, 1)
    p = ease(t / (L * 0.9))
    x = 560 + p * 700
    sedan(c, x, 1760, 1.1, t, 1, faces=0, boxes=True, moving=True)
    c.save(); c.rectangle(x - 200, 1520, 400, 80); c.clip()
    c.arc(x + 40, 1570, 28, 0, 2 * math.pi); fill_out(c, SKIN, 5)
    c.arc(x + 40, 1562, 30, math.pi, 2 * math.pi); c.close_path(); fill_out(c, (0.98, 0.98, 1), 5)
    c.restore()
    for i in range(4):
        line(c, [(x - 340 - i * 30, 1640 + i * 30), (x - 460 - i * 30, 1640 + i * 30)], 8, (1, 1, 1))
    random.seed(5)
    for i in range(8):
        ph = (t * 0.9 + i / 8) % 1
        money(c, x - 300 - ph * 400, 1550 - math.sin(ph * math.pi) * 250, 0.8, ph * 6 + i)
    label_box(c, W / 2, 360, "¡CON TODO!", 110, (0.2, 0.7, 0.35), (1, 1, 1), pop(t), -0.03)

def bengala(c, t, L):
    rgb(c, (0.18, 0.16, 0.26)); c.rectangle(0, 0, W, H); c.fill()
    g = cairo.RadialGradient(380, 700, 0, 380, 700, 600)
    g.add_color_stop_rgba(0, 1, 0.5, 0.2, 0.45); g.add_color_stop_rgba(1, 1, 0.5, 0.2, 0)
    c.set_source(g); c.rectangle(0, 0, W, H); c.fill()
    flare(c, 380, 820, 1.5 * pop(t), t)
    label_box(c, 380, 300, "SOLO UNA BENGALA", 70, (1, 1, 1), s=pop(t), rot=-0.04)
    if t > L * 0.45:
        s = pop(t - L * 0.45)
        motorbike(c, 760, 1880, 0.9 * s, t, -1)
        c.save(); c.translate(760, 1560); c.scale(s, s)
        rrect(c, -150, -38, 300, 76, 14); fill_out(c, (1, 1, 1), 6)
        text(c, "PINTURA", 0, 0, 52, OUT, "Anton", 0)
        c.restore()
        # brocha
        c.save(); c.translate(980, 1500 + math.sin(t * 6) * 20); c.rotate(-0.6)
        rrect(c, -12, -120, 24, 120, 8); fill_out(c, (0.6, 0.4, 0.2), 5)
        rrect(c, -26, 0, 52, 60, 8); fill_out(c, (1, 1, 1), 5)
        c.restore()

def busca(c, t, L):
    wall(c, (0.9, 0.85, 0.72), (0.5, 0.45, 0.4))
    random.seed(2)
    k = 0
    for r in range(3):
        for q in range(4):
            if t > k * 0.12:
                poster(c, 150 + q * 260, 260 + r * 330, 0.95, (random.random() - 0.5) * 0.15, k)
            k += 1
    n = int(min(1, t / (L * 0.7)) * 110000)
    s = pop(t)
    c.save(); c.translate(W / 2, 1060); c.scale(s, s)
    rrect(c, -400, -80, 800, 160, 30); fill_out(c, (0.85, 0.15, 0.2), 9)
    text(c, f"{n:,}".replace(",", ".") + " SOSPECHOSOS", 0, 0, 72, (1, 1, 1), "Anton", 0)
    c.restore()
    for i, x in enumerate((260, 820)):
        person(c, x, 1880, 0.95, "poli", "confused", t + i, "hip", 1 if i == 0 else -1)
    if t > L * 0.6:
        qmark(c, 540, 1600, 1.1, t)

def cta(c, t, L):
    tokyo_day(c, t)
    prison_wall(c, 760, 560)
    road(c, 1320)
    sedan(c, 740, 1700, 1.05, t, -1, faces=0, smoke=0.5)
    cop(c, 300, 1880, 1.1, "smug", t, "wave", 1)
    s = pop(t)
    c.save(); c.translate(W / 2, 300); c.scale(s, s)
    rrect(c, -440, -160, 880, 320, 40); fill_out(c, (1, 0.85, 0.15), 10)
    text(c, "¿TE HABRÍAS", 0, -60, 100, OUT, "Anton", 0)
    text(c, "BAJADO?", 0, 62, 100, OUT, "Anton", 0)
    c.restore()

SCENES = dict(hook=hook, coche=coche, moto=moto, bomba=bomba, humo=humo, huyen=huyen,
              seva=seva, bengala=bengala, busca=busca, cta=cta)
