"""Video "BEKAS JERAWAT NGGAK HILANG-HILANG" (Sari) -> src/bekas.json. python3 scripts/build_bekas.py"""
from edu_common import Finder, Sfx, compress, finish, load_words

NAME = "bekas"
FIX = {"gak": "nggak", "pigment.": "pigmen.", "pembulu": "pembuluh", "odak.": "noda.", "ilang.": "hilang.", "coklat": "cokelat",
       "pernah?": "PERNAH!", "komen.": "komen!"}
words = load_words(NAME, FIX)
vo_end, words = compress(NAME, words, salah_on=14.26)
W = Finder(words)
EV = {
    "jerawat0": W("Jerawatnya"), "sembuh": W("sembuh,"), "tapi": W("tapi"), "bekas0": W("bekasnya"), "hilang0": W("hilang-hilang."),
    "ada": W("Ada"), "tiga0": W("tiga"), "cara": W("cara"), "pudar": W("pudar."), "ketiga": W("ketiga,"), "paling": W("paling"),
    "skip": W("di-skip."),
    "terus": W("Terus"), "pencet0": W("pencet"), "kempes": W("kempes."), "pernah": W("Pernah?"), "ketik": W("Ketik"),
    "salah": W("Salah!"), "bekas1": W("Bekasnya"), "gelap0": W("gelap"), "lama": W("lama"), "hilang1": W("hilang."),
    "ternyata": W("Ternyata,"), "dua0": W("dua"), "jenis": W("jenis."), "cokelat": W("cokelat"), "pigmen": W("pigmen."),
    "merah": W("merah"), "radang": W("peradangan"), "darah": W("darah"), "kecil": W("kecil."), "beda": W("beda,"),
    "kenali": W("kenali"), "warnanya": W("warnanya."),
    "satu": W("Satu,"), "jangan1": W("jangan"), "pencet1": W("pencet", 1), "dikorek": W("dikorek."),
    "dua": W("Dua,"), "niacin": W("niacinamide"), "azelaic": W("azelaic"), "memudarkan": W("memudarkan"), "noda": W("noda."),
    "tiga": W("tiga,"), "wajib": W("wajib"), "sunscreen": W("sunscreen"), "hari": W("hari."), "sinar": W("Sinar"),
    "matahari": W("matahari"), "gelap1": W("gelap."),
    "jerawat3": W("Jerawatnya", 1), "pergi": W("pergi,"), "bekas3": W("bekasnya", 1), "ditinggal": W("ditinggal"),
    "kenangan": W("kenang-kenangan."),
    "kamu": W("Kamu"), "tim1": W("satu"), "hitam": W("hitam"), "atau": W("atau", 1), "tim2": W("dua", 1), "merah2": W("merah?"),
    "komen": W("komen!"),
}
SC = [("hook", 0.0, "none"), ("pencet", EV["terus"] - 0.08, "zoom"), ("salah", EV["salah"] - 0.04, "cut"),
      ("gelap", EV["bekas1"] - 0.12, "liquid"), ("ternyata", EV["ternyata"] - 0.1, "iris"), ("langkah", EV["satu"] - 0.12, "stripes"),
      ("punch", EV["jerawat3"] - 0.1, "flip"), ("cta", EV["kamu"] - 0.1, "iris")]
EMPH = {"bekasnya", "hilang-hilang.", "tiga", "pudar.", "ketiga,", "di-skip.", "pencet", "kempes.", "pernah", "salah!", "gelap",
        "dua", "jenis.", "cokelat", "pigmen.", "merah", "peradangan", "warnanya.", "dikorek.", "niacinamide", "azelaic",
        "sunscreen", "matahari", "gelap.", "kenang-kenangan.", "hitam", "merah?", "komen!"}
s = Sfx()
s(0, "impact", -8); s(0, "bass_hit", -6); s(0.05, "spot", -10, 0.3)
s(EV["sembuh"], "sparkle_rise", -12, -0.3); s(EV["tapi"], "dull_thud", -10); s(EV["bekas0"], "ui_bloop", -10, 0.3)
s(EV["hilang0"], "buzzer", -14)
for k in range(3):
    s(EV["tiga0"] + 0.1 + k * 0.12, "tick", -11, -0.5 + k * 0.5)
s(EV["ketiga"], "tick_tock", -11); s(EV["paling"], "pop_hi", -9, 0.4); s(EV["skip"], "whip", -10, 0.4)
s(EV["terus"] - 0.1, "swish", -9); s(EV["pencet0"], "squish", -8); s(EV["pencet0"] + 0.3, "squish", -10)
s(EV["kempes"], "splat", -9); s(EV["pernah"], "pop", -8); s(EV["ketik"], "ui_bloop", -9)
s(EV["salah"] - 0.5, "riser_short", -8); s(EV["salah"], "stamp", 0); s(EV["salah"], "bass_hit", -3); s(EV["salah"], "buzzer", -10)
s(EV["bekas1"], "drop", -10); s(EV["gelap0"], "boom_soft", -9); s(EV["lama"], "clock_spin", -11); s(EV["hilang1"], "tick_tock", -12)
s(EV["ternyata"] - 0.08, "flip", -6); s(EV["ternyata"] + 0.2, "reveal", -9); s(EV["jenis"], "vs_hit", -9)
s(EV["cokelat"], "pluck_1", -7, -0.4); s(EV["pigmen"], "molecule", -10, -0.4)
s(EV["merah"], "pluck_3", -7, 0.4); s(EV["radang"], "sizzle", -13, 0.4); s(EV["darah"], "bubble", -11, 0.4)
s(EV["kenali"], "spot", -10); s(EV["warnanya"], "ding", -10)
for n, k in enumerate(("satu", "dua", "tiga")):
    s(EV[k] - 0.1, "flip", -6); s(EV[k] - 0.15, f"rise_{n + 1}", -8 + n); s(EV[k] + 0.2, "glint", -12, 0.3)
s(EV["tiga"] + 0.1, "bass_hit", -8)
s(EV["jangan1"], "buzzer", -13); s(EV["pencet1"], "squish", -11); s(EV["dikorek"], "shield", -10)
s(EV["niacin"], "drop", -9); s(EV["niacin"] + 0.3, "drop", -11); s(EV["azelaic"], "pump", -10)
s(EV["memudarkan"], "shimmer", -10); s(EV["noda"], "sparkle_rise", -11)
s(EV["wajib"], "ui_bloop", -10); s(EV["sunscreen"], "squish", -9); s(EV["hari"], "shield", -9)
s(EV["sinar"], "sun_swell", -10); s(EV["matahari"], "ray", -10); s(EV["gelap1"], "boom_soft", -11)
s(EV["pergi"], "whoosh", -10); s(EV["ditinggal"], "pop", -10); s(EV["kenangan"], "save_chime", -10); s(EV["kenangan"] + 0.15, "glint", -12)
s(EV["kamu"], "ui_bloop", -9); s(EV["tim1"], "pluck_1", -6, -0.4); s(EV["atau"], "vs_hit", -5); s(EV["tim2"], "pluck_3", -6, 0.4)
s(EV["komen"], "stinger", -5); s(EV["komen"] + 0.2, "save_chime", -8)
MUSIC = {"bpm": 96, "prog": [[43, 47, 50, 55], [40, 43, 47, 52], [45, 48, 52, 57], [41, 45, 48, 53]], "drums_in": 0.0,
         "lift": EV["satu"], "gate": [EV["salah"], EV["salah"] + 0.9]}
finish(NAME, {k: round(v, 3) for k, v in EV.items()} | {"komenx": 999.0}, SC, words, EMPH, s, vo_end, MUSIC, fps=60)
