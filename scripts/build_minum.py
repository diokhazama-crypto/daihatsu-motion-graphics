"""Video "MINUM 8 GELAS, KULIT TETAP KERING" -> src/minum.json (alur foundation/body care). python3 scripts/build_minum.py"""
from edu_common import Finder, Sfx, compress, finish, load_words

NAME = "minum"
FIX = {"lembab.": "lembap.", "diskip.": "di-skip.", "Salah.": "Salah!", "pernah.": "PERNAH.", "Kulit": "Kulit",
       "membutuh": "butuh", "lembab": "lembap"}
words = load_words(NAME, FIX)
for w in words:  # whisper telat ±0,45 dtk setelah "Salah" (cek envelope: onset 16,17)
    if w["w"] == "Kelebihan":
        w["s"] = 16.2
    if w["w"] == "Kulit" and abs(w["s"] - 44.58) < 0.1:
        w["w"] = "Kulitmu"
vo_end, words = compress(NAME, words, salah_on=14.74)
W = Finder(words)
EV = {
    "minum0": W("minum"), "delapan": W("8"), "gelas0": W("gelas"), "sehari": W("sehari,"), "kok": W("kok"),
    "kulit0": W("kulit"), "kering": W("kering"), "kusam": W("kusam?"), "ada": W("Ada"), "tiga0": W("3"),
    "fakta": W("fakta"), "lembap": W("lembap."), "dan0": W("Dan"), "ketiga": W("ketiga,"), "paling": W("paling"),
    "skip": W("di-skip."),
    "terus": W("Terus,"), "minum1": W("minum", 1), "makin": W("makin"), "banyak": W("banyak,"), "bolak": W("bolak-balik"),
    "toilet": W("toilet."), "pernah": W("Pernah?"), "ketik0": W("Ketik"), "pernah2": W("PERNAH."),
    "salah": W("Salah!"), "kelebihan": W("Kelebihan"), "keluar": W("keluar"), "ginjal": W("ginjal,"), "bukan": W("bukan"),
    "langsung": W("langsung"), "kulit1": W("kulit."),
    "ternyata": W("Ternyata,"), "penting": W("penting"), "tubuh": W("tubuh."), "tapi": W("Tapi"), "kering2": W("kering", 1),
    "lapisan": W("lapisan"), "terluar": W("terluarnya"), "kehilangan": W("kehilangan"), "air0": W("air."),
    "kayak": W("Kayak"), "ember": W("ember"), "bocor": W("bocor,"), "diisi": W("diisi"), "lubang": W("lubangnya"),
    "nggak0": W("nggak"), "ditambal0": W("ditambal."),
    "satu": W("Satu,"), "minum2": W("minum", 3), "cukup": W("cukup,"), "dipaksa": W("dipaksa"), "berlebihan": W("berlebihan."),
    "dua": W("Dua,"), "pelembap": W("pelembap"), "lembap2": W("lembap"), "cuci": W("cuci"), "muka": W("muka."),
    "tiga": W("tiga,"), "jangan": W("jangan"), "mandi": W("mandi"), "panas": W("panas"), "lama": W("lama-lama."),
    "panas2": W("panas", 1), "ngikis": W("ngikis"), "minyak": W("minyak"),
    "kulitmu": W("Kulitmu"), "ditambal": W("ditambal,"), "bukan2": W("bukan", 1), "dibanjiri": W("dibanjiri."),
    "kamu": W("Kamu"), "satu2": W("satu,"), "gelas2": W("gelas,"), "atau": W("atau"), "dua2": W("dua,"), "haus": W("haus"),
    "ketik2": W("Ketik", 1), "komen": W("komen."),
}
EV.update(open1=EV["satu"], open2=EV["dua"], open3=EV["tiga"])
SC = [("hook", 0.0, "none"), ("minum", EV["terus"] - 0.08, "zoom"), ("salah", EV["salah"] - 0.04, "cut"),
      ("ginjal", EV["kelebihan"] - 0.12, "iris"), ("lapis", EV["ternyata"] - 0.1, "stripes"), ("ember", EV["kayak"] - 0.1, "liquid"),
      ("langkah", EV["satu"] - 0.12, "slide"), ("punch", EV["kulitmu"] - 0.1, "zoom"), ("cta", EV["kamu"] - 0.1, "iris")]
EMPH = {"8", "gelas", "kering", "kusam", "3", "fakta", "lembap", "ketiga", "di-skip", "toilet", "pernah", "salah", "ginjal",
        "bukan", "kulit", "lapisan", "terluarnya", "kehilangan", "ember", "bocor", "ditambal", "cukup", "pelembap", "panas",
        "minyak", "dibanjiri", "haus", "satu", "dua", "komen", "berlebihan", "lama-lama"}
s = Sfx()
# ---- hook: wajah retak sudah tampil; 8 gelas dicentang satu-satu
s(0, "impact", -8); s(0, "bass_hit", -6)
for k in range(3):
    s(0.35 + k * 0.1, "stack", -12, -0.4 + 0.4 * k)
G0, GD = 0.12, (EV["kok"] - 0.12) / 8
for k in range(8):
    s(G0 + k * GD, f"ding{k + 1}", -9, -0.7 + k * 0.2)
    s(G0 + k * GD + 0.02, "check", -17, -0.7 + k * 0.2)
s(EV["kok"], "riser_short", -14)
s(EV["kering"], "crack", -6, 0.2); s(EV["kering"] + 0.12, "crack_small", -10, 0.3); s(EV["kering"] + 0.05, "bass_hit", -9)
s(EV["kusam"], "cloud", -10); s(EV["kusam"] + 0.1, "flakes", -12)
s(EV["ada"], "ui_bloop", -10); s(EV["tiga0"], "pop_hi", -8)
for k in range(3):
    s(EV["fakta"] + k * 0.1, "pop", -12 - k, -0.4 + k * 0.4)
s(EV["lembap"], "glint", -11)
s(EV["ketiga"] - 0.05, "tick_tock", -11); s(EV["ketiga"], "riser_short", -13); s(EV["paling"], "pop_hi", -8, 0.4)
s(EV["paling"] + 0.3, "boing", -13, 0.2)
# ---- kebiasaan: isi tumbler, glug, bolak-balik ke toilet
s(EV["minum1"] - 0.05, "pump", -11); s(EV["minum1"], "glug", -6, -0.2)
s(EV["makin"] + 0.1, "glug", -8, -0.2); s(EV["banyak"], "pop_hi", -10); s(EV["banyak"] + 0.15, "glug", -9)
B = EV["bolak"] - 0.15
for k in range(6):
    s(B + k * 0.19, "step", -9 - (k % 2), -0.5 + k * 0.2)
s(EV["toilet"] - 0.05, "door", -6, 0.5); s(EV["toilet"] + 0.35, "flush", -13, 0.5)
for k in range(5):
    s(EV["toilet"] + 0.45 + k * 0.17, "step", -10 - (k % 2), 0.5 - k * 0.2)
s(EV["pernah"], "boing", -9); s(EV["pernah"] + 0.05, "pop", -10)
s(EV["ketik0"], "pop_hi", -8); s(EV["ketik0"] + 0.1, "ui_bloop", -11)
# ---- SALAH!
s(EV["salah"] - 0.5, "riser_short", -8); s(EV["salah"], "stamp", 0); s(EV["salah"], "bass_hit", -3); s(EV["salah"], "buzzer", -10)
# ---- ginjal
s(EV["kelebihan"] + 0.1, "glug", -10)
for k in range(6):
    s(EV["kelebihan"] + 0.4 + k * 0.16, "bubble", -14 - (k % 2), -0.4 + k * 0.1)
s(EV["keluar"], "whoosh", -12); s(EV["ginjal"], "pop_hi", -7); s(EV["ginjal"] + 0.1, "squish", -10); s(EV["ginjal"] + 0.05, "glint", -12, -0.2)
s(EV["bukan"], "buzzer", -14); s(EV["kulit1"] - 0.05, "pop", -9, 0.4); s(EV["kulit1"] + 0.1, "dull_thud", -10, 0.4)
# ---- lapisan kulit
s(EV["penting"], "check", -9); s(EV["tubuh"], "shimmer", -13)
s(EV["tapi"] - 0.05, "whip", -10); s(EV["lapisan"], "layer_slide", -9); s(EV["terluar"], "pop", -10)
s(EV["kehilangan"], "steam", -11)
for k in range(4):
    s(EV["kehilangan"] + 0.2 + k * 0.22, "drip", -12 - k, -0.3 + 0.2 * k)
s(EV["kering2"], "crack_small", -12)
# ---- ember bocor
s(EV["ember"] - 0.05, "dull_thud", -7); s(EV["ember"], "glass", -16)
for k in range(5):
    s(EV["bocor"] + k * 0.2, "drip", -9 - (k % 3), -0.4 + k * 0.2)
s(EV["diisi"] - 0.05, "splash", -10); s(EV["diisi"] + 0.1, "glug", -10)
for k in range(3):
    s(EV["lubang"] + k * 0.18, "drip", -10, 0.3)
s(EV["nggak0"] - 0.05, "whoosh_up", -13); s(EV["ditambal0"] + 0.05, "plaster", -5); s(EV["ditambal0"] + 0.3, "check", -9)
# ---- 3 langkah (kartu terkunci -> flip)
for n, k in enumerate(("open1", "open2", "open3")):
    s(EV[k] - 0.1, "flip", -6); s(EV[k] - 0.15, f"rise_{n + 1}", -8 + n); s(EV[k] + 0.2, "glint", -12, 0.3)
s(EV["open3"] + 0.1, "bass_hit", -8)
s(EV["minum2"], "glug", -9); s(EV["cukup"], "ding5", -8); s(EV["cukup"] + 0.1, "check", -10)
s(EV["dipaksa"], "boing", -13); s(EV["berlebihan"], "buzzer", -14)
for k in range(3):
    s(EV["dua"] + 0.4 + k * 0.2, "drip", -11, -0.3 + k * 0.3)
s(EV["pelembap"] - 0.05, "pump", -8); s(EV["pelembap"] + 0.25, "squish", -9); s(EV["lembap2"], "squish", -11)
s(EV["muka"], "shimmer", -12)
s(EV["mandi"] - 0.1, "rain", -14); s(EV["panas"], "steam", -9); s(EV["lama"], "stamp", -9); s(EV["lama"] + 0.05, "pop_hi", -10)
s(EV["panas2"], "temp_down", -9); s(EV["ngikis"], "scrub_loop", -13); s(EV["minyak"], "drip", -11)
s(EV["open3"] + 0.95, "pop_hi", -9)
# ---- punchline
s(EV["dibanjiri"] - 0.2, "wave", -8); s(EV["dibanjiri"], "splash", -8); s(EV["dibanjiri"] + 0.15, "boing", -10, -0.3)
s(EV["kulitmu"] + 0.3, "pop", -11); s(EV["ditambal"] + 0.05, "plaster", -5); s(EV["ditambal"] + 0.3, "ding", -10, 0.3)
# ---- CTA polling
s(EV["kamu"], "ui_bloop", -9); s(EV["satu2"], "pluck_1", -6, -0.4); s(EV["gelas2"], "glug", -12, -0.4)
s(EV["atau"], "vs_hit", -5); s(EV["dua2"], "pluck_3", -6, 0.4); s(EV["haus"], "slurp", -12, 0.4)
s(EV["ketik2"], "pop_hi", -9); s(EV["komen"], "stinger", -5); s(EV["komen"] + 0.2, "save_chime", -8)
MUSIC = {"bpm": 106, "prog": [[50, 54, 57, 61], [47, 50, 54, 57], [43, 47, 50, 54], [45, 49, 52, 57]], "drums_in": 0.0,
         "lift": EV["satu"], "gate": [EV["salah"], EV["salah"] + 0.9]}
finish(NAME, {k: round(v, 3) for k, v in EV.items()}, SC, words, EMPH, s, vo_end, MUSIC, fps=60)
print({k: EV[k] for k in ("kok", "kering", "ketiga", "terus", "toilet", "pernah", "salah", "kelebihan", "ternyata", "kayak", "satu", "dua", "tiga", "kulitmu", "kamu", "komen")})
