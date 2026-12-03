"""Monta o EP01 a partir dos 24 quadros: movimento de camera na edicao, textos de tela e legendas.
Uso: python video.py <pasta_quadros> <pasta_cenas_json> <fonts> <saida_dir> [cena]"""
import sys, json, math, subprocess, os
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont, ImageFilter

QD, CENAS, FONTS, OUT = sys.argv[1:5]
ONLY = sys.argv[5] if len(sys.argv) > 5 else None
W, H, FPS = 1080, 1920, 30
INTER = "/usr/share/fonts/opentype/inter/"

VERDE, OURO, SOL, CORAL, GRAF, INDIGO, BRANCO = "#059D58", "#DAB10E", "#FED147", "#DA4B35", "#34363A", "#3E2994", "#FFFFFF"

def F(name, size, wght=None):
    p = {"anton": f"{FONTS}/Anton-Regular.ttf", "oswald": f"{FONTS}/Oswald.ttf", "marker": f"{FONTS}/PermanentMarker.ttf",
         "inter": INTER + "Inter-SemiBold.otf", "interb": INTER + "Inter-Bold.otf"}[name]
    f = ImageFont.truetype(p, size)
    if name == "oswald":
        try:
            f.set_variation_by_axes([wght or 600])
        except Exception:
            pass
    return f

def rgba(hexc, a=255):
    hexc = hexc.lstrip("#")
    return tuple(int(hexc[i:i + 2], 16) for i in (0, 2, 4)) + (a,)

def ease(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)

# ---------- elementos de interface (originais do estudio) ----------
def text_size(d, s, f):
    b = d.textbbox((0, 0), s, font=f)
    return b[2] - b[0], b[3] - b[1], b[1]

def chip(img, x, y, s, f, fg=BRANCO, bg=GRAF, alpha=1.0, pad=(28, 16), anchor="l", bar=None):
    d = ImageDraw.Draw(img)
    tw, th, oy = text_size(d, s, f)
    w, h = tw + pad[0] * 2 + (14 if bar else 0), th + pad[1] * 2
    if anchor == "c":
        x = x - w // 2
    elif anchor == "r":
        x = x - w
    d.rounded_rectangle([x, y, x + w, y + h], radius=h // 4, fill=rgba(bg, int(205 * alpha)))
    if bar:
        d.rounded_rectangle([x, y, x + 10, y + h], radius=4, fill=rgba(bar, int(255 * alpha)))
    d.text((x + pad[0] + (14 if bar else 0), y + pad[1] - oy), s, font=f, fill=rgba(fg, int(255 * alpha)))
    return w, h

def timer(img, s, alpha, label=None, warn=False):
    # cronometro no canto superior direito, dentro da area segura
    d = ImageDraw.Draw(img)
    f = F("interb", 64)
    tw, th, oy = text_size(d, s, f)
    x1, y0 = 1080 - 70, 230
    w, h = tw + 130, th + 44
    x0 = x1 - w
    d.rounded_rectangle([x0, y0, x1, y0 + h], radius=22, fill=rgba(GRAF, int(215 * alpha)))
    cx, cy, r = x0 + 50, y0 + h // 2, 20
    col = CORAL if warn else SOL
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=rgba(col, int(255 * alpha)), width=6)
    d.line([cx, cy, cx, cy - 12], fill=rgba(col, int(255 * alpha)), width=5)
    d.line([cx, cy, cx + 9, cy], fill=rgba(col, int(255 * alpha)), width=5)
    d.text((x0 + 88, y0 + 22 - oy), s, font=f, fill=rgba(col, int(255 * alpha)))
    if label:
        fl = F("oswald", 34, 600)
        lw, lh, loy = text_size(d, label, fl)
        d.text((x1 - lw - 6, y0 + h + 12 - loy), label, font=fl, fill=rgba(BRANCO, int(255 * alpha)), stroke_width=3, stroke_fill=rgba("#000000", int(120 * alpha)))

def regiao(img, titulo, sub, alpha, slide):
    # rotulo de regiao: faixa verde com filete ouro (Oswald SemiBold)
    d = ImageDraw.Draw(img)
    f = F("oswald", 96, 600)
    tw, th, oy = text_size(d, titulo, f)
    x = 70 - int((1 - slide) * 60)
    y = 260
    d.rectangle([x, y, x + tw + 60, y + th + 40], fill=rgba(VERDE, int(235 * alpha)))
    d.rectangle([x, y + th + 40, x + tw + 60, y + th + 48], fill=rgba(OURO, int(255 * alpha)))
    d.text((x + 30, y + 20 - oy), titulo, font=f, fill=rgba(BRANCO, int(255 * alpha)))
    if sub:
        fs = F("oswald", 56, 500)
        d.text((x + 4, y + th + 70), sub, font=fs, fill=rgba(SOL, int(255 * alpha)), stroke_width=3, stroke_fill=rgba("#000000", int(140 * alpha)))

def selo(img, s, alpha, pop, y=330, cor=CORAL):
    d = ImageDraw.Draw(img)
    f = F("oswald", int(64 * (0.85 + 0.15 * pop)), 600)
    tw, th, oy = text_size(d, s, f)
    w, h = tw + 90, th + 56
    x0, y0 = (W - w) // 2, y
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=h // 2, fill=rgba(cor, int(240 * alpha)), outline=rgba(OURO, int(255 * alpha)), width=6)
    d.text((x0 + 45, y0 + 28 - oy), s, font=f, fill=rgba(BRANCO, int(255 * alpha)))

def toast(img, s, alpha, slide, icone="olho"):
    d = ImageDraw.Draw(img)
    f = F("inter", 46)
    tw, th, oy = text_size(d, s, f)
    w, h = tw + 140, th + 50
    x0 = (W - w) // 2
    y0 = 230 - int((1 - slide) * 80)
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=28, fill=rgba(GRAF, int(220 * alpha)))
    cx, cy = x0 + 50, y0 + h // 2
    d.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], fill=rgba(VERDE, int(255 * alpha)))
    d.line([cx - 10, cy, cx - 2, cy + 9, cx + 12, cy - 9], fill=rgba(BRANCO, int(255 * alpha)), width=6)
    d.text((x0 + 92, y0 + 25 - oy), s, font=f, fill=rgba(BRANCO, int(255 * alpha)))

def wrap(d, s, f, maxw):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=f) <= maxw and len(t) <= 32:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    lines.append(cur)
    return lines[:2]

def legenda(img, s, alpha):
    d = ImageDraw.Draw(img)
    f = F("inter", 50)
    lines = wrap(d, s, f, 860)
    lh = 66
    y = 1390 - len(lines) * lh
    for ln in lines:
        tw = d.textlength(ln, font=f)
        x = (W - tw) / 2
        d.rounded_rectangle([x - 22, y - 6, x + tw + 22, y + lh - 4], radius=12, fill=rgba(GRAF, int(200 * alpha)))
        d.text((x, y + 2), ln, font=f, fill=rgba(BRANCO, int(255 * alpha)))
        y += lh

def missao_ok(img, alpha, pop):
    # selo em pilula do estudio (mesmo estilo de "NOVA REGIAO DESBLOQUEADA"), sem contorno grosso
    selo(img, "COMBO ENTREGUE", alpha, pop, y=300, cor=CORAL)
    d = ImageDraw.Draw(img)
    f2 = F("oswald", 52, 600)
    l2 = "PÔR DO SOL"
    w2, h2, o2 = text_size(d, l2, f2)
    w, h = w2 + 130, h2 + 36
    bx, by = (W - w) // 2, 300 + 150
    d.rounded_rectangle([bx, by, bx + w, by + h], radius=h // 2, fill=rgba(VERDE, int(235 * alpha)))
    d.text((bx + 34, by + 18 - o2), l2, font=f2, fill=rgba(BRANCO, int(255 * alpha)))
    cx, cy = bx + w - 52, by + h // 2
    d.line([cx - 16, cy, cx - 4, cy + 13, cx + 18, cy - 14], fill=rgba(SOL, int(255 * alpha)), width=8)

def assinatura(img, alpha, prog):
    d = ImageDraw.Draw(img)
    f = F("marker", 78)
    s = "Brasil... em outro nível!"
    tw, th, oy = text_size(d, s, f)
    y = 820
    d.text(((W - tw) // 2, y - oy), s, font=f, fill=rgba(BRANCO, int(255 * alpha)), stroke_width=6, stroke_fill=rgba("#000000", int(110 * alpha)))
    fy = F("oswald", 44, 500)
    s2 = "BRASIL EM MUNDO ABERTO"
    w2 = d.textlength(s2, font=fy)
    d.text(((W - w2) / 2, y + th + 50), s2, font=fy, fill=rgba(SOL, int(230 * alpha)), stroke_width=2, stroke_fill=rgba("#000000", int(100 * alpha)))

# ---------- elementos "na cena" (desenhados no quadro, antes do movimento) ----------
def tela_celular(img):
    # tela do celular da CENA_004: mapa simplificado original (sem copiar interface de jogo)
    d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = 372, 520, 742, 1290
    d.rounded_rectangle([x0, y0, x1, y1], radius=34, fill=rgba("#0E2A3F"))
    for i in range(6):
        d.line([x0 + 20, y0 + 120 + i * 110, x1 - 20, y0 + 60 + i * 120], fill=rgba("#1F4A66"), width=10)
    d.polygon([(x0, y1 - 260), (x0 + 140, y1 - 330), (x1, y1 - 210), (x1, y1), (x0, y1)], fill=rgba("#0275CB"))
    d.line([(x0 + 70, y0 + 640), (x0 + 120, y0 + 470), (x0 + 220, y0 + 380), (x0 + 270, y0 + 220)], fill=rgba(SOL), width=10, joint="curve")
    for (px, py, c) in [(x0 + 70, y0 + 640, VERDE), (x0 + 270, y0 + 220, CORAL)]:
        d.ellipse([px - 20, py - 20, px + 20, py + 20], fill=rgba(c), outline=rgba(BRANCO), width=5)
    f = F("interb", 34)
    d.rounded_rectangle([x0 + 20, y0 + 24, x1 - 20, y0 + 92], radius=16, fill=rgba(GRAF, 230))
    d.text((x0 + 40, y0 + 36), "PÔR DO SOL  45:00", font=f, fill=rgba(SOL))

def placa_acabou(img):
    # "ACABOU" escrito a mao no cartao que o ambulante segura na CENA_008
    pl = Image.new("RGBA", (250, 130), (0, 0, 0, 0))
    d = ImageDraw.Draw(pl)
    d.rectangle([0, 0, 249, 129], fill=rgba("#D8C3A0"), outline=rgba("#9C8462"), width=4)
    f = F("marker", 54)
    tw = d.textlength("ACABOU", font=f)
    d.text(((250 - tw) / 2, 28), "ACABOU", font=f, fill=rgba("#2A1E14"))
    pl = pl.rotate(9, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(pl, (470, 1010))

# ---------- roteiro de edicao por cena ----------
FALAS = {
    3: [(0.3, 3.0, "Rafa", "Pôr do sol sem mate com biscoito? Não dá.")],
    5: [(0.4, 2.6, "Luana", "Eu acho o caminho lá de cima!")],
    9: [(0.1, 1.9, "Ambulante", "Meu parceiro em São Conrado ainda tem!"), (1.9, 3.0, "Dudu", "Valeu, parceiro!")],
    14: [(0.2, 2.5, "Luana", "Caraca, tá lá! Mas tá fechando!")],
    16: [(0.3, 3.0, "Dudu", "Vai lá, Rafa, ela já separou o nosso!")],
    19: [(0.5, 1.6, "Rafa", "Partiu!")],
    20: [(0.2, 2.4, "Luana", "Ninguém derruba esse mate!")],
}

def ui(n, t, dur):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    a_in = ease(t / 0.25)
    a = a_in * ease((dur - t) / 0.15) if n not in (24,) else a_in
    if n == 1:
        regiao(img, "RIO DE JANEIRO", "CADÊ ELES?", ease((t - 0.3) / 0.3), ease((t - 0.3) / 0.4))
    elif n == 2:
        p = ease((t - 0.6) / 0.25)
        selo(img, "NOVA REGIÃO DESBLOQUEADA", p * ease((dur - t) / 0.2), p)
    elif n == 3:
        chip(img, 70, 240, "45 MIN ANTES", F("oswald", 50, 600), alpha=a, bar=CORAL)
    elif n == 4:
        timer(img, "45:00", ease((t - 0.4) / 0.25), label="PÔR DO SOL")
    elif n == 7:
        chip(img, 70, 240, "COPACABANA", F("oswald", 50, 600), alpha=a, bar=VERDE)
        timer(img, "30:00", a)
    elif n == 10:
        chip(img, 70, 240, "ENQUANTO ISSO: FLORESTA DA TIJUCA", F("oswald", 46, 600), alpha=a, bar=VERDE)
    elif n == 11:
        toast(img, "AVISTADO: SAGUI", ease(t / 0.2), ease(t / 0.25))
    elif n == 12:
        chip(img, 70, 240, "PEDRA BONITA", F("oswald", 50, 600), alpha=a, bar=VERDE)
    elif n == 15:
        timer(img, "15:00", a)
    elif n == 17:
        p = ease((t - 0.4) / 0.25)
        selo(img, "COMBO GARANTIDO", p * ease((dur - t) / 0.2), p, y=380, cor=VERDE)
    elif n == 19:
        timer(img, "07:00", a)
    elif n == 21:
        s = max(1, int(round(30 - 29 * (t / dur))))
        timer(img, f"00:{s:02d}", 1.0, warn=True)
    elif n == 22:
        timer(img, "00:00", 1.0 if t < 1.2 else ease((dur - t) / 0.4), warn=True)
    elif n == 23:
        p = ease((t - 0.3) / 0.3)
        missao_ok(img, p, p)
    elif n == 24:
        chip(img, 70, 240, "MINUTOS DEPOIS", F("oswald", 50, 600), alpha=ease(t / 0.25) * ease((1.6 - t) / 0.3), bar=OURO)
        assinatura(img, ease((t - 1.6) / 0.6), 1)
    for (t0, t1, quem, s) in FALAS.get(n, []):
        if t0 <= t <= t1:
            legenda(img, s, ease((t - t0) / 0.12) * ease((t1 - t) / 0.12))
    return img

# movimento: (zoom inicial, zoom final, (cx0,cy0), (cx1,cy1)) em fracao do quadro; tremor opcional
def movimento(mov, n):
    z = 1.13
    m = {
        "fixo": (1.0, 1.035, (0.5, 0.5), (0.5, 0.5)),
        "drone_avanco": (1.0, 1.16, (0.5, 0.5), (0.5, 0.47)),
        "drone_subida": (z, z, (0.5, 0.56), (0.5, 0.44)),
        "inclinacao": (z, z, (0.5, 0.57), (0.5, 0.43)),
        "travelling_lateral": (z, z, (0.44, 0.5), (0.56, 0.5)),
        "travelling_frente": (1.0, 1.14, (0.5, 0.5), (0.5, 0.5)),
        "acompanhamento_veiculo": (1.1, 1.12, (0.46, 0.5), (0.54, 0.5)),
        "panoramica": (z, z, (0.44, 0.5), (0.56, 0.5)),
        "camera_na_mao_suave": (1.07, 1.09, (0.5, 0.5), (0.5, 0.5)),
    }.get(mov, (1.0, 1.04, (0.5, 0.5), (0.5, 0.5)))
    if n == 21:  # da direita para a esquerda
        m = (z, z, (0.56, 0.5), (0.44, 0.5))
    if n in (4, 8):  # elementos desenhados no quadro: camera quase parada
        m = (1.0, 1.02, (0.5, 0.5), (0.5, 0.5))
    if n == 24:  # sobe e abre um pouco
        m = (1.14, 1.04, (0.5, 0.56), (0.5, 0.48))
    return m, mov == "camera_na_mao_suave"

def render(n):
    d = json.load(open(f"{CENAS}/CENA_{n:03d}.json"))
    dur = float(d["duracao_s"])
    cam = d.get("camera", {})
    mov = cam.get("movimento") if isinstance(cam, dict) else cam
    src = Image.open(f"{QD}/CENA_{n:03d}.png").convert("RGBA")
    if n == 4:
        tela_celular(src)
    if n == 8:
        placa_acabou(src)
    (z0, z1, c0, c1), shake = movimento(mov, n)
    nf = int(round(dur * FPS))
    out = f"{OUT}/seg_{n:03d}.mp4"
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(nf):
        t = i / FPS
        k = ease(i / max(1, nf - 1)) * 0.6 + (i / max(1, nf - 1)) * 0.4
        zz = z0 + (z1 - z0) * k
        cx = (c0[0] + (c1[0] - c0[0]) * k) * W
        cy = (c0[1] + (c1[1] - c0[1]) * k) * H
        if shake:
            cx += 6 * math.sin(2 * math.pi * 0.7 * t) + 3 * math.sin(2 * math.pi * 1.3 * t + 1)
            cy += 5 * math.sin(2 * math.pi * 0.5 * t + 2)
        vw, vh = W / zz, H / zz
        x0 = min(max(cx - vw / 2, 0), W - vw)
        y0 = min(max(cy - vh / 2, 0), H - vh)
        fr = src.transform((W, H), Image.AFFINE, (1 / zz, 0, x0, 0, 1 / zz, y0), resample=Image.BICUBIC)
        fr.alpha_composite(ui(n, t, dur))
        p.stdin.write(fr.convert("RGB").tobytes())
    p.stdin.close()
    p.wait()
    return n, dur

def cartela(dur=3.0):
    out = f"{OUT}/seg_025.mp4"
    nf = int(dur * FPS)
    first = Image.open(f"{QD}/CENA_001.png").convert("RGBA")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(nf):
        t = i / FPS
        img = Image.new("RGBA", (W, H), rgba(INDIGO))
        dd = ImageDraw.Draw(img)
        a = ease(t / 0.3)
        f1, f2 = F("oswald", 56, 500), F("anton", 170)
        s1, s2 = "PRÓXIMA REGIÃO", "SÃO PAULO"
        w1 = dd.textlength(s1, font=f1)
        w2 = dd.textlength(s2, font=f2)
        dd.text(((W - w1) / 2, 760), s1, font=f1, fill=rgba(BRANCO, int(255 * a)))
        dd.text(((W - w2) / 2, 840), s2, font=f2, fill=rgba(SOL, int(255 * a)))
        dd.rectangle([(W - w2) / 2, 1070, (W + w2) / 2, 1080], fill=rgba(OURO, int(255 * a)))
        # fecha no primeiro quadro da CENA_001 para o loop
        if t > dur - 0.5:
            img = Image.blend(img, first, ease((t - (dur - 0.5)) / 0.5))
        p.stdin.write(img.convert("RGB").tobytes())
    p.stdin.close()
    p.wait()

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    if ONLY:
        if ONLY == "25":
            cartela()
        else:
            print(render(int(ONLY)))
    else:
        with Pool(4) as pool:
            r = pool.map(render, range(1, 25))
        cartela()
        print(r)
