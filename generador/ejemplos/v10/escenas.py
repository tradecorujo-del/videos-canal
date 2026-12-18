from extra import *

KINDS["cacique"] = dict(body=(0.78, 0.16, 0.18), hair="short", hcol=(0.45, 0.25, 0.12), mustache=True, mcol=(0.45, 0.25, 0.12))
KINDS["colono"] = dict(body=(0.45, 0.35, 0.25), hair="short", hcol=(0.6, 0.35, 0.15))
KINDS["colona"] = dict(body=(0.35, 0.45, 0.6), hair="bun", hcol=(0.7, 0.5, 0.25))

PARCH = (0.98, 0.92, 0.75)

# ------------------------------------------------------------ primitivas propias
def macgregor(c, x, y, s, expr, t, arms="down", d=1, prop=None):
    person(c, x, y, s, "cacique", expr, t, arms, d, bob=False, prop=prop)
    by = y - 150 * s
    # charreteras doradas y botones
    for sx in (-1, 1):
        ellipse(c, x + sx * 85 * s, by - 105 * s, 38 * s, 16 * s); fill_out(c, (1, 0.8, 0.2), 5 * s)
    for i in range(4):
        c.arc(x, by - 70 * s + i * 40 * s, 8 * s, 0, 2 * math.pi); fill_out(c, (1, 0.85, 0.2), 3 * s)
    # sombrero bicornio
    hx, hy = x, by - 140 * s - 70 * s
    c.move_to(hx - 140 * s, hy - 60 * s); c.curve_to(hx - 60 * s, hy - 200 * s, hx + 60 * s, hy - 200 * s, hx + 140 * s, hy - 60 * s)
    c.curve_to(hx + 40 * s, hy - 100 * s, hx - 40 * s, hy - 100 * s, hx - 140 * s, hy - 60 * s); c.close_path()
    fill_out(c, (0.12, 0.1, 0.12), 7 * s)
    c.arc(hx + 20 * s, hy - 130 * s, 14 * s, 0, 2 * math.pi); fill_out(c, (1, 0.85, 0.2), 4 * s)

def map_scroll(c, x, y, s, t, label=True):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -240, -170, 480, 340, 14); fill_out(c, PARCH, 8)
    rgb(c, (0.5, 0.75, 0.95)); c.rectangle(-225, -155, 450, 310); c.fill()
    c.move_to(-200, 150); c.curve_to(-220, 40, -120, -80, -30, -120); c.curve_to(60, -160, 160, -100, 200, -40)
    c.curve_to(220, 40, 160, 150, 120, 150); c.close_path(); fill_out(c, (0.45, 0.75, 0.4), 6)
    for px, py in ((-60, 20), (40, -40), (90, 60)):
        c.move_to(px - 25, py + 15); c.line_to(px, py - 25); c.line_to(px + 25, py + 15); c.close_path(); fill_out(c, (0.3, 0.55, 0.3), 4)
    star(c, 0, 50, 22, (0.9, 0.2, 0.2))
    if label:
        text(c, "POYAIS", 0, -95, 56, (0.85, 0.15, 0.2), "Anton", 6, scol=(1, 1, 1))
    c.restore()

def london(c, t):
    g = cairo.LinearGradient(0, 0, 0, 1100)
    g.add_color_stop_rgb(0, 0.72, 0.74, 0.8); g.add_color_stop_rgb(1, 0.92, 0.9, 0.86)
    c.set_source(g); c.rectangle(0, 0, W, H); c.fill()
    cloud(c, 60 + (t * 8) % 200, 160, 1.0); cloud(c, 680 - (t * 5) % 150, 300, 0.8)
    # cúpula al fondo (catedral de San Pablo, ya existía)
    c.rectangle(380, 620, 320, 260); fill_out(c, (0.82, 0.8, 0.76), 7)
    c.arc(540, 620, 150, math.pi, 2 * math.pi); c.close_path(); fill_out(c, (0.72, 0.74, 0.7), 7)
    c.rectangle(525, 420, 30, 60); fill_out(c, (0.72, 0.74, 0.7), 6)
    # casas de ladrillo
    for i, (x, w, h) in enumerate(((-20, 330, 720), (760, 340, 760))):
        c.rectangle(x, 1400 - h, w, h); fill_out(c, (0.68, 0.35, 0.25))
        for r in range(3):
            for q in range(2):
                rrect(c, x + 50 + q * 150, 1400 - h + 60 + r * 200, 90, 130, 6); fill_out(c, (0.95, 0.9, 0.7), 6)
        for k in range(2):
            c.rectangle(x + 60 + k * 170, 1400 - h - 60, 40, 60); fill_out(c, (0.55, 0.3, 0.22), 6)
    # calle empedrada
    rgb(c, (0.55, 0.52, 0.5)); c.rectangle(0, 1400, W, H); c.fill(); line(c, [(0, 1400), (W, 1400)], 8)
    random.seed(3)
    for i in range(40):
        ellipse(c, random.random() * W, 1430 + random.random() * 480, 26, 12); rgb(c, (0.48, 0.45, 0.43)); c.fill()

def book(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -380, -260, 760, 520, 16); fill_out(c, (0.45, 0.22, 0.15), 9)
    for sx in (-1, 1):
        c.rectangle(sx * 185 - 175, -235, 350, 470); fill_out(c, PARCH, 6)
    line(c, [(0, -240), (0, 240)], 6)
    # página izquierda: palmera y sol
    c.arc(-90, -140, 40, 0, 2 * math.pi); fill_out(c, (1, 0.85, 0.2), 5)
    line(c, [(-230, 150), (-220, -60)], 12, (0.55, 0.38, 0.2))
    for a in (-2.6, -1.9, -1.2, -0.5):
        c.save(); c.translate(-220, -60); c.rotate(a + math.sin(t * 2) * 0.05)
        c.move_to(0, 0); c.curve_to(40, -30, 90, -25, 120, 10); c.curve_to(80, 0, 40, 5, 0, 0); c.close_path()
        fill_out(c, (0.2, 0.6, 0.3), 4); c.restore()
    rgb(c, (0.4, 0.7, 0.95)); c.rectangle(-345, 160, 320, 60); c.fill()
    # página derecha: edificio con columnas
    c.move_to(60, -60); c.line_to(185, -150); c.line_to(310, -60); c.close_path(); fill_out(c, (0.95, 0.85, 0.6), 5)
    c.rectangle(70, -60, 230, 170); fill_out(c, (1, 0.95, 0.8), 5)
    for i in range(4):
        c.rectangle(90 + i * 55, -45, 20, 150); fill_out(c, (0.92, 0.88, 0.8), 4)
    text(c, "ÓPERA", 185, 170, 50, (0.85, 0.15, 0.2), "Anton", 0)
    c.restore()

def bond(c, x, y, s, rot=0, txt="BONO"):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -110, -70, 220, 140, 8); fill_out(c, PARCH, 6)
    rrect(c, -95, -55, 190, 110, 6); rgb(c, (0.6, 0.45, 0.2)); c.set_line_width(3); c.stroke()
    text(c, txt, 0, -15, 36, (0.55, 0.3, 0.15), "Anton", 0)
    c.arc(60, 30, 18, 0, 2 * math.pi); fill_out(c, (0.85, 0.2, 0.2), 4)
    c.restore()

def poyais_note(c, x, y, s, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -90, -45, 180, 90, 8); fill_out(c, (0.85, 0.92, 0.95), 5)
    text(c, "POYAIS", 0, -12, 34, (0.15, 0.3, 0.6), "Anton", 0)
    text(c, "$", -60, 20, 30, (0.15, 0.3, 0.6), "Anton", 0)
    text(c, "1", 60, 20, 30, (0.15, 0.3, 0.6), "Anton", 0)
    c.restore()

def coin(c, x, y, s):
    c.arc(x, y, 30 * s, 0, 2 * math.pi); fill_out(c, (1, 0.8, 0.2), 5 * s)
    c.arc(x, y, 18 * s, 0, 2 * math.pi); rgb(c, (0.85, 0.6, 0.1)); c.set_line_width(4 * s); c.stroke()

def sea(c, t, top=1100, night=False):
    g = cairo.LinearGradient(0, 0, 0, top)
    if night:
        g.add_color_stop_rgb(0, 0.2, 0.22, 0.38); g.add_color_stop_rgb(1, 0.45, 0.4, 0.55)
    else:
        g.add_color_stop_rgb(0, 0.45, 0.72, 0.98); g.add_color_stop_rgb(1, 0.85, 0.93, 1)
    c.set_source(g); c.rectangle(0, 0, W, H); c.fill()
    rgb(c, (0.15, 0.35, 0.65) if not night else (0.12, 0.18, 0.35)); c.rectangle(0, top, W, H - top); c.fill()
    for i in range(14):
        x = (i * 160 + t * 50) % (W + 200) - 100
        y = top + 60 + (i % 5) * 150
        c.move_to(x, y); c.curve_to(x + 20, y - 20, x + 50, y - 20, x + 70, y); rgb(c, (0.6, 0.8, 1), 0.8); c.set_line_width(6); c.stroke()

def ship(c, x, y, s, t):
    bob = math.sin(t * 2.5 + x) * 8
    c.save(); c.translate(x, y + bob); c.rotate(math.sin(t * 2 + x) * 0.03); c.scale(s, s)
    c.move_to(-220, -60); c.line_to(220, -60); c.line_to(170, 40); c.line_to(-180, 40); c.close_path(); fill_out(c, (0.5, 0.3, 0.15), 8)
    rgb(c, (0.85, 0.8, 0.6)); c.rectangle(-200, -40, 390, 12); c.fill()
    for mx, h in ((-80, 360), (80, 300)):
        line(c, [(mx, -60), (mx, -60 - h)], 9, (0.4, 0.25, 0.12))
        for k in range(2):
            yy = -80 - h + 40 + k * h * 0.45
            c.move_to(mx - 90, yy); c.curve_to(mx - 70, yy + 60, mx + 70, yy + 60, mx + 90, yy)
            c.line_to(mx + 80, yy + h * 0.38); c.line_to(mx - 80, yy + h * 0.38); c.close_path(); fill_out(c, (0.98, 0.96, 0.9), 6)
    c.restore()

def jungle(c, t, dark=False):
    g = cairo.LinearGradient(0, 0, 0, 1100)
    if dark:
        g.add_color_stop_rgb(0, 0.25, 0.3, 0.38); g.add_color_stop_rgb(1, 0.5, 0.55, 0.55)
    else:
        g.add_color_stop_rgb(0, 0.4, 0.75, 0.95); g.add_color_stop_rgb(1, 0.9, 0.95, 0.85)
    c.set_source(g); c.rectangle(0, 0, W, H); c.fill()
    random.seed(8)
    for layer, col in enumerate(((0.15, 0.45, 0.25), (0.2, 0.55, 0.3), (0.25, 0.62, 0.32))):
        for i in range(7):
            x = i * 170 + random.random() * 60 - 40
            y = 760 + layer * 120
            r = 150 + random.random() * 60
            c.arc(x, y, r, 0, 2 * math.pi)
            rgb(c, tuple(v * (0.7 if dark else 1) for v in col)); c.fill()
    rgb(c, (0.88, 0.8, 0.55) if not dark else (0.6, 0.55, 0.4)); c.rectangle(0, 1250, W, H); c.fill()
    line(c, [(0, 1250), (W, 1250)], 7)

def court(c, t):
    rgb(c, (0.55, 0.38, 0.25)); c.rectangle(0, 0, W, H); c.fill()
    for i in range(6):
        rrect(c, 40 + i * 175, 80, 140, 520, 8); rgb(c, (0.6, 0.42, 0.28)); c.fill()
    c.rectangle(-20, 620, W + 40, 330); fill_out(c, (0.42, 0.26, 0.16))
    rrect(c, 300, 660, 480, 110, 14); fill_out(c, (0.3, 0.18, 0.1))
    text(c, "TRIBUNAL · PARÍS", 540, 715, 52, (1, 0.85, 0.3), "Anton", 0)
    rgb(c, (0.68, 0.5, 0.34)); c.rectangle(0, 950, W, H); c.fill(); line(c, [(0, 950), (W, 950)], 8)

def judge(c, x, y, s, t):
    c.save(); c.rectangle(0, 0, W, 640); c.clip()
    person(c, x, y, s, "joyero", "confused", t, "down", -1, bob=False)
    c.restore()
    # toga y birrete
    hx, hy = x, y - 150 * s - 140 * s - 70 * s
    rrect(c, hx - 80 * s, hy - 130 * s, 160 * s, 50 * s, 6 * s); fill_out(c, (0.1, 0.1, 0.12), 6 * s)

def gavel(c, x, y, s, t):
    a = -0.6 + abs(math.sin(t * 5)) * 0.8
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s)
    line(c, [(0, 0), (130, 0)], 12, (0.45, 0.25, 0.12))
    rrect(c, 120, -40, 60, 80, 10); fill_out(c, (0.5, 0.28, 0.14), 6)
    c.restore()

# ------------------------------------------------------------ escenas
def hook(c, t, L):
    jungle(c, t)
    p = ease(t / 1.2)
    map_scroll(c, 760, 980, 0.95 + 0.03 * math.sin(t * 3), t)
    macgregor(c, 300, 1880, 1.1, "smug", t, "wave", 1)
    for i in range(5):
        ph = (t * 0.6 + i / 5) % 1
        bond(c, 620 + i * 90, 1750 - ph * 400, 0.7, ph * 3 + i, "TIERRA")
    portada(c, t, "250 PERSONAS", "LE CREYERON")

def principe(c, t, L):
    london(c, t)
    label_box(c, 300, 230, "LONDRES · 1821", 72, (1, 0.97, 0.9), (0.85, 0.15, 0.2), pop(t), -0.04)
    macgregor(c, 380, 1880, 1.1, "smug", t, "wave", 1)
    person(c, 820, 1880, 0.85, "traje", "happy", t, "down", -1)
    if t > L * 0.45:
        s = pop(t - L * 0.45)
        c.save(); c.translate(720, 600); c.rotate(0.03); c.scale(s, s)
        burst(c, 0, 0, 240, (1, 0.85, 0.15), 18)
        text(c, "CACIQUE", 0, -40, 78, (0.85, 0.15, 0.2), "Anton", 0)
        text(c, "DE POYAIS", 0, 50, 62, OUT, "Anton", 0)
        c.restore()

def guia(c, t, L):
    rgb(c, (0.95, 0.82, 0.6)); c.rectangle(0, 0, W, H); c.fill()
    for i in range(10):
        rgb(c, (0.9, 0.76, 0.55)); c.rectangle(i * 120, 0, 60, H); c.fill()
    book(c, W / 2, 700, 1.15 * pop(t), t)
    label_box(c, W / 2, 210, "LA GUÍA DE POYAIS", 76, (1, 1, 1), s=pop(t), rot=0.02)
    if t > L * 0.6:
        s = pop(t - L * 0.6)
        c.save(); c.translate(880, 420); c.rotate(0.2); c.scale(s, s)
        burst(c, 0, 0, 120, (0.9, 0.2, 0.25), 14)
        text(c, "¡ÓPERA!", 0, 0, 52, (1, 1, 1), "Anton", 0)
        c.restore()
    person(c, 260, 1880, 0.95, "colono", "happy", t, "down")
    person(c, 820, 1880, 0.95, "colona", "happy", t + 1, "up", -1)

def bonos(c, t, L):
    london(c, t)
    rgb(c, (0, 0, 0), 0.25); c.rectangle(0, 0, W, H); c.fill()
    random.seed(6)
    for i in range(12):
        ph = (t * 0.5 + i / 12) % 1
        x = 80 + random.random() * 920
        if i % 2:
            bond(c, x, 300 + ph * 800, 0.9, ph * 4 + i)
        else:
            poyais_note(c, x, 300 + ph * 800, 0.9, ph * 4 + i)
    n = int(min(1, t / (L * 0.6)) * 200000)
    s = pop(t)
    c.save(); c.translate(W / 2, 620); c.rotate(-0.03); c.scale(s, s)
    rrect(c, -380, -120, 760, 240, 30); fill_out(c, (1, 0.85, 0.15), 10)
    text(c, "£" + f"{n:,}".replace(",", "."), 0, -20, 130, OUT, "Anton", 0)
    text(c, "EN BONOS", 0, 80, 44, (0.85, 0.15, 0.2), "Anton", 0)
    c.restore()
    macgregor(c, W / 2, 1880, 1.1, "happy", t, "up")

def ahorros(c, t, L):
    london(c, t)
    p = min(1, t / (L * 0.8))
    person(c, 230, 1880, 1.0, "colono", "happy", t, "hold", 1, prop=lambda c, x, y, s: coin(c, x + 20, y, 1.3))
    macgregor(c, 820, 1880, 1.05, "smug", t, "hold", -1, prop=lambda c, x, y, s: poyais_note(c, x - 30, y, 0.9, -0.1))
    for i in range(4):
        ph = (p * 2 + i / 4) % 1
        coin(c, 380 + ph * 300, 1300 - math.sin(ph * math.pi) * 300, 1.0)
        poyais_note(c, 700 - ph * 300, 1000 - math.sin(ph * math.pi) * 250, 0.7, ph * 3)
    label_box(c, W / 2, 330, "TODOS SUS AHORROS", 76, (0.9, 0.2, 0.25), (1, 1, 1), pop(t), -0.03)

def barcos(c, t, L):
    sea(c, t, 1050)
    p = t / L
    ship(c, 260 + p * 300, 980, 0.95, t)
    if t > L * 0.3:
        ship(c, 760 + p * 200, 1080, 0.75 * pop(t - L * 0.3), t + 1)
    label_box(c, 300, 230, "1822 – 1823", 72, (1, 0.97, 0.9), (0.85, 0.15, 0.2), pop(t), -0.04)
    n = int(min(1, t / (L * 0.7)) * 250)
    c.save(); c.translate(W / 2, 1640); c.scale(pop(t), pop(t))
    rrect(c, -360, -90, 720, 180, 30); fill_out(c, (1, 0.85, 0.15), 9)
    text(c, f"≈{n} PERSONAS", 0, 0, 92, OUT, "Anton", 0)
    c.restore()

def llegan(c, t, L):
    jungle(c, t)
    # cartel que apunta a la nada
    line(c, [(540, 1520), (540, 1100)], 14, (0.55, 0.35, 0.18))
    c.move_to(540, 1120); c.line_to(840, 1120); c.line_to(900, 1170); c.line_to(840, 1220); c.line_to(540, 1220); c.close_path()
    fill_out(c, (0.85, 0.65, 0.4), 7)
    text(c, "CAPITAL →", 700, 1170, 50, OUT, "Anton", 0)
    # ópera fantasma tachada
    if t > L * 0.3:
        a = pop(t - L * 0.3)
        c.save(); c.translate(760, 520); c.scale(a * 0.8, a * 0.8)
        c.push_group()
        c.move_to(-160, -80); c.line_to(0, -190); c.line_to(160, -80); c.close_path(); fill_out(c, (1, 1, 1), 6)
        c.rectangle(-150, -80, 300, 220); fill_out(c, (1, 1, 1), 6)
        c.pop_group_to_source(); c.paint_with_alpha(0.55)
        line(c, [(-220, -220), (220, 180)], 26, (0.9, 0.15, 0.2)); line(c, [(220, -220), (-220, 180)], 26, (0.9, 0.15, 0.2))
        c.restore()
    for i, (x, k) in enumerate(((200, "colono"), (380, "colona"))):
        person(c, x, 1880, 0.95, k, "confused", t + i, "down")
    if t > L * 0.6:
        label_box(c, 300, 300, "SOLO SELVA", 90, (0.2, 0.55, 0.3), (1, 1, 1), pop(t - L * 0.6), -0.04)

def tragedia(c, t, L):
    sea(c, t, 1150, night=True)
    ship(c, 700 - t * 40, 1080, 0.55, t)
    rgb(c, (0.6, 0.55, 0.4)); c.rectangle(0, 1560, W, H); c.fill(); line(c, [(0, 1560), (W, 1560)], 7)
    for i, (x, k) in enumerate(((260, "colono"), (480, "colona"))):
        person(c, x, 1880, 0.95, k, "sad", t + i, "down")
    s = pop(t)
    c.save(); c.translate(W / 2, 450); c.scale(s, s)
    rrect(c, -420, -130, 840, 260, 30); fill_out(c, (1, 1, 1), 9)
    text(c, "MENOS DE 50", 0, -40, 96, (0.2, 0.3, 0.55), "Anton", 0)
    text(c, "VOLVIERON", 0, 60, 70, OUT, "Anton", 0)
    c.restore()

def francia(c, t, L):
    court(c, t)
    judge(c, W / 2, 640, 0.75, t)
    gavel(c, 760, 640, 1.0, t)
    macgregor(c, 330, 1880, 1.05, "smug" if t > L * 0.55 else "normal", t, "hip" if t > L * 0.55 else "down")
    person(c, 820, 1880, 0.85, "poli", "confused", t, "down", -1)
    label_box(c, 300, 230, "FRANCIA · 1826", 66, (1, 0.97, 0.9), (0.15, 0.3, 0.6), pop(t), -0.04)
    if t > L * 0.6:
        s = pop(t - L * 0.6)
        c.save(); c.translate(720, 1000); c.rotate(-0.05); c.scale(s, s)
        burst(c, 0, 0, 210, (0.2, 0.7, 0.35), 16)
        text(c, "ABSUELTO", 0, 0, 70, (1, 1, 1), "Anton", 8)
        c.restore()

def cta(c, t, L):
    jungle(c, t)
    map_scroll(c, 760, 960, 0.9, t)
    macgregor(c, 320, 1880, 1.1, "smug", t, "wave", 1)
    s = pop(t)
    c.save(); c.translate(W / 2, 300); c.scale(s, s)
    rrect(c, -440, -160, 880, 320, 40); fill_out(c, (1, 0.85, 0.15), 10)
    text(c, "¿GENIO", 0, -60, 108, OUT, "Anton", 0)
    text(c, "O MONSTRUO?", 0, 62, 108, OUT, "Anton", 0)
    c.restore()

SCENES = dict(hook=hook, principe=principe, guia=guia, bonos=bonos, ahorros=ahorros, barcos=barcos,
              llegan=llegan, tragedia=tragedia, francia=francia, cta=cta)
