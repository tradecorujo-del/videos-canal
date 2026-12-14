from extra import *

def hook(c, t, L):
    night_sky(c, t)
    building(c, "DIAMANTES", True)
    street(c)
    random.seed(2)
    for i in range(14):
        ph = (t * 0.5 + i / 14) % 1
        diamond(c, 80 + random.random() * 920, 300 + ph * 800, 1.0, t)
    s = pop(t - 0.8) if t > 0.8 else 0
    if s:
        c.save(); c.translate(W / 2, 1050); c.scale(s, s)
        burst(c, 0, 0, 260, (1, 0.85, 0.15), 18)
        sandwich(c, 0, -10, 1.3, t)
        c.restore()
    text(c, "100 MILLONES", W / 2, 170, 110, (0.6, 0.9, 1.0), "Anton", 14)

def lugar(c, t, L):
    sky(c)
    building(c, "DIAMANTES")
    street(c)
    for i, (x, y) in enumerate(((140, 560), (940, 560), (140, 900), (940, 900))):
        rrect(c, x - 45, y, 90, 50, 10); fill_out(c, (0.3, 0.3, 0.35), 6)
        c.arc(x + (25 if x < W / 2 else -25), y + 25, 16, 0, 2 * math.pi); fill_out(c, (0.2, 0.2, 0.25), 4)
        if int(t * 3 + i) % 2: c.arc(x - 25, y + 15, 7, 0, 2 * math.pi); rgb(c, (1, 0.2, 0.2)); c.fill()
    person(c, 250, 1600, 0.85, "poli", "angry", t, "down")
    person(c, 830, 1600, 0.85, "guardia", "angry", t, "hip", -1)
    label_box(c, W / 2, 180, "AMBERES · 2003", 80, s=pop(t))

def oficina(c, t, L):
    interior(c, t)
    p = ease(t / 1.4)
    person(c, -200 + p * 560, 1520, 1.15, "joyero", "smug", t, "hold", 1, prop=lambda c, x, y, s: briefcase(c, x, y + 60 * s, s))
    if t > L * 0.4:
        label_box(c, 780, 820, "OFICINA EN ALQUILER", 46, (1, 1, 1), s=pop(t - L * 0.4), rot=0.05)
    text(c, "2001", W / 2, 180, 110, (1, 1, 1), "Anton", 14)

def confianza(c, t, L):
    interior(c, t)
    person(c, 300, 1520, 1.05, "joyero", "happy", t, "wave", 1)
    zz = t > L * 0.45
    person(c, 780, 1540, 1.05, "guardia", "normal" if not zz else "happy", t, "down", -1)
    if zz:
        label_box(c, 780, 800, "¡BUENOS DÍAS!", 56, (1, 1, 1), s=pop(t - L * 0.45))
    else:
        for i in range(3):
            text(c, "Z", 860 + i * 50, 880 - i * 70 - (t * 40 % 40), 60 + i * 15, (1, 1, 1), "Anton", 8)

def robo(c, t, L):
    vault(c, t, opened=min(1, t / (L * 0.85)), hole=False)
    person(c, 300, 1600, 1.0, "joyero", "happy", t, "up")
    person(c, 760, 1620, 1.0, "traje", "smug", t, "hip", -1)
    random.seed(9)
    for i in range(12):
        ph = (t * 0.8 + i / 12) % 1
        diamond(c, 80 + random.random() * 920, 1700 - ph * 900, 0.8, t)
    n = int(min(1, t / (L * 0.85)) * 100)
    label_box(c, W / 2, 1060, f"+{n} CAJAS", 70)

def perfecto(c, t, L):
    vault(c, t, opened=1.0, hole=False)
    rgb(c, (0, 0, 0), 0.35); c.rectangle(0, 0, W, H); c.fill()
    s = pop(t)
    c.save(); c.translate(W / 2, 800); c.rotate(-0.08); c.scale(s, s)
    rrect(c, -380, -110, 760, 220, 20); rgb(c, (0.15, 0.7, 0.3)); c.fill_preserve(); rgb(c, OUT); c.set_line_width(10); c.stroke()
    text(c, "¿PERFECTO?", 0, 0, 120, (1, 1, 1), "Anton", 10)
    c.restore()

def basura(c, t, L):
    forest(c, t)
    p = min(1, t / (L * 0.7))
    bx = 300 + p * 260; by = 830 + p * 480 - math.sin(p * math.pi) * 260
    bag(c, bx, by, 1.2)
    text(c, "BOSQUE", W / 2, 170, 100, (1, 1, 1), "Anton", 14)
    rrect(c, 760, 560, 260, 120, 14); fill_out(c, (0.2, 0.6, 0.3))
    text(c, "AUTOPISTA", 890, 620, 44, (1, 1, 1), "Anton", 0)

def bolsa(c, t, L):
    forest(c, t)
    rgb(c, (0, 0, 0), 0.3); c.rectangle(0, 0, W, H); c.fill()
    bag(c, W / 2, 1450, 1.6)
    items = [(paper, 260, 1050, -0.3), (tape, 560, 980, 0.0), (paper, 830, 1080, 0.3)]
    for i, (f, x, y, r) in enumerate(items):
        if t > 0.3 + i * 0.4:
            s = pop(t - 0.3 - i * 0.4)
            if f is paper: paper(c, x, y, 1.2 * s, r)
            else: tape(c, x, y, 1.2 * s)
    if t > L * 0.6:
        s = pop(t - L * 0.6)
        c.save(); c.translate(W / 2, 720); c.scale(s, s)
        burst(c, 0, 0, 240, (1, 0.85, 0.15), 18); sandwich(c, 0, -10, 1.2, t)
        c.restore()

def adn(c, t, L):
    rgb(c, (0.9, 0.95, 1)); c.rectangle(0, 0, W, H); c.fill()
    sandwich(c, 280, 1500, 1.0, t)
    # hélice ADN
    for i in range(24):
        y = 250 + i * 40
        a = t * 3 + i * 0.5
        x1, x2 = W / 2 + math.sin(a) * 150, W / 2 - math.sin(a) * 150
        line(c, [(x1, y), (x2, y)], 5, (0.6, 0.6, 0.7))
        c.arc(x1, y, 14, 0, 2 * math.pi); fill_out(c, (0.9, 0.3, 0.4), 4)
        c.arc(x2, y, 14, 0, 2 * math.pi); fill_out(c, (0.3, 0.5, 0.9), 4)
    if t > L * 0.45:
        s = pop(t - L * 0.45)
        person(c, 780, 1620, 1.0, "joyero", "sad", t, "down", -1)
        label_box(c, 780, 1700, "COINCIDE", 66, (0.9, 0.2, 0.25), (1, 1, 1), s, -0.08)

def botin(c, t, L):
    night_sky(c, t)
    rgb(c, (0.2, 0.25, 0.3)); c.rectangle(0, 1300, W, H); c.fill()
    for i in range(3):
        qmark(c, 250 + i * 290, 700 + i * 60, 1.4, t + i)
    rgb(c, (0.06, 0.07, 0.2), 0.4); c.rectangle(0, 0, W, H); c.fill()
    diamond(c, W / 2, 1100 + math.sin(t * 2) * 20, 3.0, t, (0.6, 0.9, 1.0))
    label_box(c, W / 2, 400, "NUNCA APARECIERON", 70, s=pop(t))

def cta(c, t, L):
    interior(c, t)
    person(c, W / 2, 1600, 1.35, "joyero", "smug", t, "wave")
    label_box(c, W / 2, 620, "¿DÓNDE ESTÁN?", 100, s=pop(t))

SCENES = dict(hook=hook, lugar=lugar, oficina=oficina, confianza=confianza, robo=robo, perfecto=perfecto,
              basura=basura, bolsa=bolsa, adn=adn, botin=botin, cta=cta)
