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
    d.text((50, 40), f'{n}', font=f(FB, 210), fill=BIANCO)
    x = 50 + d.textlength(f'{n}', font=f(FB, 210)) + 16
    d.text((x, 160), f'di {tot}', font=f(FR, 84), fill=BIANCO)
    d.text((50, 300), nome, font=f(FB, 62 if area == 'cb' else 72), fill=BIANCO)
    img.save(OUT + f'{area}-{n}.jpg', quality=90)


def test(area):
    nome, col, _ = AREE[area]
    img = Image.new('RGB', (W, H), BIANCO)
    barra(img)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 14, 26, H], fill=col)
    ic = Image.open(A + 'wkicon_laptop-checks.png').convert('RGBA').resize((170, 170), Image.LANCZOS)
    img.paste(ic, (60, 60), ic)
    d.text((60, 250), 'TEST di verifica', font=f(FB, 72), fill=NERO)
    d.text((60, 322), nome.capitalize() if area == 'dic' else 'Contabilità e Bilancio', font=f(FR, 52), fill=NERO)
    img.save(OUT + f'{area}-test.jpg', quality=90)


def separatore(area):
    nome, col, _ = AREE[area]
    img = Image.new('RGB', (W, H), col)
    barra(img)
    d = ImageDraw.Draw(img)
    righe = ['Contabilità', 'e Bilancio'] if area == 'cb' else ['Dichiarativi']
    y = 262 - 100 * (len(righe) - 1)
    d.text((56, y - 78), 'PERCORSO', font=f(FB, 64), fill=BIANCO)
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
