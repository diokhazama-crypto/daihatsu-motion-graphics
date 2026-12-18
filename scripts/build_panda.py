"""Video "Mata Panda Nggak Hilang" -> src/panda.json (alur foundation/fpink). python3 scripts/build_panda.py"""
from edu_common import Finder, Sfx, compress, finish, load_words

NAME = "panda"
FIX = {"Salah.": "Salah!", "pigment": "pigmen", "kecoklatan.": "kecokelatan.", "coklat?": "cokelat?", "kebawah": "ke bawah"}
words = load_words(NAME, FIX)
# whisper telat setelah jeda panjang: onset dari envelope energi
ONSET = {"Ternyata,": 20.12, "Satu,": 32.66, "Dua,": 36.68, "Area": 44.84, "Panda": 47.40}
for w in words:
    if w["w"] in ONSET:
        w["s"] = ONSET.pop(w["w"])
for w in words:  # "nggak salah rawat" jangan ikut dipindah ke onset SALAH!
    if w["w"] == "salah":
        w["w"] = "salah_tmp"
vo_end, words = compress(NAME, words, salah_on=14.02)
for w in words:
    if w["w"] == "salah_tmp":
        w["w"] = "salah"
W = Finder(words)
EV = {
    "udah": W("Udah"), "delapan": W("8"), "jam0": W("jam,"), "mata0": W("mata"), "panda0": W("panda"), "hilang": W("hilang"),
    "ada3": W("Ada"), "tiga0": W("3"), "cara": W("cara"), "salahr": W("salah"), "ketiga": W("ketiga,"), "paling0": W("paling"),
    "skip": W("di-skip."),
    "terus": W("Terus"), "nambah": W("nambah"), "jam1": W("jam"), "terus2": W("terus"), "nunggu": W("nunggu."),
    "ketik": W("Ketik"), "pernah": W("pernah"),
    "salah": W("Salah!"),
    "kurang": W("Kurang"), "makin0": W("makin"), "parah": W("parah,"), "tapi": W("tapi"), "bukan": W("bukan"),
    "satusatu": W("satu-satunya"), "penyebab": W("penyebab."),
    "ternyata": W("Ternyata,"), "beberapa": W("beberapa"), "jenis": W("jenis."),
    "c1": W("Ada", 1), "pigmen": W("pigmen"), "coklat": W("kecokelatan."),
    "c2": W("Ada", 2), "kebiruan": W("kebiruan"), "tipis": W("tipis"), "pembuluh": W("pembuluh"), "kelihatan": W("kelihatan."),
    "c3": W("Ada", 3), "bayangan": W("bayangan"), "cekungan": W("cekungan."),
    "satu": W("Satu,"), "jangan": W("jangan"), "kucek": W("kucek"), "gesekan": W("Gesekan"), "gelap": W("gelap."),
    "dua": W("Dua,"), "kompres": W("kompres"), "dingin": W("dingin"), "pagi": W("pagi"), "bengkak": W("bengkak"),
    "biru2": W("kebiruan."),
    "dan3": W("Dan", 1), "tiga": W("tiga,"), "pakai": W("pakai"), "sunscreen": W("sunscreen"), "bawah": W("ke bawah"),
    "area": W("Area"), "kelewat": W("kelewat."),
    "pandap": W("Panda"), "lucu": W("lucu,"), "tapi2": W("tapi", 1), "nggak2": W("nggak", 2), "harus": W("harus"), "jadip": W("panda."),
    "kamu": W("Kamu"), "tim1": W("satu,"), "cokelat": W("cokelat?"), "atau": W("Atau"), "tim2": W("dua,"), "biru3": W("kebiruan?"),
    "ketik2": W("Ketik", 1), "komen": W("komen."),
}
EV.update(open1=EV["satu"], open2=EV["dua"], open3=EV["tiga"] - 0.12)
SC = [("hook", 0.0, "none"), ("tidur", EV["terus"] - 0.08, "zoom"), ("salah", EV["salah"] - 0.04, "cut"),
      ("bukan", EV["kurang"] - 0.12, "liquid"), ("jenis", EV["ternyata"] - 0.12, "iris"), ("cara", EV["satu"] - 0.15, "stripes"),
      ("punch", EV["pandap"] - 0.12, "flip"), ("cta", EV["kamu"] - 0.1, "iris")]
EMPH = {"8", "jam", "jam,", "panda", "hilang", "3", "cara", "ketiga", "di-skip", "nambah", "nunggu", "pernah", "salah", "kurang",
        "parah", "bukan", "satu-satunya", "jenis", "pigmen", "kecokelatan", "kebiruan", "tipis", "pembuluh", "darah", "bayangan",
        "cekungan", "satu", "kucek", "gesekan", "gelap", "dua", "kompres", "dingin", "bengkak", "tiga", "sunscreen", "kelewat",
        "lucu", "cokelat", "komen"}
s = Sfx()
# ---------------- hook
s(0, "impact", -8); s(0, "bass_hit", -7); s(0.05, "alarm", -13, -0.5)
s(0.35, "check", -9, -0.5); s(0.5, "glint", -12, -0.5)
for k in range(3):
    s(0.55 + k * 0.1, "stack", -12, -0.2 + 0.3 * k)
s(EV["mata0"] - 0.05, "whoosh_up", -13); s(EV["panda0"], "spot", -9, 0.15); s(EV["panda0"] + 0.12, "spot", -11, -0.15)
s(EV["hilang"], "buzzer", -15); s(EV["hilang"] + 0.05, "dull_thud", -9)
s(EV["ada3"], "ui_bloop", -10)
for k in range(3):
    s(EV["tiga0"] + k * 0.12, "pop_hi", -11 - k, 0.0 + 0.35 * k)
s(EV["ketiga"] - 0.05, "riser_short", -12); s(EV["ketiga"] + 0.25, "pop", -8, 0.4)
s(EV["skip"], "ff", -9, 0.4)
# ---------------- tidur: bantal, Zzz, jam berputar cepat
s(EV["terus"] - 0.1, "swish", -9)
s(EV["terus"] + 0.15, "pillow", -6); s(EV["terus"] + 0.3, "boing", -14)
s(EV["nambah"], "pop_hi", -9, 0.4); s(EV["jam1"], "clock_spin", -10, 0.4)
for k in range(4):
    s(EV["jam1"] + 0.2 + k * 0.42, "snore" if k % 2 == 0 else "zzz", -13, -0.3)
s(EV["nunggu"], "tick_loop", -12, 0.3)
s(EV["nunggu"] + 0.6, "alarm", -12, 0.3)
s(EV["ketik"] - 0.15, "blink", -10); s(EV["ketik"], "pop", -8); s(EV["pernah"], "ui_bloop", -11)
# ---------------- SALAH!
s(EV["salah"] - 0.5, "riser_short", -8); s(EV["salah"], "stamp", 0); s(EV["salah"], "bass_hit", -3); s(EV["salah"], "buzzer", -10)
# ---------------- bukan satu-satunya
s(EV["kurang"], "yawn", -10); s(EV["kurang"] + 0.4, "slurp", -14)
s(EV["makin0"], "meter", -11); s(EV["parah"], "dull_thud", -8); s(EV["parah"] + 0.05, "cloud", -12)
s(EV["tapi"], "whip", -10)
s(EV["bukan"], "puzzle", -7, -0.4); s(EV["satusatu"], "puzzle", -9, 0.0); s(EV["satusatu"] + 0.25, "puzzle", -9, 0.4)
s(EV["penyebab"], "pop_hi", -10, 0.3); s(EV["penyebab"] + 0.1, "pop_hi", -11, 0.5)
# ---------------- jenis: kaca pembesar + 3 kartu
s(EV["ternyata"] + 0.2, "glass", -10); s(EV["ternyata"] + 0.35, "shimmer", -12)
s(EV["jenis"], "stack", -10)
s(EV["c1"] - 0.05, "flip", -7); s(EV["pigmen"], "spot", -9, -0.4)
for k in range(5):
    s(EV["pigmen"] + 0.15 + k * 0.08, "bubble", -16, -0.5 + 0.1 * k)
s(EV["c2"] - 0.05, "flip", -7); s(EV["kebiruan"], "glint", -11); s(EV["tipis"], "silk", -11)
s(EV["pembuluh"], "pulse", -8); s(EV["pembuluh"] + 0.55, "pulse", -10)
s(EV["c3"] - 0.05, "flip", -7); s(EV["bayangan"], "lamp", -8, 0.4); s(EV["cekungan"], "whoosh", -14, 0.4)
# ---------------- cara: 3 langkah terkunci -> flip
for n, k in enumerate(("open1", "open2", "open3")):
    s(EV[k] - 0.1, "flip", -5); s(EV[k] - 0.15, f"rise_{n + 1}", -8 + n); s(EV[k] + 0.2, "glint", -12, 0.3)
s(EV["open3"] + 0.1, "bass_hit", -8)
s(EV["jangan"] - 0.05, "whoosh", -12, 0.4)
for k in range(3):
    s(EV["kucek"] - 0.1 + k * 0.16, "scrub_loop" if k == 0 else "squish", -13, 0.3)
s(EV["kucek"] + 0.35, "buzzer", -10); s(EV["kucek"] + 0.4, "pop", -9)
s(EV["gesekan"], "crackle", -12); s(EV["gelap"], "cloud", -11)
s(EV["kompres"], "ice", -7, 0.3); s(EV["kompres"] + 0.35, "frost", -11, 0.3); s(EV["dingin"], "ice", -10, 0.2)
s(EV["pagi"], "ding", -12, -0.4)
for k in range(3):
    s(EV["bengkak"] + 0.1 + k * 0.17, "squish", -13 - k, 0.1)
s(EV["biru2"], "shimmer", -13)
s(EV["pakai"], "squeeze", -8, 0.3); s(EV["sunscreen"] + 0.15, "pop", -12, 0.2)
for k in range(4):
    s(EV["bawah"] - 0.1 + k * 0.13, "dab", -10 - (k % 2), 0.1 + 0.05 * k)
s(EV["area"], "spot", -8); s(EV["kelewat"], "pop_hi", -8, 0.4); s(EV["kelewat"] + 0.08, "buzzer", -16)
# ---------------- punchline
s(EV["pandap"], "boing", -8); s(EV["pandap"] + 0.1, "pop", -8); s(EV["lucu"], "sparkle_rise", -11)
s(EV["lucu"] + 0.2, "squeak", -10, 0.4)
s(EV["tapi2"], "whip", -11); s(EV["nggak2"], "pop_hi", -9); s(EV["jadip"], "reveal", -10); s(EV["jadip"] + 0.1, "shimmer", -12)
# ---------------- polling
s(EV["kamu"], "ui_bloop", -9); s(EV["tim1"], "pluck_1", -6, -0.4); s(EV["atau"], "vs_hit", -5); s(EV["tim2"], "pluck_3", -6, 0.4)
s(EV["komen"], "stinger", -5); s(EV["komen"] + 0.2, "save_chime", -8)
MUSIC = {"bpm": 96, "prog": [[45, 48, 52, 57], [41, 45, 48, 53], [48, 52, 55, 60], [43, 47, 50, 55]], "drums_in": 0.0,
         "lift": EV["satu"], "gate": [EV["salah"], EV["salah"] + 0.9]}
EV["komen_end"] = EV["komen"]
finish(NAME, {k: round(v, 3) for k, v in EV.items()}, SC, words, EMPH, s, vo_end, MUSIC, fps=60)
print({k: EV[k] for k in EV})
