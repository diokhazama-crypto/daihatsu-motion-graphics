"""Siapkan aset video edukasi "Wajah Kusam" (EdukasiKusam).

  python3 scripts/prep_edukasi.py <voiceover.wav>

Hasil:
  public/edukasi_vo.wav      voiceover (48 kHz mono)
  src/edukasi_mouth.json     buka-tutup mulut tokoh per frame (lip sync dari volume suara)
  public/sfx/*.wav           efek suara kecil (pop, tap, ding, buzz, whoosh) buatan sendiri

Subtitle per kata ada di src/edukasi_captions.json (hasil transkrip Whisper, sudah dikoreksi manual).
"""
import json, subprocess, sys, wave
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
FPS = 30
SR = 48000


def load(path):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(path), "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
                         check=True, capture_output=True).stdout
    return np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768


def save(path, x):
    path.parent.mkdir(parents=True, exist_ok=True)
    x = np.clip(x, -1, 1)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype(np.int16).tobytes())


def mouth(x):
    hop = SR // FPS
    n = int(np.ceil(len(x) / hop))
    rms = np.array([np.sqrt(np.mean(x[i * hop:(i + 1) * hop] ** 2) + 1e-12) for i in range(n)])
    db = 20 * np.log10(rms)
    v = np.clip((db + 45) / 27, 0, 1)          # -45 dB tertutup, -18 dB terbuka penuh
    out, prev = [], 0.0
    for t in v:                                 # buka cepat, tutup sedikit lebih pelan
        prev = t if t > prev else prev * 0.45 + t * 0.55
        out.append(round(float(prev), 2))
    return out


def env(n, a, d):
    t = np.arange(n) / SR
    return (1 - np.exp(-t / a)) * np.exp(-t / d)


def sfx():
    rng = np.random.default_rng(7)
    t = lambda s: np.arange(int(SR * s)) / SR
    out = {}
    # pop: sinus turun cepat
    tt = t(0.12); f = 900 * np.exp(-tt * 28) + 260
    out["pop"] = 0.6 * np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(tt), 0.002, 0.04)
    # tap: klik pendek
    tt = t(0.05); out["tap"] = 0.5 * (rng.standard_normal(len(tt)) * env(len(tt), 0.0005, 0.006) + np.sin(2 * np.pi * 1800 * tt) * env(len(tt), 0.001, 0.01))
    # ding: dua nada bel
    tt = t(0.9); out["ding"] = 0.35 * (np.sin(2 * np.pi * 1318 * tt) + 0.6 * np.sin(2 * np.pi * 1975 * tt)) * env(len(tt), 0.003, 0.3)
    # buzz: salah
    tt = t(0.45); sq = np.sign(np.sin(2 * np.pi * 140 * tt)) * 0.5 + np.sin(2 * np.pi * 143 * tt) * 0.5
    out["buzz"] = 0.28 * sq * env(len(tt), 0.005, 0.25)
    # whoosh: noise disapu
    tt = t(0.45); nz = rng.standard_normal(len(tt))
    k = np.exp(-((tt - 0.2) / 0.11) ** 2)
    sm = np.convolve(nz, np.ones(18) / 18, mode="same")
    out["whoosh"] = 0.5 * (sm * k)
    # sparkle: arpeggio naik
    sp = np.zeros(int(SR * 0.8))
    for i, fr in enumerate([1568, 2093, 2637, 3136]):
        s0 = int(i * 0.07 * SR); tt = t(0.5)
        seg = np.sin(2 * np.pi * fr * tt) * env(len(tt), 0.002, 0.12) * 0.22
        sp[s0:s0 + len(seg)] += seg[: len(sp) - s0]
    out["sparkle"] = sp
    for k, v in out.items():
        save(ROOT / "public" / "sfx" / f"{k}.wav", v)


if __name__ == "__main__":
    x = load(sys.argv[1])
    save(ROOT / "public" / "edukasi_vo.wav", x)
    m = mouth(x)
    (ROOT / "src" / "edukasi_mouth.json").write_text(json.dumps({"fps": FPS, "frames": len(m), "mouth": m}))
    sfx()
    print("ok:", len(x) / SR, "detik,", len(m), "frame")
