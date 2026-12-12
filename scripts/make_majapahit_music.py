"""Musik gamelan sintetis (bebas hak cipta, dibuat dari nol) untuk MajapahitCinematic.

16 detik, disinkron dengan potongan shot:
  0.0  - 4.5  shot 1 : gong pembuka, saron tangga nada pelog pelan, angin
  4.5  - 9.5  shot 2 : kempul, bonang lembut + suling
  9.5  - 14.5 shot 3 : kempul, nada rendah tegang + kendang
  14.5 - 16.0 judul  : gong ageng besar, memudar
Output: public/majapahit_music.wav (hanya butuh numpy)
"""
import os
import wave

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SR = 44100
TOTAL = 16.0
N = int(TOTAL * SR)
rng = np.random.default_rng(7)
L = np.zeros(N)
R = np.zeros(N)

# tangga nada pelog (perkiraan, cent dari D)
BASE = 293.66
PELOG = [0, 120, 270, 540, 670, 785, 950]


def pel(deg, octv=0):
    o, d = divmod(deg, 7)
    return BASE * 2 ** (octv + o) * 2 ** (PELOG[d] / 1200)


def tt(d):
    return np.arange(int(d * SR)) / SR


def add(sig, start, gain=1.0, pan=0.0):
    i = int(start * SR)
    if i >= N:
        return
    sig = sig[: N - i]
    L[i : i + len(sig)] += sig * gain * (1 - pan) / 2 ** 0.5 * 1.4
    R[i : i + len(sig)] += sig * gain * (1 + pan) / 2 ** 0.5 * 1.4


def lowpass(x, k):
    """moving average sederhana sebagai lowpass."""
    return np.convolve(x, np.ones(k) / k, mode="same")


def metal(f, dur, decay, partials=((1, 1.0), (2.76, 0.45), (5.4, 0.2), (8.93, 0.08)), beat=1.8):
    """Bilah logam gamelan: parsial tidak harmonis + 'ombak' (detune berpasangan)."""
    t = tt(dur)
    s = np.zeros_like(t)
    for ratio, amp in partials:
        d = decay / (ratio ** 0.6)
        env = np.exp(-t / d)
        s += amp * env * (np.sin(2 * np.pi * f * ratio * t) + np.sin(2 * np.pi * (f * ratio + beat) * t)) * 0.5
    atk = np.minimum(1, t / 0.004)
    click = rng.standard_normal(len(t)) * np.exp(-t / 0.006) * 0.15
    return (s * atk + click) * 0.6


def gong(f, dur, gain=1.0):
    t = tt(dur)
    env = np.exp(-t / (dur * 0.35)) * np.minimum(1, t / 0.03)
    s = (np.sin(2 * np.pi * f * t) + 0.8 * np.sin(2 * np.pi * (f + 1.3) * t)) * env
    s += 0.35 * np.sin(2 * np.pi * f * 2.02 * t) * np.exp(-t / (dur * 0.2))
    s += 0.15 * np.sin(2 * np.pi * f * 3.1 * t) * np.exp(-t / (dur * 0.1))
    # 'hum' khas gong: amplitudo berdenyut
    s *= 1 + 0.25 * np.sin(2 * np.pi * 2.2 * t)
    return s * gain


def kendang_dhung(dur=0.5):
    t = tt(dur)
    f = 140 * np.exp(-t * 6) + 75
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.exp(-t / 0.16) + rng.standard_normal(len(t)) * np.exp(-t / 0.01) * 0.3


def kendang_tak(dur=0.15):
    t = tt(dur)
    n = rng.standard_normal(len(t))
    n = n - lowpass(n, 6)  # buang frekuensi rendah -> 'tak'
    return n * np.exp(-t / 0.025) * 0.8 + np.sin(2 * np.pi * 420 * t) * np.exp(-t / 0.03) * 0.4


def suling(f, dur):
    t = tt(dur)
    vib = 1 + 0.006 * np.sin(2 * np.pi * 5.2 * t) * np.minimum(1, t / 0.4)
    ph = 2 * np.pi * np.cumsum(f * vib) / SR
    env = np.minimum(1, t / 0.12) * np.minimum(1, (dur - t) / 0.25)
    breath = lowpass(rng.standard_normal(len(t)), 4) * 0.08
    return (np.sin(ph) + 0.12 * np.sin(2 * ph) + breath) * env * 0.5


# --- ambience: angin lembut sepanjang lagu ---
wind = lowpass(lowpass(rng.standard_normal(N), 60), 60)
wind *= (0.6 + 0.4 * np.sin(2 * np.pi * np.arange(N) / SR / 5.0)) / (np.abs(wind).max() + 1e-9)
add(wind, 0, 0.08)

# --- drone bonang rendah (nada D) sepanjang shot 1-2 ---
t = tt(9.5)
drone = (np.sin(2 * np.pi * BASE / 2 * t) + 0.5 * np.sin(2 * np.pi * (BASE / 2 + 0.7) * t)) * np.minimum(1, t / 1.5) * np.minimum(1, (9.5 - t) / 1.0)
add(drone, 0, 0.07)

# --- SHOT 1: gong pembuka + saron ---
add(gong(68, 6.0), 0.0, 0.3)
saron1 = [(0.6, 0), (1.2, 2), (1.8, 3), (2.4, 4), (3.0, 3), (3.3, 2), (3.6, 4), (4.0, 5)]
for st, d in saron1:
    add(metal(pel(d, 1), 1.6, 0.7), st, 0.32, pan=0.25)
    add(metal(pel(d, 2), 0.8, 0.3), st + 0.2, 0.08, pan=-0.3)  # peking pantul

# --- SHOT 2: kempul + bonang + suling ---
add(gong(98, 4.0), 4.5, 0.25)
bonang = [(4.6, 4), (5.0, 2), (5.4, 4), (5.8, 5), (6.6, 4), (7.0, 3), (7.4, 2), (8.2, 0), (8.6, 2), (9.0, 3)]
for st, d in bonang:
    add(metal(pel(d, 1), 1.4, 0.5, partials=((1, 1), (3.0, 0.25), (4.9, 0.1)), beat=2.4), st, 0.22, pan=-0.35)
for st, d, dur in [(4.9, 4, 1.4), (6.3, 5, 0.9), (7.2, 3, 1.1), (8.3, 2, 1.2)]:
    add(suling(pel(d, 2), dur), st, 0.16, pan=0.2)

# --- SHOT 3: tegang, nada rendah + kendang ---
add(gong(88, 4.0), 9.5, 0.28)
t = tt(5.0)
tense = (np.sin(2 * np.pi * pel(1, -1) * t) + np.sin(2 * np.pi * (pel(1, -1) + 1.1) * t)) * np.minimum(1, t / 1.2) * np.minimum(1, (5.0 - t) / 0.4)
add(tense, 9.5, 0.09)
kend = [(9.9, "d"), (10.5, "t"), (10.8, "t"), (11.3, "d"), (11.9, "t"), (12.3, "d"), (12.6, "t"), (12.9, "t"), (13.3, "d"), (13.7, "t"), (13.85, "t"), (14.0, "d")]
for st, k in kend:
    add(kendang_dhung() if k == "d" else kendang_tak(), st, 0.5 if k == "d" else 0.3, pan=0.1)
for st, d in [(10.2, 1), (11.0, 0), (11.8, 1), (12.6, 3), (13.4, 1)]:
    add(metal(pel(d, 0), 1.8, 0.9), st, 0.28, pan=-0.2)
# lirikan mata (frame ~330 & ~390) -> denting kecil
for st in (285 + 45, 285 + 105):
    add(metal(pel(6, 2), 0.6, 0.15), st / 30, 0.12, pan=0.5)

# --- PENUTUP: gong ageng ---
add(gong(55, 3.5, 1.0), 14.5, 0.45)
add(metal(pel(0, 1), 2.0, 1.0), 14.5, 0.3)
add(metal(pel(4, 1), 2.0, 1.0), 14.5, 0.2, pan=0.3)

# --- reverb ruang pendopo (IR noise eksponensial, konvolusi FFT) ---
ir_t = tt(1.8)
ir = rng.standard_normal(len(ir_t)) * np.exp(-ir_t / 0.45)
ir = lowpass(ir, 8)
ir /= np.abs(ir).sum() / 6


def conv(x, h):
    n = len(x) + len(h) - 1
    m = 1 << (n - 1).bit_length()
    return np.fft.irfft(np.fft.rfft(x, m) * np.fft.rfft(h, m), m)[: len(x)]


Lw, Rw = conv(L, ir), conv(R, np.roll(ir, 37))
L, R = L * 0.75 + Lw * 0.35, R * 0.75 + Rw * 0.35

# fade in/out + normalisasi + soft clip
env = np.ones(N)
fi, fo = int(0.05 * SR), int(1.0 * SR)
env[:fi] = np.linspace(0, 1, fi)
env[-fo:] = np.linspace(1, 0, fo)
L, R = L * env, R * env
peak = max(np.abs(L).max(), np.abs(R).max())
L, R = np.tanh(L / peak * 1.1) * 0.9, np.tanh(R / peak * 1.1) * 0.9

out = os.path.join(ROOT, "public", "majapahit_music.wav")
data = (np.stack([L, R], axis=1) * 32767).astype("<i2")
with wave.open(out, "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(data.tobytes())
print("ok", out, f"{TOTAL}s")
