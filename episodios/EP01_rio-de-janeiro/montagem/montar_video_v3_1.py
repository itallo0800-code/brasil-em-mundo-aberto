"""EP01 v3.1: correcoes somente de edicao sobre os clipes da v3 (decisao A da auditoria de 2026-12-05).

Nada e gerado: usa os mesmos clipes do Canva da v3, o quadro CENA_004 da v1, as mesmas vozes e a trilha provisoria.

Mudancas em relacao a v3:
- 01: "CADE ELES?" maior, com faixa; efeito de rebobinar nos ultimos 0,45 s.
- 04: 3,5 s; tela de missao desenhada na edicao (objetivo escrito, marcadores COMBO e MIRANTE), sem a mao de manga longa.
- 07: 2,5 s. 10: 3 s. 11 (sagui): cortada. 12: 3,5 s.
- 08: icone de copo e biscoito riscado ao lado do "ACABOU".
- 21: cronometro fixo em 00:30.
- 24: recorte para tirar as figuras borradas do canto inferior.
- 25: cartela com o contorno do estado de Sao Paulo.
- Legendas com etiqueta do nome e cor de cada personagem.
- Carroceria aproximada do coral #DA4B35 nas cenas com o carro (ajuste leve; a gradacao final fica para o DaVinci).

Uso:
  python montar_video_v3_1.py <pasta_trabalho> <pasta_fontes> <saida.mp4>
Variaveis: CLIPES (clipes da v3), TESTE3 (clipe da cena 003), QUADROS (quadros da v1), VOZES (rascunhos/vozes_escolhidas),
GEOJSON (estados do Brasil, com a feicao "Sao Paulo"), TRILHA_PY (trilha_provisoria_v1.py).
"""
import json, math, os, subprocess, sys
import importlib.util
import numpy as np
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFilter

WORK, FONTS, SAIDA = sys.argv[1:4]
AQUI = os.path.dirname(os.path.abspath(__file__))
PF = "/mnt/project-files/ep01_rio"
CLIPES = os.environ.get("CLIPES", f"{PF}/video_v3/clipes_canva")
TESTE3 = os.environ.get("TESTE3", f"{PF}/video_v3_teste/canva_cena003_modelo_alternativo_bruto.mp4")
QUADROS = os.environ.get("QUADROS", f"{PF}/video_v1/quadros")
VOZES = os.environ.get("VOZES", os.path.join(AQUI, "..", "rascunhos", "vozes_escolhidas"))
GEOJSON = os.environ.get("GEOJSON", f"{WORK}/br.geojson")
TRILHA_PY = os.environ.get("TRILHA_PY", os.path.join(AQUI, "trilha_provisoria_v1.py"))

# reaproveita os elementos de interface da v1/v2/v3 (mesmas fontes, cores e posicoes)
sys.argv = ["video.py", QUADROS, "-", FONTS, WORK]
_spec = importlib.util.spec_from_file_location("v", os.path.join(AQUI, "montar_video_v1.py"))
v = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(v)
F, rgba, ease, chip, timer, selo, missao_ok, assinatura, text_size = v.F, v.rgba, v.ease, v.chip, v.timer, v.selo, v.missao_ok, v.assinatura, v.text_size
W, H, FPS = 1080, 1920, 30
VERDE, OURO, SOL, CORAL, GRAF, INDIGO, BRANCO = v.VERDE, v.OURO, v.SOL, v.CORAL, v.GRAF, v.INDIGO, v.BRANCO
AZUL, LARANJA, CHUMBO = "#0275CB", "#DE7903", "#4F5B65"

# cor de cada personagem nas legendas (proposta da ficha de continuidade v1)
COR_FALA = {"Rafa": LARANJA, "Luana": VERDE, "Dudu": AZUL, "Ambulante": CHUMBO}

# cena: (fonte, inicio no clipe, duracao). Fonte "quadro" = imagem parada da v1.
PLANO = [
    (1, "h_001.mp4", 0.3, 3), (2, "h_002.mp4", 0.3, 4.5), (3, "TESTE3", 1.6, 3), (4, "quadro", 0, 3.5),
    (5, "h_005.mp4", 0.2, 3), (6, "h_006.mp4", 0.3, 2), (7, "h_007-009.mp4", 0.5, 2.5), (8, "h_007-009.mp4", 5.3, 3),
    (9, "h_007-009.mp4", 10.6, 3), (10, "h_010-012.mp4", 0.5, 3), (12, "h_010-012.mp4", 10.4, 3.5),
    (13, "h_013-015.mp4", 0.8, 3.5), (14, "h_013-015.mp4", 5.4, 2.5), (15, "h_015-018.mp4", 0.3, 3),
    (16, "h_015-016.mp4", 4.8, 3), (17, "h_015-017.mp4", 5.2, 3), (18, "h_015-018.mp4", 5.3, 2),
    (19, "h_019-020.mp4", 0.3, 3), (20, "h_019-020.mp4", 5.8, 2.5), (21, "h_018-021.mp4", 4.9, 3),
    (22, "h_022-023.mp4", 0.3, 2.5), (23, "h_022-023.mp4", 4.3, 5), (24, "h_024_lento.mp4", 0, 5),
]
CENAS_CARRO = {3, 5, 6, 7, 15, 16, 19, 20}
PLACA_8 = (90, 710)  # deslocamento do adesivo "ACABOU" usado na v3 (medido no video v3)

FALAS = {
    3: [(0.3, 3.0, "Rafa", "Pôr do sol sem mate com biscoito? Não dá.")],
    5: [(0.4, 2.6, "Luana", "Eu acho o caminho lá de cima!")],
    9: [(0.1, 1.9, "Ambulante", "Meu parceiro em São Conrado ainda tem!"), (1.9, 3.0, "Dudu", "Valeu, parceiro!")],
    14: [(0.2, 2.5, "Luana", "Caraca, tá lá! Mas tá fechando!")],
    16: [(0.3, 3.0, "Dudu", "Vai lá, Rafa, ela já separou o nosso!")],
    19: [(0.5, 1.6, "Rafa", "Partiu!")],
    20: [(0.2, 2.4, "Luana", "Ninguém derruba esse mate!")],
}
# (arquivo, cena, atraso dentro da cena) -> mesmas posicoes da v2, ajustadas a nova linha do tempo
VOZ = [("falas_ep01/fala_003_rafa.mp3", 3, 0.3), ("falas_ep01/fala_005_luana.mp3", 5, 0.4),
       ("falas_ep01/fala_009_ambulante.mp3", 9, 0.1), ("falas_ep01/fala_009_dudu.mp3", 9, 1.9),
       ("falas_ep01/fala_014_luana.mp3", 14, 0.2), ("06-dudu-carioca-fala-nova.mp3", 16, 0.3),
       ("falas_ep01/fala_019_rafa.mp3", 19, 0.5), ("falas_ep01/fala_020_luana.mp3", 20, 0.2)]


def inicios():
    t, ini = 0.0, {}
    for n, _, _, d in PLANO:
        ini[n] = t
        t += d
    ini[25] = t
    return ini, t + 3.0


# ---------------- correcao de cor do carro ----------------
def coral(img):
    a = np.asarray(img).astype(np.float32) / 255
    hsv = np.asarray(img.convert("HSV")).astype(np.float32) / 255
    h, s, val = hsv[..., 0] * 360, hsv[..., 1], hsv[..., 2]
    hd = np.minimum(np.abs(h - 7), 360 - np.abs(h - 7))
    m = np.clip((12 - hd) / 6, 0, 1) * np.clip((s - 0.6) / 0.12, 0, 1) * np.clip((val - 0.12) / 0.1, 0, 1)
    m = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2))).astype(np.float32) / 255
    hsv2 = np.stack([hsv[..., 0], s + (0.76 - s) * 0.6, np.minimum(1, val * 1.14)], -1)
    rgb2 = np.asarray(Image.fromarray((hsv2 * 255).astype(np.uint8), "HSV").convert("RGB")).astype(np.float32) / 255
    return Image.fromarray(((a * (1 - m[..., None]) + rgb2 * m[..., None]) * 255).clip(0, 255).astype(np.uint8))


# ---------------- icones originais do estudio ----------------
def icone_copo(d, cx, cy, r, cor, a=255):
    d.polygon([(cx - r * 0.45, cy - r * 0.55), (cx + r * 0.45, cy - r * 0.55), (cx + r * 0.32, cy + r * 0.6), (cx - r * 0.32, cy + r * 0.6)], fill=rgba(cor, a))
    d.line([(cx + r * 0.1, cy - r * 0.55), (cx + r * 0.3, cy - r * 0.95)], fill=rgba(cor, a), width=max(3, int(r * 0.12)))


def icone_biscoito(d, cx, cy, r, cor, a=255):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=rgba(cor, a), width=max(4, int(r * 0.42)))


def icone_binoculo(d, cx, cy, r, cor, a=255):
    for dx in (-0.5, 0.5):
        d.ellipse([cx + dx * r - r * 0.42, cy - r * 0.1, cx + dx * r + r * 0.42, cy + r * 0.74], fill=rgba(cor, a))
        d.rectangle([cx + dx * r - r * 0.26, cy - r * 0.6, cx + dx * r + r * 0.26, cy + r * 0.2], fill=rgba(cor, a))
    d.rectangle([cx - r * 0.25, cy - r * 0.3, cx + r * 0.25, cy + r * 0.05], fill=rgba(cor, a))


def marcador(img, cx, cy, tipo, rotulo, pop):
    if pop <= 0:
        return
    d = ImageDraw.Draw(img)
    r = int(46 * (0.6 + 0.4 * pop))
    a = int(255 * min(1, pop))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=rgba(CORAL if tipo == "combo" else VERDE, a), outline=rgba(BRANCO, a), width=5)
    if tipo == "combo":
        icone_copo(d, cx - r * 0.25, cy + 2, r * 0.6, BRANCO, a)
        icone_biscoito(d, cx + r * 0.38, cy + r * 0.2, r * 0.24, SOL, a)
    else:
        icone_binoculo(d, cx, cy - 4, r * 0.62, BRANCO, a)
    f = F("oswald", 38, 600)
    tw, th, oy = text_size(d, rotulo, f)
    d.rounded_rectangle([cx - tw / 2 - 16, cy + r + 10, cx + tw / 2 + 16, cy + r + 20 + th + 14], radius=10, fill=rgba(GRAF, int(a * 0.9)))
    d.text((cx - tw / 2, cy + r + 17 - oy), rotulo, font=f, fill=rgba(BRANCO, a))


# ---------------- elementos novos da v3.1 ----------------
def regiao01(img, alpha, slide):
    v.regiao(img, "RIO DE JANEIRO", None, alpha, slide)
    d = ImageDraw.Draw(img)
    f = F("oswald", 84, 600)
    s = "CADÊ ELES?"
    tw, th, oy = text_size(d, s, f)
    x, y = 70 - int((1 - slide) * 60), 420
    d.rectangle([x, y, x + tw + 50, y + th + 34], fill=rgba(GRAF, int(215 * alpha)))
    d.text((x + 25, y + 17 - oy), s, font=f, fill=rgba(SOL, int(255 * alpha)))


def rebobinar_icone(img, a):
    d = ImageDraw.Draw(img)
    cx, cy = W // 2, H // 2 - 100
    d.rounded_rectangle([cx - 150, cy - 90, cx + 150, cy + 90], radius=40, fill=rgba(GRAF, int(190 * a)))
    for dx in (-70, 10):
        d.polygon([(cx + dx + 60, cy - 50), (cx + dx + 60, cy + 50), (cx + dx, cy)], fill=rgba(BRANCO, int(255 * a)))


def tela_missao(base, t):
    """CENA_004 refeita na edicao: fundo desfocado e tela do celular com o objetivo da missao."""
    img = base.filter(ImageFilter.GaussianBlur(22)).convert("RGBA")
    img.alpha_composite(Image.new("RGBA", (W, H), (10, 14, 24, 120)))
    d = ImageDraw.Draw(img)
    # cartao do objetivo
    a1 = ease((t - 0.15) / 0.3)
    fpill, fbig = F("oswald", 44, 600), F("oswald", 70, 600)
    y = 380
    d.rounded_rectangle([90, y, W - 90, y + 250], radius=30, fill=rgba(GRAF, int(225 * a1)))
    pw = d.textlength("MISSÃO", font=fpill) + 50
    d.rounded_rectangle([(W - pw) / 2, y - 30, (W + pw) / 2, y + 40], radius=35, fill=rgba(CORAL, int(255 * a1)))
    d.text(((W - pw) / 2 + 25, y - 26), "MISSÃO", font=fpill, fill=rgba(BRANCO, int(255 * a1)))
    for i, ln in enumerate(["MATE + BISCOITO", "ANTES DO PÔR DO SOL"]):
        tw = d.textlength(ln, font=fbig)
        d.text(((W - tw) / 2, y + 62 + i * 88), ln, font=fbig, fill=rgba(SOL if i == 0 else BRANCO, int(255 * a1)))
    # celular com mapa simplificado original
    x0, y0, x1, y1 = 250, 690, 830, 1500
    d.rounded_rectangle([x0 - 16, y0 - 16, x1 + 16, y1 + 16], radius=60, fill=rgba("#111418"))
    d.rounded_rectangle([x0, y0, x1, y1], radius=46, fill=rgba("#0E2A3F"))
    mapa = Image.new("RGBA", (x1 - x0, y1 - y0), (0, 0, 0, 0))
    m = ImageDraw.Draw(mapa)
    mw, mh = mapa.size
    m.polygon([(0, mh * 0.62), (mw * 0.35, mh * 0.7), (mw * 0.6, mh * 0.82), (mw, mh * 0.78), (mw, mh), (0, mh)], fill=rgba(AZUL))
    m.polygon([(mw * 0.55, 0), (mw, 0), (mw, mh * 0.35), (mw * 0.8, mh * 0.3)], fill=rgba(AZUL))
    for i in range(7):
        m.line([(0, 60 + i * 95), (mw, 20 + i * 105)], fill=rgba("#1F4A66"), width=9)
    pts = [(mw * 0.82, mh * 0.18), (mw * 0.62, mh * 0.42), (mw * 0.55, mh * 0.62), (mw * 0.22, mh * 0.66)]
    prog = ease((t - 0.6) / 1.0)
    segs = []
    for i in range(len(pts) - 1):
        segs.append((pts[i], pts[i + 1]))
    total = len(segs) * prog
    for i, (p, q) in enumerate(segs):
        k = min(1, max(0, total - i))
        if k > 0:
            m.line([p, (p[0] + (q[0] - p[0]) * k, p[1] + (q[1] - p[1]) * k)], fill=rgba(SOL), width=12)
    img.alpha_composite(mapa, (x0, y0))
    d = ImageDraw.Draw(img)
    # voce (Praca Maua), combo (Copacabana), mirante (Pedra Bonita)
    px, py = x0 + pts[0][0], y0 + pts[0][1]
    d.ellipse([px - 22, py - 22, px + 22, py + 22], fill=rgba(BRANCO), outline=rgba(VERDE), width=8)
    marcador(img, int(x0 + pts[2][0]), int(y0 + pts[2][1]), "combo", "COMBO", ease((t - 1.0) / 0.25))
    marcador(img, int(x0 + pts[3][0]), int(y0 + pts[3][1]), "mirante", "MIRANTE", ease((t - 1.4) / 0.25))
    # tempo dentro da tela, bem legivel
    f = F("interb", 64)
    s = "45:00"
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([(W - tw) / 2 - 40, y0 + 30, (W + tw) / 2 + 40, y0 + 130], radius=24, fill=rgba(GRAF, 235))
    d.text(((W - tw) / 2, y0 + 44), s, font=f, fill=rgba(SOL))
    fl = F("oswald", 34, 600)
    lw = d.textlength("ATÉ O PÔR DO SOL", font=fl)
    d.text(((W - lw) / 2, y0 + 140), "ATÉ O PÔR DO SOL", font=fl, fill=rgba(BRANCO), stroke_width=3, stroke_fill=rgba("#000000", 140))
    return img.convert("RGB")


def acabou_icone(img, a):
    d = ImageDraw.Draw(img)
    cx, cy, r = 740, 384, 62
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=rgba(GRAF, int(220 * a)), outline=rgba(BRANCO, int(255 * a)), width=5)
    icone_copo(d, cx - 16, cy + 2, 36, BRANCO, int(255 * a))
    icone_biscoito(d, cx + 22, cy + 14, 15, SOL, int(255 * a))
    d.line([cx - r * 0.7, cy + r * 0.7, cx + r * 0.7, cy - r * 0.7], fill=rgba(CORAL, int(255 * a)), width=10)


def legenda(img, quem, s, alpha):
    d = ImageDraw.Draw(img)
    f = F("inter", 50)
    lines = v.wrap(d, s, f, 860)
    lh = 66
    y = 1390 - len(lines) * lh
    cor = COR_FALA.get(quem, GRAF)
    larg = max(d.textlength(ln, font=f) for ln in lines)
    xe = (W - larg) / 2 - 22
    ft = F("oswald", 36, 600)
    nome = quem.upper()
    tw, th, oy = text_size(d, nome, ft)
    d.rounded_rectangle([xe, y - th - 30, xe + tw + 32, y - 8], radius=10, fill=rgba(cor, int(240 * alpha)))
    d.text((xe + 16, y - th - 21 - oy), nome, font=ft, fill=rgba(BRANCO, int(255 * alpha)))
    for ln in lines:
        tw2 = d.textlength(ln, font=f)
        x = (W - tw2) / 2
        d.rounded_rectangle([x - 22, y - 6, x + tw2 + 22, y + lh - 4], radius=12, fill=rgba(GRAF, int(200 * alpha)))
        d.rectangle([x - 22, y - 6, x - 14, y + lh - 4], fill=rgba(cor, int(255 * alpha)))
        d.text((x, y + 2), ln, font=f, fill=rgba(BRANCO, int(255 * alpha)))
        y += lh


def ui(n, t, dur):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    a = ease(t / 0.25) * (ease((dur - t) / 0.15) if n != 24 else 1)
    if n == 1:
        regiao01(img, ease((t - 0.3) / 0.3) * ease((dur - 0.45 - t) / 0.1), ease((t - 0.3) / 0.4))
    elif n == 2:
        p = ease((t - 0.6) / 0.25)
        selo(img, "NOVA REGIÃO DESBLOQUEADA", p * ease((dur - t) / 0.2), p)
    elif n == 3:
        chip(img, 70, 240, "45 MIN ANTES", F("oswald", 50, 600), alpha=a, bar=CORAL)
    elif n == 7:
        chip(img, 70, 240, "COPACABANA", F("oswald", 50, 600), alpha=a, bar=VERDE)
        timer(img, "30:00", a)
    elif n == 8:
        acabou_icone(img, ease((t - 0.3) / 0.25))
    elif n == 10:
        chip(img, 70, 240, "ENQUANTO ISSO: FLORESTA DA TIJUCA", F("oswald", 46, 600), alpha=a, bar=VERDE)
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
        timer(img, "00:30", 1.0, warn=True)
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
            legenda(img, quem, s, ease((t - t0) / 0.12) * ease((t1 - t) / 0.12))
    return img


def ler_quadros(fonte, ini, dur):
    caminho = TESTE3 if fonte == "TESTE3" else f"{CLIPES}/{fonte}"
    nf = int(round(dur * FPS))
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(ini), "-i", caminho, "-t", str(dur), "-vf", f"fps={FPS},scale={W}:{H}:flags=lanczos",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    fr, last = [], None
    for _ in range(nf):
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3:
            b = last
        last = b
        fr.append(b)
    p.stdout.close()
    p.wait()
    return fr


def render(item):
    n, fonte, ini, dur = item
    nf = int(round(dur * FPS))
    out = f"{WORK}/seg_{n:03d}.mp4"
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    if fonte == "quadro":
        base = Image.open(f"{QUADROS}/CENA_{n:03d}.png").convert("RGB")
        for i in range(nf):
            fr = Image.fromarray(np.asarray(tela_missao(base, i / FPS))).convert("RGBA")
            fr.alpha_composite(ui(n, i / FPS, dur))
            enc.stdin.write(fr.convert("RGB").tobytes())
    else:
        quadros = ler_quadros(fonte, ini, dur)
        for i in range(nf):
            t = i / FPS
            b = quadros[i]
            efeito_rebobinar = n == 1 and t > dur - 0.45
            if efeito_rebobinar:  # volta rapido pelos quadros da propria cena
                k = (t - (dur - 0.45)) / 0.45
                b = quadros[max(0, int((nf - 14) * (1 - k)))]
            img = Image.frombytes("RGB", (W, H), b)
            if n in CENAS_CARRO:
                img = coral(img)
            if n == 24:  # recorte: amplia 12% ancorado no alto a direita
                z = 1.12
                img = img.resize((int(W * z), int(H * z)), Image.LANCZOS).crop((int(W * z) - W, 0, int(W * z), H))
            if efeito_rebobinar:
                r, g, bb = img.split()
                img = Image.merge("RGB", (r.transform(img.size, Image.AFFINE, (1, 0, -10, 0, 1, 0)), g, bb.transform(img.size, Image.AFFINE, (1, 0, 10, 0, 1, 0))))
                arr = np.asarray(img).astype(np.int16)
                arr[::6] = arr[::6] * 0.55
                img = Image.fromarray(arr.clip(0, 255).astype(np.uint8))
            fr = img.convert("RGBA")
            if n == 8:
                st = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                v.placa_acabou(st)
                fr.alpha_composite(st.transform((W, H), Image.AFFINE, (1, 0, PLACA_8[0], 0, 1, PLACA_8[1])))
            fr.alpha_composite(ui(n, t, dur))
            if efeito_rebobinar:
                rebobinar_icone(fr, ease((t - (dur - 0.45)) / 0.1))
            enc.stdin.write(fr.convert("RGB").tobytes())
    enc.stdin.close()
    enc.wait()
    return n


def contorno_sp():
    g = json.load(open(GEOJSON))
    for ft in g["features"]:
        nome = ft["properties"].get("name", "")
        if nome in ("São Paulo", "Sao Paulo"):
            geom = ft["geometry"]
            polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
            return max((p[0] for p in polys), key=len)
    raise SystemExit("Feição São Paulo não encontrada no GeoJSON")


def cartela(dur=3.0):
    out = f"{WORK}/seg_025.mp4"
    nf = int(dur * FPS)
    ring = contorno_sp()
    xs, ys = [p[0] for p in ring], [p[1] for p in ring]
    lat0 = math.cos(math.radians(sum(ys) / len(ys)))
    bw, bh = (max(xs) - min(xs)) * lat0, max(ys) - min(ys)
    esc = min(600 / bw, 360 / bh)
    ox, oy = (W - bw * esc) / 2, 360 + (360 - bh * esc) / 2
    pts = [(ox + (x - min(xs)) * lat0 * esc, oy + (max(ys) - y) * esc) for x, y in ring]
    first = Image.open(f"{QUADROS}/CENA_001.png").convert("RGBA")
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(nf):
        t = i / FPS
        img = Image.new("RGBA", (W, H), rgba(INDIGO))
        dd = ImageDraw.Draw(img)
        a = ease(t / 0.3)
        dd.polygon(pts, fill=rgba("#5A3681", int(255 * a)), outline=rgba(OURO, int(255 * a)))
        dd.line(pts + [pts[0]], fill=rgba(OURO, int(255 * a)), width=7, joint="curve")
        # marcador na capital (aproximado: -46.63, -23.55)
        cx, cy = ox + (-46.63 - min(xs)) * lat0 * esc, oy + (max(ys) - (-23.55)) * esc
        pop = ease((t - 0.4) / 0.3)
        r = 18 * pop
        dd.ellipse([cx - r, cy - r, cx + r, cy + r], fill=rgba(CORAL, int(255 * pop)), outline=rgba(BRANCO, int(255 * pop)), width=4)
        f1, f2 = F("oswald", 56, 500), F("anton", 170)
        s1, s2 = "PRÓXIMA REGIÃO", "SÃO PAULO"
        w1, w2 = dd.textlength(s1, font=f1), dd.textlength(s2, font=f2)
        dd.text(((W - w1) / 2, 790), s1, font=f1, fill=rgba(BRANCO, int(255 * a)))
        dd.text(((W - w2) / 2, 870), s2, font=f2, fill=rgba(SOL, int(255 * a)))
        dd.rectangle([(W - w2) / 2, 1100, (W + w2) / 2, 1110], fill=rgba(OURO, int(255 * a)))
        if t > dur - 0.5:
            img = Image.blend(img, first, ease((t - (dur - 0.5)) / 0.5))
        enc.stdin.write(img.convert("RGB").tobytes())
    enc.stdin.close()
    enc.wait()


def audio(ini, fim):
    T = [ini.get(k, ini[12] if k == 11 else None) for k in range(1, 25)] + [ini[25], fim]
    trilha = f"{WORK}/trilha.wav"
    subprocess.run([sys.executable, TRILHA_PY, trilha, str(fim), ",".join(f"{x:.3f}" for x in T)], check=True)
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", trilha]
    for arq, _, _ in VOZ:
        cmd += ["-i", os.path.join(VOZES, arq)]
    fl = []
    for k, (arq, n, off) in enumerate(VOZ, 1):
        ms = int(round((ini[n] + off) * 1000))
        fl.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={ms}|{ms},volume=1.6[v{k}]")
    fl.append("".join(f"[v{k}]" for k in range(1, len(VOZ) + 1)) + f"amix=inputs={len(VOZ)}:normalize=0,apad=whole_dur={fim}[vozes]")
    fl.append("[vozes]asplit=2[vz][sc]")
    fl.append("[0:a][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[mus]")
    fl.append(f"[mus][vz]amix=inputs=2:normalize=0,atrim=0:{fim},loudnorm=I=-14:TP=-1.5:LRA=11[out]")
    cmd += ["-filter_complex", ";".join(fl), "-map", "[out]", "-ar", "48000", f"{WORK}/mix.wav"]
    subprocess.run(cmd, check=True)
    return f"{WORK}/mix.wav"


if __name__ == "__main__":
    os.makedirs(WORK, exist_ok=True)
    ini, fim = inicios()
    so = os.environ.get("SO_CENA")
    itens = [p for p in PLANO if so is None or str(p[0]) == so]
    with Pool(int(os.environ.get("PROC", "4"))) as pool:
        pool.map(render, itens)
    if so:
        sys.exit(0)
    cartela()
    with open(f"{WORK}/lista.txt", "w") as f:
        for n, _, _, _ in PLANO:
            f.write(f"file 'seg_{n:03d}.mp4'\n")
        f.write("file 'seg_025.mp4'\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{WORK}/lista.txt", "-c", "copy", f"{WORK}/video.mp4"], check=True)
    mix = audio(ini, fim)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{WORK}/video.mp4", "-i", mix, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", SAIDA], check=True)
    print("ok", SAIDA, "duracao", fim)
