"""Timeline video "Udah Pakai Sunscreen, Kok Tetap Kusam & Flek?" -> src/sun.json

Narasi asli (assets/sun_vo.wav) memuat kalimat "...kamu bisa coba nama produk." (placeholder ikut terbaca TTS),
jadi bagian 54.75-60.30 dtk dipotong -> assets/sun_vo_cut.wav (lihat CUT di bawah).

  python3 scripts/build_sun.py
  python3 scripts/make_edu_audio.py src/sun.json      # public/sun_audio.wav
  npx remotion render SunscreenEdu "out/Udah Pakai Sunscreen, Kok Tetap Kusam & Flek.mp4"
"""
import json
import os
import re
import subprocess
import wave

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FPS = 30
END = 70.2
CUT = (54.75, 60.30)
SRC = os.path.join(ROOT, "assets", "sun_vo.wav")
DST = os.path.join(ROOT, "assets", "sun_vo_cut.wav")


def cut_audio():
    sr = 24000
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", SRC, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"],
                         check=True, capture_output=True).stdout
    a = np.frombuffer(raw, np.float32).copy()
    c1, c2, f = int(CUT[0] * sr), int(CUT[1] * sr), int(0.03 * sr)
    x, y = a[:c1].copy(), a[c2:].copy()
    r = np.linspace(1, 0, f)
    x[-f:] *= r
    y[:f] *= r[::-1]
    o = np.concatenate([x[:-f], x[-f:] + y[:f], y[f:]])
    with wave.open(DST, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes((np.clip(o, -1, 1) * 32767).astype(np.int16).tobytes())


if os.path.exists(SRC) and not os.path.exists(DST):
    cut_audio()

raw = json.load(open(os.path.join(ROOT, "scripts", "sun_words.json")))
D = CUT[1] - CUT[0]
words = []
for w in raw:
    if w["s"] >= CUT[0] - 0.3 and w["s"] < CUT[1]:
        continue  # kalimat produk (termasuk "Kalau" pembukanya)
    w = dict(w)
    if w["s"] >= CUT[1]:
        w["s"] -= D
        w["e"] -= D
    if w["w"].startswith("-") and words:
        words[-1]["w"] += w["w"]
        words[-1]["e"] = w["e"]
        continue
    words.append(w)


# koreksi timestamp: dibandingkan dengan onset gelombang suara (whisper telat di 15-22 dtk)
def corr(s):
    if 14.9 <= s < 19.95:
        return s - 0.48
    if 19.95 <= s < 22.4:
        return s - 0.26
    return s - 0.08


for w in words:
    w["s"], w["e"] = round(max(0, corr(w["s"])), 3), round(max(0, corr(w["e"])), 3)
for w in words:
    if w["w"] == "Salah!":
        w["s"], w["e"] = 14.76, 15.45

FIX = {"pake": "pakai", "pakenya": "pakainya", "flag?": "flek?", "flag": "flek", "dibawah": "di bawah",
       "Broad": "broad", "Spectrum": "spectrum", "Rajin": "rajin", "2": "dua", "30.": "30."}
out = []
for w in words:
    t = FIX.get(w["w"], w["w"])
    if w["w"] == "bahan" and out and out[-1]["w"] == "ada":
        out[-1]["w"] = "rebahan"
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
EMPH = {"sunscreen", "kusam", "belang", "flek", "keliru", "mendung", "ruangan", "salah", "uva", "awan", "kaca",
        "penuaan", "dini", "sedikit", "tipis-tipis", "spf", "payung", "bolong-bolong", "hujan", "dua", "jari",
        "broad", "spectrum", "30", "jam", "wudu", "berkeringat", "pantai", "kampus", "kantor", "jendela",
        "reapply", "oles", "seharian"}
NOBREAK = {"broad", "SPF", "dua", "flek", "penuaan", "cuci", "tim", "sekali", "di", "kulit"}
caps, cur = [], []
for i, w in enumerate(words):
    cur.append(i)
    end_punct = w["w"][-1] in ".,!?"
    nxt = words[i + 1] if i + 1 < len(words) else None
    if w["w"] in NOBREAK and not end_punct:
        continue
    txt = " ".join(words[j]["w"] for j in cur)
    gap = nxt["s"] - w["e"] if nxt else 9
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

# ---------------------------------------------------------------- peristiwa
EV = {
    "pernah": W("Pernah"), "sunscreen": W("sunscreen"), "tapi": W("tapi"), "kusam": W("kusam"),
    "belang": W("belang"), "muncul": W("muncul"), "flek": W("flek?"),
    "jangan": W("Jangan-jangan"), "cara": W("cara"), "keliru": W("keliru"),
    "banyak": W("Banyak"), "ruangan": W("ruangan"), "cuaca": W("cuaca"), "mendung": W("mendung"),
    "nggak2": W("nggak", 1), "salah": W("Salah"),
    "sinar": W("Sinar"), "uva": W("UVA"), "menembus": W("menembus"), "awan": W("awan"), "kaca": W("kaca"),
    "sinar2": W("Sinar", 1), "berperan": W("berperan"), "penuaan": W("penuaan"), "flek2": W("flek", 1),
    "kusam2": W("kusam", 1),
    "masalah": W("Masalah"), "jumlahnya": W("jumlahnya"), "sedikit": W("sedikit"), "dioles": W("dioles"),
    "tipis": W("tipis-tipis"), "perlindungannya": W("perlindungannya"), "jauh": W("jauh"), "spf": W("SPF"),
    "kemasan": W("kemasan"),
    "bayangkan": W("Bayangkan"), "payung": W("payung"), "bolong": W("bolong-bolong"),
    "kelihatannya": W("Kelihatannya"), "terlindungi": W("terlindungi"), "padahal": W("padahal"), "hujan": W("hujan"),
    "nah": W("Nah"), "gunakan": W("gunakan"), "sepanjang": W("sepanjang"), "dua": W("dua"), "jari": W("jari"),
    "wajah": W("wajah"), "leher": W("leher"),
    "pilih": W("Pilih"), "berlabel": W("berlabel"), "broad": W("broad"), "spf2": W("SPF", 1),
    "minimal": W("minimal"), "tigapuluh": W("30"),
    "kalau3": W("Kalau", 2), "luar": W("luar"), "keringat": W("berkeringat"), "cuci": W("cuci"),
    "wudu": W("wudu"), "ulangi": W("ulangi"), "duajam": W("dua", 1), "jam": W("jam"),
    "ingat": W("Ingat"), "pantai": W("pantai"), "kulitmu": W("Kulitmu"), "kampus": W("kampus"),
    "kantor": W("kantor"), "rebahan": W("rebahan"), "jendela2": W("jendela", 1),
    "sekarang": W("Sekarang"), "penasaran": W("penasaran"), "tim": W("tim"), "reapply": W("reapply"),
    "atau": W("atau", 2), "tim2": W("tim", 1), "oles": W("oles"), "seharian": W("seharian"),
}
EV = {k: round(v, 3) for k, v in EV.items()}

# transisi: flare | dive | blinds | burst | doors | cut | none
SCENES = [
    ("hook", 0.0, "none"),
    ("keliru", EV["jangan"] - 0.15, "flare"),
    ("mitos", EV["banyak"] - 0.2, "blinds"),
    ("salah", EV["salah"] - 0.04, "cut"),
    ("uva", EV["sinar"] - 0.15, "burst"),
    ("efek", EV["sinar2"] - 0.15, "dive"),
    ("sedikit", EV["masalah"] - 0.2, "doors"),
    ("payung", EV["bayangkan"] - 0.15, "flare"),
    ("takaran", EV["nah"] - 0.15, "burst"),
    ("label", EV["pilih"] - 0.3, "blinds"),
    ("reapply", EV["kalau3"] - 0.2, "dive"),
    ("ingat", EV["ingat"] - 0.15, "doors"),
    ("cta", EV["sekarang"] - 0.2, "flare"),
]
scenes = []
for i, (sid, s, tr) in enumerate(SCENES):
    e = SCENES[i + 1][1] if i + 1 < len(SCENES) else END
    scenes.append({"id": sid, "s": round(s, 3), "e": round(e, 3), "in": tr})

# ---------------------------------------------------------------- SFX
SFX = []


def sfx(t, name, db=0.0, pan=0.0):
    SFX.append({"t": round(t, 3), "n": name, "db": db, "pan": pan})


TR = {"flare": ["flare"], "blinds": ["swish", "tick"], "burst": ["whoosh_up", "glint"], "dive": ["whoosh", "riser_short"],
      "doors": ["whip"], "cut": [], "none": []}
for sc in scenes[1:]:
    for k, nm in enumerate(TR[sc["in"]]):
        sfx(sc["s"] - 0.3 + k * 0.14, nm, -8 - k * 4, 0)

E_ = EV
# hook
sfx(0.0, "sun_swell", -8)
sfx(0.15, "ray", -12, -0.3)
sfx(E_["sunscreen"], "pump", -8, 0.3)
sfx(E_["sunscreen"] + 0.3, "silk", -10)
sfx(E_["kusam"], "dull_thud", -8)
sfx(E_["belang"], "swish", -11, -0.3)
sfx(E_["belang"] + 0.1, "pop", -12)
for k in range(5):
    sfx(E_["flek"] - 0.1 + k * 0.09, "spot", -10, -0.5 + 0.25 * k)
# keliru
sfx(E_["cara"], "ui_bloop", -10)
sfx(E_["keliru"], "tick_tock", -12)
# mitos
sfx(E_["ruangan"], "pop", -10, -0.4)
sfx(E_["cuaca"], "cloud", -8, 0.3)
sfx(E_["mendung"] + 0.1, "wind", -12, 0.3)
sfx(E_["nggak2"], "check", -10)
# salah
sfx(E_["salah"] - 0.03, "stamp", 0)
sfx(E_["salah"] - 0.03, "glass", -8)
sfx(E_["salah"] + 0.05, "crack", -9)
# uva
sfx(E_["sinar"] + 0.1, "sun_swell", -10)
for k in range(3):
    sfx(E_["uva"] + k * 0.2, "ray", -8, -0.4 + 0.4 * k)
sfx(E_["awan"] - 0.05, "cloud", -10)
sfx(E_["awan"] + 0.1, "ray", -9)
sfx(E_["kaca"], "glass", -8, 0.2)
sfx(E_["kaca"] + 0.2, "ray", -9, 0.2)
# efek
sfx(E_["berperan"], "meter", -10)
sfx(E_["penuaan"], "crackle", -10)
sfx(E_["penuaan"] + 0.1, "pluck_1", -9, -0.4)
for k in range(4):
    sfx(E_["flek2"] + k * 0.08, "spot", -10, 0.1 * k)
sfx(E_["flek2"], "pluck_2", -9)
sfx(E_["kusam2"], "pluck_3", -9, 0.4)
# sedikit
sfx(E_["masalah"], "impact", -12)
sfx(E_["jumlahnya"], "drop", -9)
sfx(E_["dioles"], "silk", -9)
sfx(E_["tipis"], "swish", -11)
for k in range(4):
    sfx(E_["perlindungannya"] + 0.2 + k * 0.15, "ray", -13, -0.4 + 0.25 * k)
sfx(E_["jauh"], "meter", -8)
sfx(E_["spf"], "dull_thud", -9)
# payung
sfx(E_["payung"], "pop_hi", -9)
sfx(E_["bolong"], "pop", -10)
sfx(E_["bolong"] + 0.15, "pop", -12)
sfx(E_["kelihatannya"] - 0.2, "rain", -9)
sfx(E_["terlindungi"], "check", -10)
sfx(E_["padahal"], "rain", -6)
sfx(E_["hujan"], "buzzer", -14)
# takaran
sfx(E_["gunakan"], "pump", -7)
sfx(E_["sepanjang"], "ruler", -8)
sfx(E_["dua"], "pluck_1", -8, -0.3)
sfx(E_["jari"], "pluck_3", -8, 0.3)
sfx(E_["wajah"], "silk", -9)
sfx(E_["leher"], "shimmer", -11)
# label
sfx(E_["berlabel"], "reveal", -8)
sfx(E_["broad"], "check", -8)
sfx(E_["spf2"] + 0.1, "meter", -9)
sfx(E_["tigapuluh"], "check", -7)
sfx(E_["tigapuluh"] + 0.3, "shield", -8)
# reapply
sfx(E_["luar"], "ray", -10, -0.4)
sfx(E_["keringat"], "drop", -8, 0)
sfx(E_["cuci"], "splash", -8, 0.4)
sfx(E_["ulangi"], "tick_loop", -8)
sfx(E_["jam"], "ding", -8)
# ingat
sfx(E_["pantai"], "buzzer", -15)
sfx(E_["kampus"], "pop", -9, -0.4)
sfx(E_["kantor"], "pop", -9, 0)
sfx(E_["rebahan"], "pop_hi", -9, 0.4)
sfx(E_["jendela2"], "shield", -9)
# cta
sfx(E_["sekarang"], "ui_bloop", -9)
sfx(E_["reapply"], "pluck_1", -6, -0.4)
sfx(E_["atau"], "vs_hit", -5)
sfx(E_["oles"], "pluck_3", -6, 0.4)
sfx(E_["seharian"] + 0.6, "save_chime", -7)
SFX.sort(key=lambda x: x["t"])

data = {
    "fps": FPS,
    "durationInFrames": int(round(END * FPS)),
    "end": END,
    "vo": "assets/sun_vo_cut.wav",
    "audio": "sun_audio.wav",
    "bgm": "assets/sun_bgm.mp3",
    "bgm_start": 0.0,
    "bgm_level": 0.30,
    "duck": 0.42,
    "music": {"gate": [EV["salah"], EV["salah"] + 0.9]},
    "ev": EV,
    "scenes": scenes,
    "captions": captions,
    "sfx": SFX,
}
json.dump(data, open(os.path.join(ROOT, "src", "sun.json"), "w"), ensure_ascii=False, indent=1)
print(f"{len(scenes)} adegan, {len(captions)} caption, {len(SFX)} SFX, {data['durationInFrames']} frame")
for s in scenes:
    print(s)
