from extra import *

KINDS["general"] = dict(body=(0.62, 0.66, 0.58), hair="cap")
KINDS["juez"] = dict(body=(0.12, 0.12, 0.15), hair="short", hcol=(0.85, 0.85, 0.88), glasses=True)

# ------------------------------------------------------------ primitivas propias
def vermeer(c, x, y, s, t=0, rot=0, kind="mujer", fill=1.0):
    """Cuadro 'al estilo Vermeer' genérico. fill<1 = a medio pintar."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    w, h = 300, 360
    rrect(c, -w / 2 - 24, -h / 2 - 24, w + 48, h + 48, 8); fill_out(c, (0.75, 0.55, 0.2), 8)
    c.rectangle(-w / 2, -h / 2, w, h); rgb(c, (0.92, 0.9, 0.82)); c.fill()
    c.save(); c.rectangle(-w / 2, -h / 2, w, h * fill); c.clip()
    rgb(c, (0.42, 0.38, 0.28)); c.rectangle(-w / 2, -h / 2, w, h); c.fill()
    if kind == "mujer":
        # ventana con luz a la izquierda
        c.rectangle(-w / 2 + 20, -h / 2 + 30, 80, 150); rgb(c, (0.85, 0.85, 0.7)); c.fill()
        line(c, [(-w / 2 + 60, -h / 2 + 30), (-w / 2 + 60, -h / 2 + 180)], 4, (0.3, 0.25, 0.2))
        c.arc(20, -50, 42, 0, 2 * math.pi); rgb(c, (0.95, 0.85, 0.7)); c.fill()
        c.arc(20, -82, 40, math.pi, 2 * math.pi); rgb(c, (0.25, 0.4, 0.75)); c.fill()   # pañuelo azul
        c.move_to(-50, 140); c.curve_to(-50, 20, 90, 20, 90, 140); c.close_path(); rgb(c, (0.95, 0.8, 0.25)); c.fill()  # chaqueta amarilla
        c.rectangle(-w / 2, 110, w, 70); rgb(c, (0.3, 0.35, 0.55)); c.fill()  # mesa
    else:
        # escena de figuras (genérica)
        for i, (fx, col) in enumerate(((-80, (0.6, 0.2, 0.2)), (0, (0.85, 0.75, 0.5)), (80, (0.3, 0.35, 0.55)))):
            c.arc(fx, -40, 30, 0, 2 * math.pi); rgb(c, (0.95, 0.85, 0.7)); c.fill()
            c.move_to(fx - 50, 170); c.curve_to(fx - 50, 0, fx + 50, 0, fx + 50, 170); c.close_path(); rgb(c, col); c.fill()
    c.restore()
    c.rectangle(-w / 2, -h / 2, w, h); rgb(c, OUT); c.set_line_width(5); c.stroke()
    c.restore()

def easel(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    line(c, [(-120, 300), (0, -260)], 14, (0.55, 0.35, 0.18)); line(c, [(120, 300), (0, -260)], 14, (0.55, 0.35, 0.18))
    line(c, [(0, -200), (0, 300)], 12, (0.5, 0.3, 0.15))
    rrect(c, -170, 160, 340, 26, 8); fill_out(c, (0.55, 0.35, 0.18), 6)
    c.restore()

def stamp(c, x, y, txt, s=1.0, col=(0.85, 0.15, 0.2), rot=-0.18, size=110):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.select_font_face("Anton"); c.set_font_size(size); w = c.text_extents(txt)[4] + 70
    rrect(c, -w / 2, -size * 0.8, w, size * 1.6, 16); rgb(c, col); c.set_line_width(14); c.stroke()
    text(c, txt, 0, 0, size, col, "Anton", 0)
    c.restore()

def atelier(c, t):
    wall(c, (0.93, 0.86, 0.72), (0.55, 0.38, 0.25))
    rrect(c, 640, 200, 360, 520, 16); fill_out(c, (0.75, 0.88, 1), 9)
    line(c, [(820, 200), (820, 720)], 7); line(c, [(640, 460), (1000, 460)], 7)
    for i, col in enumerate(((0.85, 0.2, 0.2), (0.25, 0.4, 0.75), (0.95, 0.8, 0.25))):
        c.rectangle(80 + i * 70, 1000, 50, 160); fill_out(c, col, 5)

def court(c, t):
    rgb(c, (0.55, 0.38, 0.25)); c.rectangle(0, 0, W, H); c.fill()
    for i in range(7):
        rrect(c, 20 + i * 155, 80, 130, 900, 10); rgb(c, (0.6, 0.42, 0.28)); c.fill()
    rrect(c, 340, 120, 400, 130, 20); fill_out(c, (0.85, 0.7, 0.3))
    text(c, "TRIBUNAL", W / 2, 185, 70, (0.35, 0.2, 0.1), "Anton", 0)
    rgb(c, (0.4, 0.27, 0.17)); c.rectangle(0, 1450, W, H); c.fill()
    line(c, [(0, 1450), (W, 1450)], 8)

def bench(c):
    c.rectangle(560, 980, 520, 420); fill_out(c, (0.45, 0.28, 0.17))
    rrect(c, 540, 960, 560, 50, 10); fill_out(c, (0.55, 0.35, 0.2))

def gavel(c, x, y, s, t, hit=True):
    a = -0.9 + (abs(math.sin(t * 6)) * 0.9 if hit else 0)
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s)
    line(c, [(0, 0), (140, 0)], 14, (0.45, 0.28, 0.15))
    rrect(c, 120, -45, 70, 90, 14); fill_out(c, (0.55, 0.35, 0.2), 7)
    c.restore()

def crate(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.rectangle(-200, -120, 400, 240); fill_out(c, (0.8, 0.62, 0.38), 8)
    for yy in (-60, 0, 60):
        line(c, [(-200, yy), (200, yy)], 4, (0.55, 0.38, 0.2))
    c.restore()

# ------------------------------------------------------------ escenas
def hook(c, t, L):
    atelier(c, t)
    n = min(137, int(137 * t / (L * 0.85)))
    # pila de cuadros que crece a la derecha
    for i in range(min(6, n // 23 + 1)):
        rrect(c, 640 + (i % 2) * 14, 1080 - i * 70, 360, 64, 6)
        fill_out(c, ((0.75, 0.55, 0.2), (0.6, 0.4, 0.2), (0.8, 0.65, 0.3))[i % 3], 6)
    label_box(c, 820, 640, f"{n} CUADROS", 64, (1, 1, 1), s=1.0, rot=0.03)
    person(c, 300, 1880, 1.05, "italiano", "smug", t, "hold", 1,
           prop=lambda c, x, y, s: vermeer(c, x + 70, y - 60, 0.6, t, -0.08))
    person(c, 830, 1880, 1.0, "general", "happy", t, "up", -1)
    portada(c, t, "ENGAÑÓ AL Nº 2", "DE HITLER")

def pintor(c, t, L):
    atelier(c, t)
    easel(c, 680, 1120, 1.1)
    vermeer(c, 680, 820, 1.0, t)
    text(c, "Vermeer", 790, 1010, 34, (0.25, 0.18, 0.1), "Comic Relief", 0, slant=True)
    person(c, 240, 1880, 1.05, "italiano", "smug", t, "hold", 1, prop=lambda c, x, y, s: line(c, [(x, y), (x + 70, y - 60)], 10, (0.55, 0.35, 0.18)))
    label_box(c, W / 2, 230, "HAN VAN MEEGEREN", 74, (1, 0.97, 0.9), (0.85, 0.15, 0.2), pop(t), -0.03)
    if t > L * 0.55:
        stamp(c, 680, 820, "FALSO", pop(t - L * 0.55))

def goring(c, t, L):
    # palacio con mármol y cortinas rojas
    rgb(c, (0.9, 0.86, 0.8)); c.rectangle(0, 0, W, H); c.fill()
    for x in (0, W - 180):
        c.rectangle(x, 0, 180, 1450); fill_out(c, (0.7, 0.12, 0.15), 8)
    for i in range(4):
        rrect(c, 240 + i * 170, 60, 80, 1390, 20); rgb(c, (0.95, 0.93, 0.88)); c.fill()
    rgb(c, (0.6, 0.55, 0.5)); c.rectangle(0, 1450, W, H); c.fill(); line(c, [(0, 1450), (W, 1450)], 8)
    vermeer(c, W / 2, 760, 1.05, t, 0, "figuras")
    text(c, "Cristo y la adúltera", W / 2, 1050, 46, OUT, "Comic Relief", 0, slant=True)
    person(c, W / 2, 1880, 1.1, "general", "happy", t, "up")
    for i in range(5):
        star(c, W / 2 - 60 + i * 30, 1680, 16, (1, 0.8, 0.15))
    label_box(c, W / 2, 230, "1939 – 1945", 80, (1, 0.97, 0.9), (0.85, 0.15, 0.2), pop(t), 0.03)

def pago(c, t, L):
    rgb(c, (0.88, 0.82, 0.7)); c.rectangle(0, 0, W, H); c.fill()
    rgb(c, (0.6, 0.5, 0.4)); c.rectangle(0, 1450, W, H); c.fill(); line(c, [(0, 1450), (W, 1450)], 8)
    n = min(137, int(137 * t / (L * 0.8)))
    random.seed(2)
    k = n // 6
    for i in range(k):
        x = 80 + (i % 6) * 160 + random.random() * 30
        y = 1380 - (i // 6) * 110
        rrect(c, x, y, 140, 100, 6)
        fill_out(c, ((0.75, 0.55, 0.2), (0.55, 0.78, 0.95), (0.3, 0.6, 0.35), (0.85, 0.65, 0.4))[i % 4], 6)
    s = pop(t)
    c.save(); c.translate(W / 2, 330); c.scale(s, s)
    burst(c, 0, 0, 230, (0.95, 0.25, 0.25), 18)
    text(c, str(n), 0, -30, 150, (1, 1, 1), "Anton", 12)
    text(c, "CUADROS", 0, 85, 52, (1, 0.9, 0.2), "Anton", 8)
    c.restore()
    person(c, 260, 1880, 1.0, "general", "happy", t, "hold", 1, prop=lambda c, x, y, s: vermeer(c, x + 40, y - 30, 0.4, t, 0.1, "figuras"))
    person(c, 820, 1880, 1.0, "italiano", "smug", t, "wave", -1)

def arresto(c, t, L):
    # mina: cuadro encontrado en una caja, luego arresto
    rgb(c, (0.35, 0.3, 0.28)); c.rectangle(0, 0, W, H); c.fill()
    c.move_to(80, 1450); c.line_to(80, 500); c.curve_to(80, 150, 1000, 150, 1000, 500); c.line_to(1000, 1450); c.close_path()
    rgb(c, (0.18, 0.15, 0.14)); c.fill()
    for x in (100, 960):
        c.rectangle(x - 20, 380, 40, 1070); fill_out(c, (0.55, 0.38, 0.2), 6)
    c.rectangle(60, 360, 960, 50); fill_out(c, (0.55, 0.38, 0.2), 6)
    rgb(c, (0.5, 0.45, 0.4)); c.rectangle(0, 1450, W, H); c.fill(); line(c, [(0, 1450), (W, 1450)], 8)
    crate(c, W / 2, 1000, 1.0)
    pop_ = pop(t - 0.2) if t > 0.2 else 0
    if pop_:
        vermeer(c, W / 2, 780, 0.75 * pop_, t, 0.05, "figuras")
    if t > L * 0.5:
        p = ease((t - L * 0.5) / 0.5)
        person(c, 260, 1880, 1.0, "italiano", "scared", t, "up")
        person(c, 1200 - p * 420, 1880, 1.0, "poli", "angry", t, "down", -1)
        label_box(c, W / 2, 230, "¡DETENIDO!", 96, (0.9, 0.2, 0.25), (1, 1, 1), pop(t - L * 0.5), -0.04)
    else:
        person(c, 260, 1880, 1.0, "r3", "happy", t, "up")
        label_box(c, W / 2, 230, "1945", 96, (1, 0.97, 0.9), (0.85, 0.15, 0.2), pop(t), -0.04)

def muerte(c, t, L):
    court(c, t)
    bench(c)
    person(c, 820, 1000, 0.75, "juez", "angry", t, "down", -1, bob=False)
    bench(c)
    gavel(c, 650, 950, 1.0, t)
    person(c, 260, 1880, 1.0, "italiano", "scared", t, "down")
    label_box(c, 330, 520, "TRAICIÓN", 92, (0.9, 0.2, 0.25), (1, 1, 1), pop(t), -0.05)
    if t > L * 0.45:
        label_box(c, 400, 760, "¿PENA DE MUERTE?", 66, (0.12, 0.12, 0.15), (1, 1, 1), pop(t - L * 0.45), 0.03)

def confiesa(c, t, L):
    court(c, t)
    person(c, 220, 1880, 0.9, "r2", "scared", t, "up")
    person(c, 860, 1880, 0.9, "r4", "scared", t, "up", -1)
    person(c, W / 2, 1880, 1.1, "italiano", "angry", t, "up")
    s = pop(t)
    c.save(); c.translate(W / 2, 620); c.rotate(-0.05); c.scale(s, s)
    burst(c, 0, 0, 330, (1, 0.85, 0.15), 20)
    text(c, "¡LO PINTÉ", 0, -50, 100, (0.85, 0.15, 0.2), "Anton", 0)
    text(c, "YO!", 0, 70, 130, (0.85, 0.15, 0.2), "Anton", 0)
    c.restore()

def testigos(c, t, L):
    atelier(c, t)
    easel(c, 640, 1100, 1.15)
    vermeer(c, 640, 790, 1.05, t, 0, "figuras", fill=min(1, 0.05 + t / (L * 0.9)))
    person(c, 230, 1880, 1.0, "italiano", "smug", t, "hold", 1, prop=lambda c, x, y, s: line(c, [(x, y), (x + 70, y - 60)], 10, (0.55, 0.35, 0.18)))
    for i, (x, k) in enumerate(((620, "r2"), (800, "poli"), (980, "r3"))):
        person(c, x, 1900, 0.75, k, "confused", t, "hold", -1, prop=lambda c, xx, yy, s: paper(c, xx, yy, 0.6))
    label_box(c, W / 2, 230, "DELANTE DE TESTIGOS", 64, (1, 1, 1), s=pop(t), rot=0.03)

def condena(c, t, L):
    court(c, t)
    bench(c)
    person(c, 820, 1000, 0.75, "juez", "normal", t, "down", -1, bob=False)
    bench(c)
    gavel(c, 650, 950, 1.0, t, hit=t > L * 0.5)
    person(c, 260, 1880, 1.0, "italiano", "happy", t, "up")
    label_box(c, 330, 520, "TRAICIÓN", 92, (0.9, 0.2, 0.25), (1, 1, 1), 1.0, -0.05)
    k = pop(t - 0.3) if t > 0.3 else 0
    if k:
        line(c, [(100, 440), (560 * k + 100 * (1 - k), 600)], 22, OUT)
    if t > L * 0.5:
        stamp(c, 350, 800, "1 AÑO", pop(t - L * 0.5), (0.2, 0.45, 0.85), 0.08, 120)

def cta(c, t, L):
    rgb(c, (0.98, 0.85, 0.4)); c.rectangle(0, 0, W / 2, H); c.fill()
    rgb(c, (0.3, 0.32, 0.4)); c.rectangle(W / 2, 0, W / 2, H); c.fill()
    line(c, [(W / 2, 0), (W / 2, H)], 10)
    person(c, 270, 1880, 1.0, "italiano", "happy", t, "up")
    c.save(); ellipse(c, 270, 1340, 110, 26); rgb(c, (1, 0.9, 0.3)); c.set_line_width(14); c.stroke(); c.restore()
    person(c, 810, 1880, 1.0, "italiano", "smug", t, "hold", -1, prop=lambda c, x, y, s: moneybag(c, x - 40, y + 40, 0.5))
    text(c, "¿HÉROE", 270, 820, 110, (1, 1, 1), "Anton", 12)
    text(c, "¿ESTAFADOR?", 810, 820, 84, (1, 0.85, 0.2), "Anton", 12)
    vermeer(c, W / 2, 400, 0.85 * pop(t), t, 0)
    stamp(c, W / 2, 400, "FALSO", 0.8)

SCENES = dict(hook=hook, pintor=pintor, goring=goring, pago=pago, arresto=arresto, muerte=muerte,
              confiesa=confiesa, testigos=testigos, condena=condena, cta=cta)
