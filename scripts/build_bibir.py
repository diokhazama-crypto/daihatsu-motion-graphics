"""Video "BIBIR KERING MAKIN PECAH-PECAH" -> src/bibir.json (alur foundation/ketiak). python3 scripts/build_bibir.py

VO asli mengucapkan "Salah." dua kali (onset energi 15.18 dan 16.68 dtk) + napas di 14.4 dtk:
yang kedua dan napasnya dipotong dulu (assets/bibir_vo_cut.wav), baru jeda dirapatkan oleh compress().
Whisper meleset ±0.5 dtk di beberapa kata kunci -> onset dikoreksi dari envelope energi (ON).
"""
import os
import subprocess

import numpy as np

from edu_common import ROOT, SR, Finder, Sfx, compress, finish, load_words

NAME = "bibir"
FIX = {"Kau": "Kamu", "diskip.": "di-skip.", "seramide.": "ceramide.", "lipbalm": "lip balm", "Salah.": "Salah!", "pernah.": "PERNAH."}
words = load_words(NAME, FIX)

# --- koreksi onset dari envelope energi (dtk, audio asli)
ON = {("Kamu", 0): 0.0, ("Ada", 0): 4.86, ("Ternyata,", 0): 20.19, ("Satu,", 0): 32.59, ("Dua,", 0): 35.51,
      ("Dan", 0): 40.53, ("tiga,", 0): 40.81, ("Bibir", 1): 44.43, ("Ketik", 0): 54.77}
seen = {}
for i, w in enumerate(words):
    k = (w["w"], seen.get(w["w"], 0))
    seen[w["w"]] = k[1] + 1
    if k in ON:
        d = ON[k] - w["s"]
        w["s"] = ON[k]
        w["e"] = max(w["e"] + min(0, d), w["s"] + 0.15)
        if i:
            words[i - 1]["e"] = min(words[i - 1]["e"], w["s"] - 0.02)

# --- potong napas + "Salah." kedua
CUTS = [(13.95, 15.05), (16.36, 17.62)]
src = os.path.join(ROOT, "assets", f"{NAME}_vo.wav")
cut_wav = os.path.join(ROOT, "assets", f"{NAME}_vo_cut.wav")
a = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", src, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                 capture_output=True).stdout, np.float32)
keep, p = [], 0.0
for s, e in CUTS:
    keep.append(a[int(p * SR):int(s * SR)])
    p = e
keep.append(a[int(p * SR):])
tmp = cut_wav + ".f32"
np.concatenate(keep).astype(np.float32).tofile(tmp)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", tmp, "-c:a", "pcm_s16le", cut_wav], check=True)
os.remove(tmp)


def shift(x):
    d = 0.0
    for s, e in CUTS:
        if x >= e:
            d += e - s
        elif x > s:
            d += x - s
    return x - d


words = [w for w in words if not any(s - 0.05 <= w["s"] < e for s, e in CUTS)]
for w in words:
    w["s"], w["e"] = round(shift(w["s"]), 3), round(shift(w["e"]), 3)
salah_cnt = sum(1 for w in words if w["w"] == "Salah!")
assert salah_cnt == 1, salah_cnt

vo_end, words = compress(NAME, words, salah_on=shift(15.18), src=cut_wav)
W = Finder(words)
EV = {
    "kamu": W("Kamu"), "kering": W("kering,"), "jilat": W("jilat"), "lembap": W("lembap,"), "eh": W("eh,"), "malah": W("malah"),
    "pecah": W("pecah-pecah?"), "ada": W("Ada"), "biar2": W("biar", 1), "tiga": W("tiga"), "hal": W("hal"), "lagi": W("lagi,"), "ketiga": W("ketiga"),
    "paling": W("paling"), "skip": W("di-skip."),
    "terus": W("Terus"), "kupas": W("kupas"), "kulit": W("kulit"), "tangan": W("tangan?"), "ngaku": W("Ngaku,"), "ketik": W("ketik"),
    "pernah": W("PERNAH."),
    "salah": W("Salah!"), "bibir_luka": W("Bibir"), "luka": W("luka"), "berdarah": W("berdarah."),
    "ternyata": W("Ternyata,"), "liur": W("liur"), "cepat": W("cepat"), "menguap": W("menguap"), "bawa": W("bawa"),
    "kelembapan": W("kelembapan"), "ada2": W("Ada", 1), "enzim": W("enzim"), "pencernaan": W("pencernaan"), "iritasi": W("iritasi."),
    "makin1": W("Makin"), "dijilat": W("dijilat,"), "makin2": W("makin", 3), "kering2": W("kering."), "lingkaran": W("Lingkaran"),
    "setan": W("setan."),
    "satu": W("Satu,"), "berhenti": W("berhenti"), "jilat2": W("jilat", 1), "kupas2": W("kupas", 1),
    "dua": W("Dua,"), "pakai2": W("pakai", 1), "balm2": W("lip balm"), "petro": W("petrolatum"), "ceramide": W("ceramide."),
    "oles": W("Oles"), "tebal": W("tebal"), "tidur": W("tidur."),
    "dan3": W("Dan"), "tiga3": W("tiga,"), "balm3": W("lip balm", 1), "spf": W("SPF"), "siang": W("siang"),
    "bibir3": W("Bibir", 1), "matahari": W("matahari."),
    "bibirmu": W("Bibirmu"), "bukan": W("bukan"), "es": W("es"), "krim": W("krim,"), "jangan": W("jangan"), "dijilat2": W("dijilat", 1),
    "terus2": W("terus."),
    "kamu_tim": W("Kamu", 1), "satu_t": W("satu"), "jilat_t": W("jilat", 2), "atau": W("atau", 1), "dua_t": W("dua"),
    "kupas_t": W("kupas", 2), "komen": W("Ketik"), "komen2": W("komen."),
}
EV.update(open1=EV["satu"], open2=EV["dua"], open3=EV["tiga3"])
SC = [("hook", 0.0, "none"), ("kupas", EV["terus"] - 0.08, "zoom"), ("salah", EV["salah"] - 0.04, "cut"),
      ("luka", EV["bibir_luka"] - 0.06, "zoom"), ("uap", EV["ternyata"] - 0.12, "liquid"), ("siklus", EV["makin1"] - 0.1, "flip"),
      ("langkah", EV["satu"] - 0.15, "zoom"), ("eskrim", EV["bibirmu"] - 0.1, "stripes"), ("cta", EV["kamu_tim"] - 0.1, "iris")]
EMPH = {"bibir", "kering", "jilat", "lembap", "pecah-pecah", "tiga", "ketiga", "di-skip", "kupas", "tangan", "pernah", "salah",
        "luka", "berdarah", "liur", "menguap", "kelembapan", "enzim", "iritasi", "dijilat", "setan", "berhenti", "petrolatum",
        "ceramide", "tebal", "tidur", "spf", "siang", "matahari", "bibirmu", "es", "krim", "satu", "dua", "komen"}

s = Sfx()
# ---- 1. hook: bibir pecah sejak frame 0
s(0, "impact", -8); s(0, "bass_hit", -6); s(0.02, "crack_small", -9, 0.1)
s(0.1, "wind", -15, -0.5)
for k in range(3):
    s(0.35 + k * 0.1, "stack", -11, -0.4 + 0.4 * k)
s(EV["kering"], "pop_hi", -9, -0.3); s(EV["kering"] + 0.05, "flakes", -13)
s(EV["jilat"] - 0.05, "lick", -6, 0.1); s(EV["lembap"], "glint", -12, 0.2)
s(EV["eh"], "tick", -10); s(EV["malah"], "riser_short", -13)
s(EV["pecah"] - 0.04, "crack", -6); s(EV["pecah"] + 0.1, "crack_small", -9, 0.4); s(EV["pecah"] + 0.05, "bass_hit", -9)
s(EV["pecah"] + 0.18, "pop", -9, 0.35)
s(EV["ada"], "ui_bloop", -10); s(EV["tiga"], "pop_hi", -10)
s(EV["ketiga"], "tick_tock", -11); s(EV["paling"] + 0.1, "buzzer", -16); s(EV["skip"], "pop", -9, -0.2)
# ---- 2. kupas
s(EV["terus"] - 0.1, "swish", -9)
s(EV["kupas"] - 0.1, "pinch", -9, 0.2); s(EV["kulit"] + 0.05, "peel", -7, 0.2); s(EV["tangan"], "pop", -11, 0.3)
s(EV["ngaku"] - 0.05, "boing", -12, -0.2); s(EV["ngaku"] + 0.1, "blush", -10)
s(EV["ketik"], "ui_bloop", -9); s(EV["pernah"], "pop_hi", -9, -0.3)
# ---- 3. SALAH!
s(EV["salah"] - 0.5, "riser_short", -8); s(EV["salah"], "stamp", 0); s(EV["salah"], "bass_hit", -3); s(EV["salah"], "buzzer", -10)
# ---- 4. luka
s(EV["luka"] - 0.05, "crack", -9); s(EV["luka"] + 0.05, "gasp", -11)
s(EV["berdarah"] + 0.05, "drop", -9, 0.15); s(EV["berdarah"] + 0.45, "drip", -10, 0.15)
# ---- 5. uap + enzim
s(EV["liur"] - 0.05, "lick", -8); s(EV["liur"] + 0.2, "glint", -13)
s(EV["menguap"] - 0.05, "steam", -8); s(EV["menguap"] + 0.3, "whoosh_up", -14)
for k in range(4):
    s(EV["bawa"] + k * 0.18, "bubble", -14 - (k % 2), -0.3 + k * 0.2)
s(EV["kelembapan"], "meter", -11); s(EV["kelembapan"] + 0.5, "dull_thud", -12)
s(EV["enzim"] - 0.05, "pop_hi", -8); s(EV["enzim"] + 0.1, "molecule", -11)
for k in range(5):
    s(EV["pencernaan"] + 0.1 + k * 0.17, "chomp", -11 - (k % 2), -0.5 + k * 0.25)
s(EV["iritasi"], "sizzle", -12); s(EV["iritasi"] + 0.05, "spot", -10)
# ---- 6. lingkaran setan
s(EV["makin1"] - 0.02, "lick", -9, -0.4); s(EV["dijilat"], "whoosh", -12)
s(EV["makin2"], "whoosh", -12, 0.3); s(EV["kering2"], "crack_small", -9, 0.4)
s(EV["lingkaran"] - 0.05, "clock_spin", -11); s(EV["lingkaran"], "stamp", -6); s(EV["lingkaran"], "bass_hit", -8); s(EV["setan"] + 0.1, "devil", -9)
# ---- 7. 3 langkah (kartu terkunci -> flip)
s(EV["satu"] - 0.1, "layer_slide", -11)
for n, k in enumerate(("open1", "open2", "open3")):
    s(EV[k] - 0.1, "flip", -6); s(EV[k] - 0.15, f"rise_{n + 1}", -8 + n); s(EV[k] + 0.2, "glint", -12, 0.3)
s(EV["open3"] + 0.1, "bass_hit", -8)
s(EV["berhenti"], "buzzer", -12); s(EV["berhenti"] + 0.05, "stamp", -11)
s(EV["jilat2"], "pop", -10, -0.3); s(EV["kupas2"], "pop", -10, 0.3)
s(EV["pakai2"], "cap_pop", -7, 0.2); s(EV["balm2"], "twist", -9); s(EV["petro"], "shimmer", -12); s(EV["ceramide"], "ding", -11)
s(EV["oles"], "squish", -9); s(EV["tebal"], "glint", -11); s(EV["tidur"] - 0.1, "night", -9); s(EV["tidur"] + 0.3, "snore", -13)
s(EV["balm3"], "twist", -9, -0.2); s(EV["spf"], "shield", -8); s(EV["siang"], "sun_swell", -11)
for k in range(3):
    s(EV["bibir3"] + 0.2 + k * 0.25, "ray", -13, -0.4 + k * 0.4)
s(EV["matahari"] + 0.1, "ding", -12, 0.3)
# ---- 8. es krim
s(EV["bibirmu"] - 0.05, "pop_hi", -9); s(EV["bukan"], "boing", -10); s(EV["es"], "pop", -9, 0.3); s(EV["krim"], "sparkle_rise", -12)
s(EV["jangan"], "stamp", -6); s(EV["jangan"] + 0.05, "bass_hit", -9); s(EV["dijilat2"], "lick", -12); s(EV["terus2"], "buzzer", -14)
s(EV["terus2"] + 0.2, "giggle", -11)
# ---- 9. polling
s(EV["kamu_tim"], "ui_bloop", -9); s(EV["jilat_t"] - 0.1, "lick", -9, -0.4); s(EV["satu_t"], "pluck_1", -6, -0.4)
s(EV["atau"], "vs_hit", -5); s(EV["dua_t"], "pluck_3", -6, 0.4); s(EV["kupas_t"], "peel", -10, 0.4)
s(EV["komen"], "stinger", -5); s(EV["komen"] + 0.2, "save_chime", -8)
MUSIC = {"bpm": 98, "prog": [[48, 52, 55, 59], [45, 48, 52, 55], [41, 45, 48, 52], [43, 47, 50, 53]], "drums_in": 0.0,
         "lift": EV["satu"], "gate": [EV["salah"], EV["salah"] + 0.9]}
finish(NAME, {k: round(v, 3) for k, v in EV.items()}, SC, words, EMPH, s, vo_end, MUSIC, fps=60)
print({k: EV[k] for k in ("pecah", "ketiga", "terus", "ngaku", "salah", "bibir_luka", "ternyata", "enzim", "makin1", "setan", "satu", "dua", "tiga3", "bibirmu", "kamu_tim", "komen")})
