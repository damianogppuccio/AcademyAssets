"""Mockup pagina Arca (pagina 26) nello stile della pagina 31 — grafiche WK, Calibri/Carlito."""
import os
from PIL import Image, ImageDraw, ImageFont

A = '/home/claude/academyassets/'
OUT = A + 'assets/img/arca/'
FB = '/usr/share/fonts/truetype/crosextra/Carlito-Bold.ttf'
FR = '/usr/share/fonts/truetype/crosextra/Carlito-Regular.ttf'
BLU, VERDE, NERO, BIANCO, GRIGIO = (0, 122, 195), (133, 188, 32), (0, 0, 0), (255, 255, 255), (90, 90, 90)
LINEE = {'desk': ('Arca Desk', BLU), 'web': ('Arca Web', NERO)}


def f(p, s):
    return ImageFont.truetype(p, s)


def barra(img, h):
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, img.width // 2, h - 1], fill=VERDE)
    d.rectangle([img.width // 2, 0, img.width, h - 1], fill=BLU)


def icona(nome, lato):
    return Image.open(A + nome).convert('RGBA').resize((lato, lato), Image.LANCZOS)


def banner():
    W, H = 1933, 814
    img = Image.new('RGB', (W, H), BIANCO)
    foto = Image.open(A + 'assets/img/hero-arca.jpg').convert('RGB')
    fh = H - 12
    fw = round(foto.width * fh / foto.height)
    foto = foto.resize((fw, fh), Image.LANCZOS)
    larg = W - 985
    sx = max(0, (fw - larg) // 2)
    img.paste(foto.crop((sx, 0, sx + larg, fh)), (985, 12))
    barra(img, 12)
    d = ImageDraw.Draw(img)
    x = 96
    logo = Image.open('/home/claude/wklogo.jpg').convert('RGB')
    logo = logo.resize((round(logo.width * 53 / logo.height), 53), Image.LANCZOS)
    img.paste(logo, (x - 6, 56))
    d.text((x, 158), 'ACADEMY  ·  ARCA', font=f(FB, 26), fill=BLU)
    y = 202
    for r in ['Percorso formativo', 'Arca']:
        d.text((x, y), r, font=f(FB, 88), fill=NERO)
        y += 88
    y += 24
    for r in ['Le aree di Arca in ordine, dalle anagrafiche alla', 'produzione. Scegli la tua versione e segui i passi.']:
        d.text((x, y), r, font=f(FR, 31), fill=GRIGIO)
        y += 38
    y += 26
    voci = [(BLU, 'Arca Desk', ': 5 passi, fino a distinta base e produzione'),
            (NERO, 'Arca Web', ': 4 passi, dalle anagrafiche ai processi')]
    for col, forte, resto in voci:
        d.rounded_rectangle([x, y, x + 52, y + 52], radius=8, fill=col)
        d.text((x + 80, y + 8), forte, font=f(FB, 31), fill=NERO)
        d.text((x + 80 + d.textlength(forte, font=f(FB, 31)), y + 8), resto, font=f(FR, 31), fill=NERO)
        y += 66
    ic = icona('wkicon_learning-digital.png', 52)
    img.paste(ic, (x, y), ic)
    d.text((x + 80, y + 8), 'Ogni area è un piano formativo: parti dal passo 1', font=f(FR, 31), fill=NERO)
    y += 84
    t = 'Vai ai miei corsi  →'
    bw = round(d.textlength(t, font=f(FB, 32))) + 76
    d.rounded_rectangle([x, y, x + bw, y + 70], radius=35, fill=BLU)
    d.text((x + 38, y + 17), t, font=f(FB, 32), fill=BIANCO)
    img.save(OUT + 'banner-arca.jpg', quality=90)


def testata(linea):
    nome, col = LINEE[linea]
    W, H = 1731, 150
    img = Image.new('RGB', (W, H), col)
    barra(img, 10)
    d = ImageDraw.Draw(img)
    d.text((44, 30), nome, font=f(FB, 84), fill=BIANCO)
    sub = '5 passi' if linea == 'desk' else '4 passi'
    d.text((W - 44 - d.textlength(sub, font=f(FR, 52)), 52), sub, font=f(FR, 52), fill=BIANCO)
    img.save(OUT + f'testata-{linea}.jpg', quality=90)


PASSI = ['Introduzione e anagrafiche di base', 'Area commerciale e magazzino',
         'Area amministrazione', 'Gestione processi', 'Distinta base e produzione']


def passo(linea, n):
    nome, col = LINEE[linea]
    W, H = 1731, 128
    img = Image.new('RGB', (W, H), BIANCO)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 128, H], fill=col)
    num = str(n)
    d.text((64 - d.textlength(num, font=f(FB, 84)) / 2, 14), num, font=f(FB, 84), fill=BIANCO)
    d.text((164, 18), PASSI[n - 1], font=f(FB, 60), fill=NERO)
    d.text((166, 82), f'{nome} · passo {n} di {5 if linea == "desk" else 4}', font=f(FR, 32), fill=GRIGIO)
    d.line([(128, H - 2), (W, H - 2)], fill=(222, 226, 230), width=3)
    img.save(OUT + f'passo-{linea}-{n}.jpg', quality=90)


def non_previsto():
    W, H = 1731, 128
    img = Image.new('RGB', (W, H), (245, 246, 247))
    d = ImageDraw.Draw(img)
    d.text((48, 36), 'Distinta base e produzione: solo in Arca Desk', font=f(FR, 52), fill=GRIGIO)
    img.save(OUT + 'passo-web-5-non-previsto.jpg', quality=90)


os.makedirs(OUT, exist_ok=True)
banner()
for l in LINEE:
    testata(l)
for n in range(1, 6):
    passo('desk', n)
for n in range(1, 5):
    passo('web', n)
non_previsto()
print(sorted(os.listdir(OUT)))
