"""Versi 4 - AylaShowroom: gaya transisi ala video referensi (flash, whip, RGB glitch,
zoom blur, warp, light leak, light burn, flash warna).

Menghasilkan:
  src/ayla.json          timeline shot + teks (dalam frame)
  public/ayla_music.wav  musik 120 BPM + efek suara transisi (disintesis, bebas hak cipta)

120 BPM @ 30 fps -> 1 ketukan = 15 frame, 1 bar = 60 frame = 2 detik.
Jalankan: python3 scripts/build_ayla.py
"""
import json
import os
import wave

import numpy as np
from scipy.signal import butter, sosfilt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FPS = 30
BPM = 120
BEAT_F = 15  # frame per ketukan

# (ketukan_mulai, klip, transisi_masuk, rate, ekstra)
# transisi: fadein | flash | whip | rgb | zoom | warp | burn | colorflash | leak | whiprgb
SHOTS = [
    (0, "ayla_red_wide", "fadein", 0.9, {}),
    # bagian 1: detail Ayla hitam, cepat (tiap 2 ketukan)
    (8, "ayla_blk_headlamp", "flash", 1.0, {"bw": 1}),
    (10, "ayla_blk_wheel", "whip", 1.0, {"bw": 1}),
    (12, "ayla_blk_mirror", "whip", 1.0, {"bw": 1}),
    (14, "ayla_blk_handle", "whip", 1.0, {"bw": 1}),
    # bagian 2: Ayla hitam, tiap bar
    (16, "ayla_blk_front", "rgb", 0.65, {"bw": 1}),
    (24, "ayla_blk_interior", "zoom", 1.0, {"bw": 1}),
    (28, "ayla_blk_gear", "warp", 0.65, {"bw": 1}),
    (32, "ayla_blk_tail", "zoom", 1.0, {"bw": 1}),
    (36, "ayla_blk_badge", "whip", 1.0, {"bw": 1}),
    # bagian 3: Ayla merah di showroom
    (40, "ayla_red_front", "burn", 1.0, {}),
    (44, "ayla_red_rear", "colorflash", 1.0, {}),
    (48, "ayla_red_side", "zoom", 1.0, {}),
    (52, "ayla_red_door", "leak", 1.0, {}),
    (56, "ayla_red_dash", "whiprgb", 0.6, {}),
    (60, "ayla_blk_hero", "zoom", 1.0, {"bw": 1}),
    # penutup
    (64, "ayla_red_wide", "flash", 0.9, {"end": 1}),
]
TOTAL_BEATS = 72

# (ketukan_mulai, ketukan_selesai, gaya, data)
TEXTS = [
    (0.8, 7.4, "title", {"top": "ALL NEW", "main": "AYLA", "sub": "DAIHATSU"}),
    (16.6, 23.4, "spec", {"a": "1.2 R CVT", "b": "Ultra Black Solid"}),
    (40.6, 43.5, "spec", {"a": "Tampil", "b": "Lebih Berani"}),
    (64.6, 72, "end", {"top": "DAIHATSU", "main": "AYLA", "cta": "Test drive di dealer Daihatsu terdekat"}),
]


def f(beat):
    return int(round(beat * BEAT_F))


def build_json():
    shots = []
    for i, (b, clip, tr, rate, ex) in enumerate(SHOTS):
        nb = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else TOTAL_BEATS
        shots.append({"f": f(b), "d": f(nb) - f(b), "clip": clip, "in": tr, "rate": rate, **ex})
    texts = [{"f": f(a), "d": f(b) - f(a), "style": s, **d} for a, b, s, d in TEXTS]
    data = {"fps": FPS, "durationInFrames": f(TOTAL_BEATS), "music": "ayla_music.wav",
            "shots": shots, "texts": texts}
    with open(os.path.join(ROOT, "src", "ayla.json"), "w") as fh:
        json.dump(data, fh, indent=1)
    return data


# ------------------------------------------------------------------ audio
SR = 44100
BEAT = 60 / BPM
rng = np.random.default_rng(7)


def tt(d):
    return np.arange(int(d * SR)) / SR


def flt(x, kind, fc):
    return sosfilt(butter(2, fc, btype=kind, fs=SR, output="sos"), x)


def place(tr, sig, t, g=1.0):
    i = int(t * SR)
    if i < 0:
        sig, i = sig[-i:], 0
    n = min(len(sig), len(tr) - i)
    if n > 0:
        tr[i:i + n] += sig[:n] * g


def hz(m):
    return 440 * 2 ** ((m - 69) / 12)


def env(n, a=0.005, r=0.2):
    t = np.arange(n) / SR
    e = np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / r)
    return e


def kick():
    t = tt(0.45)
    fr = 50 + 110 * np.exp(-t * 28)
    s = np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t * 7)
    s += flt(rng.standard_normal(len(t)), "high", 3000) * np.exp(-t * 120) * 0.15
    return np.tanh(s * 1.6) * 0.8


def snare():
    t = tt(0.3)
    n = flt(rng.standard_normal(len(t)), "band", [1500, 7000]) * np.exp(-t * 16)
    b = np.sin(2 * np.pi * 190 * t) * np.exp(-t * 25)
    return (n * 0.6 + b * 0.5) * 0.7


def hat(open_=False):
    t = tt(0.25 if open_ else 0.06)
    return flt(rng.standard_normal(len(t)), "high", 8000) * np.exp(-t * (14 if open_ else 70)) * 0.25


def saw(fr, t, voices=5, det=0.18):
    out = np.zeros_like(t)
    for v in range(voices):
        d = 1 + (v - voices // 2) * det / 100
        ph = rng.random()
        out += 2 * ((t * fr * d + ph) % 1) - 1
    return out / voices


def bass_note(m, d):
    t = tt(d)
    s = saw(hz(m), t, 2, 0.1) + 0.6 * np.sin(2 * np.pi * hz(m - 12) * t)
    s = flt(s, "low", 500)
    return np.tanh(s * 1.4) * env(len(t), 0.004, d * 0.7) * 0.45


def stab(ms, d=0.22):
    t = tt(d)
    s = sum(saw(hz(m), t) for m in ms) / len(ms)
    s = flt(s, "low", 3200)
    return s * env(len(t), 0.003, d * 0.5) * 0.35


def pad(ms, d, fc=1200):
    t = tt(d)
    s = sum(saw(hz(m), t, 5, 0.3) for m in ms) / len(ms)
    s = flt(s, "low", fc)
    a = np.minimum(1, t / 0.6) * np.minimum(1, (d - t) / 0.6)
    return s * a * 0.22


def whoosh(d=0.5, up=True):
    t = tt(d)
    n = rng.standard_normal(len(t))
    # sweep filter: proses per blok
    out = np.zeros_like(n)
    blk = 1024
    for i in range(0, len(n), blk):
        p = i / len(n)
        fc = 400 + (6000 if up else 2500) * (p if up else 1 - p)
        out[i:i + blk] = flt(n[i:i + blk + 0], "band", [max(100, fc * 0.6), fc * 1.4])[:len(out[i:i + blk])]
    shape = np.sin(np.pi * np.clip(t / d, 0, 1)) ** 2
    return out * shape * 0.5


def impact():
    t = tt(1.6)
    b = np.sin(2 * np.pi * (40 + 60 * np.exp(-t * 10)) * t) * np.exp(-t * 2.5)
    n = flt(rng.standard_normal(len(t)), "low", 2500) * np.exp(-t * 6) * 0.5
    return np.tanh((b + n) * 1.3) * 0.7


def riser(d):
    t = tt(d)
    n = rng.standard_normal(len(t))
    out = np.zeros_like(n)
    blk = 2048
    for i in range(0, len(n), blk):
        fc = 300 + 7000 * (i / len(n)) ** 2
        out[i:i + blk] = flt(n[i:i + blk], "band", [fc * 0.7, fc * 1.3])
    return out * (t / d) ** 2 * 0.35


def glitch(d=0.35):
    t = tt(d)
    s = np.sign(np.sin(2 * np.pi * 220 * t * (1 + 3 * (rng.random(len(t)) > 0.97))))
    gate = (np.floor(t * 40) % 2).astype(float)
    n = flt(rng.standard_normal(len(t)), "high", 2000)
    return (s * 0.25 + n * 0.3) * gate * np.exp(-t * 4) * 0.6


def shimmer(d=1.0):
    t = tt(d)
    s = sum(np.sin(2 * np.pi * hz(m) * t) for m in (84, 88, 91, 96)) / 4
    return s * np.sin(np.pi * t / d) ** 2 * 0.2


def build_audio(data):
    total = data["durationInFrames"] / FPS + 0.5
    N = int(total * SR)
    drums, music, sfx = np.zeros(N), np.zeros(N), np.zeros(N)
    # progresi A minor: Am F C G (1 bar per akor)
    prog = [(57, [69, 72, 76]), (53, [65, 69, 72]), (48, [64, 67, 72]), (55, [67, 71, 74])]
    bars = TOTAL_BEATS // 4
    for bar in range(bars):
        t0 = bar * 4 * BEAT
        root, ch = prog[bar % 4]
        intro, outro = bar < 2, bar >= 16
        breakdown = bar in (10,)  # tarik napas sebelum bagian merah
        place(music, pad([m - 12 for m in ch], 4 * BEAT + 0.6, 900 if intro else 1600), t0, 1.0)
        if intro:
            for b in range(4):
                place(drums, hat(), t0 + b * BEAT + BEAT / 2, 0.6)
            continue
        if outro:
            if bar == 16:
                place(drums, kick(), t0, 1.0)
            continue
        for b in range(4):
            tb = t0 + b * BEAT
            if not breakdown:
                place(drums, kick(), tb, 1.0)
            if b in (1, 3):
                place(drums, snare(), tb, 0.8 if not breakdown else 0.4)
            place(drums, hat(), tb + BEAT / 2, 0.8)
            place(drums, hat(), tb + BEAT / 4, 0.3)
            place(drums, hat(), tb + 3 * BEAT / 4, 0.3)
            # bass oktaf ala 8th
            if not breakdown:
                place(music, bass_note(root - 12, BEAT / 2 * 0.9), tb, 1.0)
                place(music, bass_note(root, BEAT / 2 * 0.9), tb + BEAT / 2, 0.8)
        # stab sinkop
        if not breakdown:
            for off in (0, 0.75, 1.5, 2.5, 3.25):
                place(music, stab(ch), t0 + off * BEAT, 1.0 if bar >= 11 else 0.75)
    # riser sebelum drop & sebelum bagian merah & penutup
    place(sfx, riser(4 * BEAT), 0 * BEAT + 4 * BEAT, 0.9)       # beat 4-8
    place(sfx, riser(4 * BEAT), 36 * BEAT, 1.0)                 # beat 36-40
    place(sfx, riser(2 * BEAT), 62 * BEAT, 0.8)
    # SFX per transisi
    for s in data["shots"]:
        t = s["f"] / FPS
        k = s["in"]
        if k in ("flash", "burn", "colorflash"):
            place(sfx, impact(), t, 0.9)
        if k in ("whip", "whiprgb", "zoom", "warp"):
            place(sfx, whoosh(0.45, up=k != "zoom"), t - 0.25, 0.8)
        if k in ("rgb", "whiprgb"):
            place(sfx, glitch(), t - 0.05, 0.7)
        if k == "leak":
            place(sfx, shimmer(1.2), t - 0.4, 1.0)
    mix = drums * 0.9 + music * 0.8 + sfx * 0.9
    mix = flt(mix, "high", 25)
    # fade out 1 dtk terakhir
    tot = data["durationInFrames"] / FPS
    tv = np.arange(N) / SR
    mix *= np.clip((tot - tv) / 1.5, 0, 1)
    mix = np.tanh(mix * 1.2) / np.tanh(1.2)
    mix /= max(1e-6, np.max(np.abs(mix))) / 0.89
    st = np.stack([mix, mix], 1)
    # sedikit stereo: delay kecil pada kanal kanan untuk musik
    out = os.path.join(ROOT, "public", data["music"])
    with wave.open(out, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((st * 32767).astype(np.int16).tobytes())
    print("ok", out, f"{N / SR:.1f} dtk")


if __name__ == "__main__":
    d = build_json()
    print("ok src/ayla.json", d["durationInFrames"], "frame")
    build_audio(d)
