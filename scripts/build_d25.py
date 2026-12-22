"""Video 2.5D "Foundation Berubah Gelap" -> src/d25.json. python3 scripts/build_d25.py"""
from edu_common import Finder, Sfx, compress, finish, load_words, merge_pair
NAME = "d25"
words = load_words(NAME, {"orianan.": None, "pigment": "pigmen", "golap,": "gelap,", "fanila.": "vanila."})
merge_pair(words, "under", "tone", "undertone")
for w in words:
    if w["w"] == "15-30":
        w["w"] = "15–30"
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
EV.update({"nah": W("Nah,"), "coba": W("coba"), "aplikasi": W("aplikasikan"), "sedikit": W("sedikit"), "rahang": W("rahang."), "tunggu": W("Tunggu"), "menit": W("menit,"),
           "periksa": W("periksa"), "alami": W("alami."), "perhatikan": W("Perhatikan"), "under": W("undertone"), "warm": W("warm,"), "cool": W("cool,"), "neutral": W("neutral?"),
           "pilih": W("Pilih"), "menyatu": W("menyatu"), "kering": W("mengering."), "niat": W("Niatnya"), "glowing": W("glowing,"), "jangan": W("jangan"), "jeruk": W("jeruk,"),
           "leher": W("leher"), "vanila": W("vanila."), "sekarang": W("Sekarang"), "kamu": W("kamu", 2), "makin": W("makin"), "gelap4": W("gelap,", 2), "atau": W("atau", 1),
           "putih2": W("putih", 1), "leher2": W("leher", 1), "server": W("server?")})
EV["komen"] = 999.0
SC = [("hook", 0.0, "none"), ("beli", EV["terus"] - .1, "zoom"), ("salah", EV["salah"] - .04, "cut"), ("oks", EV["salah"] + .98, "iris"),
      ("sebum", EV["kulit"] - .12, "zoom"), ("pantul", EV["ketika"] - .12, "stripes"), ("pasir", EV["bayang"] - .12, "liquid"),
      ("tes", EV["coba"] - .14, "iris"), ("under", EV["perhatikan"] - .12, "zoom"), ("pilih", EV["pilih"] - .12, "stripes"), ("jeruk", EV["niat"] - .12, "liquid"), ("poll", EV["sekarang"] - .12, "stripes")]
EMPH = {"2", "jam", "cerah", "gelap", "kusam", "keorenan", "putih", "salah", "nggak", "selalu", "minyak", "sebum", "memantulkan", "cahaya", "air", "pasir", "rahang", "alami", "undertone", "warm", "cool", "neutral", "menyatu", "mengering", "glowing", "jeruk", "vanila", "server", "15–30"}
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
s(EV["gelap3"], "bass_hit", -9); s(EV["gelap3"], "glint", -11); s(EV["kan"], "pop", -8); 
for k in range(3):
    s(EV["kan"] + .3 + k * .28, "flip", -8, -.2 + k * .2); s(EV["kan"] + .45 + k * .28, "pop", -10, -.2 + k * .2)
for k, n in enumerate(("aplikasi", "sedikit", "rahang")):
    s(EV[n], "squish", -9, .2); s(EV[n] + .12, "pop", -12, .2)
s(EV["rahang"] + .25, "flip", -7); s(EV["rahang"] + .4, "ding", -10)
s(EV["tunggu"], "clock_spin", -10, .3); s(EV["tunggu"] + .7, "clock_spin", -13, .3); s(EV["periksa"], "sun_swell", -11, -.3); s(EV["alami"], "shimmer", -9); s(EV["alami"] + .1, "glint", -11)
s(EV["perhatikan"] + .15, "suction", -13, .3); s(EV["under"], "reveal", -10)
for k, n in enumerate(("warm", "cool", "neutral")):
    s(EV[n], "ui_bloop", -7, -.3 + k * .3); s(EV[n] + .05, "pop_hi", -11, -.3 + k * .3)
s(EV["neutral"] + .05, "flip", -7); s(EV["neutral"] + .25, "ding", -10)
s(EV["pilih"] + .1, "swish", -11); s(EV["pilih"] + .5, "ui_bloop", -11); s(EV["menyatu"], "squish", -10); s(EV["menyatu"] + .3, "shimmer", -10); s(EV["kering"], "wind", -14)
s(EV["kering"] + .08, "stamp", -7); s(EV["kering"] + .1, "ding", -7); s(EV["kering"] + .2, "flip", -8)
s(EV["glowing"], "glint", -8); s(EV["glowing"] + .15, "shimmer", -10); s(EV["jangan"], "riser_short", -11); s(EV["jeruk"], "dull_thud", -5); s(EV["jeruk"], "bass_hit", -8); s(EV["jeruk"] + .05, "squish", -8, .3)
s(EV["leher"], "whoosh", -11); s(EV["vanila"], "pop_hi", -6, -.3); s(EV["vanila"] + .1, "ding", -11)
s(EV["sekarang"] + .1, "stack", -10, -.3); s(EV["sekarang"] + .25, "stack", -10, .3); s(EV["makin"], "flip", -7, -.3); s(EV["gelap4"], "dull_thud", -7, -.3)
s(EV["atau"], "stamp", -7); s(EV["putih2"], "flip", -7, .3); s(EV["server"], "ding", -7); s(EV["server"] + .3, "pop", -7); s(EV["server"] + .7, "ui_bloop", -9)
MUSIC = {"bpm": 100, "prog": [[45, 48, 52, 57], [41, 45, 48, 53], [48, 52, 55, 60], [43, 47, 50, 55]], "drums_in": 0.0, "lift": o, "gate": [EV["salah"], EV["salah"] + .9]}
finish(NAME, {k: round(v, 3) for k, v in EV.items()}, SC, words, EMPH, s, vo_end, MUSIC)
print(EV)
