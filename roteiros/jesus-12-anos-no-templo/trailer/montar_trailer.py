"""Trailer vertical (1080x1920) de "Na Casa do Meu Pai" para Reels.

Uso (a partir desta pasta):  python3 montar_trailer.py
Usa os clipes animados, as falas e a trilha do filme. Gera trailer-reels.mp4.
"""
import os, subprocess
from PIL import Image, ImageDraw, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
CLIPES = os.path.join(RAIZ, "imagens", "clipes")
AUDIO = os.path.join(RAIZ, "narracao", "audio")
TRILHA = os.path.join(RAIZ, "trilha")
TMP = os.path.join(AQUI, "tmp")
W, H, FPS = 1080, 1920, 24
FONTE = "/usr/share/fonts/truetype/freefont/"


def clipe(p):
    m = os.path.join(CLIPES, "minimax", f"clipe-{p}.mp4")
    return m if os.path.exists(m) else os.path.join(CLIPES, f"clipe-{p}.mp4")


# (plano, duração, modo, centro horizontal do assunto 0..1). modo: "recorte" = enche a tela
# vertical recortando em volta do assunto; "caixa" = quadro 16:9 inteiro sobre fundo desfocado
CENAS = [
    ("1-1", 3.0, "recorte", 0.25), ("2-4", 3.0, "caixa", 0.5), ("4-4", 3.0, "recorte", 0.5),
    ("5-2a", 2.5, "recorte", 0.48), ("6-2", 3.5, "recorte", 0.33), ("6-4", 2.5, "caixa", 0.5),
    ("7-4", 3.5, "recorte", 0.5), ("8-1", 3.0, "caixa", 0.5), ("8-3", 3.5, "caixa", 0.5),
    ("8-6", 3.5, "recorte", 0.40), ("8-7", 5.5, "recorte", 0.38), ("9-3", 5.0, "caixa", 0.5),
    ("9-4", 3.0, "caixa", 0.5), ("10-1", 3.0, "recorte", 0.5), ("10-2", 3.5, "recorte", 0.55),
    ("12-1", 7.5, "caixa", 0.5), ("FIM", 6.5, "fim", 0),
]

# falas: (arquivo, início no trailer, corte inicial, corte final ou None)
FALAS = [
    ("cena01-narrador-1", 0.3, 0.0, 5.5),
    ("cena05-maria-1", 9.1, 0, None),
    ("cena06-maria-1", 11.6, 0, None),
    ("cena06-jose-1", 15.2, 0, None),
    ("cena08-mestre2-1", 24.3, 0, None),
    ("cena08-maria-1", 27.6, 0, 3.2),
    ("cena08-jesus-2", 31.2, 0, None),
    ("cena09-narrador-1", 36.8, 2.2, 15.9),
    ("cena12-narrador-1", 51.3, 0, None),
]

# legendas queimadas (muita gente assiste sem som): (início, fim, texto)
LEGENDAS = [
    (0.3, 2.1, "Você já se perdeu dos seus pais?"),
    (2.5, 5.8, "Ou já viu seus pais preocupados de verdade com você?"),
    (9.1, 11.1, "José, cadê o Jesus?"),
    (11.6, 15.1, "Vocês viram o Jesus? Ele estava com vocês?"),
    (15.2, 17.2, "Vamos voltar. Agora."),
    (24.3, 27.2, "De onde esse menino tirou tanto entendimento?"),
    (27.6, 30.8, "Filho… por que você fez isso com a gente?"),
    (31.2, 32.6, "Por que vocês me procuravam?"),
    (33.0, 36.1, "Vocês não sabiam que eu precisava estar na casa do meu Pai?"),
    (36.8, 38.8, "Jesus sabia mais que os mestres."),
    (39.2, 40.7, "Ele tinha razão no que disse."),
    (41.1, 42.8, "Ele era o Filho de Deus."),
    (43.2, 44.8, "Então, o que ele fez?"),
    (45.2, 46.2, "A Bíblia responde:"),
    (46.6, 50.6, "“Ele voltou com eles para Nazaré e era obediente a eles.”"),
    (51.3, 54.3, "Na próxima vez que seus pais se preocuparem com você…"),
    (54.8, 58.3, "lembre-se de que até Jesus voltou para casa."),
]
CHAMADAS = [(17.5, 21.0, "Três dias de procura")]   # texto grande no alto da tela


def run(cmd):
    subprocess.run(cmd, check=True)


def fonte(nome, tam):
    return ImageFont.truetype(os.path.join(FONTE, nome), tam)


def quebrar(d, texto, f, largura):
    linhas, atual = [], ""
    for p in texto.split():
        t = (atual + " " + p).strip()
        if d.textlength(t, font=f) <= largura:
            atual = t
        else:
            linhas.append(atual)
            atual = p
    linhas.append(atual)
    return linhas


def png_legenda(texto, saida, y_centro=1400, tam=62, nome="FreeSansBold.ttf"):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = fonte(nome, tam)
    linhas = quebrar(d, texto, f, 780)
    alt = tam * 1.25
    y0 = y_centro - alt * len(linhas) / 2
    for i, l in enumerate(linhas):
        d.text((W / 2 - 30, y0 + i * alt + alt / 2), l, font=f, fill=(255, 250, 235), anchor="mm",
               stroke_width=6, stroke_fill=(20, 14, 8))
    im.save(saida)


def png_fim(saida):
    im = Image.new("RGB", (W, H), (14, 22, 48))
    fundo = os.path.join(RAIZ, "imagens", "vertical", "plano-12-1-vertical.jpg")
    if os.path.exists(fundo):
        b = Image.open(fundo).convert("RGB").resize((W, H))
        im = Image.blend(b, Image.new("RGB", (W, H), (10, 14, 30)), 0.62)
    d = ImageDraw.Draw(im)
    claro, ouro = (245, 238, 218), (232, 196, 120)
    d.text((W / 2, 700), "NA CASA", font=fonte("FreeSerifBold.ttf", 130), fill=claro, anchor="mm")
    d.text((W / 2, 850), "DO MEU PAI", font=fonte("FreeSerifBold.ttf", 130), fill=claro, anchor="mm")
    d.text((W / 2, 990), "Lucas 2:41-52", font=fonte("FreeSerifItalic.ttf", 62), fill=ouro, anchor="mm")
    d.text((W / 2, 1230), "Filme completo", font=fonte("FreeSansBold.ttf", 66), fill=claro, anchor="mm")
    d.text((W / 2, 1320), "no perfil @diniltonpereira", font=fonte("FreeSans.ttf", 56), fill=claro, anchor="mm")
    d.text((W / 2, 1720), "Produção com IA", font=fonte("FreeSans.ttf", 40), fill=(200, 200, 210), anchor="mm")
    im.save(saida, quality=95)


def segmento(k, p, dur, modo, c):
    saida = os.path.join(TMP, f"{k:02d}-{p}.mp4")
    if modo == "fim":
        img = os.path.join(TMP, "fim.jpg")
        png_fim(img)
        n = int(dur * FPS)
        vf = (f"scale={2*W}:{2*H},zoompan=z='1+0.04*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
              f":d={n}:s={W}x{H}:fps={FPS},setsar=1,format=yuv420p")
        run(["ffmpeg", "-v", "error", "-y", "-i", img, "-vf", vf, "-frames:v", str(n),
             "-c:v", "libx264", "-crf", "18", saida])
        return saida
    src = clipe(p)
    base = f"fps={FPS},tpad=stop_mode=clone:stop_duration={dur},trim=duration={dur},setpts=PTS-STARTPTS"
    if modo == "recorte":
        larg = round(H * 1344 / 768)   # clipe escalado à altura da tela
        x = max(0, min(larg - W, round(c * larg - W / 2)))
        fc = f"[0:v]{base},scale={larg}:{H}:flags=lanczos,crop={W}:{H}:{x}:0,setsar=1,format=yuv420p[v]"
    else:
        alt = round(W * 768 / 1344 / 2) * 2
        fc = (f"[0:v]{base},split[a][b];"
              f"[a]scale={round(H*1344/768)}:{H},crop={W}:{H},boxblur=30:3,eq=brightness=-0.18[bg];"
              f"[b]scale={W}:{alt}:flags=lanczos[fg];"
              f"[bg][fg]overlay=0:(H-h)/2-120,setsar=1,format=yuv420p[v]")
    run(["ffmpeg", "-v", "error", "-y", "-i", src, "-filter_complex", fc, "-map", "[v]", "-an",
         "-t", str(dur), "-c:v", "libx264", "-crf", "18", "-r", str(FPS), saida])
    return saida


def main():
    os.makedirs(TMP, exist_ok=True)
    segs, t = [], 0.0
    for k, (p, dur, modo, c) in enumerate(CENAS):
        segs.append(segmento(k, p, dur, modo, c))
        t += dur
    total = t
    lista = os.path.join(TMP, "lista.txt")
    with open(lista, "w") as f:
        for s in segs:
            f.write(f"file '{s}'\n")
    video = os.path.join(TMP, "video.mp4")
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lista, "-c", "copy", video])

    # legendas e chamadas
    entradas, filtros, ant = ["-i", video], [], "[0:v]"
    itens = [(a, b, txt, "leg") for a, b, txt in LEGENDAS] + [(a, b, txt, "cham") for a, b, txt in CHAMADAS]
    for i, (a, b, txt, tipo) in enumerate(itens):
        png = os.path.join(TMP, f"txt-{i:02d}.png")
        if tipo == "leg":
            png_legenda(txt, png)
        else:
            png_legenda(txt, png, y_centro=330, tam=88, nome="FreeSerifBold.ttf")
        entradas += ["-i", png]
        filtros.append(f"{ant}[{i+1}:v]overlay=0:0:enable='between(t,{a},{b})'[o{i}]")
        ant = f"[o{i}]"
    filtros.append(f"{ant}fade=t=in:st=0:d=0.4,fade=t=out:st={total-1.2}:d=1.2[vout]")
    video_txt = os.path.join(TMP, "video-texto.mp4")
    run(["ffmpeg", "-v", "error", "-y", *entradas, "-filter_complex", ";".join(filtros),
         "-map", "[vout]", "-c:v", "libx264", "-crf", "19", "-pix_fmt", "yuv420p", video_txt])

    # som: trilha (tema no começo e no fim, angústia no meio), falas por cima, trilha abaixa nas falas
    ent, fil, rot = [], [], []
    for i, (arq, ini, c0, c1) in enumerate(FALAS):
        ent += ["-i", os.path.join(AUDIO, arq + ".mp3")]
        corte = f"atrim=start={c0}" + (f":end={c1}" if c1 else "")
        fil.append(f"[{i}:a]{corte},asetpts=PTS-STARTPTS,"
                   f"aresample=44100,adelay={int(ini*1000)}:all=1,volume=1.6[f{i}]")
        rot.append(f"[f{i}]")
    n = len(FALAS)
    ent += ["-i", os.path.join(TRILHA, "tema-principal.mp3"), "-i", os.path.join(TRILHA, "angustia.mp3"),
            "-i", os.path.join(TRILHA, "tema-principal.mp3")]
    fil.append(f"[{n}:a]atrim=0:9.5,afade=t=out:st=8.3:d=1.2,aresample=44100[m1]")
    fil.append(f"[{n+1}:a]atrim=0:23,afade=t=in:d=1,afade=t=out:st=21.5:d=1.5,aresample=44100,"
               f"adelay=8500:all=1[m2]")
    fil.append(f"[{n+2}:a]atrim=60:{60+total-30},asetpts=PTS-STARTPTS,afade=t=in:d=1.5,"
               f"afade=t=out:st={total-30-2.5}:d=2.5,aresample=44100,adelay=30000:all=1[m3]")
    fil.append("[m1][m2][m3]amix=inputs=3:normalize=0,volume=0.55[mus]")
    fil.append(f"{''.join(rot)}amix=inputs={n}:normalize=0,apad=whole_dur={total},asplit[voz][sc]")
    fil.append("[mus][sc]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=400[musd]")
    fil.append(f"[voz][musd]amix=inputs=2:normalize=0,atrim=0:{total},loudnorm=I=-14:TP=-1.5[aout]")
    som = os.path.join(TMP, "som.m4a")
    run(["ffmpeg", "-v", "error", "-y", *ent, "-filter_complex", ";".join(fil), "-map", "[aout]",
         "-c:a", "aac", "-b:a", "192k", "-ar", "44100", som])

    saida = os.path.join(AQUI, "trailer-reels.mp4")
    run(["ffmpeg", "-v", "error", "-y", "-i", video_txt, "-i", som, "-map", "0:v", "-map", "1:a",
         "-c:v", "copy", "-c:a", "copy", "-shortest", "-movflags", "+faststart", saida])
    print(f"pronto: trailer-reels.mp4 ({total:.1f} s)")


if __name__ == "__main__":
    main()
