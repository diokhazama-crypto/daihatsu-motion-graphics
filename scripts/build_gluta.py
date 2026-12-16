"""Video "Sabun Gluta Kok Nggak Putih-Putih" -> src/gluta.json. python3 scripts/build_gluta.py"""
from edu_common import Finder, Sfx, compress, finish, load_words

NAME = "gluta"
FIX = {"pake": "pakai", "alesannya.": "alasannya.", "nendang.": "nendang?", "bepom": "BPOM", "Kalo": "Kalau", "gatel,": "gatal,",
       "Salah!": "Salah!"}
words = load_words(NAME, FIX)
vo_end, words = compress(NAME, words, salah_on=10.78)
W = Finder(words)
EV = {
    "sebulan": W("Sebulan"), "sabun": W("sabun"), "gluta": W("gluta,"), "putih": W("putih-putih?"), "ada": W("Ada"),
    "ketiga": W("ketiga,"), "jarang": W("jarang"), "bilang": W("bilang."), "terus": W("Terus"), "cari": W("cari"),
    "pemutih": W("pemutih"), "nendang": W("nendang?"), "salah": W("Salah!"), "produk": W("Produk"), "ilegal": W("ilegal"),
    "merkuri": W("merkuri."), "bahaya": W("Bahaya"), "kulit": W("kulit"), "ginjal": W("ginjal."),
    "satu": W("Satu,"), "nempel": W("nempel"), "sebentar": W("sebentar,"), "dibilas": W("dibilas."),
    "dua": W("Dua,"), "sunscreen": W("sunscreen."), "gelap": W("gelap"), "matahari": W("matahari."),
    "tiga": W("tiga,"), "warna": W("warna"), "bawaan": W("bawaan."), "ganti": W("ganti."),
    "solusinya": W("Solusinya,"), "bpom": W("BPOM"), "habis": W("Habis"), "lotion": W("lotion"), "siang": W("Siang,"),
    "sunscreen2": W("sunscreen"), "target": W("Targetnya"), "merata": W("merata,"), "bukan": W("bukan"), "warna2": W("warna."),
    "kalau": W("Kalau"), "perih": W("perih,"), "merah": W("merah"), "gatal": W("gatal,"), "stop": W("stop"),
    "kamu_tim": W("Kamu"), "sabun2": W("sabun", 3), "atau": W("atau", 1), "lotion2": W("lotion?"), "komen": W("Komen!"),
}
EV.update(open1=EV["satu"], open2=EV["dua"], open3=EV["tiga"])
SC = [("hook", 0.0, "none"), ("cari", EV["terus"] - 0.08, "zoom"), ("salah", EV["salah"] - 0.04, "cut"),
      ("akibat", EV["produk"] - 0.15, "iris"), ("sebab", EV["satu"] - 0.12, "stripes"), ("cara", EV["solusinya"] - 0.1, "liquid"),
      ("stop", EV["kalau"] - 0.1, "flip"), ("cta", EV["kamu_tim"] - 0.1, "iris")]
EMPH = {"sabun", "gluta", "putih-putih", "tiga", "ketiga", "jarang", "pemutih", "nendang", "salah", "ilegal", "merkuri",
        "bahaya", "ginjal", "nempel", "sebentar", "dibilas", "sunscreen", "matahari", "warna", "bawaan", "bpom", "lotion",
        "pencerah", "cerah", "merata", "perih", "merah", "gatal", "stop", "komen"}
s = Sfx()
s(0, "impact", -8); s(0, "bubble", -9)
for k in range(3):
    s(0.4 + k * 0.12, "stack", -10, -0.4 + 0.4 * k)
s(EV["putih"], "tick_tock", -10); s(EV["ada"], "ui_bloop", -10); s(EV["ketiga"], "tick_tock", -11); s(EV["bilang"], "pop_hi", -9)
s(EV["terus"] - 0.1, "swish", -9); s(EV["pemutih"], "ui_bloop", -9); s(EV["nendang"], "cash", -9)
s(EV["salah"] - 0.5, "riser_short", -8); s(EV["salah"], "stamp", 0); s(EV["salah"], "bass_hit", -3); s(EV["salah"], "buzzer", -10)
s(EV["merkuri"], "drop", -8); s(EV["merkuri"] + 0.3, "drop", -10); s(EV["bahaya"], "buzzer", -12); s(EV["ginjal"], "dull_thud", -7)
for n, k in enumerate(("open1", "open2", "open3")):
    s(EV[k] - 0.1, "flip", -6); s(EV[k] - 0.15, f"rise_{n + 1}", -8 + n); s(EV[k] + 0.2, "glint", -12, 0.3)
s(EV["open3"] + 0.1, "bass_hit", -8)
s(EV["sebentar"], "tick_loop", -12); s(EV["dibilas"], "splash", -9); s(EV["matahari"], "sun_swell", -10); s(EV["bawaan"], "molecule", -10)
for k in ("bpom", "habis", "siang"):
    s(EV[k] - 0.1, "check", -9)
s(EV["lotion"], "pump", -9); s(EV["sunscreen2"], "shield", -10); s(EV["merata"], "sparkle_rise", -10); s(EV["warna2"], "buzzer", -14)
s(EV["perih"], "pop", -9, -0.3); s(EV["merah"], "pop", -9); s(EV["gatal"], "pop", -9, 0.3); s(EV["stop"], "stamp", -6)
s(EV["kamu_tim"], "ui_bloop", -9); s(EV["sabun2"], "pluck_1", -6, -0.4); s(EV["atau"], "vs_hit", -5); s(EV["lotion2"] - 0.1, "pluck_3", -6, 0.4)
s(EV["komen"], "stinger", -5); s(EV["komen"] + 0.2, "save_chime", -8)
MUSIC = {"bpm": 106, "prog": [[50, 53, 57, 60], [46, 50, 53, 57], [48, 52, 55, 58], [45, 48, 52, 57]], "drums_in": 0.0,
         "lift": EV["solusinya"], "gate": [EV["salah"], EV["salah"] + 0.9]}
finish(NAME, {k: round(v, 3) for k, v in EV.items()}, SC, words, EMPH, s, vo_end, MUSIC)
print({k: EV[k] for k in ("putih", "bilang", "salah", "satu", "dua", "tiga", "solusinya", "kalau", "kamu_tim", "komen")})
