"""Backsound ceria ala video edukasi animasi (bebas hak cipta, disintesis dari nol).

Karakter mengikuti referensi: 112 BPM, C mayor, akor C | Am | F | F-D7,
aksen ritme memantul "1 . . . . . 2& . 3 . . . 4 . 4& .", ukulele petik,
marimba + glockenspiel, bass petik tipis, kick/clap/shaker lembut.
Melodi orisinal. Diracik agar tetap di bawah suara narator.

  bar 0-1   intro: ukulele saja
  bar 2-9   A: + bass, kick, shaker
  bar 10-17 B: + melodi marimba
  bar 18-25 A': + glockenspiel balasan
  bar 26-29 jeda: ukulele pelan + bass
  bar 30-37 final: penuh
  bar 38    penutup
Output: public/backsound_ceria.wav (~84 detik)
"""
import os
import wave

import numpy as np
from scipy.signal import butter, fftconvolve, sosfilt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SR = 44100
BPM = 112
BEAT = 60 / BPM
BAR = BEAT * 4
S16 = BEAT / 4
NBARS = 39
TOTAL = NBARS * BAR + 2.0
N = int(TOTAL * SR)
rng = np.random.default_rng(7)


def tt(d):
    return np.arange(int(d * SR)) / SR


def lp(x, f):
    return sosfilt(butter(2, f, btype="low", fs=SR, output="sos"), x)


def hp(x, f):
    return sosfilt(butter(2, f, btype="high", fs=SR, output="sos"), x)


def place(tr, sig, t, g=1.0):
    i = int(t * SR)
    if i < 0 or i >= N:
        return
    j = min(N, i + len(sig))
    tr[i:j] += sig[: j - i] * g


def midi(m):
    return 440.0 * 2 ** ((m - 69) / 12)


# --------------------------------------------------------------- instrumen
def pluck(m, dur=1.2, bright=0.5, decay=0.996):
    """Karplus-Strong: senar nilon (ukulele)."""
    f = midi(m)
    p = int(SR / f)
    n = int(dur * SR)
    buf = rng.uniform(-1, 1, p)
    buf = lp(buf, 1500 + 5000 * bright)
    out = np.zeros(n)
    for i in range(n):
        v = buf[i % p]
        out[i] = v
        buf[i % p] = decay * 0.5 * (v + buf[(i + 1) % p])
    out *= np.minimum(1, (n - np.arange(n)) / (0.03 * SR))
    return out / (np.abs(out).max() + 1e-9)


_pluck_cache = {}


def uke(m, dur, bright):
    k = (m, round(dur, 2), round(bright, 1))
    if k not in _pluck_cache:
        _pluck_cache[k] = pluck(m, dur, bright)
    return _pluck_cache[k]


def marimba(m, dur=0.6):
    f = midi(m)
    t = tt(dur)
    s = np.sin(2 * np.pi * f * t) * np.exp(-t * 7)
    s += 0.35 * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t * 28)
    s += 0.12 * np.sin(2 * np.pi * f * 10 * t) * np.exp(-t * 60)
    s *= np.minimum(1, t / 0.002)
    return s


def glock(m, dur=1.2):
    f = midi(m)
    t = tt(dur)
    s = np.sin(2 * np.pi * f * t) * np.exp(-t * 3.5)
    s += 0.3 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 9)
    s += 0.15 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t * 18)
    s *= np.minimum(1, t / 0.001)
    return s


def bass(m, dur=0.45):
    f = midi(m)
    t = tt(dur)
    s = np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * 2 * f * t)
    s *= np.exp(-t * 6) * np.minimum(1, t / 0.004)
    s *= np.minimum(1, (len(t) - np.arange(len(t))) / (0.02 * SR))
    return s


def kick():
    t = tt(0.3)
    f = 50 + 90 * np.exp(-t * 35)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 14)


def clap():
    t = tt(0.25)
    nz = hp(rng.uniform(-1, 1, len(t)), 1200)
    env = np.zeros(len(t))
    for d in (0, 0.011, 0.022):
        env += (t >= d) * np.exp(-np.maximum(t - d, 0) * 45)
    return lp(nz * env, 7000) * 0.6


def shaker():
    t = tt(0.07)
    return hp(rng.uniform(-1, 1, len(t)), 6000) * np.exp(-t * 60) * np.minimum(1, t / 0.008)


def snap():
    t = tt(0.08)
    s = hp(rng.uniform(-1, 1, len(t)), 2500) * np.exp(-t * 80)
    return s + 0.4 * np.sin(2 * np.pi * 1800 * t) * np.exp(-t * 90)


# --------------------------------------------------------------- harmoni
# ukulele reentrant G4 C4 E4 A4 voicing
VOICE = {
    "C": [67, 60, 64, 72],
    "Am": [69, 60, 64, 69],
    "F": [69, 65, 69, 72],
    "D7": [69, 66, 72, 74],
    "G": [67, 62, 71, 74],
}
ROOTS = {"C": 36, "Am": 45, "F": 41, "D7": 38, "G": 43}
# tiap bar: daftar (16th mulai, akor)
PROG = [[(0, "C")], [(0, "Am")], [(0, "F")], [(0, "F"), (8, "D7")]]


def chord_at(bar, s16):
    ch = None
    for st, c in PROG[bar % 4]:
        if s16 >= st:
            ch = c
    return ch


# pola strum: (16th, arah, kekuatan)  — aksen 0, 6, 8 seperti referensi
STRUM = [(0, "d", 1.0), (4, "u", 0.45), (6, "u", 0.85), (8, "d", 0.9),
         (10, "u", 0.4), (12, "d", 0.6), (14, "u", 0.65)]
STRUM_SOFT = [(0, "d", 0.8), (6, "u", 0.6), (8, "d", 0.7)]

# melodi orisinal (marimba): per 4 bar, (16th absolut dalam 64, midi, durasi16)
MEL_A = [(0, 76, 2), (2, 79, 2), (6, 79, 2), (8, 81, 2), (10, 79, 2), (12, 76, 4),
         (16, 72, 2), (18, 76, 2), (22, 76, 2), (24, 77, 2), (26, 76, 2), (28, 72, 4),
         (32, 69, 2), (34, 72, 2), (38, 77, 2), (40, 81, 4), (44, 79, 2), (46, 77, 2),
         (48, 76, 2), (50, 74, 2), (54, 72, 2), (56, 74, 4), (60, 78, 4)]
MEL_B = [(0, 79, 2), (2, 76, 2), (6, 72, 2), (8, 76, 2), (10, 79, 2), (12, 84, 4),
         (16, 81, 2), (18, 79, 2), (22, 76, 2), (24, 81, 2), (26, 79, 2), (28, 76, 4),
         (32, 77, 2), (34, 81, 2), (38, 84, 2), (40, 81, 2), (42, 77, 2), (44, 74, 4),
         (48, 72, 2), (50, 76, 2), (54, 74, 2), (56, 78, 2), (58, 81, 2), (60, 79, 4)]
# glockenspiel balasan (sahut-sahutan di sela melodi)
GLOCK = [(12, 84), (14, 88), (28, 84), (30, 79), (44, 89), (46, 84), (60, 86), (62, 90)]


def section(bar):
    if bar < 2:
        return "intro"
    if bar < 10:
        return "A"
    if bar < 18:
        return "B"
    if bar < 26:
        return "A2"
    if bar < 30:
        return "break"
    if bar < 38:
        return "final"
    return "end"


def build():
    tr = {k: np.zeros(N) for k in ["uke", "mel", "glock", "bass", "kick", "clap", "shk", "snap"]}
    K, CL, SH, SN = kick(), clap(), shaker(), snap()
    for bar in range(NBARS):
        sec = section(bar)
        b0 = bar * BAR
        if sec == "end":
            for k, m in enumerate(VOICE["C"]):
                place(tr["uke"], uke(m, 2.5, 0.5), b0 + k * 0.025, 0.9)
            place(tr["bass"], bass(36, 1.6), b0, 1.0)
            place(tr["glock"], glock(84, 2.0), b0, 0.7)
            place(tr["kick"], K, b0, 0.9)
            continue

        # ukulele
        pat = STRUM_SOFT if sec in ("intro", "break") else STRUM
        for s16, d, g in pat:
            ch = chord_at(bar, s16)
            notes = VOICE[ch] if d == "d" else VOICE[ch][::-1]
            for k, m in enumerate(notes):
                jitter = rng.normal(0, 0.002)
                place(tr["uke"], uke(m, 0.9, 0.35 + 0.4 * g), b0 + s16 * S16 + k * 0.012 + jitter,
                      g * (0.85 if d == "d" else 0.7))

        # bass petik pada 0, 6, 8 (+14 menuju bar berikut)
        if sec != "intro":
            for s16, oct_, g in [(0, 0, 1.0), (6, 0, 0.7), (8, 0, 0.9), (14, 12, 0.5)]:
                ch = chord_at(bar, s16)
                gg = g * (0.7 if sec == "break" else 1.0)
                place(tr["bass"], bass(ROOTS[ch] + oct_), b0 + s16 * S16, gg)

        # drum
        if sec in ("A", "B", "A2", "final"):
            for s16 in (0, 8):
                place(tr["kick"], K, b0 + s16 * S16, 1.0)
            place(tr["kick"], K, b0 + 6 * S16, 0.5)
            for s16 in (4, 12):
                place(tr["clap"], CL, b0 + s16 * S16, 0.8 if sec != "A" else 0.55)
            for s16 in range(0, 16, 2):
                place(tr["shk"], SH, b0 + s16 * S16 + rng.normal(0, 0.003), 0.55 if s16 % 4 else 0.35)
        if sec == "break":
            for s16 in (4, 12):
                place(tr["snap"], SN, b0 + s16 * S16, 0.6)

        # melodi
        if sec in ("B", "final"):
            mel = MEL_A if (bar // 4) % 2 == 0 else MEL_B
            q = bar % 4
            for s, m, d in mel:
                if q * 16 <= s < (q + 1) * 16:
                    place(tr["mel"], marimba(m, d * S16 + 0.4), b0 + (s - q * 16) * S16, 0.75)
                    if sec == "final":
                        place(tr["mel"], marimba(m - 12, d * S16 + 0.4), b0 + (s - q * 16) * S16, 0.35)
        if sec in ("A2", "final"):
            q = bar % 4
            for s, m in GLOCK:
                if q * 16 <= s < (q + 1) * 16:
                    place(tr["glock"], glock(m), b0 + (s - q * 16) * S16, 0.45)
        # transisi: glissando glock di bar terakhir tiap section
        if bar in (9, 17, 25, 29):
            for k, m in enumerate([72, 74, 76, 79, 81, 84, 86, 88]):
                place(tr["glock"], glock(m, 0.6), b0 + 3 * BEAT + k * S16 / 2, 0.3)
    return tr


def reverb(x, sec=1.4, mix=0.18):
    t = tt(sec)
    ir = rng.normal(0, 1, len(t)) * np.exp(-t * 4.5)
    ir = lp(ir, 6000)
    w = fftconvolve(x, ir)[: len(x)]
    w /= np.abs(w).max() + 1e-9
    return x + mix * w * np.abs(x).max()


def main():
    tr = build()
    gains = {"uke": 0.30, "mel": 0.32, "glock": 0.16, "bass": 0.42, "kick": 0.50,
             "clap": 0.20, "shk": 0.08, "snap": 0.18}
    pans = {"uke": -0.25, "mel": 0.2, "glock": 0.35, "bass": 0, "kick": 0, "clap": 0.05,
            "shk": 0.4, "snap": -0.1}
    L = np.zeros(N)
    R = np.zeros(N)
    for k, x in tr.items():
        if k in ("uke", "mel", "glock", "clap", "snap"):
            x = reverb(x, mix=0.25 if k in ("glock", "mel") else 0.15)
        if k == "uke":
            x = hp(x, 180)
        x = x * gains[k]
        p = pans[k]
        L += x * np.sqrt((1 - p) / 2) * np.sqrt(2)
        R += x * np.sqrt((1 + p) / 2) * np.sqrt(2)
    st = np.stack([L, R], 1)
    # soft-clip + normalisasi -1 dBFS, fade out akhir
    st = np.tanh(st * 1.2) / np.tanh(1.2)
    fade = np.ones(N)
    fl = int(1.5 * SR)
    fade[-fl:] = np.linspace(1, 0, fl)
    st *= fade[:, None]
    st /= np.abs(st).max() / 10 ** (-1 / 20)
    out = os.path.join(ROOT, "public", "backsound_ceria.wav")
    with wave.open(out, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((st * 32767).astype("<i2").tobytes())
    print("tulis", out, f"{TOTAL:.1f}s")


if __name__ == "__main__":
    main()
