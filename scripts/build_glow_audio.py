"""Musik lembut + efek suara 12 detik untuk komposisi Glow -> public/glow_audio.wav"""
import os, wave
import numpy as np
from build_animasi import ROOT, SR, bass, ding, hz, kick, marimba, noise, pluck, pop, shaker, tt, whoosh
DUR = 12.0; N = int(DUR * SR); mix = np.zeros((N, 2))
def put(t, x, g, pan=0.0):
    i = max(0, int(t * SR)); x = x[:max(0, N - i)] * g
    mix[i:i + len(x), 0] += x * (1 - max(0, pan)); mix[i:i + len(x), 1] += x * (1 + min(0, pan))
def pad(m, d):
    t = tt(d); return sum(np.sin(2 * np.pi * hz(m) * k * t + p) for k, p in ((1, 0), (1.004, 1), (.997, 2), (2, .5))) / 4 * np.minimum(1, t / .5) * np.minimum(1, (d - t) / .6)
def bell(m): t = tt(1.6); return (np.sin(2 * np.pi * hz(m) * t) * np.exp(-t * 3.5) + .4 * np.sin(2 * np.pi * hz(m) * 2.76 * t) * np.exp(-t * 7)) * np.minimum(1, t / .003)
bt = .6; chords = [(41, (57, 60, 64, 67)), (43, (59, 62, 64, 67)), (40, (55, 59, 62, 67)), (45, (57, 60, 64, 67))]
mel = [84, None, 83, 79, None, 76, None, 79, 83, None, 79, 74, None, 76, 79, None, 79, None, 83, 86, None, 83, 79, None, 84, None, 83, 79, 76, None, 79, None]
for k in range(4):
    r, tri = chords[k]; [put(k * 2.4, pad(m, 3.0), .06, p) for m, p in zip(tri, (-.4, .4, -.2, .2))]
[put(9.6, pad(m, 2.4), .07) for m in (53, 57, 60, 64)]
for k in range(36):
    t = k * bt / 2; r, tri = chords[(k // 8) % 4]; e = k % 8
    put(t, pluck(tri[[0, 2, 1, 3, 2, 1, 3, 2][e]], 1.2), .12, -.25)
    if mel[k % 32]: put(t, bell(mel[k % 32]), .075, .3)
    if t >= 2.3:
        if e in (0, 5): put(t, bass(r - 0), .24)
        if e in (0, 4): put(t, kick(), .22)
        put(t, shaker(), .03, .4)
for j, m in enumerate((53, 60, 64, 67, 72, 76, 79)): put(10.8 + j * .05, pluck(m, 1.2), .12)
def shimmer(t0, n=8): [put(t0 + i * .05, bell(84 + [0, 4, 7, 11, 12, 16, 19, 23][i % 8]), .035, (-1) ** i * .5) for i in range(n)]
put(0, whoosh(), .12); shimmer(.2)
for a in (2.3, 4.9, 7.4, 9.8): put(a - .2, whoosh(), .15); put(a + .15, pop(79), .16)
for i in range(14): put(2.7 + i * .15, pop(80 + (i * 7) % 11), .055, (-1) ** i * .5)
put(2.8, noise(1.9, 1500, 6000) * np.sin(np.pi * tt(1.9) / 1.9) * (.5 + .5 * np.sin(2 * np.pi * 1.43 * tt(1.9))), .03)
shimmer(5.4); put(8.0, ding(), .12); shimmer(8.0); shimmer(10.0); put(10.85, ding(), .16)
mix = np.tanh(mix * 1.5); mix[-int(.4 * SR):] *= np.linspace(1, 0, int(.4 * SR))[:, None]; mix *= .85 / np.abs(mix).max()
with wave.open(os.path.join(ROOT, "public", "glow_audio.wav"), "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype("<i2").tobytes())
