"""Video "Lotion Pencerah Habis Dua Botol, Kulit Gitu-Gitu Aja" -> src/lotion.json. python3 scripts/build_lotion.py"""
from edu_common import Finder, Sfx, compress, finish, load_words

NAME = "lotion"
FIX = {"aja.": "aja?", "Hah,": "", "olas": "oles", "tebel-tebel": "tebal-tebal", "cepet.": "cepet?", "Salah,": "Salah!",
       "pakenya": "pakainya", "dipake": "dipakai", "pake": "pakai", "Pake": "Pakai", "lembab.": "lembap.", "tanpa": "tambah",
       "peri": "perih", "gatel,": "gatal,", "Komen.": "Komen!", "kesalahan": "kesalahan,"}
words = load_words(NAME, FIX)
_c = [w for w in words if w["w"] == "cepet?"]
_c[1]["w"] = "cepet."  # "hasilnya nggak lebih cepet."
vo_end, words = compress(NAME, words, salah_on=9.70)
W = Finder(words)
EV = {
    "lotion": W("Lotion"), "dua0": W("dua"), "botol": W("botol,"), "gitu": W("gitu-gitu"), "ada": W("ada"),
    "ketiga": W("ketiga,"), "hampir": W("hampir"), "lakuin": W("lakuin."), "terus": W("Terus"), "oles": W("oles"),
    "tebal": W("tebal-tebal"), "cepet": W("cepet?"), "salah": W("Salah!"), "kebanyakan": W("kebanyakan"), "lengket": W("lengket,"),
    "hasilnya": W("hasilnya"), "cepet2": W("cepet."),
    "satu": W("Satu,"), "bolong": W("bolong-bolong,"), "rutin": W("rutin"), "minggu": W("berminggu-minggu."),
    "dua": W("Dua,"), "kering": W("kering,"), "bukan": W("bukan"), "mandi": W("mandi."),
    "tiga": W("tiga,"), "siang": W("siang"), "sunscreen": W("sunscreen"), "gelap": W("gelap"),
    "solusinya": W("Solusinya,"), "tipis": W("tipis"), "mandi2": W("mandi,"), "lembap": W("lembap."), "pakai_rutin": W("Pakai"),
    "hari": W("hari."), "pagi": W("Pagi,"), "sunscreen2": W("sunscreen", 1), "tangan": W("tangan"), "kaki": W("kaki."),
    "hasil2": W("Hasilnya"), "bertahap": W("bertahap"), "kalau": W("Kalau"), "perih": W("perih"), "gatal": W("gatal,"),
    "stop": W("stop"), "kamu_tim": W("Kamu"), "pagi2": W("pagi"), "atau": W("atau", 1), "malam": W("malam?"), "komen": W("Komen!"),
}
EV.update(open1=EV["satu"], open2=EV["dua"], open3=EV["tiga"])
SC = [("hook", 0.0, "none"), ("tebal", EV["terus"] - 0.08, "zoom"), ("salah", EV["salah"] - 0.04, "cut"),
      ("akibat", EV["kebanyakan"] - 0.15, "stripes"), ("sebab", EV["satu"] - 0.12, "liquid"), ("cara", EV["solusinya"] - 0.1, "iris"),
      ("bertahap", EV["hasil2"] - 0.1, "flip"), ("cta", EV["kamu_tim"] - 0.1, "stripes")]
EMPH = {"lotion", "pencerah", "botol", "gitu-gitu", "tiga", "ketiga", "hampir", "tebal-tebal", "cepet", "salah", "lengket",
        "bolong-bolong", "rutin", "berminggu-minggu", "kering", "mandi", "sunscreen", "gelap", "tipis", "lembap", "tangan", "kaki",
        "bertahap", "perih", "gatal", "stop", "pagi", "malam", "komen"}
s = Sfx()
s(0, "impact", -8); s(0, "bass_hit", -7)
s(EV["botol"], "dull_thud", -9); s(EV["botol"] + 0.2, "dull_thud", -11)
for k in range(3):
    s(0.4 + k * 0.12, "stack", -10, -0.4 + 0.4 * k)
s(EV["gitu"], "buzzer", -14); s(EV["ada"], "ui_bloop", -10); s(EV["ketiga"], "tick_tock", -11); s(EV["lakuin"], "pop_hi", -9)
s(EV["terus"] - 0.1, "swish", -9)
for k in range(4):
    s(EV["oles"] + k * 0.2, "pump", -10 - k)
s(EV["tebal"] + 0.3, "splat", -9)
s(EV["salah"] - 0.5, "riser_short", -8); s(EV["salah"], "stamp", 0); s(EV["salah"], "bass_hit", -3); s(EV["salah"], "buzzer", -10)
s(EV["lengket"], "slurp", -9); s(EV["hasilnya"], "meter", -11)
for n, k in enumerate(("open1", "open2", "open3")):
    s(EV[k] - 0.1, "flip", -6); s(EV[k] - 0.15, f"rise_{n + 1}", -8 + n); s(EV[k] + 0.2, "glint", -12, 0.3)
s(EV["open3"] + 0.1, "bass_hit", -8)
s(EV["bolong"], "pop", -10); s(EV["kering"], "crack_small", -10); s(EV["mandi"], "splash", -11); s(EV["siang"], "sun_swell", -10)
for k in ("tipis", "pakai_rutin", "pagi"):
    s(EV[k] - 0.1, "check", -9)
s(EV["mandi2"], "rain", -14); s(EV["lembap"], "drop", -10); s(EV["hari"], "tick", -10); s(EV["sunscreen2"], "shield", -10)
s(EV["bertahap"], "sparkle_rise", -10); s(EV["perih"], "pop", -9); s(EV["gatal"], "pop", -9, 0.3); s(EV["stop"], "stamp", -6)
s(EV["kamu_tim"], "ui_bloop", -9); s(EV["pagi2"], "pluck_1", -6, -0.4); s(EV["atau"], "vs_hit", -5); s(EV["malam"] - 0.1, "pluck_3", -6, 0.4)
s(EV["komen"], "stinger", -5); s(EV["komen"] + 0.2, "save_chime", -8)
MUSIC = {"bpm": 102, "prog": [[48, 52, 55, 60], [43, 47, 50, 55], [45, 48, 52, 57], [41, 45, 48, 53]], "drums_in": 0.0,
         "lift": EV["solusinya"], "gate": [EV["salah"], EV["salah"] + 0.9]}
finish(NAME, {k: round(v, 3) for k, v in EV.items()}, SC, words, EMPH, s, vo_end, MUSIC)
print({k: EV[k] for k in ("gitu", "lakuin", "salah", "satu", "dua", "tiga", "solusinya", "kalau", "kamu_tim", "komen")})
