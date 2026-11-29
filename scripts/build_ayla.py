"""Versi 4 - AylaShowroom: gaya transisi ala video referensi (flash, whip, RGB glitch,
zoom blur, warp, light leak, light burn, flash oranye), dikunci ke lagu MP3.

Lagu: assets/ayla_song.mp3 (14,4 dtk, 150 BPM -> 1 ketukan = 0,4 dtk = 12 frame).
  ketukan 1      hantaman bass pertama  -> flash ke judul
  ketukan 1-16   bagian tenang          -> detail Ayla hitam, potong tiap 2 ketukan
  ketukan 17     DROP (bass tiap 4 ketukan: 17, 21, 25, 29, 33) -> Ayla merah
  ketukan 29     penutup / CTA
Menghasilkan:
  src/ayla.json          timeline shot + teks (dalam frame)
  public/ayla_music.wav  lagu MP3 + efek suara transisi tipis
Jalankan: python3 scripts/build_ayla.py [lagu.mp3]
"""
import json
import os
import subprocess
import sys
import wave

import numpy as np
from scipy.signal import butter, sosfilt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FPS = 30
BPM = 150
BEAT_F = 12  # frame per ketukan
SONG = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "assets", "ayla_song.mp3")
SFX_GAIN = 0.35  # efek suara di bawah lagu

# (ketukan_mulai, klip, transisi_masuk, rate, ekstra)
# transisi: fadein | flash | whip | rgb | zoom | warp | burn | colorflash | leak | whiprgb
SHOTS = [
    (0, "ayla_blk_hero", "fadein", 1.0, {"bw": 1}),
    (1, "ayla_red_wide", "flash", 0.9, {}),
    # bagian tenang: detail Ayla hitam tiap 2 ketukan
    (5, "ayla_blk_headlamp", "whip", 1.0, {"bw": 1}),
    (7, "ayla_blk_wheel", "whip", 1.0, {"bw": 1}),
    (9, "ayla_blk_mirror", "whip", 1.0, {"bw": 1}),
    (11, "ayla_blk_handle", "warp", 1.0, {"bw": 1}),
    (13, "ayla_blk_front", "rgb", 1.0, {"bw": 1}),
    # DROP: Ayla merah, potong tiap 2 ketukan
    (17, "ayla_red_front", "burn", 1.0, {}),
    (19, "ayla_red_rear", "colorflash", 1.0, {}),
    (21, "ayla_blk_tail", "zoom", 1.0, {"bw": 1}),
    (23, "ayla_red_side", "leak", 1.0, {}),
    (25, "ayla_red_door", "whiprgb", 1.0, {}),
    (27, "ayla_red_dash", "zoom", 0.7, {}),
    # penutup
    (29, "ayla_red_wide", "flash", 0.9, {"end": 1}),
]
TOTAL_BEATS = 36

# (ketukan_mulai, ketukan_selesai, gaya, data)
TEXTS = [
    (1.2, 4.9, "title", {"top": "ALL NEW", "main": "AYLA", "sub": "DAIHATSU"}),
    (13.2, 16.9, "spec", {"a": "1.2 R CVT", "b": "Ultra Black Solid"}),
    (17.3, 20.9, "spec", {"a": "Tampil", "b": "Lebih Berani"}),
    (29.3, 36, "end", {"top": "DAIHATSU", "main": "AYLA", "cta": "Test drive di dealer Daihatsu terdekat"}),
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


def load_song(N):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", SONG, "-ac", "2", "-ar", str(SR), "-f", "s16le", "-"],
                         check=True, capture_output=True).stdout
    st = np.frombuffer(raw, dtype=np.int16).reshape(-1, 2).astype(float) / 32768
    out = np.zeros((N, 2))
    n = min(N, len(st))
    out[:n] = st[:n]
    return out


def build_audio(data):
    tot = data["durationInFrames"] / FPS
    N = int(tot * SR)
    song = load_song(N)
    sfx = np.zeros(N)
    for s in data["shots"]:
        t = s["f"] / FPS
        k = s["in"]
        if k in ("flash", "burn", "colorflash"):
            place(sfx, impact(), t, 0.8)
        if k in ("whip", "whiprgb", "zoom", "warp"):
            place(sfx, whoosh(0.4, up=k != "zoom"), t - 0.22, 0.9)
        if k in ("rgb", "whiprgb"):
            place(sfx, glitch(), t - 0.05, 0.7)
        if k == "leak":
            place(sfx, shimmer(0.9), t - 0.35, 1.0)
    sfx = flt(sfx, "high", 30) * SFX_GAIN
    mix = song + sfx[:, None]
    tv = np.arange(N) / SR
    mix *= np.clip((tot - tv) / 0.6, 0, 1)[:, None]  # rapikan ujung
    peak = np.max(np.abs(mix))
    if peak > 0.97:
        mix *= 0.97 / peak
    out = os.path.join(ROOT, "public", data["music"])
    with wave.open(out, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((mix * 32767).astype(np.int16).tobytes())
    print("ok", out, f"{N / SR:.2f} dtk")


if __name__ == "__main__":
    d = build_json()
    print("ok src/ayla.json", d["durationInFrames"], "frame")
    build_audio(d)
