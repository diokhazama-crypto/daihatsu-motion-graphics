"""Timeline video edukasi eksfoliasi (EduEksfoliasi) -> src/edu.json

Semua animasi & sound effect dikunci ke KATA di voiceover (scripts/edu_words.json,
hasil transkripsi faster-whisper dengan timestamp per kata).

  python3 scripts/build_edu.py          # tulis src/edu.json
  python3 scripts/make_edu_audio.py     # tulis public/edu_audio.wav (VO + musik + SFX)
  npx remotion render EduEksfoliasi out/edu_eksfoliasi.mp4

Ubah teks caption di FIX, waktu adegan di SCENES, sound effect di SFX.
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FPS = 60
END = 63.6  # detik (VO 62.54 + napas untuk CTA)

raw = json.load(open(os.path.join(ROOT, "scripts", "edu_words.json")))

# ---------------------------------------------------------------- kata & ejaan
# gabung potongan "-jangan", "-selnya", "-pori" ke kata sebelumnya
words = []
for w in raw:
    if w["w"].startswith("-") and words:
        words[-1]["w"] += w["w"]
        words[-1]["e"] = w["e"]
    else:
        words.append(dict(w))

# koreksi timestamp yang meleset (dicek dari gelombang suara): "Salah!" mulai 21.80, bukan 22.88
for w in words:
    if w["w"] == "Salah!":
        w["s"], w["e"] = 21.80, 23.0

# ejaan untuk caption (kata yang salah dengar / logat lisan)
FIX = {"Origi": "Originote", "pake": "pakai", "merutin": "rutin", "Taukah": "Tahukah"}
out_words = []
for w in words:
    t = FIX.get(w["w"], w["w"])
    if w["w"] == "Note" and out_words and out_words[-1]["w"] == "Originote":
        out_words[-1]["e"] = w["e"]
        continue
    out_words.append({"w": t, "s": w["s"], "e": w["e"]})
words = out_words


def W(text, nth=0):
    """waktu mulai kata ke-nth yang (tanpa tanda baca) sama dengan text"""
    key = re.sub(r"[^\w-]", "", text).lower()
    hits = [w for w in words if re.sub(r"[^\w-]", "", w["w"]).lower() == key]
    return hits[nth]["s"]


# ---------------------------------------------------------------- caption (2 baris maks)
EMPH = {"mahal", "kusam", "bertekstur", "satu", "penting", "memperbarui", "menumpuk", "kasar",
        "scrub", "salah", "iritasi", "skin", "barrier", "aha", "bha", "pha", "pori-pori",
        "seminggu", "pelembap", "sunscreen", "bukan", "lantai", "rutin", "manfaatnya"}
NOBREAK = {"The", "Originote", "B5", "Peeling", "skin"}  # jangan putus caption setelah kata ini
BREAK_BEFORE = {"The", "skin"}  # mulai caption baru di kata ini
caps = []
cur = []
for i, w in enumerate(words):
    cur.append(i)
    txt = " ".join(words[j]["w"] for j in cur)
    end_punct = w["w"][-1] in ".,!?"
    nxt = words[i + 1] if i + 1 < len(words) else None
    gap = nxt["s"] - w["e"] if nxt else 9
    if w["w"] in NOBREAK and not end_punct:
        continue
    if (end_punct or len(cur) >= 4 or len(txt) >= 20 or gap > 0.35
            or (nxt and nxt["w"] in BREAK_BEFORE)):
        caps.append(cur)
        cur = []
if cur:
    caps.append(cur)

captions = []
for c in caps:
    s = words[c[0]]["s"]
    e = words[c[-1]]["e"]
    captions.append({
        "s": s, "e": e,
        "w": [{"w": words[j]["w"], "s": words[j]["s"],
               "x": 1 if re.sub(r"[^\w-]", "", words[j]["w"]).lower() in EMPH else 0} for j in c],
    })
# caption tetap tampil sampai caption berikutnya (maks 0.6 dtk jeda)
for a, b in zip(captions, captions[1:]):
    a["e"] = min(b["s"], a["e"] + 0.6)
captions[-1]["e"] = END - 0.2

# ---------------------------------------------------------------- titik peristiwa (detik)
EV = {
    "mahal": W("mahal"), "kusam": W("kusam"), "tekstur": W("bertekstur"),
    "jangan": W("Jangan-jangan"), "satu": W("satu"), "penting": W("penting"),
    "tahukah": W("Tahukah"), "kulit": W("kulit"), "perbarui": W("memperbarui"),
    "namun": W("Namun"), "menumpuk": W("menumpuk"), "kusam2": W("kusam", 1), "kasar": W("kasar"),
    "makeup": W("makeup"),
    "terus": W("Terus"), "gosok": W("digosok"), "setiap": W("setiap"),
    "salah": W("Salah", 0), "eksfo": W("Eksfoliasi"), "iritasi": W("iritasi"), "rusak": W("merusak"),
    "solusi": W("Salah", 1), "aha": W("AHA"), "bha": W("BHA"), "pha": W("PHA"),
    "aha2": W("AHA", 1), "angkat": W("mengangkat"),
    "bha2": W("BHA", 1), "pori": W("pori-pori"),
    "pha2": W("PHA", 1), "pha_eks": W("eksfoliasi", 2),
    "kandungan": W("Kandungan"), "the": W("The"), "peeling": W("Peeling"),
    "pemula": W("Untuk"), "seminggu": W("seminggu"),
    "ikuti": W("Ikuti"), "pelembap": W("pelembap"), "sunscreen": W("sunscreen"), "keesokan": W("keesokan"),
    "ingat": W("Ingat"), "bukan": W("bukan"), "lantai": W("lantai"), "gosok2": W("digosok", 1),
    "nah": W("Nah"), "atau": W("atau"), "tahu": W("tahu"),
}
EV = {k: round(v, 3) for k, v in EV.items()}

# ---------------------------------------------------------------- adegan
# [id, mulai] -> selesai = mulai adegan berikutnya; transisi = cara adegan ini MASUK
SCENES = [
    ("hook", 0.0, "none"),
    ("lupa", 3.98, "zoom"),
    ("renew", 7.05, "wipe"),
    ("dead", 11.95, "push"),
    ("scrub", 18.75, "whip"),
    ("salah", EV["salah"] - 0.06, "cut"),
    ("barrier", EV["eksfo"] - 0.12, "zoom"),
    ("solusi", 28.5, "wipe"),
    ("aha", 34.15, "push"),
    ("bha", 37.12, "push"),
    ("pha", 39.32, "push"),
    ("produk", 42.42, "zoom"),
    ("pemula", 47.02, "whip"),
    ("langkah", 49.45, "push"),
    ("lantai", 55.0, "wipe"),
    ("cta", 59.35, "zoom"),
]
scenes = []
for i, (sid, s, tr) in enumerate(SCENES):
    e = SCENES[i + 1][1] if i + 1 < len(SCENES) else END
    scenes.append({"id": sid, "s": s, "e": e, "in": tr})

# ---------------------------------------------------------------- sound effect
# (detik, nama, gain dB, pan -1..1). Nama = fungsi di make_edu_audio.py
SFX = []


def sfx(t, name, db=0.0, pan=0.0):
    SFX.append({"t": round(t, 3), "n": name, "db": db, "pan": pan})


TR_SOUND = {"zoom": "whoosh_up", "wipe": "swish", "push": "whoosh", "whip": "whip", "cut": None, "none": None}
for sc in scenes[1:]:
    nm = TR_SOUND[sc["in"]]
    if nm:
        sfx(sc["s"] - 0.18, nm, -6, 0.0)

# hook
sfx(0.0, "riser_short", -10)
sfx(0.12, "boom_soft", -6)
sfx(EV["mahal"] - 0.04, "cash", -7, 0.3)
for k, x in enumerate([-0.5, 0.0, 0.5]):
    sfx(0.3 + k * 0.14, "pop", -12, x)
sfx(EV["kusam"], "dull_thud", -5)
sfx(EV["tekstur"] + 0.05, "crackle", -9)
# lupa
sfx(EV["jangan"], "tick_tock", -12)
sfx(EV["satu"] - 0.05, "impact", -3)
sfx(EV["penting"], "shimmer", -11, 0.2)
# renew
sfx(EV["tahukah"], "ui_bloop", -9)
for k in range(3):
    sfx(EV["tahukah"] + 0.55 + k * 0.32, "layer_slide", -10, -0.3 + 0.3 * k)
for k in range(7):
    sfx(EV["perbarui"] + k * 0.17, "bubble", -13, -0.6 + 0.2 * k)
# dead cells
for k in range(8):
    sfx(EV["menumpuk"] + k * 0.11, "stack", -11, -0.5 + 0.14 * k)
sfx(EV["kusam2"], "pop_hi", -7, -0.4)
sfx(EV["kasar"], "pop_hi", -7, 0.0)
sfx(EV["makeup"], "pop_hi", -7, 0.4)
# scrub
sfx(EV["gosok"], "scrub_loop", -8)
for k in range(7):
    sfx(EV["setiap"] + k * 0.09, "tick", -10, -0.6 + 0.2 * k)
# SALAH
sfx(EV["salah"] - 0.03, "stamp", 0)
sfx(EV["salah"] - 0.03, "buzzer", -9)
# barrier
for k in range(6):
    sfx(EV["eksfo"] + 0.08 + k * 0.1, "brick", -11, -0.5 + 0.2 * k)
sfx(EV["iritasi"], "sizzle", -10)
sfx(EV["rusak"], "crack", -4)
sfx(EV["rusak"] + 0.45, "crack_small", -8, 0.4)
# solusi
sfx(EV["solusi"] + 0.1, "sparkle_rise", -9)
sfx(EV["aha"], "pluck_1", -6, -0.4)
sfx(EV["bha"], "pluck_2", -6, 0.0)
sfx(EV["pha"], "pluck_3", -6, 0.4)
# AHA / BHA / PHA
sfx(EV["aha2"], "molecule", -8)
sfx(EV["angkat"], "fizz", -8)
for k in range(5):
    sfx(EV["angkat"] + 0.25 + k * 0.16, "lift", -14, -0.4 + 0.2 * k)
sfx(EV["bha2"], "molecule", -8)
sfx(EV["pori"] - 0.1, "suction", -6)
sfx(EV["pori"] + 0.45, "pop_hi", -10)
sfx(EV["pha2"], "molecule", -8)
sfx(EV["pha_eks"], "silk", -9)
# produk
sfx(EV["kandungan"] - 0.05, "reveal", -5)
sfx(EV["the"] - 0.05, "shimmer", -8)
sfx(EV["peeling"], "glint", -9, 0.3)
# pemula
sfx(EV["pemula"] + 0.1, "ui_bloop", -9)
sfx(EV["seminggu"], "ding", -6)
# langkah
sfx(EV["ikuti"], "check", -6)
sfx(EV["pelembap"], "check", -6)
sfx(EV["pelembap"] + 0.15, "drop", -9, -0.3)
sfx(EV["sunscreen"], "check", -6)
sfx(EV["keesokan"], "sun_swell", -8, 0.3)
# lantai
sfx(EV["bukan"] - 0.04, "boing", -8)
sfx(EV["gosok2"], "scrub_loop", -10)
# cta
sfx(EV["nah"], "pop", -7, -0.3)
sfx(EV["nah"] + 0.15, "pop", -7, 0.3)
sfx(EV["atau"], "ui_bloop", -9)
sfx(EV["tahu"] + 0.4, "save_chime", -6)
SFX.sort(key=lambda x: x["t"])

data = {
    "fps": FPS,
    "durationInFrames": int(round(END * FPS)),
    "end": END,
    "ev": EV,
    "scenes": scenes,
    "captions": captions,
    "sfx": SFX,
}
json.dump(data, open(os.path.join(ROOT, "src", "edu.json"), "w"), ensure_ascii=False, indent=1)
print(f"{len(scenes)} adegan, {len(captions)} caption, {len(SFX)} SFX, {data['durationInFrames']} frame")
