"""Timeline video edukasi "Ketiak gelap" (EduKetiak, 30 fps) -> src/ketiak.json

Semua animasi & sound effect dikunci ke KATA di voiceover (scripts/ketiak_words.json,
transkripsi faster-whisper large-v3 dengan timestamp per kata).

  python3 scripts/build_ketiak.py
  EDU_JSON=src/ketiak.json EDU_OUT=public/ketiak_audio.wav python3 scripts/make_edu_audio.py assets/ketiak_vo.wav
  npx remotion render EduKetiak out/edu_ketiak.mp4 --crf=18 --audio-bitrate=320k
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FPS = 30
END = 61.0  # VO 59.95 + napas untuk ajakan komentar

raw = json.load(open(os.path.join(ROOT, "scripts", "ketiak_words.json")))

words = []
for w in raw:
    if w["w"].startswith("-") and words:  # "sehari -hari", "tiba -tiba"
        words[-1]["w"] += w["w"]
        words[-1]["e"] = w["e"]
    else:
        words.append(dict(w))

# koreksi waktu (dicek dari gelombang suara): "Jangan!" diucapkan 27.95-28.9
for w in words:
    if w["w"] == "Jangan!":
        w["s"], w["e"] = 27.93, 28.9
    if w["w"] == "bersih.":
        w["e"] = 27.42

# ejaan caption. Nama produk = hasil dengar transkripsi, cek ulang ejaannya.
FIX = {"kelembakan": "kelembapan", "dibiarin": "dibiarin"}
for w in words:
    w["w"] = FIX.get(w["w"], w["w"])


def key(s):
    return re.sub(r"[^\w-]", "", s).lower()


def W(text, nth=0):
    hits = [w for w in words if key(w["w"]) == key(text)]
    return hits[nth]["s"]


# ---------------------------------------------------------------- caption
EMPH = {"salah", "besar", "kebiasaan", "gelap", "gesekan", "ketat", "iritasi", "cocok", "melanin",
        "meningkat", "jangan", "keras", "memperburuk", "nyaman", "lembut", "kelembapan", "niacinamide",
        "meratakan", "menggelap", "menebal", "dokter", "berbeda", "sehat", "cukur", "waxing", "dibiarin"}
NOBREAK = {"Brightening"}
caps, cur = [], []
for i, w in enumerate(words):
    cur.append(i)
    txt = " ".join(words[j]["w"] for j in cur)
    end_punct = w["w"][-1] in ".,!?"
    nxt = words[i + 1] if i + 1 < len(words) else None
    gap = nxt["s"] - w["e"] if nxt else 9
    if w["w"] in NOBREAK and not end_punct:
        continue
    if end_punct or len(cur) >= 4 or len(txt) >= 20 or gap > 0.35:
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

# ---------------------------------------------------------------- titik peristiwa (detik)
EV = {
    "ketiak": W("Ketiak"), "mandi": W("mandi"), "salah": W("Salah"), "besar": W("besar"),
    "ternyata": W("Ternyata"), "beberapa": W("beberapa"), "kebiasaan": W("kebiasaan"), "sehari": W("sehari-hari"),
    "warna": W("warna"), "gelap": W("gelap", 1),
    "pertama": W("Pertama"), "gesekan": W("gesekan"), "pakaian": W("pakaian"), "ketat": W("ketat"),
    "kedua": W("Kedua"), "mencukur": W("mencukur"), "bulu": W("bulu"), "iritasi": W("iritasi"),
    "ketiga": W("Ketiga"), "produk": W("produk"), "tidak": W("tidak"), "cocok": W("cocok"), "kondisi": W("kondisi"),
    "ketika": W("Ketika"), "iritasi2": W("iritasi", 1), "berulang": W("berulang"), "melanin": W("melanin"),
    "meningkat": W("meningkat"), "meninggalkan": W("meninggalkan"), "gelap3": W("gelap", 2),
    "terus": W("Terus"), "digosok": W("digosok"), "bersih": W("bersih"),
    "jangan": W("Jangan"), "menggosok": W("Menggosok"), "keras": W("keras"), "memperburuk": W("memperburuk"),
    "iritasi3": W("iritasi", 2),
    "mulailah": W("Mulailah"), "nyaman": W("nyaman"), "pakaian2": W("pakaian", 1), "mencukur2": W("mencukur", 1), "lembut": W("lembut"),
    "menjaga": W("menjaga"), "kelembapan": W("kelembapan"),
    "kamu": W("Kamu"), "perawatan": W("perawatan"), "seperti": W("seperti"), "underarm": W("Underarm"),
    "niacinamide": W("niacinamide"), "membantu": W("membantu"), "meratakan": W("meratakan"),
    "namun": W("Namun"), "tiba": W("tiba-tiba"), "menggelap": W("menggelap"), "menebal": W("menebal"),
    "sebaiknya": W("sebaiknya"), "periksakan": W("periksakan"), "dokter": W("dokter"),
    "ingat": W("Ingat"), "setiap": W("setiap"), "berbeda": W("berbeda"), "penting": W("penting"), "sehat": W("sehat"),
    "nah": W("Nah"), "cukur": W("cukur"), "waxing": W("waxing"), "dibiarin": W("dibiarin"),
}
EV = {k: round(v, 3) for k, v in EV.items()}

# ---------------------------------------------------------------- adegan (transisi = cara adegan MASUK)
SCENES = [
    ("mitos", 0.0, "none"),
    ("salah", EV["salah"] - 0.05, "cut"),
    ("kebiasaan", 3.28, "zoom"),
    ("gesekan", EV["pertama"] - 0.1, "push"),
    ("cukur", EV["kedua"] - 0.1, "push"),
    ("produk", EV["ketiga"] - 0.1, "push"),
    ("melanin", EV["ketika"] - 0.08, "zoom"),
    ("gosok", EV["terus"] - 0.1, "whip"),
    ("jangan", EV["jangan"] - 0.05, "cut"),
    ("mulai", EV["mulailah"] - 0.12, "wipe"),
    ("niacin", EV["kamu"] - 0.1, "zoom"),
    ("dokter", EV["namun"] - 0.1, "push"),
    ("ingat", EV["ingat"] - 0.1, "wipe"),
    ("cta", EV["nah"] - 0.06, "zoom"),
]
scenes = []
for i, (sid, s, tr) in enumerate(SCENES):
    e = SCENES[i + 1][1] if i + 1 < len(SCENES) else END
    scenes.append({"id": sid, "s": round(s, 3), "e": round(e, 3), "in": tr})

CHAPTERS = [("MITOS", "mitos"), ("PENYEBAB", "kebiasaan"), ("PROSES", "melanin"), ("SALAH KAPRAH", "gosok"),
            ("PERAWATAN", "mulai"), ("WASPADA", "dokter"), ("KAMU?", "cta")]
chapters = [[n, next(s["s"] for s in scenes if s["id"] == sid)] for n, sid in CHAPTERS]

# ---------------------------------------------------------------- sound effect (fungsi di make_edu_audio.py)
SFX = []


def sfx(t, name, db=0.0, pan=0.0):
    SFX.append({"t": round(t, 3), "n": name, "db": db, "pan": pan})


TR = {"zoom": "whoosh_up", "wipe": "swish", "push": "whoosh", "whip": "whip"}
for sc in scenes[1:]:
    if sc["in"] in TR:
        sfx(sc["s"] - 0.18, TR[sc["in"]], -6)

sfx(0.0, "riser_short", -10)
sfx(0.1, "boom_soft", -6)
for k in range(6):
    sfx(EV["mandi"] - 0.1 + k * 0.08, "drop", -14, -0.5 + 0.2 * k)
sfx(EV["salah"] - 0.03, "stamp", 0)
sfx(EV["salah"] - 0.03, "buzzer", -9)
sfx(EV["besar"], "impact", -6)
# kebiasaan
sfx(EV["ternyata"], "ui_bloop", -9)
sfx(EV["beberapa"], "pluck_1", -7, -0.4)
sfx(EV["kebiasaan"], "pluck_2", -7, 0.0)
sfx(EV["sehari"], "pluck_3", -7, 0.4)
sfx(EV["warna"], "layer_slide", -9)
sfx(EV["gelap"], "dull_thud", -5)
# gesekan
sfx(EV["pertama"], "ding", -8)
for k in range(6):
    sfx(EV["gesekan"] + k * 0.3, "swish", -16, -0.5 if k % 2 else 0.5)
sfx(EV["ketat"], "stack", -8)
# cukur
sfx(EV["kedua"], "ding", -8)
sfx(EV["mencukur"] + 0.1, "scrub_loop", -12)
sfx(EV["iritasi"], "sizzle", -9)
for k in range(4):
    sfx(EV["iritasi"] + 0.1 + k * 0.1, "pop_hi", -13, -0.3 + 0.2 * k)
# produk
sfx(EV["ketiga"], "ding", -8)
sfx(EV["produk"], "reveal", -9)
sfx(EV["cocok"], "buzzer", -13)
sfx(EV["kondisi"], "crack_small", -10)
# melanin
for k in range(3):
    sfx(EV["iritasi2"] + k * 0.28, "impact", -10 - k, -0.3 + 0.3 * k)
sfx(EV["melanin"], "molecule", -7)
for k in range(8):
    sfx(EV["melanin"] + 0.2 + k * 0.12, "bubble", -14, -0.6 + 0.17 * k)
sfx(EV["meningkat"], "sparkle_rise", -10)
sfx(EV["gelap3"], "dull_thud", -5)
# gosok / jangan
sfx(EV["digosok"], "scrub_loop", -7)
sfx(EV["jangan"] - 0.03, "stamp", 0)
sfx(EV["jangan"] - 0.03, "buzzer", -9)
sfx(EV["menggosok"], "ui_bloop", -10, -0.4)
sfx(EV["keras"], "pop", -9, 0.4)
sfx(EV["memperburuk"], "pop", -9, 0.0)
sfx(EV["iritasi3"], "crack", -7)
# mulai
sfx(EV["pakaian2"], "check", -6)
sfx(EV["lembut"] - 0.1, "check", -6)
sfx(EV["kelembapan"], "check", -6)
sfx(EV["kelembapan"] + 0.15, "drop", -9, -0.3)
# niacinamide
sfx(EV["perawatan"], "reveal", -6)
sfx(EV["seperti"] + 0.2, "glint", -9, 0.3)
sfx(EV["niacinamide"], "molecule", -7)
sfx(EV["membantu"], "fizz", -10)
sfx(EV["meratakan"], "silk", -8)
# dokter
sfx(EV["namun"], "tick_tock", -12)
sfx(EV["menggelap"], "dull_thud", -7, -0.3)
sfx(EV["menebal"], "brick", -8, 0.3)
sfx(EV["dokter"], "ding", -6)
# ingat
for k in range(6):
    sfx(EV["setiap"] - 0.3 + k * 0.1, "pop", -13, -0.6 + 0.24 * k)
sfx(EV["sehat"], "shimmer", -8)
# cta
sfx(EV["nah"], "pop", -7, -0.3)
sfx(EV["cukur"], "ui_bloop", -9, -0.4)
sfx(EV["waxing"], "ui_bloop", -9, 0.0)
sfx(EV["dibiarin"], "ui_bloop", -9, 0.4)
sfx(EV["dibiarin"] + 0.9, "save_chime", -6)
SFX.sort(key=lambda x: x["t"])

# musik: drum masuk di "Ternyata", hening di dua hentakan (SALAH / JANGAN), arpeggio penuh di perawatan
music = {
    "drum_in": EV["ternyata"],
    "arp_up": EV["mulailah"],
    "cuts": [[EV["salah"], EV["ternyata"]], [EV["jangan"], EV["menggosok"]]],
}

data = {
    "fps": FPS,
    "durationInFrames": int(round(END * FPS)),
    "end": END,
    "ev": EV,
    "scenes": scenes,
    "chapters": chapters,
    "captions": captions,
    "sfx": SFX,
    "music": music,
}
json.dump(data, open(os.path.join(ROOT, "src", "ketiak.json"), "w"), ensure_ascii=False, indent=1)
print(f"{len(scenes)} adegan, {len(captions)} caption, {len(SFX)} SFX, {data['durationInFrames']} frame")
