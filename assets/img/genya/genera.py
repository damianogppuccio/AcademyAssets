"""Banner della pagina 31 e fasce di sezione, nello stile Wolters Kluwer (Calibri/Carlito, colori WK)."""
from PIL import Image, ImageDraw, ImageFont

A = '/home/claude/academyassets/'
FB = '/usr/share/fonts/truetype/crosextra/Carlito-Bold.ttf'
FR = '/usr/share/fonts/truetype/crosextra/Carlito-Regular.ttf'
BLU, VERDE, NERO, BIANCO = (0, 122, 195), (133, 188, 32), (0, 0, 0), (255, 255, 255)
GRIGIO = (90, 90, 90)


def font(path, size):
    return ImageFont.truetype(path, size)


def a_capo(d, testo, f, larghezza):
    righe, riga = [], ''
    for parola in testo.split():
        prova = (riga + ' ' + parola).strip()
        if d.textlength(prova, font=f) <= larghezza:
            riga = prova
        else:
            righe.append(riga)
            riga = parola
    righe.append(riga)
    return righe


def icona(nome, lato):
    im = Image.open(A + nome).convert('RGBA')
    return im.resize((lato, lato), Image.LANCZOS)


def doppia_barra(img, h):
    d = ImageDraw.Draw(img)
    w = img.width
    d.rectangle([0, 0, w // 2, h - 1], fill=VERDE)
    d.rectangle([w // 2, 0, w, h - 1], fill=BLU)


def banner():
    W, H = 1933, 814
    img = Image.new('RGB', (W, H), BIANCO)
    barra = 12

    # Foto a destra
    foto = Image.open(A + 'assets/img/hero-genya.jpg').convert('RGB')
    fh = H - barra
    fw = round(foto.width * fh / foto.height)
    foto = foto.resize((fw, fh), Image.LANCZOS)
    x_foto = 985
    larghezza_foto = W - x_foto
    centro = round(800 * fh / 600)  # volto e laptop
    sx = max(0, min(fw - larghezza_foto, centro - larghezza_foto // 2))
    img.paste(foto.crop((sx, 0, sx + larghezza_foto, fh)), (x_foto, barra))

    doppia_barra(img, barra)
    d = ImageDraw.Draw(img)
    x, w_testo = 96, 820

    # Logo ufficiale (dalla testata della piattaforma)
    logo = Image.open('/home/claude/wklogo.jpg').convert('RGB')
    lh = 53
    logo = logo.resize((round(logo.width * lh / logo.height), lh), Image.LANCZOS)
    img.paste(logo, (x - 6, 56))

    y = 158
    f_occh = font(FB, 26)
    d.text((x, y), 'ACADEMY  ·  GENYA', font=f_occh, fill=BLU)
    y += 44

    f_tit = font(FB, 88)
    for riga in ['Percorso formativo', 'Genya']:
        d.text((x, y), riga, font=f_tit, fill=NERO)
        y += 88
    y += 24

    f_sot = font(FR, 31)
    for riga in a_capo(d, 'Tutta la formazione per lavorare con Genya e due test di verifica '
                          'competenze: Contabilità e Bilancio, Dichiarativi.', f_sot, w_testo):
        d.text((x, y), riga, font=f_sot, fill=GRIGIO)
        y += 38
    y += 26

    voci = [
        ('wkicon_learning-digital.png', 'Percorso formativo', 'i video che sbloccano il test'),
        ('wkicon_file-video.png', 'Approfondimenti', 'da guardare quando ti servono'),
        ('wkicon_laptop-checks.png', '2 test di verifica', 'scegli da quale iniziare'),
    ]
    f_vb, f_vr = font(FB, 31), font(FR, 31)
    for nome, forte, resto in voci:
        ic = icona(nome, 58)
        img.paste(ic, (x, y - 6), ic)
        tx = x + 80
        d.text((tx, y + 6), forte, font=f_vb, fill=NERO)
        tx += d.textlength(forte, font=f_vb)
        d.text((tx, y + 6), ': ' + resto, font=f_vr, fill=NERO)
        y += 62
    y += 6

    # Pulsante
    f_btn = font(FB, 32)
    testo = 'Vai al percorso  →'
    bw = round(d.textlength(testo, font=f_btn)) + 76
    d.rounded_rectangle([x, y, x + bw, y + 70], radius=35, fill=BLU)
    d.text((x + 38, y + 17), testo, font=f_btn, fill=BIANCO)
    print('fine contenuto y =', y + 70, 'su', H)

    img.save('/home/claude/academyassets/assets/img/genya/banner-percorso-formativo-genya.jpg', quality=92)


def fascia(titolo, nome_icona, file):
    W, H = 1731, 128
    img = Image.new('RGB', (W, H), BIANCO)
    doppia_barra(img, 8)
    d = ImageDraw.Draw(img)
    ic = icona(nome_icona, 76)
    img.paste(ic, (36, 30), ic)
    f = font(FB, 64)
    d.text((136, 28), titolo, font=f, fill=NERO)
    d.line([(0, H - 2), (W, H - 2)], fill=(222, 226, 230), width=2)
    img.save('/home/claude/academyassets/assets/img/genya/' + file, quality=92)


banner()
fascia('Percorso formativo e test di verifica competenze', 'wkicon_learning-digital.png', 'fascia-percorso.jpg')
fascia('Contenuti in evidenza', 'wkicon_file-video.png', 'fascia-evidenza.jpg')
