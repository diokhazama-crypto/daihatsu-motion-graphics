"""Versi 2 (dibuat ulang dari data TikTok Studio) video "Kenapa Makeup Orang Lain Mulus, Punyamu Cakey?" -> src/cakey2.json

Pelajaran data video pertama: separuh penonton pergi di ±5 dtk pertama, like memuncak di 0:05 (wajah "topeng"),
like 0% setelah 0:16. Maka versi ini:
  - frame pertama langsung menampilkan wajah topeng + 3 slot penyebab terkunci (loop penasaran dibuka di detik 0-1)
  - narasi dipangkas ke ±40 dtk (SEG di bawah): dibuang "Semakin banyak foundation...", analogi cat,
    deskripsi produk "Produk complexion...", dan "es kopi vs kondangan"
  - visual berganti tiap 2-3 dtk

  python3 scripts/build_cakey2.py
  python3 scripts/make_edu_audio.py src/cakey2.json      # public/cakey2_audio.wav
  npx remotion render MakeupCakey2 "out/Kenapa Makeup Orang Lain Mulus, Punyamu Cakey v2.mp4" --crf=20
"""
import json
import os
import re
import subprocess
import wave

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FPS = 30

raw = json.load(open(os.path.join(ROOT, "scripts", "cakey_words.json")))
words = []
for w in raw:
    if w["w"].startswith("-") and words:
        words[-1]["w"] += w["w"]
        words[-1]["e"] = w["e"]
    else:
        words.append(dict(w))

# koreksi timestamp yang meleset (dicek dari gelombang suara)
SHIFT = {("Salah!", 0): (8.88, 9.95), ("Semakin", 0): (10.34, 10.9), ("Mau", 0): (50.88, 51.1), ("Kamu", 0): (56.0, 56.3)}
seen = {}
for w in words:
    k = (w["w"], seen.get(w["w"], 0))
    seen[w["w"]] = k[1] + 1
    if k in SHIFT:
        w["s"], w["e"] = SHIFT[k]

FIX = {"pake": "pakai", "kompleksium": "complexion", "nggak?": "nggak?"}
out = []
for w in words:
    t = FIX.get(w["w"], w["w"])
    if w["w"] == "Tific" and out and out[-1]["w"] == "Skin":
        out[-1]["w"] = "Skintific"
        out[-1]["e"] = w["e"]
        continue
    out.append({"w": t, "s": w["s"], "e": w["e"]})
words = out



# ---------------------------------------------------------------- pangkas narasi (waktu di assets/cakey_vo.wav)
SEG = [
    (0.00, 6.05),    # Pernah nggak? ... seperti pakai topeng.
    (6.45, 8.60),    # Terus kamu tambahin foundation biar makin mulus.
    (8.85, 10.10),   # Salah!
    (14.30, 22.05),  # Makeup yang terlihat cakey ... kurang tepat.
    (27.80, 31.90),  # Nah, sebelum makeup ... kelembapan yang cukup.
    (32.15, 36.10),  # Kalau kamu ingin ... skin tint.
    (36.45, 39.65),  # Contohnya Skintific Daily Filter Perfect Skin Tint.
    (44.00, 50.40),  # Gunakan sedikit ... coverage ekstra.
    (54.70, 59.18),  # Sekarang aku penasaran ... full coverage?
]
GAP = 0.15
SRC = os.path.join(ROOT, "assets", "cakey_vo.wav")
SHORT = os.path.join(ROOT, "assets", "cakey2_vo.wav")
OFF = []
o = 0.0
for a, b in SEG:
    OFF.append(o)
    o += (b - a) + GAP
VO_END = o - GAP
END = round(VO_END + 1.5, 2)


def remap(x):
    for (a, b), off in zip(SEG, OFF):
        if a - 0.05 <= x <= b + 0.05:
            return round(off + min(max(x, a), b) - a, 3)
    return None


def make_short():
    with wave.open(SRC) as w:
        sr = w.getframerate()
        ch = w.getnchannels()
        a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    if ch == 2:
        a = a.reshape(-1, 2).mean(1)
    f = int(0.02 * sr)
    parts = []
    for i, (s0, s1) in enumerate(SEG):
        x = a[int(s0 * sr): int(s1 * sr)].copy()
        x[:f] *= np.linspace(0, 1, f)
        x[-f:] *= np.linspace(1, 0, f)
        parts.append(x)
        if i + 1 < len(SEG):
            parts.append(np.zeros(int(GAP * sr), np.float32))
    o = np.concatenate(parts)
    with wave.open(SHORT, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes((np.clip(o, -1, 1) * 32767).astype(np.int16).tobytes())


make_short()
w2 = []
for w in words:
    s, e = remap(w["s"]), remap(w["e"])
    if s is None:
        continue
    w2.append({"w": w["w"], "s": s, "e": e if e is not None else s + 0.3})
words = w2


def key(s):
    return re.sub(r"[^\w-]", "", s).lower()


def W(text, nth=0):
    hits = [w for w in words if key(w["w"]) == key(text)]
    return hits[nth]["s"]


# ---------------------------------------------------------------- caption
EMPH = {"retak", "menggumpal", "topeng", "foundation", "salah", "cakey", "kering", "tebal", "kelembapan", "ringan",
        "skin", "tint", "skintific", "sedikit", "perlahan", "coverage", "natural", "full", "2", "jam", "mulus"}
NOBREAK = {"Skintific", "Daily", "Filter", "Perfect", "skin", "Skin", "full", "2"}
BREAK_BEFORE = {"Skintific"}
caps, cur = [], []
for i, w in enumerate(words):
    cur.append(i)
    end_punct = w["w"][-1] in ".,!?"
    nxt = words[i + 1] if i + 1 < len(words) else None
    if w["w"] in NOBREAK and not end_punct:
        continue
    txt = " ".join(words[j]["w"] for j in cur)
    gap = nxt["s"] - w["e"] if nxt else 9
    if end_punct or len(cur) >= 4 or len(txt) >= 20 or gap > 0.35 or (nxt and nxt["w"] in BREAK_BEFORE):
        caps.append(cur)
        cur = []
if cur:
    caps.append(cur)
captions = []
for c in caps:
    captions.append({
        "s": words[c[0]]["s"], "e": words[c[-1]]["e"],
        "w": [{"w": words[j]["w"], "s": words[j]["s"], "x": 1 if key(words[j]["w"]) in EMPH else 0} for j in c],
    })
for a, b in zip(captions, captions[1:]):
    a["e"] = min(b["s"], a["e"] + 0.6)
captions[-1]["e"] = END - 0.2

# ---------------------------------------------------------------- peristiwa
EV = {
    "pernah": W("Pernah"), "baru": W("Baru"), "jam": W("jam"), "retak": W("retak"), "gumpal": W("menggumpal"),
    "topeng": W("topeng"), "terus": W("Terus"), "tambahin": W("tambahin"), "found": W("foundation"),
    "mulus": W("mulus"), "salah": W("Salah"), "makeup2": W("Makeup", 1), "cakey": W("cakey"),
    "kering": W("kering"), "penggunaan": W("penggunaan"), "tebal": W("tebal"), "persiapan": W("persiapan"),
    "tepat": W("tepat"), "nah": W("Nah"), "pastikan": W("pastikan"), "kelembapan": W("kelembapan"), "cukup": W("cukup"),
    "kalau": W("Kalau"), "ringan": W("ringan"), "mencoba": W("mencoba"), "skin": W("skin"),
    "contohnya": W("Contohnya"), "skintific": W("Skintific"),
    "gunakan": W("Gunakan"), "sedikit": W("sedikit"), "ratakan": W("ratakan"), "perlahan": W("perlahan"),
    "tambahkan": W("tambahkan"), "bagian": W("bagian"), "coverage": W("coverage"),
    "sekarang": W("Sekarang"), "penasaran": W("penasaran"), "kamu_tim": W("tim"), "natural": W("natural"),
    "atau": W("atau", 1), "full": W("full"), "coverage2": W("coverage", 1),
}
EV = {k: round(v, 3) for k, v in EV.items()}
# demo produk (kalimat deskripsinya dipotong, jadi label muncul berurutan setelah nama produk)
EV["produk"] = round(EV["skintific"] + 0.9, 3)
EV["ringan2"] = round(EV["skintific"] + 1.3, 3)
EV["meratakan"] = round(EV["skintific"] + 1.0, 3)
EV["warna"] = round(EV["skintific"] + 1.9, 3)
# kartu penyebab terbuka
EV["open1"] = EV["kering"]
EV["open2"] = EV["tebal"]
EV["open3"] = round(EV["tepat"] - 0.35, 3)

SCENES = [
    ("hook", 0.0, "none"),
    ("found", EV["terus"] - 0.1, "zoom"),
    ("salah", EV["salah"] - 0.05, "cut"),
    ("sebab", EV["makeup2"] - 0.15, "iris"),
    ("lembap", EV["nah"] - 0.1, "liquid"),
    ("tint", EV["kalau"] - 0.1, "flip"),
    ("produk", EV["contohnya"] - 0.1, "stripes"),
    ("cara", EV["gunakan"] - 0.1, "liquid"),
    ("cta", EV["sekarang"] - 0.1, "iris"),
]
scenes = []
for i, (sid, s, tr) in enumerate(SCENES):
    e = SCENES[i + 1][1] if i + 1 < len(SCENES) else END
    scenes.append({"id": sid, "s": round(s, 3), "e": round(e, 3), "in": tr})
ST = {sc["id"]: sc["s"] for sc in scenes}

# ---------------------------------------------------------------- SFX
SFX = []


def sfx(t, name, db=0.0, pan=0.0):
    SFX.append({"t": round(t, 3), "n": name, "db": db, "pan": pan})


TR = {"iris": ["whoosh_up", "shimmer"], "stripes": ["swish", "whoosh"], "liquid": ["whoosh", "bubble"],
      "flip": ["flip"], "zoom": ["whoosh_up"], "slide": ["whip"], "cut": [], "none": []}
for sc in scenes[1:]:
    for k, nm in enumerate(TR[sc["in"]]):
        sfx(sc["s"] - 0.25 + k * 0.12, nm, -7 - k * 4, 0)
E_ = EV
# hook: frame pertama langsung "topeng" + 3 slot terkunci
sfx(0.0, "impact", -8)
sfx(0.0, "mask_on", -7)
sfx(0.05, "crack", -9)
sfx(0.0, "bass_hit", -6)
sfx(0.3, "flakes", -13)
sfx(E_["retak"] + 0.2, "flakes", -12)
for k in range(3):
    sfx(0.4 + k * 0.12, "stack", -10, -0.4 + 0.4 * k)
sfx(E_["baru"], "ui_bloop", -11)
sfx(E_["jam"] - 0.2, "clock_spin", -9)
sfx(E_["retak"], "crack", -6)
sfx(E_["gumpal"], "splat", -7, -0.3)
sfx(E_["gumpal"] + 0.15, "splat", -9, 0.3)
sfx(E_["topeng"] - 0.1, "pop_hi", -8)
sfx(E_["topeng"], "bass_hit", -5)
for k in range(3):
    sfx(E_["topeng"] + 0.25 + k * 0.08, "tick", -12, -0.4 + 0.4 * k)
# foundation
for k in range(4):
    sfx(E_["tambahin"] + k * 0.3, "pump", -7, 0.3)
    sfx(E_["tambahin"] + k * 0.3 + 0.22, "splat", -9, -0.2)
# salah
sfx(E_["salah"] - 0.55, "riser_short", -8)
sfx(E_["salah"] - 0.03, "stamp", 0)
sfx(E_["salah"] - 0.03, "bass_hit", -3)
sfx(E_["salah"] - 0.03, "buzzer", -9)
# penyebab (kartu terbuka)
sfx(ST["sebab"] + 0.15, "stack", -10)
sfx(E_["cakey"], "ui_bloop", -10)
for n_, key_ in enumerate(("open1", "open2", "open3")):
    sfx(E_[key_] - 0.1, "flip", -6)
    sfx(E_[key_] - 0.15, f"rise_{n_ + 1}", -8 + n_)
    sfx(E_[key_] + 0.2, "glint", -12, 0.3)
sfx(E_["open3"] + 0.1, "bass_hit", -8)
sfx(E_["kering"] + 0.3, "crackle", -11)
for k in range(4):
    sfx(E_["tebal"] + 0.2 + k * 0.12, "stack", -11)
# lembap
for k in range(5):
    sfx(E_["pastikan"] + k * 0.13, "drop", -9, -0.5 + 0.25 * k)
    sfx(E_["pastikan"] + k * 0.13 + 0.5, "splash", -16, -0.5 + 0.25 * k)
sfx(E_["kelembapan"], "meter", -7)
sfx(E_["cukup"] + 0.2, "sparkle_rise", -9)
# tint
sfx(E_["kalau"] + 0.1, "pop", -9, -0.3)
sfx(E_["ringan"], "silk", -9)
sfx(E_["skin"], "pluck_3", -7)
# produk
sfx(E_["contohnya"] + 0.1, "reveal", -6)
sfx(E_["contohnya"] + 0.9, "glint", -9, -0.3)
sfx(E_["skintific"], "glint", -9, 0.3)
sfx(E_["produk"], "pop_hi", -9)
sfx(E_["meratakan"], "swish", -8)
sfx(E_["warna"], "shimmer", -10)
# cara pakai
sfx(E_["sedikit"], "pump", -7)
for k in range(5):
    sfx(E_["sedikit"] + 0.35 + k * 0.1, "drop", -11, -0.5 + 0.25 * k)
for k in range(6):
    sfx(E_["ratakan"] + 0.1 + k * 0.22, "squish", -8, -0.3 + 0.12 * k)
sfx(E_["tambahkan"], "check", -8)
sfx(E_["bagian"], "ui_bloop", -9)
sfx(E_["coverage"], "pop_hi", -8)
# cta
sfx(E_["sekarang"], "ui_bloop", -9)
sfx(E_["natural"], "pluck_1", -6, -0.4)
sfx(E_["atau"], "vs_hit", -5)
sfx(E_["full"], "pluck_3", -6, 0.4)
sfx(E_["coverage2"] + 0.5, "save_chime", -8)
sfx(E_["coverage2"] + 0.35, "stinger", -5)
SFX.sort(key=lambda x: x["t"])

data = {
    "fps": FPS,
    "durationInFrames": int(round(END * FPS)),
    "end": END,
    "vo": "assets/cakey2_vo.wav",
    "audio": "cakey2_audio.wav",
    "bgm": "assets/cakey_bgm.mp3",
    "music": {
        "bpm": 104,
        "prog": [[48, 52, 55, 59], [43, 47, 50, 55], [45, 48, 52, 55], [41, 45, 48, 52]],
        "drums_in": 0.0,
        "lift": EV["nah"],
        "gate": [EV["salah"], EV["salah"] + 0.9],
    },
    "ev": EV,
    "scenes": scenes,
    "captions": captions,
    "sfx": SFX,
}
json.dump(data, open(os.path.join(ROOT, "src", "cakey2.json"), "w"), ensure_ascii=False, indent=1)
print(f"VO {VO_END:.2f} dtk, video {END} dtk, {len(scenes)} adegan, {len(captions)} caption, {len(SFX)} SFX")
for sc in scenes:
    print(sc)
