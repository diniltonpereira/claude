"""Monta o mapa do plano 2.1 (Nazaré a Jerusalém) sobre o pergaminho do plano 1.4.

Uso: python3 gerar_mapa.py
Gera, nesta pasta: base.png (sem a rota), rota.png (só a rota, fundo transparente,
para animar a linha na edição) e ../plano-2-1.jpg (mapa completo).
Coordenadas aproximadas (latitude, longitude), suficientes para um mapa ilustrado.
"""
import math, os, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

AQUI = os.path.dirname(os.path.abspath(__file__))
FUNDO = os.path.join(AQUI, "..", "plano-1-4.jpg")
F = "/usr/share/fonts/truetype/freefont/"
W, H = 2560, 1440

TINTA = (78, 52, 28)
AZUL = (70, 120, 160)
AZUL_TINTA = (40, 78, 112)
ROTA = (150, 40, 30)

LAT0, LON0 = 33.33, 35.15     # topo do mapa e longitude do centro
S = 5.6                       # pixels por km
CX = 1330                     # x da longitude central
COS = math.cos(math.radians(32.3))


def p(lat, lon):
    x = CX + (lon - LON0) * COS * 111.32 * S
    y = 55 + (LAT0 - lat) * 110.57 * S
    return (x, y)


def km(pts):
    t = 0
    for (a, b), (c, d) in zip(pts, pts[1:]):
        t += math.hypot((d - b) * COS * 111.32, (c - a) * 110.57)
    return t


def fonte(nome, tam):
    return ImageFont.truetype(F + nome, tam)


def suave(pts, passos=8):
    """Curva Catmull-Rom pelos pontos, para rios e costas não ficarem retos."""
    out = []
    ps = [pts[0]] + pts + [pts[-1]]
    for i in range(1, len(ps) - 2):
        p0, p1, p2, p3 = ps[i - 1], ps[i], ps[i + 1], ps[i + 2]
        for k in range(passos):
            t = k / passos
            t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t
                                    + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2
                                    + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3)
                             for j in range(2)))
    out.append(pts[-1])
    return out


def ruido(seed, escala=6):
    random.seed(seed)
    pequeno = Image.new("L", (W // escala // 8, H // escala // 8))
    pequeno.putdata([random.randint(0, 255) for _ in range(pequeno.width * pequeno.height)])
    return pequeno.resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(20))


def aquarela(img, poligono, cor, alfa=150, seed=1, borda=True):
    """Mancha de aquarela: preenchimento suave, textura irregular e borda mais escura."""
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).polygon(poligono, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(6))
    tex = ruido(seed).point(lambda v: int(0.55 * alfa + 0.45 * alfa * v / 255))
    a = ImageChops.multiply(m, tex)
    camada = Image.new("RGB", (W, H), cor)
    img.paste(camada, (0, 0), a)
    if borda:
        b = Image.new("L", (W, H), 0)
        ImageDraw.Draw(b).line(poligono + [poligono[0]], fill=190, width=4, joint="curve")
        b = b.filter(ImageFilter.GaussianBlur(1.5))
        img.paste(Image.new("RGB", (W, H), AZUL_TINTA), (0, 0), b)


def texto(d, xy, s, f, cor=TINTA, ancora="mm", espaco=0):
    if espaco:
        s = (" " * espaco).join(s)
    d.text(xy, s, font=f, fill=cor, anchor=ancora)


def texto_girado(img, xy, s, f, ang, cor):
    bb = f.getbbox(s)
    t = Image.new("RGBA", (bb[2] + 20, bb[3] + 20), (0, 0, 0, 0))
    ImageDraw.Draw(t).text((10, 10), s, font=f, fill=cor + (255,))
    t = t.rotate(ang, expand=True, resample=Image.BICUBIC)
    img.paste(t, (int(xy[0] - t.width / 2), int(xy[1] - t.height / 2)), t)


# ---------- geografia ----------
COSTA = [(33.40, 35.20), (33.10, 35.11), (32.92, 35.07), (32.84, 35.00), (32.82, 34.95),
         (32.70, 34.94), (32.50, 34.89), (32.30, 34.84), (32.05, 34.75), (31.80, 34.64),
         (31.62, 34.53), (31.40, 34.38), (31.05, 34.20)]
GALILEIA = [(32.88, 35.575), (32.875, 35.62), (32.83, 35.65), (32.76, 35.645), (32.715, 35.60),
            (32.73, 35.56), (32.79, 35.53), (32.85, 35.53)]
MAR_MORTO = [(31.78, 35.52), (31.76, 35.585), (31.55, 35.585), (31.35, 35.575), (31.20, 35.54),
             (31.06, 35.47), (31.10, 35.405), (31.30, 35.405), (31.50, 35.45), (31.66, 35.47)]
JORDAO_NORTE = [(33.25, 35.62), (33.05, 35.61), (32.95, 35.63), (32.885, 35.60)]
JORDAO = [(32.715, 35.575), (32.62, 35.56), (32.50, 35.575), (32.38, 35.55), (32.25, 35.54),
          (32.10, 35.52), (31.98, 35.535), (31.86, 35.545), (31.78, 35.55)]
# Caminho pela região montanhosa (por Samaria), o mais usado pelos galileus nas festas
CAMINHO = [(32.665, 35.30), (32.60, 35.31), (32.46, 35.30), (32.33, 35.27), (32.21, 35.28),
           (32.08, 35.26), (31.93, 35.22), (31.875, 35.225)]


ROTA_PX = suave([p(*c) for c in CAMINHO], 12)
ROTULOS_PX = [p(32.93, 35.25), p(32.20, 35.035), p(31.45, 35.00)]


def montar():
    img = Image.open(FUNDO).convert("RGB").resize((W, H))
    d = ImageDraw.Draw(img)

    # Mar Mediterrâneo: da costa até a borda esquerda
    costa = suave([p(*c) for c in COSTA], 10)
    mar = [(-40, costa[0][1])] + costa + [(-40, costa[-1][1])]
    aquarela(img, mar, AZUL, alfa=140, seed=3, borda=False)
    b = Image.new("L", (W, H), 0)
    ImageDraw.Draw(b).line(costa, fill=200, width=5, joint="curve")
    img.paste(Image.new("RGB", (W, H), AZUL_TINTA), (0, 0), b.filter(ImageFilter.GaussianBlur(1.5)))

    # Montes: pequenos traços de tinta na região montanhosa central
    random.seed(7)
    m = Image.new("L", (W, H), 0)
    dm = ImageDraw.Draw(m)
    for _ in range(170):
        lat = random.uniform(31.45, 32.95)
        lon = random.uniform(35.02, 35.42) if lat < 32.6 else random.uniform(35.05, 35.48)
        x, y = p(lat, lon)
        if any(math.hypot(x - a, y - c) < 70 for a, c in [p(32.70, 35.30), p(31.78, 35.23)]):
            continue
        if any(math.hypot(x - a, y - c) < 45 for a, c in ROTA_PX):
            continue
        if any(abs(x - a) < 150 and abs(y - c) < 35 for a, c in ROTULOS_PX):
            continue
        r = random.uniform(10, 18)
        dm.line([(x - r, y + r * 0.5), (x, y - r * 0.4), (x + r, y + r * 0.5)], fill=110, width=3)
    img.paste(Image.new("RGB", (W, H), TINTA), (0, 0), m.filter(ImageFilter.GaussianBlur(0.8)))
    d = ImageDraw.Draw(img)

    # Águas interiores e rio
    aquarela(img, suave([p(*c) for c in GALILEIA], 6), AZUL, 170, seed=5)
    aquarela(img, suave([p(*c) for c in MAR_MORTO], 6), (88, 128, 150), 160, seed=9)
    for rio in (JORDAO_NORTE, JORDAO):
        r = Image.new("L", (W, H), 0)
        ImageDraw.Draw(r).line(suave([p(*c) for c in rio], 10), fill=220, width=6, joint="curve")
        img.paste(Image.new("RGB", (W, H), AZUL_TINTA), (0, 0), r.filter(ImageFilter.GaussianBlur(1.2)))
    d = ImageDraw.Draw(img)

    # Nomes das regiões e das águas
    reg = fonte("FreeSerifBold.ttf", 46)
    texto(d, p(32.93, 35.25), "GALILEIA", reg, (110, 78, 45), espaco=1)
    texto(d, p(32.20, 35.035), "SAMARIA", reg, (110, 78, 45))
    texto(d, p(31.45, 35.00), "JUDEIA", reg, (110, 78, 45), espaco=1)
    agua = fonte("FreeSerifItalic.ttf", 40)
    texto_girado(img, p(32.25, 34.55), "Mar Mediterrâneo", fonte("FreeSerifItalic.ttf", 54), 72, AZUL_TINTA)
    texto(d, (p(32.80, 35.65)[0] + 30, p(32.80, 35.65)[1]), "Mar da Galileia", agua, AZUL_TINTA, "lm")
    texto_girado(img, (p(32.20, 35.54)[0] + 45, p(32.20, 35.54)[1]), "Rio Jordão", agua, -86, AZUL_TINTA)
    texto(d, (p(31.42, 35.59)[0] + 30, p(31.42, 35.59)[1]), "Mar Morto", agua, AZUL_TINTA, "lm")
    d = ImageDraw.Draw(img)

    # Nazaré: casinhas
    nx, ny = p(32.70, 35.30)
    for dx, dy, s in [(-26, 6, 20), (0, -4, 24), (26, 8, 18)]:
        x, y = nx + dx, ny + dy
        d.rectangle([x - s / 2, y - s / 2, x + s / 2, y + s / 2], fill=(230, 205, 160), outline=TINTA, width=3)
        d.rectangle([x - 4, y + s / 2 - 10, x + 4, y + s / 2], fill=TINTA)
    texto(d, (nx, ny - 48), "Nazaré", fonte("FreeSerifBold.ttf", 52), TINTA, "md")

    # Jerusalém: muralha com torres e o Templo (bloco alto de teto plano)
    jx, jy = p(31.78, 35.23)
    d.rectangle([jx - 46, jy - 18, jx + 46, jy + 26], fill=(232, 210, 165), outline=TINTA, width=4)
    for tx in (-46, 46):
        d.rectangle([jx + tx - 10, jy - 30, jx + tx + 10, jy + 26], fill=(232, 210, 165), outline=TINTA, width=4)
    for k in range(-36, 40, 12):
        d.rectangle([jx + k, jy - 26, jx + k + 6, jy - 18], fill=TINTA)
    d.rectangle([jx - 9, jy - 52, jx + 9, jy - 18], fill=(245, 236, 210), outline=TINTA, width=3)
    d.rectangle([jx - 4, jy - 42, jx + 4, jy - 24], fill=(200, 150, 40))
    texto(d, (jx + 70, jy), "Jerusalém", fonte("FreeSerifBold.ttf", 52), TINTA, "lm")

    # Rosa dos ventos
    rx, ry = 2330, 190
    d.polygon([(rx, ry - 70), (rx + 16, ry), (rx, ry + 70), (rx - 16, ry)], outline=TINTA, width=3)
    d.polygon([(rx, ry - 70), (rx + 16, ry), (rx - 16, ry)], fill=TINTA)
    d.line([(rx - 50, ry), (rx + 50, ry)], fill=TINTA, width=3)
    texto(d, (rx, ry - 82), "N", fonte("FreeSerifBold.ttf", 40), TINTA, "md")

    # Título
    texto(d, (300, 150), "De Nazaré", fonte("FreeSerifBold.ttf", 76), TINTA)
    texto(d, (300, 235), "a Jerusalém", fonte("FreeSerifBold.ttf", 76), TINTA)
    texto(d, (300, 300), "na época de Jesus", fonte("FreeSerifItalic.ttf", 40), (110, 78, 45))
    return img


def rota_camada():
    """Linha pontilhada vermelha, em camada transparente."""
    camada = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(camada)
    pts = suave([p(*c) for c in CAMINHO], 12)
    # pontos espaçados ao longo da curva
    acum, prox = 0.0, 0.0
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        seg = math.hypot(x2 - x1, y2 - y1)
        while prox <= acum + seg:
            t = (prox - acum) / seg if seg else 0
            x, y = x1 + (x2 - x1) * t, y1 + (y2 - y1) * t
            d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=ROTA + (255,))
            prox += 26
        acum += seg
    return camada


def legenda(img):
    d = ImageDraw.Draw(img)
    x, y = 1990, 1130
    d.rounded_rectangle([x - 40, y - 70, x + 470, y + 170], radius=18, outline=TINTA, width=3)
    for k in range(4):
        d.ellipse([x + k * 26 - 7, y - 7, x + k * 26 + 7, y + 7], fill=ROTA)
    texto(d, (x + 115, y), "caminho", fonte("FreeSerifItalic.ttf", 40), TINTA, "lm")
    texto(d, (x, y + 70), "≈ 130 km", fonte("FreeSerifBold.ttf", 64), ROTA, "lm")
    texto(d, (x, y + 130), "4 a 5 dias a pé", fonte("FreeSerif.ttf", 42), TINTA, "lm")


if __name__ == "__main__":
    print(f"caminho desenhado: {km(CAMINHO):.0f} km em linha entre os pontos")
    base = montar()
    base.save(os.path.join(AQUI, "base.png"))
    rota = rota_camada()
    rota.save(os.path.join(AQUI, "rota.png"))
    final = base.copy()
    final.paste(rota, (0, 0), rota)
    legenda(final)
    final.save(os.path.join(AQUI, "..", "plano-2-1.jpg"), quality=92)
    print("ok")
