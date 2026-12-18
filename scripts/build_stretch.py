"""Video "STRETCH MARK BISA HILANG TOTAL?" (Sari) -> src/stretch.json. python3 scripts/build_stretch.py"""
from edu_common import Finder, Sfx, compress, finish, load_words

NAME = "stretch"
FIX = {"oleh": "oles", "scrim": "krim", "stretchmark": "stretch mark", "Stretchmark": "Stretch mark", "gunta": "gonta-ganti",
       "ganti": None, "cream": "krim", "pernah?": "PERNAH!", "Salah!": "Salah!", "keliatan.": "kelihatan.", "gatel": "gatal",
       "komen.": "komen!"}
words = load_words(NAME, FIX)
vo_end, words = compress(NAME, words, salah_on=14.58)
W = Finder(words)
EV = {
    "udah": W("Udah"), "oles": W("oles"), "krim": W("krim"), "tiap": W("tiap"), "kok": W("kok"), "sm0": W("stretch mark"),
    "hilang0": W("hilang"), "total0": W("total?"), "ada": W("Ada"), "tiga0": W("tiga"), "kecewa": W("kecewa."),
    "ketiga": W("ketiga,"), "jarang": W("jarang"), "tahu": W("tahu."),
    "terus": W("Terus,"), "gonta": W("gonta-ganti"), "krim2": W("krim", 1), "janji": W("janji"), "hapus": W("hapus"),
    "seminggu": W("seminggu."), "pernah": W("Pernah?"), "ketik": W("Ketik"),
    "salah": W("Salah!"), "sm1": W("Stretch mark"), "bekas": W("bekas"), "meregang": W("meregang"), "cepat": W("cepat."),
    "bisa": W("Bisa"), "dipudarkan": W("dipudarkan,"), "tapi": W("tapi"), "susah": W("susah"), "total1": W("total."),
    "ternyata": W("Ternyata,"), "warnanya": W("warnanya"), "umurnya": W("umurnya."), "merah": W("merah"), "ungu": W("ungu"),
    "baru": W("baru,"), "gampang": W("gampang"), "putih": W("putih"), "lama": W("lama."),
    "satu": W("Satu,"), "rawat": W("rawat"), "merah2": W("merah,"), "hasilnya": W("hasilnya"), "kelihatan": W("kelihatan."),
    "dua": W("Dua,"), "oles2": W("oles", 1), "pelembap": W("pelembap"), "dipijat": W("dipijat,"), "gatal": W("gatal"), "kering": W("kering."),
    "tiga": W("tiga,"), "konsultasi": W("konsultasi"), "dokter": W("dokter"), "hindari": W("Hindari"), "retinoid": W("retinoid"),
    "hamil": W("hamil."),
    "sm_normal": W("Stretch mark", 1), "normal": W("normal,"), "kebanyakan": W("kebanyakan"), "punya": W("punya."),
    "kamu": W("Kamu"), "tim1": W("satu,", 1), "merah3": W("merah,", 1), "atau": W("atau", 1), "tim2": W("dua,", 1), "putih2": W("putih?"),
    "komen": W("komen!"),
}
SC = [("hook", 0.0, "none"), ("ganti", EV["terus"] - 0.08, "zoom"), ("salah", EV["salah"] - 0.04, "cut"),
      ("regang", EV["sm1"] - 0.12, "liquid"), ("warna", EV["ternyata"] - 0.1, "iris"), ("langkah", EV["satu"] - 0.12, "stripes"),
      ("normal", EV["sm_normal"] - 0.1, "flip"), ("cta", EV["kamu"] - 0.1, "iris")]
EMPH = {"krim", "stretch", "mark", "hilang", "total?", "tiga", "ketiga", "gonta-ganti", "seminggu", "pernah", "salah", "meregang",
        "dipudarkan", "susah", "total", "warnanya", "umurnya", "merah", "ungu", "baru", "putih", "lama", "rawat", "pelembap",
        "dipijat", "dokter", "retinoid", "hamil", "normal", "komen"}
s = Sfx()
# hook: kaki + krim + kalender
s(0, "impact", -8); s(0, "bass_hit", -6); s(0.05, "squish", -10, -0.3)
for k in range(3):
    s(0.35 + k * 0.1, "stack", -11, -0.4 + 0.4 * k)
s(EV["oles"], "squish", -9, 0.3); s(EV["oles"] + 0.25, "silk", -11, 0.3)
for k in range(5):
    s(EV["tiap"] + k * 0.13, "tick", -12 - k % 2, -0.5 + k * 0.25)
s(EV["kok"], "ui_bloop", -9); s(EV["hilang0"], "buzzer", -14); s(EV["total0"], "pop_hi", -8)
s(EV["ada"], "ui_bloop", -10); s(EV["ketiga"], "tick_tock", -11); s(EV["jarang"], "pop_hi", -9, 0.4); s(EV["tahu"], "glint", -11, 0.4)
# ganti krim
s(EV["terus"] - 0.1, "swish", -9)
for k in range(4):
    s(EV["gonta"] + k * 0.24, "whip" if k % 2 == 0 else "swish", -10, (-1) ** k * 0.4)
    s(EV["gonta"] + k * 0.24 + 0.12, "dull_thud", -12, (-1) ** k * 0.4)
s(EV["janji"], "sparkle_rise", -10); s(EV["hapus"], "scrub_loop", -12); s(EV["seminggu"], "cash", -10); s(EV["seminggu"] + 0.3, "buzzer", -13)
s(EV["pernah"], "pop", -8); s(EV["ketik"], "ui_bloop", -9)
# salah
s(EV["salah"] - 0.5, "riser_short", -8); s(EV["salah"], "stamp", 0); s(EV["salah"], "bass_hit", -3); s(EV["salah"], "buzzer", -10)
# meregang
R = EV["sm1"] - 0.12
s(EV["bekas"], "pop", -11); s(EV["meregang"] - 0.1, "suction", -9); s(EV["meregang"] + 0.1, "boing", -10)
s(EV["cepat"], "crack_small", -9); s(EV["cepat"] + 0.15, "crackle", -13)
s(EV["dipudarkan"], "shimmer", -10); s(EV["dipudarkan"] + 0.2, "sparkle_rise", -12); s(EV["susah"], "dull_thud", -9); s(EV["total1"], "buzzer", -14)
# warna
s(EV["ternyata"] - 0.08, "flip", -6); s(EV["ternyata"] + 0.2, "reveal", -9); s(EV["umurnya"], "clock_spin", -11)
s(EV["merah"], "pluck_1", -7, -0.4); s(EV["ungu"], "pluck_2", -7, -0.4); s(EV["baru"], "ding", -10, -0.4); s(EV["gampang"], "check", -9, -0.4)
s(EV["putih"], "pluck_3", -7, 0.4); s(EV["lama"], "tick_tock", -11, 0.4)
# langkah
for n, k in enumerate(("satu", "dua", "tiga")):
    s(EV[k] - 0.1, "flip", -6); s(EV[k] - 0.15, f"rise_{n + 1}", -8 + n); s(EV[k] + 0.2, "glint", -12, 0.3)
s(EV["tiga"] + 0.1, "bass_hit", -8)
s(EV["rawat"], "spot", -10); s(EV["merah2"], "ding", -11); s(EV["kelihatan"], "sparkle_rise", -11)
s(EV["oles2"], "squish", -9); s(EV["pelembap"], "pump", -10)
for k in range(4):
    s(EV["dipijat"] + k * 0.28, "silk", -12 - k % 2, (-1) ** k * 0.3)
s(EV["kering"], "shimmer", -12)
s(EV["konsultasi"], "ui_bloop", -9); s(EV["dokter"], "save_chime", -9); s(EV["hindari"], "buzzer", -12); s(EV["retinoid"], "pop", -10)
s(EV["hamil"], "shield", -10)
# normal
s(EV["normal"], "pop_hi", -8)
for k in range(5):
    s(EV["kebanyakan"] + k * 0.11, "pop", -12 - k % 2, -0.6 + k * 0.3)
s(EV["punya"], "save_chime", -10)
# cta
s(EV["kamu"], "ui_bloop", -9); s(EV["tim1"], "pluck_1", -6, -0.4); s(EV["atau"], "vs_hit", -5); s(EV["tim2"], "pluck_3", -6, 0.4)
s(EV["komen"], "stinger", -5); s(EV["komen"] + 0.2, "save_chime", -8)
MUSIC = {"bpm": 98, "prog": [[45, 48, 52, 57], [41, 45, 48, 53], [48, 52, 55, 60], [43, 47, 50, 55]], "drums_in": 0.0,
         "lift": EV["satu"], "gate": [EV["salah"], EV["salah"] + 0.9]}
finish(NAME, {k: round(v, 3) for k, v in EV.items()} | {"komenx": 999.0}, SC, words, EMPH, s, vo_end, MUSIC, fps=30)
