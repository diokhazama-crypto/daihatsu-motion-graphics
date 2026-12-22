"""Musik + efek suara 10 detik untuk komposisi Komedo -> public/komedo_audio.wav"""
import os, wave
import numpy as np
from build_animasi import ROOT, SR, bass, clap, ding, down, kick, marimba, noise, pluck, pop, shaker, thud, tt, whoosh

DUR = 10.0; N = int(DUR * SR); mix = np.zeros((N, 2))
def put(t, x, g, pan=0.0):
    i = int(t * SR); x = x[:max(0, N - i)] * g
    mix[i:i + len(x), 0] += x * (1 - max(0, pan)); mix[i:i + len(x), 1] += x * (1 + min(0, pan))
beat = 0.5; chords = [(45, (57, 60, 64)), (41, (57, 60, 65)), (48, (60, 64, 67)), (43, (59, 62, 67))]
mel = [76, None, 72, 74, None, 76, None, 72, 77, None, 76, 72, None, 69, 72, None, 79, None, 76, 74, None, 76, 79, None, 78, None, 74, 71, None, 74, 79, None]
for k in range(36):
    t = k * beat / 2; root, tri = chords[(k // 8) % 4] if k < 32 else chords[2]; e = k % 8
    if e in (0, 3, 6): [put(t + j * .012, pluck(m), .10, -.3) for j, m in enumerate(tri)]
    if t >= 2:
        if e in (0, 3, 4): put(t, bass(root - 12), .32)
        if e in (0, 4): put(t, kick(), .38)
        if e in (2, 6): put(t, clap(), .10)
    if mel[k % 32] and t >= 1.9: put(t, marimba(mel[k % 32]), .15, .3)
    put(t, shaker(), .04, .4)
for j, m in enumerate((48, 60, 64, 67, 72)): put(9.0 + j * .02, pluck(m, 1.0), .16)
put(.35, whoosh(), .22); put(1.05, ding(), .14); put(1.45, whoosh(), .4)
put(2.25, pop(79), .3)
for i in range(9): put(1.8 + i * .22, pop(66 + (i * 5) % 9), .10, (-1) ** i * .4)      # gelembung minyak
for i in range(9): put(3.9 + i * .2, noise(.06, 1500, 5000) * np.exp(-tt(.06) * 50), .10, (-1) ** i * .4)
put(4.15, pop(74), .28); put(4.75, pop(78), .28); put(5.75, thud(), .5)
for i in range(7): put(6.75 + i * .2, ding(), .06, (i - 3) / 5)
put(6.6, down(), .16); put(7.1, pop(72), .28); put(7.95, whoosh(), .28); put(8.15, ding(), .2); put(8.5, pop(80), .3)
mix = np.tanh(mix * 1.25); mix[-int(.15 * SR):] *= np.linspace(1, 0, int(.15 * SR))[:, None]; mix *= .89 / np.abs(mix).max()
with wave.open(os.path.join(ROOT, "public", "komedo_audio.wav"), "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype("<i2").tobytes())
