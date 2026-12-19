import sys, os
sys.path.insert(0, os.getcwd())
from escenas import *
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
c = cairo.Context(surf)
rgb(c, (0.98, 0.98, 0.97)); c.paint()
row = [(190, "fugitivo", "DÓNUTS", "smug"), (480, "chaval", "INSTAGRAM", "happy"),
       (1440, "ladron", "FACEBOOK", "smug"), (1730, "santa", "NAVIDAD", "happy")]
for x, k, lab, ex in row:
    P(c, x, 1040, 0.8, k, ex, 0.3, "down", 1 if x < 960 else -1, False)
    text(c, lab, x, 600, 40, OUT, "Archivo Black", 0)
hx, hy, hr = P(c, 960, 1180, 1.5, "wheeler", "smug", 0.3, "hold", 1, False, prop=lambda c, x, y, s: lemon(c, x - 150, y - 260, 0.85, -0.5))
lemon_face(c, hx, hy, 1.5, 0.35)
label_box(c, 960, 385, "LIMÓN", 70, (1, 0.85, 0.15), OUT, 1, -0.04)
# título centrado con la palabra fuerte en rojo
c.select_font_face("Anton", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(165)
w1 = c.text_extents("¿QUIÉN ES MÁS ")[4]; w2 = c.text_extents("TONTO?")[4]
x0 = (W - w1 - w2) / 2
text(c, "¿QUIÉN ES MÁS ", x0, 150, 165, OUT, "Anton", 0, "l")
text(c, "TONTO?", x0 + w1, 150, 165, (0.88, 0.12, 0.15), "Anton", 0, "l")
surf.write_to_png("miniatura_full.png")
