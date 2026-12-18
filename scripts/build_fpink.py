"""Video "Foundation 2 Jam Jadi Gelap" (versi 20 dtk, tema pink) -> src/fpink.json. python3 scripts/build_fpink.py"""
from edu_common import Finder, Sfx, compress, finish, load_words

NAME = "fpink"
FIX = {"pake": "pakai", "keorenen.": "keorenan."}
words = load_words(NAME, FIX)
vo_end, words = compress(NAME, words, salah_on=14.02)
W = Finder(words)
EV = {
    "pernah": W("Pernah"), "baru": W("Baru"), "jam": W("jam"), "foundation0": W("foundation,"), "wajah": W("wajah"),
    "cerah": W("cerah"), "pas0": W("pas,"), "tiba": W("tiba-tiba"), "berubah": W("berubah"), "gelap": W("gelap,"),
    "kusam": W("kusam,"), "bahkan": W("bahkan"), "oren": W("keorenan."),
    "terus": W("Terus,"), "beli": W("beli"), "dua": W("2", 1), "tingkat": W("tingkat"), "putih": W("putih"),
    "supaya": W("supaya"), "pas1": W("pas."), "salah": W("Salah!"),
    "fenomena": W("Fenomena"), "disebut": W("disebut"), "oksidasi": W("oksidasi"), "tapi": W("Tapi"), "ternyata": W("ternyata"),
    "perubahan": W("perubahan"), "nggak": W("nggak"), "selalu": W("selalu"), "oksidasi2": W("oksidasi."),
}
EV["komen"] = 999.0
SC = [("hook", 0.0, "none"), ("beli", EV["terus"] - 0.08, "zoom"), ("salah", EV["salah"] - 0.04, "cut"),
      ("oks", EV["fenomena"] - 0.12, "iris")]
EMPH = {"foundation", "foundation,", "2", "jam", "cerah", "gelap", "kusam", "keorenan", "putih", "salah", "oksidasi", "nggak", "selalu"}
s = Sfx()
s(0, "impact", -8); s(0, "bass_hit", -7)
for k in range(3):
    s(0.3 + k * 0.1, "stack", -11, -0.4 + 0.4 * k)
s(EV["jam"], "tick_tock", -10); s(EV["cerah"], "glint", -9, -0.3)
s(EV["berubah"], "riser_short", -12)
for k, n in enumerate(("gelap", "kusam", "oren")):
    s(EV[n], "pop_hi" if k < 2 else "pop", -8 - k, 0.35)
s(EV["terus"] - 0.1, "swish", -9)
B = EV["terus"] - 0.08
s(B - 0.05, "layer_slide", -10)
for i in range(5):
    s(B + 0.25 + i * 0.08 + 0.17, "boing" if i == 4 else "drop", -14 - (i % 2), -0.6 + i * 0.3)
s(EV["dua"] - 0.05, "click", -8) if False else s(EV["dua"] - 0.05, "pop_hi", -8, -0.2)
s(EV["dua"], "ui_bloop", -10); s(EV["tingkat"], "pop_hi", -8, -0.4); s(EV["tingkat"] + 0.05, "glint", -12, -0.4)
s(EV["putih"] - 0.05, "whip", -8); s(EV["putih"] + 0.1, "whoosh", -12, 0.3)
s(EV["putih"] + 0.55, "dull_thud", -7, 0.3); s(EV["putih"] + 0.58, "squish", -11, 0.3); s(EV["putih"] + 0.6, "cash", -12, 0.3)
s(EV["supaya"], "pop", -10, -0.3); s(EV["pas1"] - 0.1, "ui_bloop", -11)
s(EV["salah"] - 0.5, "riser_short", -8); s(EV["salah"], "stamp", 0); s(EV["salah"], "bass_hit", -3); s(EV["salah"], "buzzer", -10)
O = EV["fenomena"] - 0.12
s(O + 0.15, "whoosh_up", -12); s(O + 0.55, "splash", -8); s(O + 0.58, "squish", -10)
s(O + 0.5, "molecule", -12)
for i in range(7):
    s(EV["oksidasi"] + 0.4 + i * 0.09, "bubble", -13 - (i % 3), -0.5 + i * 0.16)
s(EV["oksidasi"] + 0.3, "fizz", -12); s(EV["oksidasi"] + 0.5, "sizzle", -16)
s(EV["ternyata"] - 0.08, "flip", -6); s(EV["ternyata"] + 0.2, "reveal", -9); s(EV["ternyata"] + 0.3, "shimmer", -12)
s(EV["perubahan"], "pop", -11)
s(EV["nggak"] - 0.3, "riser_short", -11); s(EV["nggak"], "stamp", -4); s(EV["nggak"], "bass_hit", -7); s(EV["nggak"] + 0.05, "impact", -11)
MUSIC = {"bpm": 104, "prog": [[45, 48, 52, 57], [41, 45, 48, 53], [48, 52, 55, 60], [43, 47, 50, 55]], "drums_in": 0.0,
         "lift": EV["fenomena"], "gate": [EV["salah"], EV["salah"] + 0.9]}
finish(NAME, {k: round(v, 3) for k, v in EV.items()}, SC, words, EMPH, s, vo_end, MUSIC)
print({k: EV[k] for k in EV})
