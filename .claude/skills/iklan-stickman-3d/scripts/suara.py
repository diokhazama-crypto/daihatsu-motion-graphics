"""Suara film: dialog + efek + musik -> public/sidang.wav (48 kHz stereo).

Dialog: pakai rekaman sendiri bila ada public/voice/01.wav, 02.wav, ... (urut naskah.json, juga .mp3/.m4a);
kalau tidak ada, dibuat suara sementara dengan espeak-ng (Bahasa Indonesia).
Jalankan: python3 suara.py [keluaran.wav]
"""
import glob
import json
import os
import subprocess
import sys
import tempfile
import wave

import numpy as np

SR, DUR = 48000, 30.5
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
rng = np.random.default_rng(7)
N = int(SR * DUR)
voice, sfx, mus = np.zeros(N), np.zeros((N, 2)), np.zeros((N, 2))
tt = lambda d: np.arange(int(SR * d)) / SR


def add(sig, t, g=1.0, pan=0.0):
    i = int(t * SR)
    if i >= N:
        return
    s = sig[:N - i] * g
    sfx[i:i + len(s), 0] += s * min(1, 1 - pan)
    sfx[i:i + len(s), 1] += s * min(1, 1 + pan)


def lp(x, fc):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(X / (1 + (f / fc) ** 4), len(x))


def hp(x, fc):
    return x - lp(x, fc)


noise = lambda d: rng.standard_normal(int(SR * d))
sweep = lambda f0, f1, d: np.sin(2 * np.pi * np.cumsum(f0 * (f1 / f0) ** (tt(d) / d)) / SR)


def slam(big=1.0):
    t = tt(.9)
    return big * (np.sin(2 * np.pi * (42 * t + 9 * (1 - np.exp(-t * 18)))) * np.exp(-t * 5) * .9
                  + lp(noise(.9), 1400) * np.exp(-t * 22) * 1.5 + np.sin(2 * np.pi * 310 * t) * np.exp(-t * 38) * .4)


def whoosh(d=.3, f=1800):
    t = tt(d); return hp(lp(noise(d), f), 300) * np.sin(np.pi * t / d) ** 2 * 1.2


def pop(f=500):
    return sweep(f, f * 2.6, .07) * np.exp(-tt(.07) * 30) * .7


def rumble(d=1.1):
    t = tt(d); s = lp(noise(d), 160) * 5 * np.exp(-t * 2)
    for _ in range(14):
        i = int(rng.uniform(.03, d - .2) * SR); u = tt(.12)
        f = rng.uniform(180, 520)
        s[i:i + len(u)] += (np.sin(2 * np.pi * f * u) + .6 * lp(noise(.12), 2500)) * np.exp(-u * 45) * rng.uniform(.3, .8)
    return s


def squeak():
    a = sweep(900, 2100, .07); b = sweep(2000, 1100, .1)
    x = np.concatenate([a, b]); return np.sign(x) * np.abs(x) ** .6 * np.hanning(len(x)) * .5


def slide(f0, f1, d):
    t = tt(d); f = f0 * (f1 / f0) ** (t / d) * (1 + .012 * np.sin(2 * np.pi * 7 * t))
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.minimum(1, np.minimum(t / .03, (d - t) / .06)) * .35


def bell(f, d=.8):
    t = tt(d); return (np.sin(2 * np.pi * f * t) + .4 * np.sin(2 * np.pi * f * 2.76 * t)) * np.exp(-t * 6) * .3


# ---------- efek, dikunci ke potongan & aksi di sidang.py ----------
add(whoosh(.3, 2500), .02, .9); add(slam(1.2), .3, 1.0)
for c in (1.4, 3.0, 4.5, 5.4, 6.7, 8.0, 8.9, 10.2, 12.2, 13.5, 20.2, 22.2, 24.2, 26.4):
    add(whoosh(.22), c - .1, .35, .3 * (-1) ** int(c * 10))
add(pop(420), 1.75, .7, -.3); add(pop(330), 3.15, .7)
for k in range(5):
    add(whoosh(.12, 3000), 4.5 + .15 * k, .35, .5 * (-1) ** k)
add(rumble(), 5.7, .55, .4); add(rumble(), 6.85, .55, -.4); add(rumble(.9), 8.0, .45)
for k in range(8):
    add(pop(220 + 40 * (k % 2)), 8.02 + .11 * k, .4, .7 - .18 * k)
add(sweep(260, 120, .25) * np.exp(-tt(.25) * 6), 9.0, .4)
add(pop(520), 10.55, .6, -.3)
add(slide(1700, 260, .46), 10.58, .7, .3); add(slam(1.1), 11.05, .9, .2)
for k in range(3):
    add(np.sin(2 * np.pi * (95 + 22 * np.sin(tt(.2) * 60)) * tt(.2)) * np.exp(-tt(.2) * 14), 11.2 + .19 * k, .5 / (k + 1), .2)
add(whoosh(.35), 12.25, .7, .2)
for k in range(10):
    t = 13.6 + .17 * k
    add(whoosh(.35, 2600), t, .22, -.4); add(pop(300 + 45 * k), t + .5, .6, .15)
    add(lp(noise(.12), 500) * np.exp(-tt(.12) * 40), t + .52, 1.2, .15)
add(slide(320, 1500, 1.1), 15.6, .5)
for k in range(26):
    add(pop(380 + 32 * (k % 13)), 15.8 + .045 * k, .4, .7 * (-1) ** k)
for k, f in enumerate((1047, 1319, 1568, 2093)):
    add(bell(f), 16.9 + .09 * k, .6)
add(whoosh(.25), 18.35, .5)
for k in range(3):
    add(squeak(), 18.98 + .285 * k, .8, .3)
for t in (20.55, 20.9, 21.25, 21.6, 21.95):
    add(squeak(), t, .16, .4)
add(pop(520), 22.38, .8); add(bell(2350, .5), 23.0, .7, .3)
t = tt(2.3)
eng = np.sign(np.sin(2 * np.pi * np.cumsum(62 + 40 * np.minimum(1, t / .9) - 30 * np.clip((t - 1.5) / .6, 0, 1)) / SR))
add(lp(eng, 420) * np.minimum(1, t / .1) * np.minimum(1, (2.3 - t) / .4), 24.15, .13, .2)
for t0 in (26.45, 26.65):
    u = tt(.14); add((np.sign(np.sin(2 * np.pi * 415 * u)) + np.sign(np.sin(2 * np.pi * 523 * u))) * .16 * np.hanning(len(u)) ** .4, t0, .55)
for k, f in enumerate((784, 988, 1175, 1568)):
    add(bell(f), 27.0 + .1 * k, .5)

# ---------- musik: pizzicato + ketukan ringan, 120 BPM ----------
B = .5


def pluck(m, d=.4):
    f = 440 * 2 ** ((m - 69) / 12); u = tt(d)
    return sum(np.sin(2 * np.pi * f * h * u) * np.exp(-u * (7 + 4 * h)) / h for h in (1, 2, 3, 4)) * np.minimum(1, u / .003)


def madd(s, t, g, pan=0):
    i = int(t * SR)
    if 0 <= i < N:
        s = s[:N - i] * g
        mus[i:i + len(s), 0] += s * (1 - pan); mus[i:i + len(s), 1] += s * (1 + pan)


MINOR = [(57, 60, 64), (57, 60, 64), (53, 57, 60), (52, 56, 59)]
MAJOR = [(60, 64, 67), (55, 59, 62), (57, 60, 64), (53, 57, 60)]
MEL = [76, 79, 84, 79, 74, 79, 83, 79, 72, 76, 81, 76, 77, 81, 84, 86]
t, k = 1.5, 0
while t < DUR - .9:
    happy = t >= 15.5
    quiet = 9 <= t < 11.05 or 12.2 <= t < 13.5 or 18 <= t < 20
    ch = (MAJOR if happy else MINOR)[(k // 4) % 4]
    if not quiet:
        madd(pluck(ch[0] - 12, .5), t, .5)
        for n in ch:
            madd(pluck(n), t + B / 2, .16, .3)
        if happy:
            madd(pluck(MEL[(2 * k) % 16]), t, .22, -.3); madd(pluck(MEL[(2 * k + 1) % 16]), t + B / 2, .18, -.3)
            u = tt(.25)
            madd(np.sin(2 * np.pi * (50 * u + 5 * (1 - np.exp(-u * 30)))) * np.exp(-u * 14), t, .6)
            if k % 2:
                madd(hp(noise(.12), 1500) * np.exp(-tt(.12) * 32), t, .16)
        madd(hp(noise(.04), 6000) * np.exp(-tt(.04) * 90), t + B / 2, .12, .4)
    elif k % 2 == 0:
        madd(pluck(45, .6), t, .4)
    t += B; k += 1
for n in (48, 60, 64, 67, 72):
    madd(pluck(n, 1.2), DUR - 1.0, .3)


# ---------- dialog ----------
def load(path):
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True)
    x = np.frombuffer(p.stdout, np.float32).astype(float)
    e = np.where(np.abs(x) > .015 * max(1e-6, np.abs(x).max()))[0]
    return x[e[0]:e[-1]] if len(e) else x


VOICES = {"J": (28, 0.86), "A": (50, 1.16), "B": (62, 1.32)}  # (nada espeak, geser nada+forman)
lines = json.load(open(os.path.join(HERE, "naskah.json")))["lines"]
asli = 0
with tempfile.TemporaryDirectory() as td:
    for i, (a, b, who, say, _) in enumerate(lines):
        rec = [f for f in glob.glob(os.path.join(ROOT, f"public/voice/{i + 1:02d}.*"))]
        if rec:
            x = load(rec[0]); asli += 1
        else:
            pit, sh = VOICES[who]
            w, w2 = f"{td}/a.wav", f"{td}/b.wav"
            subprocess.run(["espeak-ng", "-v", "id", "-p", str(pit), "-s", "150", "-a", "180", "-w", w, say], check=True)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", w, "-af", f"aresample={SR},asetrate={int(SR * sh)},aresample={SR}", w2], check=True)
            x = load(w2)
        slot = b - a
        d = len(x) / SR
        if d > slot:  # percepat tanpa mengubah nada
            f = f"{td}/c.wav"
            with wave.open(f, "wb") as o:
                o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR)
                o.writeframes((np.clip(x / np.abs(x).max(), -1, 1) * 32000).astype("<i2").tobytes())
            g = f"{td}/d.wav"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f, "-af", f"atempo={min(2, d / slot):.4f}", g], check=True)
            x = load(g)
        print(f"{i + 1:02d} {who} slot {slot:.2f} suara {d:.2f} {'REKAMAN' if rec else 'sementara'} {say}")
        x = np.tanh(x / np.sqrt(np.mean(x ** 2)) * .28)
        k = int(a * SR)
        x = x[:N - k]
        voice[k:k + len(x)] += x

env = lp(np.abs(voice), 6)
duck = 1 / (1 + 7 * np.clip(env, 0, None))
mix = voice[:, None] * .95 + sfx * .55 * (.45 + .55 * duck)[:, None] + mus * .42 * duck[:, None]
mix = np.tanh(mix * 1.05)
mix *= .89 / np.abs(mix).max()
mix[-int(.35 * SR):] *= np.linspace(1, 0, int(.35 * SR))[:, None]
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "public/sidang.wav")
with wave.open(out, "wb") as o:
    o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR)
    o.writeframes((mix * 32767).astype("<i2").tobytes())
print("simpan", out, "| rekaman asli:", asli, "dari", len(lines))
