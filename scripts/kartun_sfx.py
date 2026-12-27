#!/usr/bin/env python3
"""SFX kartun dari cerita.json -> public/kartun/sfx.mp3 (butuh numpy & ffmpeg)."""
import json, pathlib, subprocess
import numpy as np
ROOT = pathlib.Path(__file__).resolve().parent.parent
C = json.loads((ROOT / "src/kartun/cerita.json").read_text())
SR = 44100; Q = C["cues"]; out = np.zeros(int(SR * C["durasi"])); rnd = np.random.default_rng(3)
def add(t, x, g=1.0):
    i = max(0, int(t * SR)); x = x[: max(0, len(out) - i)]; out[i:i + len(x)] += x * g
T = lambda d: np.arange(int(SR * d)) / SR
def halus(x, n): return np.convolve(x, np.ones(n) / n, "same")
def pop(f=520): t = T(.09); return np.sin(2*np.pi*np.cumsum(f*(1+1.4*t/.09))/SR)*np.exp(-t*38)
def whoosh(d): t = T(d); return halus(rnd.normal(size=len(t)), 14) * np.sin(np.pi*t/d)**2 * 3
def thud(): t = T(.28); return np.sin(2*np.pi*np.cumsum(55+95*np.exp(-t*30))/SR)*np.exp(-t*15) + halus(rnd.normal(size=len(t)), 9)*np.exp(-t*30)
def slide(a, b, d): t = T(d); return np.sin(2*np.pi*np.cumsum(np.linspace(a, b, len(t)))/SR)*np.sin(np.pi*t/d)**.5
def ding(f): t = T(.7); return (np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t))*np.exp(-t*7)
for w in C["wipes"]: add(w["t"], whoosh(w["dur"]), .5)
# kendang kecil: bas pizzicato pelan, berhenti saat lelucon mendarat
for i, n in enumerate(np.arange(0, C["durasi"] - .3, .3)):
    if Q["jatuh"] - .1 < n < C["wipes"][0]["t"] + .3 or n > Q["topi"]: continue
    f = [130.8, 196, 164.8, 196][i % 4]; t = T(.25); add(n, np.sin(2*np.pi*f*t)*np.exp(-t*16), .16)
add(Q["goyang"], slide(300, 520, 1.1) * (1 + .5*np.sin(2*np.pi*7*T(1.1))), .07)
for i in range(5): add(Q["jatuh"] + .45 + i*.07, thud(), .42)
# motor: ketukan mesin yang melambat, lalu decit rem
d = Q["rem1"] + .2; t = T(d); f = 34 - 14*(t/d)**3
add(0, halus(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)) * (1 + .4*rnd.normal(size=len(t))), 60) * np.minimum(1, (d-t)*4), .2)
add(Q["rem1"] - .1, slide(1700, 1150, .4), .05)
# karung terakhir jatuh ke kepala, lalu hening
add(Q["terakhir"], slide(1400, 500, .3), .09); add(Q["terakhir"] + .3, thud(), .9); add(Q["terakhir"] + .3, pop(260), .4)
for i in range(3): add(Q["senang"] + i*.36, pop(480 + 90*i), .25)
add(Q["kaget"], pop(700), .4)
add(Q["rem"] - .3, slide(1500, 1050, .3), .06); add(Q["rem"], thud(), .35)
for i, q in enumerate(Q["muat"]): add(q, whoosh(.3), .16); add(q + .42, thud(), .5); add(q + .42, pop(420 + 70*i), .35)
add(Q["topi"], pop(800), .4)
for i, f in enumerate([523, 659, 784]): add(11.0 + i*.07, ding(f), .16)
out = np.tanh(out * 1.3); out *= .8 / np.abs(out).max()
p = ROOT / "public/kartun/sfx.mp3"; p.parent.mkdir(parents=True, exist_ok=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", "-b:a", "160k", str(p)], input=(out*32767).astype("<i2").tobytes(), check=True)
print(p)
