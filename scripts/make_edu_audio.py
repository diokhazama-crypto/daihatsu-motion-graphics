"""Audio video edukasi: voiceover + musik latar (ducking) + sound effect detail.

Semua musik & SFX disintesis dari nol (bebas hak cipta). Waktu SFX dibaca dari src/edu.json
(hasil build_edu.py), jadi selalu sinkron dengan animasi.

  python3 scripts/make_edu_audio.py [src/xxx.json]  ->  public/<audio> (48 kHz stereo)
"""
import json
import os
import sys
import wave

import numpy as np
from scipy.signal import butter, fftconvolve, resample_poly, sosfilt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SR = 48000
# file timeline: argumen pertama (default src/edu.json). Contoh: make_edu_audio.py src/cakey.json
D = json.load(open(sys.argv[1] if len(sys.argv) > 1 and sys.argv[1].endswith(".json") else os.path.join(ROOT, "src", "edu.json")))
EV = D["ev"]
# parameter musik (default = video eksfoliasi)
MU = {
    "bpm": 92,
    "prog": [[53, 57, 60, 64], [57, 60, 64, 67], [50, 53, 57, 60], [46, 50, 53, 57]],
    "drums_in": EV.get("tahukah", 7.3),
    "lift": EV.get("solusi", 28.7),
    "gate": [EV.get("salah", 0), EV.get("eksfo", 0)],
}
MU.update(D.get("music", {}))
N = int(D["end"] * SR)
rng = np.random.default_rng(7)


# =============================================================== util
def tt(d):
    return np.arange(int(d * SR)) / SR


def flt(x, f, kind="low", o=2):
    return sosfilt(butter(o, f, btype=kind, fs=SR, output="sos"), x)


def env(n, a=0.005, d=0.2, curve=4.0):
    t = np.arange(n) / SR
    e = np.minimum(1.0, t / max(a, 1e-4)) * np.exp(-np.maximum(0, t - a) / max(d, 1e-4) * 1.0)
    return e ** (curve / 4.0)


def adsr(n, a, r):
    e = np.ones(n)
    na, nr = int(a * SR), int(r * SR)
    if na:
        e[:na] = np.linspace(0, 1, na) ** 2
    if nr:
        e[-nr:] *= np.linspace(1, 0, nr) ** 2
    return e


def noise(d):
    return rng.standard_normal(int(d * SR))


def sweep_sine(f0, f1, d, curve="exp"):
    t = tt(d)
    if curve == "exp":
        f = f0 * (f1 / f0) ** (t / d)
    else:
        f = f0 + (f1 - f0) * (t / d)
    return np.sin(2 * np.pi * np.cumsum(f) / SR), f


def svf_bp(x, fc, q=2.0):
    """band-pass state-variable filter dengan cutoff berubah per sampel (untuk whoosh)"""
    fc = np.broadcast_to(fc, x.shape)
    low = band = 0.0
    out = np.empty_like(x)
    k = 1.0 / q
    for i in range(len(x)):
        f = 2 * np.sin(np.pi * min(fc[i], SR / 6) / SR)
        high = x[i] - low - k * band
        band += f * high
        low += f * band
        out[i] = band
    return out


def ov(*xs):
    """jumlahkan sinyal (mono/stereo) dengan panjang berbeda"""
    xs = [st(x) for x in xs]
    n = max(len(x) for x in xs)
    out = np.zeros((n, 2))
    for x in xs:
        out[: len(x)] += x
    return out


def norm(x, peak=1.0):
    m = np.max(np.abs(x)) + 1e-9
    return x / m * peak


def st(x, w=0.0):
    """mono -> stereo dengan sedikit pelebaran (delay Haas kecil)"""
    if x.ndim == 2:
        return x
    d = int(0.0006 * SR * w)
    r = np.concatenate([np.zeros(d), x])[: len(x)] if d else x
    return np.stack([x, r], 1)


def bell(f, d=1.6, partials=((1, 1), (2.76, 0.4), (5.4, 0.2), (8.93, 0.08)), dec=0.5):
    t = tt(d)
    s = sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t / (dec / r ** 0.5)) for r, a in partials)
    return s * adsr(len(t), 0.002, 0.05)


def pluck(f, d=1.2, bright=0.6):
    """Karplus-Strong"""
    n = int(d * SR)
    p = int(SR / f)
    buf = rng.uniform(-1, 1, p)
    buf = flt(np.concatenate([buf, buf]), 2000 + 6000 * bright)[:p]
    out = np.zeros(n)
    for i in range(n):
        out[i] = buf[i % p]
        buf[i % p] = 0.5 * (buf[i % p] + buf[(i + 1) % p]) * 0.996
    return out * adsr(n, 0.001, 0.1)


# =============================================================== IR reverb
def make_ir(d=1.8, dec=0.55):
    t = tt(d)
    l = rng.standard_normal(len(t)) * np.exp(-t / dec)
    r = rng.standard_normal(len(t)) * np.exp(-t / dec)
    l, r = flt(l, 6500), flt(r, 6500)
    return norm(np.stack([l, r], 1), 0.25)


IR = make_ir()


def reverb(x, mix=0.25):
    x2 = st(x)
    wet = np.stack([fftconvolve(x2[:, c], IR[:, c])[: len(x2)] for c in range(2)], 1)
    return x2 * (1 - mix * 0.5) + wet * mix


# =============================================================== SFX
def whoosh(d=0.55, f0=300, f1=4500, peak_at=0.65):
    t = tt(d)
    fc = f0 * (f1 / f0) ** (t / d)
    x = svf_bp(noise(d), fc, 1.6)
    e = np.where(t < d * peak_at, (t / (d * peak_at)) ** 2, ((d - t) / (d * (1 - peak_at))) ** 1.5)
    x = norm(x * e)
    # stereo: geser kiri -> kanan
    pan = t / d
    return np.stack([x * np.cos(pan * np.pi / 2), x * np.sin(pan * np.pi / 2)], 1) * 1.3


def SFX_whoosh():
    return whoosh(0.5, 250, 3500)


def SFX_whoosh_up():
    w = whoosh(0.62, 150, 6000, 0.85)
    s, _ = sweep_sine(120, 900, 0.62)
    return w + st(s * np.linspace(0, 1, len(s)) ** 3 * 0.25)


def SFX_swish():
    return whoosh(0.32, 1500, 8000, 0.5) * 0.8


def SFX_whip():
    w = whoosh(0.28, 600, 9000, 0.8)
    c = flt(noise(0.03), 2000, "high") * env(int(0.03 * SR), 0.0005, 0.008)
    out = w.copy()
    i = len(w) - len(c)
    out[i:] += st(c * 0.8)
    return out


def SFX_riser_short():
    d = 0.5
    w = whoosh(d, 200, 7000, 0.95)
    s, _ = sweep_sine(200, 1600, d)
    return w * 0.7 + st(s * np.linspace(0, 1, len(s)) ** 2 * 0.2)


def SFX_boom_soft():
    s, _ = sweep_sine(90, 38, 1.2)
    return reverb(s * env(len(s), 0.004, 0.45) * 0.9, 0.2)


def SFX_impact():
    s, _ = sweep_sine(110, 32, 1.6)
    sub = s * env(len(s), 0.002, 0.6)
    n = flt(noise(0.5), 3000) * env(int(0.5 * SR), 0.001, 0.07)
    hit = np.zeros(len(sub))
    hit[: len(n)] += n * 0.8
    click = flt(noise(0.01), 3000, "high") * 0.6
    hit[: len(click)] += click
    return reverb(sub + hit, 0.35)


def SFX_cash():
    x = bell(2093, 1.1, dec=0.35) * 0.6 + bell(2637, 1.1, dec=0.35) * 0.5
    x = np.concatenate([np.zeros(int(0.06 * SR)), x])
    # gemerincing koin
    for k in range(6):
        o = int((0.12 + k * 0.045 + rng.uniform(0, 0.02)) * SR)
        b = bell(rng.uniform(3500, 6000), 0.25, dec=0.06) * 0.25
        x[o: o + len(b)] += b[: len(x) - o]
    mech = flt(noise(0.06), 1500, "high") * env(int(0.06 * SR), 0.001, 0.015)
    x[: len(mech)] += mech * 0.5
    return reverb(x, 0.2)


def _pop(f0, f1, d=0.09):
    s, _ = sweep_sine(f0, f1, d)
    return s * env(len(s), 0.001, d / 3)


def SFX_pop():
    return reverb(_pop(900, 250, 0.08), 0.15)


def SFX_pop_hi():
    x = _pop(1600, 600, 0.07) + 0.5 * bell(2400, 0.4, dec=0.12)[: int(0.07 * SR)]
    return reverb(np.concatenate([x, np.zeros(int(0.3 * SR))]), 0.25)


def SFX_dull_thud():
    s, _ = sweep_sine(140, 45, 0.6)
    x = s * env(len(s), 0.003, 0.15) + flt(noise(0.6), 400) * env(int(0.6 * SR), 0.002, 0.05) * 0.6
    return reverb(x, 0.2)


def SFX_crackle():
    d = 0.7
    x = np.zeros(int(d * SR))
    for _ in range(45):
        o = rng.integers(0, len(x) - 400)
        c = flt(noise(0.004), 2500, "high") * rng.uniform(0.2, 1)
        x[o: o + len(c)] += c
    return st(x * np.linspace(1, 0.3, len(x)) * 0.6, 1)


def _click(f=3000, d=0.012):
    return flt(noise(d), f, "high") * env(int(d * SR), 0.0003, d / 4)


def SFX_tick():
    x = _click(4000) + 0.4 * bell(3200, 0.08, dec=0.02)[: int(0.012 * SR)]
    return np.concatenate([x, np.zeros(int(0.05 * SR))])


def SFX_tick_tock():
    x = np.zeros(int(0.9 * SR))
    for k, f in enumerate([2600, 1800, 2600, 1800]):
        c = _click(f, 0.015) * 0.7 + 0.3 * bell(f / 2, 0.06, dec=0.015)[: int(0.015 * SR)]
        o = int(k * 0.2 * SR)
        x[o: o + len(c)] += c
    return x


def SFX_shimmer():
    d = 1.6
    x = np.zeros((int(d * SR), 2))
    for k in range(14):
        f = rng.choice([2093, 2349, 2637, 3136, 3520, 4186])
        b = bell(f, 0.9, dec=0.25) * 0.18
        o = int(k * 0.045 * SR)
        p = rng.uniform(0, 1)
        x[o: o + len(b), 0] += b * np.cos(p * np.pi / 2)
        x[o: o + len(b), 1] += b * np.sin(p * np.pi / 2)
    return reverb(x, 0.4)


def SFX_ui_bloop():
    s, f = sweep_sine(420, 980, 0.13)
    x = s * env(len(s), 0.004, 0.06) + 0.3 * np.sin(2 * np.pi * np.cumsum(f * 2) / SR) * env(len(s), 0.004, 0.03)
    return reverb(np.concatenate([x, np.zeros(int(0.2 * SR))]), 0.2)


def SFX_layer_slide():
    return ov(whoosh(0.22, 800, 2500, 0.4) * 0.6, _pop(300, 200, 0.05) * 0.2)


def SFX_bubble():
    d = 0.06
    s, _ = sweep_sine(rng.uniform(500, 800), rng.uniform(1400, 2200), d)
    return np.concatenate([s * env(len(s), 0.002, 0.02), np.zeros(int(0.05 * SR))])


def SFX_stack():
    c = flt(flt(noise(0.04), 500, "high"), 2500) * env(int(0.04 * SR), 0.0005, 0.01)
    t = tt(0.06)
    r = np.sin(2 * np.pi * rng.uniform(620, 760) * t) * np.exp(-t / 0.015)
    x = np.zeros(len(t))
    x[: len(c)] += c
    return x + r * 0.5


def SFX_scrub_loop():
    d = 1.35
    t = tt(d)
    n = flt(flt(noise(d), 1800, "high"), 7000)
    am = 0.55 + 0.45 * np.sin(2 * np.pi * 7.5 * t) ** 2
    pan = 0.5 + 0.35 * np.sin(2 * np.pi * 3.75 * t)
    x = n * am * adsr(len(t), 0.05, 0.25)
    return np.stack([x * np.cos(pan * np.pi / 2), x * np.sin(pan * np.pi / 2)], 1) * 0.9


def SFX_stamp():
    s, _ = sweep_sine(160, 40, 0.8)
    sub = s * env(len(s), 0.001, 0.22)
    slap = flt(noise(0.12), 900, "high") * env(int(0.12 * SR), 0.0005, 0.025)
    x = sub * 1.0
    x[: len(slap)] += slap * 0.9
    return reverb(x, 0.3)


def SFX_buzzer():
    d = 0.5
    t = tt(d)
    f = np.where(t < 0.22, 220.0, 175.0)
    ph = 2 * np.pi * np.cumsum(f) / SR
    sq = np.sign(np.sin(ph)) * 0.5 + np.sign(np.sin(ph * 1.01)) * 0.5
    x = flt(sq, 2200) * adsr(len(t), 0.005, 0.08)
    gap = np.ones(len(t))
    gap[int(0.2 * SR): int(0.24 * SR)] = 0
    return reverb(x * gap * 0.6, 0.15)


def SFX_brick():
    s, _ = sweep_sine(260, 120, 0.12)
    x = s * env(len(s), 0.001, 0.03) * 0.7
    c = flt(noise(0.03), 1500) * env(int(0.03 * SR), 0.0005, 0.008)
    x[: len(c)] += c * 0.6
    return x


def SFX_sizzle():
    d = 1.3
    n = flt(noise(d), 4000, "high") * (0.5 + 0.5 * rng.random(int(d * SR)) ** 8)
    return st(n * adsr(int(d * SR), 0.15, 0.6) * 0.6, 1)


def _crack(d=0.9, big=True):
    x = np.zeros(int(d * SR))
    for k in range(18 if big else 7):
        o = int((k * 0.012 + rng.uniform(0, 0.03) + (0 if k < 8 else 0.1)) * SR)
        c = flt(noise(0.008), 1200, "high") * rng.uniform(0.3, 1)
        x[o: o + len(c)] += c
    if big:
        s, _ = sweep_sine(120, 50, 0.6)
        x[: len(s)] += s * env(len(s), 0.001, 0.15) * 0.8
    return reverb(x, 0.3)


def SFX_crack():
    return _crack(0.9, True)


def SFX_crack_small():
    return _crack(0.5, False) * 0.7


def SFX_sparkle_rise():
    d = 1.2
    x = np.zeros((int(d * SR), 2))
    notes = [1047, 1319, 1568, 2093, 2637, 3136, 4186]
    for k, f in enumerate(notes):
        b = bell(f, 0.7, dec=0.2) * 0.25
        o = int(k * 0.07 * SR)
        p = k / len(notes)
        x[o: o + len(b), 0] += b[: len(x) - o] * np.cos(p * np.pi / 2)
        x[o: o + len(b), 1] += b[: len(x) - o] * np.sin(p * np.pi / 2)
    return reverb(x, 0.4)


def SFX_pluck_1():
    return reverb(pluck(523.25), 0.3)


def SFX_pluck_2():
    return reverb(pluck(659.25), 0.3)


def SFX_pluck_3():
    return reverb(pluck(783.99) + 0.4 * pluck(1046.5, bright=0.4), 0.3)


def SFX_molecule():
    a = bell(880, 0.8, partials=((1, 1), (2, 0.3), (3, 0.1)), dec=0.25) * 0.5
    s, _ = sweep_sine(300, 700, 0.15)
    a[: len(s)] += s * env(len(s), 0.005, 0.05) * 0.5
    return reverb(a, 0.35)


def SFX_fizz():
    d = 1.6
    x = flt(noise(d), 5000, "high") * 0.15
    for _ in range(40):
        o = rng.integers(0, int((d - 0.1) * SR))
        b = SFX_bubble() * rng.uniform(0.2, 0.6)
        x[o: o + len(b)] += b[: len(x) - o]
    return st(x * adsr(len(x), 0.1, 0.6), 1)


def SFX_lift():
    s, _ = sweep_sine(600, 1500, 0.12)
    return np.concatenate([s * env(len(s), 0.01, 0.05) * 0.6, np.zeros(int(0.05 * SR))])


def SFX_suction():
    d = 0.5
    t = tt(d)
    fc = 3000 * (300 / 3000) ** (t / d)
    x = svf_bp(noise(d), fc, 3.0) * adsr(len(t), 0.05, 0.05)
    x = norm(x, 0.6)
    p = _pop(700, 200, 0.07)
    return np.concatenate([x, p * 0.9])


def SFX_silk():
    return whoosh(0.9, 2500, 6000, 0.4) * 0.4 + SFX_shimmer()[: int(0.9 * SR)] * 0.5


def SFX_reveal():
    d = 2.2
    x = np.zeros((int(d * SR), 2))
    w = whoosh(0.7, 150, 5000, 0.95) * 0.7
    x[: len(w)] += w
    o = int(0.68 * SR)
    for f in [523.25, 659.25, 783.99, 1046.5]:
        b = st(bell(f, 1.5, dec=0.6) * 0.18)
        x[o: o + len(b)] += b[: len(x) - o]
    s, _ = sweep_sine(70, 40, 0.8)
    x[o: o + len(s)] += st(s * env(len(s), 0.002, 0.25) * 0.6)
    return reverb(x, 0.4)


def SFX_glint():
    return reverb(bell(4186, 0.6, dec=0.15) * 0.5 + bell(5274, 0.6, dec=0.1) * 0.3, 0.4)


def SFX_ding():
    return reverb(bell(1318.5, 1.6, dec=0.6) * 0.7, 0.3)


def SFX_check():
    a = bell(1318.5, 0.35, partials=((1, 1), (2, 0.2)), dec=0.1)
    b = bell(1975.5, 0.5, partials=((1, 1), (2, 0.2)), dec=0.15)
    x = np.zeros(int(0.6 * SR))
    x[: len(a)] += a * 0.5
    o = int(0.08 * SR)
    x[o: o + len(b)] += b * 0.6
    return reverb(x, 0.2)


def SFX_drop():
    s, _ = sweep_sine(500, 1900, 0.05)
    x = np.concatenate([s * env(len(s), 0.001, 0.025), np.zeros(int(0.3 * SR))])
    return reverb(x, 0.4)


def SFX_sun_swell():
    d = 1.6
    t = tt(d)
    x = sum(np.sin(2 * np.pi * f * t) / (i + 1) for i, f in enumerate([349.2, 440, 523.25, 659.25]))
    x = flt(x, 2500) * np.sin(np.pi * t / d) ** 2 * 0.3
    return reverb(st(x, 1), 0.4)


def SFX_boing():
    d = 0.5
    t = tt(d)
    f = 220 + 160 * np.exp(-t / 0.15) * np.sin(2 * np.pi * 14 * t) + 120 * (1 - t / d)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(t), 0.003, 0.18)
    return reverb(x * 0.8, 0.2)


def SFX_save_chime():
    x = np.zeros(int(1.6 * SR))
    for k, f in enumerate([1046.5, 1318.5, 1568, 2093]):
        b = bell(f, 1.2, dec=0.45) * 0.3
        o = int(k * 0.09 * SR)
        x[o: o + len(b)] += b[: len(x) - o]
    return reverb(x, 0.35)


# --------------------------------------------------------------- SFX tambahan (video makeup)
def SFX_pump():
    """pompa botol: klik + desis krim"""
    c = _click(2200, 0.02) * 0.8
    sq = flt(noise(0.22), 600, "high")
    sq = flt(sq, 3000) * adsr(len(sq), 0.02, 0.12) * 0.5
    x = np.zeros(int(0.35 * SR))
    x[: len(c)] += c
    o = int(0.04 * SR)
    x[o: o + len(sq)] += sq
    return reverb(x, 0.15)


def SFX_splat():
    s, _ = sweep_sine(380, 120, 0.09)
    x = s * env(len(s), 0.002, 0.03) * 0.6
    n = flt(flt(noise(0.12), 400, "high"), 2500) * env(int(0.12 * SR), 0.002, 0.03)
    return ov(x, n * 0.6)


def SFX_roller():
    d = 1.1
    t = tt(d)
    n = flt(flt(noise(d), 250, "high"), 1800)
    am = 0.7 + 0.3 * np.sin(2 * np.pi * 11 * t)
    x = n * am * adsr(len(t), 0.08, 0.2)
    pan = t / d
    return np.stack([x * np.cos(pan * np.pi / 2), x * np.sin(pan * np.pi / 2)], 1)


def SFX_clock_spin():
    d = 0.9
    x = np.zeros(int(d * SR))
    k = 0
    tt0 = 0.0
    while tt0 < d - 0.02:
        c = _click(3500 if k % 2 else 2500, 0.01) * 0.7
        i = int(tt0 * SR)
        x[i: i + len(c)] += c
        tt0 += 0.11 * (1 - 0.7 * tt0 / d)
        k += 1
    b = bell(1760, 0.6, dec=0.2) * 0.4
    i = int((d - 0.05) * SR)
    out = np.zeros(i + len(b))
    out[: len(x)] += x
    out[i:] += b
    return reverb(out, 0.2)


def SFX_mask_on():
    s, _ = sweep_sine(200, 70, 0.4)
    return ov(whoosh(0.35, 3000, 400, 0.7) * 0.5, np.concatenate([np.zeros(int(0.3 * SR)), s * env(len(s), 0.002, 0.1)]))


def SFX_sponge():
    d = 0.09
    s, _ = sweep_sine(220, 160, d)
    x = s * env(len(s), 0.004, 0.03) * 0.5 + flt(noise(d), 1200) * env(int(d * SR), 0.003, 0.02) * 0.4
    return np.concatenate([x, np.zeros(int(0.05 * SR))])


def SFX_slurp():
    d = 0.6
    t = tt(d)
    fc = 600 + 900 * np.abs(np.sin(2 * np.pi * 5 * t))
    x = svf_bp(noise(d), fc, 4.0) * adsr(len(t), 0.05, 0.15)
    return norm(x, 0.6)


def SFX_vs_hit():
    return ov(SFX_impact() * 0.8, SFX_whip() * 0.6)


def SFX_flip():
    return ov(whoosh(0.3, 900, 5000, 0.5) * 0.7, np.concatenate([np.zeros(int(0.25 * SR)), _click(1500, 0.02) * 0.6]))


def SFX_meter():
    s, _ = sweep_sine(300, 1200, 0.5)
    return reverb(s * adsr(len(s), 0.02, 0.1) * 0.35, 0.2)


# =============================================================== musik latar
BPM = MU["bpm"]
BEAT = 60 / BPM


# ---------------------------------------------------------------- SFX tema matahari / cuaca (video sunscreen)
def SFX_ray():
    """sinar UV melesat: desis tinggi + sapuan sinus"""
    d = 0.45
    s, _ = sweep_sine(2400, 600, d)
    n = svf_bp(noise(d), np.linspace(9000, 2500, int(d * SR)), 3.0)
    x = (s * 0.35 + norm(n) * 0.6) * env(int(d * SR), 0.01, 0.16)
    return reverb(x, 0.3)


def SFX_rain():
    d = 2.2
    n = int(d * SR)
    x = flt(noise(d), 5000) * 0.12
    for k in range(140):
        o = int(rng.uniform(0, d - 0.05) * SR)
        c = flt(noise(0.012), rng.uniform(2500, 7000), "high") * env(int(0.012 * SR), 0.0005, 0.003) * rng.uniform(0.2, 1)
        x[o: o + len(c)] += c
    return st(x * adsr(n, 0.3, 0.7), 1)


def SFX_glass():
    a = bell(2637, 1.0, partials=((1, 1), (2.32, 0.5), (4.25, 0.25), (6.8, 0.1)), dec=0.35)
    return reverb(a * 0.6, 0.35)


def SFX_shield():
    """perisai menyala: akor naik + kilau"""
    d = 1.1
    t = tt(d)
    x = sum(np.sin(2 * np.pi * f * (1 + 0.02 * t) * t) for f in (392, 587.3, 784, 1174.7)) / 4
    x = flt(x, 3000) * np.minimum(1, t / 0.25) * np.exp(-t / 0.5)
    return reverb(st(x, 1), 0.4)


def SFX_wind():
    d = 1.6
    t = tt(d)
    x = svf_bp(noise(d), 500 + 400 * np.sin(np.pi * t / d), 4.0)
    return st(norm(x) * np.sin(np.pi * t / d) ** 2 * 0.7, 1)


def SFX_flare():
    """lens flare: whoosh lembut + kilau bel"""
    w = whoosh(0.7, 400, 7000, 0.6) * 0.6
    g = st(np.pad(reverb(bell(3520, 0.9, dec=0.25) * 0.35, 0.5).mean(1), (int(0.32 * SR), 0)))
    return ov(w, g)


def SFX_ruler():
    x = np.zeros(int(0.7 * SR))
    for k in range(9):
        c = _click()
        o = int(k * 0.06 * SR)
        c = c[: int(0.02 * SR)] * (0.4 + 0.07 * k)
        x[o: o + len(c)] += c
    return st(x)


def SFX_splash():
    d = 0.9
    n = flt(noise(d), 1800, "high") * env(int(d * SR), 0.005, 0.18)
    x = n * 0.5
    for k in range(10):
        s, _ = sweep_sine(rng.uniform(500, 900), rng.uniform(1500, 2600), 0.04)
        o = int(rng.uniform(0.02, 0.4) * SR)
        x[o: o + len(s)] += s * env(len(s), 0.001, 0.02) * 0.3
    return reverb(x, 0.3)


def SFX_tick_loop():
    x = np.zeros(int(1.3 * SR))
    for k in range(6):
        c = bell(2800 if k % 2 else 2200, 0.08, partials=((1, 1), (3.1, 0.3)), dec=0.015)
        o = int(k * 0.2 * SR)
        x[o: o + len(c)] += c * 0.6
    return reverb(x, 0.2)


def SFX_cloud():
    """awan bergulung: rumble rendah"""
    d = 1.4
    t = tt(d)
    x = flt(noise(d), 220) * np.sin(np.pi * t / d) ** 1.5
    return reverb(norm(x) * 0.8, 0.3)


def SFX_spot():
    """flek muncul: blip rendah"""
    s, _ = sweep_sine(300, 120, 0.12)
    return reverb(s * env(len(s), 0.002, 0.05) * 0.8, 0.25)


def SFX_bass_hit():
    """808 berat untuk punch zoom"""
    s, _ = sweep_sine(160, 38, 1.1)
    sub = np.tanh(s * env(len(s), 0.001, 0.38) * 2.2) * 0.8
    c = flt(noise(0.02), 2500, "high") * env(int(0.02 * SR), 0.0005, 0.005) * 0.7
    sub[: len(c)] += c
    return reverb(sub, 0.18)


def _rise_chime(base, n=3, big=False):
    d = 1.6
    x = np.zeros((int(d * SR), 2))
    w = whoosh(0.35, 400, 7000, 0.9) * 0.5
    x[: len(w)] += w
    o0 = int(0.3 * SR)
    for k in range(n):
        f = base * [1, 1.25, 1.5, 2][k]
        b = st(bell(f, 1.1, dec=0.35) * 0.22)
        o = o0 + int(k * 0.06 * SR)
        x[o: o + len(b)] += b[: len(x) - o]
    if big:
        s, _ = sweep_sine(90, 40, 0.9)
        x[o0: o0 + len(s)] += st(s * env(len(s), 0.002, 0.3) * 0.7)
    return reverb(x, 0.4)


def SFX_rise_1():
    return _rise_chime(659.25, 2)


def SFX_rise_2():
    return _rise_chime(783.99, 3)


def SFX_rise_3():
    return _rise_chime(1046.5, 4, True)


def SFX_squish():
    """spons ASMR: basah, lembut"""
    d = 0.22
    t = tt(d)
    fc = 500 + 1400 * (t / d) ** 0.7
    x = svf_bp(noise(d), fc, 5.0) * adsr(len(t), 0.02, 0.08)
    s, _ = sweep_sine(180, 120, d)
    x = norm(x, 0.5) + s * env(len(s), 0.01, 0.05) * 0.25
    return np.concatenate([x, np.zeros(int(0.08 * SR))])


def SFX_flakes():
    """serpihan bedak jatuh: gemericik halus"""
    d = 1.4
    x = np.zeros(int(d * SR))
    for k in range(22):
        c = flt(noise(0.008), rng.uniform(3500, 7000), "high") * env(int(0.008 * SR), 0.0003, 0.002)
        o = int(rng.uniform(0, d - 0.05) * SR)
        x[o: o + len(c)] += c * rng.uniform(0.15, 0.4)
    return reverb(x, 0.35)


def SFX_stinger():
    """penutup: hit + akor terang + kilau"""
    d = 2.4
    x = np.zeros((int(d * SR), 2))
    h = SFX_bass_hit()
    x[: len(h)] += h[: len(x)] * 0.8
    for f in [523.25, 659.25, 783.99, 1046.5, 1318.5]:
        b = st(bell(f, 2.0, dec=0.7) * 0.15)
        x[: len(b)] += b[: len(x)]
    sp = SFX_sparkle_rise()
    o = int(0.1 * SR)
    x[o: o + len(sp)] += sp[: len(x) - o] * 0.6
    return reverb(x, 0.3)


# --------------------------------------------------------------- SFX tambahan (video mata panda)
def SFX_alarm():
    """weker dua lonceng: palu bergetar cepat"""
    d = 0.75
    x = np.zeros(int(d * SR))
    for k in range(int(d / 0.036)):
        f = 2350 if k % 2 else 2950
        b = bell(f, 0.12, partials=((1, 1), (2.4, 0.35), (4.1, 0.15)), dec=0.04)
        o = int(k * 0.036 * SR)
        x[o: o + len(b)] += b[: len(x) - o] * 0.35
    return reverb(st(x * adsr(len(x), 0.005, 0.2), 1), 0.25)


def SFX_ff():
    """tombol fast-forward: dua tik cepat + desir naik"""
    x = ov(whoosh(0.3, 1200, 7000, 0.7) * 0.5, _click(3500, 0.012) * 0.8)
    c = st(_click(4200, 0.012) * 0.8)
    o = int(0.07 * SR)
    x[o: o + len(c)] += c
    return reverb(x, 0.15)


def SFX_pillow():
    """kepala jatuh ke bantal: thump empuk + desah kain"""
    s, _ = sweep_sine(120, 55, 0.35)
    th = s * env(len(s), 0.004, 0.09)
    cl = flt(flt(noise(0.35), 300, "high"), 2200) * adsr(int(0.35 * SR), 0.03, 0.2) * 0.35
    return reverb(ov(th, cl), 0.15)


def SFX_snore():
    """dengkur lembut lucu: napas berdesir + dengung rendah"""
    d = 0.75
    t = tt(d)
    n = flt(flt(noise(d), 200, "high"), 1400) * np.sin(np.pi * t / d) ** 2
    f = 95 + 15 * np.sin(2 * np.pi * 3 * t)
    buzz = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.15
    buzz = flt(buzz, 700) * np.sin(np.pi * t / d) ** 3
    return reverb(st(n * 0.6 + buzz, 1), 0.2)


def SFX_zzz():
    """Zzz kartun: tiga nada turun lembut"""
    x = np.zeros(int(0.7 * SR))
    for k, f in enumerate([1568, 1318.5, 1046.5]):
        b = bell(f, 0.4, partials=((1, 1), (2, 0.1)), dec=0.12) * 0.3
        o = int(k * 0.11 * SR)
        x[o: o + len(b)] += b[: len(x) - o]
    return reverb(x, 0.35)


def SFX_blink():
    """kedip/bangun: tik kecil naik"""
    return reverb(np.concatenate([_pop(700, 1500, 0.05), np.zeros(int(0.2 * SR))]) * 0.7, 0.2)


def SFX_yawn():
    """menguap (sintesis, bukan suara manusia): desir formant turun"""
    d = 0.9
    t = tt(d)
    fc = 900 * (0.45) ** (t / d)
    x = svf_bp(noise(d), fc + 300, 4.0) * np.sin(np.pi * t / d) ** 1.5
    return reverb(st(norm(x) * 0.5, 1), 0.3)


def SFX_puzzle():
    """kepingan puzzle mengunci: klik kayu + thock"""
    c = flt(flt(noise(0.02), 800, "high"), 4000) * env(int(0.02 * SR), 0.0003, 0.004)
    t = tt(0.12)
    r = np.sin(2 * np.pi * 480 * t) * np.exp(-t / 0.025) * 0.6 + np.sin(2 * np.pi * 1210 * t) * np.exp(-t / 0.012) * 0.3
    x = np.zeros(int(0.25 * SR))
    x[: len(c)] += c
    o = int(0.015 * SR)
    x[o: o + len(r)] += r
    return reverb(x, 0.15)


def SFX_pulse():
    """denyut pembuluh darah: lub-dub lembut"""
    x = np.zeros(int(0.7 * SR))
    for o, f, a in ((0, 70, 1.0), (0.18, 60, 0.7)):
        s, _ = sweep_sine(f * 1.6, f, 0.2)
        b = s * env(len(s), 0.004, 0.06) * a
        i = int(o * SR)
        x[i: i + len(b)] += b
    return reverb(x, 0.15)


def SFX_lamp():
    """lampu menyala: klik sakelar + dengung hangat"""
    c = _click(2800, 0.015)
    t = tt(0.7)
    h = (np.sin(2 * np.pi * 220 * t) + 0.4 * np.sin(2 * np.pi * 440 * t)) * adsr(len(t), 0.05, 0.4) * 0.12
    x = np.zeros(len(t))
    x[: len(c)] += c
    return reverb(x + h, 0.3)


def SFX_ice():
    """es batu berdenting di kantong kompres"""
    x = np.zeros(int(0.6 * SR))
    for k in range(4):
        f = rng.uniform(2600, 4200)
        b = bell(f, 0.3, partials=((1, 1), (2.7, 0.3), (5.1, 0.12)), dec=0.06) * rng.uniform(0.25, 0.45)
        o = int((k * 0.06 + rng.uniform(0, 0.02)) * SR)
        x[o: o + len(b)] += b[: len(x) - o]
    sl = flt(noise(0.15), 2500, "high") * env(int(0.15 * SR), 0.002, 0.04) * 0.2
    x[: len(sl)] += sl
    return reverb(x, 0.25)


def SFX_frost():
    """uap dingin: desis tinggi berkilau"""
    d = 1.0
    t = tt(d)
    n = flt(noise(d), 5000, "high") * np.sin(np.pi * t / d) ** 2 * 0.25
    return reverb(ov(st(n, 1), SFX_shimmer()[: int(d * SR)] * 0.5), 0.3)


def SFX_squeeze():
    """tube ditekan: desis krim + plop kecil"""
    d = 0.4
    t = tt(d)
    fc = 600 + 1200 * (t / d)
    x = svf_bp(noise(d), fc, 6.0) * adsr(len(t), 0.03, 0.12)
    x = norm(x, 0.5)
    p = _pop(500, 220, 0.06) * 0.5
    o = int(0.3 * SR)
    x[o: o + len(p)] += p[: len(x) - o]
    return reverb(x, 0.15)


def SFX_dab():
    """tepuk jari (dab) krim: tap lembut basah"""
    s, _ = sweep_sine(420, 200, 0.05)
    x = s * env(len(s), 0.001, 0.015) * 0.6
    n = flt(flt(noise(0.05), 900, "high"), 4000) * env(int(0.05 * SR), 0.001, 0.01) * 0.4
    x[: len(n)] += n
    return np.concatenate([x, np.zeros(int(0.1 * SR))])


def SFX_squeak():
    """mainan panda berdecit"""
    d = 0.22
    t = tt(d)
    f = 1500 + 700 * np.sin(np.pi * t / d)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / d) * 0.6
    return reverb(x, 0.2)


def midi(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def pad_chord(notes, d):
    t = tt(d)
    x = np.zeros(len(t))
    for m in notes:
        f = midi(m)
        for det in (-0.12, 0.0, 0.12):
            ff = f * 2 ** (det / 12)
            x += (np.sin(2 * np.pi * ff * t) + 0.25 * np.sin(4 * np.pi * ff * t)) / 3
    x = flt(x, 1800) * adsr(len(t), 0.4, 0.5)
    return x / len(notes)


def kick():
    s, _ = sweep_sine(120, 45, 0.35)
    return s * env(len(s), 0.001, 0.09)


def hat():
    return flt(noise(0.05), 7000, "high") * env(int(0.05 * SR), 0.0005, 0.012)


def make_music():
    L = N
    pad = np.zeros(L)
    arp = np.zeros(L)
    drm = np.zeros(L)
    # Fmaj7 - Am7 - Dm7 - Bbmaj7 (hangat, "clean beauty")
    prog = MU["prog"]
    bar = BEAT * 4
    nb = int(np.ceil(D["end"] / bar)) + 1
    for b in range(nb):
        ch = prog[b % 4]
        t0 = b * bar
        p = pad_chord(ch, bar + 0.6)
        i = int(t0 * SR)
        j = min(L, i + len(p))
        if i < L:
            pad[i:j] += p[: j - i]
        # arpeggio 8th notes
        seq = [ch[0] + 12, ch[1] + 12, ch[2] + 12, ch[3] + 12, ch[2] + 12, ch[1] + 12, ch[2] + 24, ch[3] + 12]
        for k, m in enumerate(seq):
            ts = t0 + k * BEAT / 2
            i = int(ts * SR)
            if i >= L:
                break
            n = bell(midi(m), 0.6, partials=((1, 1), (2, 0.15), (3, 0.05)), dec=0.18) * (0.5 if k % 2 else 0.7)
            j = min(L, i + len(n))
            arp[i:j] += n[: j - i]
        for k in range(4):
            ts = t0 + k * BEAT
            i = int(ts * SR)
            if i >= L:
                break
            if k in (0, 2):
                kk = kick()
                j = min(L, i + len(kk))
                drm[i:j] += kk[: j - i]
            for h in (0, 0.5):
                ih = int((ts + h * BEAT) * SR)
                hh = hat() * (0.35 if h else 0.2)
                jh = min(L, ih + len(hh))
                if ih < L:
                    drm[ih:jh] += hh[: jh - ih]
    t = np.arange(L) / SR
    # struktur: intro tanpa drum -> drum masuk di "Tahukah" -> hening di "Salah!" -> penuh di solusi
    drum_g = np.interp(t, [0, MU["drums_in"] - 0.5, MU["drums_in"], 1e9], [0, 0, 1, 1])
    arp_g = np.interp(t, [0, 1.0, MU["lift"] - 0.2, MU["lift"], 1e9], [0.5, 0.6, 0.6, 1.0, 1.0])
    music = pad * 0.55 + arp * 0.22 * arp_g + drm * 0.45 * drum_g
    # Salah! -> musik putus total, kembali pelan saat "Eksfoliasi" (filter dibuka)
    gate = np.interp(t, [MU["gate"][0] - 0.08, MU["gate"][0] - 0.02, MU["gate"][1] + 0.1, MU["gate"][1] + 1.2],
                     [1, 0, 0, 1])
    # akhir: fade out
    gate *= np.interp(t, [D["end"] - 2.0, D["end"] - 0.1], [1, 0])
    music = music * gate
    return st(music, 1)


def load_bgm(path, start=None):
    start = D.get("bgm_start", 0.55) if start is None else start
    """backsound dari file (MP3/WAV) -> stereo 48 kHz, dipotong sepanjang video"""
    import subprocess
    raw = subprocess.run(
        ["ffmpeg", "-loglevel", "error", "-ss", str(start), "-i", path, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
        check=True, capture_output=True,
    ).stdout
    x = np.frombuffer(raw, dtype=np.float32).astype(np.float64).reshape(-1, 2)
    if len(x) < N:  # loop bila lagu lebih pendek
        x = np.concatenate([x] * (N // len(x) + 1))
    x = x[:N]
    t = np.arange(N) / SR
    gate = np.interp(t, [0, 0.4], [0, 1])
    # "Salah!" -> backsound berhenti sejenak biar hentakannya terasa
    gate *= np.interp(t, [MU["gate"][0] - 0.08, MU["gate"][0] - 0.02, MU["gate"][1] + 0.1, MU["gate"][1] + 1.2], [1, 0, 0, 1])
    gate *= np.interp(t, [D["end"] - 2.5, D["end"] - 0.1], [1, 0])
    return x * gate[:, None]


# =============================================================== mix
BGM = os.path.join(ROOT, D.get("bgm", "assets/edu_bgm.mp3"))  # opsional; tanpa file ini -> musik sintesis bebas hak cipta
BGM_LEVEL = D.get("bgm_level", 0.10)  # puncak backsound file (kecil, biar VO jelas)
TARGET_DB = -17.0  # RMS bagian bersuara (dBFS)
SYNTH_LEVEL = 0.13  # puncak musik sintesis (~ -34 dB RMS, sama kecilnya)


def main():
    src = os.path.join(ROOT, D.get("vo", "assets/edu_vo.wav"))
    with wave.open(src) as w:
        sr0 = w.getframerate()
        ch = w.getnchannels()
        vo = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64) / 32768
    if ch == 2:
        vo = vo.reshape(-1, 2).mean(1)
    if sr0 != SR:
        g = np.gcd(sr0, SR)
        vo = resample_poly(vo, SR // g, sr0 // g)
    vo = flt(vo, 80, "high")
    vo = norm(vo, 0.9)
    v = np.zeros(N)
    v[: min(N, len(vo))] = vo[:N]

    # envelope suara -> ducking musik
    e = np.sqrt(np.maximum(0, flt(v ** 2, 8)))
    e = np.convolve(np.abs(e), np.ones(int(0.25 * SR)) / int(0.25 * SR), "same")
    e = e / (e.max() + 1e-9)
    duck = 1 - D.get("duck", 0.55) * np.clip(e * 4, 0, 1)

    if os.path.exists(BGM):
        music = norm(load_bgm(BGM), BGM_LEVEL) * duck[:, None]
    else:
        music = norm(make_music(), SYNTH_LEVEL) * duck[:, None]

    bus = np.zeros((N, 2))
    cache = {}
    for c in D["sfx"]:
        name = c["n"]
        if name not in cache or name in ("bubble", "stack", "crackle"):
            cache[name] = globals()["SFX_" + name]()
        x = st(cache[name])
        x = norm(x, 1.0) * 10 ** (c["db"] / 20)
        p = (c["pan"] + 1) / 2
        x = x * np.array([np.cos(p * np.pi / 2), np.sin(p * np.pi / 2)]) * 1.41
        i = int(max(0, c["t"]) * SR)
        j = min(N, i + len(x))
        if i < N:
            bus[i:j] += x[: j - i]
    bus *= 0.55

    mix = st(v) * 1.0 + music + bus
    # loudness: RMS bagian bersuara -> target (~ -14 LUFS), lalu limiter lembut
    blk = int(0.4 * SR)
    m = mix.mean(1)
    r = np.array([np.sqrt((m[i:i + blk] ** 2).mean()) for i in range(0, len(m) - blk, blk)])
    loud = np.sqrt((r[r > 10 ** (-40 / 20)] ** 2).mean())
    mix = mix * (10 ** (TARGET_DB / 20) / loud)
    mix = np.tanh(mix / 0.89) * 0.89
    out = os.path.join(ROOT, "public", D.get("audio", "edu_audio.wav"))
    with wave.open(out, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((mix * 32767).astype(np.int16).tobytes())
    print("->", out, f"{N / SR:.2f} dtk, {len(D['sfx'])} SFX, {len(cache)} jenis")


if __name__ == "__main__":
    main()
