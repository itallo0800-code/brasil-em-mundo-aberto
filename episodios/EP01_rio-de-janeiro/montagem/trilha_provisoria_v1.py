"""Trilha provisoria do EP01: samba instrumental sintetizado por codigo (numpy), 105 BPM.
Nada de amostras externas: todos os sons sao gerados aqui. Saida: WAV 48 kHz estereo."""
import sys, numpy as np, wave

SR = 48000
BPM = 105
BEAT = 60 / BPM
S16 = BEAT / 4
DUR = float(sys.argv[2]) if len(sys.argv) > 2 else 75.0
N = int(DUR * SR)
rng = np.random.default_rng(7)

def env_exp(n, tau):
    return np.exp(-np.arange(n) / (tau * SR))

def add(buf, t, sig, gain=1.0):
    i = int(t * SR)
    if i >= len(buf):
        return
    j = min(len(buf), i + len(sig))
    buf[i:j] += sig[: j - i] * gain

def surdo(strong):
    n = int(0.7 * SR)
    t = np.arange(n) / SR
    f = (58 if strong else 72) * (1 + 0.6 * np.exp(-t * 25))
    ph = 2 * np.pi * np.cumsum(f) / SR
    s = np.sin(ph) * env_exp(n, 0.28 if strong else 0.12)
    click = rng.standard_normal(n) * env_exp(n, 0.004) * 0.15
    return s + click

def noise_hit(dur, tau, hp=True):
    n = int(dur * SR)
    x = rng.standard_normal(n)
    if hp:
        x = np.diff(np.concatenate([[0], x]))
    return x * env_exp(n, tau)

def tamborim():
    n = int(0.12 * SR)
    t = np.arange(n) / SR
    s = (np.sin(2 * np.pi * 820 * t) * 0.6 + np.sin(2 * np.pi * 1630 * t) * 0.3) * env_exp(n, 0.025)
    return s + noise_hit(0.12, 0.01) * 0.3

def pluck(freq, dur=0.45):
    n = int(dur * SR)
    t = np.arange(n) / SR
    s = np.zeros(n)
    for h, a in [(1, 1), (2, 0.5), (3, 0.3), (4, 0.18), (5, 0.1)]:
        s += a * np.sin(2 * np.pi * freq * h * t) * env_exp(n, 0.35 / h)
    return s * np.minimum(1, t / 0.002)

def midi(m):
    return 440 * 2 ** ((m - 69) / 12)

# Progressao de 4 compassos (2/4): C6 | A7 | Dm7 | G7
CHORDS = [[60, 64, 67, 69], [61, 64, 67, 69], [62, 65, 69, 72], [59, 62, 65, 67]]
BASS = [48, 45, 50, 43]

layers = {k: np.zeros(N) for k in ["pad", "surdo", "shaker", "tamb", "cav", "agogo"]}
bar = 2 * BEAT
nbars = int(DUR / bar) + 1
for b in range(nbars):
    t0 = b * bar
    ch = CHORDS[b % 4]
    add(layers["surdo"], t0, surdo(False), 0.5)
    add(layers["surdo"], t0 + BEAT, surdo(True), 1.0)
    for k in range(8):
        acc = 1.0 if k % 4 == 3 else 0.45
        add(layers["shaker"], t0 + k * S16, noise_hit(0.08, 0.015), acc * 0.25)
    for k in ([0, 2, 5, 7] if b % 2 == 0 else [2, 5, 7]):
        add(layers["tamb"], t0 + k * S16, tamborim(), 0.5)
    for k in [0, 3, 6]:
        for si, m in enumerate(ch):
            add(layers["cav"], t0 + k * S16 + si * 0.008, pluck(midi(m + 12), 0.35), 0.18)
    for k, m in [(0, 79), (3, 76), (6, 79)] if b % 2 else [(2, 84), (5, 81)]:
        add(layers["agogo"], t0 + k * S16, pluck(midi(m), 0.15), 0.12)
    # pad: acorde sustentado com leve vibrato
    n = int(bar * SR)
    t = np.arange(n) / SR
    s = np.zeros(n)
    for m in ch + [BASS[b % 4]]:
        f = midi(m)
        s += np.sin(2 * np.pi * f * t + 0.3 * np.sin(2 * np.pi * 5 * t)) + 0.3 * np.sin(4 * np.pi * f * t)
    fade = np.minimum(1, np.minimum(t / 0.15, (bar - t) / 0.15))
    add(layers["pad"], t0, s * fade * 0.06)

# Envelopes por secao (tempos em segundos, do roteiro de cenas)
def env(points):
    xs, ys = zip(*points)
    return np.interp(np.arange(N) / SR, xs, ys)

T = [float(x) for x in sys.argv[3].split(",")]  # inicio de cada cena 001..024 + cartela + fim
c = lambda i: T[i - 1]
E = 0.05
lev = {
    # pad: suspenso no gancho, textura na floresta, resolve no fim
    "pad":    [(0, 1), (c(2), 0.6), (c(10), 1.0), (c(12), 0.6), (c(22), 0.6), (c(22) + E, 0), (c(22) + 0.5, 0), (c(22) + 0.6, 0.8), (c(25), 1.0), (T[-1], 0)],
    "surdo":  [(0, 0), (c(2) - E, 0), (c(2), 1), (c(8), 1), (c(8) + E, 0), (c(8) + BEAT, 0), (c(8) + BEAT + E, 1), (c(10) - E, 1), (c(10), 0), (c(12), 0), (c(15), 1), (c(22) - E, 1), (c(22), 0), (c(23) - E, 0), (c(23), 1), (c(24) + 2.5, 1), (c(25), 0)],
    "shaker": [(0, 0), (c(5) - E, 0), (c(5), 1), (c(8), 1), (c(8) + E, 0), (c(9) - E, 0), (c(9), 1), (c(10) - E, 1), (c(10), 0), (c(12), 0), (c(14), 0.8), (c(15), 1), (c(22) - E, 1), (c(22), 0), (c(23) - E, 0), (c(23), 1), (c(24) + 1, 0.6), (c(24) + 2.5, 0)],
    "tamb":   [(0, 0), (c(5) - E, 0), (c(5), 1), (c(8), 1), (c(8) + E, 0), (c(10), 0), (c(13), 0), (c(14), 0.7), (c(15), 1), (c(22) - E, 1), (c(22), 0), (c(23) - E, 0), (c(23), 1), (c(24), 0.5), (c(24) + 1.5, 0)],
    "cav":    [(0, 0), (c(2) - E, 0), (c(2), 1), (c(8), 1), (c(8) + E, 0), (c(9) - E, 0), (c(9), 1.2), (c(10), 0.5), (c(12), 0.5), (c(22) - E, 1), (c(22), 0), (c(23) - E, 0), (c(23), 1.2), (c(24) + 2.5, 0.8), (c(25), 0)],
    "agogo":  [(0, 0), (c(15) - E, 0), (c(15), 0.8), (c(19), 1.2), (c(22) - E, 1.2), (c(22), 0), (c(23) - E, 0), (c(23), 1), (c(24), 0)],
}
mixL = np.zeros(N)
mixR = np.zeros(N)
pan = {"pad": 0.5, "surdo": 0.5, "shaker": 0.7, "tamb": 0.3, "cav": 0.4, "agogo": 0.65}
for k, sig in layers.items():
    s = sig * env(lev[k])
    mixL += s * (1 - pan[k]) * 2 * 0.5
    mixR += s * pan[k] * 2 * 0.5

# Acorde final que soa ate a cartela
n = int(4.5 * SR)
t = np.arange(n) / SR
fin = sum(pluck(midi(m), 4.5) for m in [60, 64, 67, 72, 76]) * 0.25 + sum(np.sin(2 * np.pi * midi(m) * t) for m in [48, 55, 64]) * 0.05 * env_exp(n, 1.8)
add(mixL, c(24) + 2.6, fin)
add(mixR, c(24) + 2.6, fin)

# Efeitos simples criados aqui
def chime(freqs, step=0.07, dur=0.6):
    out = np.zeros(int((dur + step * len(freqs)) * SR))
    for i, f in enumerate(freqs):
        n = int(dur * SR)
        tt = np.arange(n) / SR
        add(out, i * step, (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * 2 * f * tt)) * env_exp(n, 0.2))
    return out * 0.25

for tt, sig in [(c(2) + 0.6, chime([midi(84), midi(88), midi(91)])),  # selo de regiao
                (c(4) + 0.4, chime([midi(72), midi(76), midi(79), midi(84)], 0.06)),  # missao aceita
                (c(17) + 0.4, chime([midi(79), midi(84)])),  # combo garantido
                (c(23) + 0.3, chime([midi(72), midi(76), midi(79), midi(84), midi(88)], 0.08, 0.9))]:
    add(mixL, tt, sig)
    add(mixR, tt, sig)
# bipes do cronometro na cena 021, acelerando
k = 0.0
step = 0.45
while k < (c(22) - c(21)) - 0.05:
    n = int(0.06 * SR)
    b = np.sin(2 * np.pi * 1200 * np.arange(n) / SR) * np.minimum(1, (n - np.arange(n)) / 200) * 0.12
    add(mixL, c(21) + k, b)
    add(mixR, c(21) + k, b)
    k += step
    step = max(0.15, step * 0.85)
# silencio total de meio segundo no inicio da 022
i0, i1 = int(c(22) * SR), int((c(22) + 0.5) * SR)
mixL[i0:i1] = 0
mixR[i0:i1] = 0

st = np.stack([mixL, mixR], 1)
st = st / (np.abs(st).max() + 1e-9) * 0.7
with wave.open(sys.argv[1], "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((st * 32767).astype(np.int16).tobytes())
print("trilha ok", DUR)
