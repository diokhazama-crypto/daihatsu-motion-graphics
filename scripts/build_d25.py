"""Video 2.5D "Foundation Berubah Gelap" -> src/d25.json. python3 scripts/build_d25.py"""
from edu_common import Finder, Sfx, compress, finish, load_words
NAME = "d25"
words = load_words(NAME, {"orianan.": None, "pigment": "pigmen", "Tapi": "Tapi"})
for w in words:
    if w["w"] == "ke":
        w["w"] = "keorenan."
vo_end, words = compress(NAME, words, salah_on=12.38, tempo=1.09)
W = Finder(words)
EV = {"jam": W("jam"), "wajah": W("wajah"), "cerah": W("cerah"), "tiba": W("tiba-tiba"), "berubah": W("berubah"), "gelap": W("gelap,"),
      "kusam": W("kusam,"), "oren": W("keorenan."), "terus": W("Terus,"), "beli": W("beli"), "dua": W("2", 1), "tingkat": W("tingkat"), "putih": W("putih"),
      "salah": W("Salah!"), "ternyata": W("ternyata"), "perubahan": W("perubahan"), "nggak": W("nggak"), "oksidasi": W("oksidasi."),
      "kulit": W("Kulit"), "menghasilkan": W("menghasilkan"), "minyak": W("minyak"), "sebum": W("sebum."), "ketika": W("Ketika"),
      "campur": W("bercampur"), "lapisan": W("lapisan"), "cara": W("cara"), "pantul": W("memantulkan"), "cahaya": W("cahaya"), "bisa": W("berubah,"),
      "sehingga": W("sehingga"), "gelap2": W("gelap."), "bayang": W("Bayangkan"), "pasir": W("pasir"), "pantai": W("pantai."), "air": W("air,"),
      "langsung": W("langsung"), "gelap3": W("gelap,", 1), "kan": W("kan?")}
EV["komen"] = 999.0
SC = [("hook", 0.0, "none"), ("beli", EV["terus"] - .1, "zoom"), ("salah", EV["salah"] - .04, "cut"), ("oks", EV["salah"] + .98, "iris"),
      ("sebum", EV["kulit"] - .12, "zoom"), ("pantul", EV["ketika"] - .12, "stripes"), ("pasir", EV["bayang"] - .12, "liquid")]
EMPH = {"2", "jam", "cerah", "gelap", "kusam", "keorenan", "putih", "salah", "nggak", "selalu", "minyak", "sebum", "memantulkan", "cahaya", "air", "pasir"}
s = Sfx()
s(0, "impact", -8); s(0, "bass_hit", -7); s(.35, "stack", -11, -.3); s(.45, "stack", -12); s(.55, "stack", -13, .3)
s(EV["jam"], "clock_spin", -12); s(EV["cerah"] - .3, "whoosh_up", -13); s(EV["cerah"], "glint", -9, -.3)
s(EV["tiba"] - .2, "riser_short", -11); s(EV["berubah"], "whoosh", -9, .3); s(EV["berubah"] + .1, "sizzle", -15)
for k, n in enumerate(("gelap", "kusam", "oren")):
    s(EV[n], "pop_hi", -8, .35)
s(EV["terus"], "roller", -15); s(EV["dua"] - .1, "swish", -9); s(EV["dua"] + .15, "click" if False else "ui_bloop", -9); s(EV["tingkat"] + .1, "ui_bloop", -8)
s(EV["putih"] - .1, "whip", -9); s(EV["putih"] + .1, "glint", -9); s(EV["putih"] + .15, "glass", -12)
s(EV["salah"] - .4, "riser_short", -9); s(EV["salah"], "stamp", 0); s(EV["salah"], "bass_hit", -3); s(EV["salah"], "glass", -6); s(EV["salah"], "buzzer", -11)
o = EV["salah"] + .98
s(o + .3, "molecule", -11); s(EV["perubahan"], "fizz", -14); s(EV["perubahan"] + .4, "bubble", -12, -.3); s(EV["perubahan"] + .8, "bubble", -12, .3)
s(EV["nggak"], "stamp", -4); s(EV["nggak"], "bass_hit", -8); s(EV["oksidasi"], "flip", -8); s(EV["oksidasi"] + .15, "pop", -10)
s(EV["kulit"] + .1, "whoosh", -11); s(EV["menghasilkan"], "suction", -13)
for k in range(6):
    s(EV["menghasilkan"] + .3 + k * .16, "bubble", -12 - k % 3, -.4 + k * .16)
s(EV["sebum"], "reveal", -10); s(EV["sebum"] + .1, "flip", -9)
s(EV["campur"], "splash", -12); s(EV["campur"] + .1, "squish", -11); s(EV["cara"], "ray", -10); s(EV["pantul"], "ray", -9, .3); s(EV["cahaya"], "shimmer", -12)
s(EV["bisa"], "flip", -9); s(EV["sehingga"], "meter", -11); s(EV["gelap2"], "dull_thud", -8); s(EV["gelap2"], "bass_hit", -10)
s(EV["bayang"], "sun_swell", -14); s(EV["bayang"] + .2, "wind", -17); s(EV["air"] - .75, "splash", -10); s(EV["air"] - .5, "whoosh", -11)
s(EV["gelap3"], "bass_hit", -9); s(EV["gelap3"], "glint", -11); s(EV["kan"], "pop", -8); s(EV["kan"] + .5, "ding", -9)
MUSIC = {"bpm": 100, "prog": [[45, 48, 52, 57], [41, 45, 48, 53], [48, 52, 55, 60], [43, 47, 50, 55]], "drums_in": 0.0, "lift": o, "gate": [EV["salah"], EV["salah"] + .9]}
finish(NAME, {k: round(v, 3) for k, v in EV.items()}, SC, words, EMPH, s, vo_end, MUSIC)
print(EV)
