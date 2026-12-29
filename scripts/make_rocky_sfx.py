"""Efek suara sintetis RockyPromo + campur dengan lagu -> public/rocky/mix.wav (numpy + ffmpeg)."""
import os, subprocess, wave
import numpy as np

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "public", "rocky")
SR, DUR = 48000, 20.0
rng = np.random.default_rng(7)
buf = np.zeros((int(SR * DUR), 2))


def add(t, x, gain, pan0=0.0, pan1=0.0):
    i = max(0, int(t * SR)); x = x[: len(buf) - i]
    p = np.linspace(pan0, pan1, len(x))
    buf[i:i + len(x), 0] += gain * x * np.sqrt((1 - p) / 2)
    buf[i:i + len(x), 1] += gain * x * np.sqrt((1 + p) / 2)


def band(n, f0, f1, width=0.9):
    """derau yang pita frekuensinya bergerak f0 -> f1 (overlap-add FFT)"""
    N, H = 2048, 512
    y = np.zeros(n + N); w = np.hanning(N); fr = np.fft.rfftfreq(N, 1 / SR)
    for k in range(0, n, H):
        fc = f0 * (f1 / f0) ** (k / n)
        g = np.exp(-0.5 * (np.log2(np.maximum(fr, 1) / fc) / width) ** 2)
        y[k:k + N] += np.fft.irfft(np.fft.rfft(rng.standard_normal(N) * w) * g) * w
    y = y[:n]
    return y / np.abs(y).max()


def whoosh(t, d=0.5, gain=0.5, a=300, b=3500, pan=0.7):
    n = int(d * SR); u = np.linspace(0, 1, n)
    add(t - d * 0.55, band(n, a, b) * np.sin(np.pi * u ** 1.25) ** 2, gain, pan, -pan)


def boom(t, gain=0.9):
    u = np.arange(int(1.1 * SR)) / SR
    add(t, np.sin(2 * np.pi * (42 * u + 60 * 0.06 * (1 - np.exp(-u / 0.06)))) * np.exp(-u / 0.32) * np.minimum(1, u / 0.003), gain)
    n = int(0.5 * SR); add(t, band(n, 5000, 500, 1.4) * np.exp(-np.arange(n) / SR / 0.1), gain * 0.35)


def click(t, gain=0.5):
    u = np.arange(int(0.08 * SR)) / SR
    add(t, (np.sin(2 * np.pi * 1900 * u) * np.exp(-u / 0.006) + np.sin(2 * np.pi * 240 * u) * np.exp(-u / 0.02)) , gain)


def shimmer(t, gain=0.14):
    u = np.arange(int(1.0 * SR)) / SR
    for k, f in enumerate([2093, 2637, 3136, 4186, 5274]):
        x = np.sin(2 * np.pi * f * u) * np.exp(-u / 0.28) * np.minimum(1, u / 0.01)
        add(t + k * 0.045, x, gain * 0.8 ** k, -0.6 + 0.3 * k, -0.6 + 0.3 * k)


click(0.12); click(0.2, 0.3)
whoosh(1.25, 0.95, 0.55, 250, 4500); shimmer(1.65)
n = int(1.3 * SR); add(2.7, band(n, 300, 6000) * np.linspace(0, 1, n) ** 2.5, 0.4)  # riser ke drop
boom(4.0); shimmer(4.3)
whoosh(6.15); whoosh(7.15); shimmer(6.5, 0.1)
whoosh(8.18, 0.6, 0.45, 200, 1800, 0); shimmer(8.5, 0.1)
whoosh(10.22, 0.8, 0.5, 250, 4500); boom(10.35, 0.35)
n = int(0.9 * SR); add(10.5, band(n, 700, 4200, 0.35) * np.sin(np.pi * np.linspace(0, 1, n)) ** 1.5, 0.16)  # siulan turbo
whoosh(12.68, 0.6, 0.45, 200, 1800, 0); shimmer(13.0, 0.1)
whoosh(14.15); whoosh(14.75, 0.35, 0.25, 800, 5000, 0)
whoosh(16.22, 0.8, 0.5, 250, 4500); boom(16.3, 0.6); shimmer(16.7)
click(17.15, 0.35)

with wave.open(f"{OUT}/sfx.wav", "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(buf * 0.6, -1, 1) * 32767).astype("<i2").tobytes())
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{OUT}/music.wav", "-i", f"{OUT}/sfx.wav", "-filter_complex",
                "[0]volume=0.8[a];[a][1]amix=2:normalize=0,alimiter=limit=0.84:level=0", "-ar", "48000", f"{OUT}/mix.wav"], check=True)
