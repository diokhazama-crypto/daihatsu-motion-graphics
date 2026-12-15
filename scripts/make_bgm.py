"""Musik latar ORIGINAL (tanpa sampel / lagu orang lain), dibuat dengan sintesis suara.

  python3 scripts/make_bgm.py [durasi_detik=60.02]   ->  public/bgm.wav

Suasana pedesaan yang lembut: flute (melodi) + petikan gitar/harpa + pad halus + bass pelan, ada gema ringan.
Kunci G mayor, 84 BPM, progresi G - Em - C - D. Flute masuk langsung di detik pertama.
"""
import sys, wave
from pathlib import Path
import numpy as np

SR = 48000
DUR = float(sys.argv[1]) if len(sys.argv) > 1 else 60.02
BPM = 84
BEAT = 60 / BPM
BAR = BEAT * 4
N = int(SR * DUR)
rng = np.random.default_rng(11)
mf = lambda m: 440.0 * 2 ** ((m - 69) / 12)

L = np.zeros(N)
R = np.zeros(N)


def put(buf, sig, t0, pan=0.0):
    i = int(t0 * SR)
    if i >= N:
        return
    n = min(len(sig), N - i)
    gl, gr = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
    L[i:i + n] += sig[:n] * gl
    R[i:i + n] += sig[:n] * gr


def adsr(n, a, r, sus=1.0):
    e = np.ones(n) * sus
    na, nr = min(n, int(a * SR)), min(n, int(r * SR))
    if na: e[:na] = np.linspace(0, sus, na)
    if nr: e[-nr:] *= np.linspace(1, 0, nr)
    return e


def flute(m, dur):
    n = int((dur + 0.2) * SR)
    t = np.arange(n) / SR
    f = mf(m)
    vib = np.minimum(1, t / 0.35) * 0.006 * np.sin(2 * np.pi * 5.2 * t + rng.uniform(0, 6))
    ph = 2 * np.pi * np.cumsum(f * (1 + vib)) / SR
    tone = np.sin(ph) + 0.28 * np.sin(2 * ph) + 0.08 * np.sin(3 * ph)
    breath = rng.standard_normal(n)
    breath = np.convolve(breath, np.ones(48) / 48, "same")  # low-pass: desis napas halus, bukan hiss tinggi
    breath = breath / (np.abs(breath).max() + 1e-9)
    tone = tone + 0.10 * breath * (0.6 + 0.4 * np.minimum(1, t / 0.1))
    return tone * adsr(n, 0.07, 0.25) * 0.5


def pluck(m, dur=1.8):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = mf(m)
    s = np.zeros(n)
    for k in range(1, 9):
        s += np.sin(2 * np.pi * f * k * t * (1 + 0.0004 * k * k)) * np.exp(-t * (2.2 + 1.8 * k)) / k
    s *= np.minimum(1, t / 0.004)
    return s * 0.55


def pad(ms, dur):
    n = int(dur * SR)
    t = np.arange(n) / SR
    s = np.zeros(n)
    for m in ms:
        for d in (-0.0035, 0.0035):
            s += np.sin(2 * np.pi * mf(m) * (1 + d) * t + rng.uniform(0, 6))
    return s * adsr(n, 1.1, 1.4) * 0.05


def bass(m, dur):
    n = int(dur * SR)
    t = np.arange(n) / SR
    s = np.sin(2 * np.pi * mf(m) * t) + 0.25 * np.sin(4 * np.pi * mf(m) * t)
    return s * adsr(n, 0.02, 0.5) * 0.22


# ---- harmoni (per bar): G, Em, C, D
CH = [
    dict(arp=[55, 59, 62, 67], pad=[55, 59, 62], bass=43),
    dict(arp=[52, 59, 64, 67], pad=[52, 59, 64], bass=40),
    dict(arp=[55, 60, 64, 67], pad=[55, 60, 64], bass=48),
    dict(arp=[57, 62, 66, 69], pad=[57, 62, 66], bass=50),
]
# ---- melodi 8 bar: (awal beat dlm bar, durasi beat, midi); None = istirahat
MEL = [
    [(0, 1.5, 74), (1.5, 0.5, 71), (2, 2, 67)],
    [(0, 1, 76), (1, 1, 74), (2, 2, 71)],
    [(0, 1.5, 76), (1.5, 0.5, 79), (2, 1, 76), (3, 1, 74)],
    [(0, 3, 74), (3, 1, 69)],
    [(0, 1, 71), (1, 1, 74), (2, 2, 79)],
    [(0, 1.5, 76), (1.5, 0.5, 74), (2, 2, 71)],
    [(0, 1, 67), (1, 1, 69), (2, 1, 71), (3, 1, 74)],
    [(0, 2, 69), (2, 2, 74)],
]
bars = int(np.ceil(DUR / BAR)) + 1
for b in range(bars):
    t0 = b * BAR
    c = CH[b % 4]
    # pad + bass
    put(L, pad(c["pad"], BAR + 0.6), t0, 0.0)
    put(L, bass(c["bass"], BEAT * 1.8), t0, 0.0)
    put(L, bass(c["bass"], BEAT * 1.6), t0 + BEAT * 2, 0.0)
    # petikan arpeggio (delapanan)
    order = [0, 2, 3, 2, 1, 2, 3, 2]
    for i, o in enumerate(order):
        vel = 0.9 if i % 4 == 0 else 0.6
        put(L, pluck(c["arp"][o]) * vel * 0.34, t0 + i * BEAT / 2, -0.25 + 0.5 * (i % 2))
    # melodi flute: bar ke-5..8 dari tiap siklus 8 bar; siklus ketiga rehat satu bar (lebih lapang)
    cyc, k = divmod(b, 8)
    if cyc == 2 and k == 3:
        continue
    for st, du, m in MEL[k]:
        put(L, flute(m, du * BEAT) * 0.9, t0 + st * BEAT + (0.35 if b == 0 else 0), 0.1)

# ---- gema ringan (impuls sintetis)
def reverb(x, wet=0.26, sec=1.9):
    n = int(sec * SR)
    ir = rng.standard_normal(n) * np.exp(-np.arange(n) / SR * 2.6)
    ir[0] = 0
    nfft = 1 << int(np.ceil(np.log2(len(x) + n)))
    y = np.fft.irfft(np.fft.rfft(x, nfft) * np.fft.rfft(ir, nfft), nfft)[: len(x)]
    y *= np.sqrt(np.mean(x ** 2) / (np.mean(y ** 2) + 1e-12))
    return x * (1 - wet) + y * wet

mono = L + R * 0  # L berisi seluruh sinyal (pan diterapkan lewat R)
out = np.stack([reverb(L), reverb(R)], axis=1)
# stereo kedua: pakai sinyal yang sama dengan sedikit selisih waktu agar luas
out[:, 1] = 0.82 * out[:, 1] + 0.55 * np.roll(out[:, 0], int(0.011 * SR))
out[:, 0] = 0.82 * out[:, 0] + 0.35 * np.roll(out[:, 1], int(0.017 * SR))

t = np.arange(N) / SR
out *= (np.minimum(1, t / 1.5) * np.minimum(1, (DUR - t) / 2.5))[:, None]
out *= 10 ** (-16 / 20) / np.sqrt(np.mean(out ** 2))  # rata-rata ~ -16 dBFS
pk = np.abs(out).max()
if pk > 0.95:
    out *= 0.95 / pk

path = Path(__file__).resolve().parent.parent / "public" / "bgm.wav"
with wave.open(str(path), "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes())
print("ok", path, f"{DUR}s", f"peak={np.abs(out).max():.2f}")
