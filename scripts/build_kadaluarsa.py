"""Video "MAKEUP KEDALUWARSA" (Sari) -> src/kadaluarsa.json. python3 scripts/build_kadaluarsa.py"""
from edu_common import Finder, Sfx, compress, finish, load_words

NAME = "kadaluarsa"
FIX = {"kada": "kedaluwarsa", "luarsa": None, "pernah": "PERNAH", "Salah.": "Salah!", "komen.": "komen!", "gak": "nggak",
       "tau.": "tahu.", "pake": "pakai", "pake.": "pakai.", "sampe": "sampai", "cepet.": "cepat."}
words = load_words(NAME, FIX)
vo_end, words = compress(NAME, words, salah_on=13.76)
W = Finder(words)
EV = {
    "mascara0": W("Mascara"), "setahun": W("setahun"), "masih": W("masih"), "pakai0": W("pakai."), "ada": W("Ada"), "tiga0": W("tiga"),
    "tanda": W("tanda"), "dibuang": W("dibuang."), "ketiga": W("ketiga,"), "hampir": W("hampir"), "tahu": W("tahu."),
    "terus": W("Terus"), "sampai0": W("sampai"), "habis": W("habis."), "sayang": W("sayang,"), "mahal": W("mahal."),
    "ketik": W("Ketik"), "pernah": W("PERNAH"),
    "salah": W("Salah!"), "makeup1": W("Makeup"), "lama": W("lama"), "sarang": W("sarang"), "bakteri": W("bakteri."),
    "bikin": W("Bikin"), "jerawat": W("jerawat"), "mata": W("mata"), "iritasi": W("iritasi."),
    "ternyata": W("Ternyata,"), "tanggal": W("tanggal"), "exp": W("kedaluwarsa"), "kotak": W("kotak"), "belum": W("belum"),
    "dibuka0": W("dibuka."), "begitu": W("Begitu"), "dibuka1": W("dibuka,"), "hitungan": W("hitungannya"), "beda": W("beda."),
    "satu": W("Satu,"), "bau": W("bau,"), "warna": W("warna,"), "tekstur": W("teksturnya."), "berubah": W("berubah,"), "buang": W("buang."),
    "dua": W("Dua,"), "mascara2": W("mascara"), "eyeliner": W("eyeliner"), "cepat": W("cepat."), "ganti": W("ganti"),
    "tiga_b": W("tiga", 1), "bulan": W("bulan."),
    "tiga": W("tiga,"), "gambar": W("gambar"), "wadah": W("wadah"), "terbuka": W("terbuka"), "angka": W("angka."), "m12": W("12M."),
    "artinya": W("Artinya,"), "aman": W("aman"), "setelah": W("setelah"), "dibuka2": W("dibuka.", 1),
    "makeup3": W("Makeup", 1), "disayang": W("disayang,"), "jangan": W("jangan"), "warisan": W("warisan."),
    "kamu": W("Kamu"), "tim1": W("satu,", 1), "habis2": W("habis?"), "atau": W("Atau"), "tim2": W("dua,", 1), "bau2": W("bau?"),
    "komen": W("komen!"),
}
SC = [("hook", 0.0, "none"), ("habis", EV["terus"] - 0.08, "zoom"), ("salah", EV["salah"] - 0.04, "cut"),
      ("bakteri", EV["makeup1"] - 0.12, "liquid"), ("ternyata", EV["ternyata"] - 0.1, "iris"), ("langkah", EV["satu"] - 0.12, "stripes"),
      ("punch", EV["makeup3"] - 0.1, "flip"), ("cta", EV["kamu"] - 0.1, "iris")]
EMPH = {"mascara", "setahun", "tiga", "dibuang.", "ketiga,", "habis.", "mahal.", "pernah", "salah!", "sarang", "bakteri.", "jerawat",
        "iritasi.", "kedaluwarsa", "belum", "dibuka.", "beda.", "bau,", "warna,", "teksturnya.", "buang.", "eyeliner", "cepat.",
        "bulan.", "wadah", "12m.", "aman", "warisan.", "komen!"}
s = Sfx()
s(0, "impact", -8); s(0, "bass_hit", -6); s(0.05, "crackle", -12, 0.3)
s(EV["setahun"], "clock_spin", -10, 0.4); s(EV["masih"], "tick", -11); s(EV["pakai0"], "suction", -11, -0.3)
s(EV["ada"], "ui_bloop", -10)
for k in range(3):
    s(EV["tanda"] + k * 0.12, "tick", -11, -0.5 + k * 0.5)
s(EV["dibuang"], "dull_thud", -10); s(EV["ketiga"], "tick_tock", -11); s(EV["hampir"], "pop_hi", -9, 0.4); s(EV["tahu"], "glint", -11, 0.4)
s(EV["terus"] - 0.1, "swish", -9)
for k in range(5):
    s(EV["sampai0"] + k * 0.16, "scrub_loop" if k == 0 else "tick", -12 - k % 2, (-1) ** k * 0.3)
s(EV["habis"], "pop", -10); s(EV["sayang"], "squish", -11); s(EV["mahal"], "cash", -8)
s(EV["pernah"], "pop", -8); s(EV["ketik"], "ui_bloop", -9)
s(EV["salah"] - 0.5, "riser_short", -8); s(EV["salah"], "stamp", 0); s(EV["salah"], "bass_hit", -3); s(EV["salah"], "buzzer", -10)
s(EV["makeup1"], "whoosh", -11); s(EV["sarang"], "bubble", -9)
for k in range(5):
    s(EV["bakteri"] + k * 0.1, "pop", -12 - k % 2, -0.6 + k * 0.3)
s(EV["jerawat"], "spot", -10, -0.4); s(EV["mata"], "sizzle", -12, 0.4); s(EV["iritasi"], "buzzer", -14)
s(EV["ternyata"] - 0.08, "flip", -6); s(EV["ternyata"] + 0.2, "reveal", -9); s(EV["kotak"], "layer_slide", -10)
s(EV["belum"], "ding", -10); s(EV["begitu"], "lift", -10); s(EV["dibuka1"], "pop_hi", -8); s(EV["hitungan"], "tick_loop", -13)
s(EV["beda"], "clock_spin", -10)
for n, k in enumerate(("satu", "dua", "tiga")):
    s(EV[k] - 0.1, "flip", -6); s(EV[k] - 0.15, f"rise_{n + 1}", -8 + n); s(EV[k] + 0.2, "glint", -12, 0.3)
s(EV["tiga"] + 0.1, "bass_hit", -8)
s(EV["bau"], "wind", -11, -0.4); s(EV["warna"], "pluck_2", -9); s(EV["tekstur"], "squish", -10, 0.4)
s(EV["berubah"], "buzzer", -14); s(EV["buang"], "dull_thud", -8); s(EV["buang"] + 0.15, "brick", -12)
s(EV["mascara2"], "pop", -10, -0.3); s(EV["eyeliner"], "pop", -10, 0.3); s(EV["cepat"], "whip", -10)
s(EV["ganti"], "ui_bloop", -10); s(EV["bulan"], "check", -9)
s(EV["gambar"], "spot", -11); s(EV["wadah"], "lift", -10); s(EV["m12"], "stamp", -8); s(EV["aman"], "shield", -10); s(EV["dibuka2"], "save_chime", -11)
s(EV["makeup3"], "ui_bloop", -10); s(EV["disayang"], "sparkle_rise", -12); s(EV["warisan"], "boing", -8); s(EV["warisan"] + 0.2, "tick_tock", -12)
s(EV["kamu"], "ui_bloop", -9); s(EV["tim1"], "pluck_1", -6, -0.4); s(EV["atau"], "vs_hit", -5); s(EV["tim2"], "pluck_3", -6, 0.4)
s(EV["komen"], "stinger", -5); s(EV["komen"] + 0.2, "save_chime", -8)
MUSIC = {"bpm": 104, "prog": [[45, 48, 52, 55], [41, 45, 48, 52], [43, 47, 50, 55], [40, 43, 47, 52]], "drums_in": 0.0,
         "lift": EV["satu"], "gate": [EV["salah"], EV["salah"] + 0.9]}
finish(NAME, {k: round(v, 3) for k, v in EV.items()} | {"komenx": 999.0}, SC, words, EMPH, s, vo_end, MUSIC, fps=60)
