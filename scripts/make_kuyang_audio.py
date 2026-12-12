"""Audio video Kuyang (56 detik): narasi pengguna + desain suara sintetis.

Input : public/kuyang/narasi.wav (narasi dari pengguna)
Output: public/kuyang/kuyang_mix.wav
Lapisan: jangkrik malam, dengung tegang, kotak musik pengantar tidur, angin di tirai,
langkah kaki berlari, getar ponsel, detak jantung, hentakan kejut, boom judul.
"""
import os
import wave

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "public", "kuyang")
SR = 44100
TOTAL = 56.0
N = int(TOTAL * SR)
rng = np.random.default_rng(7)
T = np.arange(N) / SR
bed = np.zeros(N)
voice = np.zeros(N)


def tt(d):
    return np.arange(int(d * SR)) / SR


def place(buf, sig, start, gain=1.0):
    i = int(start * SR)
    if i >= N:
        return
    sig = sig[: N - i]
    buf[i : i + len(sig)] += sig * gain


def lp(x, k):
    return np.convolve(x, np.ones(k) / k, mode="same")


def curve(points):
    xs, ys = zip(*points)
    return np.interp(T, xs, ys)


def read_resampled(path):
    with wave.open(path) as w:
        sr = w.getframerate()
        ch = w.getnchannels()
        d = np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").astype(float) / 32768
    if ch == 2:
        d = d.reshape(-1, 2).mean(axis=1)
    x = np.arange(int(len(d) * SR / sr)) * sr / SR
    return np.interp(x, np.arange(len(d)), d)


# --- jangkrik ---
cr = np.zeros(N)
for k in range(3):
    f0 = 4300 + k * 450
    rate = 2.6 + k * 0.7
    gate = (np.sin(2 * np.pi * rate * T + k) > 0.55).astype(float)
    trill = (np.sin(2 * np.pi * 34 * T) > 0).astype(float)
    cr += np.sin(2 * np.pi * f0 * T) * lp(gate * trill, 60)
cr *= curve([(0, 0.8), (12.5, 0.8), (13, 0.25), (24.6, 0.25), (24.8, 0), (40.5, 0), (41, 0.15), (45.4, 0.15), (45.5, 0), (53, 0), (56, 0)])
place(bed, cr, 0, 0.035)

# --- dengung tegang ---
drone = np.sin(2 * np.pi * 41 * T) + 0.8 * np.sin(2 * np.pi * 43.3 * T) + 0.3 * np.sin(2 * np.pi * 82.6 * T)
drone *= curve([(0, 0.3), (6.5, 0.3), (7, 0.1), (12.4, 0.1), (13, 0.5), (24.7, 0.9), (30, 0.7), (34.3, 0.4), (40.8, 0.6), (45.4, 1.0), (49.3, 0.7), (51.4, 1.0), (53, 0.6), (56, 0)])
place(bed, drone, 0, 0.22)

# --- klaster tinggi disonan ---
cl = sum(np.sin(2 * np.pi * f * T + np.sin(2 * np.pi * 0.25 * T) * 2) for f in (587.3, 622.3, 659.3, 698.5))
cl *= curve([(0, 0), (16.9, 0), (20.3, 0.4), (24.7, 0.6), (30, 0.2), (40.8, 0.2), (45.4, 0.7), (49, 0.3), (51.5, 0.8), (53, 0), (56, 0)])
place(bed, cl, 0, 0.04)

# --- kotak musik pengantar tidur (ibu menidurkan bayi) ---
notes = [72, 76, 79, 76, 74, 77, 81, 77, 72, 76, 79, 84, 83, 79, 76, 74]
for i, n in enumerate(notes * 2):
    st = 6.7 + i * 0.36
    if st > 13.4:
        break
    f = 440 * 2 ** ((n - 69) / 12)
    if st > 12.6:  # melodi melambat & sumbang saat tangisan terdengar
        f *= 0.94
    t = tt(1.2)
    tone = (np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * f * 2.76 * t)) * np.exp(-t / 0.35)
    place(bed, tone, st, 0.09)

# --- angin & kibasan tirai ---
wind = lp(lp(rng.standard_normal(N), 30), 30)
wind /= np.abs(wind).max()
wind *= (0.6 + 0.4 * np.sin(2 * np.pi * T / 1.7)) * curve([(0, 0.2), (16.8, 0.2), (17.5, 1), (24.6, 1), (30, 0.4), (30.4, 0), (49, 0), (51.4, 0.8), (53, 0), (56, 0)])
place(bed, wind, 0, 0.25)

# --- langkah kaki berlari di lantai kayu ---
def thud(f0=95, dec=0.07):
    t = tt(0.25)
    return np.sin(2 * np.pi * np.cumsum(f0 * np.exp(-t * 10) + 50) / SR) * np.exp(-t / dec) + rng.standard_normal(len(t)) * np.exp(-t / 0.01) * 0.3


st = 30.4
while st < 34.1:
    place(bed, thud(), st, 0.5)
    st += 0.27

# --- getar ponsel ---
for k in range(5):
    st = 34.35 + k * 0.6
    t = tt(0.35)
    buzz = np.sign(np.sin(2 * np.pi * 165 * t)) * 0.5 + np.sin(2 * np.pi * 330 * t) * 0.3
    place(bed, lp(buzz, 6) * np.minimum(1, t / 0.01) * np.minimum(1, (0.35 - t) / 0.02), st, 0.22)

# --- detak jantung ---
def thump():
    t = tt(0.22)
    return np.sin(2 * np.pi * np.cumsum(70 * np.exp(-t * 8) + 40) / SR) * np.exp(-t / 0.06)


for a, b, b0, b1 in [(20.4, 24.7, 70, 90), (30.4, 34.2, 120, 130), (40.9, 45.4, 80, 118)]:
    bt = a
    while bt < b:
        place(bed, thump(), bt, 0.5)
        place(bed, thump(), bt + 0.22, 0.32)
        bt += 60 / np.interp(bt, [a, b], [b0, b1])

# --- hentakan kejut & boom ---
def sting(d=3.0):
    t = tt(d)
    s = sum(np.sin(2 * np.pi * f * t) for f in (311.1, 329.6, 466.2, 493.9, 1244.5)) / 5
    return s * np.exp(-t / 0.9) + rng.standard_normal(len(t)) * np.exp(-t / 0.15) * 0.8


def boom(d=3.0):
    t = tt(d)
    return np.sin(2 * np.pi * np.cumsum(60 * np.exp(-t * 2) + 28) / SR) * np.exp(-t / 0.8)


for st, g in [(24.83, 0.55), (45.5, 0.45), (51.5, 0.6)]:
    place(bed, sting(), st, g)
    place(bed, boom(), st, 0.55)
place(bed, boom(), 53.07, 0.7)

# --- narasi ---
place(voice, read_resampled(os.path.join(D, "narasi.wav")), 0, 1.0)

duck = 1 - 0.5 * np.clip(lp(np.abs(voice), 4410) * 10, 0, 1)
ir_t = tt(1.4)
ir = lp(rng.standard_normal(len(ir_t)) * np.exp(-ir_t / 0.35), 8)
ir /= np.abs(ir).sum() / 5
m = 1 << (N + len(ir)).bit_length()
wet = np.fft.irfft(np.fft.rfft(bed * duck, m) * np.fft.rfft(ir, m), m)[:N]
mix = bed * duck * 0.8 + wet * 0.25 + voice * 1.6
mix *= curve([(0, 0), (0.03, 1), (55.3, 1), (56, 0)])
mix = np.tanh(mix / np.abs(mix).max() * 1.2) * 0.92
with wave.open(os.path.join(D, "kuyang_mix.wav"), "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((np.stack([mix, np.roll(mix, 9)], axis=1) * 32767).astype("<i2").tobytes())
print("ok")
