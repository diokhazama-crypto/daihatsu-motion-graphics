"""Video "Ketek Hitam Padahal Rajin Luluran" -> src/ketiak.json (alur jerawat). python3 scripts/build_ketiak.py"""
from edu_common import Finder, Sfx, compress, finish, load_words, merge_pair

NAME = "ketiak"
FIX = {"hitam,": "hitam", "luluran,": "luluran?", "dekil.": "dekil!", "pake": "pakai", "jorok": "jeruk", "Salah.": "Salah!",
       "diodoran": "deodoran", "Oleh": "Oles", "scrim": "krim", "alfa-arbutin": "alpha-arbutin", "tebel": "tebal",
       "Komen.": "Komen!", "cabut?": "cabut?"}
words = load_words(NAME, FIX)
words = merge_pair(words, "Di", "gosok", "Digosok")
words = merge_pair(words, "bulu,", "dru,", "beludru,")
vo_end, words = compress(NAME, words, salah_on=10.42)
W = Finder(words)
EV = {
    "ketek": W("Ketek"), "luluran": W("luluran?"), "bukan": W("bukan"), "dekil": W("dekil!"), "ada": W("Ada"),
    "ketiga": W("ketiga,"), "pagi": W("pagi."), "terus": W("Terus"), "gosok": W("gosok"), "jeruk": W("jeruk"),
    "salah": W("Salah!"), "digosok": W("Digosok"), "iritasi": W("iritasi."), "gelap": W("gelap."),
    "satu": W("Satu,"), "gesekan": W("gesekan"), "ketat": W("ketat."),
    "dua": W("Dua,"), "bulu": W("bulu"), "dicabut": W("dicabut"), "dicukur": W("dicukur"),
    "tiga": W("tiga,"), "deo": W("deodoran"), "iritasi2": W("iritasi.", 1),
    "solusinya": W("Solusinya?"), "stop": W("Stop"), "pilih": W("Pilih"), "deo2": W("deodoran", 1), "pewangi": W("pewangi."),
    "oles": W("Oles"), "krim": W("krim"), "niacinamide": W("niacinamide"), "alpha": W("alpha-arbutin"), "malam": W("malam."),
    "pakai_baju": W("Pakai"), "longgar": W("longgar."),
    "kalau": W("Kalau"), "tebal": W("tebal"), "beludru": W("beludru,"), "leher": W("leher,"), "dokter": W("dokter"),
    "kamu_tim": W("Kamu"), "cukur": W("cukur"), "atau": W("atau", 3), "cabut2": W("cabut?"), "komen": W("Komen!"),
}
EV.update(open1=EV["satu"], open2=EV["dua"], open3=EV["tiga"])
SC = [("hook", 0.0, "none"), ("gosok", EV["terus"] - 0.08, "zoom"), ("salah", EV["salah"] - 0.04, "cut"),
      ("akibat", EV["digosok"] - 0.15, "liquid"), ("sebab", EV["satu"] - 0.12, "iris"), ("cara", EV["solusinya"] - 0.1, "stripes"),
      ("dokter", EV["kalau"] - 0.1, "flip"), ("cta", EV["kamu_tim"] - 0.1, "iris")]
EMPH = {"ketek", "hitam", "dekil", "bukan", "tiga", "ketiga", "pagi", "jeruk", "nipis", "salah", "iritasi", "gelap", "gesekan",
        "ketat", "bulu", "dicabut", "dicukur", "deodoran", "stop", "cabut", "pewangi", "krim", "niacinamide", "alpha-arbutin",
        "malam", "longgar", "beludru", "leher", "dokter", "cukur", "komen"}
s = Sfx()
s(0, "impact", -8); s(0, "bass_hit", -6)
for k in range(3):
    s(0.4 + k * 0.12, "stack", -10, -0.4 + 0.4 * k)
s(EV["bukan"], "pop_hi", -8); s(EV["dekil"], "buzzer", -12); s(EV["dekil"] + 0.1, "bass_hit", -7)
s(EV["ada"], "ui_bloop", -10); s(EV["ketiga"], "tick_tock", -11); s(EV["pagi"], "pop_hi", -9)
s(EV["terus"] - 0.1, "swish", -9)
for k in range(5):
    s(EV["gosok"] + k * 0.22, "scrub_loop" if k == 0 else "squish", -10, (-1) ** k * 0.3)
s(EV["salah"] - 0.5, "riser_short", -8); s(EV["salah"], "stamp", 0); s(EV["salah"], "bass_hit", -3); s(EV["salah"], "buzzer", -10)
s(EV["digosok"], "scrub_loop", -10); s(EV["iritasi"], "crackle", -11); s(EV["gelap"] - 0.1, "cloud", -10); s(EV["gelap"] + 0.2, "dull_thud", -8)
for n, k in enumerate(("open1", "open2", "open3")):
    s(EV[k] - 0.1, "flip", -6); s(EV[k] - 0.15, f"rise_{n + 1}", -8 + n); s(EV[k] + 0.2, "glint", -12, 0.3)
s(EV["open3"] + 0.1, "bass_hit", -8)
s(EV["gesekan"], "silk", -10); s(EV["dicabut"], "pop", -9); s(EV["dicukur"], "swish", -11); s(EV["deo"], "fizz", -10)
for k in ("stop", "pilih", "oles", "pakai_baju"):
    s(EV[k] - 0.1, "check", -9)
s(EV["stop"] + 0.1, "buzzer", -14); s(EV["pewangi"], "pop", -10); s(EV["niacinamide"], "molecule", -10); s(EV["malam"], "shimmer", -11)
s(EV["longgar"], "whoosh", -12)
s(EV["beludru"], "spot", -10); s(EV["leher"], "pop", -9); s(EV["dokter"], "save_chime", -10)
s(EV["kamu_tim"], "ui_bloop", -9); s(EV["cukur"], "pluck_1", -6, -0.4); s(EV["atau"], "vs_hit", -5); s(EV["cabut2"] - 0.1, "pluck_3", -6, 0.4)
s(EV["komen"], "stinger", -5); s(EV["komen"] + 0.2, "save_chime", -8)
MUSIC = {"bpm": 100, "prog": [[45, 48, 52, 55], [41, 45, 48, 52], [48, 52, 55, 59], [43, 47, 50, 55]], "drums_in": 0.0,
         "lift": EV["solusinya"], "gate": [EV["salah"], EV["salah"] + 0.9]}
finish(NAME, {k: round(v, 3) for k, v in EV.items()}, SC, words, EMPH, s, vo_end, MUSIC)
print({k: EV[k] for k in ("dekil", "pagi", "salah", "satu", "dua", "tiga", "solusinya", "kalau", "kamu_tim", "komen")})
