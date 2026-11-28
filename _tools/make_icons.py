# -*- coding: utf-8 -*-
"""Icônes du site à partir du logo fourni par Amélie.

Le logo est carré et déjà composé (patte + animaux + textes) : on l'utilise tel
quel, en assombrissant seulement le bleu pâle de la patte pour qu'il reste lisible
en 16 px. Aucun redessin.
"""
import colorsys
import os
from PIL import Image, ImageDraw

SRC = r"C:\Users\david\Documents\appli perso\Ame paw\_src"
BR = r"C:\Users\david\Documents\appli perso\Ame paw\public\brand"

CREAM = (253, 248, 242)
WHITE = (255, 255, 255)
PALE = (210, 227, 237)
DEEP = (118, 156, 176)      # bleu pâle assombri, lisible en petit

logo = Image.open(os.path.join(SRC, "logo-patte.png")).convert("RGB")
W, H = logo.size
px = logo.load()
out = logo.copy()
op = out.load()
for y in range(H):
    for x in range(W):
        r, g, b = px[x, y]
        d = ((r - PALE[0]) ** 2 + (g - PALE[1]) ** 2 + (b - PALE[2]) ** 2) ** 0.5
        if d < 60 and b >= r:
            t = max(0.0, min(1.0, (60 - d) / 45.0))
            op[x, y] = tuple(int(c * (1 - t) + DEEP[i] * t) for i, c in enumerate((r, g, b)))

# cadrage : on retire une petite marge blanche autour du logo
bbox = out.point(lambda v: 0 if v > 246 else 255).convert("L").getbbox()
print("bbox contenu", bbox)
logo_tight = out.crop(bbox)


def icon(size=1024, bg=WHITE, pad=0.10, radius=0.16):
    canvas = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(canvas)
    d.rounded_rectangle([0, 0, size - 1, size - 1], radius=int(size * radius), fill=bg + (255,))
    t = size * (1 - 2 * pad)
    r = min(t / logo_tight.width, t / logo_tight.height)
    p = logo_tight.resize((int(logo_tight.width * r), int(logo_tight.height * r)), Image.LANCZOS)
    canvas.alpha_composite(p.convert("RGBA"), ((size - p.width) // 2, (size - p.height) // 2))
    return canvas


ic = icon(2048)
ic.resize((512, 512), Image.LANCZOS).save(os.path.join(BR, "icon-512.png"))
ic.resize((192, 192), Image.LANCZOS).save(os.path.join(BR, "icon-192.png"))
ic.resize((32, 32), Image.LANCZOS).save(os.path.join(BR, "favicon-32.png"))
ic.resize((16, 16), Image.LANCZOS).save(os.path.join(BR, "favicon-16.png"))
apple = icon(1024, bg=CREAM, pad=0.08)
apple.resize((180, 180), Image.LANCZOS).convert("RGB").save(os.path.join(BR, "apple-touch-icon-180.png"))
ic.resize((1024, 1024), Image.LANCZOS).save(os.path.join(BR, "icone-1024.png"))
icon(1024, bg=CREAM, pad=0.12).save(os.path.join(BR, "icone-fond-creme.png"))
logo_tight.resize((640, int(640 * logo_tight.height / logo_tight.width)), Image.LANCZOS).save(os.path.join(BR, "logo-embleme.png"))

sheet = Image.new("RGB", (900, 250), "#E9EDF0")
x = 20
for s in (190, 64, 32, 16):
    im = ic.resize((s, s), Image.LANCZOS)
    sheet.paste(im, (x, 30 + (190 - s) // 2), im)
    x += s + 34
sheet.save(r"C:\Users\david\AppData\Local\Temp\fav-v8.png")
print("ok")
