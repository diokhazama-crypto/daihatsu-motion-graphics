"""Video edukasi "Rambut Rontok Tiap Keramas? Jangan Ganti-ganti Shampo Dulu" -> src/hair.json

Alur mengikuti CLAUDE.md + data cakey v2 (hook kuat di frame 0, "Salah!" maju ke ±5 dtk, kartu terkunci).
VO Google TTS 64,9 dtk -> jeda panjang dirapatkan (tanpa memotong kata) lalu dipercepat 8% (pitch tetap) -> ±52 dtk.

  python3 scripts/build_hair.py                       # assets/hair_vo.wav + src/hair.json
  python3 scripts/make_edu_audio.py src/hair.json     # public/hair_audio.wav
  npx remotion render HairFall out/hair.mp4 --crf=20
"""
import json
import os
import re
import subprocess

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FPS = 60
SRC = os.path.join(ROOT, "assets", "hair_vo_raw.wav")
OUT = os.path.join(ROOT, "assets", "hair_vo.wav")
TEMPO = 1.08
SR = 24000

raw = json.load(open(os.path.join(ROOT, "scripts", "hair_words.json")))
words = []
for w in raw:
    if w["w"].startswith("-") and words:
        words[-1]["w"] += w["w"]
        words[-1]["e"] = w["e"]
    else:
        words.append(dict(w))
FIX = {"terontok": "rontok", "segegenggam": "segenggam", "kramas.": "keramas.", "kramas": "keramas",
       "Kondisyener": "Kondisioner", "stress": "stres", "kalipun": "kali pun", "selai": "helai", "Salah.": "Salah!",
       "shampoo?": "shampo?", "shampoo": "shampo", "2-3": "2–3", "50-100": "50–100", "komen.": "komen!"}
for w in words:
    w["w"] = FIX.get(w["w"], w["w"])
    if w["w"] == "Salah!":  # whisper telat ±1,2 dtk; onset dari envelope energi
        w["s"], w["e"] = 8.35, 9.8

# ---------------------------------------------------------------- rapatkan jeda
a = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", SRC, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                 capture_output=True).stdout, np.float32)
hop = SR // 100
n = len(a) // hop
db = 20 * np.log10(np.array([np.sqrt((a[i * hop:(i + 1) * hop] ** 2).mean()) for i in range(n)]) + 1e-9)
sil = db < db.max() - 42
runs = []
i = 0
while i < n:
    if sil[i]:
        j = i
        while j < n and sil[j]:
            j += 1
        if (j - i) * 0.01 >= 0.25 and i > 0:
            runs.append((i * 0.01, j * 0.01))
        i = j
    else:
        i += 1
# jeda dipertahankan lebih panjang di pergantian bagian
LONG = {"salah_pre": 0.30, "salah_post": 0.34, "brk": 0.28}
BREAKS = [19.3, 35.45, 46.9, 53.03, 60.19]  # sebelum Satu, Caranya, Kalau berketombe, Normalnya, Sekarang


def keep_len(s, e):
    if abs(e - 8.37) < 0.05:
        return LONG["salah_pre"]
    if abs(s - 9.81) < 0.05:
        return LONG["salah_post"]
    if any(abs(e - b) < 0.05 for b in BREAKS):
        return LONG["brk"]
    return 0.16


cuts = []  # (mulai, selesai) bagian yang dibuang
for s, e in runs:
    k = keep_len(s, e)
    if e - s > k + 0.02:
        cuts.append((s + k / 2, e - k / 2))


def remap(x):
    d = 0.0
    for s, e in cuts:
        if x >= e:
            d += e - s
        elif x > s:
            d += x - s
    return round((x - d) / TEMPO, 3)


keep = []
p = 0.0
for s, e in cuts:
    keep.append(a[int(p * SR):int(s * SR)])
    p = e
keep.append(a[int(p * SR):])
f = int(0.004 * SR)
for k in keep:
    if len(k) > 2 * f:
        k = k.copy()
y = np.concatenate(keep)
tmp = OUT + ".tmp.f32"
y.astype(np.float32).tofile(tmp)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", tmp,
                "-af", f"atempo={TEMPO}", "-c:a", "pcm_s16le", OUT], check=True)
os.remove(tmp)
VO_END = round(len(y) / SR / TEMPO, 2)
END = round(VO_END + 1.6, 2)

for w in words:
    w["s"], w["e"] = remap(w["s"]), remap(w["e"])


def key(s):
    return re.sub(r"[^\w–-]", "", s).lower()


def W(text, nth=0, exact=False):
    hits = [w for w in words if (w["w"] == text if exact else key(w["w"]) == key(text))]
    return hits[nth]["s"]


# ---------------------------------------------------------------- caption
EMPH = {"rontok", "segenggam", "tiga", "salah", "tanaman", "layu", "kepala", "stres", "tidur", "besi", "protein",
        "berminyak", "berketombe", "fokus", "ujung", "kuku", "bersih", "dokter", "botak", "50–100", "2–3", "komen",
        "shampo", "shampo?", "pupuk"}
caps, cur = [], []
for i, w in enumerate(words):
    cur.append(i)
    end_punct = w["w"][-1] in ".,!?"
    nxt = words[i + 1] if i + 1 < len(words) else None
    txt = " ".join(words[j]["w"] for j in cur)
    gap = nxt["s"] - w["e"] if nxt else 9
    if end_punct or len(cur) >= 4 or len(txt) >= 19 or gap > 0.3:
        caps.append(cur)
        cur = []
if cur:
    caps.append(cur)
captions = []
for c in caps:
    captions.append({"s": words[c[0]]["s"], "e": words[c[-1]]["e"],
                     "w": [{"w": words[j]["w"], "s": words[j]["s"], "x": 1 if key(words[j]["w"]) in EMPH else 0} for j in c]})
for x, y2 in zip(captions, captions[1:]):
    x["e"] = min(y2["s"], x["e"] + 0.6)
captions[-1]["e"] = END - 0.2

# ---------------------------------------------------------------- peristiwa
EV = {
    "rambut": W("Rambut"), "segenggam": W("segenggam"), "keramas": W("keramas."), "ada": W("Ada"), "tiga0": W("tiga"),
    "nomor": W("nomor"), "disadari": W("disadari."), "terus": W("Terus"), "ganti": W("ganti-ganti"), "shampo": W("shampo?"),
    "salah": W("Salah!"), "tanaman": W("tanaman."), "kalau0": W("Kalau"), "bermasalah": W("bermasalah,"),
    "pupuk": W("pupuk"), "layu": W("layu."), "tanahnya2": W("Tanahnya", 0, True), "kulit0": W("kulit"), "kepala0": W("kepala."),
    "satu": W("Satu,", 0, True), "stres": W("stres"), "barengan": W("barengan"), "bulan": W("bulan"), "dua": W("Dua,", 0, True),
    "besi": W("besi"), "protein": W("protein"), "tiga": W("Tiga,", 0, True), "berminyak": W("berminyak"), "berketombe": W("berketombe."),
    "makin": W("Makin"), "diusap": W("diusap"), "batang": W("batang"), "caranya": W("Caranya?"), "satu2": W("Satu,", 1, True),
    "fokus": W("fokus"), "dua2": W("Dua,", 1, True), "pijat": W("pijat"), "kuku": W("kuku."), "tiga2": W("Tiga,", 1, True),
    "bilas": W("bilas"), "kondisioner": W("Kondisioner"), "ujung2": W("ujung", 1), "kalau_k": W("Kalau", 2),
    "antiket": W("anti"), "kalau_m": W("Kalau", 3), "lebih_sering": W("sering", 1), "normalnya": W("Normalnya"),
    "angka": W("50–100"), "sehari": W("sehari."), "kalau_l": W("Kalau", 4), "botak": W("botak,"), "dokter": W("dokter"),
    "sekarang": W("Sekarang"), "tiap": W("setiap"), "atau": W("atau", 2), "dua_hari": W("dua", 0, True), "sekali": W("sekali?"),
    "tulis": W("Tulis"), "komen": W("komen!"),
}
EV = {k: round(v, 3) for k, v in EV.items()}

SCENES = [
    ("hook", 0.0, "none"),
    ("ganti", EV["terus"] - 0.08, "zoom"),
    ("salah", EV["salah"] - 0.04, "cut"),
    ("analogi", EV["tanaman"] - 0.55, "iris"),
    ("sebab", EV["satu"] - 0.12, "liquid"),
    ("cara", EV["caranya"] - 0.1, "stripes"),
    ("tips", EV["kalau_k"] - 0.1, "flip"),
    ("normal", EV["normalnya"] - 0.1, "liquid"),
    ("cta", EV["sekarang"] - 0.1, "iris"),
]
scenes = []
for i, (sid, s, tr) in enumerate(SCENES):
    e = SCENES[i + 1][1] if i + 1 < len(SCENES) else END
    scenes.append({"id": sid, "s": round(s, 3), "e": round(e, 3), "in": tr})
ST = {sc["id"]: sc["s"] for sc in scenes}
EV["open1"] = EV["satu"]
EV["open2"] = EV["dua"]
EV["open3"] = EV["tiga"]

# ---------------------------------------------------------------- SFX
SFX = []


def sfx(t, name, db=0.0, pan=0.0):
    SFX.append({"t": round(t, 3), "n": name, "db": db, "pan": pan})


TR = {"iris": ["whoosh_up", "shimmer"], "stripes": ["swish", "whoosh"], "liquid": ["whoosh", "bubble"],
      "flip": ["flip"], "zoom": ["whoosh_up"], "cut": [], "none": []}
for sc in scenes[1:]:
    for k, nm in enumerate(TR[sc["in"]]):
        sfx(sc["s"] - 0.25 + k * 0.12, nm, -7 - k * 4, 0)
E_ = EV
# hook
sfx(0.0, "impact", -8)
sfx(0.0, "bass_hit", -6)
sfx(0.15, "flakes", -13)
for k in range(3):
    sfx(0.4 + k * 0.12, "stack", -10, -0.4 + 0.4 * k)
sfx(E_["segenggam"], "pop_hi", -8)
sfx(E_["segenggam"] + 0.05, "bass_hit", -7)
sfx(E_["ada"], "ui_bloop", -10)
sfx(E_["nomor"] + 0.2, "tick_tock", -11)
# ganti-ganti shampo
for k in range(3):
    sfx(E_["ganti"] - 0.1 + k * 0.28, "swish", -9, -0.4 + 0.4 * k)
    sfx(E_["ganti"] + 0.05 + k * 0.28, "pop", -11)
# salah
sfx(E_["salah"] - 0.5, "riser_short", -8)
sfx(E_["salah"], "stamp", 0)
sfx(E_["salah"], "bass_hit", -3)
sfx(E_["salah"], "buzzer", -10)
# analogi
sfx(E_["tanaman"], "pluck_2", -8)
sfx(E_["bermasalah"], "crack_small", -8)
for k in range(3):
    sfx(E_["pupuk"] + k * 0.3, "splat", -11, -0.3 + 0.3 * k)
sfx(E_["layu"], "boing", -11)
sfx(E_["kulit0"], "reveal", -8)
# sebab
for n_, key_ in enumerate(("open1", "open2", "open3")):
    sfx(E_[key_] - 0.1, "flip", -6)
    sfx(E_[key_] - 0.15, f"rise_{n_ + 1}", -8 + n_)
    sfx(E_[key_] + 0.2, "glint", -12, 0.3)
sfx(E_["open3"] + 0.1, "bass_hit", -8)
sfx(E_["bulan"], "tick_loop", -12)
sfx(E_["berketombe"], "flakes", -10)
sfx(E_["diusap"], "swish", -11)
# cara
sfx(E_["satu2"], "check", -9)
for k in range(4):
    sfx(E_["fokus"] + k * 0.18, "bubble", -12, -0.3 + 0.2 * k)
for k in range(6):
    sfx(E_["pijat"] + k * 0.2, "squish", -9, -0.3 + 0.12 * k)
sfx(E_["kuku"], "buzzer", -14)
sfx(E_["dua2"], "check", -9)
sfx(E_["bilas"], "rain", -10)
sfx(E_["tiga2"], "check", -9)
sfx(E_["kondisioner"], "silk", -9)
# tips
sfx(E_["kalau_k"] + 0.1, "pop", -9, -0.3)
sfx(E_["antiket"], "pluck_1", -8, -0.3)
sfx(E_["kalau_m"] + 0.1, "pop", -9, 0.3)
sfx(E_["lebih_sering"], "pluck_3", -8, 0.3)
# normal
sfx(E_["angka"] - 0.1, "meter", -7)
sfx(E_["angka"] + 0.6, "ding", -10)
sfx(E_["botak"], "buzzer", -12)
sfx(E_["dokter"], "save_chime", -10)
# cta
sfx(E_["sekarang"], "ui_bloop", -9)
sfx(E_["tiap"], "pluck_1", -6, -0.4)
sfx(E_["atau"], "vs_hit", -5)
sfx(E_["dua_hari"], "pluck_3", -6, 0.4)
sfx(E_["tulis"], "stinger", -5)
sfx(E_["komen"] + 0.2, "save_chime", -8)
SFX.sort(key=lambda x: x["t"])

data = {
    "fps": FPS,
    "durationInFrames": int(round(END * FPS)),
    "end": END,
    "vo": "assets/hair_vo.wav",
    "audio": "hair_audio.wav",
    "bgm": "assets/hair_bgm_none.mp3",
    "music": {
        "bpm": 100,
        "prog": [[45, 48, 52, 55], [41, 45, 48, 52], [48, 52, 55, 59], [43, 47, 50, 55]],
        "drums_in": 0.0,
        "lift": EV["caranya"],
        "gate": [EV["salah"], EV["salah"] + 0.9],
    },
    "ev": EV,
    "scenes": scenes,
    "captions": captions,
    "sfx": SFX,
}
json.dump(data, open(os.path.join(ROOT, "src", "hair.json"), "w"), ensure_ascii=False, indent=1)
print(f"VO {VO_END:.2f} dtk, video {END} dtk, {len(scenes)} adegan, {len(captions)} caption, {len(SFX)} SFX")
for sc in scenes:
    print(sc)
print({k: EV[k] for k in ("segenggam", "nomor", "salah", "satu", "dua", "tiga", "caranya", "sekarang", "komen")})
