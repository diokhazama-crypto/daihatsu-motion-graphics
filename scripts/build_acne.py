"""Video edukasi "Jerawat Balik Lagi? Bukan Karena Kamu Jorok" -> src/acne.json

Alur mengikuti CLAUDE.md + data cakey v2 (hook kuat di frame 0, "Salah!" maju ke ±5 dtk, kartu terkunci).
VO Google TTS 42,4 dtk -> jeda panjang dirapatkan (tanpa memotong kata) lalu dipercepat 4% (pitch tetap) -> ±38 dtk.

  python3 scripts/build_acne.py                       # assets/acne_vo.wav + src/acne.json
  python3 scripts/make_edu_audio.py src/acne.json     # public/acne_audio.wav
  npx remotion render AcneFix out/acne.mp4 --crf=20
"""
import json
import os
import re
import subprocess

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FPS = 60
SRC = os.path.join(ROOT, "assets", "acne_vo_raw.wav")
OUT = os.path.join(ROOT, "assets", "acne_vo.wav")
TEMPO = 1.04
SR = 24000

raw = json.load(open(os.path.join(ROOT, "scripts", "acne_words.json")))
words = []
for w in raw:
    if w["w"].startswith("-") and words:
        words[-1]["w"] += w["w"]
        words[-1]["e"] = w["e"]
    else:
        words.append(dict(w))
FIX = {"Jurawat": "Jerawat", "lagi,": "lagi,", "kekencangan,": "kekencengan,", "pake": "pakai", "Kalo": "Kalau", "gak": "nggak",
       "Komen.": "Komen!", "Salah,": "Salah!", "peroksida.": "peroxide.", "Salah.": "Salah!"}
out = []
for w in words:
    t = FIX.get(w["w"], w["w"])
    if t == "sali":
        out.append({"w": "salicylic", "s": w["s"], "e": w["e"]})
        continue
    if t in ("silik",):
        out[-1]["e"] = w["e"]
        continue
    if t == "asid":
        t = "acid"
    out.append({"w": t, "s": w["s"], "e": w["e"]})
words = out
for w in words:
    if w["w"] == "Salah!":  # whisper telat ±1 dtk; onset dari envelope energi (9,5)
        w["s"], w["e"] = 9.45, 10.55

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
runs = [(s, 9.25) if abs(s - 8.23) < 0.05 else (s, e) for s, e in runs]  # napas sebelum "Salah!" ikut dipotong
BREAKS = [5.62, 7.11, 15.61, 26.92]  # sebelum "bikin kamu kaget", "Terus", "Satu", "Solusinya"


def keep_len(s, e):
    if abs(e - 9.25) < 0.05:
        return 0.30
    if abs(s - 10.6) < 0.05:
        return 0.34
    if any(abs(e - b) < 0.05 for b in BREAKS):
        return 0.28
    return 0.16


cuts = []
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
EMPH = {"jerawat", "jorok", "tiga", "ketiga", "kaget", "pencet", "salah", "meradang", "bekas", "pori", "mampet", "tangan",
        "kekencengan", "berminyak", "pelembap", "sunscreen", "salicylic", "acid", "benzoyl", "peroxide", "dokter", "nyeri",
        "sabar", "komen", "bukan"}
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
    "jerawat": W("Jerawat"), "balik": W("balik"), "bukan": W("bukan"), "jorok": W("jorok,"), "ada": W("ada"),
    "tiga0": W("tiga", 0, True), "ketiga": W("ketiga"), "kaget": W("kaget,"), "terus": W("Terus"), "langsung": W("langsung"),
    "pencet": W("pencet.", 0, True), "salah": W("Salah!"), "dipencet": W("dipencet"), "meradang": W("meradang,"),
    "ujungnya": W("ujungnya"), "bekas": W("bekas", 0), "pergi": W("pergi."),
    "satu": W("Satu,", 0, True), "pori": W("pori"), "mampet": W("mampet"), "minyak": W("minyak"), "mati": W("mati."),
    "dua": W("Dua,", 0, True), "tangan": W("tangan"), "nempel": W("nempel"),
    "tiga": W("tiga,", 0, True), "cuci": W("cuci", 0), "kekencengan": W("kekencengan,"), "berminyak": W("berminyak."),
    "solusinya": W("Solusinya,"), "cuci2": W("cuci", 1), "dua_kali": W("dua", 0, True), "pelan": W("pelan"),
    "pakai": W("pakai"), "pelembap": W("pelembap"), "sunscreen": W("sunscreen."),
    "ringan": W("ringan,"), "salicylic": W("salicylic"), "benzoyl": W("benzoyl"),
    "kalau": W("Kalau"), "gede": W("gede,"), "nyeri": W("nyeri"), "bekas2": W("bekas", 1), "dokter": W("dokter"),
    "kamu_tim": W("Kamu", 0, True), "pencet2": W("pencet", 1), "atau": W("atau", 2), "sabar": W("sabar?"), "komen": W("Komen!"),
}
EV["dua_kali"] = W("dua", 1)  # "dua kali sehari" (huruf kecil)
EV = {k: round(v, 3) for k, v in EV.items()}

SCENES = [
    ("hook", 0.0, "none"),
    ("pencet", EV["terus"] - 0.08, "zoom"),
    ("salah", EV["salah"] - 0.04, "cut"),
    ("akibat", EV["dipencet"] - 0.15, "iris"),
    ("sebab", EV["satu"] - 0.12, "liquid"),
    ("cara", EV["solusinya"] - 0.1, "stripes"),
    ("dokter", EV["kalau"] - 0.1, "flip"),
    ("cta", EV["kamu_tim"] - 0.1, "iris"),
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
for k in range(3):
    sfx(0.4 + k * 0.12, "stack", -10, -0.4 + 0.4 * k)
sfx(E_["bukan"], "pop_hi", -8)
sfx(E_["jorok"], "buzzer", -12)
sfx(E_["jorok"] + 0.1, "bass_hit", -7)
sfx(E_["ada"], "ui_bloop", -10)
sfx(E_["ketiga"], "tick_tock", -11)
sfx(E_["kaget"], "pop_hi", -9)
# pencet
sfx(E_["terus"] - 0.1, "swish", -9)
sfx(E_["pencet"] - 0.25, "pump", -8)
sfx(E_["pencet"] + 0.05, "splat", -7)
sfx(E_["pencet"] + 0.05, "dull_thud", -8)
# salah
sfx(E_["salah"] - 0.5, "riser_short", -8)
sfx(E_["salah"], "stamp", 0)
sfx(E_["salah"], "bass_hit", -3)
sfx(E_["salah"], "buzzer", -10)
# akibat
sfx(E_["dipencet"], "pump", -9)
sfx(E_["meradang"], "boing", -10)
sfx(E_["meradang"] + 0.1, "crackle", -12)
sfx(E_["ujungnya"], "cloud", -12)
sfx(E_["bekas"], "dull_thud", -8)
sfx(E_["pergi"] - 0.2, "reveal", -10)
# sebab
for n_, key_ in enumerate(("open1", "open2", "open3")):
    sfx(E_[key_] - 0.1, "flip", -6)
    sfx(E_[key_] - 0.15, f"rise_{n_ + 1}", -8 + n_)
    sfx(E_[key_] + 0.2, "glint", -12, 0.3)
sfx(E_["open3"] + 0.1, "bass_hit", -8)
sfx(E_["pori"], "bubble", -12)
sfx(E_["nempel"], "pop", -11)
sfx(E_["kekencengan"], "sponge", -9)
sfx(E_["berminyak"], "slurp", -12)
# cara
for k, key_ in enumerate(("cuci2", "pelembap", "salicylic")):
    sfx(E_[key_] - 0.1, "check", -9)
for k in range(4):
    sfx(E_["cuci2"] + 0.2 + k * 0.3, "squish", -10, -0.3 + 0.2 * k)
sfx(E_["sunscreen"], "shimmer", -10)
sfx(E_["salicylic"], "glint", -9, -0.3)
sfx(E_["benzoyl"], "glint", -9, 0.3)
# dokter
sfx(E_["gede"], "pop", -9, -0.3)
sfx(E_["nyeri"], "pop", -9)
sfx(E_["bekas2"], "pop", -9, 0.3)
sfx(E_["dokter"], "save_chime", -10)
# cta
sfx(E_["kamu_tim"], "ui_bloop", -9)
sfx(E_["pencet2"], "pluck_1", -6, -0.4)
sfx(E_["atau"], "vs_hit", -5)
sfx(E_["sabar"] - 0.1, "pluck_3", -6, 0.4)
sfx(E_["komen"], "stinger", -5)
sfx(E_["komen"] + 0.2, "save_chime", -8)
SFX.sort(key=lambda x: x["t"])

data = {
    "fps": FPS,
    "durationInFrames": int(round(END * FPS)),
    "end": END,
    "vo": "assets/acne_vo.wav",
    "audio": "acne_audio.wav",
    "bgm": "assets/acne_bgm_none.mp3",
    "music": {
        "bpm": 104,
        "prog": [[48, 52, 55, 59], [45, 48, 52, 55], [41, 45, 48, 52], [43, 47, 50, 55]],
        "drums_in": 0.0,
        "lift": EV["solusinya"],
        "gate": [EV["salah"], EV["salah"] + 0.9],
    },
    "ev": EV,
    "scenes": scenes,
    "captions": captions,
    "sfx": SFX,
}
json.dump(data, open(os.path.join(ROOT, "src", "acne.json"), "w"), ensure_ascii=False, indent=1)
print(f"VO {VO_END:.2f} dtk, video {END} dtk, {len(scenes)} adegan, {len(captions)} caption, {len(SFX)} SFX")
for sc in scenes:
    print(sc)
print({k: EV[k] for k in ("bukan", "kaget", "salah", "satu", "dua", "tiga", "solusinya", "kalau", "kamu_tim", "komen")})
