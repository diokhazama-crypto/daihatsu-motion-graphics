"""Timeline video "Kenapa Makeup Orang Lain Mulus, Punyamu Cakey?" -> src/cakey.json

  python3 scripts/build_cakey.py
  python3 scripts/make_edu_audio.py src/cakey.json      # public/cakey_audio.wav
  npx remotion render MakeupCakey "out/Kenapa Makeup Orang Lain Mulus, Punyamu Cakey.mp4"
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FPS = 30
END = 60.2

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


def key(s):
    return re.sub(r"[^\w-]", "", s).lower()


def W(text, nth=0):
    hits = [w for w in words if key(w["w"]) == key(text)]
    return hits[nth]["s"]


# ---------------------------------------------------------------- caption
EMPH = {"retak", "menggumpal", "topeng", "foundation", "salah", "cakey", "kering", "tebal", "kasar", "halus",
        "kelembapan", "ringan", "skin", "tint", "skintific", "sedikit", "perlahan", "coverage", "kondangan",
        "natural", "full", "2", "jam", "mulus"}
NOBREAK = {"Skintific", "Daily", "Filter", "Perfect", "skin", "Skin", "full", "es", "2"}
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
    "mulus": W("mulus"), "salah": W("Salah"), "semakin": W("Semakin"), "banyak": W("banyak"),
    "belum": W("belum"), "bagus": W("bagus"), "makeup2": W("Makeup", 1), "cakey": W("cakey"),
    "kering": W("kering"), "penggunaan": W("penggunaan"), "tebal": W("tebal"), "persiapan": W("persiapan"),
    "tepat": W("tepat"), "bayangkan": W("Bayangkan"), "mengecat": W("mengecat"), "kasar": W("kasar"),
    "semakin3": W("Semakin", 2), "tebal2": W("tebal", 1), "belum3": W("belum", 1), "halus": W("halus"),
    "nah": W("Nah"), "pastikan": W("pastikan"), "kelembapan": W("kelembapan"), "cukup": W("cukup"),
    "kalau": W("Kalau"), "ringan": W("ringan"), "mencoba": W("mencoba"), "skin": W("skin"),
    "contohnya": W("Contohnya"), "skintific": W("Skintific"), "produk": W("Produk"), "tekstur": W("tekstur"),
    "ringan2": W("ringan", 1), "meratakan": W("meratakan"), "warna": W("warna"),
    "gunakan": W("Gunakan"), "sedikit": W("sedikit"), "ratakan": W("ratakan"), "perlahan": W("perlahan"),
    "tambahkan": W("tambahkan"), "bagian": W("bagian"), "coverage": W("coverage"),
    "mau": W("Mau"), "kopi": W("kopi"), "setebal": W("setebal"), "kondangan": W("kondangan"),
    "sekarang": W("Sekarang"), "penasaran": W("penasaran"), "kamu_tim": W("tim"), "natural": W("natural"),
    "atau": W("atau", 1), "full": W("full"), "coverage2": W("coverage", 1),
}
EV = {k: round(v, 3) for k, v in EV.items()}

# transisi: iris | stripes | liquid | flip | zoom | slide | cut
SCENES = [
    ("hook", 0.0, "none"),
    ("found", 6.42, "iris"),
    ("salah", EV["salah"] - 0.05, "cut"),
    ("banyak", 10.25, "zoom"),
    ("sebab", 14.3, "stripes"),
    ("analogi", 22.6, "liquid"),
    ("lembap", 27.7, "iris"),
    ("tint", 32.15, "flip"),
    ("produk", 36.45, "stripes"),
    ("cara", 44.05, "liquid"),
    ("kopi", 50.75, "slide"),
    ("cta", 54.6, "iris"),
]
scenes = []
for i, (sid, s, tr) in enumerate(SCENES):
    e = SCENES[i + 1][1] if i + 1 < len(SCENES) else END
    scenes.append({"id": sid, "s": s, "e": e, "in": tr})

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
# hook
sfx(0.0, "riser_short", -10)
sfx(0.1, "pop", -8)
sfx(E_["baru"], "ui_bloop", -10)
sfx(E_["jam"] - 0.2, "clock_spin", -8)
sfx(E_["retak"], "crack", -5)
sfx(E_["gumpal"], "splat", -6, -0.3)
sfx(E_["gumpal"] + 0.15, "splat", -8, 0.3)
sfx(E_["gumpal"] + 0.3, "pop_hi", -10)
sfx(E_["topeng"] - 0.2, "mask_on", -5)
# foundation
for k in range(4):
    sfx(E_["tambahin"] + k * 0.3, "pump", -7, 0.3)
    sfx(E_["tambahin"] + k * 0.3 + 0.22, "splat", -9, -0.2)
sfx(E_["mulus"], "shimmer", -12)
# salah
sfx(E_["salah"] - 0.03, "stamp", 0)
sfx(E_["salah"] - 0.03, "buzzer", -9)
# banyak (grafik)
sfx(E_["semakin"] + 0.1, "meter", -9)
for k in range(5):
    sfx(E_["banyak"] + k * 0.18, "tick", -12, -0.5 + 0.25 * k)
sfx(E_["bagus"], "dull_thud", -6)
sfx(E_["bagus"] + 0.1, "crack_small", -9)
# penyebab
for k in range(3):
    sfx(14.55 + k * 0.12, "pop", -11, -0.4 + 0.4 * k)
sfx(E_["cakey"], "ui_bloop", -10)
sfx(E_["kering"], "flip", -7)
sfx(E_["kering"] + 0.3, "crackle", -10)
sfx(E_["tebal"], "flip", -7)
for k in range(4):
    sfx(E_["tebal"] + 0.2 + k * 0.12, "stack", -10)
sfx(E_["tepat"] - 0.3, "flip", -7)
sfx(E_["tepat"], "buzzer", -16)
# analogi cat
sfx(E_["mengecat"], "roller", -7)
sfx(E_["tebal2"], "roller", -6)
sfx(E_["halus"] + 0.1, "crack_small", -8)
sfx(E_["halus"] + 0.2, "boing", -12)
# lembap
for k in range(5):
    sfx(E_["pastikan"] + k * 0.13, "drop", -9, -0.5 + 0.25 * k)
sfx(E_["kelembapan"], "meter", -7)
sfx(E_["cukup"] + 0.2, "sparkle_rise", -9)
# skin tint
sfx(E_["kalau"] + 0.1, "pop", -9, -0.3)
sfx(E_["ringan"], "silk", -9)
sfx(E_["skin"], "pluck_3", -7)
# produk
sfx(E_["contohnya"] + 0.1, "reveal", -6)
sfx(E_["skintific"], "glint", -9, 0.3)
sfx(E_["produk"], "pop_hi", -9)
sfx(E_["ringan2"], "silk", -10)
sfx(E_["meratakan"], "swish", -8)
sfx(E_["warna"] + 0.3, "shimmer", -10)
# cara pakai
sfx(E_["sedikit"], "pump", -7)
for k in range(5):
    sfx(E_["sedikit"] + 0.35 + k * 0.1, "drop", -11, -0.5 + 0.25 * k)
for k in range(6):
    sfx(E_["ratakan"] + 0.1 + k * 0.22, "sponge", -8, -0.3 + 0.12 * k)
sfx(E_["tambahkan"], "check", -8)
sfx(E_["bagian"], "ui_bloop", -9)
sfx(E_["coverage"], "pop_hi", -8)
# kopi
sfx(E_["mau"], "slurp", -9)
sfx(E_["kopi"] + 0.1, "meter", -11)
sfx(E_["kondangan"], "sparkle_rise", -8)
sfx(E_["kondangan"] + 0.2, "meter", -9)
# cta
sfx(E_["sekarang"], "ui_bloop", -9)
sfx(E_["natural"], "pluck_1", -6, -0.4)
sfx(E_["atau"], "vs_hit", -5)
sfx(E_["full"], "pluck_3", -6, 0.4)
sfx(E_["coverage2"] + 0.5, "save_chime", -7)
SFX.sort(key=lambda x: x["t"])

data = {
    "fps": FPS,
    "durationInFrames": int(round(END * FPS)),
    "end": END,
    "vo": "assets/cakey_vo.wav",
    "audio": "cakey_audio.wav",
    "bgm": "assets/cakey_bgm.mp3",
    "music": {
        "bpm": 104,
        # C - G - Am - F (cerah, pop)
        "prog": [[48, 52, 55, 59], [43, 47, 50, 55], [45, 48, 52, 55], [41, 45, 48, 52]],
        "drums_in": EV["baru"],
        "lift": EV["nah"],
        "gate": [EV["salah"], EV["semakin"]],
    },
    "ev": EV,
    "scenes": scenes,
    "captions": captions,
    "sfx": SFX,
}
json.dump(data, open(os.path.join(ROOT, "src", "cakey.json"), "w"), ensure_ascii=False, indent=1)
print(f"{len(scenes)} adegan, {len(captions)} caption, {len(SFX)} SFX, {data['durationInFrames']} frame")
