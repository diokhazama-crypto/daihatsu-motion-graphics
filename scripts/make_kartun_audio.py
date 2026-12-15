"""Musik + efek suara untuk KartunDemo (disintesis dari nol, bebas hak cipta).

Lagu ceria 120 BPM (1 bar = 2 dtk = 60 frame): marimba, bass, kick lembut, shaker, lonceng.
Efek suara dikunci ke frame yang sama dengan src/kartun/KartunDemo.tsx (T.s1, T.s2, ...).
Output: public/kartun_audio.wav
"""
import os
import wave

import numpy as np
from scipy.signal import butter, sosfilt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SR = 44100
FPS = 30
BPM = 120
BEAT = 60 / BPM
TOTAL_FRAMES = 565
TOTAL = TOTAL_FRAMES / FPS + 0.5
N = int(TOTAL * SR)
rng = np.random.default_rng(7)

# Frame penting (harus sama dengan KartunDemo.tsx)
S1, S2, S3 = 105, 280, 445
SALAH = S2 + 98


def tt(d):
    return np.arange(int(d * SR)) / SR


def lp(x, f):
    return sosfilt(butter(2, f, btype="low", fs=SR, output="sos"), x)


def hp(x, f):
    return sosfilt(butter(2, f, btype="high", fs=SR, output="sos"), x)


def midi(n):
    return 440 * 2 ** ((n - 69) / 12)


L = np.zeros(N)
R = np.zeros(N)


def add(sig, t, gain=1.0, pan=0.0):
    i = int(t * SR)
    if i >= N:
        return
    sig = sig[: N - i]
    L[i : i + len(sig)] += sig * gain * (1 - max(0, pan))
    R[i : i + len(sig)] += sig * gain * (1 + min(0, pan))


def marimba(n, d=0.5):
    t = tt(d)
    f = midi(n)
    env = np.exp(-t * 9)
    return (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t * 30)) * env * np.minimum(1, t * 400)


def bell(n, d=1.2):
    t = tt(d)
    f = midi(n)
    return (np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 4)) * np.exp(-t * 3.5) * np.minimum(1, t * 300)


def bass(n, d):
    t = tt(d)
    f = midi(n)
    s = np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * 2 * f * t)
    return s * np.minimum(1, t * 80) * np.exp(-t * 2.5)


def kick():
    t = tt(0.3)
    f = 120 * np.exp(-t * 18) + 45
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 12)


def shaker():
    t = tt(0.08)
    return hp(rng.standard_normal(len(t)), 6000) * np.exp(-t * 60)


def clap():
    t = tt(0.18)
    n = lp(hp(rng.standard_normal(len(t)), 1200), 5000)
    env = np.exp(-t * 25) + 0.6 * np.exp(-((t - 0.012) ** 2) / 0.00002)
    return n * env


# ---------- musik ----------
# Progresi F - C - Dm - Bb (I V vi IV), satu akor per bar
chords = [(53, [65, 69, 72]), (48, [64, 67, 72]), (50, [62, 65, 69]), (46, [62, 65, 70])]
melody = [  # (beat dalam 4 bar, nada)
    (0, 77), (1, 76), (1.5, 74), (2, 72), (3, 74),
    (4, 76), (5, 74), (5.5, 72), (6, 72), (7, 67),
    (8, 69), (9, 72), (9.5, 74), (10, 77), (11, 76),
    (12, 74), (12.5, 72), (13, 70), (14, 72), (15, 72),
]
bars = int(TOTAL / (BEAT * 4)) + 1
for b in range(bars):
    t0 = b * BEAT * 4
    root, tri = chords[b % 4]
    add(bass(root - 12, BEAT * 1.8), t0, 0.35)
    add(bass(root - 12, BEAT * 1.8), t0 + BEAT * 2, 0.3)
    # arpeggio marimba (8 not per bar)
    for k in range(8):
        n = tri[[0, 1, 2, 1, 0, 2, 1, 2][k]]
        add(marimba(n, 0.4), t0 + k * BEAT / 2, 0.16, pan=0.3 if k % 2 else -0.3)
    if b >= 1:  # beat masuk setelah intro
        for k in range(4):
            add(kick(), t0 + k * BEAT, 0.5 if k % 2 == 0 else 0.3)
            add(shaker(), t0 + k * BEAT + BEAT / 2, 0.12, pan=0.4)
        add(clap(), t0 + BEAT, 0.18)
        add(clap(), t0 + BEAT * 3, 0.18)
    if b >= 1:
        for bt, n in melody:
            if int(bt // 4) == (b - 1) % 4:
                add(bell(n, 0.9), t0 + (bt % 4) * BEAT, 0.13, pan=-0.15)

# hening sebentar pas "SALAH!" biar ada jeda lucu
ts = SALAH / FPS
i0, i1 = int((ts - 0.05) * SR), int((ts + 0.55) * SR)
duck = np.ones(N)
duck[i0:i1] = 0.25
duck = np.convolve(duck, np.ones(800) / 800, mode="same")
L *= duck
R *= duck

# ---------- efek suara ----------
def pop():
    t = tt(0.12)
    f = 380 + 900 * (t / 0.12)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 35)


def chime():
    s = np.zeros(int(1.4 * SR))
    for k, n in enumerate([84, 88, 91, 96]):
        b = bell(n, 1.0)
        i = int(k * 0.06 * SR)
        s[i : i + len(b)] += b
    return s


def bloop():
    t = tt(0.15)
    f = 650 + 500 * np.sin(np.pi * t / 0.15)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 18)


def boing():
    t = tt(0.7)
    f = 170 + 120 * np.exp(-t * 4) * np.sin(2 * np.pi * 9 * t)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 4)
    return s + kick()[: len(s)] if len(kick()) >= len(s) else s


def whoosh(d=0.35):
    t = tt(d)
    n = rng.standard_normal(len(t))
    env = np.sin(np.pi * t / d) ** 2
    return lp(hp(n, 500), 3000) * env


def fr(f):
    return f / FPS


add(chime(), fr(4), 0.35)
add(pop(), fr(8), 0.45)  # judul SEJUTA?!
for f in [S1, S2, S3]:
    add(whoosh(), fr(f - 6), 0.25)
add(pop(), fr(S1 + 74), 0.5)  # Wangi banget!
add(chime(), fr(S1 + 52), 0.2)  # jejak wangi
for k, f in enumerate([82, 94, 106, 118]):
    add(bloop(), fr(S1 + f), 0.22, pan=0.3)
add(pop(), fr(S2 + 6), 0.5)  # Wangi aku, kan?
add(chime(), fr(S2 + 38), 0.18)
b = boing()
add(b, fr(SALAH), 0.55)  # SALAH!
add(pop(), fr(S3 + 14), 0.5)  # Masih wangi, kok!
for f in [18, 30, 42, 54]:
    add(bloop(), fr(S3 + f), 0.2, pan=-0.2)

# fade out & normalisasi
fade = int(0.6 * SR)
for ch in (L, R):
    ch[-fade:] *= np.linspace(1, 0, fade)
peak = max(np.abs(L).max(), np.abs(R).max())
L, R = L / peak * 0.89, R / peak * 0.89

out = os.path.join(ROOT, "public", "kartun_audio.wav")
data = (np.stack([L, R], axis=1) * 32767).astype(np.int16)
with wave.open(out, "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(data.tobytes())
print("ok ->", out, f"{TOTAL:.1f} dtk")
