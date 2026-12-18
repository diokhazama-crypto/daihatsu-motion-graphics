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
s(EV["dua"], "ui_bloop", -9); s(EV["tingkat"], "tick", -10); s(EV["putih"], "pop_hi", -9); s(EV["supaya"] + 0.2, "dull_thud", -10)
s(EV["salah"] - 0.5, "riser_short", -8); s(EV["salah"], "stamp", 0); s(EV["salah"], "bass_hit", -3); s(EV["salah"], "buzzer", -10)
s(EV["oksidasi"], "bubble", -9); s(EV["ternyata"], "flip", -7); s(EV["nggak"], "stamp", -6); s(EV["nggak"], "bass_hit", -9)
MUSIC = {"bpm": 104, "prog": [[45, 48, 52, 57], [41, 45, 48, 53], [48, 52, 55, 60], [43, 47, 50, 55]], "drums_in": 0.0,
         "lift": EV["fenomena"], "gate": [EV["salah"], EV["salah"] + 0.9]}
finish(NAME, {k: round(v, 3) for k, v in EV.items()}, SC, words, EMPH, s, vo_end, MUSIC)
print({k: EV[k] for k in EV})
