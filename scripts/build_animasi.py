"""Susun src/animasi/data.json + public/animasi_audio.wav untuk GranMaxAnimasi.

Edit NASKAH di bawah, lalu: python3 scripts/build_animasi.py
Narasi (opsional): taruh assets/voice/1.mp3 ... 9.mp3 (satu file per kalimat).
Durasi tiap adegan otomatis mengikuti panjang file narasi dan musik dikecilkan.
Butuh numpy + ffmpeg.
"""
import json, os, subprocess, wave
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FPS, SR = 60, 44100
# (adegan, judul, judul miring, narasi)
NASKAH = [
    ("ramai", "USAHA RAMAI,", "ongkos bikin pusing?!", "Usaha makin ramai, tapi ongkos angkut bikin pusing?"),
    ("sewa", "Sewa terus,", "untungnya lewat.", "Sewa mobil terus, bolak-balik, untungnya lewat begitu saja."),
    ("kenalan", "Tenang,", "ada partnernya.", "Tenang. Saatnya punya partner sendiri: Daihatsu Gran Max!"),
    ("bak", "01  Bak luas", "Sekali jalan, muat banyak", "Baknya luas dan rata, sekali jalan muat banyak."),
    ("mesin", "02  Mesin 1.5L", "Siap kerja tiap hari", "Mesinnya satu koma lima liter, siap kerja setiap hari."),
    ("kabin", "03  Kabin nyaman", "AC & power steering", "Kabinnya nyaman, ada AC dan power steering."),
    ("van", "Butuh tertutup?", "Ada Blind Van", "Butuh kargo tertutup? Ada juga Blind Van."),
    ("dompet", "Dagangan laris,", "dompet kok tipis?!", "Jangan sampai dagangan laris, tapi untung habis di ongkos."),
    ("cta", "PROMO", "Akhir Tahun", "DP ringan, angsuran bersahabat. Chat Dio Daihatsu sekarang!"),
]
LEAD, TAIL = 0.35, 0.45      # jeda sebelum & sesudah kalimat
END_HOLD = 2.2               # tahan layar kontak


def load(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(float)


def timeline():
    scenes, voices, f = [], [], 0
    for i, (sid, a, b, line) in enumerate(NASKAH):
        words = line.split()
        path = os.path.join(ROOT, "assets", "voice", f"{i + 1}.mp3")
        v = load(path) if os.path.exists(path) else None
        w = np.array([len(x) + 2.2 + (2.5 if x[-1] in ",.?!:" else 0) for x in words], float)
        talk = len(v) / SR if v is not None else w.sum() * 0.058
        edges = np.concatenate([[0], np.cumsum(w) / w.sum()]) * talk + LEAD
        d = LEAD + talk + TAIL + (END_HOLD if i == len(NASKAH) - 1 else 0)
        n = int(round(d * FPS))
        scenes.append({"id": sid, "a": a, "b": b, "f": f, "d": n,
                       "words": [{"w": x, "s": round(edges[k], 3), "e": round(edges[k + 1], 3)} for k, x in enumerate(words)]})
        if v is not None:
            voices.append((f / FPS + LEAD, v))
        f += n
    return scenes, voices, f


# ---------------------------------------------------------------- audio
rng = np.random.default_rng(7)
def tt(d): return np.arange(int(d * SR)) / SR
def hz(m): return 440 * 2 ** ((m - 69) / 12)

def pluck(m, d=0.9):
    t = tt(d); f = hz(m)
    return sum(np.sin(2 * np.pi * f * k * t) * np.exp(-t * (4 + 3.2 * k)) / k ** 1.25 for k in range(1, 7)) * np.minimum(1, t / 0.003)
def marimba(m, d=0.6):
    t = tt(d); f = hz(m)
    return (np.sin(2 * np.pi * f * t) * np.exp(-t * 8) + 0.3 * np.sin(2 * np.pi * f * 3.93 * t) * np.exp(-t * 24)) * np.minimum(1, t / 0.002)
def bass(m, d=0.42):
    t = tt(d); f = hz(m)
    return (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 4) * np.minimum(1, t / 0.006) * np.minimum(1, (d - t) / 0.03)
def kick():
    t = tt(0.28); return np.sin(2 * np.pi * (48 * t + 90 / 32 * (1 - np.exp(-32 * t)))) * np.exp(-t * 13)
def noise(d, lo, hi):
    n = int(d * SR); X = np.fft.rfft(rng.standard_normal(n)); fr = np.fft.rfftfreq(n, 1 / SR)
    X[(fr < lo) | (fr > hi)] = 0; x = np.fft.irfft(X, n); return x / np.abs(x).max()
def clap(): return noise(0.18, 900, 6000) * np.exp(-tt(0.18) * 26)
def shaker(): return noise(0.07, 6000, 14000) * np.sin(np.pi * tt(0.07) / 0.07) ** 2
def whoosh(): t = tt(0.5); return noise(0.5, 300, 4500) * np.sin(np.pi * t / 0.5) ** 3
def pop(m=76):
    t = tt(0.13); return np.sin(2 * np.pi * (hz(m) * t + 900 * t ** 2)) * np.exp(-t * 30)
def ding():
    t = tt(1.0); return sum(np.sin(2 * np.pi * f * t) * np.exp(-t * k) for f, k in ((1568, 5), (2093, 6), (3136, 9))) / 3
def thud(): t = tt(0.25); return np.sin(2 * np.pi * (95 * t - 90 * t ** 2)) * np.exp(-t * 18) + 0.3 * noise(0.25, 80, 900) * np.exp(-t * 30)
def horn():
    t = tt(0.16); e = np.minimum(1, t / 0.01) * np.minimum(1, (0.16 - t) / 0.03)
    return sum(np.sin(2 * np.pi * f * k * t) / k for f in (440, 554) for k in (1, 2, 3)) / 4 * e
def down():
    t = tt(0.6); return np.sin(2 * np.pi * (620 * t - 330 * t ** 2 + 0.6 * np.sin(2 * np.pi * 7 * t))) * np.exp(-t * 3.5)


def audio(scenes, voices, frames):
    N = int((frames / FPS + 0.02) * SR)
    mus, sfx, vo = np.zeros((N, 2)), np.zeros((N, 2)), np.zeros(N)
    def put(bus, t, x, g=1.0, pan=0.0):
        i = int(t * SR)
        if i < 0 or i >= N: return
        x = x[: N - i] * g
        bus[i:i + len(x), 0] += x * (1 - max(0, pan)); bus[i:i + len(x), 1] += x * (1 + min(0, pan))
    total = frames / FPS
    beat = 60 / 112
    chords = [(48, (60, 64, 67)), (43, (59, 62, 67)), (45, (60, 64, 69)), (41, (60, 65, 69))]
    mel = [76, None, 79, 76, None, 74, 72, None, 74, None, 79, 74, None, 71, 74, None,
           72, None, 76, 81, None, 79, 76, None, 77, None, 76, 74, None, 72, 74, 76]
    reveal = scenes[2]["f"] / FPS
    dip = (scenes[7]["f"] / FPS, scenes[8]["f"] / FPS)
    k, sh = 0, shaker()
    while k * beat / 2 < total - 1.6:
        t, bar = k * beat / 2, (k // 8) % 4
        root, tri = chords[bar]; e = k % 8
        full = t >= reveal - 0.05 and not (dip[0] < t < dip[1] - 0.1)
        if e in (0, 3, 4, 6, 7):
            for j, m in enumerate(tri): put(mus, t + j * 0.012, pluck(m), 0.10, -0.35)
        if full or k >= 16:
            if e in (0, 3, 4): put(mus, t, bass(root - 12 if e != 3 else root - 5), 0.34)
        if full:
            if e in (0, 4): put(mus, t, kick(), 0.42)
            if e in (2, 6): put(mus, t, clap(), 0.13)
            m = mel[k % 32]
            if m: put(mus, t, marimba(m), 0.17, 0.3)
        put(mus, t, sh, 0.045 if e % 2 else 0.025, 0.4)
        k += 1
    for j, m in enumerate((48, 60, 64, 67, 72, 76)): put(mus, total - 1.5 + j * 0.02, pluck(m, 1.5), 0.16)

    S = {s["id"]: s for s in scenes}
    at = lambda sid, p: (S[sid]["f"] + p * S[sid]["d"]) / FPS
    sec = lambda sid, x: S[sid]["f"] / FPS + x
    for s in scenes[1:]: put(sfx, s["f"] / FPS - 0.22, whoosh(), 0.22)
    for i in range(3): put(sfx, sec("ramai", 0.35 + i * 0.4), pop(74 + 3 * i), 0.3)
    put(sfx, at("ramai", 0.5), down(), 0.2)
    for i in range(5): put(sfx, sec("sewa", 0.45 + i * 0.6), thud(), 0.3)
    put(sfx, sec("kenalan", 1.15), whoosh(), 0.3); put(sfx, sec("kenalan", 1.95), horn(), 0.13); put(sfx, sec("kenalan", 2.17), horn(), 0.13)
    put(sfx, sec("kenalan", 1.9), ding(), 0.16)
    for i in range(6): put(sfx, sec("bak", 0.78 + i * 0.38), thud(), 0.4)
    put(sfx, sec("mesin", 0.7), pop(79), 0.3)
    for x in (0.9, 1.9): put(sfx, sec("kabin", x), pop(77), 0.3)
    put(sfx, sec("kabin", 0.9), noise(1.8, 300, 1800) * np.sin(np.pi * tt(1.8) / 1.8), 0.05)
    put(sfx, at("van", 0.4), whoosh(), 0.3); put(sfx, at("van", 0.62), ding(), 0.13)
    put(sfx, sec("dompet", 0.5), ding(), 0.13); put(sfx, at("dompet", 0.5), thud(), 0.5); put(sfx, at("dompet", 0.52), down(), 0.22)
    for i, x in enumerate((0.45, 1.05, 1.9)): put(sfx, sec("cta", x), pop(74 + 4 * i), 0.3)
    put(sfx, sec("cta", 2.9), ding(), 0.18)

    for t, v in voices:
        i = int(t * SR); x = v[: N - i]; vo[i:i + len(x)] += x / max(1e-6, np.abs(x).max()) * 0.85
    if voices:
        env = np.convolve(np.abs(vo) > 0.02, np.ones(SR // 4) / (SR // 4), "same")
        mus *= (1 - 0.65 * np.clip(env * 1.5, 0, 1))[:, None]; sfx *= 0.7
    mix = np.tanh((mus + sfx) * (1.0 if voices else 1.25) + vo[:, None])
    mix *= 0.89 / np.abs(mix).max()
    with wave.open(os.path.join(ROOT, "public", "animasi_audio.wav"), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype("<i2").tobytes())


if __name__ == "__main__":
    scenes, voices, frames = timeline()
    json.dump({"fps": FPS, "durationInFrames": frames, "scenes": scenes},
              open(os.path.join(ROOT, "src", "animasi", "data.json"), "w"), indent=1)
    audio(scenes, voices, frames)
    print(f"{frames / FPS:.1f} dtk, narasi: {len(voices)}/{len(NASKAH)}", [(s["id"], round(s["d"] / FPS, 1)) for s in scenes])
