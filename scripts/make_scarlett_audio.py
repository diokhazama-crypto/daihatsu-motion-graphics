"""Audio video penuh KartunScarlett: VO + musik (disintesis, bebas hak cipta) + efek suara.

Musik otomatis mengecil (ducking) saat VO bicara. Efek suara dibaca dari src/kartun/scarlett.json,
jadi ikut pindah kalau storyboard diubah.

Pakai:  python3 scripts/make_scarlett_audio.py <file VO .wav/.mp3>
Output: public/scarlett_audio.wav
"""
import json
import os
import subprocess
import sys
import wave

import numpy as np
from scipy.signal import butter, sosfilt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SR = 44100
BPM = 120
BEAT = 60 / BPM
data = json.load(open(os.path.join(ROOT, "src", "kartun", "scarlett.json")))
TOTAL = data["durasi"] + 0.3
N = int(TOTAL * SR)
rng = np.random.default_rng(7)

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



L = np.zeros(N)
R = np.zeros(N)


def add(sig, t, gain=1.0, pan=0.0, dst=None):
    i = int(t * SR)
    if i >= N or t < 0:
        return
    sig = sig[: N - i]
    a, b = dst if dst else (L, R)
    a[i : i + len(sig)] += sig * gain * (1 - max(0, pan))
    b[i : i + len(sig)] += sig * gain * (1 + min(0, pan))


# ---------- musik (ke buffer terpisah supaya bisa di-duck) ----------
ML = np.zeros(N)
MR = np.zeros(N)
_add = add
def add(sig, t, gain=1.0, pan=0.0):  # noqa: F811  musik masuk ke ML/MR
    _add(sig, t, gain, pan, (ML, MR))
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


add = _add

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



# ---------- VO ----------
vo = np.frombuffer(
    subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout,
    np.int16,
).astype(np.float64) / 32768
vo = vo[:N]
vo = vo / (np.abs(vo).max() + 1e-9) * 0.95

# ducking: musik turun ke 35% saat VO bicara
env = np.convolve(np.abs(vo), np.ones(2205) / 2205, mode="same")
speak = (env > 0.02).astype(float)
speak = np.convolve(speak, np.ones(8820) / 8820, mode="same")  # transisi halus 0,2 dtk
duck = np.ones(N)
duck[: len(speak)] = 1 - 0.65 * np.clip(speak * 1.5, 0, 1)
ML *= duck
MR *= duck
m = max(np.abs(ML).max(), np.abs(MR).max())
ML, MR = ML / m * 0.28, MR / m * 0.28

# ---------- efek suara dari storyboard ----------
prev = None
for s in data["shots"]:
    t = s["t"]
    if prev and prev != s["type"]:
        add(whoosh(), t - 0.2, 0.12)
    prev = s["type"]
    if s["type"] in ("panggung", "jenis"):
        add(chime(), t + 0.1, 0.14)
    for p in s.get("pulses", []):
        add(pop(), p, 0.2)
    for b in s.get("bubbles", []):
        add(pop(), b[0], 0.22)
    if "bubble" in s:
        add(pop(), s["bubble"][0], 0.22)
    if "salah" in s:
        add(boing(), s["salah"][0], 0.3)
    if "trail" in s:
        add(chime(), s["trail"] + 0.1, 0.08)
    if "hearts" in s:
        for k in range(4):
            add(bloop(), s["hearts"] + k * 0.4, 0.09, pan=0.3)
    for sp in s.get("spray", []):
        add(lp(hp(rng.standard_normal(int(0.25 * SR)), 3000), 9000) * np.exp(-np.arange(int(0.25 * SR)) / SR * 14), sp, 0.18)
    if "lotion" in s:
        add(pop(), s["lotion"], 0.2)
        add(chime(), s["lotion"] + 0.2, 0.1)

sfxpeak = max(np.abs(L).max(), np.abs(R).max(), 1e-9)
L, R = L / sfxpeak * 0.35, R / sfxpeak * 0.35

outL = ML + L
outR = MR + R
outL[: len(vo)] += vo * 0.9
outR[: len(vo)] += vo * 0.9

fade = int(0.5 * SR)
for ch in (outL, outR):
    ch[-fade:] *= np.linspace(1, 0, fade)
peak = max(np.abs(outL).max(), np.abs(outR).max())
if peak > 0.98:
    outL, outR = outL / peak * 0.98, outR / peak * 0.98

out = os.path.join(ROOT, "public", "scarlett_audio.wav")
pcm = (np.stack([outL, outR], axis=1) * 32767).astype(np.int16)
with wave.open(out, "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm.tobytes())
print("ok ->", out, f"{TOTAL:.1f} dtk")
