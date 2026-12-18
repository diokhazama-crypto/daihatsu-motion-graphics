"""Video "Komedo Hidung Balik Lagi" (tema mint/aqua kamar mandi) -> src/komedo.json. python3 scripts/build_komedo.py"""
from edu_common import Finder, Sfx, compress, finish, load_words

NAME = "komedo"
FIX = {"Kau": "Kamu", "diidung": "di hidung", "diidung.": "di hidung.", "diskip.": "di-skip.", "pembersi": "pembersih",
       "pelembab,": "pelembap,", "Idungmu": "Hidungmu", "BHA": "BHA"}
words = load_words(NAME, FIX)
# onset dari envelope energi (whisper telat)
ONSET = {"Satu,": 31.60, "Dua,": 35.30, "Dan": 39.66, "pori-pori": 17.95}
for w in words:
    if w["w"] in ONSET:
        w["s"] = ONSET[w["w"]]
# "2" + "-3" -> "2-3"
for i in range(len(words) - 1):
    if words[i]["w"] == "2" and words[i + 1]["w"].startswith("-3"):
        words[i] = {"w": "2-3", "s": words[i]["s"], "e": words[i + 1]["e"]}
        del words[i + 1]
        break
vo_end, words = compress(NAME, words, salah_on=16.72)
W = Finder(words)
EV = {
    # hook
    "komedo": W("komedo"), "hidung0": W("di hidung"), "pencet": W("pencet"), "sampai": W("sampai"), "bersih": W("bersih?"),
    "eh": W("Eh,"), "besok": W("besoknya"), "muncul": W("muncul"), "lagi0": W("lagi."),
    "ada": W("Ada"), "tiga": W("tiga"), "tahu": W("tahu,"), "ketiga": W("ketiga"), "sering": W("sering"), "diskip": W("di-skip."),
    # kebiasaan
    "terus": W("Terus"), "pencet2": W("pencet", 1), "tiap": W("tiap"), "atau": W("atau"), "tempel": W("tempel"),
    "pore": W("pore"), "strip": W("strip"), "terus2": W("terus-terusan."), "kalau": W("Kalau"), "ketik": W("ketik"), "pernah2": W("pernah.", 0),
    # salah + pori
    "salah": W("Salah,"), "pori": W("pori-pori"), "melar": W("melar"), "merah": W("merah."),
    # ternyata
    "ternyata": W("Ternyata"), "titik": W("titik"), "bukan": W("bukan"), "komedo2": W("komedo,"), "namanya": W("namanya"),
    "sebaceous": W("sebaceous"), "filament": W("filament,"), "saluran": W("saluran"), "minyak": W("minyak"), "normal": W("normal"),
    "hidung1": W("di hidung."), "kayak": W("Kayak"), "sedotan": W("sedotan,"), "kosong": W("dikosongin,"), "nanti": W("nanti"),
    "keisi": W("keisi"), "lagi1": W("lagi.", 1),
    # langkah
    "satu": W("Satu,"), "berhenti": W("berhenti"), "mencet": W("mencet,"), "biar": W("biar"), "luka": W("luka."),
    "dua": W("Dua,"), "pakai": W("pakai"), "pembersih": W("pembersih"), "toner": W("toner"), "bha": W("BHA"), "x23": W("2-3"),
    "seminggu": W("seminggu."), "dan3": W("Dan"), "tiga3": W("tiga,"), "jangan": W("jangan"), "pelembap": W("pelembap,"),
    "karena": W("karena"), "kering": W("kering"), "produksi": W("produksi"), "minyak3": W("minyak", 1), "banyak": W("banyak."),
    # punchline
    "hidungmu": W("Hidungmu"), "rusak": W("rusak,"), "dia": W("dia"), "cuma": W("cuma"), "kerja": W("kerja."),
    # polling
    "kamu2": W("Kamu", 1), "tim1": W("tim"), "rajin1": W("rajin"), "atau2": W("atau", 2), "tim2": W("tim", 1),
    "dua2": W("dua,"), "rajin2": W("rajin", 1), "strip2": W("strip?"), "ketik2": W("Ketik"), "komen": W("komen."),
}
SC = [("hook", 0.0, "none"), ("habit", EV["terus"] - 0.08, "zoom"), ("salah", EV["salah"] - 0.04, "cut"),
      ("pori", EV["pori"] - 0.1, "cut"), ("fil", EV["ternyata"] - 0.12, "iris"), ("step", EV["satu"] - 0.3, "stripes"),
      ("punch", EV["hidungmu"] - 0.12, "liquid"), ("poll", EV["kamu2"] - 0.1, "flip")]
EMPH = {"komedo", "komedo,", "pencet", "bersih", "lagi", "tiga", "ketiga", "pore", "strip", "salah", "melar", "merah", "bukan",
        "sebaceous", "filament", "normal", "sedotan", "satu", "berhenti", "dua", "bha", "2-3", "pelembap", "kering", "rusak",
        "kerja", "1", "2", "pernah", "komen"}
s = Sfx()
E = EV
# --- hook: cermin + kaca pembesar sudah ada di frame 0
s(0, "impact", -9); s(0, "bass_hit", -8); s(0.05, "glint", -12, 0.2)
for k in range(3):
    s(0.25 + k * 0.09, "stack", -12, -0.3 + 0.3 * k)
s(E["komedo"] + 0.05, "spot", -9, 0.1)
s(E["pencet"] - 0.1, "whoosh", -12, 0.4)
s(E["pencet"] + 0.12, "squeeze", -6, 0.1); s(E["sampai"] + 0.05, "squeeze", -8, 0.1)
for i in range(7):
    s(E["sampai"] + 0.1 + i * 0.07, "pop_hi", -15 - (i % 2), -0.4 + i * 0.13)
s(E["bersih"] + 0.1, "check", -9); s(E["bersih"] + 0.15, "glint", -11, 0.2)
s(E["eh"] - 0.05, "boing", -9, -0.2)
for i in range(7):
    s(E["besok"] + 0.15 + i * 0.1, "pop", -12 - (i % 3), -0.4 + i * 0.13)
s(E["muncul"], "spot", -10)
s(E["lagi0"] + 0.1, "buzzer", -16)
s(E["ada"] - 0.05, "whoosh_up", -11)
for i in range(3):
    s(E["tiga"] + i * 0.1, "pluck_" + str(i + 1), -11, -0.5 + i * 0.5)
s(E["ketiga"], "riser_short", -12); s(E["ketiga"] + 0.25, "ui_bloop", -9, 0.5); s(E["sering"], "pop_hi", -10, 0.5)
s(E["diskip"] - 0.05, "ui_bloop", -11, 0.2)
# --- kebiasaan: pencet tiap hari + pore strip
B = E["terus"] - 0.08
s(E["pencet2"] + 0.05, "squeeze", -7); s(E["tiap"] + 0.1, "squeeze", -9)
s(E["tiap"] + 0.05, "tick_tock", -14, 0.4)
s(E["atau"] - 0.05, "swish", -10); s(E["tempel"], "sticker", -6, -0.1)
s(E["strip"] + 0.05, "pop", -11)
s(E["terus2"] - 0.1, "riser_short", -14)
s(E["terus2"] + 0.15, "peel", -3, 0.1); s(E["terus2"] + 0.2, "whip", -11, 0.3)
s(E["terus2"] + 0.5, "dull_thud", -11, 0.2)
s(E["kalau"], "boing", -13, -0.3)
s(E["ketik"] - 0.15, "ui_bloop", -9); s(E["pernah2"], "pop_hi", -10)
# --- SALAH!
s(E["salah"] - 0.5, "riser_short", -8); s(E["salah"], "stamp", 0); s(E["salah"], "bass_hit", -3); s(E["salah"], "buzzer", -10)
for i in range(4):
    s(E["salah"] + 0.14 + i * 0.06, "pop", -12, -0.6 + i * 0.4)
# --- pori melar & merah
s(E["pori"] - 0.05, "whoosh_up", -10)
s(E["melar"] - 0.05, "stretch", -7)
s(E["merah"], "swell_red", -9); s(E["merah"] + 0.1, "spot", -12)
# --- ternyata: filamen sedotan
s(E["ternyata"] - 0.08, "flip", -7); s(E["ternyata"] + 0.15, "reveal", -10)
s(E["titik"] + 0.05, "spot", -11)
s(E["bukan"] - 0.02, "buzzer", -14); s(E["bukan"], "pop_hi", -10)
s(E["sebaceous"] - 0.05, "flip", -9); s(E["filament"] + 0.1, "shimmer", -11)
s(E["saluran"] - 0.1, "whoosh", -10); s(E["saluran"] + 0.2, "layer_slide", -12)
s(E["minyak"] + 0.1, "fill", -9)
s(E["normal"] + 0.05, "check", -8)
s(E["kayak"] - 0.05, "whoosh_up", -11); s(E["sedotan"] + 0.05, "pop", -10); s(E["sedotan"] + 0.1, "glint", -12)
s(E["kosong"] + 0.05, "slurp", -5)
s(E["keisi"] - 0.1, "fill", -6); s(E["lagi1"] + 0.2, "ding", -12)
# --- langkah: kartu terkunci flip
s(E["satu"] - 0.3, "stack", -10)
for i in range(3):
    s(E["satu"] - 0.2 + i * 0.08, "pop", -14, -0.5 + i * 0.5)
for k, nm in (("satu", 1), ("dua", 2), ("dan3", 3)):
    s(E[k] - 0.1, "flip", -5); s(E[k] + 0.1, "rise_" + str(nm), -9)
s(E["berhenti"] - 0.05, "vs_hit", -9); s(E["berhenti"] + 0.05, "stamp", -12)
s(E["mencet"] + 0.1, "buzzer", -15)
s(E["luka"], "shield", -13)
s(E["pakai"] - 0.05, "whoosh", -12)
s(E["toner"] + 0.05, "glint", -9, -0.2); s(E["toner"] + 0.2, "shimmer", -13, -0.2)
s(E["bha"] + 0.1, "drop", -8, -0.2); s(E["bha"] + 0.45, "drop", -10, -0.2); s(E["bha"] + 0.7, "squish", -12, -0.2)
s(E["x23"] - 0.05, "check", -9, 0.3); s(E["x23"] + 0.35, "check", -9, 0.4); s(E["seminggu"] + 0.05, "check", -10, 0.5)
s(E["jangan"] - 0.05, "jar_open", -6, -0.1); s(E["pelembap"] + 0.05, "pop", -9)
s(E["pelembap"] + 0.4, "squish", -9); s(E["pelembap"] + 0.6, "silk", -12)
s(E["kering"], "crack_small", -12, 0.3)
s(E["produksi"], "bubble", -12, 0.3); s(E["minyak3"], "meter", -9, 0.3)
s(E["banyak"] + 0.1, "sparkle_rise", -12, 0.3)
# --- punchline: hidung pakai helm proyek
P = E["hidungmu"]
s(P + 0.15, "boing", -8); s(P + 0.35, "helmet", -6)
s(E["rusak"], "buzzer", -15); s(E["rusak"] + 0.05, "pop_hi", -11)
s(E["cuma"], "hammer", -9, 0.3); s(E["cuma"] + 0.3, "hammer", -11, 0.3); s(E["kerja"], "ding", -9); s(E["kerja"] + 0.05, "stinger", -12)
# --- polling
s(E["kamu2"] + 0.25, "pop", -9, -0.4); s(E["kamu2"] + 0.4, "pop", -9, 0.4)
s(E["tim1"], "squeeze", -10, -0.4); s(E["atau2"] - 0.05, "vs_hit", -6); s(E["tim2"], "peel", -11, 0.4)
s(E["ketik2"] - 0.05, "ui_bloop", -8); s(E["komen"], "ding", -9); s(E["komen"] + 0.1, "sparkle_rise", -12)
EV["komenw"] = EV["komen"]
EV["komen"] = 999.0  # matikan kilat putih Shell di akhir
MUSIC = {"bpm": 100, "prog": [[48, 52, 55, 59], [45, 48, 52, 55], [41, 45, 48, 52], [43, 47, 50, 55]], "drums_in": 0.0,
         "lift": EV["satu"], "gate": [EV["salah"], EV["salah"] + 0.9]}
finish(NAME, {k: round(v, 3) for k, v in EV.items()}, SC, words, EMPH, s, vo_end, MUSIC, fps=30)
print({k: EV[k] for k in EV})
