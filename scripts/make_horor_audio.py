"""Audio video horor 20 detik (MajapahitHoror): desain suara sintetis + narasi.

Narasi dibuat dengan Piper TTS (suara id_ID-news_tts-medium) lalu diolah ffmpeg
(nada diturunkan, gema) ke public/horor/narasi*.wav. Skrip ini menambahkan:
dengung rendah, angin, gagak, detak jantung, denting manik, desis lampu,
lampu padam, hentakan jumpscare, dan bisikan "bersambung".
Output: public/horor/horor_mix.wav
"""
import os
import wave

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
H = os.path.join(ROOT, "public", "horor")
SR = 44100
TOTAL = 20.0
N = int(TOTAL * SR)
rng = np.random.default_rng(13)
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


def read(name):
    with wave.open(os.path.join(H, name)) as w:
        d = np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").astype(float) / 32768
        if w.getnchannels() == 2:
            d = d.reshape(-1, 2).mean(axis=1)
    return d


def env_curve(points):
    """kurva amplitudo dari daftar (detik, nilai)."""
    t = np.arange(N) / SR
    xs, ys = zip(*points)
    return np.interp(t, xs, ys)


T = np.arange(N) / SR

# --- dengung rendah berdenyut (makin tegang) ---
drone = np.sin(2 * np.pi * 43 * T) + 0.8 * np.sin(2 * np.pi * 45.5 * T) + 0.3 * np.sin(2 * np.pi * 86.5 * T)
drone *= env_curve([(0, 0), (1.5, 0.5), (9, 0.6), (14, 0.8), (16.1, 1.0), (16.2, 0.0), (16.55, 0.0), (16.6, 1.0), (18.4, 0.7), (20, 0)])
place(bed, drone, 0, 0.22)

# --- klaster disonan tinggi (gesekan "biola" seram) ---
cl = sum(np.sin(2 * np.pi * f * T + np.sin(2 * np.pi * 0.3 * T) * 2) for f in (587.3, 622.3, 659.3, 880.0 * 0.75))
cl *= 1 + 0.4 * np.sin(2 * np.pi * 6 * T)
cl *= env_curve([(0, 0), (4.5, 0), (9, 0.25), (14.5, 0.45), (16.1, 0.7), (16.2, 0), (16.55, 0), (16.6, 1.0), (18.4, 0.3), (20, 0)])
place(bed, cl, 0, 0.05)

# --- angin malam ---
wind = lp(lp(rng.standard_normal(N), 40), 40)
wind /= np.abs(wind).max()
wind *= (0.6 + 0.4 * np.sin(2 * np.pi * T / 3.3)) * env_curve([(0, 0.2), (0.5, 1), (4.5, 1), (5, 0.35), (16.1, 0.35), (16.2, 0), (17, 0.3), (20, 0.1)])
place(bed, wind, 0, 0.22)

# --- gagak ---
def crow(dur=0.42):
    t = tt(dur)
    f = 780 - 260 * t / dur
    ph = 2 * np.pi * np.cumsum(f) / SR
    raw = np.sign(np.sin(ph)) * 0.6 + np.sin(2 * ph) * 0.4
    raw *= 1 + 0.7 * np.sin(2 * np.pi * 38 * t)
    raw += rng.standard_normal(len(t)) * 0.4
    raw = raw - lp(raw, 3)
    return lp(raw, 2) * np.minimum(1, t / 0.02) * np.exp(-t / (dur * 0.5))


for st, g in [(1.3, 0.25), (1.85, 0.18), (3.4, 0.2)]:
    place(bed, crow(), st, g)

# --- gong rendah pembuka & saat patih ---
def gong(f, dur):
    t = tt(dur)
    s = (np.sin(2 * np.pi * f * t) + 0.8 * np.sin(2 * np.pi * (f + 1.1) * t) + 0.3 * np.sin(2 * np.pi * f * 2.03 * t)) * np.exp(-t / (dur * 0.35))
    return s * np.minimum(1, t / 0.02) * (1 + 0.25 * np.sin(2 * np.pi * 2 * t))


place(bed, gong(52, 6), 0.0, 0.3)
place(bed, gong(58, 5), 9.5, 0.3)

# --- detak jantung ---
def thump():
    t = tt(0.22)
    f = 70 * np.exp(-t * 8) + 40
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.06)


beat_t = 4.6
while beat_t < 16.1:
    bpm = np.interp(beat_t, [4.6, 16], [66, 112])
    place(bed, thump(), beat_t, 0.5)
    place(bed, thump(), beat_t + 0.22, 0.32)
    beat_t += 60 / bpm

# --- denting manik tirai (adegan patih) ---
for k in range(9):
    st = 9.6 + k * 0.13 + rng.random() * 0.05
    t = tt(0.5)
    f = 2400 + rng.random() * 1600
    place(bed, np.sin(2 * np.pi * f * t) * np.exp(-t / 0.08), st, 0.05)

# --- desis api lampu (adegan putri) ---
crack = rng.standard_normal(N) * (rng.random(N) > 0.9993) * 3
crack = crack - lp(crack, 4)
crack *= env_curve([(0, 0), (4.5, 0), (4.6, 1), (9.4, 1), (9.5, 0), (14.5, 0), (14.6, 1.4), (16.1, 1.4), (16.2, 0), (16.6, 0.6), (18.4, 0.6), (18.5, 0)])
place(bed, crack, 0, 0.18)

# --- lampu padam: hembusan ---
t = tt(0.6)
wh = rng.standard_normal(len(t))
wh = lp(wh, 6) - lp(wh, 60)
place(bed, wh * np.sin(np.pi * t / 0.6) ** 2, 15.75, 0.9)

# --- jumpscare: hentakan + boom ---
t = tt(3.0)
sting = sum(np.sin(2 * np.pi * f * t) for f in (311.1, 329.6, 466.2, 493.9, 1244.5)) / 5
sting = sting * np.exp(-t / 0.9) + rng.standard_normal(len(t)) * np.exp(-t / 0.15) * 0.8
boom = np.sin(2 * np.pi * np.cumsum(60 * np.exp(-t * 2) + 28) / SR) * np.exp(-t / 0.8)
place(bed, sting, 16.55, 0.55)
place(bed, boom, 16.55, 0.6)
# boom penutup saat judul
place(bed, boom, 18.5, 0.6)

# --- narasi ---
for name, st in [("narasi1.wav", 0.5), ("narasi2.wav", 4.75), ("narasi3.wav", 9.85), ("narasi4a.wav", 14.75), ("narasi4b.wav", 16.7), ("bersambung.wav", 18.75)]:
    place(voice, read(name), st, 1.0)

# ducking: musik turun saat narasi
duck = 1 - 0.45 * np.clip(lp(np.abs(voice), 4410) * 12, 0, 1)
mix = bed * duck * 0.75 + voice * 2.0

# reverb ringan untuk bed
ir_t = tt(1.6)
ir = rng.standard_normal(len(ir_t)) * np.exp(-ir_t / 0.4)
ir = lp(ir, 8)
ir /= np.abs(ir).sum() / 5
m = 1 << (N + len(ir)).bit_length()
wet = np.fft.irfft(np.fft.rfft(bed * duck, m) * np.fft.rfft(ir, m), m)[:N]
mix = mix + wet * 0.3

mix *= env_curve([(0, 0), (0.05, 1), (19.4, 1), (20, 0)])
mix = np.tanh(mix / np.abs(mix).max() * 1.2) * 0.92
L = mix
R = np.roll(mix, 9)
out = os.path.join(H, "horor_mix.wav")
with wave.open(out, "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((np.stack([L, R], axis=1) * 32767).astype("<i2").tobytes())
print("ok", out)
