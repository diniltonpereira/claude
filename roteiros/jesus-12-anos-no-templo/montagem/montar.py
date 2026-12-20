"""Monta o filme "Na Casa do Meu Pai" a partir das imagens, clipes, narração e trilha.

Uso (a partir desta pasta):  python3 montar.py
Gera: na-casa-do-meu-pai.mp4 (1920x1080, 24 fps), na-casa-do-meu-pai.srt (legendas)
e timeline.json (onde cada plano e cada fala começa).

Regras da linha do tempo:
- cada plano dura o tempo do storyboard;
- cada fala começa no plano a que está ligada (ANCORAS);
- se a fala anterior ainda não terminou, o plano seguinte espera (o anterior estica);
- se a última fala da cena passar do fim da cena, o último plano estica.
"""
import json, math, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
IMG = os.path.join(RAIZ, "imagens")
AUD = os.path.join(RAIZ, "narracao", "audio")
TRI = os.path.join(RAIZ, "trilha")
SEG = os.path.join(AQUI, "segmentos")
CART = os.path.join(AQUI, "cartelas")
FPS = 24
W, H = 1920, 1080
XF = 0.6          # duração da transição (crossfade) entre planos
FONTE = "/usr/share/fonts/truetype/freefont/"

# (plano, duração em s, movimento). Movimento: in, in-lento, out, esq, dir, sobe, desce, clipe
PLANOS = [
    ("1-1", 5, "in-lento"), ("1-2", 12, "sobe"), ("1-3", 15, "dir"), ("1-4", 8, "in-lento"),
    ("2-1", 15, "mapa"), ("2-2", 15, "in-lento"), ("2-3", 15, "dir"), ("2-4", 25, "esq"),
    ("3-1", 20, "in"), ("3-2", 20, "in-lento"),
    ("4-1", 10, "desce"), ("4-2", 8, "dir"), ("4-3", 10, "sobe"), ("4-4", 7, "in-lento"),
    ("4-5a", 5, "in-lento"), ("4-5b", 5, "esq"), ("4-5c", 5, "in-lento"),
    ("5-1", 8, "in-lento"), ("5-2a", 6, "in-lento"), ("5-2b", 6, "in-lento"), ("5-3", 10, "out"),
    ("5-4", 20, "in"),
    ("6-1", 8, "in-lento"), ("6-2", 12, "dir"), ("6-3", 8, "in-lento"), ("6-4", 10, "in-lento"),
    ("6-5", 12, "in-lento"),
    ("7-1", 10, "esq"), ("7-2", 10, "in-lento"), ("7-3", 10, "out"), ("7-4", 20, "in"),
    ("8-1", 8, "sobe"), ("8-2", 12, "in"), ("8-3", 8, "in-lento"), ("8-4", 12, "in-lento"),
    ("8-5", 8, "in-lento"), ("8-6", 10, "in-lento"), ("8-7", 12, "clipe"), ("8-8", 15, "in-lento"),
    ("9-1", 15, "in-lento"), ("9-2", 8, "in-lento"), ("9-3", 10, "clipe"), ("9-4", 17, "sobe"),
    ("10-1", 12, "in-lento"), ("10-2", 10, "in-lento"), ("10-3", 10, "in"), ("10-4", 8, "in-lento"),
    ("10-5", 10, "dir"),
    ("11-1", 15, "fixo"), ("11-2", 20, "fixo"), ("11-3", 15, "in-lento"),
    ("12-1", 15, "clipe"), ("12-2", 8, "fixo"),
]
CLIPES = {"8-7": "clipe-8-7.mp4", "9-3": "clipe-9-3.mp4", "12-1": "clipe-12-1.mp4",
          "8-2": "teste-8-2-minimax.mp4"}
# clipes animados no MiniMax: imagens/clipes/minimax/clipe-<plano>.mp4 (entram automaticamente)
_MM = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "imagens", "clipes", "minimax")
for _f in sorted(os.listdir(_MM)) if os.path.isdir(_MM) else []:
    if _f.startswith("clipe-") and _f.endswith(".mp4"):
        CLIPES.setdefault(_f[6:-4], os.path.join("minimax", _f))
CARTELAS = {"1-4", "11-1", "11-2", "12-2"}
CORTE_MANUAL = {"6-3": "1186:706:84:32"}   # w:h:x:y no clipe 1344×768

# arquivo de áudio -> plano em que começa (com um pequeno respiro depois do corte)
ANCORAS = [
    ("cena01-narrador-1.mp3", "1-2"),
    ("cena02-narrador-1.mp3", "2-1"),
    ("cena03-narrador-1.mp3", "3-1"),
    ("cena04-jesus-1.mp3", "4-4"), ("cena04-narrador-1.mp3", "4-5a"),
    ("cena05-maria-1.mp3", "5-2a"), ("cena05-jose-1.mp3", "5-2b"), ("cena05-narrador-1.mp3", "5-4"),
    ("cena06-maria-1.mp3", "6-2"), ("cena06-tia-1.mp3", "6-3"), ("cena06-jose-1.mp3", "6-4"),
    ("cena07-narrador-1.mp3", "7-4"),
    ("cena08-mestre1-1.mp3", "8-3"), ("cena08-jesus-1.mp3", "8-3"), ("cena08-mestre2-1.mp3", "8-4"),
    ("cena08-narrador-1.mp3", "8-4"), ("cena08-maria-1.mp3", "8-6"), ("cena08-jesus-2.mp3", "8-7"),
    ("cena08-narrador-2.mp3", "8-8"),
    ("cena09-narrador-1.mp3", "9-1"),
    ("cena10-narrador-1.mp3", "10-1"),
    ("cena11-narrador-1.mp3", "11-1"),
    ("cena12-narrador-1.mp3", "12-1"),
]
RESPIRO = 0.8     # segundos entre o corte e o início da fala
PAUSA = 0.5       # mínimo entre duas falas seguidas


def dur(path):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                          "-of", "csv=p=0", path]))


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"falhou: {' '.join(cmd)[:300]}\n{r.stderr[-1500:]}")


# ---------------- cartelas de texto ----------------
def cartelas():
    os.makedirs(CART, exist_ok=True)
    tinta = (78, 52, 28)

    def f(n, t):
        return ImageFont.truetype(FONTE + n, t)

    def centro(d, y, s, fo, cor=tinta):
        d.text((1280, y), s, font=fo, fill=cor, anchor="mm")

    im = Image.open(os.path.join(IMG, "plano-1-4.jpg")).convert("RGB").resize((2560, 1440))
    d = ImageDraw.Draw(im)
    centro(d, 640, "NA CASA", f("FreeSerifBold.ttf", 190))
    centro(d, 840, "DO MEU PAI", f("FreeSerifBold.ttf", 190))
    centro(d, 1010, "Jesus aos 12 anos no Templo", f("FreeSerifItalic.ttf", 70), (110, 78, 45))
    im.save(os.path.join(CART, "1-4.jpg"), quality=95)

    im = Image.open(os.path.join(IMG, "plano-11-1.jpg")).convert("RGB").resize((2560, 1440))
    d = ImageDraw.Draw(im)
    # centros dos ícones da arte: orelha, balão e mãos
    for x, s in [(528, "Ouvir"), (1280, "Explicar com calma"), (2064, "Voltar e confiar")]:
        d.text((x, 1090), s, font=f("FreeSerifBold.ttf", 84), fill=tinta, anchor="mm")
    im.save(os.path.join(CART, "11-1.jpg"), quality=95)

    im = Image.open(os.path.join(IMG, "plano-11-2.jpg")).convert("RGB").resize((2560, 1440))
    d = ImageDraw.Draw(im)
    centro(d, 620, "“Honre seu pai", f("FreeSerifBoldItalic.ttf", 150))
    centro(d, 800, "e sua mãe.”", f("FreeSerifBoldItalic.ttf", 150))
    centro(d, 980, "Êxodo 20:12 · Efésios 6:2", f("FreeSerif.ttf", 66), (110, 78, 45))
    im.save(os.path.join(CART, "11-2.jpg"), quality=95)

    im = Image.open(os.path.join(IMG, "plano-12-2.jpg")).convert("RGB").resize((2560, 1440))
    d = ImageDraw.Draw(im)
    claro = (240, 232, 210)
    centro(d, 440, "Lucas 2:41-52", f("FreeSerifBold.ttf", 140), claro)
    centro(d, 630, "Na Casa do Meu Pai", f("FreeSerifItalic.ttf", 80), claro)
    centro(d, 745, "Um documentário animado sobre respeito aos pais", f("FreeSerif.ttf", 56), claro)
    centro(d, 930, "Produção com IA", f("FreeSerif.ttf", 56), claro)
    centro(d, 1030, "Editor: Dinilton Pereira Costa", f("FreeSerif.ttf", 56), claro)
    im.save(os.path.join(CART, "12-2.jpg"), quality=95)


def fonte_img(plano):
    if plano in CARTELAS:
        return os.path.join(CART, plano + ".jpg")
    return os.path.join(IMG, f"plano-{plano}.jpg")


# ---------------- linha do tempo ----------------
def linha_do_tempo():
    ancora = {}
    for a, p in ANCORAS:
        ancora.setdefault(p, []).append(a)
    plano_cena = {p: p.split("-")[0] for p, _, _ in PLANOS}
    planos, falas = [], []
    t, fim_fala = 0.0, 0.0
    for i, (p, d, mov) in enumerate(PLANOS):
        if p in ancora:                      # espera a fala anterior acabar
            t = max(t, fim_fala + PAUSA - RESPIRO)
            if planos:
                planos[-1]["dur"] = t - planos[-1]["ini"]
        ini = t
        ini_fala = ini + RESPIRO
        for a in ancora.get(p, []):
            ini_fala = max(ini_fala, fim_fala + PAUSA)
            da = dur(os.path.join(AUD, a))
            falas.append({"arquivo": a, "ini": round(ini_fala, 3), "dur": round(da, 3), "plano": p})
            fim_fala = ini_fala + da
            ini_fala = fim_fala + PAUSA
        planos.append({"plano": p, "ini": ini, "dur": d, "mov": mov})
        t = ini + d
        ultimo_da_cena = i + 1 == len(PLANOS) or plano_cena[PLANOS[i + 1][0]] != plano_cena[p]
        if ultimo_da_cena and fim_fala + 1.2 > t:   # a cena acaba depois da última fala
            planos[-1]["dur"] = fim_fala + 1.2 - ini
            t = fim_fala + 1.2
    for q in planos:
        q["ini"] = round(q["ini"], 3)
        q["dur"] = round(q["dur"], 3)
    return planos, falas, round(t, 3)


# ---------------- segmentos de vídeo ----------------
def segmento(q, k):
    os.makedirs(SEG, exist_ok=True)
    saida = os.path.join(SEG, f"{k:02d}-{q['plano']}.mp4")
    if os.path.exists(saida) and "--refazer" not in sys.argv:   # reaproveita o que já foi renderizado
        return saida
    d = q["dur"] + XF
    n = int(math.ceil(d * FPS))
    if q["plano"] in CLIPES:
        src = os.path.join(IMG, "clipes", CLIPES[q["plano"]])
        dur_clipe = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                          "-of", "csv=p=0", src], capture_output=True, text=True).stdout)
        # desacelera um pouco o clipe (até 1,4x) e, se ainda faltar tempo, segura o último quadro;
        # um zoom lento contínuo por cima evita que o quadro segurado pareça congelado
        lento = max(1.0, min(1.4, d / dur_clipe))
        # corta bordas pretas que algumas imagens de origem tinham
        det = subprocess.run(["ffmpeg", "-v", "info", "-ss", "1", "-i", src, "-t", "1", "-vf",
                              "cropdetect=limit=24:round=2", "-f", "null", "-"],
                             capture_output=True, text=True).stderr
        achados = [l.split("crop=")[-1].split()[0] for l in det.splitlines() if "crop=" in l]
        corte = f"crop={achados[-1]}," if achados else ""
        if q["plano"] in CORTE_MANUAL:   # moldura clara de papel, que o cropdetect não pega
            corte = f"crop={CORTE_MANUAL[q['plano']]},"
        vf = (f"{corte}setpts={lento:.3f}*PTS,fps={FPS},"
              f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},"
              f"tpad=stop_mode=clone:stop_duration={d},trim=duration={d},"
              f"scale={2*W}:{2*H}:flags=lanczos,"
              f"zoompan=z='1+0.05*in/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={FPS},"
              f"setsar=1,format=yuv420p")
        run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", vf, "-an", "-frames:v", str(n),
             "-c:v", "libx264", "-preset", "medium", "-crf", "19", saida])
        return saida
    m = q["mov"]
    N = n - 1
    if m == "in":
        z, x, y = f"1+0.14*on/{N}", "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"
    elif m == "in-lento":
        z, x, y = f"1+0.06*on/{N}", "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"
    elif m == "out":
        z, x, y = f"1.14-0.14*on/{N}", "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"
    elif m == "dir":
        z, x, y = "1.12", f"(iw-iw/zoom)*on/{N}", "ih/2-(ih/zoom/2)"
    elif m == "esq":
        z, x, y = "1.12", f"(iw-iw/zoom)*(1-on/{N})", "ih/2-(ih/zoom/2)"
    elif m == "sobe":
        z, x, y = "1.14", "iw/2-(iw/zoom/2)", f"(ih-ih/zoom)*(1-on/{N})"
    elif m == "desce":
        z, x, y = "1.14", "iw/2-(iw/zoom/2)", f"(ih-ih/zoom)*on/{N}"
    elif m == "mapa":   # aproxima pouco, para o título do mapa não sair do quadro
        z, x, y = f"1+0.05*on/{N}", "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"
    else:               # fixo
        z, x, y = "1", "0", "0"
    vf = (f"scale=3840:2160:force_original_aspect_ratio=increase:flags=lanczos,crop=3840:2160,"
          f"zoompan=z='{z}':x='{x}':y='{y}':d={n}:s={W}x{H}:fps={FPS},setsar=1,format=yuv420p")
    run(["ffmpeg", "-v", "error", "-y", "-i", fonte_img(q["plano"]), "-vf", vf, "-frames:v", str(n),
         "-c:v", "libx264", "-preset", "medium", "-crf", "19", saida])
    return saida


def juntar_video(planos, segs, total):
    entradas, filtros = [], []
    for s in segs:
        entradas += ["-i", s]
    ant = "[0:v]"
    for k in range(1, len(segs)):
        off = planos[k]["ini"]
        # transição mais longa (por preto) entre cenas
        troca_cena = planos[k]["plano"].split("-")[0] != planos[k - 1]["plano"].split("-")[0]
        tipo = "fadeblack" if troca_cena else "fade"
        filtros.append(f"{ant}[{k}:v]xfade=transition={tipo}:duration={XF}:offset={off}[v{k}]")
        ant = f"[v{k}]"
    fim = total
    filtros.append(f"{ant}trim=duration={fim},fade=t=in:st=0:d=1.5,fade=t=out:st={fim-2.5}:d=2.5[vout]")
    saida = os.path.join(AQUI, "video-sem-som.mp4")
    run(["ffmpeg", "-v", "error", "-y", *entradas, "-filter_complex", ";".join(filtros),
         "-map", "[vout]", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
         "-r", str(FPS), saida])
    return saida


# ---------------- som ----------------
def mixar(planos, falas, total):
    ini_cena = {}
    for q in planos:
        ini_cena.setdefault(int(q["plano"].split("-")[0]), q["ini"])
    a6, a8 = ini_cena[6], ini_cena[8]
    tema, ang = os.path.join(TRI, "tema-principal.mp3"), os.path.join(TRI, "angustia.mp3")
    ent = ["-stream_loop", "-1", "-i", tema,          # 0: tema (cenas 1-5)
           "-stream_loop", "-1", "-i", ang,           # 1: angústia (cenas 6-7)
           "-stream_loop", "-1", "-i", tema]          # 2: tema de novo (cena 8 em diante)
    f = [
        f"[0:a]atrim=0:{a6+3},afade=t=in:d=3,afade=t=out:st={a6}:d=3,aformat=sample_rates=44100:channel_layouts=stereo[m1]",
        f"[1:a]atrim=0:{a8-a6+3},afade=t=in:d=3,afade=t=out:st={a8-a6}:d=3,adelay={int(a6*1000)}|{int(a6*1000)},aformat=sample_rates=44100:channel_layouts=stereo[m2]",
        f"[2:a]atrim=0:{total-a8+1},afade=t=in:d=4,afade=t=out:st={total-a8-4}:d=5,adelay={int(a8*1000)}|{int(a8*1000)},aformat=sample_rates=44100:channel_layouts=stereo[m3]",
        "[m1][m2][m3]amix=inputs=3:normalize=0,volume=0.55[musica]",
    ]
    vozes = []
    for j, fa in enumerate(falas):
        ent += ["-i", os.path.join(AUD, fa["arquivo"])]
        idx = 3 + j
        ms = int(fa["ini"] * 1000)
        f.append(f"[{idx}:a]aformat=sample_rates=44100:channel_layouts=stereo,adelay={ms}|{ms}[f{j}]")
        vozes.append(f"[f{j}]")
    f.append(f"{''.join(vozes)}amix=inputs={len(vozes)}:normalize=0,apad=whole_dur={total},asplit=2[voz][chave]")
    # a música abaixa sozinha enquanto alguém fala
    f.append("[musica][chave]sidechaincompress=threshold=0.02:ratio=10:attack=40:release=600[musicaduck]")
    f.append(f"[voz][musicaduck]amix=inputs=2:normalize=0,atrim=0:{total},"
             "loudnorm=I=-16:TP=-1.5:LRA=11[aout]")
    saida = os.path.join(AQUI, "som.m4a")
    run(["ffmpeg", "-v", "error", "-y", *ent, "-filter_complex", ";".join(f), "-map", "[aout]",
         "-ar", "48000", "-c:a", "aac", "-b:a", "192k", saida])
    return saida


# ---------------- legendas ----------------
def legendas(falas):
    textos = {}
    for o in json.load(open(os.path.join(RAIZ, "narracao", "plano-audio.json"))):
        textos[o["arquivo"]] = o["texto"]

    def ts(s):
        h, r = divmod(s, 3600); m, s2 = divmod(r, 60)
        return f"{int(h):02d}:{int(m):02d}:{int(s2):02d},{int(round((s2 % 1) * 1000)):03d}"

    import re
    linhas, n = [], 0
    for fa in falas:
        frases = [x.strip() for x in re.split(r"(?<=[.?!…])\s+", textos[fa["arquivo"]]) if x.strip()]
        total = sum(len(x) for x in frases)
        t = fa["ini"]
        for fr in frases:
            d = fa["dur"] * len(fr) / total
            n += 1
            linhas.append(f"{n}\n{ts(t)} --> {ts(t + d - 0.05)}\n{fr}\n")
            t += d
    open(os.path.join(AQUI, "na-casa-do-meu-pai.srt"), "w").write("\n".join(linhas))


if __name__ == "__main__":
    cartelas()
    planos, falas, total = linha_do_tempo()
    json.dump({"duracao": total, "planos": planos, "falas": falas},
              open(os.path.join(AQUI, "timeline.json"), "w"), ensure_ascii=False, indent=1)
    print(f"duração: {total/60:.2f} min, {len(planos)} planos, {len(falas)} falas")
    legendas(falas)
    if "--so-timeline" in sys.argv:
        sys.exit()
    with ThreadPoolExecutor(4) as ex:
        segs = list(ex.map(lambda kq: segmento(kq[1], kq[0]), enumerate(planos)))
    print("segmentos ok")
    v = juntar_video(planos, segs, total)
    print("vídeo ok")
    a = mixar(planos, falas, total)
    print("som ok")
    run(["ffmpeg", "-v", "error", "-y", "-i", v, "-i", a, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
         "-c:a", "copy", "-shortest", "-movflags", "+faststart", os.path.join(AQUI, "na-casa-do-meu-pai.mp4")])
    print("pronto: na-casa-do-meu-pai.mp4")
    # versão leve (menos de 100 MB) para compartilhar e guardar no repositório
    leve = os.path.join(AQUI, "na-casa-do-meu-pai-leve.mp4")
    base = ["ffmpeg", "-v", "error", "-y", "-i", os.path.join(AQUI, "na-casa-do-meu-pai.mp4"), "-c:v", "libx264",
            "-preset", "slow", "-b:v", "1000k", "-pix_fmt", "yuv420p", "-passlogfile", os.path.join(AQUI, "passe")]
    run(base + ["-pass", "1", "-an", "-f", "mp4", "/dev/null"])
    run(base + ["-pass", "2", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", leve])
    for e in os.listdir(AQUI):
        if e.startswith("passe"):
            os.remove(os.path.join(AQUI, e))
    print("pronto: na-casa-do-meu-pai-leve.mp4")
