"""Copertine corsi del piano 98 per area (mockup) — stile WK, Calibri/Carlito."""
from PIL import Image, ImageDraw, ImageFont

A = '/home/claude/academyassets/'
OUT = A + 'assets/img/genya/copertine/'
FB = '/usr/share/fonts/truetype/crosextra/Carlito-Bold.ttf'
FR = '/usr/share/fonts/truetype/crosextra/Carlito-Regular.ttf'
BLU, VERDE, NERO, BIANCO = (0, 122, 195), (133, 188, 32), (0, 0, 0), (255, 255, 255)
W, H = 800, 400
AREE = {'cb': ('CONTABILITÀ E BILANCIO', BLU, 5), 'dic': ('DICHIARATIVI', NERO, 3)}


def f(p, s):
    return ImageFont.truetype(p, s)


def barra(img, h=14):
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W // 2, h - 1], fill=VERDE)
    d.rectangle([W // 2, 0, W, h - 1], fill=BLU)


def passo(area, n):
    nome, col, tot = AREE[area]
    img = Image.new('RGB', (W, H), col)
    barra(img)
    d = ImageDraw.Draw(img)
    d.text((56, 70), nome, font=f(FB, 58), fill=BIANCO)
    d.text((56, 160), f'{n}', font=f(FB, 190), fill=BIANCO)
    x = 56 + d.textlength(f'{n}', font=f(FB, 190)) + 18
    d.text((x, 262), f'di {tot}', font=f(FR, 80), fill=BIANCO)
    img.save(OUT + f'{area}-{n}.jpg', quality=90)


def test(area):
    nome, col, _ = AREE[area]
    img = Image.new('RGB', (W, H), BIANCO)
    barra(img)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 14, 26, H], fill=col)
    ic = Image.open(A + 'wkicon_laptop-checks.png').convert('RGBA').resize((200, 200), Image.LANCZOS)
    img.paste(ic, (70, 110), ic)
    d.text((300, 90), 'TEST', font=f(FB, 120), fill=NERO)
    d.text((300, 215), 'di verifica', font=f(FR, 64), fill=NERO)
    d.text((300, 285), 'competenze', font=f(FR, 64), fill=NERO)
    img.save(OUT + f'{area}-test.jpg', quality=90)


def separatore(area):
    nome, col, _ = AREE[area]
    img = Image.new('RGB', (W, H), col)
    barra(img)
    d = ImageDraw.Draw(img)
    d.text((56, 90), 'PERCORSO', font=f(FB, 70), fill=BIANCO)
    righe = ['Contabilità', 'e Bilancio'] if area == 'cb' else ['Dichiarativi']
    y = 175
    for r in righe:
        d.text((56, y), r, font=f(FB, 96), fill=BIANCO)
        y += 100
    img.save(OUT + f'{area}-separatore.jpg', quality=90)


import os
os.makedirs(OUT, exist_ok=True)
for a, (_, _, tot) in AREE.items():
    for n in range(1, tot + 1):
        passo(a, n)
    test(a)
    separatore(a)
print(sorted(os.listdir(OUT)))
