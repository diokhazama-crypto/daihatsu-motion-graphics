"""Video "JERAWAT DI DAHI" (Sari) -> src/dahi.json. python3 scripts/build_dahi.py"""
from edu_common import Finder, Sfx, compress, finish, load_words

NAME = "dahi"
FIX = {"didahi": "di dahi", "didahi.": "di dahi.", "didahi,": "di dahi,", "didahu?": "di dagu?", "pernah.": "PERNAH!",
       "Salah.": "Salah!", "dalem.": "dalam.", "komen.": "komen!", "HP,": "HP,"}
words = load_words(NAME, FIX)
for w in words:  # whisper salah dengar: no. 3 = "di dagu"
    if w["w"] == "di dahi" and 41.0 < w["s"] < 41.8:
        w["w"] = "di dagu"
vo_end, words = compress(NAME, words, salah_on=17.0)
W = Finder(words)
EV = {
    "pernah0": W("Pernah"), "dengar": W("dengar,"), "jerawat0": W("jerawat"), "dahi0": W("di dahi"), "artinya": W("artinya"),
    "cerna": W("pencernaan"), "masalah": W("bermasalah?"), "ada": W("Ada"), "tiga0": W("tiga"), "fakta": W("fakta"),
    "letak": W("letak"), "ketiga": W("ketiga,"), "paling": W("paling"), "tahu": W("tahu."),
    "terus": W("Terus,"), "diet": W("diet"), "ketat": W("ketat"), "gara": W("gara-gara"), "dahi1": W("di dahi."),
    "pernah": W("Pernah", 1), "percaya": W("percaya"), "ketik": W("Ketik"),
    "salah": W("Salah!"), "peta": W("Peta"), "wajah": W("wajah"), "belum": W("belum"), "terbukti": W("terbukti"), "ilmiah": W("ilmiah."),
    "ternyata": W("Ternyata,"), "letak2": W("letak", 1), "kebiasaan": W("kebiasaan"), "sehari": W("sehari-hari,"),
    "bukan": W("bukan"), "organ": W("organ"), "dalam": W("dalam."),
    "satu": W("Satu,"), "poni": W("poni,"), "minyak": W("minyak"), "produk": W("produk"), "nempel": W("nempel."),
    "dua": W("Dua,"), "pipi": W("pipi"), "layar": W("layar"), "hp": W("HP,"), "sarung": W("sarung"), "bantal": W("bantal,"),
    "masker": W("masker"), "diganti": W("diganti."),
    "tiga": W("tiga,"), "dagu": W("di dagu"), "rahang": W("rahang"), "hormon": W("hormon,"), "haid": W("haid."),
    "jadi": W("Jadi"), "jangan": W("jangan"), "perut": W("perut,"), "cek": W("cek"), "bantalmu": W("bantalmu."),
    "kamu": W("Kamu"), "tim1": W("satu,", 1), "dahi_p": W("di dahi,"), "atau": W("atau", 2), "tim2": W("dua,", 1),
    "dagu_p": W("di dagu?"), "komen": W("komen!"),
}
SC = [("hook", 0.0, "none"), ("diet", EV["terus"] - 0.08, "zoom"), ("salah", EV["salah"] - 0.04, "cut"),
      ("peta", EV["peta"] - 0.12, "liquid"), ("ternyata", EV["ternyata"] - 0.1, "iris"), ("langkah", EV["satu"] - 0.12, "stripes"),
      ("punch", EV["jadi"] - 0.1, "flip"), ("cta", EV["kamu"] - 0.1, "iris")]
EMPH = {"jerawat", "di dahi", "pencernaan", "tiga", "ketiga,", "diet", "ketat", "pernah", "salah", "peta", "terbukti", "ilmiah.",
        "kebiasaan", "organ", "poni,", "minyak", "pipi", "hp,", "bantal,", "masker", "di dagu", "rahang", "hormon,", "haid.",
        "perut,", "bantalmu.", "komen!"}
s = Sfx()
# hook: peta wajah + label organ
s(0, "impact", -8); s(0, "bass_hit", -6); s(0.05, "pop_hi", -9, 0.3)
s(EV["dahi0"], "spot", -10, -0.3); s(EV["artinya"], "ui_bloop", -10, 0.3)
s(EV["cerna"], "bubble", -10, 0.4); s(EV["cerna"] + 0.25, "fizz", -14, 0.4); s(EV["masalah"], "boing", -11)
s(EV["ada"], "ui_bloop", -10)
for k in range(3):
    s(EV["tiga0"] + 0.1 + k * 0.12, "tick", -11, -0.5 + k * 0.5)
s(EV["ketiga"], "tick_tock", -11); s(EV["paling"], "pop_hi", -9, 0.4); s(EV["tahu"], "glint", -11, 0.4)
# diet ketat
s(EV["terus"] - 0.1, "swish", -9); s(EV["diet"], "glass", -11, -0.3); s(EV["ketat"], "buzzer", -14, 0.3)
s(EV["ketat"] + 0.15, "dull_thud", -10, 0.3); s(EV["gara"], "squish", -11); s(EV["gara"] + 0.3, "tick", -12)
s(EV["dahi1"], "spot", -11)
s(EV["pernah"], "pop", -8); s(EV["ketik"], "ui_bloop", -9)
# salah
s(EV["salah"] - 0.5, "riser_short", -8); s(EV["salah"], "stamp", 0); s(EV["salah"], "bass_hit", -3); s(EV["salah"], "buzzer", -10)
# peta robek
s(EV["peta"], "layer_slide", -10); s(EV["belum"], "crack", -9); s(EV["belum"] + 0.12, "crackle", -13)
s(EV["terbukti"], "stamp", -6); s(EV["ilmiah"], "glint", -11)
# ternyata: ikon kebiasaan
s(EV["ternyata"] - 0.08, "flip", -6); s(EV["ternyata"] + 0.2, "reveal", -9)
for k in range(4):
    s(EV["kebiasaan"] + k * 0.16, "pop", -11 - k % 2, -0.6 + k * 0.4)
s(EV["bukan"], "buzzer", -14); s(EV["organ"], "dull_thud", -10); s(EV["dalam"], "whoosh", -12)
# langkah
for n, k in enumerate(("satu", "dua", "tiga")):
    s(EV[k] - 0.1, "flip", -6); s(EV[k] - 0.15, f"rise_{n + 1}", -8 + n); s(EV[k] + 0.2, "glint", -12, 0.3)
s(EV["tiga"] + 0.1, "bass_hit", -8)
s(EV["poni"], "silk", -9, -0.3); s(EV["minyak"], "drop", -9); s(EV["minyak"] + 0.35, "drop", -11)
s(EV["produk"], "pump", -10); s(EV["nempel"], "splat", -10)
s(EV["pipi"], "spot", -11); s(EV["layar"], "ui_bloop", -9, -0.4); s(EV["hp"], "tick", -11, -0.4)
s(EV["sarung"], "swish", -11); s(EV["bantal"], "squish", -9); s(EV["masker"], "silk", -10, 0.4); s(EV["diganti"], "buzzer", -14)
s(EV["dagu"], "spot", -11); s(EV["rahang"], "pop", -10); s(EV["hormon"], "molecule", -9); s(EV["hormon"] + 0.2, "sun_swell", -14)
s(EV["haid"], "ding", -10)
# punch
s(EV["jangan"], "ui_bloop", -9); s(EV["perut"], "boing", -10); s(EV["cek"], "swish", -10); s(EV["bantalmu"], "squish", -8)
s(EV["bantalmu"] + 0.3, "sparkle_rise", -12)
# cta
s(EV["kamu"], "ui_bloop", -9); s(EV["tim1"], "pluck_1", -6, -0.4); s(EV["atau"], "vs_hit", -5); s(EV["tim2"], "pluck_3", -6, 0.4)
s(EV["komen"], "stinger", -5); s(EV["komen"] + 0.2, "save_chime", -8)
MUSIC = {"bpm": 102, "prog": [[48, 52, 55, 59], [45, 48, 52, 57], [41, 45, 48, 52], [43, 47, 50, 55]], "drums_in": 0.0,
         "lift": EV["satu"], "gate": [EV["salah"], EV["salah"] + 0.9]}
finish(NAME, {k: round(v, 3) for k, v in EV.items()} | {"komenx": 999.0}, SC, words, EMPH, s, vo_end, MUSIC, fps=30)
